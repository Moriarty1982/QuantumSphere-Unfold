"""k816 (H547): Folgt Z2 (Kern bei 45 Grad, K = 2/3) aus der Blattvertauschung der Wand-Ueberlagerung? Vorab: Vorab_H547_Blattvertauschung_und_Kern_45_Grad.md.
Aufruf (aus diesem Ordner): python k816_deck_kern_z2.py > k816_out.txt
Konstruktion wie k617: Sedenionen per Cayley-Dickson (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)), e8 = Einheit Nr. 8 (0-basiert),
L8, R8, C = diag(1^8,-1^8), J_B = L8.C, X = R8.C, J_L = L8^-1 R8, G = -L8/2 - R8, Kern = span{e0,e8}.
Dieses Skript rechnet und druckt; es faellt kein Urteil. Reste ganzzahliger Matrizen sind exakt (int64).
K-Funktion: K(t) = 1/(3 cos^2 t) (r63.1, notes/research/v4_10_0_r62_r63/README.md Zeile 29: "K = 1/(3cos^2 theta); K = 2/3 <=> theta = pi/4"),
t = Kernwinkel des Strahls cos t e0 + sin t e8 (Identifikation theta = t, wie in k614 Teil A3/B2, phi = cos, chi = sin)."""
import sys, subprocess
import numpy as np

nrm = np.linalg.norm
N = 16; KER = [0, 8]; DIRS = [i for i in range(N) if i not in KER]; TOL = 1e-12
DEG = 180 / np.pi

def conj(x):
    y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])

E = np.eye(N, dtype=np.int64); I = np.eye(N, dtype=np.int64)
LB = [np.array([mul(E[i], E[k]) for k in range(N)]).T for i in range(N)]
RB = [np.array([mul(E[k], E[i]) for k in range(N)]).T for i in range(N)]
L8, R8 = LB[8], RB[8]
C = np.diag([1] * 8 + [-1] * 8).astype(np.int64)
JB = L8 @ C
XX = R8 @ C
L8i = -L8                                    # L8^2 = -1  =>  L8^-1 = -L8 (in V0 geprueft)
JL = L8i @ R8
G = -0.5 * L8 - R8                           # float
Kb = lambda M: M[np.ix_(KER, KER)]
sx = np.array([[0, 1], [1, 0]]); sz = np.array([[1, 0], [0, -1]])

def mx(M): return int(np.abs(M).max())
def mxf(M): return float(np.abs(M).max())

print("k816 - H547: Blattvertauschung (Deck-Transformation) und Kern bei 45 Grad")
print("Rechnung: reelle 16x16-Matrizen; Ganzzahl-Reste exakt (int), Float-Reste in Klammern mit Grenzwert 1e-12.")
try:
    print("Freier RAM (free -g):"); print(subprocess.run(["free", "-g"], capture_output=True, text=True).stdout.rstrip())
except Exception as ex:
    print("free -g nicht verfuegbar:", ex)

# ================= V0
print("\n=== V0 Kontrollen (Schranke 1e-12; Abbruch bei Verletzung) ===")
def eigc(M):
    w = np.linalg.eigvals(M.astype(float)); p = int(np.sum(np.abs(w - 1) < 1e-8)); m = int(np.sum(np.abs(w + 1) < 1e-8)); return p, m, len(w) - p - m
