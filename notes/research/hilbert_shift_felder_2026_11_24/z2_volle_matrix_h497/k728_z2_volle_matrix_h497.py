"""k728 (H497): Gilt die Begruendung von Z2 (Frame-Tausch J_B, H386) auch fuer die volle Matrix M = C + P?  K0-K4 (Rechenteil) gemaess Vorab_H497.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k728_z2_volle_matrix_h497.py > k728_out.txt      (Laufzeit < 2 Minuten)
Sedenionen wie k614/k510: (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)); e8 = Einheit Nr. 8; L8, C = diag(1^8,-1^8), J_B = L8.C, G = -L8/2 - R8.
Exakt (sympy) fuer K0 und fuer K1 am Baum delta = pi/12; mpmath (40 Stellen) fuer delta = pi/12 - phi.  Die Matrixseite (E1, E2, kappa, a) kommt aus k525_modell.py (relativer Pfad).
Keine absoluten Pfade.
"""
import os, sys, math, itertools
import numpy as np
import sympy as sp
import mpmath as mpm
from mpmath import mp, mpf

mp.dps = 40
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as km

P0 = km.P0
PHI = P0["phi"]                                 # 0,0395773407 (Messzahl Z3)
KAP = P0["lam"] * 6 * math.sqrt(2 / 3) * math.sin(PHI / 2)          # kappa = 0,064625309
A_SOLL = math.radians(-P0["a0"]) - PHI / 2                          # Lage a = -30 Grad - phi/2 (Z01)
deg = math.degrees
N = 16

print("=" * 118); print("H497 (k728)  Gilt Z2 (J_B-Tausch, H386) fuer die volle Matrix M = C + P?  K0-K4 (Rechenteil, ohne Urteil)"); print("=" * 118)
print(f"Eingaben aus k525: phi = {PHI}, lam = {P0['lam']}, a0 = {P0['a0']} Grad, kappa = {KAP:.12f}, a = -a0 - phi/2 = {deg(A_SOLL):.8f} Grad")

# ------------------------------------------------------------------------------------------------ Sedenionen (ganzzahlig, exakt)
def conj_i(x): y = -x.copy(); y[0] = x[0]; return y
def mul_i(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_i(a, c) - mul_i(conj_i(d), b), mul_i(d, a) + mul_i(b, conj_i(c))])
EI = np.eye(N, dtype=np.int64)
TAB = [[None] * N for _ in range(N)]            # TAB[i][j] = (k, Vorzeichen) fuer e_i e_j = s e_k
for i in range(N):
    for j in range(N):
        v = mul_i(EI[i], EI[j]); k = int(np.argmax(abs(v))); assert abs(v[k]) == 1 and np.count_nonzero(v) == 1
        TAB[i][j] = (k, int(v[k]))
def mul(x, y):
    """Sedenionenprodukt fuer beliebige Skalartypen (sympy, mpf, float): Listen der Laenge 16."""
    out = [0] * N
    for i in range(N):
        if x[i] == 0: continue
        for j in range(N):
            if y[j] == 0: continue
            k, s = TAB[i][j]; out[k] = out[k] + s * x[i] * y[j]
    return out
def comm(x, y):
    a, b = mul(x, y), mul(y, x); return [(u - v) / 2 for u, v in zip(a, b)]
def e(i): v = [0] * N; v[i] = 1; return v
def Lmat(i): return sp.Matrix(N, N, lambda r, c: sum(s for (k, s) in [TAB[i][c]] if k == r))
def Rmat(i): return sp.Matrix(N, N, lambda r, c: sum(s for (k, s) in [TAB[c][i]] if k == r))
L8, R8 = Lmat(8), Rmat(8)
Ssp = sp.Matrix(N, N, lambda r, c: 0)
Cm = sp.diag(*([1] * 8 + [-1] * 8))
JB = L8 * Cm
G = -sp.Rational(1, 2) * L8 - R8
Id = sp.eye(N)
KER = [0, 8]; DIR = [i for i in range(N) if i not in KER]

