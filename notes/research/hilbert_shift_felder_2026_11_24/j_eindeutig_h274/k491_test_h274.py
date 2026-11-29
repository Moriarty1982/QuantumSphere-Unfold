"""k491 (Test H274): Eindeutigkeit der Involution J = -L(e8)R(e8) von OP2 und Schur-Komplement statt Kompression.
Vorab: Vorab_H274_J_Eindeutigkeit.md (vor der Rechnung committet). Sedenionen per Cayley-Dickson wie k487.
Aufruf aus diesem Ordner: python3 k491_test_h274.py > k491_out.txt
"""
import itertools
import numpy as np
from scipy.linalg import expm

def conj(x):
    y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])

E = np.eye(16); E8 = np.eye(8); I16 = np.eye(16)
def Lm(a): n = len(a); B = np.eye(n); return np.array([mul(a, B[j]) for j in range(n)]).T
def Rm(a): n = len(a); B = np.eye(n); return np.array([mul(B[j], a) for j in range(n)]).T
def u(th, q): return np.concatenate([np.cos(th) * q, np.sin(th) * q])
oct_e = [E8[i] for i in range(1, 8)]
L8, R8 = Lm(E[8]), Rm(E[8])
G = -0.5 * L8 - R8
J = -L8 @ R8
C = 0.5 * (I16 + J); A = 0.5 * (I16 - J)
S = lambda th: expm(th * G)
def Gammas(th): return [Lm(u(th, q)) for q in oct_e] + [L8]
rng = np.random.default_rng(491)
mx = lambda M: float(np.abs(M).max())

def commutant(mats, tol=1e-9):
    """Basis des Raums {X : XM = MX fuer alle M} (16x16 reell), ueber SVD."""
    rows = [np.kron(M, I16) - np.kron(I16, M.T) for M in mats]   # vec-Konvention zeilenweise: (M X - X M)
    K = np.vstack(rows)
    _, s, Vt = np.linalg.svd(K, full_matrices=True)
    rank = int((s > tol).sum())
    return [v.reshape(16, 16) for v in Vt[rank:]]
def span_rank(mats, tol=1e-9):
    return int((np.linalg.svd(np.array([m.ravel() for m in mats]), compute_uv=False) > tol).sum())

print("=" * 100); print("H274 (k491)  Eindeutigkeit von J = -L(e8)R(e8); Schur-Komplement statt Kompression"); print("=" * 100)

# ---------------- E1
print("\nE1: J als Funktion von G")
print(f"  |R8 - L8 J| = {mx(R8 - L8 @ J):.1e};  |G + L8(1/2 + J)| = {mx(G + L8 @ (0.5 * I16 + J)):.1e}")
G2 = G @ G
print(f"  |(G^2 + 9/4)(G^2 + 1/4)| = {mx((G2 + 2.25 * I16) @ (G2 + 0.25 * I16)):.1e};  |G^2 + 9/4| = {mx(G2 + 2.25 * I16):.2f}, |G^2 + 1/4| = {mx(G2 + 0.25 * I16):.2f} (beide != 0)")
print(f"  |J - (-G^2 - 5/4)| = {mx(J + G2 + 1.25 * I16):.1e}")
RG = [I16, G, G2, G2 @ G]
print(f"  dim R[G] = {span_rank(RG)};  dim Algebra aus (1, L8, R8, L8R8) = {span_rank([I16, L8, R8, L8 @ R8])};  gemeinsam = {span_rank(RG + [I16, L8, R8, L8 @ R8])}")
print(f"  Struktur C+C: Basis (C, L8C, A, L8A): Rang {span_rank([C, L8 @ C, A, L8 @ A])};  |(L8C)^2 + C| = {mx(L8 @ C @ L8 @ C + C):.1e};  |(L8A)^2 + A| = {mx(L8 @ A @ L8 @ A + A):.1e};  |CA| = {mx(C @ A):.1e}")
# Involutionen in R[G]: x = (a + b i) C + (c + d i) A, x^2 = 1  <=>  (a+bi)^2 = 1 und (c+di)^2 = 1  => b = d = 0, a, c = +-1
B4 = [C, L8 @ C, A, L8 @ A]
cnt = 0; worst = 0.0
for _ in range(20000):
    co = rng.normal(size=4); X = sum(c * b for c, b in zip(co, B4))
    # Newton-artige Suche waere unnoetig: Rest von X^2 - 1 in Koordinaten ist (a^2-b^2-1, 2ab, c^2-d^2-1, 2cd)
    a, b, c, d = co
    res = np.array([a * a - b * b - 1, 2 * a * b, c * c - d * d - 1, 2 * c * d])
    full = X @ X - I16
    worst = max(worst, abs(np.linalg.norm(full) / np.sqrt(2) - np.sqrt(res[0]**2 + res[1]**2 + 7 * (res[2]**2 + res[3]**2))))
