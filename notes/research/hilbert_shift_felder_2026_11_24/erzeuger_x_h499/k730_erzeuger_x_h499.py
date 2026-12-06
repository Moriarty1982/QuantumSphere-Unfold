"""k730 (Test H499): Woher kommt der Erzeuger X der Drehungsform?  Rechenteil K0-K5 gemaess Vorab_H499.md, OHNE Urteil.
Aufruf aus diesem Ordner: python3 k730_erzeuger_x_h499.py > k730_out.txt
Bausteine (Cmat, E1, E2, Nhat, eig_sorted, angles, full_model, P0) aus k525_modell.py (relativer Pfad, wie k729).
sympy: exakte Rechnungen (Kanonischer Rahmen, Basis D); mpmath (40 Stellen): geschlossene Form im wirklichen Rahmen; numpy/scipy: Suche.
Basis: 'orig' = Basis von k525 (T = [[0,0,1],[-1,0,0],[0,-1,0]]); 'D' = D diag(1,-1,1) conj. (T -> reine Verschiebung S, H272 A2).
Eine reelle Drehung ist in beiden Basen reell (D R D liegt wieder in SO(3)); die Klasse R = SO(3) ist basisunabhaengig.
"""
import math, os, sys
import numpy as np
import sympy as sp
import mpmath as mp
from scipy.linalg import expm
from scipy.optimize import least_squares, minimize
from scipy.spatial.transform import Rotation as Rot

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as km

np.set_printoptions(linewidth=200, precision=6, suppress=False)
deg, rad = np.degrees, np.radians
P0 = km.P0; PHI = P0["phi"]; ME, MMU, MTAU = P0["me"], P0["mmu"], P0["mtau"]
R2, R3 = math.sqrt(2), math.sqrt(3)
HS = lambda A, B: np.trace(A.conj().T @ B)
nrm = lambda A: math.sqrt(abs(HS(A, A)))
def banner(s): print("\n" + "=" * 118 + "\n" + s + "\n" + "=" * 118, flush=True)
print("=" * 118); print("H499 (k730)  Erzeuger X der Drehungsform: geschlossene Form, Drehklassen R und R-Omega, Tensorteil.  K0-K5 (Rechenteil, ohne Urteil)"); print("=" * 118)

# ------------------------------------------------------------------ Messwerte, Register (wie k729)
SG = {"s12": 0.0064, "s13": 0.00056, "s23": 0.017}
MEAS = {"s12": 0.3036, "s13": 0.02248, "s23": 0.470}
REG = dict(s12=0.30405, s13=0.02180, s23=0.49449, dcp=101.5)
DCP_SCALE = 5.0                                                  # Fenster / Abstandsskala delta_CP: 5 Grad
def wrap(x): return (x + 180.0) % 360.0 - 180.0
def zreg(A): return np.array([(A["s12"] - REG["s12"]) / SG["s12"], (A["s13"] - REG["s13"]) / SG["s13"], (A["s23"] - REG["s23"]) / SG["s23"], wrap(A["dcp"] - REG["dcp"]) / DCP_SCALE])
def zmeas(A): return np.array([(A[q] - MEAS[q]) / SG[q] for q in ("s12", "s13", "s23")])
def dist2(A): return float(np.sum(zreg(A) ** 2))
def in_window(A): return bool(np.all(np.abs(zmeas(A)) <= 2.0) and abs(wrap(A["dcp"] - REG["dcp"])) <= DCP_SCALE)
def fmt(A): return f"s12={A['s12']:.6f} s13={A['s13']:.6f} s23={A['s23']:.6f} dcp={A['dcp']:.4f} |Ue1|^2={A['Ue1']:.6f}"
def row(nm, A):
    zr, zm = zreg(A), zmeas(A)
    return (f"  {nm:44s} {A['s12']:.6f} {A['s13']:.6f} {A['s23']:.6f} {A['dcp']:9.4f} | zReg(s12,s13,s23,d/5) = {zr[0]:+7.3f} {zr[1]:+8.3f} {zr[2]:+7.3f} {zr[3]:+8.3f} | d2Reg = {dist2(A):10.4g} | zMess(s12,s13,s23) = {zm[0]:+6.2f} {zm[1]:+7.2f} {zm[2]:+6.2f} | Fenster {in_window(A)}")
HDR = f"  {'Variante':44s} {'s12':8s} {'s13':8s} {'s23':8s} {'dCP/Grad':9s}"

# ------------------------------------------------------------------ Bausteine
Dm = np.diag([1.0, -1.0, 1.0]).astype(complex)
Tn = km.T.astype(complex)
eps = np.zeros((3, 3, 3))
for a_, b_, c_ in ((0, 1, 2), (1, 2, 0), (2, 0, 1)): eps[a_, b_, c_] = 1; eps[a_, c_, b_] = -1
Lk = [-1j * eps[k] for k in range(3)]                          # (L_k)_ab = -i eps_kab (H272)
nhat = np.ones(3) / R3
def Ldot(v): return sum(v[k] * Lk[k] for k in range(3))
def acomm(A, B): return A @ B + B @ A
def toD(M): return Dm @ M @ Dm                                  # orig <-> D (D = D^-1 = D^T)
def kappa_of(phi): return P0["lam"] * 6 * math.sqrt(2 / 3) * math.sin(phi / 2)
def a_of(phi): return math.radians(-P0["a0"]) - phi / 2
KAP = kappa_of(PHI); A_ = a_of(PHI)
P1 = KAP * (math.cos(A_) * km.E1 + math.sin(A_) * km.E2)        # s = +1, orig-Basis
D0 = 2 * math.pi / 3 + math.pi / 12 - PHI
C0 = km.Cmat(1.0, D0)
l0, V0 = np.linalg.eigh(C0)
UN = km.eig_sorted(km.Nhat(math.pi / 6 - PHI, 1, P0["K"]))[1]    # Neutrino-Seite unveraendert (orig-Basis, reell)
def mix_from_M(M): Ue = km.eig_sorted(M)[1]; return km.angles(Ue.conj().T @ UN)
def angb(V):                                                    # Batch-Fassung von km.angles
    P2 = np.abs(V) ** 2; s13 = P2[:, 0, 2]; s12 = P2[:, 0, 1] / (1 - s13); s23 = P2[:, 1, 2] / (1 - s13)
    J = np.imag(V[:, 0, 0] * V[:, 1, 1] * np.conj(V[:, 0, 1]) * np.conj(V[:, 1, 0]))
    c12 = np.sqrt(1 - s12); c23 = np.sqrt(1 - s23)
    cosd = (P2[:, 1, 0] - s12 * c23 ** 2 - c12 ** 2 * s23 * s13) / (2 * np.sqrt(s12 * c12 ** 2 * s23 * c23 ** 2 * s13))
    sind = J / (np.sqrt(s12 * (1 - s12) * s23 * (1 - s23) * s13) * (1 - s13))
    return dict(s12=s12, s13=s13, s23=s23, dcp=np.degrees(np.arctan2(sind, cosd)) % 360, sd=sind, Ue1=P2[:, 0, 0])
def mix_batch(M):                                               # M: (N,3,3) hermitesch, Eigenwerte > 0 (aufsteigend = nach |lambda|)
    w, V = np.linalg.eigh(M)
    return angb(np.conj(np.transpose(V, (0, 2, 1))) @ UN)
def rotmat(r): return Rot.from_rotvec(r).as_matrix()
def LpDparams(W_orig):
    """W_orig (reelle Drehung in der orig-Basis) -> (t, u) in der Basis D mit W_D = exp(i t u.L)."""
    WD = (Dm @ W_orig @ Dm).real; rv = Rot.from_matrix(WD).as_rotvec(); t = np.linalg.norm(rv)
    return t, (-rv / t if t > 0 else np.zeros(3))
# Kontrolle: exp(i t u.L) = Drehung um -t u
_u = np.array([0.3, -0.5, 0.8]); _u /= np.linalg.norm(_u); _t = 0.7
print(f"  Kontrolle: expm(i t u.L) = Rot(rotvec = -t u): max Abw. {np.abs(expm(1j*_t*Ldot(_u)) - rotmat(-_t*_u)).max():.1e}")