# ============================================================================================== K0
print("\n" + "=" * 118 + "\nK0  Kontrolle: J_B auf dem Kern, 8 gegen 8, J_B G J_B^-1 = -G, Spuren aus H496 K1 (Reste exakt, sympy)\n" + "=" * 118)
print(f"  L8^2 + 1 = 0 auf S: Rest {(L8*L8 + Id).norm()}; [L8,R8] = 0: Rest {(L8*R8 - R8*L8).norm()}; G L8 = L8 G: Rest {(G*L8 - L8*G).norm()}")
print(f"  J_B = L8.C: J_B^2 = 1: Rest {(JB*JB - Id).norm()}; J_B symmetrisch: Rest {(JB - JB.T).norm()}; Kernblock = {JB.extract(KER, KER).tolist()}")
cp = sp.factor(JB.charpoly().as_expr()); print(f"  Charakteristisches Polynom von J_B: {cp}  -> 8 Eigenwerte +1, 8 Eigenwerte -1: {sp.simplify(cp - (sp.Symbol('lambda')-1)**8*(sp.Symbol('lambda')+1)**8) == 0}")
blk = lambda M, idx: M.extract(idx, idx)
print(f"  Spur J_B: Kern {blk(JB, KER).trace()}, Richtungen {blk(JB, DIR).trace()}, ganz S {JB.trace()}  (Kern 1 gegen 1, Richtungen 7 gegen 7)")
print(f"  Kern invariant unter J_B: Leck {max((JB.extract(KER, DIR)).norm(), (JB.extract(DIR, KER)).norm())}")
print(f"  J_B G J_B^-1 + G: Rest {(JB*G*JB.inv() + G).norm()}   (= -G auf ganz S);  J_B G J_B^-1 - G: Rest {(JB*G*JB.inv() - G).norm()} (zur Gegenprobe ungleich 0)")
print(f"  {{J_B, L8}} = 0 (antilinear bzgl. i := L8): Rest {(JB*L8 + L8*JB).norm()};  L8 auf Kern = {blk(L8, KER).tolist()}, auf Richtungen: L8 = 2G? Rest {(blk(L8, DIR) - 2*blk(G, DIR)).norm()}")
# Wirkung von J_B auf u(theta, n): u(theta,n) -> u(-theta - pi/2, n)  (exakt)
th = sp.Symbol('theta', real=True)
def u_sp(theta, n):                              # n: 16er-Liste mit Eintraegen nur in 1..7
    return [sp.cos(theta) * n[i] for i in range(8)] + [sp.sin(theta) * n[i - 8] for i in range(8, 16)]
nvec = e(3)
lhs = JB * sp.Matrix(u_sp(th, nvec)); rhs = sp.Matrix(u_sp(-th - sp.pi / 2, nvec))
print(f"  J_B u(theta, n) = u(-theta - pi/2, n) (n = e3): Rest {sp.simplify(sp.trigsimp(sp.expand_trig((lhs - rhs).applyfunc(sp.simplify)).norm()))};  exp(beta L8) u(theta,n) = u(theta - beta, n) (Richtungen), auf Kern Drehung +beta")
# Spuren (H496 K1), sympy exakt, Definitionen wie k727
rho, d, kap, a, sg = sp.symbols("rho delta kappa a s", real=True)
R2s, R3s = sp.sqrt(2), sp.sqrt(3)
def Es(i, j): M = sp.zeros(3, 3); M[i, j] = 1; return M
Ts = sp.Matrix([[0, 0, 1], [-1, 0, 0], [0, -1, 0]])
j01 = sp.I * (Es(0, 1) - Es(1, 0)); j12 = sp.I * (Es(1, 2) - Es(2, 1)); j02 = sp.I * (Es(0, 2) - Es(2, 0))
E1s = (-j01 + j12) / 2
E2s = (j01 + j12) / (2 * R3s) - j02 / R3s
print(f"  E1 = (-j01 + j12)/2, E2 = (j01 + j12)/(2 sqrt3) - j02/sqrt3 gleich den Matrizen aus k525 (numerisch): {np.abs(np.array(E1s.evalf(), dtype=complex) - km.E1).max():.1e}, {np.abs(np.array(E2s.evalf(), dtype=complex) - km.E2).max():.1e}")
Cs = sp.eye(3) + rho / R2s * (sp.exp(sp.I * d) * Ts + sp.exp(-sp.I * d) * Ts * Ts)
Ps = sg * kap * (sp.cos(a) * E1s + sp.sin(a) * E2s)
Ms = Cs + Ps
simp = lambda x: sp.simplify(sp.expand_complex(sp.expand(x)))
for nm, x in [("Spur(C)", Cs.trace()), ("Spur(P)", Ps.trace()), ("Spur(C P)", (Cs * Ps).trace()), ("Spur(P^2)", (Ps * Ps).trace()), ("Spur(M^2)", (Ms * Ms).trace())]:
    print(f"  {nm:10s} = {simp(x)}")
print(f"  Spur(E1^2) = {simp((E1s*E1s).trace())}, Spur(E2^2) = {simp((E2s*E2s).trace())}, Spur(E1 E2) = {simp((E1s*E2s).trace())}")
print("  (Spur(P) = 0, Spur(CP) = 0, Spur(M^2) = 3 + 3 rho^2 + kappa^2 mit s^2 = 1: wie H496 K1)")

# ============================================================================================== K1
print("\n" + "=" * 118 + "\nK1  Ort und J_B-Paritaet der Felder U_k und der Stroeme Y_ab; Lage (N) und (G); delta = pi/12 (exakt) und delta = pi/12 - phi (40 Stellen)\n" + "=" * 118)
e_ = [e(i) for i in range(N)]
def idx_sign(v): k = [i for i in range(N) if v[i] != 0][0]; return k, int(sp.sign(v[k]))
k12, s12 = idx_sign(mul(e_[1], e_[2]))
# (G): n2 = + n0 n1 (Gerade, Quaternion-Tripel); (N): e1, e2, e4 (keine Gerade)
TRIPS = {"(N) e1,e2,e4": (e_[1], e_[2], e_[4]), "(G) e1,e2,s e1e2": (e_[1], e_[2], [s12 * x for x in e_[k12]])}
SIGMA = {"(N) e1,e2,e4": 1, "(G) e1,e2,s e1e2": -1}              # sigma aus H293 T2 (bei delta = +pi/12)
EDGES = [(0, 1), (1, 2), (0, 2)]
def u_gen(theta, n, cos_, sin_):
    return [cos_(theta) * n[i] for i in range(8)] + [sin_(theta) * n[i - 8] for i in range(8, 16)]