print(f"  X^2 - 1 in Koordinaten (a,b,c,d) = (a^2-b^2-1, 2ab | c^2-d^2-1, 2cd): max Abweichung der Norm {worst:.1e}")
print("  => reelle Loesungen: b = d = 0, a = +-1, c = +-1, also genau die 4 Involutionen +-1, +-J.")

# ---------------- E2
print("\nE2: Kommutant von G allein")
comG = commutant([G])
print(f"  dim Kommutant(G) = {len(comG)}  (Vorhersage 100)")
bic = commutant(comG)
print(f"  dim Bikommutant = {len(bic)};  Rang(Bikommutant + R[G]) = {span_rank(bic + RG)}  (Vorhersage 4 und 4: Zentrum = R[G])")
# Beispiel einer nichtzentralen Involution im Kommutanten: Spiegelung einer komplexen Richtung in den 14 Richtungen
Pp = np.zeros((16, 16)); Pp[1, 1] = Pp[9, 9] = 1.0
Jx = I16 - 2 * Pp
print(f"  Beispiel Involution 1 - 2 P(e1,e9): |[.,G]| = {mx(Jx @ G - G @ Jx):.1e}, Quadrat-Rest {mx(Jx @ Jx - I16):.1e}; drehbar mit jedem U aus U(7): Kontinuum")

# ---------------- E3
print("\nE3: Kommutant von G und den 16 Spiegeln aus H272")
M8 = [Lm(E8[i]) for i in range(8)]
def is_oct_aut(eps):
    D = np.diag(eps)
    return all(mx(D @ mul(E8[i], E8[j]) - mul(D @ E8[i], D @ E8[j])) < 1e-12 for i in range(1, 8) for j in range(1, 8))
auts = [np.array((1,) + e) for e in itertools.product((1, -1), repeat=7) if is_oct_aut(np.array((1.0,) + e))]
print(f"  Oktonion-Vorzeichenautomorphismen: {len(auts)}  (Vorhersage 8)")
mirrors = []
for e in auts:
    Th = np.diag(np.concatenate([e, e]).astype(float)); mirrors += [Th, Th @ L8]
ok = all(mx(Th @ Lm(E[i]) @ Th.T - s * Lm(E[i])) < 1e-12 or mx(Th @ Lm(E[i]) @ Th.T + s * Lm(E[i])) < 1e-12
         for Th in mirrors for i in range(1, 16) for s in (1,))
print(f"  16 Spiegel erfuellen Theta L(e_i) Theta^T = +-L(e_i) fuer alle i = 1..15: {ok};  vertauschen mit G: {max(mx(T @ G - G @ T) for T in mirrors):.1e}")
com3 = commutant([G] + mirrors)
komm = max(mx(X @ Y - Y @ X) for X in com3 for Y in com3)
print(f"  dim Kommutant(G, 16 Spiegel) = {len(com3)}  (Vorhersage 16);  kommutativ: max |[X,Y]| = {komm:.1e}")
planes = [np.zeros((16, 16)) for _ in range(8)]
for i in range(8): planes[i][i, i] = planes[i][8 + i, 8 + i] = 1.0
print(f"  aufgespannt von P_i und L8 P_i (i = 0..7): Rang {span_rank(com3 + planes + [L8 @ p for p in planes])}")
Gs = Gammas(0.37); tot = sum(np.sum(g ** 2) for g in Gs)
shares = {}
for sg in itertools.product((1, -1), repeat=8):
    Jp = sum(s * p for s, p in zip(sg, planes)); Cp = 0.5 * (I16 + Jp); Ap = 0.5 * (I16 - Jp)
    odd = sum(np.sum((Cp @ g @ Ap + Ap @ g @ Cp) ** 2) for g in Gs) / tot
    f = min(sg.count(-1), 8 - sg.count(-1))
    shares.setdefault(f, set()).add(round(odd, 10))
    if f == 1 and (sg.count(-1) == 7 and sg[0] == 1): jshare = odd