v0 = {
    "L8^2+1": mxf(L8 @ L8 + I), "[L8,R8]": mxf(L8 @ R8 - R8 @ L8), "J_B^2-1": mxf(JB @ JB - I), "J_L^2-1": mxf(JL @ JL - I),
    "X^2-1": mxf(XX @ XX - I), "R8^2+1": mxf(R8 @ R8 + I), "C^2-1": mxf(C @ C - I),
    "Kern J_B - sx": mxf(Kb(JB) - sx), "Kern J_L - 1": mxf(Kb(JL) - np.eye(2)), "Kern C - sz": mxf(Kb(C) - sz),
    "J_B G J_B^-1 + G": float(np.abs(JB @ G @ JB + G).max()),   # JB^-1 = JB
}
for k_, v in v0.items(): print(f"  Rest {k_:18s} = {v:.3e}")
ec_JB, ec_JL = eigc(JB), eigc(JL)
print(f"  Eigenwerte J_B (+1,-1,andere) = {ec_JB} (erwartet (8,8,0)); J_L = {ec_JL} (erwartet (2,14,0), d.h. 2 gegen 14)")
ok = all(v < TOL for v in v0.values()) and ec_JB == (8, 8, 0) and ec_JL == (2, 14, 0)
print("  V0:", "BESTANDEN" if ok else "VERLETZT -> ABBRUCH")
if not ok: sys.exit(1)

# ================= Schritt 1
print("\n=== Schritt 1: Traeger - Relationen der Wandalgebra auf ganz S (exakt, ganzzahlig) ===")
def rel(name, i_, j_, k_):
    ac = lambda A, B: mx(A @ B + B @ A)
    print(f"[{name}]")
    print(f"   i^2+1: {mx(i_ @ i_ + I)};  j^2-1: {mx(j_ @ j_ - I)};  k^2-1: {mx(k_ @ k_ - I)}")
    print(f"   {{i,j}}: {ac(i_, j_)};  {{i,k}}: {ac(i_, k_)};  {{j,k}}: {ac(j_, k_)}  (0 = antivertauschend)")
    print(f"   k - i.j: {mx(k_ - i_ @ j_)};  k + i.j: {mx(k_ + i_ @ j_)};  k - j.i: {mx(k_ - j_ @ i_)};  k + j.i: {mx(k_ + j_ @ i_)}")
    s1 = "k = +i.j" if mx(k_ - i_ @ j_) == 0 else ("k = -i.j (= +j.i)" if mx(k_ + i_ @ j_) == 0 else "weder noch")
    print(f"   => {s1}")
    # Blattvertauschung
    ep, em = (I + j_) / 2, (I - j_) / 2
    kinv = np.linalg.inv(k_.astype(float))
    print(f"   Konjugation k e+ k^-1 = e-: Rest {mxf(k_ @ ep @ kinv - em):.1e};  k e- k^-1 = e+: Rest {mxf(k_ @ em @ kinv - ep):.1e}")
    print(f"   Konjugation i e+ i^-1 = e-: Rest {mxf(i_ @ ep @ np.linalg.inv(i_.astype(float)) - em):.1e}")