def make_fields(trip, delta, cos_, sin_, pi_):
    U = [u_gen(2 * pi_ * k / 3 - delta, trip[k], cos_, sin_) for k in range(3)]
    Y = {ab: comm(U[ab[0]], U[ab[1]]) for ab in EDGES}
    return U, Y
def tonum(v, kind):
    return [sp.N(x, 40) if kind == "sp" else x for x in v]
def jb_apply(v):                      # J_B auf Liste (Zahlen)
    vv = [v[i] if i < 8 else -v[i] for i in range(N)]       # C
    return mul(e_[8], vv)                                    # L8 . C
def dotl(x, y): return sum(p * q for p, q in zip(x, y))
def parity_report(name, v, kind):
    jv = jb_apply(v); nn = dotl(v, v); jj = dotl(v, jv)
    kern = v[0] ** 2 + v[8] ** 2
    plus = (nn + jj) / 2; minus = (nn - jj) / 2
    f = (lambda x: sp.N(x, 12)) if kind == "sp" else (lambda x: mpm.nstr(x, 12))
    print(f"    {name:8s}: |v|^2 = {f(nn)}, Kernanteil |v_Kern|^2 = {f(kern)}, J_B-Anteil +1: {f(plus)}, -1: {f(minus)}, <v,J_B v>/|v|^2 = {f(jj / nn)}")
def run_lage(lage_name, trip, delta_label, delta, kind):
    if kind == "sp":
        cos_, sin_, pi_ = sp.cos, sp.sin, sp.pi
    else:
        cos_, sin_, pi_ = mpm.cos, mpm.sin, mpm.pi
    U, Y = make_fields(trip, delta, cos_, sin_, pi_)
    print(f"  {lage_name}, {delta_label}:")
    for k in range(3): parity_report(f"U_{k}", U[k], kind)
    for ab in EDGES: parity_report(f"Y_{ab[0]}{ab[1]}", Y[ab], kind)
    # Formel Y_ab = u(2 pi c/3 + 2 delta, n_a n_b)
    worst = 0
    for ab in EDGES:
        c = 3 - ab[0] - ab[1]; nn_ = mul(trip[ab[0]], trip[ab[1]])
        Yf = u_gen(2 * pi_ * c / 3 + 2 * delta, nn_, cos_, sin_)
        diff = [abs(sp.N(p - q, 40)) if kind == "sp" else abs(p - q) for p, q in zip(Y[ab], Yf)]
        worst = max(worst, max(diff))
    print(f"    Rest Y_ab - u(2 pi c/3 + 2 delta, n_a n_b): {mpm.nstr(mpf(worst), 3) if kind != 'sp' else sp.N(worst, 3)}")
    # Kernanteil aller Stroeme und des symmetrischen Teils der Produkte
    kernY = max(abs(sp.N(Y[ab][0], 30)) + abs(sp.N(Y[ab][8], 30)) if kind == "sp" else abs(Y[ab][0]) + abs(Y[ab][8]) for ab in EDGES)
    sym = [(mul(U[a_], U[b_])[0] + mul(U[b_], U[a_])[0]) / 2 for (a_, b_) in EDGES]
    sym8 = [(mul(U[a_], U[b_])[8] + mul(U[b_], U[a_])[8]) / 2 for (a_, b_) in EDGES]
    print(f"    max Kernanteil der Y_ab: {sp.N(kernY, 3) if kind == 'sp' else mpm.nstr(kernY, 3)};   Kernanteil des symmetrischen Produkts (1/2){{U_a,U_b}} (Komp. e0, e8): {[sp.N(x, 4) if kind == 'sp' else mpm.nstr(x, 4) for x in sym]}, {[sp.N(x, 4) if kind == 'sp' else mpm.nstr(x, 4) for x in sym8]}")
    # J_B Y_c = u(-theta_c - pi/2, m_c)
    worst2 = 0
    for ab in EDGES:
        c = 3 - ab[0] - ab[1]; nn_ = mul(trip[ab[0]], trip[ab[1]])
        th_c = 2 * pi_ * c / 3 + 2 * delta
        tgt = u_gen(-th_c - pi_ / 2, nn_, cos_, sin_); got = jb_apply(Y[ab])
        diff = [abs(sp.N(p - q, 40)) if kind == "sp" else abs(p - q) for p, q in zip(got, tgt)]
        worst2 = max(worst2, max(diff))
    print(f"    Rest J_B Y_ab - u(-theta_c - pi/2, m_c): {sp.N(worst2, 3) if kind == 'sp' else mpm.nstr(worst2, 3)};  theta_c = 2 pi c/3 + 2 delta; Fixstrahl von J_B: theta = -pi/4 (mod pi)")
    return U, Y
RES = {}
for lname, trip in TRIPS.items():
    for dl, dv, kind in (("delta = pi/12 (exakt)", sp.pi / 12, "sp"), ("delta = pi/12 - phi (40 Stellen)", mp.pi / 12 - mpf(PHI), "mp")):
        RES[(lname, dl)] = run_lage(lname, trip, dl, dv, kind)