# ================================================================== K0
banner("K0  Kontrolle: X, ||X||, Bruchteile (H498) und Form von C und P in der Basis D (H272 A2)")
def solve_X(P, C):
    l, V = np.linalg.eigh(C); Pt = V.conj().T @ P @ V; Xt = np.zeros((3, 3), complex)
    for m in range(3):
        for n in range(3):
            if m != n: Xt[m, n] = -1j * Pt[m, n] / (l[n] - l[m])
    return V @ Xt @ V.conj().T
X = solve_X(P1, C0)
print(f"  P0: phi = {PHI}, kappa = {KAP:.12f}, a = {deg(A_):.6f} Grad, s = +1; delta0 = {deg(D0):.6f} Grad; Eigenwerte C0 = {l0}")
print(f"  X hermitesch {np.abs(X-X.conj().T).max():.1e}; Probe i[X,C0]-P: {np.abs(1j*(X@C0-C0@X)-P1).max():.2e}; ||X|| = {nrm(X):.8f} (H498: 0.08687099); ||P|| = {nrm(P1):.8f}")
J01, J12, J02 = [(lambda a, b: (lambda M: (M.__setitem__((a, b), 1j), M.__setitem__((b, a), -1j), M)[2])(np.zeros((3, 3), complex)))(a, b) for a, b in ((0, 1), (1, 2), (0, 2))]
Ja = [J01, J12, J02]
Xanti = sum(HS(j, X).real / 2 * j for j in Ja)
symb = []
for i in range(3):
    for j in range(i + 1, 3):
        M = np.zeros((3, 3), complex); M[i, j] = M[j, i] = 1; symb.append(M)
for dvec in ([1, -1, 0], [1, 1, -2]): symb.append(np.diag(np.array(dvec, float)).astype(complex))
circ_s = Tn + Tn @ Tn
Q = []
for m in [circ_s / nrm(circ_s)] + [m / nrm(m) for m in symb]:
    v = m.copy()
    for q in Q: v = v - HS(q, v) * q
    if nrm(v) > 1e-10: Q.append(v / nrm(v))
Xsym = sum(HS(q, X) * q for q in Q[1:])
fa, fs = nrm(Xanti) ** 2 / nrm(X) ** 2, nrm(Xsym) ** 2 / nrm(X) ** 2
print(f"  Bruchteile ||X_anti||^2/||X||^2 = {fa:.6f} (H498: 0.280873), ||X_sym||^2/||X||^2 = {fs:.6f} (H498: 0.719127); Rest {nrm(X-Xanti-Xsym)**2/nrm(X)**2:.2e}")
# Form von C, P in der Basis D (sympy exakt)
dd, rr, kk, aa = sp.symbols("delta rho kappa a", real=True)
Ts = sp.Matrix([[0, 0, 1], [-1, 0, 0], [0, -1, 0]]); Dsp = sp.diag(1, -1, 1)
Ssp = sp.simplify(Dsp * Ts * Dsp)
Lsp = [sp.Matrix(3, 3, lambda a, b, k=k: -sp.I * sp.LeviCivita(k, a, b)) for k in range(3)]
Ln_sp = (Lsp[0] + Lsp[1] + Lsp[2]) / sp.sqrt(3)
Cd_sp = Dsp * (sp.eye(3) + rr / sp.sqrt(2) * (sp.exp(sp.I * dd) * Ts + sp.exp(-sp.I * dd) * Ts * Ts)) * Dsp
Cform = sp.eye(3) + rr / sp.sqrt(2) * (sp.cos(dd) * (Ssp + Ssp.T) + sp.sin(dd) * sp.sqrt(3) * Ln_sp)
res_C = (Cd_sp - Cform).applyfunc(lambda x: sp.simplify(sp.expand_complex(x.rewrite(sp.cos))))
print(f"  (sympy exakt) D T D = S (reine Verschiebung): {Ssp.tolist()};  C_D(rho,delta) - [1 + rho/sqrt2 (cos d (S+S^T) + sin d (1,1,1).L)] = 0: {res_C == sp.zeros(3, 3)}")
Ln_ = sp.simplify(Ln_sp)
print(f"  (sympy exakt) S + S^T = 3 n n^T - 1 = 2 - 3 L_n^2 : {sp.simplify(Ssp + Ssp.T - (2 * sp.eye(3) - 3 * Ln_ * Ln_)) == sp.zeros(3, 3)}   (L_n = n.L, n = (1,1,1)/sqrt3)")
E1s = sp.I * (-sp.Matrix(3, 3, lambda i, j: 1 if (i, j) == (0, 1) else 0) + sp.Matrix(3, 3, lambda i, j: 1 if (i, j) == (1, 0) else 0) + sp.Matrix(3, 3, lambda i, j: 1 if (i, j) == (1, 2) else 0) - sp.Matrix(3, 3, lambda i, j: 1 if (i, j) == (2, 1) else 0)) / 2
Eb = lambda i, j: sp.Matrix(3, 3, lambda r_, c_: 1 if (r_, c_) == (i, j) else 0)
E2s = sp.I * (Eb(0, 1) - Eb(1, 0) + Eb(1, 2) - Eb(2, 1)) / (2 * sp.sqrt(3)) - sp.I * (Eb(0, 2) - Eb(2, 0)) / sp.sqrt(3)
print(f"  (sympy) E1, E2 numerisch gleich km.E1, km.E2: {np.abs(np.array(E1s.evalf(), complex)-km.E1).max():.1e}, {np.abs(np.array(E2s.evalf(), complex)-km.E2).max():.1e}")
Pd_sp = Dsp * (kk * (sp.cos(aa) * E1s + sp.sin(aa) * E2s)) * Dsp
Bsp = [sp.simplify(sp.expand_complex((Lsp[k] * Pd_sp).trace() / 2)) for k in range(3)]
resP = (Pd_sp - sum((Bsp[k] * Lsp[k] for k in range(3)), sp.zeros(3, 3))).applyfunc(lambda x: sp.simplify(sp.expand_complex(x)))
print(f"  (sympy exakt) D P D = B.L mit B_k = Spur(L_k D P D)/2: B = {[sp.simplify(b) for b in Bsp]};  Rest = 0: {resP == sp.zeros(3, 3)};  n.B = {sp.simplify(sum(Bsp)/sp.sqrt(3))};  |B|^2 = {sp.simplify(sum(b**2 for b in Bsp))} (= kappa^2/2)")
BV = np.array([float(sp.N(b.subs({kk: KAP, aa: A_}))) for b in Bsp])
print(f"  B (Zahlen, Basis D) = {BV}; |B| = {np.linalg.norm(BV):.10f}; kappa/sqrt2 = {KAP/R2:.10f}; n.B = {BV@nhat:.2e}")
B2V = np.cross(BV, nhat)                                       # b2 = B x n
print(f"  B x n = {B2V}; |B x n| = {np.linalg.norm(B2V):.10f}")
print(f"  Zahlenprobe C0_D - [1 + (1/sqrt2)(cos d0 (S+S^T) + sin d0 sqrt3 L_n)] : {np.abs(toD(C0) - (np.eye(3) + (math.cos(D0)*(np.array(Ssp.evalf(),float)+np.array(Ssp.evalf(),float).T) + math.sin(D0)*R3*Ldot(nhat))/R2)).max():.1e};  P_D - B.L : {np.abs(toD(P1) - Ldot(BV)).max():.1e}")