rel("(L8, C, J_B)  i = L8, j = C, k = J_B", L8, C, JB)
rel("(R8, C, X)    i = R8, j = C, k = X", R8, C, XX)
print("   Wand-Konvention k776 (k = j.i, i_g = [[0,1],[-1,0]] = -L8|Kern): i_w := -L8:")
rel("(-L8, C, J_B) i = -L8 (k776-Konvention), j = C, k = J_B", -L8, C, JB)
print("[Gegenprobe J_L]")
ep, em = (I + C) / 2, (I - C) / 2
print(f"   J_L^2-1: {mx(JL @ JL - I)}; Kern J_L = {Kb(JL).tolist()}; [J_L, C] Rest: {mx(JL @ C - C @ JL)}; {{J_L, C}} Rest: {mx(JL @ C + C @ JL)}")
print(f"   J_L e+ J_L^-1 = e+ (Rest {mxf(JL @ ep @ JL - ep):.1e}); = e- (Rest {mxf(JL @ ep @ JL - em):.1e});  J_L C J_L^-1 = C: {mx(JL @ C @ JL - C) == 0}")
print(f"   J_L auf den Richtungen: Block-Wert = -1 ? Rest {mx(JL[np.ix_(DIRS, DIRS)] + np.eye(14, dtype=int))}; auf dem Kern +1 ? Rest {mx(Kb(JL) - np.eye(2, dtype=int))}")
print(f"   J_L (-1 auf Richtungen, +1 auf Kern) = Konjugation mit C? J_L - diag(+1 Kern, -1 Richtungen) Rest {mx(JL - (np.diag([1 if i in KER else -1 for i in range(N)])))}")
print("   J_L erfuellt (i,j,k)-Relationen nicht als Deck-Element: es vertauscht e+ und e- nicht (siehe Rest oben).")
# e± invariant unter L8 ... andere Konjugationen
print(f"   L8 e+ L8^-1 = e-: Rest {mxf(L8 @ ep @ (-L8) - em):.1e};  R8 e+ R8^-1 = e-: Rest {mxf(R8 @ ep @ (-R8) - em):.1e}")
print(f"   L8 e_a (a=1..7) = -e_(a+8)? Rest {mx(np.column_stack([L8[:, a] + E[:, a + 8] for a in range(1, 8)]))};  L8 e0 = +e8? Rest {mx(L8[:, 0] - E[:, 8])}")
print(f"   R8 e_a (a=1..7) = +e_(a+8)? Rest {mx(np.column_stack([R8[:, a] - E[:, a + 8] for a in range(1, 8)]))};  R8 e0 = +e8? Rest {mx(R8[:, 0] - E[:, 8])}")
print(f"   => R8 = -L8 auf den 14 Richtungen: Rest {mx(R8[np.ix_(DIRS, DIRS)] + L8[np.ix_(DIRS, DIRS)])};  R8 = +L8 auf dem Kern: Rest {mx(Kb(R8) - Kb(L8))}")
print(f"   C J_B C = -J_B (J_B antivertauscht mit C): {mx(C @ JB @ C + JB)};  J_B = L8.C, C.L8 = -J_B: Rest {mx(C @ L8 + JB)}")

# ================= Schritt 2
print("\n=== Schritt 2: Dualitaet Ad_d(theta), d = exp(-theta L8/2) = cos(theta/2) 1 - sin(theta/2) L8 ===")
def d_of(th, sgn=1):          # sgn=+1: exp(-th L8/2) (Auftrag); sgn=-1: exp(+th L8/2) (k776-Konvention i_w = -L8)
    return np.cos(th / 2) * np.eye(N) - sgn * np.sin(th / 2) * L8
Cf, JBf = C.astype(float), JB.astype(float)
print("Formel (Auftrag-Konvention d = exp(-theta L8/2)): d C d^-1 = cos(th) C - sin(th) J_B ; d J_B d^-1 = cos(th) J_B + sin(th) C   [Pruefung unten]")
print("Formel (k776-Konvention d_w = exp(+theta L8/2), i_w = -L8): d_w C d_w^-1 = cos(th) C + sin(th) J_B ; d_w J_B d_w^-1 = cos(th) J_B - sin(th) C")
print(f"{'theta':>10s} | {'Rest AdC(Auftrag: cos C - sin J_B)':>36s} {'Rest AdJB(cos J_B + sin C)':>28s} | {'Rest AdC(k776: cos C + sin J_B)':>32s} {'Rest AdJB(cos J_B - sin C)':>28s}")
for lab, th in [("0.3", 0.3), ("1.1", 1.1), ("2.0", 2.0), ("pi/2", np.pi / 2), ("pi", np.pi), ("3.7", 3.7)]:
    d = d_of(th, 1); dw = d_of(th, -1); di = np.linalg.inv(d); dwi = np.linalg.inv(dw)
    r1 = nrm(d @ Cf @ di - (np.cos(th) * Cf - np.sin(th) * JBf)); r2 = nrm(d @ JBf @ di - (np.cos(th) * JBf + np.sin(th) * Cf))
    r3 = nrm(dw @ Cf @ dwi - (np.cos(th) * Cf + np.sin(th) * JBf)); r4 = nrm(dw @ JBf @ dwi - (np.cos(th) * JBf - np.sin(th) * Cf))
    print(f"{lab:>10s} | {r1:36.3e} {r2:28.3e} | {r3:32.3e} {r4:28.3e}")