# Winkelabstand der Stromphasen vom J_B-Fixstrahl
print("  Phasen theta_c der Y_ab (Grad) und Abstand zum J_B-Fixstrahl (-45 Grad mod 180): sin^2(theta_c + 45 Grad) = Anteil in J_B = -1")
for dl, dd in (("delta = pi/12", math.pi / 12), ("delta = pi/12 - phi", math.pi / 12 - PHI)):
    ths = [2 * math.pi * c / 3 + 2 * dd for c in range(3)]
    print(f"    {dl}: theta_c = {[round(deg(t) % 360, 6) for t in ths]} Grad; sin^2(theta_c + 45 Grad) = {[round(math.sin(t + math.pi/4)**2, 9) for t in ths]};  cos(2 theta_c) = {[round(math.cos(2*t), 9) for t in ths]}")
print("  Erwartung (nicht blind, Vermutung von Fable): (a) Stroeme ganz in den Richtungen.  Befund: siehe 'max Kernanteil der Y_ab' (exakt 0 fuer orthonormale n_k).")

# ============================================================================================== K2: Woerterbuecher
print("\n" + "=" * 118 + "\nK2  Fixbedingung J_B Psi = Psi (strikt und bis auf Phase exp(beta L8)) als Bedingung an (rho, kappa), je Woerterbuch\n" + "=" * 118)
print("""  Was der Bestand angibt (Fundstellen: k728_fundstellen.md):
   (W-K)  Kern <-> (Spur, spurfreie Norm) der sqrt(m)-Eigenwerte, tan(kappa_Kern) = b/a  (H471, H379, H380; dort nur fuer die ungestoerte Form, rho = 1);
          fuer C(rho,delta) im Frobenius-Mass:  a_K = Spur/sqrt3 = sqrt3,  b_K = sqrt(Spur(C^2) - 3) = sqrt3 rho  =>  tan(kappa_Kern) = rho.
   (W-S)  Stroeme j_ab <-> sigma * Y_ab = sigma * 1/2 [U_a, U_b]  (H264, H293, H295; Lie-Homomorphismus j -> sigma Y/lambda mit lambda = 2 bei delta = pi/12); P liegt in span{j_ab}.
   (W-C)  Massen-Operator C aus tau (H300 T2) -- ohne P.
   KEIN Woerterbuch des Bestands bildet M = C + P als Zustand Psi auf S ab.  Getrennt gerechnet werden vier Kandidaten:
   D1: Kern = (Spur, spurfreie Norm) von ganz M (W-K auf die Eigenwerte von M angewandt; P hat kein eigenes Bild)
   D2: Kern = (Spur, Norm) von C allein (tan = rho) plus Richtungsanteil W = sigma*nu*kappa*sum_ab p_ab(a) Y_ab (W-S auf P; nu = Normierung = Wahl)
   D3: wie D2, aber Richtungsanteil mit phasenfreien Richtungen m_c (Y ohne die Phase theta_c; Phase = Wahl)
   D4: Operator-Lesart: J_B wirkt auf M selbst (antilinear: M -> komplex konjugiertes M)""")
def pvec(aa):
    c, s = math.cos(aa), math.sin(aa)
    return np.array([-c / 2 + s / (2 * math.sqrt(3)), c / 2 + s / (2 * math.sqrt(3)), -s / math.sqrt(3)])     # Koeffizienten von (j01, j12, j02)
print(f"  p(a) = Koeffizienten von P/(s kappa) in (j01, j12, j02): a_Baum = -30 Grad: {np.round(pvec(math.radians(-30)), 8).tolist()};  a_Soll = {deg(A_SOLL):.6f} Grad: {np.round(pvec(A_SOLL), 8).tolist()};  |p|^2 = {np.sum(pvec(A_SOLL)**2):.12f} (=1/2), Summe p = {np.sum(pvec(A_SOLL)):.2e}")
print("  P als Hermitesche Matrix: s*kappa*sum p_ab j_ab; Spur(P^2) = kappa^2 (j_ab: Spur j^2 = 2, orthogonal)  =>  Frobenius-Norm von P = kappa.")
JBn = np.array(JB.tolist(), dtype=float); L8n = np.array(L8.tolist(), dtype=float)
def resid_free(psi):
    psi = np.asarray(psi, float); A = psi @ JBn @ psi; B = psi @ (L8n @ (JBn @ psi))
    nn = psi @ psi; return 2 * nn - 2 * math.hypot(A, B), 2 * nn - 2 * A        # (bis auf Phase, strikt) in der Form |(1-J_B) psi_beta|^2
def vec_num(kernc, kerns, W=None):
    v = np.zeros(N); v[0] = kernc; v[8] = kerns
    if W is not None: v = v + np.asarray(W, float)
    return v
def Y_num(lage, delta):
    trip = TRIPS[lage]; U, Y = make_fields(trip, delta, math.cos, math.sin, math.pi)
    return {ab: np.array([float(x) for x in Y[ab]]) for ab in EDGES}