# ================================================================== K1
banner("K1  Geschlossene Form X = alpha (b.L) + beta {n.L, b.L},  b = B x n  (Basis D)")
c_s, d_s, b_s, p_s = sp.symbols("c d b p", real=True)
x1, x2, y1, y2 = sp.symbols("x1 x2 y1 y2", real=True)
L1, L2, L3 = Lsp
C0c = c_s * sp.eye(3) + d_s * L3 * L3 + b_s * L3            # kanonischer Rahmen: n = e3, B = p e1 (B x n = -p e2), C0 = c + d L_n^2 + b L_n
Pc = p_s * L1
u1, u2 = p_s * L1, -p_s * L2                                # u1 = B.L, u2 = (B x n).L
Xc = x1 * u1 + x2 * u2 + (L3 * (y1 * u1 + y2 * u2) + (y1 * u1 + y2 * u2) * L3)
eqs = sp.expand(sp.I * (Xc * C0c - C0c * Xc) - Pc)
sol = sp.solve(list(eqs), [x1, x2, y1, y2], dict=True)[0]
gp, gm = sp.symbols("g_plus g_minus", real=True)       # g_pm = 1/(lambda_pm - lambda_0) = 1/(d +- b)
print("  (sympy exakt, kanonischer Rahmen, allgemeines c, d, b) Loesung des allgemeinen Ansatzes (Vektorteil x1 B + x2 B x n, Tensorteil {L_n, y1 B + y2 B x n}):")
print(f"      {sol}")
print(f"      d.h. x1 = 0, y1 = 0 (B selbst tritt nicht auf); x2 = b/(b^2-d^2) = (g+ - g-)/2 : {sp.simplify(sol[x2] - (1/(d_s+b_s) - 1/(d_s-b_s))/2) == 0};  y2 = -d/(b^2-d^2) = (g+ + g-)/2 : {sp.simplify(sol[y2] - (1/(d_s+b_s) + 1/(d_s-b_s))/2) == 0}")
print(f"      Rest i[X,C0]-P mit dieser Loesung: {sp.simplify((sp.I*(Xc*C0c-C0c*Xc)-Pc).subs(sol)) == sp.zeros(3,3)}")
print("      Ergebnis: X = alpha (b.L) + beta {n.L, b.L},  b = B x n,  alpha = (g+ - g-)/2 (halbe Differenz),  beta = (g+ + g-)/2 (Mittel),  g+- = 1/(lambda+- - lambda_0)")
print("      wobei lambda+ der Eigenwert zum L_n-Eigenwert +1 und lambda- zu -1 ist (Umlaufzustaende), lambda_0 zur Achse (L_n = 0); C0 = c + d L_n^2 + b L_n: lambda_0 = c, lambda+- = c + d +- b.")
nA = sp.simplify((L1 * L1).trace()); nT = sp.simplify(((L3*L2+L2*L3)*(L3*L2+L2*L3)).trace()); nT1 = sp.simplify(((L3*L1+L1*L3)*(L3*L1+L1*L3)).trace())
cross = sp.simplify((L2 * (L3*L2+L2*L3)).trace())
print(f"  (sympy exakt) Normen: Spur(L_k^2) = {nA}; Spur({{L3,L2}}^2) = {nT} ; Spur({{L3,L1}}^2) = {nT1}; Spur(L2 {{L3,L2}}) = {cross} (Vektor- und Tensorteil orthogonal; Tensor reell symmetrisch, Vektor imaginaer antisymmetrisch)")
print(f"      => ||X||^2 = 2|b|^2 (alpha^2 + beta^2);  Bruchteil Vektorteil = alpha^2/(alpha^2+beta^2) = ((g+ - g-)^2) / (2 (g+^2 + g-^2)),  Tensorteil = (g+ + g-)^2 / (2 (g+^2 + g-^2))")
# Zahlen im wirklichen Rahmen
def gaps_D(delta, rho=1.0):
    l0_ = 1 + R2 * rho * math.cos(delta)
    lp = 1 + rho / R2 * (-math.cos(delta) + R3 * math.sin(delta)); lm = 1 + rho / R2 * (-math.cos(delta) - R3 * math.sin(delta))
    return l0_, lp, lm
def closed_form_X(Bv, delta, rho=1.0):
    l0_, lp, lm = gaps_D(delta, rho); gp_, gm_ = 1 / (lp - l0_), 1 / (lm - l0_)
    al, be = (gp_ - gm_) / 2, (gp_ + gm_) / 2
    b2 = np.cross(Bv, nhat); Lb = Ldot(b2); Ln = Ldot(nhat)
    return al * Lb + be * acomm(Ln, Lb), al, be, (l0_, lp, lm), (gp_, gm_)
Xcf_D, al0, be0, lam3, gg = closed_form_X(BV, D0)
print(f"  Wirklicher Rahmen (Basis D, delta0 = {deg(D0):.6f} Grad): lambda_0 = {lam3[0]:.10f}, lambda_+ = {lam3[1]:.10f}, lambda_- = {lam3[2]:.10f}; Eigenwerte C0 numerisch {l0}")
print(f"      Zuordnung: lambda_0 = Elektron (Achse), lambda_+ = {lam3[1]:.4f} (tau), lambda_- = {lam3[2]:.4f} (mu); Luecken lambda_+ - lambda_0 = {lam3[1]-lam3[0]:.8f}, lambda_- - lambda_0 = {lam3[2]-lam3[0]:.8f}")
print(f"      g+ = {gg[0]:.10f}, g- = {gg[1]:.10f};  alpha = (g+ - g-)/2 = {al0:+.10f};  beta = (g+ + g-)/2 = {be0:+.10f};  alpha/beta = {al0/be0:+.8f}")
XD_num = toD(X)
print(f"      Rest X_D(numerisch aus H498) - [alpha b.L + beta {{n.L, b.L}}] = {np.abs(XD_num - Xcf_D).max():.2e} (Doppelte Genauigkeit)")
bnorm2 = np.linalg.norm(B2V) ** 2
Xv_D = al0 * Ldot(B2V); Xt_D = be0 * acomm(Ldot(nhat), Ldot(B2V))
fv = nrm(Xv_D) ** 2 / nrm(Xcf_D) ** 2; ft = nrm(Xt_D) ** 2 / nrm(Xcf_D) ** 2
print(f"      Bruchteile aus alpha, beta: Vektorteil {fv:.6f}, Tensorteil {ft:.6f};  Formel alpha^2/(alpha^2+beta^2) = {al0**2/(al0**2+be0**2):.6f};  H498: 0,280873 / 0,719127;  ||X|| aus Formel {nrm(Xcf_D):.8f} = sqrt(2) |b| sqrt(alpha^2+beta^2) = {R2*np.linalg.norm(B2V)*math.sqrt(al0**2+be0**2):.8f}")
print(f"      Vektorteil = X_anti aus H498: ||D X_v D - X_anti|| = {nrm(toD(Xv_D) - Xanti):.2e}; Tensorteil = X_sym: ||D X_t D - X_sym|| = {nrm(toD(Xt_D) - Xsym):.2e}")
# mpmath 40 Stellen
mp.mp.dps = 40
phi_m = mp.mpf("0.0395773407"); lam_m = mp.mpf(2) / 3
kap_m = lam_m * 6 * mp.sqrt(mp.mpf(2) / 3) * mp.sin(phi_m / 2); a_m = -mp.mpf(30) * mp.pi / 180 - phi_m / 2
d0_m = 2 * mp.pi / 3 + mp.pi / 12 - phi_m
def Em(i, j): M = mp.zeros(3, 3); M[i, j] = 1; return M
I_ = mp.mpc(0, 1); r3m = mp.sqrt(3); r2m = mp.sqrt(2)
Tm = mp.matrix([[0, 0, 1], [-1, 0, 0], [0, -1, 0]])
E1m = I_ * (-Em(0, 1) + Em(1, 0) + Em(1, 2) - Em(2, 1)) / 2
E2m = I_ * (Em(0, 1) - Em(1, 0) + Em(1, 2) - Em(2, 1)) / (2 * r3m) - I_ * (Em(0, 2) - Em(2, 0)) / r3m
Dmm = mp.diag([1, -1, 1])
C0m = mp.eye(3) + (mp.exp(I_ * d0_m) * Tm + mp.exp(-I_ * d0_m) * Tm * Tm) / r2m
Pm = kap_m * (mp.cos(a_m) * E1m + mp.sin(a_m) * E2m)
Lm_ = [mp.matrix(3, 3) for _ in range(3)]
for k in range(3):
    for a_ in range(3):
        for b_ in range(3): Lm_[k][a_, b_] = -I_ * int(eps[k, a_, b_])