print("exakt bei theta = pi/2 (Auftrag-Konvention, ganzzahlig nach Multiplikation mit 2): 2 d(pi/2) C d(pi/2)^-1 ... siehe Rest oben (1e-16-Bereich); d(pi/2): C -> -J_B, J_B -> C;  d_w(pi/2): C -> +J_B, J_B -> -C")
dpi = d_of(np.pi); dpi2 = d_of(np.pi / 2)
print(f"d(pi) + L8 : Rest {mxf(dpi + L8):.3e}  (d(pi) = -L8 exakt;  d_w(pi) = +L8)")
print(f"d(pi) C d(pi)^-1 = -C: Rest {mxf(dpi @ Cf @ np.linalg.inv(dpi) + Cf):.1e};  d(pi) J_B d(pi)^-1 = -J_B: Rest {mxf(dpi @ JBf @ np.linalg.inv(dpi) + JBf):.1e}")
print(f"d(pi/2) = (1 - L8)/sqrt2: Rest {mxf(dpi2 - (np.eye(N) - L8) / np.sqrt(2)):.1e};  d(pi/2)^2 = d(pi): Rest {mxf(dpi2 @ dpi2 - dpi):.1e}")
print(f"d(pi) ist Vielfaches von L8: d(pi) = c.L8 mit c = {dpi[8, 0]:+.1f} (Eintrag [8,0]; L8[8,0] = {L8[8, 0]}); Rest {mxf(dpi - dpi[8, 0] * L8 / L8[8, 0]):.1e}")
print("Matrizen d(pi/2)|Kern, d(pi)|Kern (e0,e8):", np.round(Kb(dpi2), 6).tolist(), np.round(Kb(dpi), 6).tolist())

# Wirkung auf Kernstrahl und Vergleich mit S(t) = exp(tG) = exp(-t/2 L8) exp(-t R8)
def S_of(t):
    return (np.cos(t / 2) * np.eye(N) - np.sin(t / 2) * L8) @ (np.cos(t) * np.eye(N) - np.sin(t) * R8)
print(f"S(t) = exp(tG) in geschlossener Form: Pruefung d/dt bei t=0.4 (Differenz, h=1e-6) gegen G S: Rest {nrm((S_of(0.4 + 1e-6) - S_of(0.4 - 1e-6)) / 2e-6 - G @ S_of(0.4)):.2e}")
print("G-Kernblock:", Kb(G).tolist(), " = -3/2 L8|Kern: Rest", mxf(Kb(G) + 1.5 * Kb(L8)))
print("Wirkung von d(theta) auf den Kernstrahl (cos t, sin t): Drehung t -> t - theta/2 (L8|Kern e0 = +e8, d = exp(-theta L8/2)):")
for th in (np.pi / 2, np.pi):
    ok_ = True
    for t in (0.0, 0.3, np.pi / 4, 1.0):
        v = np.array([np.cos(t), np.sin(t)]); w = Kb(d_of(th)) @ v; tn = np.arctan2(w[1], w[0])
        ok_ = ok_ and abs(((tn - (t - th / 2) + np.pi) % (2 * np.pi)) - np.pi) < 1e-12
    print(f"   theta = {th * DEG:6.1f} Grad: t -> t - {th / 2 * DEG:.1f} Grad (4 Teststrahlen, Rest < 1e-12: {ok_}); 45 Grad -> {45 - th / 2 * DEG:+.1f} Grad (mod 180: {(45 - th / 2 * DEG) % 180:.1f})")