def Wp(lage, delta, aa, nu, sigma_on=True, phasefree=False):
    trip = TRIPS[lage]; sgm = SIGMA[lage] if sigma_on else 1; p = pvec(aa)
    if phasefree:
        W = np.zeros(N)
        for pe, ab in zip(p, EDGES): W += sgm * nu * KAP * pe * np.array([float(x) for x in mul(trip[ab[0]], trip[ab[1]])])
        return W / math.sqrt(2) * math.sqrt(2)                       # (siehe Normierung unten)
    Y = Y_num(lage, delta); W = np.zeros(N)
    for pe, ab in zip(p, EDGES): W += sgm * nu * KAP * pe * Y[ab]
    return W
# Normierung: Richtungsnorm |W| = nu * kappa * |p| * sqrt2  (Frobenius-gleich bei nu = 1: |W| = kappa); Y_ab haben Norm 1.
def normW(nu): return nu * KAP * math.sqrt(2) * math.sqrt(np.sum(pvec(A_SOLL) ** 2))
print(f"  Normierung: |sum_ab p_ab Y_ab| = |p| = {math.sqrt(np.sum(pvec(A_SOLL)**2)):.6f}; Frobenius-Norm von P = kappa = sqrt2 |p| kappa.  Variante nu: W = sigma nu kappa sum p_ab Y_ab * sqrt2 (so dass |W| = nu kappa)")
SQ2 = math.sqrt(2)
NU = {"nuF = 1 (|W| = |P|_Frobenius = kappa)": 1.0, "nuL = 1/(2 sqrt2) (Lie-Hom. j -> sigma Y/lambda, lambda = 2, aus H293)": 1 / (2 * SQ2)}
# ---- D4 (Operator-Lesart)
print("\n  --- D4: Operator-Lesart. J_B antilinear mit J_B G J_B^-1 = -G, auf Richtungen u(theta) -> u(-theta - pi/2): auf Koeffizienten der Generationsraums z -> -i conj(z); auf Hermitesche M: M -> conj(M) = M^T")
rho_t = 0.9993036858; del_t = math.radians(132.637564)
Mt = km.Cmat(rho_t, del_t) + KAP * (math.cos(A_SOLL) * km.E1 + math.sin(A_SOLL) * km.E2)
ev1 = np.linalg.eigvalsh(Mt); ev2 = np.linalg.eigvalsh(Mt.conj())
print(f"   Eigenwerte M: {ev1}; Eigenwerte conj(M): {ev2}; max Differenz {np.abs(ev1 - ev2).max():.1e}  => das Spektrum (und K) ist J_B-invariant fuer jedes (rho, kappa): J_B als Operator-Symmetrie gibt KEINE Bedingung an (rho, kappa).")
Cb = km.Cmat(rho_t, del_t).conj(); print(f"   conj(C(rho,delta)) = C(rho,-delta): Rest {np.abs(Cb - km.Cmat(rho_t, -del_t)).max():.1e};  conj(P) = -P (E1, E2 rein imaginaer): Rest {max(np.abs(km.E1.conj() + km.E1).max(), np.abs(km.E2.conj() + km.E2).max()):.1e}  => M fest nur bei sin delta = 0 und P = 0; gemessenes delta_e = 132,64 Grad: nicht fest (CP-Verletzung).")
# ---- D1
print("\n  --- D1: Kern = (a_K, b_K) = (sqrt3, sqrt(3 rho^2 + kappa^2)) aus den Eigenwerten von ganz M (Frobenius: a_K^2 + b_K^2 = Spur(M^2) - 0 ...)")
print("   Kern strikt fest (beta = 0):  a_K = b_K  <=>  3 = 3 rho^2 + kappa^2   (Form (i)); Kern mit freier Phase: stets fest (siehe unten)")
for rr in (1.0, math.sqrt(1 - KAP**2 / 3), 0.9993004):
    ak, bk = math.sqrt(3), math.sqrt(3 * rr**2 + KAP**2)
    rf, rs = resid_free(vec_num(ak, bk))
    print(f"   rho = {rr:.10f}: a_K = {ak:.8f}, b_K = {bk:.8f}, tan(kappa_Kern) = {bk/ak:.10f}, K_M = {1/3 + (bk/ak)**2/3:.10f};  Rest strikt |(1-J_B)Psi|^2 = {rs:.3e},  bis auf Phase = {rf:.3e}")
print("   -> D1: strikte Fixbedingung = Form (i), 3 = 3 rho^2 + kappa^2.  Das ist dieselbe Bedingung wie K_M = 2/3 (H379/H380, W-K) und steckt schon in der Zuordnung 'Kern = (Spur, Norm der Eigenwerte von M)'.")
print("      Bis auf Phase ist die Kernbedingung leer (Cauchy-Schwarz, siehe Rest 'bis auf Phase' = 0 fuer jedes rho).")
# ---- D2/D3
def table_D2(lage, dlabel, delta, aa, nu_name, nu, phasefree=False):
    p = pvec(aa); sgm = SIGMA[lage]
    trip = TRIPS[lage]
    if phasefree:
        W = np.zeros(N)
        for pe, ab in zip(p, EDGES): W += sgm * pe * np.array([float(x) for x in mul(trip[ab[0]], trip[ab[1]])])
    else:
        Y = Y_num(lage, delta); W = np.zeros(N)
        for pe, ab in zip(p, EDGES): W += sgm * pe * Y[ab]
    W = W * SQ2 * nu * KAP              # |W| = nu * kappa
    nW = W @ W
    resW_strict = nW - W @ JBn @ W      # |(1-J_B)W|^2 / 2 *... : 2|W|^2-2<W,JW> = 2*(nW - <W,JW>)
    resW_strict *= 2
    # bis auf Phase mit gemeinsamer Phase beta aus dem Kern: Kernwinkel k_K = arctan(rho): beta = pi/4 - k_K (mod pi)
    return W, nW, resW_strict
