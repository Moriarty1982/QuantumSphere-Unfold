# k515 (H298): Grund fuer die Lage der Generationen. Paritaeten, ungerade Kernwoerter, allgemeine Lage, Abschluss, Nullteiler.
# Aufruf: python3 k515_test_h298.py > k515_out.txt   (Vorab-Notiz: Vorab_H298_Lage_Grund.md)
import itertools
import numpy as np
from scipy.optimize import minimize

def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):                                       # Wandprodukt (Cayley-Dickson), rekursiv, wie k510
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
def basis(i): v = np.zeros(16); v[i] = 1.0; return v
TT = np.array([[mul_rek(basis(i), basis(j)) for j in range(16)] for i in range(16)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
rng = np.random.default_rng(515)
for _ in range(20):
    _x, _y = rng.normal(size=16), rng.normal(size=16); assert np.allclose(mul(_x, _y), mul_rek(_x, _y))
e = [basis(i) for i in range(16)]; E8 = e[8]
def Lm(x): return np.tensordot(x, TT, 1).T               # L(x) y = x y
def Rm(x): return np.einsum('ijk,j->ki', TT, x)          # R(x) y = y x
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
Gm = -0.5 * Lm(E8) - Rm(E8)
def kern(x): return float(np.hypot(x[0], x[8]))
def oc(v7):                                              # Vektor in Im O (7 Zahlen) -> 16 Komponenten
    x = np.zeros(16); x[1:8] = v7; return x
def cross(a, b): return 0.5 * (mul(a, b) - mul(b, a))
def phi3(a, b, c): return float(np.dot(cross(a, b), c))
def unit(v): return v / np.linalg.norm(v)
PHI = 0.0395773; D = np.pi / 12

def jab(a, b): M = np.zeros((3, 3), complex); M[a, b] = 1j; M[b, a] = -1j; return M
EDGES = [(0, 1), (1, 2), (0, 2)]; J = [jab(*ed) for ed in EDGES]
CF = {}
for x in range(3):
    for y in range(3):
        if x == y: continue
        Cm = J[x] @ J[y] - J[y] @ J[x]
        CF[(x, y)] = [np.real(np.trace((1j * J[g]).conj().T @ Cm)) / 2.0 for g in range(3)]
def fields(delta, trip): return [u(2 * np.pi * k / 3 - delta, trip[k]) for k in range(3)]
def currents(U): return [0.5 * (mul(U[a], U[b]) - mul(U[b], U[a])) for (a, b) in EDGES]
def resid(delta, trip, sigma):
    """Pruefgleichung aus H293: [sY_e, sY_f] = lam c s (2G) Y_g; relativer Rest, lam, |L|."""
    Y = currents(fields(delta, trip)); Ls, Rs = [], []
    for (x, y), coef in CF.items():
        Ls.append(mul(Y[x], Y[y]) - mul(Y[y], Y[x])); Rs.append(sigma * sum(c * 2 * (Gm @ Y[g]) for g, c in enumerate(coef)))
    Ls, Rs = np.array(Ls), np.array(Rs); nL = np.sum(Ls ** 2)
    if nL < 1e-20 or np.sum(Rs ** 2) < 1e-20: return 1.0, 0.0, 0.0
    lam = np.sum(Ls * Rs) / np.sum(Rs * Rs)
    return float(np.sqrt(np.sum((Ls - lam * Rs) ** 2) / nL)), float(lam), float(np.sqrt(nL))
def loes(delta, trip):
    return [sg for sg in (1, -1) if resid(delta, trip, sg)[0] < 1e-9 and resid(delta, trip, sg)[1] > 0]

def idx(v): k = int(np.argmax(np.abs(v))); return k, int(np.sign(v[k]))
k12, s12 = idx(mul(e[1], e[2]))
N3 = (e[1], e[2], e[4]); G3 = (e[1], e[2], s12 * e[k12])
def zw(chi): return (e[1], e[2], np.cos(np.radians(chi)) * s12 * e[k12] + np.sin(np.radians(chi)) * e[4])
print("=" * 110); print("H298 (k515)  Grund fuer die Lage der Generationen"); print("=" * 110)

print("\nT0 (Kontrolle H293): loesende sigma bei delta = pi/12")
print(f"  (N) e1, e2, e4: {loes(D, N3)};  (G) e1, e2, e1e2 = {'+' if s12 > 0 else '-'}e{k12}: {loes(D, G3)}")

# ---------------------------------------------------------------- T1
print("\nT1 (nicht blind): Paritaets-Satz")
def is_aut(P8):
    P = np.zeros((16, 16)); P[:8, :8] = P8; P[8:, 8:] = P8
    lhs = np.einsum('kc,ijc->ijk', P, TT); rhs = np.einsum('ai,bj,abk->ijk', P, P, TT)
    return float(np.abs(lhs - rhs).max())
print("  (a) Vorzeichen-Automorphismen s_i = (-1)^(c.i), c in F_2^3 (Index-XOR), auf beiden Haelften gleich:")
tab = []
for c in range(8):
    s = np.array([(-1) ** bin(c & i).count('1') for i in range(8)], float)
    d = is_aut(np.diag(s)); tab.append((c, [int(s[1]), int(s[2]), int(s[4])], [int(s[3]), int(s[6]), int(s[5])], int(s[7]), d))
for c, f, y, f4, d in tab:
    print(f"     c = {c:03b}: Felder (e1, e2, e4) {f}; Stroeme (e3 = Y01, e6 = Y12, e5 = Y02) {y}; vierte e7 {f4:+d}; Automorphismus-Defekt {d:.0e}")
print("     Ladungen in F_2^3 (Bit a = ungerade unter P_a): Feld a = Einheitsvektor, Strom ab = Summe zweier, vierte = (1,1,1), Kern = 0")
allflip = [t for t in tab if t[1] == [-1, -1, -1]]
print(f"     gemeinsame Paritaet P (alle drei Felder -1): c = {allflip[0][0]:03b}; Stroeme {allflip[0][2]}, vierte {allflip[0][3]:+d}")
print("     (G) e1, e2, e3: Vorzeichenmuster der acht Automorphismen auf (e1, e2, e3): "
      + str(sorted({(int((-1) ** bin(c & 1).count('1')), int((-1) ** bin(c & 2).count('1')), int((-1) ** bin(c & 3).count('1'))) for c in range(8)})))
print("  (b) phi_3 = <n0 x n1, n2>: (N) %.3f, (G) %.3f, Zwischenlagen chi = 15, 45, 75: %s" % (
    phi3(*N3), phi3(*G3), ", ".join(f"{phi3(*zw(c)):.4f}" for c in (15, 45, 75))))
def build_P(n0, n1, n2):
    """Konstruktion aus der Beweisskizze: H = span{1, q, r, qr}, alle n_k senkrecht auf H; P = +1 auf H, -1 auf H-senkrecht."""
    a = unit(n0); b = unit(n1 - np.dot(n1, a) * a); q = unit(cross(a, b))
    Bh0 = np.array([a, b, q]); m = n2 - Bh0.T @ (Bh0 @ n2); qm = mul(q, m)
    forb = [a, b, q] + ([unit(m), unit(qm)] if np.linalg.norm(m) > 1e-12 else [])
    while True:
        r = oc(rng.normal(size=7))
        for f in forb: r = r - np.dot(r, f) * f
        for f in forb: r = r - np.dot(r, f) * f
        if np.linalg.norm(r) > 1e-3: r = unit(r); break
    H = np.array([e[0], q, r, mul(q, r)]); P = 2 * H.T @ H - np.eye(16)
    return P[:8, :8]
defA, defF, gram = [], [], []
for _ in range(200):
    n0 = oc(unit(rng.normal(size=7))); n1 = oc(unit(rng.normal(size=7))); q = cross(n0, n1)
    n2 = oc(rng.normal(size=7)); n2 = unit(n2 - np.dot(n2, q) * q / np.dot(q, q))
    P8 = build_P(n0, n1, n2); P = np.zeros((16, 16)); P[:8, :8] = P8; P[8:, 8:] = P8
    defA.append(is_aut(P8)); defF.append(max(np.abs(P @ n + n).max() for n in (n0, n1, n2)))
    gram.append(max(abs(np.dot(n0, n1)), abs(np.dot(n0, n2)), abs(np.dot(n1, n2))))
print(f"  (c) 200 nicht orthonormale Tripel mit phi_3 = 0 (groesster Paar-Kosinus im Mittel {np.mean(gram):.2f}): "
      f"groesster Automorphismus-Defekt {max(defA):.1e}, groesster Fehler von P n_k = -n_k {max(defF):.1e}")
def minflip(trip, starts=6):
    """kleinster Wert von sum_k |Projektion von n_k auf Im H|^2 ueber Quaternion-Algebren H (ungerade unter P verlangt 0)."""
    def f(p):
        q = unit(oc(p[:7])); r = oc(p[7:]); r = unit(r - np.dot(r, q) * q); H = np.array([q, r, mul(q, r)])
        return float(sum(np.sum((H @ n) ** 2) for n in trip))
    return min(minimize(f, rng.normal(size=14), method='BFGS').fun for _ in range(starts))
vals = []
for _ in range(200):
    trip = tuple(oc(unit(rng.normal(size=7))) for _ in range(3)); vals.append((abs(phi3(*trip)), minflip(trip)))
vals = np.array(vals); ratio = vals[:, 1] / vals[:, 0] ** 2
print(f"  (d) 200 Zufallstripel mit phi_3 != 0: kleinster Abstand zur Paritaet (Suche ueber H, 6 Starts): min {vals[:, 1].min():.2e}, "
      f"|phi_3| dabei {vals[np.argmin(vals[:, 1]), 0]:.3f}; Verhaeltnis Abstand / phi_3^2 zwischen {ratio.min():.3f} und {ratio.max():.3f}")
print(f"      Kontrolle: derselbe Sucher an (N): {minflip(N3):.1e}; an (G): {minflip(G3):.3f}; Zwischenlage 45: {minflip(zw(45)):.3f}")
# Einzel-Paritaeten: P_a n_a = -n_a, P_a n_b = +n_b verlangt n_a senkrecht n_b (Eigenraeume); Probe an einem schiefen Tripel mit phi_3 = 0
def minsingle(trip, a, starts=6):
    def f(p):
        q = unit(oc(p[:7])); r = oc(p[7:]); r = unit(r - np.dot(r, q) * q); H = np.array([q, r, mul(q, r)])
        out = 0.0
        for k, n in enumerate(trip):
            pr = H.T @ (H @ n)
            out += float(np.sum(pr ** 2)) if k == a else float(np.sum((n - pr) ** 2))
        return out
    return min(minimize(f, rng.normal(size=14), method='BFGS').fun for _ in range(starts))
cs = 0.3; sk = (e[1], cs * e[1] + np.sqrt(1 - cs ** 2) * e[2], e[4])
print(f"      Einzel-Paritaet P_0 (n0 ungerade, n1 und n2 gerade): Abstand an (N) {minsingle(N3, 0):.1e}; an (G) {minsingle(G3, 0):.3f}; "
      f"an schiefem Tripel (cos = 0,3, phi_3 = {phi3(*sk):.2f}) {minsingle(sk, 0):.3f} (erwartet cos^2-artig > 0)")

# ---------------------------------------------------------------- T2
print("\nT2 (Kontrolle, Umfang blind): groesster Kernanteil aller Woerter (alle Klammerungen) in U0, U1, U2")
def words(U, dmax):
    W = {1: np.array(U)}
    for d in range(2, dmax + 1):
        parts = [np.einsum('ni,mj,ijk->nmk', W[i], W[d - i], TT).reshape(-1, 16) for i in range(1, d)]
        W[d] = np.concatenate(parts)
    return W
c3 = 0.4
skew0 = (e[1], unit(c3 * e[1] + e[2]), unit(0.3 * e[1] + 0.2 * e[2] + e[4]))          # phi_3 = 0, nicht orthonormal
skew1 = (e[1], unit(c3 * e[1] + e[2]), unit(0.3 * e[1] + 0.5 * s12 * e[k12] + e[4]))  # phi_3 != 0
CASES = {"(N)": N3, "(G)": G3, "chi 15": zw(15), "chi 45": zw(45), "chi 75": zw(75), "schief, phi_3 = 0": skew0, "schief, phi_3 != 0": skew1}
for name, trip in CASES.items():
    row = []
    for dl, lab in ((D, "Baum"), (D - PHI, "gemessen")):
        W = words(fields(dl, trip), 7 if name in ("(N)", "(G)") else 5)
        row.append(lab + ": " + ", ".join(f"Grad {d}: {np.hypot(W[d][:, 0], W[d][:, 8]).max():.2e}" for d in sorted(W) if d % 2 == 1 and d > 1)
                   + "; gerade " + ", ".join(f"{d}: {np.hypot(W[d][:, 0], W[d][:, 8]).max():.3f}" for d in sorted(W) if d % 2 == 0))
    print(f"  {name:20s} phi_3 = {phi3(*trip):+.3f} | " + " | ".join(row))
W = words(fields(D, N3), 7); n = {d: len(W[d]) for d in W}
print(f"  Anzahl Woerter je Grad: {n}")
# phasenabhaengige Kernwoerter gerader Ordnung in (N): niedrigster Grad, bei dem der Kern von delta abhaengt
for name, trip in (("(N)", N3), ("(G)", G3)):
    WA = words(fields(D, trip), 6); WB = words(fields(D + 0.2, trip), 6)
    dep = {d: float(np.abs(np.hypot(WA[d][:, 0], WA[d][:, 8]) * 0 + np.abs(WA[d][:, [0, 8]] - WB[d][:, [0, 8]]).max(axis=1)).max()) for d in WA}
    print(f"  {name}: groesste Aenderung des Kerns bei delta -> delta + 0,2 je Grad: " + ", ".join(f"{d}: {v:.3f}" for d, v in dep.items()))

# ---------------------------------------------------------------- T3
print("\nT3 (blind): Pruefgleichung in allgemeiner Lage (nicht orthonormal)")
grid = np.radians(np.arange(0, 360, 0.25))
def best(trip):
    out = (9.0, 0.0, 0, 0.0)
    for sg in (1, -1):
        for d in grid:
            r, lam, nL = resid(d, trip, sg)
            if lam > 0 and r < out[0]: out = (r, float(np.degrees(d)), sg, lam)
    return out
print("  (a) Scharen: kleinster Rest ueber delta (Raster 0,25 Grad) und sigma, mit lambda > 0")
for psi in (90, 85, 75, 60):
    n1 = np.cos(np.radians(psi)) * e[1] + np.sin(np.radians(psi)) * e[2]
    for lab, n2 in (("dritte wie (N): e4", e[4]), ("dritte wie (G): e1e2", s12 * e[k12])):
        t = (e[1], n1, n2); b = best(t)
        print(f"     Winkel(n0, n1) = {psi:2d} Grad, {lab:22s}: phi_3 = {phi3(*t):+.3f}, Rest {b[0]:.3e} bei delta {b[1]:g}, sigma {b[2]:+d}, lambda {b[3]:.4f}")
odd = [e[4], e[5], e[6], e[7]]                           # ungerader Raum zur Quaternion-Algebra (1, e1, e2, e3)
for c in (0.0, 0.1, 0.3, 0.5):
    Gr = np.full((3, 3), c); np.fill_diagonal(Gr, 1.0); Lc = np.linalg.cholesky(Gr)
    t = tuple(sum(Lc[k, j] * odd[j] for j in range(3)) for k in range(3)); b = best(t)
    print(f"     gleichwinklig im ungeraden Raum, Paar-Kosinus {c:.1f}: phi_3 = {phi3(*t):+.3f}, Rest {b[0]:.3e} bei delta {b[1]:g}, sigma {b[2]:+d}, lambda {b[3]:.4f}")
print("  (b) 300 Zufallstripel, je lokale Minimierung des Rests ueber Tripel und delta (BFGS, je zwei Laeufe mit sigma = +1 und -1 im Ansatz)")
def par2trip(p): return tuple(oc(unit(p[7 * k: 7 * k + 7])) for k in range(3))
def obj(p, sg):
    r, lam, nL = resid(p[21], par2trip(p), sg)
    return r ** 2 + (0.0 if nL > 0.3 else (0.3 - nL) ** 2 * 10)   # Strafe nur gegen entartete Tripel (Stroeme -> 0); Vorzeichen von lambda wird danach ausgewertet
found = []
for it in range(300):
    p0 = np.concatenate([rng.normal(size=21), [rng.uniform(0, 2 * np.pi)]])
    for sg in (1, -1):
        res = minimize(obj, p0, args=(sg,), method='BFGS', options={'maxiter': 400, 'gtol': 1e-10})
        t = par2trip(res.x); r, lam, nL = resid(res.x[21], t, sg)
        g = sorted(abs(float(np.dot(t[a], t[b]))) for a, b in EDGES)
        seff = sg * np.sign(lam) * np.sign(np.sin(6 * res.x[21]))        # Vorzeichen in sigma lambda = seff 2 sin(6 delta), lambda > 0 gelesen
        found.append((r, seff, abs(lam), nL, g[2], abs(phi3(*t)), float(np.degrees(res.x[21]) % 30)))
found = np.array(found); sol = found[found[:, 0] < 1e-7]
rest = found[found[:, 0] >= 1e-7]
print(f"     Laeufe: {len(found)}; Loesungen (Rest < 1e-7): {len(sol)}; uebrige Minima: {len(rest)}" + (f", ihr Rest zwischen {rest[:, 0].min():.3f} und {rest[:, 0].max():.3f}" if len(rest) else ""))
if len(sol):
    print(f"     Loesungen: groesster Paar-Kosinus max {sol[:, 4].max():.2e}; |phi_3| nahe 0: {int(np.sum(sol[:, 5] < 1e-4))}, nahe 1: {int(np.sum(sol[:, 5] > 1 - 1e-4))}, "
          f"dazwischen: {int(np.sum((sol[:, 5] >= 1e-4) & (sol[:, 5] <= 1 - 1e-4)))}")
    print(f"     delta mod 30 Grad: min {sol[:, 6].min():.4f}, max {sol[:, 6].max():.4f}; lambda: min {sol[:, 2].min():.4f}, max {sol[:, 2].max():.4f}")
    for lab, msk in (("|phi_3| ~ 0", sol[:, 5] < 1e-4), ("|phi_3| ~ 1", sol[:, 5] > 1 - 1e-4)):
        if msk.any(): print(f"     {lab}: Vorzeichen l in sigma lambda = l 2 sin(6 delta): +1 in {int(np.sum(sol[msk][:, 1] > 0))}, -1 in {int(np.sum(sol[msk][:, 1] < 0))} Faellen")
    mid = sol[(sol[:, 5] >= 1e-4) & (sol[:, 5] <= 1 - 1e-4)]
    for row in mid[:8]: print(f"     dazwischen: Rest {row[0]:.1e}, sigma {row[1]:+.0f}, lambda {row[2]:.4f}, Paar-Kosinus {row[4]:.3f}, |phi_3| {row[5]:.4f}")

# ---------------------------------------------------------------- T4
print("\nT4 (blind): Wirkung der Stroeme auf die Felder am Baum; Operatoren L(Y), R(Y), ad(Y)")
def sub(vs):                                             # Orthonormalbasis des Spanns (SVD; Lauf 1 nahm faelschlich die ersten Spalten einer QR-Zerlegung)
    Uu, S, _ = np.linalg.svd(np.array(vs).T, full_matrices=False); return Uu[:, S > 1e-9]
def weight(x, Q): return float(np.sum((Q.T @ x) ** 2))
def cl(n): return [n, mul(n, E8)]                       # komplexe Gerade C n
for name, trip in (("(N)", N3), ("(G)", G3)):
    U = fields(D, trip); Y = currents(U); n3 = mul(mul(trip[0], trip[1]), trip[2])
    spaces = {"Kern": sub([e[0], E8]), "Felder (reell)": sub(U), "Feld-Geraden (komplex)": sub(sum([cl(t) for t in trip], [])),
              "Strom-Geraden (komplex)": sub(sum([cl(mul(trip[a], trip[b])) for a, b in EDGES], []))}
    if abs(n3[0]) < 0.5: spaces["vierte Gerade (komplex)"] = sub(cl(n3))
    print(f"  {name}: <Y_ab, U_c> reell: " + ", ".join(f"{np.dot(Y[i], U[3 - a - b]):+.4f}" for i, (a, b) in enumerate(EDGES)))
    for opn, op in (("L", Lm), ("R", Rm), ("ad", lambda y: Lm(y) - Rm(y))):
        O = [op(y) for y in Y]
        M = [np.array([[np.dot(U[b], Oi @ U[a]) for a in range(3)] for b in range(3)]) for Oi in O]
        lk = {}
        for i, (a, b) in enumerate(EDGES):
            c = 3 - a - b; v = O[i] @ U[c]
            for sn, Q in spaces.items(): lk[sn] = lk.get(sn, 0.0) + weight(v, Q) / 3
            lk["Norm^2"] = lk.get("Norm^2", 0.0) + float(v @ v) / 3
        rot = [M[i][b, a] for i, (a, b) in enumerate(EDGES)]; rotb = [M[i][a, b] for i, (a, b) in enumerate(EDGES)]
        rr = {}
        for sg in (1, -1):
            for dom, vecs in (("Felder", U), ("ganz S", e)):
                Ls, Rs = [], []
                for (x, y), coef in CF.items():
                    C = O[x] @ O[y] - O[y] @ O[x]; Rr = sg * sum(cc * op(2 * (Gm @ Y[g])) for g, cc in enumerate(coef))
                    Ls.append(np.array([C @ v for v in vecs])); Rs.append(np.array([Rr @ v for v in vecs]))
                Ls, Rs = np.array(Ls), np.array(Rs); lam = np.sum(Ls * Rs) / max(np.sum(Rs * Rs), 1e-30)
                rr[(sg, dom)] = (float(np.sqrt(np.sum((Ls - lam * Rs) ** 2) / np.sum(Ls ** 2))) if np.sum(Ls ** 2) > 1e-20 else 0.0, float(lam))
        print(f"     {opn:2s}: <U_b, rho(Y_ab) U_a> = {np.round(rot, 4)}, <U_a, rho(Y_ab) U_b> = {np.round(rotb, 4)}; rho(Y_ab) U_c: "
              + ", ".join(f"{k} {v:.3f}" for k, v in lk.items()))
        print("         Operator-Gleichung, relativer Rest (lambda): " + "; ".join(f"sigma {sg:+d} auf {dom}: {v[0]:.3f} ({v[1]:+.3f})" for (sg, dom), v in rr.items()))

# ---------------------------------------------------------------- T5
print("\nT5 (Gegenkandidaten, Erwartung notiert): Abschluss")
def gen_dim(vs, rounds=6):
    Bq = sub(vs)
    for _ in range(rounds):
        new = [mul(Bq[:, i], Bq[:, j]) for i in range(Bq.shape[1]) for j in range(Bq.shape[1])]
        B2 = sub(list(Bq.T) + new)
        if B2.shape[1] == Bq.shape[1]: break
        Bq = B2
    return Bq.shape[1]
def closure_rest(vs):
    Q = sub(vs); out = 0.0
    for i in range(Q.shape[1]):
        for j in range(Q.shape[1]):
            p = mul(Q[:, i], Q[:, j]); out = max(out, float(np.linalg.norm(p - Q @ (Q.T @ p))))
    return Q.shape[1], out
for name, trip in CASES.items():
    row = []
    for dl in (0.0, D, D - PHI, np.pi / 6):
        U = fields(dl, trip); Y = currents(U); d1, r1 = closure_rest([e[0], E8] + U); d2, r2 = closure_rest([e[0], E8] + U + Y)
        row.append(f"delta {np.degrees(dl):6.3f}: erzeugt {gen_dim(U):2d}; Spann Kern+Felder dim {d1} Rest {r1:.3f}; +Stroeme dim {d2} Rest {r2:.3f}")
    print(f"  {name:20s} " + " | ".join(row))
for name, trip in (("(N)", N3), ("(G)", G3)):
    U = fields(D, trip); w = mul(mul(U[0], U[1]), U[2]); w2 = mul(U[0], mul(U[1], U[2]))
    print(f"  (c) {name}: (U0U1)U2 Kernanteil {kern(w):.4f}, Kernwinkel {np.degrees(np.arctan2(w[8], w[0])):+.2f} Grad; U0(U1U2): {kern(w2):.4f}, {np.degrees(np.arctan2(w2[8], w2[0])):+.2f} Grad; "
          f"Assoziator-Norm {np.linalg.norm(w - w2):.4f}")
print(f"      Gewichte von G: auf dem Kern {np.round(np.linalg.eigvals(Gm[np.ix_([0, 8], [0, 8])]).imag, 3)}, auf einer Richtung {np.round(np.linalg.eigvals(Gm[np.ix_([1, 9], [1, 9])]).imag, 3)}")

# ---------------------------------------------------------------- T6
print("\nT6 (blind): Nullteiler. Summenfeld F = U0 + U1 + U2 am Baum; Annihilatoren und ihre Lage")
def null(M, tol=1e-9):
    Uu, S, Vt = np.linalg.svd(M); return Vt[S < tol].T, S
for name, trip in (("(N)", N3), ("(G)", G3), ("chi 45", zw(45)), ("schief, phi_3 = 0", skew0)):
    U = fields(D, trip); F = U[0] + U[1] + U[2]; Y = currents(U)
    n3 = mul(mul(trip[0], trip[1]), trip[2]); n3 = n3 - n3[0] * e[0] - n3[8] * e[8]
    spaces = {"Kern": sub([e[0], E8]), "Feld-Geraden": sub(sum([cl(t) for t in trip], [])),
              "Strom-Geraden": sub(sum([cl(cross(trip[a], trip[b])) for a, b in EDGES], []))}
    if np.linalg.norm(n3) > 1e-6: spaces["vierte Gerade"] = sub(cl(unit(n3)))
    out = []
    for lab, M in (("links (F y = 0)", Lm(F)), ("rechts (y F = 0)", Rm(F))):
        Nn, S = null(M)
        ws = {k: (sum(weight(Nn[:, i], Q) for i in range(Nn.shape[1])) / max(Nn.shape[1], 1)) for k, Q in spaces.items()}
        out.append(f"{lab}: Dimension {Nn.shape[1]}, mittlere Anteile " + ", ".join(f"{k} {v:.3f}" for k, v in ws.items()) + f", Rest {1 - sum(ws.values()):.3f}")
    print(f"  {name:18s} q(F) = |sum e^(2 i theta)| -> kleinster Singulaerwert von L(F): {null(Lm(F))[1].min():.1e} | " + " | ".join(out))
print("  Nullteiler im reellen Spann der Felder und der Stroeme (kleinster Singulaerwert von L(sum a_k X_k)):")
for name, trip in (("(N)", N3), ("(G)", G3)):
    U = fields(D, trip); Y = currents(U); row = []
    for lab, X in (("Felder", U), ("Stroeme", Y)):
        sv = {a: null(Lm(sum(ai * xi for ai, xi in zip(a, X))))[1].min() for a in itertools.product((1, -1), repeat=3) if a[0] == 1}
        rnd = min(null(Lm(sum(ai * xi for ai, xi in zip(unit(rng.normal(size=3)), X))))[1].min() for _ in range(200))
        row.append(f"{lab}: Vorzeichen-Summen {', '.join(f'{v:.0e}' for v in sv.values())}; 200 Zufallsgewichte min {rnd:.3f}")
    print(f"     {name}: " + " | ".join(row))
    # liegen Nullteiler-Paare ganz im System? Produkt F * (Summe der Stroeme mit Vorzeichen)
    F = sum(U); prod = [np.linalg.norm(mul(F, sum(ai * yi for ai, yi in zip(a, Y)))) for a in itertools.product((1, -1), repeat=3)]
    print(f"     {name}: |F * (+-Y01 +-Y12 +-Y02)| ueber die 8 Vorzeichen: " + ", ".join(f"{p:.3f}" for p in prod))

# ---------------------------------------------------------------- T7
print("\nT7 (nicht blind, Bericht): Feld und Strom gegen Im- und Re-Baum")
dI, dR = D - PHI, np.pi / 6 - PHI
print(f"  Baum: 2 delta_Im = {np.degrees(2 * D):.4f} Grad = delta_Re = 30 Grad.  Registerpunkt: 2 delta_Im = {np.degrees(2 * dI):.4f}, delta_Re = {np.degrees(dR):.4f}, "
      f"Unterschied {np.degrees(dR - 2 * dI):.4f} Grad = phi = {np.degrees(PHI):.4f} Grad")
for name, trip in (("(N)", N3), ("(G)", G3)):
    U = fields(D, trip); Y = currents(U); c = 2
    V = u(2 * np.pi * c / 3 + np.pi / 6, mul(trip[0], trip[1]))
    print(f"  {name}: Strom Y01 gegen ein Feld mit Phase 2 pi 2/3 + pi/6 auf n0 n1: Abweichung {np.abs(Y[0] - V).max():.1e}; reelles Skalarprodukt mit U2: {np.dot(Y[0], U[2]):+.4f}")
print("\nFertig.")