print("Vergleich d(theta) mit S(t) = exp(tG):")
for th in (0.3, np.pi / 2, np.pi, 2.0):
    r_k = min(nrm(Kb(d_of(th)) - Kb(S_of(t))) for t in [th / 3])
    # Kern: g = -3/2 -> S(t) = exp(-3t/2 L8); d = exp(-th/2 L8): t = th/3
    rows = []
    for a in range(1, 8):
        idx = [a, a + 8]; Gb = G[np.ix_(idx, idx)]; Lb = L8[np.ix_(idx, idx)]
        g = float(np.sum(Gb * Lb) / np.sum(Lb * Lb)); prop = nrm(Gb - g * Lb)
        tp = -th / (2 * g)
        r = nrm(d_of(th)[np.ix_(idx, idx)] - S_of(tp)[np.ix_(idx, idx)])
        rows.append((a, g, prop, tp, r))
    print(f"   theta = {th:.6f}: Kern: g = -3/2, t = theta/3 = {th / 3:.6f}, Rest ||d - S(t)|_Kern|| = {r_k:.2e};"
          f" Richtungen a=1..7: g = {sorted(set(round(r_[1], 9) for r_ in rows))}, G_Block prop. L8_Block max Rest {max(r_[2] for r_ in rows):.1e}, t' = {sorted(set(round(r_[3], 9) for r_ in rows))} (= -theta), max Rest ||d - S(t')|_Block|| = {max(r_[4] for r_ in rows):.2e}")
    # volle Matrix: gibt es ein einziges t mit d = S(t) auf S?
    best = min((nrm(d_of(th) - S_of(t)), t) for t in np.linspace(-7, 7, 140001))
    print(f"           volle 16x16: min_t ||d(theta) - S(t)|| = {best[0]:.3e} bei t = {best[1]:+.5f}  (Kern verlangt t = {th / 3:+.5f}, Richtungen t' = {-th:+.5f})")
print(f"   d(theta) ist ein S(t)? Kern: t = theta/3 (1/3-Faktor, G-Gewicht 3/2 gegen 1/2); Richtungen: t' = -theta (G|Richtung = +L8/2, entgegengesetzter Drehsinn).")

# ================= Schritt 3
print("\n=== Schritt 3: Zustandswirkungen M_k = J_B (auch X) und M_i = d(pi) ===")
def order(M, lim=64):
    P = np.eye(N)
    for n in range(1, lim + 1):
        P = P @ M.astype(float)
        if nrm(P - np.eye(N)) < 1e-10: return n
    return None
def nullity(M, lam):
    s = np.linalg.svd(M.astype(float) - lam * np.eye(N), compute_uv=False); return int(np.sum(s < 1e-9))
def K_of_t(t):
    c2 = np.cos(t) ** 2
    return np.inf if c2 < 1e-15 else 1 / (3 * c2)
def kern_rays(Mk, name):
    w, V = np.linalg.eig(Mk.astype(float)); out = []
    for k_ in range(2):
        if abs(w[k_].imag) < 1e-12:
            v = V[:, k_].real; t = np.arctan2(v[1], v[0]) % np.pi; out.append((w[k_].real, np.degrees(t)))
    return out