print("\n  --- D2: Kern aus C allein, tan(kappa_Kern) = rho;  Richtungsanteil W = sigma*nu*kappa*sqrt2*sum_c p_ab Y_ab  (|W| = nu*kappa)")
print("   Psi = Kern(sqrt3, sqrt3 rho) + W.  Kern und Richtungen sind orthogonal und J_B-invariant getrennt, also addiert sich der Rest: Rest(Psi) = Rest(Kern; rho) + Rest(W).")
for lage in TRIPS:
    for dl, dd in (("delta = pi/12", math.pi / 12), ("delta = pi/12 - phi", math.pi / 12 - PHI)):
        for aname, aa in (("a = -30 Grad", math.radians(-30)), (f"a = {deg(A_SOLL):.4f} Grad", A_SOLL)):
            for nuname, nu in NU.items():
                W, nW, rW = table_D2(lage, dl, dd, aa, nuname, nu)
                A = W @ JBn @ W; B = W @ (L8n @ (JBn @ W))
                print(f"   {lage:18s} {dl:20s} {aname:18s} {nuname.split(' ')[0]:3s}: |W|^2 = {nW:.6e} (= nu^2 kappa^2: {NU[nuname]**2*KAP**2:.6e}), <W,J_B W>/|W|^2 = {A/nW:+.6f}, Anteil J_B=-1: {(nW-A)/2/nW:.6f}; Rest strikt {rW:.4e}, Rest bis auf Phase (Richtungen allein) {2*nW-2*math.hypot(A,B):.4e}")
# gemeinsame Phase mit Kern: Rest(rho) als Funktion
print("\n   D2, gemeinsame Phase beta fuer Kern und Richtungen: Rest_min(rho) = 2|Psi|^2 - 2 sqrt(A^2 + B^2) (A, B Summen ueber Kern und W).")
print("   Nullstelle in rho? Fuer jede Lage/delta Minimum ueber rho in [0.2, 3] (Raster 2e-4, nu = 1, a_Soll); liegt das Minimum am Rasterrand (rho = 3), faellt der Rest dort nur monoton, es gibt keine Nullstelle:")
for lage in TRIPS:
    for dl, dd in (("delta = pi/12", math.pi / 12), ("delta = pi/12 - phi", math.pi / 12 - PHI)):
        W, nW, rW = table_D2(lage, dl, dd, A_SOLL, "nuF", 1.0)
        best = min((resid_free(vec_num(math.sqrt(3), math.sqrt(3) * rr, W))[0], rr) for rr in np.arange(0.2, 3.0, 2e-4))
        beststr = min((resid_free(vec_num(math.sqrt(3), math.sqrt(3) * rr, W))[1], rr) for rr in np.arange(0.2, 3.0, 2e-4))
        print(f"   {lage:18s} {dl:20s} (nu = 1, a_Soll): min_rho Rest(bis auf Phase) = {best[0]:.4e} bei rho = {best[1]:.4f};  min_rho Rest(strikt) = {beststr[0]:.4e} bei rho = {beststr[1]:.4f}; Rest(W allein, strikt) = {rW:.4e}")
print("   Kern strikt fest: a_K = b_K <=> rho = 1 (Form (ii)).  Der Richtungsanteil W ist unter J_B nicht fest (Rest > 0 in jeder Lage/delta/a/nu der Tabelle);")
print("   also: strikt Kern allein -> rho = 1; Kern und W zusammen -> keine Loesung mit kappa != 0 (Form (iii)) -- die Wahl, ob W mitfest sein muss, ist K4.")
# analytische Bedingung: W fest bis auf Phase  <=>  alle theta_c mit p_c != 0 gleich mod pi
print("   Analytisch: W = sum_c w_c u(theta_c, m_c) (m_c orthogonal).  Fest bis auf die Phase  <=>  theta_c = beta' (mod pi) fuer alle c mit w_c != 0.  theta_c = 2 pi c/3 + 2 delta unterscheiden sich um 120 Grad (mod 180 Grad: 60 Grad) =>")
print("   hoechstens ein w_c != 0; p(a) in der Ebene senkrecht zu (1,1,1) hat nie nur einen Eintrag != 0 (min. zwei).  Also fuer jedes a, delta, kappa != 0 nicht fest.")
for aa_deg in np.arange(-180, 180.1, 15):
    p = pvec(math.radians(aa_deg));