cnts = {f: sum(1 for sg in itertools.product((1, -1), repeat=8) if min(sg.count(-1), 8 - sg.count(-1)) == f) for f in range(5)}
for f in range(5):
    print(f"  f = {f}: {cnts[f]:3d} Involutionen, ungerader Anteil {sorted(shares[f])}  (Vorhersage {f * (8 - f) / 32:.6f})")
print(f"  J selbst (nur Ebene 0 abweichend): Anteil {jshare:.6f} = 7/32; gleicher Anteil bei allen {cnts[1]} Ein-Ebenen-Involutionen")
th_dep = []
for th in (0.0, 1.1, 2.9):
    Gt = Gammas(th); sg = (1, -1, 1, 1, -1, 1, 1, 1); Jp = sum(s * p for s, p in zip(sg, planes)); Cp = 0.5 * (I16 + Jp); Ap = 0.5 * (I16 - Jp)
    th_dep.append(round(sum(np.sum((Cp @ g @ Ap + Ap @ g @ Cp) ** 2) for g in Gt) / tot, 10))
print(f"  theta-Unabhaengigkeit (Beispiel f = 2): {th_dep}")

# ---------------- E4
print("\nE4: g2 (Ableitungen der Oktonionen, diagonal auf S) und Kommutant")
R8o = [Rm(E8[i]) for i in range(8)]
ders = []
for a in range(1, 8):
    for b in range(a + 1, 8):
        La, Lb, Ra, Rb = M8[a], M8[b], R8o[a], R8o[b]
        D = (La @ Lb - Lb @ La) + (La @ Rb - Rb @ La) + (Ra @ Rb - Rb @ Ra)
        ders.append(np.block([[D, np.zeros((8, 8))], [np.zeros((8, 8)), D]]))
print(f"  dim span(D_ab) = {span_rank(ders)}  (Vorhersage 14)")
derr = max(mx(D @ mul(E[i], E[j]) - mul(D @ E[i], E[j]) - mul(E[i], D @ E[j])) for D in ders for i in range(16) for j in range(16))
print(f"  Ableitung von S: max |D(xy) - D(x)y - xD(y)| = {derr:.1e};  |D e8| = {max(mx(D @ E[8]) for D in ders):.1e};  |[D,L8]|, |[D,R8]|, |[D,G]| = "
      f"{max(mx(D @ L8 - L8 @ D) for D in ders):.1e}, {max(mx(D @ R8 - R8 @ D) for D in ders):.1e}, {max(mx(D @ G - G @ D) for D in ders):.1e}")
com4 = commutant([G] + ders)
print(f"  dim Kommutant(G, g2) = {len(com4)}  (Vorhersage 4);  Rang(Kommutant + R[G]) = {span_rank(com4 + RG)}  (4 => Kommutant = R[G])")
comg2 = commutant(ders)
print(f"  dim Kommutant(g2 allein) = {len(comg2)}  (M2(R) + M2(R) = 8)")
cov = 0.0
for th in (0.0, 0.83):
    Gt = Gammas(th)
    for D in ders:
        D8 = D[:8, :8]
        for i in range(7):
            rhs = sum(D8[j + 1, i + 1] * Gt[j] for j in range(7))
            cov = max(cov, mx(D @ Gt[i] - Gt[i] @ D - rhs))
        cov = max(cov, mx(D @ Gt[7] - Gt[7] @ D))
print(f"  Kovarianz [D, Gamma_i] = sum_j D_ji Gamma_j, [D, Gamma_8] = 0: max Rest {cov:.1e}")
# Zwischenstufe: su(3) = Stabilisator von e7 in g2
su3 = commutant  # Platzhalter fuer Lesbarkeit
st = [D for D in ders]
Mst = np.array([D[:8, :8] @ E8[7] for D in ders]).T          # 8 x 21
_, s, Vt = np.linalg.svd(Mst, full_matrices=True); r = int((s > 1e-9).sum())
stab = [sum(c * D for c, D in zip(v, ders)) for v in Vt[r:]]
print(f"  Zwischenstufe (nicht vorab festgelegt): Stabilisator von e7 in g2 hat dim {span_rank(stab)}; dim Kommutant(G, Stabilisator) = {len(commutant([G] + stab))}")