Mset = [("M_k = J_B", JB), ("M_k' = X = R8.C", XX), ("M_i = d(pi) (Auftrag, exp(-pi L8/2) = -L8)", dpi), ("M_i,w = d_w(pi) (k776-Konv., = +L8)", d_of(np.pi, -1))]
for nm, M in Mset:
    Mi_ = np.linalg.inv(M.astype(float))
    print(f"[{nm}]")
    print(f"   Ordnung (kleinstes n mit M^n = 1): {order(M)};  M^2 = +-1 ? M^2-1 Rest {mxf(M @ M - np.eye(N)):.1e}, M^2+1 Rest {mxf(M @ M + np.eye(N)):.1e}")
    print(f"   Konjugation: M C M^-1 = {'-C' if nrm(M @ Cf @ Mi_ + Cf) < 1e-10 else ('+C' if nrm(M @ Cf @ Mi_ - Cf) < 1e-10 else 'sonst')}  (Rest -C {nrm(M @ Cf @ Mi_ + Cf):.1e});  M J_B M^-1 = {'+J_B' if nrm(M @ JBf @ Mi_ - JBf) < 1e-10 else ('-J_B' if nrm(M @ JBf @ Mi_ + JBf) < 1e-10 else 'sonst')}  (Rest +J_B {nrm(M @ JBf @ Mi_ - JBf):.1e}, -J_B {nrm(M @ JBf @ Mi_ + JBf):.1e})")
    print(f"   Kernblock: {np.round(Kb(M), 6).tolist()};  reelle Eigenwerte des Kernblocks: {np.round(np.linalg.eigvals(Kb(M).astype(float)), 6).tolist()}")
    rays = kern_rays(Kb(M), nm)
    print(f"   invariante reelle Kernstrahlen (Eigenwert, Winkel t in Grad mod 180): {[(round(a, 6), round(b, 6)) for a, b in rays] if rays else 'KEINE'}")
    print(f"   Dimension reeller Eigenraeume auf S (16): Eigenwert +1: {nullity(M, 1)};  Eigenwert -1: {nullity(M, -1)};  Summe {nullity(M, 1) + nullity(M, -1)} von 16")
    print(f"   Wirkung auf Kernstrahl t (Grad): " + ", ".join(
        f"{tt:+.0f}->{np.degrees(np.arctan2(*(Kb(M).astype(float) @ np.array([np.cos(np.radians(tt)), np.sin(np.radians(tt))]))[::-1])):+.1f}" for tt in (0, 45, -45, 90, 30)))
print("K-Formel: K(t) = 1/(3 cos^2 t) (r63.1, v4_10_0_r62_r63/README.md:29; K = 2/3 <=> t = +-45 Grad; k614 definiert K nicht als Funktion des Kernwinkels, sondern als Fixpunktwert (1+sqrt(lA/lB))/3 des Flusses (k614_test_h386.py:222), K = 2/3 bei 1 gegen 1)")
print("K(t) fuer t = 0, +-45, 90 Grad:", {tt: (round(K_of_t(np.radians(tt)), 12) if np.isfinite(K_of_t(np.radians(tt))) else 'inf (cos t = 0)') for tt in (0, 45, -45, 90)})
print("Ersatzgroessen (gekennzeichnet; <C> = cos 2t, <J_B> = sin 2t, reelles Skalarprodukt im Kern):")
for tt in (0, 45, -45, 90):
    t = np.radians(tt); v = np.zeros(N); v[0] = np.cos(t); v[8] = np.sin(t)
    print(f"   t = {tt:+4d}: <C> = {v @ Cf @ v:+.6f} (cos 2t = {np.cos(2 * t):+.6f}); <J_B> = {v @ JBf @ v:+.6f} (sin 2t = {np.sin(2 * t):+.6f}); <X> = {v @ XX.astype(float) @ v:+.6f}")
print("K auf den invarianten Kernstrahlen von M_k (J_B, X): t = +45 (Eigenwert +1) und t = -45 (Eigenwert -1):", round(K_of_t(np.radians(45)), 12), round(K_of_t(np.radians(-45)), 12))
print("K auf Bildern des 45-Grad-Strahls unter d(pi/2): t = 0 ->", round(K_of_t(0.0), 12), "; unter d(pi): t = -45 ->", round(K_of_t(np.radians(-45)), 12), "(Strahl nicht fix: -45 != 45 mod 180)")

# ================= Schritt 4
print("\n=== Schritt 4: Lesart LK (e0 = CC, e8 = AA): B+- = (e0 +- e8)/sqrt2 ===")
Bp = np.array([1, 1]) / np.sqrt(2); Bm = np.array([1, -1]) / np.sqrt(2); Bb = np.column_stack([Bp, Bm])
for nm, Mk in (("M_k = J_B|Kern", Kb(JB)), ("X|Kern", Kb(XX)), ("M_i = d(pi)|Kern (Auftrag: -L8)", Kb(dpi)), ("M_i,w = d_w(pi)|Kern (+L8)", Kb(d_of(np.pi, -1)))):
    Mb = Bb.T @ Mk.astype(float) @ Bb
    print(f"   {nm}: in (CC,AA)-Basis {np.round(Mk, 6).tolist()}; in B+-Basis {np.round(Mb, 6).tolist()}")