CD = Dmm * C0m * Dmm; PD = Dmm * Pm * Dmm
Bm = [sum((Lm_[k] * PD)[i, i] for i in range(3)) / 2 for k in range(3)]
nm_ = [1 / r3m] * 3
b2m = [Bm[1] * nm_[2] - Bm[2] * nm_[1], Bm[2] * nm_[0] - Bm[0] * nm_[2], Bm[0] * nm_[1] - Bm[1] * nm_[0]]
Ldm = lambda v: v[0] * Lm_[0] + v[1] * Lm_[1] + v[2] * Lm_[2]
Lnm = Ldm(nm_); Lbm = Ldm(b2m)
l0m = 1 + r2m * mp.cos(d0_m); lpm = 1 + (-mp.cos(d0_m) + r3m * mp.sin(d0_m)) / r2m; lmm = 1 + (-mp.cos(d0_m) - r3m * mp.sin(d0_m)) / r2m
gpm, gmm = 1 / (lpm - l0m), 1 / (lmm - l0m); alm, bem = (gpm - gmm) / 2, (gpm + gmm) / 2
Xm = alm * Lbm + bem * (Lnm * Lbm + Lbm * Lnm)
resm = I_ * (Xm * CD - CD * Xm) - PD
mxn = lambda M: max(abs(M[i, j]) for i in range(3) for j in range(3))
print(f"  mpmath (40 Stellen), Basis D: ||i[X_cf, C0] - P||_max = {mp.nstr(mxn(resm), 5)};  X_cf hermitesch: {mp.nstr(mxn(Xm - Xm.H), 5)};  n.B = {mp.nstr(sum(Bm)/r3m, 5)}")
projC = (lpm * (Lnm * Lnm + Lnm) / 2 + lmm * (Lnm * Lnm - Lnm) / 2 + l0m * (mp.eye(3) - Lnm * Lnm))
print(f"      Spektralform C0_D = lambda_0 (1 - L_n^2) + lambda_+ (L_n^2 + L_n)/2 + lambda_- (L_n^2 - L_n)/2: Rest {mp.nstr(mxn(CD - projC), 5)}")
hsm = lambda A, B: sum((A.H * B)[i, i] for i in range(3))
nX = mp.sqrt(abs(hsm(Xm, Xm))); nV = mp.sqrt(abs(hsm(alm * Lbm, alm * Lbm)))
print(f"      ||X|| = {mp.nstr(nX, 20)}; Bruchteil Vektorteil = {mp.nstr(nV**2/nX**2, 15)}, Tensorteil = {mp.nstr(1 - nV**2/nX**2, 15)}; alpha = {mp.nstr(alm, 20)}, beta = {mp.nstr(bem, 20)}")
print(f"      Differenz zu Doppelte-Genauigkeit-Werten: alpha {float(alm)-al0:+.1e}, beta {float(bem)-be0:+.1e}, Bruchteil {float(nV**2/nX**2)-fv:+.1e}")
# Tabelle ueber delta bei festem P
print("\n  Tabelle ueber delta (rho = 1, P fest = P0 in Basis D, B x n fest):  alpha = (g+ - g-)/2, beta = (g+ + g-)/2")
print(f"  {'delta/rad':>10s} {'delta/Grad':>10s} | {'lam_0':>9s} {'lam_+':>9s} {'lam_-':>9s} | {'g+':>9s} {'g-':>9s} | {'alpha':>9s} {'beta':>9s} {'alpha/beta':>10s} | {'Bruchteil Vektor':>16s} {'Tensor':>8s} | {'||X||':>9s} | Rest vs direkt")
dlist = [D0 - 0.2, D0 - 0.05, D0, D0 + 0.05, D0 + 0.2, 0.3, 0.5, 1.0, math.pi / 2, 1.8, 2.0, 2.6, math.pi, 4.0, 4.5, 5.0, 5.5, 6.0]
for dl in dlist:
    Xc_, al_, be_, lm3, g2 = closed_form_X(BV, dl)
    Cd_ = toD(km.Cmat(1.0, dl)); Xd_ = solve_X(Ldot(BV), Cd_)
    f_ = nrm(al_ * Ldot(B2V)) ** 2 / nrm(Xc_) ** 2
    tag = " (delta0)" if abs(dl - D0) < 1e-12 else ""
    print(f"  {dl:10.5f} {deg(dl):10.4f} | {lm3[0]:9.5f} {lm3[1]:9.5f} {lm3[2]:9.5f} | {g2[0]:9.4f} {g2[1]:9.4f} | {al_:9.4f} {be_:9.4f} {(al_/be_ if abs(be_)>1e-12 else float('nan')):10.4f} | {f_:16.6f} {1-f_:8.6f} | {nrm(Xc_):9.5f} | {np.abs(Xc_-Xd_).max():.1e}{tag}")
print("  (die Nullstellen der Luecken liegen bei tan(delta) = +-sqrt3, d.h. delta = 60, 120, 240, 300 Grad: dort divergieren g+ bzw. g-)")

# ================================================================== K2 / K3
banner("K2  Klasse R: W = exp(i t u.L) (reelle Drehung, 3 Parameter), M = W C0 W^dagger, Mischung wie k729")
print("  Basis: W ist in der Basis D reell (exp(i t u.L) = reelle Drehung um -t u) und, da D R D wieder in SO(3) liegt, auch in der orig-Basis reell; Klasse R = SO(3) in beiden Basen gleich.")
print("  Beobachtung: R C0 R^T = c + d (n'.L)^2 + b (n'.L) mit n' = R n (nur die Achse n' zaehlt; die Drehung um n selbst wirkt nicht): effektiv 2 Parameter.")
rng = np.random.default_rng(730)
NS = 200000
Rs = Rot.random(NS, random_state=730).as_matrix()
Ms = Rs @ C0 @ np.transpose(Rs, (0, 2, 1))
AB = mix_batch(Ms)
chk = [mix_from_M(Ms[i]) for i in range(5)]
print(f"  Kontrolle Batch gegen km.angles (5 Faelle): max Abw. s12 {max(abs(chk[i]['s12']-AB['s12'][i]) for i in range(5)):.1e}, s23 {max(abs(chk[i]['s23']-AB['s23'][i]) for i in range(5)):.1e}, dcp {max(abs(wrap(chk[i]['dcp']-AB['dcp'][i])) for i in range(5)):.1e}")
print(f"  Stichprobe {NS} gleichverteilte Drehungen (Haar-Mass); erreichte Bereiche:")
for q in ("s12", "s13", "s23", "dcp"):
    a = AB[q]; print(f"      {q:4s}: min {a.min():.12g}  max {a.max():.12g}  Perzentile 5/50/95: {np.percentile(a,[5,50,95])}")