print(f"   Kleinster |p_c| ueber a: min_a min_c |p_c| = 0 (je Nullstelle ein Eintrag), aber nie zwei Eintraege gleichzeitig 0: min_a (zweitkleinster |p_c|) = {min(sorted(abs(pvec(math.radians(x))))[1] for x in np.arange(-180,180,0.01)):.6f}")
# ---- D3
print("\n  --- D3: Richtungsanteil ohne Stromphase (W = sigma nu kappa sqrt2 sum p_ab m_c, m_c = n_a n_b im ersten Halbraum, theta_c = 0): Paritaet haengt dann an der gewaehlten Phase")
for lage in TRIPS:
    W, nW, rW = table_D2(lage, "-", 0, A_SOLL, "nuF", 1.0, phasefree=True)
    A = W @ JBn @ W; B = W @ (L8n @ (JBn @ W))
    print(f"   {lage:18s}: <W,J_B W>/|W|^2 = {A/nW:+.6f} (theta = 0: J_B u(0,m) = u(-pi/2,m), also 0 Anteil im festen Strahl bei strikt; Anteil J_B=-1: {(nW-A)/2/nW:.4f}); bis auf Phase fest: Rest {2*nW-2*math.hypot(A,B):.3e}  (Phase beta = pi/4 macht alle Richtungen fest)")
print("   D3: Mit gemeinsamer Phase fuer Kern und Richtungen: beta = pi/4 - kappa_Kern (Kern) und beta = +pi/4 (Richtungen theta = 0: theta - beta = -pi/4) => kappa_Kern = 0 (Kernwinkel 0 Grad, rho = 0, kein spurfreier Teil): unphysikalisch")
for rr in (0.0, 0.5, 0.9993, 1.0, 2.0):
    W, nW, rW = table_D2(next(iter(TRIPS)), "-", 0, A_SOLL, "nuF", 1.0, phasefree=True)
    print(f"      rho = {rr}: Rest(bis auf Phase, Kern + W phasenfrei) = {resid_free(vec_num(math.sqrt(3), math.sqrt(3) * rr, W))[0]:.4e}")

# ============================================================================================== K3
print("\n" + "=" * 118 + "\nK3  Quartik V = alpha|z|^4 + beta <z,Cz>^2 (beta > 0, H386 B2), fortgesetzt auf Psi mit festem P-Anteil\n" + "=" * 118)
print("""  Fortsetzungen (der Bestand legt keine fest, Wahl):
   V1: P nicht im Potential:  V(z) nur auf dem Kern (Kern aus C):  Minimum bei <z,Cz> = 0  <=>  tan(kappa_Kern) = rho = 1  (Form (ii), Abstand zu (i): rho = 1 gegen sqrt(1 - kappa^2/3))
   V2: C = diag(1^8, -1^8) auf ganz S wirkt auch auf W:  V = alpha|Psi|^4 + beta <Psi,C Psi>^2 mit Psi = Kern(sqrt3, ks) + W;
       <Psi,C Psi> = 3 - ks^2 + <W,C W>;  <W,C W> = nu^2 kappa^2 Q,  Q = sum_c 2 p_c^2 cos(2 theta_c);  Minimum im Winkel (bei festem |Psi| und festem Spur-Anteil sqrt3) bei <Psi,C Psi> = 0:  ks^2 = 3 + <W,C W>.
       In D2 ist ks^2 = 3 rho^2:   3 rho^2 = 3 + nu^2 kappa^2 Q.   (i) braucht nu^2 Q = -1.
   V3: Kern aus ganz M (D1): V = alpha|z|^4 + beta <z,Cz>^2 auf dem Kern allein: Minimum bei a_K = b_K <=> (i) (P steckt in b_K; Wahl aus D1).""")
print("   alpha > 0 vorausgesetzt (V nach unten beschraenkt); Minimierung im Winkel bei festem |Psi|; Spuranteil a_K = sqrt3 (Spur M = 3) fest.")
print("   Q und rho_min fuer V2:")
for lage in TRIPS:
    for dl, dd in (("delta = pi/12", math.pi / 12), ("delta = pi/12 - phi", math.pi / 12 - PHI)):
        for aname, aa in (("a = -30 Grad", math.radians(-30)), (f"a = {deg(A_SOLL):.4f} Grad", A_SOLL)):
            p = pvec(aa); ths = [2 * math.pi * c / 3 + 2 * dd for c in range(3)]
            # Kante ab hat Index c = 3 - a - b
            Q = sum(2 * p[i] ** 2 * math.cos(2 * (2 * math.pi * (3 - ab[0] - ab[1]) / 3 + 2 * dd)) for i, ab in enumerate(EDGES))
            for nuname, nu in NU.items():
                rr2 = 1 + nu**2 * KAP**2 * Q / 3
                rho_min = math.sqrt(rr2) if rr2 > 0 else float('nan')
                print(f"   {lage:18s} {dl:20s} {aname:18s} {nuname.split(' ')[0]:3s}: Q = {Q:+.9f}; rho_min = sqrt(1 + nu^2 kappa^2 Q/3) = {rho_min:.10f};  Abstand zu rho_(i) = sqrt(1 - kappa^2/3) = {math.sqrt(1-KAP**2/3):.10f}: {rho_min - math.sqrt(1-KAP**2/3):+.3e};  zu 1: {rho_min-1:+.3e};  (i) braucht nu^2 Q = -1: hier nu^2 Q = {nu**2*Q:+.6f}")