Mk_ = Kb(JB).astype(float)
print(f"   M_k B+ = +B+: Rest {nrm(Mk_ @ Bp - Bp):.1e};  M_k B- = -B-: Rest {nrm(Mk_ @ Bm + Bm):.1e}  => diag(+1,-1) in B+-Basis (k778 P8): Rest {nrm(Bb.T @ Mk_ @ Bb - np.diag([1., -1.])):.1e}")
print(f"   B+- sind genau die Kernstrahlen bei +45 / -45 Grad (invariante Strahlen von M_k): B+ Winkel {np.degrees(np.arctan2(Bp[1], Bp[0])):.1f}, B- Winkel {np.degrees(np.arctan2(Bm[1], Bm[0])):.1f} (= {np.degrees(np.arctan2(Bm[1], Bm[0])) % 180:.1f} mod 180)")
print(f"   k778 M = sx in (CC,AA) = J_B|Kern: Rest {nrm(Mk_ - sx):.1e}")
print(f"   M_i = d(pi)|Kern in B+-Basis ist nicht diagonal (ordnet B+ -> B-): d(pi) B+ = {np.round(Kb(dpi) @ Bp, 6).tolist()} ( = B- ? Rest {nrm(Kb(dpi) @ Bp - Bm):.1e}),  d(pi) B- = {np.round(Kb(dpi) @ Bm, 6).tolist()} ( = -B+ ? Rest {nrm(Kb(dpi) @ Bm + Bp):.1e})")
print("   e0 = CC und e8 = AA: M_k tauscht sie (M_k e0 = e8); M_i = -L8: e0 -> -e8, e8 -> +e0 (Auftrag-Konvention).")

# ================= Schritt 6
print("\n=== Schritt 6: Kopien-Tripel als reelle Formen von C^7 (Phase alpha), Bild unter J_B, X, C, d(pi), d(pi/2) ===")
print("Definition der Kopien (Fundstelle): sources/research/parts/v4100-post-release-layers.tex:12438-12447 (r82.9, H290): Kern span{1,e8} = C (e8 = i), 14 Richtungen = C^7, (a,b) <-> a + i b, u_alpha(p) = e^{i alpha} p;")
print("   (a) 'the copies of r76 are the real forms e^{i theta} R^7 at theta = k pi/3' (Zeile 12447). Auf den Richtungen gilt L8 e_a = -e_(a+8), also i = -L8 auf den Richtungen (G = -i/2 = +L8/2 dort, G = -3i/2 = -3/2 L8 auf dem Kern -> i = +L8 auf dem Kern).")
print("   Hier: F_alpha = {exp(alpha L8) v : v in span{e1..e7}} (Auftrag); die Papier-Phase ist alpha_paper = -alpha (i = -L8 auf den Richtungen). Beide Zuordnungen werden gezeigt.")
def Fbasis(alpha):
    return np.column_stack([np.cos(alpha) * E[:, a] + np.sin(alpha) * L8[:, a] for a in range(1, 8)]).astype(float)
def phase_of_image(M, alpha):
    """Bildform M F_alpha; liefert (Phase beta in Grad mod 180 falls Bildform = F_beta, sonst None), Leck, Projektor-Rest"""
    W = M.astype(float) @ Fbasis(alpha)
    angs = []; leck = 0.0
    for a in range(1, 8):
        u, w = E[:, a].astype(float), L8[:, a].astype(float)   # w = L8 e_a
        col = W[:, a - 1]
        x, y = u @ col, w @ col
        leck = max(leck, nrm(col - x * u - y * w))
        angs.append(np.degrees(np.arctan2(y, x)) % 180)       # Bild in Plane a: Linie x u + y L8 e_a
    angs = np.array(angs)
    beta = angs[0]
    spread = max(abs(((a_ - beta + 90) % 180) - 90) for a_ in angs)
    Q, _ = np.linalg.qr(W); Qb, _ = np.linalg.qr(Fbasis(np.radians(beta)))
    prj = nrm(Q @ Q.T - Qb @ Qb.T)
    return beta, leck, spread, prj