print(f"      s23 - 1/2: min {np.min(AB['s23']-0.5):.2e} max {np.max(AB['s23']-0.5):.2e};  | |sin d| - 1 |: max {np.max(abs(abs(AB['sd'])-1)):.2e};  dcp in {{90, 270}} bis {max(np.min(abs(wrap(AB['dcp'][:] - 90))*(np.sin(rad(AB['dcp']))>0)), 0):.1e} (90) / Abw. max {np.max(np.minimum(abs(wrap(AB['dcp']-90)), abs(wrap(AB['dcp']-270)))):.2e}")
z12 = (AB["s12"] - REG["s12"]) / SG["s12"]; z13 = (AB["s13"] - REG["s13"]) / SG["s13"]; z23 = (AB["s23"] - REG["s23"]) / SG["s23"]; zd = wrap(AB["dcp"] - REG["dcp"]) / DCP_SCALE
D2 = z12**2 + z13**2 + z23**2 + zd**2
w12 = abs((AB["s12"] - MEAS["s12"]) / SG["s12"]) <= 2; w13 = abs((AB["s13"] - MEAS["s13"]) / SG["s13"]) <= 2; w23 = abs((AB["s23"] - MEAS["s23"]) / SG["s23"]) <= 2; wd = abs(wrap(AB["dcp"] - REG["dcp"])) <= DCP_SCALE
print(f"  Anteil der Stichprobe im Fenster: s12 {w12.mean():.4f}, s13 {w13.mean():.4f}, s23 {w23.mean():.4f}, delta_CP {wd.mean():.4f}; s12&s13&s23 {np.mean(w12&w13&w23):.4f}; alle vier {np.mean(w12&w13&w23&wd):.4f}; Anzahl alle vier: {int(np.sum(w12&w13&w23&wd))}")
def Mclass_R(r): R = rotmat(r); return R @ C0 @ R.T
def resid_reg(A): return zreg(A)
def fun_R(r): return resid_reg(mix_from_M(Mclass_R(r)))
starts = list(Rot.from_matrix(Rs[np.argsort(D2)[:30]]).as_rotvec()) + list(rng.normal(size=(30, 3)))
best = []
for r0 in starts:
    try:
        sol_ = least_squares(fun_R, r0, xtol=1e-14, ftol=1e-14, gtol=1e-14)
        best.append((float(np.sum(sol_.fun ** 2)), sol_.x))
    except Exception as e_: pass
best.sort(key=lambda t: t[0])
d2_best, r_best = best[0]
A_best = mix_from_M(Mclass_R(r_best))
print(f"  Lokale Verfeinerung (60 Starts, least_squares auf (zReg_s12, zReg_s13, zReg_s23, dd/5 Grad)): kleinster Abstand^2 = {d2_best:.6f}")
print(HDR); print(row("Register (full_model)", km.full_model(P0))); print(row("Klasse R: Minimum Abstand zum Register", A_best))
nprime = rotmat(r_best) @ nhat   # nur im Sinn 'orig-Basis': n ist in orig-Basis (1,1,1)/sqrt3?  (Achse der Basis D; in orig: D n)
nprime_D = toD(np.eye(3)).real @ rotmat(r_best) @ Dm.real @ nhat if False else (Dm.real @ rotmat(r_best) @ Dm.real) @ nhat
print(f"  Achse n' = R n (Basis D) = {nprime_D}; Winkel zwischen n' und n = {deg(math.acos(min(1.0, nprime_D@nhat))):.4f} Grad; Beitrag: s12/s13 haengen nur von n' ab")
vals = sorted(set(round(b_[0], 6) for b_ in best))[:6]
print(f"  Verschiedene lokale Minima (Abstand^2, gerundet): {vals}")
print("  Je Groesse einzeln erreichbar (kleinster |z| zum Register, Klasse R):")
for qi, q in enumerate(("s12", "s13", "s23", "dcp")):
    zq = np.abs(resid_reg(AB)) if False else None
    arr = [z12, z13, z23, zd][qi]
    i0 = int(np.argmin(np.abs(arr)))
    f1 = lambda r, qi=qi: np.array([fun_R(r)[qi]])
    s_ = least_squares(f1, Rot.from_matrix(Rs[i0]).as_rotvec(), xtol=1e-15, ftol=1e-15, gtol=1e-15)
    Aq = mix_from_M(Mclass_R(s_.x))
    print(f"      {q:4s}: kleinstes |z| = {abs(s_.fun[0]):.3e}  (Stichprobe: {abs(arr[i0]):.3e});  dabei {fmt(Aq)}")
# Fenster-Suche (Hinge)
def hinge(A):
    zm = zmeas(A); return np.array([max(abs(zm[0]) - 2, 0), max(abs(zm[1]) - 2, 0), max(abs(zm[2]) - 2, 0), max(abs(wrap(A["dcp"] - REG["dcp"])) - DCP_SCALE, 0) / DCP_SCALE])
fun_hR = lambda r: hinge(mix_from_M(Mclass_R(r)))
hv = []
for r0 in starts:
    s_ = least_squares(fun_hR, r0, xtol=1e-14, ftol=1e-14, gtol=1e-14); hv.append((float(np.sum(s_.fun ** 2)), s_.x))
hv.sort(key=lambda t: t[0]); Ah = mix_from_M(Mclass_R(hv[0][1]))
print(f"  Fenster-Suche (Verletzung: Hinge-Residuen zu 2 sigma der Messung und 5 Grad von 101,5): kleinste Verletzung^2 = {hv[0][0]:.4f} (in Einheiten sigma^2 bzw. (Grad/5)^2); dabei {fmt(Ah)}; hinge = {hinge(Ah)}")
print(f"  => Fenster erreicht (Klasse R): {in_window(Ah)}   (s23 = 1/2 liegt {zmeas({'s12':0,'s13':0,'s23':0.5})[2]:+.2f} sigma neben der Messung 0,470, innerhalb 2 sigma; delta_CP = 90 oder 270 Grad liegt {abs(wrap(90-REG['dcp'])):.1f} bzw. {abs(wrap(270-REG['dcp'])):.1f} Grad vom Registerwert 101,5)")

banner("K3  Grund fuer s23 = 1/2 und |delta_CP| = 90 Grad in der ganzen Klasse R")
print("  Befund aus K2: s23 und delta_CP sind in der Stichprobe auf Rundungsfehler konstant (s23 = 1/2, delta_CP in {90, 270}).")
# 1. exakt (sympy): Projektoren auf m = +-1
nx, ny, nz, q1, q2, q3 = sp.symbols("n_x n_y n_z q_1 q_2 q_3", real=True)
Ln_s = nx * Lsp[0] + ny * Lsp[1] + nz * Lsp[2]
qv = sp.Matrix([q1, q2, q3])
unit = {nz: sp.sqrt(1 - nx**2 - ny**2)}
Pp = (Ln_s * Ln_s + Ln_s) / 2; Pm_ = (Ln_s * Ln_s - Ln_s) / 2
diff_pm = sp.simplify((qv.T * Pp * qv)[0] - (qv.T * Pm_ * qv)[0])
sumpm = sp.rem(sp.expand((qv.T * (Pp + Pm_) * qv)[0] - (qv.dot(qv) - (nx*q1 + ny*q2 + nz*q3)**2)), nx**2 + ny**2 + nz**2 - 1, nz)
print(f"  (sympy exakt, n' = (nx,ny,nz) reell, |n'| = 1, q reell beliebig) Projektoren auf L_n' = +1/-1: P+- = (L_n'^2 +- L_n')/2")
print(f"      q^T P+ q - q^T P- q = q^T L_n' q = {diff_pm}   (L_n' ist imaginaer antisymmetrisch: q^T L q = 0 fuer reelles q)")
print(f"      q^T (P+ + P-) q - (|q|^2 - (n'.q)^2) modulo |n'|^2 = 1 : {sumpm}   (P+ + P- = L_n'^2 = 1 - n' n'^T)")
print("      => |<v_mu|q>|^2 = |<v_tau|q>|^2 = (|q|^2 - (n'.q)^2)/2 fuer jeden reellen Vektor q; die Neutrino-Eigenvektoren (Spalten von N-hat) sind reell (H173/H269)")
print("      => |U_mu j|^2 = |U_tau j|^2 fuer alle j, und |U_e j|^2 = (n'.q_j)^2 (Achse = Elektron, reell).")
u1, u2, u3 = sp.symbols("u1 u2 u3", positive=True)             # |U_e1|^2, |U_e2|^2, |U_e3|^2 mit u1 + u2 + u3 = 1
P2 = sp.Matrix([[u1, u2, u3], [(1-u1)/2, (1-u2)/2, (1-u3)/2], [(1-u1)/2, (1-u2)/2, (1-u3)/2]])   # Zeilen mu, tau gleich (Spaltensummen 1)
S13 = u3; S12 = u2 / (1 - u3); S23 = P2[1, 2] / (1 - S13)
num = sp.simplify((P2[1, 0] - S12 * (1 - S23) - (1 - S12) * S23 * S13).subs(u1, 1 - u2 - u3))
print(f"  (sympy exakt) Mit |U_mu j|^2 = |U_tau j|^2 und Einheitlichkeit: s23 = {sp.simplify(S23)};  Zaehler von cos(delta_CP): P2[mu,1] - s12 c23^2 - c12^2 s23 s13 = {num}  => cos(delta_CP) = 0, |sin(delta_CP)| = 1")
print("      (kein Zugriff auf Vorzeichen: delta_CP = +90 oder 270 Grad; das Vorzeichen folgt aus Jarlskog J.)")
# 2. Antiunitaere Symmetrie
def Sigma_check(M):
    Ue = km.eig_sorted(M)[1]; G = Ue.conj().T @ Ue.conj()
    return np.abs(G)