print("   Schranke der Vorab-Notiz: Abstand zu (i) bzw. (ii) < 1e-9 ?")
print("   V1: rho_min = 1 exakt (Abstand zu (ii) 0; zu (i) = %+.3e);  V3: rho = sqrt(1 - kappa^2/3) per Konstruktion (D1) (Abstand zu (i) 0, zu (ii) %+.3e)" % (1 - math.sqrt(1 - KAP**2/3), math.sqrt(1 - KAP**2/3) - 1))
# Minimum numerisch kontrollieren (V2, eine Konfiguration): Minimierung von V ueber ks
from scipy.optimize import minimize_scalar
lage0 = list(TRIPS)[0]; dd = math.pi / 12 - PHI
W0, nW0, _ = table_D2(lage0, "-", dd, A_SOLL, "nuF", 1.0)
Wc = W0 @ np.diag([1.0] * 8 + [-1.0] * 8) @ W0
alpha, beta_ = 1.0, 0.7
f = lambda ks: alpha * (3 + ks**2 + W0 @ W0) ** 2 + beta_ * (3 - ks**2 + Wc) ** 2
# bei festem |Psi|: Winkelminimierung
R2tot = 3 + 3 + W0 @ W0
g = lambda t: alpha * R2tot**2 + beta_ * ((R2tot - W0 @ W0) * math.cos(2 * t) + Wc) ** 2
r_ = minimize_scalar(lambda t: g(t), bounds=(0.01, math.pi / 2 - 0.01), method="bounded", options={"xatol": 1e-13})
print(f"   Kontrolle V2 (Lage {lage0}, delta = pi/12-phi, a_Soll, nu = 1, alpha = 1, beta = 0.7; fester Betrag |Kern|^2 = 6): Minimum im Kernwinkel bei tan = {math.tan(r_.x):.9f}  (analytisch: tan^2 = (1 - c)/(1 + c), c = -<W,CW>/6 -> {math.sqrt((1 + Wc/6)/(1 - Wc/6)):.9f}); <W,CW> = {Wc:+.4e}")
print("   Hinweis: bei festem |Psi| (Betrag Kern + W) verschiebt W den Kernwinkel; bei festem Spuranteil sqrt3 gilt die Formel 3 rho^2 = 3 + <W,CW> oben. Beide Fixierungen sind eine Wahl.")

# ============================================================================================== K4
print("\n" + "=" * 118 + "\nK4  Liste der Wahlen (Woerterbuch, Normierung)\n" + "=" * 118)
print(f"""  W1  Wie wird M = C + P als Zustand Psi auf S abgebildet?  Der Bestand gibt kein Woerterbuch fuer M; (W-K) nur fuer rho = 1, (W-C) ohne P, (W-S) nur Kommutator-Lesart der Stroeme.
      D1 (Kern aus allen Eigenwerten von M): P hat kein Bild ausser ueber die Norm b_K; D2 (Kern aus C, P als Stroeme in den Richtungen): P hat ein Bild, aber nicht im Kern.
  W2  Zuordnung der Staerke: Frobenius-Norm von P = kappa (nu = 1) gegen Lie-Homomorphismus j -> sigma Y/lambda mit lambda = 2 (nu = 1/(2 sqrt2) = {1/(2*SQ2):.6f}).  H261: 'Massen sehen den Ueberlapp, Stroeme den Anteil' (c = 2/3 o) ist selbst gesetzt, die Norm von W gegen die Spurnorm sqrt3 folgt nicht.
  W3  Stromphase: Y_ab tragen theta_c = 2 pi c/3 + 2 delta (aus den Feldphasen); ob die Phase des Stromes die des Feldes am Baum oder bei delta = pi/12 - phi ist (Wahl: delta fuer Y; H293 T7: Rest sin 6 phi = {math.sin(6*PHI):.4f}).
  W4  Orientierung/Vorzeichen: sigma (N: +1, G: -1), Vorzeichen s von P, Lage (N) gegen (G) (SA-Setzung, H293).
  W5  Phase der Fixbedingung: strikt (beta = 0) gegen bis auf Phase exp(beta L8) (H386 A2).  Bis auf Phase ist die Kern-Bedingung leer; strikt ist sie Z2 (a_K = b_K).  Die Setzung 'Kernzustand strikt J_B-fest' ist S1/T1 aus H386 (gesetzt).
  W6  Welche Teile von Psi fest sein muessen: Kern allein (-> Form (ii)), Kern + W (-> (iii)), Kern aus ganz M (-> (i) per Konstruktion).
  W7  Zuordnung Kernwinkel <-> Matrix: tan(kappa_Kern) = (spurfreie Norm)/(Spurnorm) = b/a (Frobenius); K = (1 + tan^2)/3.  Gilt fuer die Eigenwerte, nicht fuer C und P getrennt.
  W8  Fortsetzung der Quartik (K3): C auf W (V2) oder nicht (V1/V3); Betrag fest oder Spuranteil fest; alpha > 0 (V nach unten beschraenkt) und beta > 0 (gesetzt, H386).
  W9  Lage a und Zuordnung der Kanten j_ab <-> Y_ab (+,+,+) (H263/H264), B4 (a0 in {{30, 150, 270}} Grad, Seed-Liste).""")
print("\nFERTIG")