# ---------------- E5
print("\nE5: Schur-Komplement (Feshbach) auf H_-")
idx = [j for j in range(16) if j not in (0, 8)]; kid = [0, 8]
w = dict(det=0.0, mult=set(), herm=0.0, lim=0.0, pole=0.0, k8sol=1e9)
for trial in range(300):
    th = rng.uniform(0, 2 * np.pi); kk = rng.normal(size=8); kn = np.sqrt(kk @ kk)
    H = sum(kk[m] * 1j * Gammas(th)[m] for m in range(8))
    HAA = H[np.ix_(idx, idx)]; HAC = H[np.ix_(idx, kid)]; HCA = H[np.ix_(kid, idx)]; HCC = H[np.ix_(kid, kid)]
    w['pole'] = max(w['pole'], np.abs(np.sort(np.linalg.eigvalsh(HCC)) - np.array([-abs(kk[7]), abs(kk[7])])).max())
    Deff = lambda lam: HAA + HAC @ np.linalg.inv(lam * np.eye(2) - HCC) @ HCA
    lam = rng.normal() * 2
    lhs = np.linalg.det(lam * np.eye(14) - Deff(lam)) * (lam ** 2 - kk[7] ** 2); rhs = (lam ** 2 - kn ** 2) ** 8
    w['det'] = max(w['det'], abs(lhs - rhs) / (abs(rhs) + 1))
    for sgn in (1, -1):
        Dk = Deff(sgn * kn); w['herm'] = max(w['herm'], mx(Dk - Dk.conj().T))
        ev = np.linalg.eigvalsh(Dk); w['mult'].add(int((np.abs(ev - sgn * kn) < 1e-7 * (1 + kn)).sum()))
    w['lim'] = max(w['lim'], mx(Deff(1e9) - HAA))
    # Kompressionsmode +-k8: ist sie Loesung der vollen Gleichung? Abstand von k8 zum Spektrum von H
    w['k8sol'] = min(w['k8sol'], abs(abs(kk[7]) - kn))
print(f"  Eigenwerte von C H C = +-k8: max Abweichung {w['pole']:.1e}")
print(f"  det_14(lam - D_eff(lam)) (lam^2 - k8^2) = (lam^2 - |k|^2)^8: max rel. Rest {w['det']:.1e}")
print(f"  D_eff(+-|k|) hermitesch: {w['herm']:.1e};  Vielfachheit des Eigenwerts +-|k| in D_eff(+-|k|): {sorted(w['mult'])}  (Vorhersage {{8}})")
print(f"  Grenzfall lam -> unendlich: |D_eff(1e9) - A H A| = {w['lim']:.1e}")
print(f"  kleinster Abstand | |k8| - |k| | ueber 300 Zufallsimpulse: {w['k8sol']:.3f}  (> 0: +-k8 liegt nie im Spektrum von H)")

# ---------------- E6
print("\nE6: Versatz bei Kompression, Schur-Komplement und allen Involutionen aus E3")
print(f"  |S(2 pi) + 1| = {mx(S(2 * np.pi) + I16):.1e}")
th1, th2 = 0.3, 1.7; kk = rng.normal(size=8); lam = 0.77; Sd = S(th2 - th1)
def Deff_full(th, lam, Cp, Ap):
    H = sum(kk[m] * 1j * Gammas(th)[m] for m in range(8))
    return Ap @ H @ Ap + Ap @ H @ Cp @ np.linalg.pinv(lam * Cp - Cp @ H @ Cp) @ Cp @ H @ Ap
print(f"  Schur-Komplement kovariant: |D_eff(th2) - S D_eff(th1) S^T| = {mx(Deff_full(th2, lam, C, A) - Sd @ Deff_full(th1, lam, C, A) @ Sd.T):.1e}")
worstc = 0.0; worstS = 0.0
for sg in itertools.product((1, -1), repeat=8):
    Jp = sum(s * p for s, p in zip(sg, planes)); worstS = max(worstS, mx(Jp @ Sd - Sd @ Jp))
    if sg.count(-1) in (0, 8): continue
    Cp = 0.5 * (I16 + Jp); Ap = 0.5 * (I16 - Jp)
    H1 = sum(kk[m] * 1j * Gammas(th1)[m] for m in range(8)); H2 = sum(kk[m] * 1j * Gammas(th2)[m] for m in range(8))
    worstc = max(worstc, mx(Ap @ H2 @ Ap - Sd @ Ap @ H1 @ Ap @ Sd.T))
print(f"  alle 256 Involutionen vertauschen mit S: {worstS:.1e};  ihre Kompressionen sind kovariant: {worstc:.1e}")
print("  => Holonomie -1, Moden e^{i(n+1/2)theta}, Versatz 1/2 fuer jede dieser Definitionen.")
print("\nUrteil nach Vorab: siehe Ergebnis-Notiz")
print("Ende k491.")