Mt = Mclass_R(Rot.random(1, random_state=5).as_rotvec()[0])
print(f"  Antiunitaere Symmetrie: fuer ein zufaelliges M = R C0 R^T: |Ue^dagger conj(Ue)| (Zeilen/Spalten e, mu, tau) =\n{Sigma_check(Mt).round(12)}  -> conj(v_mu) ~ v_tau, conj(v_tau) ~ v_mu, conj(v_e) ~ v_e (Permutationsmatrix mu <-> tau)")
print("      d.h. die antiunitaere Abbildung K (komplexe Konjugation) vertauscht die Eigenraeume mu und tau und laesst e fest; sie wirkt auf die reellen Neutrino-Spalten trivial (N-hat reell).")
print("      Aequivalent: conj(M) = M(-n') = Pi M Pi^T mit Pi = Drehung um pi um eine Achse senkrecht zu n' (A = Pi, A conj(M) A^dagger = M), und conj(C0) = C(-delta) = Pi C0 Pi^T.")
# 3. Probe: >= 1000 zufaellige (u,t)
NP = 5000
uu = rng.normal(size=(NP, 3)); uu /= np.linalg.norm(uu, axis=1)[:, None]; tt = rng.uniform(0, math.pi, NP)
Rp = Rot.from_rotvec(uu * tt[:, None]).as_matrix()
ABp = mix_batch(Rp @ C0 @ np.transpose(Rp, (0, 2, 1)))
dev23 = np.abs(ABp["s23"] - 0.5); devd = np.abs(np.abs(ABp["sd"]) - 1)
print(f"  Probe 1 (Batch, {NP} zufaellige (u, t), t in [0, pi]): max |s23 - 1/2| = {dev23.max():.2e}; max ||sin d| - 1| = {devd.max():.2e}; max Abw. delta_CP von {{90,270}} = {np.max(np.minimum(abs(wrap(ABp['dcp']-90)), abs(wrap(ABp['dcp']-270)))):.2e} Grad; Verteilung dcp: 90: {np.mean(abs(wrap(ABp['dcp']-90))<1e-3):.3f}, 270: {np.mean(abs(wrap(ABp['dcp']-270))<1e-3):.3f}")
ia = int(np.argmax(dev23)); ib = int(np.argmax(devd))
print(f"      groesste Abweichung bei s23: (u, t) = ({uu[ia]}, {tt[ia]:.4f}), s13 = {ABp['s13'][ia]:.3e}; bei sin d: ({uu[ib]}, {tt[ib]:.4f}), s13 = {ABp['s13'][ib]:.3e}  (grosse Abweichungen nur nahe s13 -> 0 / Entartungsrauschen)")
dev1 = [];  devs = []
for i in range(1000):
    A_ = mix_from_M(Rp[i] @ C0 @ Rp[i].T); dev1.append(abs(A_["s23"] - 0.5)); devs.append(abs(abs(A_["sd"]) - 1))
print(f"  Probe 2 (km.angles, einzeln, 1000 Faelle): max |s23 - 1/2| = {max(dev1):.2e}; max ||sin d| - 1| = {max(devs):.2e}")
# mpmath 40 Stellen
mp.mp.dps = 40
def mp_mix(Rn):
    Rm_ = mp.matrix(3, 3)
    for i in range(3):
        for j in range(3): Rm_[i, j] = mp.mpf(float(Rn[i, j]))
    # Orthogonalisierung in 40 Stellen: Gram-Schmidt der Spalten
    cols = []
    for j in range(3):
        v = Rm_[:, j]
        for c_ in cols: v = v - (c_.T * v)[0] * c_
        cols.append(v / mp.norm(v))
    Rm_ = mp.matrix(3, 3)
    for j in range(3):
        for i in range(3): Rm_[i, j] = cols[j][i]
    Cm0 = mp.eye(3) + (mp.exp(I_ * d0_m) * Tm + mp.exp(-I_ * d0_m) * Tm * Tm) / r2m
    Mm = Rm_ * Cm0 * Rm_.T
    Ev, Vv = mp.eighe(Mm) if hasattr(mp, "eighe") else mp.eigh(Mm)
    idx = sorted(range(3), key=lambda k: abs(Ev[k]))
    Unm = mp.matrix(3, 3)
    for i in range(3):
        for j in range(3): Unm[i, j] = mp.mpf(float(UN[i, j]))
    cols = []
    for j in range(3):                                         # UN auf 40 Stellen orthonormieren (reell)
        v = Unm[:, j]
        for c_ in cols: v = v - (c_.T * v)[0] * c_
        cols.append(v / mp.norm(v))
    U = mp.matrix(3, 3)
    for r_, k in enumerate(idx):
        for j in range(3): U[r_, j] = sum(mp.conj(Vv[i, k]) * cols[j][i] for i in range(3))
    P2_ = [[abs(U[i, j])**2 for j in range(3)] for i in range(3)]
    s13_ = P2_[0][2]; s23_ = P2_[1][2] / (1 - s13_); s12_ = P2_[0][1] / (1 - s13_)
    J_ = mp.im(U[0, 0] * U[1, 1] * mp.conj(U[0, 1]) * mp.conj(U[1, 0]))
    sind_ = J_ / (mp.sqrt(s12_ * (1 - s12_) * s23_ * (1 - s23_) * s13_) * (1 - s13_))
    return s12_, s13_, s23_, sind_
dm1 = dm2 = 0
for i in range(12):
    s12_, s13_, s23_, sind_ = mp_mix(Rp[i])
    dm1 = max(dm1, abs(s23_ - mp.mpf(1) / 2)); dm2 = max(dm2, abs(abs(sind_) - 1))
print(f"  Probe 3 (mpmath, 40 Stellen, 12 zufaellige Drehungen): max |s23 - 1/2| = {mp.nstr(dm1, 5)}; max ||sin d| - 1| = {mp.nstr(dm2, 5)}")
print("  Folge (Bereich der erreichbaren Werte, Klasse R): s23 = 1/2 und |delta_CP| = 90 Grad fest; s12 und s13 durch die Achse n' = R n frei (|U_ej|^2 = (n'.q_j)^2), s23 und delta_CP nicht.")
# zusaetzlich: welche Achsen n' erfuellen Register s12, s13?
print(f"  Zusatz: Achse, die s12 und s13 des Registers trifft (aus dem Minimum oben, Basis D): n' = {nprime_D}; Abstand n' - n = {np.linalg.norm(nprime_D - nhat):.6f} (Winkel {deg(math.acos(min(1.0, nprime_D@nhat))):.4f} Grad)")

# ================================================================== K4
banner("K4  Klasse R-Omega: W = Omega R und W = R Omega (Omega = diag(exp(i w_k)), w_0 = 0 gesetzt: 2 Phasen), M = W C0 W^dagger")
print("  Omega ist diagonal: es vertauscht mit D, daher gleich in beiden Basen. Reihenfolge 'Omega.R': M = Omega (R C0 R^T) Omega^dagger (effektiv 4 Parameter);  'R.Omega': M = R (Omega C0 Omega^dagger) R^T (5 Parameter).")
def Mclass(p, order):
    R = rotmat(p[:3]); Om = np.diag(np.exp(1j * np.array([0.0, p[3], p[4]])))
    return Om @ R @ C0 @ R.T @ Om.conj().T if order == "O.R" else R @ Om @ C0 @ Om.conj().T @ R.T
