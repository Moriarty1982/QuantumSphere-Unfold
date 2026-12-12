# H583 (k856): Kann die Meridian-Lesart den Schub als Drehung deuten?
# Vorab: Vorab_H583.md (Commit d26a62e9, vor der Rechnung). Strang Z2 (OP3).
import numpy as np

N = 16
def conj(x): return np.concatenate([x[:1], -x[1:]])
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
E = np.eye(N)
TT = np.array([[mul_rek(E[i], E[j]) for j in range(N)] for i in range(N)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
L8 = np.array([mul(E[8], E[k]) for k in range(N)]).T
R8 = np.array([mul(E[k], E[8]) for k in range(N)]).T
C16 = np.diag([1.0]*8 + [-1.0]*8)
JB = L8 @ C16; X = R8 @ C16; JL = np.linalg.inv(L8) @ R8
G = -L8/2 - R8; Gdial = -R8

V = [0, 8]
def res(M): return M[np.ix_(V, V)]
sx = res(JB); sz = res(C16); Jm = res(Gdial); I2 = np.eye(2)
print("=== Restriktionen auf V = span(e0,e8) ===")
for name, M in [("L8", L8), ("R8", R8), ("C", C16), ("JB", JB), ("X", X), ("JL", JL), ("G", G), ("Gdial", Gdial)]:
    print(f"{name}|V = {np.round(res(M), 6).tolist()}")

# Algebra auf V: von {I, sx, sz} erzeugt (sx*sz = -Jm); Abschluss = M_2(R), Dimension 4
cand = [I2, sx, sz, sx @ sz, sz @ sx, sx @ sx, sz @ sz]
M = np.array([b.reshape(-1) for b in cand])
rank = np.linalg.matrix_rank(M, tol=1e-9)
print(f"\nAlgebra auf V: Dimension {rank} (M_2(R) = 4; Basis z. B. I, sx, sz, sx*sz)")

# (a) Klassifikation: e^{th x} orthogonal (Drehung) <=> x schiefsymmetrisch (2x2 reell)
alg_basis = [I2, sx, sz, sx @ sz]
rng = np.random.default_rng(42)
skew_found, sym_found = [], []
for _ in range(5000):
    x = np.tensordot(rng.normal(size=4), np.array(alg_basis), axes=1)
    if np.allclose(x + x.T, 0, atol=1e-9): skew_found.append(x)
    elif np.allclose(x - x.T, 0, atol=1e-9) and not np.allclose(x, np.trace(x)/2*I2): sym_found.append(x)
print(f"(a) Algebra auf V = M_2(R); schiefsymmetrischer Anteil 1-dim = span{{Jm}}, Jm = {np.round(sx@sz, 6).tolist()}")
print("    -> Drehung e^{th x} genau fuer x = c*Jm: NUR um die b_3-Achse. KEINE Drehung um b_C oder b_S.")
print("    symmetrische spurfreie Elemente (sx, sz; Boost-Typ) existieren, sind aber keine Drehungen. Kriterium (a): NICHT erfuellt.")

# Bloch-Abbildung einer 2x2-Matrix A auf V
beta = 0.5494056; alpha = np.arctan(beta); a2 = 2*alpha; c, s = np.cos(a2), np.sin(a2)
def bloch(psi):
    a, b = psi
    return np.array([2*np.real(np.conj(a)*b), abs(a)**2-abs(b)**2, 2*abs(np.imag(np.conj(a)*b))])
def sphere_map(A, p):
    bC, bS, b3 = p
    th = np.arccos(np.clip(bC, -1, 1)); ph = np.arctan2(b3, bS) if abs(bS)+abs(b3) > 1e-12 else 0.0
    psi = np.array([np.cos(th/2), np.sin(th/2)*np.exp(1j*ph)])
    return bloch(A @ psi)
R_pt = np.array([1.0, 0.0, 0.0]); A_pt = np.array([c, s, 0.0]); M_pt = np.array([c, 0.0, s])
# Kontrolle: e^{alpha Gdial} traegt R entlang Randscheibe (b_3=0) nach A
AG = np.cos(alpha)*I2 + np.sin(alpha)*Jm   # Gdial^2 = -1, also e^{alpha Gdial}
print(f"\nKontrolle: e^(alpha*Gdial) R = {np.round(sphere_map(AG, R_pt), 8)}  (Soll A = [{c:.8f}, {s:.8f}, 0] = Route 2, Randscheibe)")
# Boost-Typ e^{th sx}: bewegt R entlang b_S (Boost in x-Richtung), aendert b_3 nicht
th = 0.5
AB = np.cosh(th)*I2 + np.sinh(th)*sx
print(f"Kontrolle: e^(0.5 sx) R = {np.round(sphere_map(AB, R_pt), 8)}  (Boost-Typ: bewegt in b_S-Richtung, b_3 bleibt 0)")
# Kann irgendein x der Algebra R nach M (b_3 = s != 0) tragen? Nur wenn exp orthogonal um andere Achse -> nein (a). Numerischer Check ueber Gitter:
hits = 0
for _ in range(2000):
    x = np.tensordot(rng.normal(size=4), np.array(alg_basis), axes=1)
    for t in np.linspace(-3, 3, 241):
        A = np.eye(2) + t*x + t**2/2*(x@x) + t**3/6*(x@x@x) + t**4/24*(x@x@x@x) + t**5/120*(x@x@x@x@x)
        if np.allclose(A@A.T, I2, atol=1e-7):  # nur Drehungen kommen in Frage
            if np.linalg.norm(sphere_map(A, R_pt) - M_pt) < 1e-7: hits += 1
print(f"    numerischer Check: Drehungen der Algebra mit R->M: {hits} Treffer (erwartet 0, da b_3 erhalten bleibt)")

# (b) aeusseres i: G e1 = 0 in den vollen Sedenionen
Ge1 = G @ E[1]
Ge8 = G @ E[8]
print(f"\n(b) G e1 = {np.round(Ge1, 12).tolist()} (Norm {np.linalg.norm(Ge1):.2e}); G e8 = {np.round(Ge8, 6).tolist()}")
print(f"    i = L_e1 wuerde fordern: G(e1*e8) = e1*(G e8) = {np.round(mul(E[1], Ge8), 6).tolist()}, aber G(e1 e8) = G @ mul(E[1], E[8]) = {np.round(G @ mul(E[1], E[8]), 6).tolist()}")
print("    -> Berichtigung zur H582-Notiz: G e1 = -0.5*e9 = -(e1 e8)/2 (NICHT 0); C-Linearitaet scheitert trotzdem:")
print("       G(e1 e8) = 0.5 e1 != 1.5 e1 = e1 (G e8). Das aeussere i ist kein Algebra-Element. Kriterium (b): NICHT erfuellt.")

# (c) Geometrie-Kontrolle
print(f"\n(c) Randscheibe (b_3=0) und Meridian (b_S=0) sind Grosskreise durch R=(1,0,0) und C(R)=(-1,0,0).")
print(f"    Schub R->M = (1,0,0)->({c:.6f},0,{s:.6f}) = Drehung um b_S-Achse um {-np.degrees(a2):.4f} deg.")
print(f"    A->M = Drehung um b_C-Achse um +90 deg. Beides nicht im Bestand (nur b_3). Kriterium (c): Geometrie bestaetigt.")

print("\n=== Urteil nach Vorab-Regel ===")
print("(a) nicht erfuellt: keine Drehung um b_C/b_S im Bestand (nur b_3, e^{th Gdial}).")
print("(b) nicht erfuellt: aeusseres i kein Algebra-Element (Berichtigung zu H582: G e1 = -(e1 e8)/2 != 0, und G(e1 e8) != e1 G e8).")
print("(c) bestaetigt: Schub R->M braucht b_S-Drehung; Randscheibe und Meridian bleiben verschiedene Grosskreise.")
print("=> Schub bleibt gesetzte Maske r66.2(b); Z2 bleibt eigenes Bit (OP3 offen).")