def check_set(name, trip, ops):
    print(f"--- Tripel {name} = {trip} Grad (Auftrag-Phase alpha: F_alpha = exp(alpha L8) R^7) ---")
    for on, M in ops:
        res = []
        for al in trip:
            b, leck, spread, prj = phase_of_image(M, np.radians(al))
            res.append((al, b, leck, spread, prj))
        bs = [r[1] for r in res]
        is_form = all(r[2] < 1e-10 and r[3] < 1e-8 and r[4] < 1e-10 for r in res)
        imset = sorted(round(float(b % 180), 6) for b in bs)
        tset = sorted(a % 180 for a in trip)
        inv = is_form and all(any(abs(((b - t_ + 90) % 180) - 90) < 1e-6 for t_ in tset) for b in bs)
        print(f"   {on:26s}: " + ", ".join(f"{r[0]:g} -> {r[1]:.4f}" for r in res) + f"  (Bildform = F_beta: {is_form}; max Leck {max(r[2] for r in res):.1e}, max Projektor-Rest {max(r[4] for r in res):.1e}); Bildmenge {imset}  Tripel als Menge invariant: {inv}")
ops6 = [("J_B", JB), ("X = R8.C", XX), ("C", C), ("d(pi) = -L8 (M_i)", dpi), ("d(pi/2)", dpi2), ("d_w(pi) = +L8", d_of(np.pi, -1))]
for nm_, tr in (("{0,60,120}", [0, 60, 120]), ("{30,90,150}", [30, 90, 150]), ("{15,75,135}", [15, 75, 135])):
    check_set(nm_, tr, ops6)
print("\n--- Dieselben Tripel in Papier-Phase alpha_p (F = e^{i alpha_p} R^7 mit i = -L8 auf den Richtungen, also alpha = -alpha_p); Bildphasen ebenfalls in alpha_p (= -beta) ---")
for nm_, tr in (("{0,60,120}", [0, 60, 120]), ("{30,90,150}", [30, 90, 150]), ("{15,75,135}", [15, 75, 135])):
    print(f"--- Tripel {nm_} (Papier-Phase) ---")
    for on, M in ops6:
        res = [(ap, (-phase_of_image(M, np.radians(-ap))[0]) % 180) for ap in tr]
        imset = sorted(round(float(b), 6) for _, b in res); tset = sorted(float(a % 180) for a in tr)
        inv = all(any(abs(((b - t_ + 90) % 180) - 90) < 1e-6 for t_ in tset) for _, b in res)
        print(f"   {on:26s}: " + ", ".join(f"{a:g} -> {b:.4f}" for a, b in res) + f";  Bildmenge {imset}; Tripel als Menge invariant: {inv}")
print("\nAnalytisch (Kontrolle gegen obige Zahlen): C: alpha -> -alpha; J_B: alpha -> 90 - alpha; d(pi) = -L8: alpha -> alpha + 90; d(pi/2): alpha -> alpha - 45 (jeweils mod 180, Auftrag-Phase; Paper-Phase mit umgekehrtem Vorzeichen).")
print("Zusatz: Wirkung von X = R8.C auf alpha (numerisch oben) und Einzelwerte fuer k*pi/3-Tripel in Papier-Phase = -alpha: Mengen {0,60,120}, {30,90,150} sind unter alpha -> -alpha invariant, {15,75,135} geht auf {165,105,45} = {45,105,165} ueber.")
print("\nFERTIG")