def fun_reg(p, order): return zreg(mix_from_M(Mclass(p, order)))
def fun_hinge(p, order): return hinge(mix_from_M(Mclass(p, order)))
NST = 160
rngp = np.random.default_rng(7301)
res4 = {}
for order in ("O.R", "R.O"):
    best_reg = []; best_win = []
    for it in range(NST):
        p0 = np.concatenate([Rot.random(random_state=int(rngp.integers(1 << 30))).as_rotvec(), rngp.uniform(-0.3, 0.3, 2)])
        try:
            s_ = least_squares(fun_reg, p0, args=(order,), method="trf", xtol=1e-14, ftol=1e-14, gtol=1e-14)
            best_reg.append((float(np.sum(s_.fun ** 2)), s_.x))
            s2 = least_squares(fun_hinge, p0, args=(order,), method="trf", xtol=1e-14, ftol=1e-14, gtol=1e-14)
            best_win.append((float(np.sum(s2.fun ** 2)), s2.x))
        except Exception: pass
    best_reg.sort(key=lambda t: t[0]); best_win.sort(key=lambda t: t[0])
    res4[order] = (best_reg, best_win)
    nz_reg = sum(1 for b_ in best_reg if b_[0] < 1e-12); nz_win = sum(1 for b_ in best_win if b_[0] < 1e-12)
    print(f"\n  Reihenfolge {order}: {len(best_reg)} Starts; Register: kleinster Abstand^2 = {best_reg[0][0]:.3e}, davon {nz_reg} Starts mit Abstand^2 < 1e-12; Fenster-Suche: kleinste Verletzung^2 = {best_win[0][0]:.3e}, {nz_win} Starts mit Verletzung 0")
    A_r = mix_from_M(Mclass(best_reg[0][1], order)); A_w = mix_from_M(Mclass(best_win[0][1], order))
    print(HDR); print(row(f"{order}: Minimum Abstand zum Register", A_r)); print(row(f"{order}: Fenster-Minimum", A_w))
    print(f"      Fenster erreicht (ja/nein): {in_window(A_w)}")

# kleinste Parametergroesse: Penalty-Fortsetzung (Kosten wo |w|^2 + wt t^2, mit t = |Drehvektor|; Nebenbedingung als wachsende Strafe)
def hinge2(A):
    zm = zmeas(A); return np.array([max(abs(zm[0]) - 1.99, 0), max(abs(zm[1]) - 1.99, 0), max(abs(zm[2]) - 1.99, 0), max(abs(wrap(A["dcp"] - REG["dcp"])) - 4.98, 0) / DCP_SCALE])
def min_cost(order, mode, wo, wt, seeds):
    best_ = None
    for p0 in seeds:
        p = np.array(p0, float)
        for lam in (3.0, 30.0, 300.0, 3000.0, 30000.0):
            def rs(q, lam=lam):
                A = mix_from_M(Mclass(q, order))
                pen = zreg(A) if mode == "register" else hinge2(A)
                return np.concatenate([[math.sqrt(wo) * q[3], math.sqrt(wo) * q[4]], math.sqrt(wt) * q[:3], lam * pen])
            try: p = least_squares(rs, p, method="trf", xtol=1e-14, ftol=1e-14, gtol=1e-14).x
            except Exception: break
        A = mix_from_M(Mclass(p, order))
        viol = np.abs(zreg(A)).max() if mode == "register" else (0.0 if in_window(A) else 1.0)
        ok = (viol < 2e-3) if mode == "register" else (viol == 0.0)
        cost = wo * (p[3] ** 2 + p[4] ** 2) + wt * float(np.sum(p[:3] ** 2))
        if ok and (best_ is None or cost < best_[0]): best_ = (cost, p)
    return best_
print("\n  Kleinste Parametergroesse (Kosten = wo (w_1^2 + w_2^2) + wt t^2, t = Drehwinkel in rad = |Drehvektor|, Nebenbedingung per Strafe; je 30 Startwerte aus den Loesungen oben):")
sol4 = {}
for order in ("O.R", "R.O"):
    seeds_reg = [b_[1] for b_ in res4[order][0] if b_[0] < 1e-10][:30]
    seeds_win = [b_[1] for b_ in res4[order][1] if b_[0] < 1e-12][:30]
    for mode, seeds in (("register", seeds_reg), ("fenster", seeds_win)):
        for cname, wo, wt in (("|w|^2 + t^2", 1.0, 1.0), ("nur t^2", 1e-6, 1.0), ("nur |w|^2", 1.0, 1e-6)):
            o = min_cost(order, mode, wo, wt, seeds)
            sol4[(order, mode, cname)] = o
            if o is None: print(f"      {order}, {mode:8s}, Kosten {cname:11s}: keine Loesung gefunden"); continue
            p = o[1]; W = rotmat(p[:3]); t_, u_ = LpDparams(W); A = mix_from_M(Mclass(p, order))
            tilt = deg(math.acos(min(1.0, (Dm.real @ W @ Dm.real @ nhat) @ nhat)))
            print(f"      {order}, {mode:8s}, Kosten {cname:11s}: w = (0, {deg(p[3]):+.3f}, {deg(p[4]):+.3f}) Grad (|w| = {deg(math.hypot(p[3], p[4])):.3f}); t = {deg(t_):.3f} Grad, Kipp n -> R n = {tilt:.3f} Grad; ergibt {fmt(A)}; Fenster {in_window(A)}")
print("  (Kosten 'nur t^2' fixiert die Eichung der Drehung um n; bei 'nur |w|^2' ist t beliebig.)")
# Vergleich mit H272 B2 und Vektorteil von X
Cf, rho_f_, de_f_ = None, None, None
def fit_masses(P, masses, d0):
    sq = np.sqrt(np.array(masses)); tgt = sq / sq[2]
    f = lambda q: np.sort(abs(np.linalg.eigvalsh(km.Cmat(q[0], q[1]) + P)))
    res = lambda q: (f(q)[:2] / f(q)[2] - tgt[:2]) / tgt[:2]
    r = least_squares(res, [1.0, d0], xtol=1e-15, ftol=1e-15, gtol=1e-15); return r.x
rho_f_, de_f_ = fit_masses(P1, (ME, MMU, MTAU), km.START_D)
Mfull = km.Cmat(rho_f_, de_f_) + P1
def b2_phases(M):
    Z = np.array([M[(k + 1) % 3, (k + 2) % 3] for k in range(3)]); Zc = np.array([km.Cmat(rho_f_, de_f_)[(k + 1) % 3, (k + 2) % 3] for k in range(3)])
    ph = np.angle(Zc) + np.angle(Z / Zc); phb = ph.mean()
    return np.array([0.0, -(ph[2] - phb), ph[1] - phb]), abs(Z)
al_orig, r_orig = b2_phases(Mfull)
al_D, r_D = b2_phases(toD(Mfull) if False else toD(Mfull))
# in der Basis D (wie k489): Kantenphasen mit den Vorzeichen von D
def b2_phases_D():
    MD_ = toD(Mfull); CD_ = toD(km.Cmat(rho_f_, de_f_))
    Z = np.array([MD_[(k + 1) % 3, (k + 2) % 3] for k in range(3)]); Zc = np.array([CD_[(k + 1) % 3, (k + 2) % 3] for k in range(3)])
    ph = np.angle(Zc) + np.angle(Z / Zc); phb = ph.mean()
    return np.array([0.0, -(ph[2] - phb), ph[1] - phb]), abs(Z)
al_D, r_D = b2_phases_D()
print(f"\n  H272 B2 (Fit an gemessene Massen: rho = {rho_f_:.10f}, delta_e = {deg(de_f_):.6f} Grad): Ortsphasen alpha (Grad), Basis D wie k489: {deg(al_D)} (H272: 0; 2,09; 1,08); orig-Basis: {deg(al_orig)}; Kantenbetraege r = {r_D}")
Om_B2 = np.diag(np.exp(1j * al_D))
# Vektorteil von X: Drehung
Xv_orig = toD(Xv_D); Xt_orig = toD(Xt_D)
Wv = expm(1j * Xv_orig); tv, uv = LpDparams(Wv.real)
print(f"  Vektorteil von X (Basis D: X_v = alpha (b.L)): Drehung W_v = exp(i X_v) ist reell: {np.abs(Wv.imag).max():.1e}; t_v = {deg(tv):.4f} Grad ({tv:.6f} rad), u_v (Basis D) = {uv}; |alpha||b|sqrt2... ||X_v||_HS = {nrm(Xv_orig):.6f}")
print(f"      u_v . n = {uv@nhat:+.6f} (b = B x n steht senkrecht auf n);  u_v . B = {uv@BV/np.linalg.norm(BV):+.6f}; Winkel zu B x n: {deg(math.acos(abs(uv@B2V)/np.linalg.norm(B2V))):.4f} Grad")
print("\n  Vergleich der angepassten Loesungen (Fenster / Register) mit Ortsphasen aus H272 B2 (Grad) = (0; 2,09; 1,08) und t_v, u_v des Vektorteils:")
for key, o in sol4.items():
    if o is None or key[2] != "|w|^2 + t^2": continue
    p = o[1]; t_, u_ = LpDparams(rotmat(p[:3]))
    print(f"      {key}: w = (0, {deg(p[3]):+.3f}, {deg(p[4]):+.3f}); t = {deg(t_):.3f} Grad (t_v = {deg(tv):.3f}); u = {u_}  Winkel(u, u_v) = {deg(math.acos(min(1.0, abs(u_@uv)))):.2f} Grad")
print("\n  Punkt ohne Anpassung: Omega aus H272 B2 (Basis D) und Drehung = exp(i Vektorteil von X) (Basis orig; X_v in orig = D X_v,D D):")
Mpts = {
    "nur Omega_B2 (ohne Drehung)": Om_B2 @ C0 @ Om_B2.conj().T,
    "nur Drehung exp(iX_v) (= H498 K3 Stromanteil)": Wv @ C0 @ Wv.conj().T,
    "Omega_B2 . exp(iX_v)  [M = Om W C W^+ Om^+]": Om_B2 @ Wv @ C0 @ Wv.conj().T @ Om_B2.conj().T,
    "exp(iX_v) . Omega_B2  [M = W Om C Om^+ W^+]": Wv @ Om_B2 @ C0 @ Om_B2.conj().T @ Wv.conj().T,
    "Omega_B2^-1 . exp(iX_v)": Om_B2.conj().T @ Wv @ C0 @ Wv.conj().T @ Om_B2,
    "exp(iX_v) . Omega_B2^-1": Wv @ Om_B2.conj().T @ C0 @ Om_B2 @ Wv.conj().T,
    "exp(-iX_v) . Omega_B2": Wv.conj().T @ Om_B2 @ C0 @ Om_B2.conj().T @ Wv,
}
print(HDR)
for nm, M in Mpts.items(): print(row(nm, mix_from_M(M)))
print("\n  Zusatz K4 (halb angepasst):")
Om_B2_ph = al_D
def fit_R_given_Omega(order):
    out_ = []
    for it in range(40):
        r0 = Rot.random(random_state=int(rngp.integers(1 << 30))).as_rotvec()
        f_ = lambda r: zreg(mix_from_M(Mclass(np.concatenate([r, Om_B2_ph[1:]]), order)))
        s_ = least_squares(f_, r0, xtol=1e-14, ftol=1e-14, gtol=1e-14); out_.append((float(np.sum(s_.fun ** 2)), s_.x))
    out_.sort(key=lambda t: t[0]); return out_[0]
for order in ("O.R", "R.O"):
    d2_, r_ = fit_R_given_Omega(order); A = mix_from_M(Mclass(np.concatenate([r_, Om_B2_ph[1:]]), order)); t_, u_ = LpDparams(rotmat(r_))
    print(row(f"{order}: Omega_B2 fest, R frei (min Abstand)", A) + f"   t = {deg(t_):.3f} Grad")
def fit_Omega_given_R(order):
    out_ = []
    rv = Rot.from_matrix(Wv.real).as_rotvec()
    for it in range(40):
        w0 = rngp.uniform(-0.3, 0.3, 2)
        f_ = lambda w: zreg(mix_from_M(Mclass(np.concatenate([rv, w]), order)))
        s_ = least_squares(f_, w0, xtol=1e-14, ftol=1e-14, gtol=1e-14); out_.append((float(np.sum(s_.fun ** 2)), s_.x))
    out_.sort(key=lambda t: t[0]); return out_[0]
for order in ("O.R", "R.O"):
    d2_, w_ = fit_Omega_given_R(order); A = mix_from_M(Mclass(np.concatenate([Rot.from_matrix(Wv.real).as_rotvec(), w_]), order))
    print(row(f"{order}: R = exp(iX_v) fest, Omega frei (min Abstand)", A) + f"   w = (0, {deg(w_[0]):+.3f}, {deg(w_[1]):+.3f}) Grad")
print(f"  Spektren: C0 = {l0}; Omega.W.C0.W+.Omega+ = {np.linalg.eigvalsh(Mpts['Omega_B2 . exp(iX_v)  [M = Om W C W^+ Om^+]'])}")
print("  Zum Vergleich: volle Drehungsform (H498) M_D = exp(iX) C0 exp(-iX) und Register:")
MDf = expm(1j * X) @ C0 @ expm(-1j * X)
print(row("M_D = e^{iX} C0 e^{-iX} (H498)", mix_from_M(MDf))); print(row("Register (full_model)", km.full_model(P0)))

# ================================================================== K5
banner("K5  Was traegt der Tensorteil?  Mischung mit nur Vektorteil, nur Tensorteil, beiden; beta-Anstieg")
print("  X = X_v + X_t mit X_v = alpha (b.L) (Strom, G_anti), X_t = beta {n.L, b.L} (G_sym); M = exp(iX') C0 exp(-iX')")
def Mexp(Xg): U = expm(1j * Xg); return U @ C0 @ U.conj().T
print(HDR)
print(row("C0 allein (X = 0)", mix_from_M(C0)))
print(row("nur Vektorteil X_v", mix_from_M(Mexp(Xv_orig))))
print(row("nur Tensorteil X_t", mix_from_M(Mexp(Xt_orig))))
print(row("beide: X_v + X_t = X", mix_from_M(Mexp(Xv_orig + Xt_orig))))
print("  beta-Anstieg (X_v + s X_t, s = beta/beta_voll):")
for s_ in (0.0, 0.25, 0.5, 0.75, 1.0):
    A = mix_from_M(Mexp(Xv_orig + s_ * Xt_orig)); print(row(f"s = {s_:4.2f}  (beta = {s_*be0:+.5f})", A))
print("  Zusatz (erste Ordnung, additiv): C0 + i[X',C0] mit X' = X_v bzw. X_t (die Summe ist C0 + P):")
for nm, Xg in (("C0 + i[X_v,C0]", Xv_orig), ("C0 + i[X_t,C0]", Xt_orig), ("C0 + i[X,C0] = C0 + P", Xv_orig + Xt_orig)):
    Mx = C0 + 1j * (Xg @ C0 - C0 @ Xg); print(row(nm, mix_from_M(Mx)) + f"   (Spektrum {np.linalg.eigvalsh(Mx)})")
print("  Zusatz: i[X_v,C0] und i[X_t,C0] einzeln (Beitrag zu P):")
for nm, Xg in (("i[X_v,C0]", Xv_orig), ("i[X_t,C0]", Xt_orig)):
    Pc_ = 1j * (Xg @ C0 - C0 @ Xg); print(f"      {nm}: ||.|| = {nrm(Pc_):.6f}, <P, .>/||P||^2 = {HS(P1, Pc_).real/nrm(P1)**2:+.6f}, Anteil in G_anti = span(j_ab): {sum(abs(HS(j,Pc_))**2/4 for j in Ja)/nrm(Pc_)**2:.4f}")
print("\nFertig.")
