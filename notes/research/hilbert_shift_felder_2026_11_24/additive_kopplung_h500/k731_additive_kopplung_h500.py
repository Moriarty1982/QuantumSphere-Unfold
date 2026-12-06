"""k731 (Test H500): Warum koppelt P additiv?  Rechenteil K0-K3 gemaess Vorab_H500.md, OHNE Urteil (K4 = Textpruefung in k731_fundstellen.md).
Aufruf aus diesem Ordner: python3 k731_additive_kopplung_h500.py > k731_out.txt
Bausteine (Cmat, E1, E2, Nhat, eig_sorted, angles, P0, START_D, solve_charged-Idee) aus k525_modell.py (relativer Pfad, wie k729/k730).
Gruppenaufbau (Ortsgruppe 12 Elemente, Zuordnungen Z00-Z11, act, rep_e, ocopies) von Hand aus k475_test_h258.py uebernommen (k475 laesst sich nicht
importieren, ohne k471 auszufuehren); Vergleich mit k475_out.txt in K3.
sympy: exakte Dimensionen; mpmath (40 Stellen): K1; numpy/scipy: Zahlen.
"""
import math, os, sys, itertools
import numpy as np
import sympy as sp
import mpmath as mp
from scipy.linalg import expm
from scipy.optimize import least_squares, fsolve, brentq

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
print("=" * 118); print("H500 (k731)  Warum koppelt P additiv?  K0-K3 (Rechenteil, ohne Urteil)"); print("=" * 118)

SG = {"s12": 0.0064, "s13": 0.00056, "s23": 0.017}
MEAS = {"s12": 0.3036, "s13": 0.02248, "s23": 0.470}
REG = dict(s12=0.30405, s13=0.02180, s23=0.49449, dcp=101.5)
def wrap(x): return (x + 180.0) % 360.0 - 180.0
def in_window(A): return bool(all(abs((A[q] - MEAS[q]) / SG[q]) <= 2.0 for q in SG) and abs(wrap(A["dcp"] - REG["dcp"])) <= 5.0)
def wmax(A):   # groesste Auslastung des Fensters (<= 1: drin)
    return max(max(abs((A[q] - MEAS[q]) / SG[q]) / 2.0 for q in SG), abs(wrap(A["dcp"] - REG["dcp"])) / 5.0)
def fmt(A): return f"s12={A['s12']:.6f} s13={A['s13']:.6f} s23={A['s23']:.6f} dcp={A['dcp']:.4f}"

# ------------------------------------------------------------------ Bausteine
Tn = km.T.astype(complex); T2n = Tn @ Tn
KAP = 2.0 / 3.0 * 6 * math.sqrt(2 / 3) * math.sin(PHI / 2); A_ = math.radians(-30.0) - PHI / 2
def Pmat(t=1.0): return t * KAP * (math.cos(A_) * km.E1 + math.sin(A_) * km.E2)
P1 = Pmat()
D0 = 2 * math.pi / 3 + math.pi / 12 - PHI
C0 = km.Cmat(1.0, D0); l0 = np.linalg.eigvalsh(C0)
UN = km.eig_sorted(km.Nhat(math.pi / 6 - PHI, 1, 2.0 / 3.0))[1]
def mix_from_M(M): Ue = km.eig_sorted(M)[1]; return km.angles(Ue.conj().T @ UN)
def circ_basis(): return [np.eye(3, dtype=complex) / math.sqrt(3), Tn / math.sqrt(3), T2n / math.sqrt(3)]   # orthonormal in HS (komplex)
CB = circ_basis()
def circ_part(M): return sum(HS(b, M) * b for b in CB)
def charged_part(M): return M - circ_part(M)
def solve_X(P, C):
    l, V = np.linalg.eigh(C); Pt = V.conj().T @ P @ V; Xt = np.zeros((3, 3), complex)
    for m in range(3):
        for n in range(3):
            if m != n: Xt[m, n] = -1j * Pt[m, n] / (l[n] - l[m])
    return V @ Xt @ V.conj().T
def jm(a, b):
    M = np.zeros((3, 3), complex); M[a, b] = 1j; M[b, a] = -1j; return M
J01, J12, J02 = jm(0, 1), jm(1, 2), jm(0, 2); JA = [J01, J12, J02]
symb = []
for i in range(3):
    for j in range(i + 1, 3):
        M = np.zeros((3, 3), complex); M[i, j] = M[j, i] = 1; symb.append(M)
for dvec in ([1, -1, 0], [1, 1, -2]): symb.append(np.diag(np.array(dvec, float)).astype(complex))
circ_s = Tn + T2n; circ_a = 1j * (Tn - T2n)
Q = []
for m in [circ_s / nrm(circ_s)] + [m / nrm(m) for m in symb]:
    v = m.copy()
    for q in Q: v = v - HS(q, v) * q
    if nrm(v) > 1e-10: Q.append(v / nrm(v))
GSYM = Q[1:]                                       # 4 ON-Matrizen
GANTI = [km.E1, km.E2]
def split_G(M):                                    # M in G -> (anti, sym, Rest) Normen
    a = sum(HS(b, M) * b for b in GANTI); s = sum(HS(b, M) * b for b in GSYM)
    return nrm(a), nrm(s), nrm(M - a - s)
def seed_delta(P, rho, target_det, d_start):
    f = lambda d: np.linalg.det(km.Cmat(rho, d) + P).real - target_det
    return fsolve(lambda d: [f(d[0])], [d_start], xtol=1e-15)[0]
DETC0 = float(np.prod(l0))

# ================================================================== K0
banner("K0  Kontrolle: Registerwerte, X, M_D, M_A (Reste gegen k729_out / k730_out)")
FULL = km.full_model(P0)
print(f"  full_model: {fmt(FULL)}  (Register 0.30405 / 0.0218 / 0.49449 / 101.5; k729: 0.304046 0.021797 0.494488 101.5106)")
for k, ref in (("s12", 0.304046), ("s13", 0.021797), ("s23", 0.494488), ("dcp", 101.5106)):
    print(f"      {k}: Abweichung gegen k729_out (6 Stellen gedruckt): {FULL[k]-ref:+.2e}")
print(f"  kappa = {KAP:.12f} (k729: 0.064625308748), a = {deg(A_):.6f} Grad (k729: -31.133807), delta0 = {deg(D0):.6f} Grad, Eigenwerte C0 {l0}")
X = solve_X(P1, C0)
print(f"  X: hermitesch {np.abs(X-X.conj().T).max():.1e}; ||i[X,C0]-P|| = {np.abs(1j*(X@C0-C0@X)-P1).max():.2e}; ||X|| = {nrm(X):.8f} (k729: 0.08687099)")
Xa = sum(HS(j, X).real / 2 * j for j in JA); Xs = sum(HS(q, X) * q for q in GSYM)
print(f"  Bruchteile X: anti {nrm(Xa)**2/nrm(X)**2:.6f} (0.280873), sym {nrm(Xs)**2/nrm(X)**2:.6f} (0.719127); Rest {nrm(X-Xa-Xs)**2/nrm(X)**2:.1e}")
U = expm(1j * X); MD = U @ C0 @ U.conj().T
print(f"  M_D: hermitesch {np.abs(MD-MD.conj().T).max():.1e}; Spektrum-Abw. zu C0 {np.abs(np.linalg.eigvalsh(MD)-l0).max():.2e}; Probe ||M_D-C0-P|| = {nrm(MD-C0-P1):.6e} (k729: 3.525543e-03)")
rho_A = math.sqrt(1 - KAP ** 2 / 3); DE_A = seed_delta(P1, rho_A, DETC0, math.radians(132.6376))
M_A = km.Cmat(rho_A, DE_A) + P1
print(f"  M_A (Seed-Fit am Spektrum von C0): rho = {rho_A:.12f}, delta_e = {deg(DE_A):.9f} Grad (k729/H496: 0.9993036858 / 132.637564); Spektrum-Abw. zu C0 {np.abs(np.linalg.eigvalsh(M_A)-l0).max():.2e}")
MIX_A = mix_from_M(M_A); MIX_D = mix_from_M(MD)
print(f"  Mischung M_A: {fmt(MIX_A)}   (k729: 0.304045 0.021797 0.494488 101.5107)")
print(f"  Mischung M_D: {fmt(MIX_D)}")

# ================================================================== K1
banner("K1  Kennzeichnung der additiven Form (mpmath, 40 Stellen; phi = phi_seed aus m_e/m_mu und K = 2/3, damit M_A exakt isospektral zu C0)")
mp.mp.dps = 40
I_ = mp.mpc(0, 1); r2m, r3m = mp.sqrt(2), mp.sqrt(3)
def Em(i, j): M = mp.zeros(3, 3); M[i, j] = 1; return M
Tm = mp.matrix([[0, 0, 1], [-1, 0, 0], [0, -1, 0]])
E1m = I_ * (-Em(0, 1) + Em(1, 0) + Em(1, 2) - Em(2, 1)) / 2
E2m = I_ * (Em(0, 1) - Em(1, 0) + Em(1, 2) - Em(2, 1)) / (2 * r3m) - I_ * (Em(0, 2) - Em(2, 0)) / r3m
ratio = mp.mpf("0.51099895") / mp.mpf("105.6583755")
def lam_th(th): return sorted([1 + r2m * mp.cos(th + 2 * mp.pi * k / 3) for k in range(3)], key=lambda v: abs(v))
th_s = mp.findroot(lambda th: (lam_th(th)[0] / lam_th(th)[1]) ** 2 - ratio, mp.mpf("0.2222"))
phi_s = mp.pi / 12 - th_s
print(f"  theta_seed = {mp.nstr(th_s, 25)}, phi_seed = {mp.nstr(phi_s, 25)} (P0 phi = {PHI}; Differenz {mp.nstr(phi_s-mp.mpf(PHI),3)}); Seed-Eigenwerte {[mp.nstr(v, 15) for v in lam_th(th_s)]}")
kap_m = mp.mpf(2) / 3 * 6 * mp.sqrt(mp.mpf(2) / 3) * mp.sin(phi_s / 2); a_m = -mp.pi / 6 - phi_s / 2
Pm = kap_m * (mp.cos(a_m) * E1m + mp.sin(a_m) * E2m)
def Cm(rho, d): return mp.eye(3) + rho / r2m * (mp.exp(I_ * d) * Tm + mp.exp(-I_ * d) * Tm * Tm)
d0_m = 2 * mp.pi / 3 + th_s
C0m = Cm(1, d0_m)
rho_m = mp.sqrt(1 - kap_m ** 2 / 3)
detS = mp.fprod(lam_th(th_s))
dE_m = mp.findroot(lambda d: mp.re(mp.det(Cm(rho_m, d) + Pm)) - detS, mp.radians(mp.mpf("132.637564")))
MAm = Cm(rho_m, dE_m) + Pm
def eigm(M): E, _ = mp.eigh(M); return sorted([mp.re(e) for e in E])
eA, e0, eS = eigm(MAm), eigm(C0m), sorted([mp.re(v) for v in lam_th(th_s)])
print(f"  kappa = {mp.nstr(kap_m, 20)}, rho = sqrt(1-kappa^2/3) = {mp.nstr(rho_m, 25)}, delta_e = {mp.nstr(mp.degrees(dE_m), 20)} Grad (Klasse der Messung)")
print(f"  K1(i): max |Eigenwert(M_A) - Eigenwert(C0)| = {mp.nstr(max(abs(a-b) for a, b in zip(eA, e0)), 5)};  gegen Seed-Formel 1+sqrt2 cos(theta+2 pi k/3): {mp.nstr(max(abs(a-b) for a, b in zip(eA, eS)), 5)}")
print(f"        Eigenwerte M_A = {[mp.nstr(v, 20) for v in eA]}; Spur = {mp.nstr(sum(eA), 25)}, Spur(M_A^2) = {mp.nstr(sum(v*v for v in eA), 25)}")
hsm = lambda A, B: sum((A.H * B)[i, i] for i in range(3))
mxn = lambda M: max(abs(M[i, j]) for i in range(3) for j in range(3))
cb_m = [mp.eye(3) / r3m, Tm / r3m, Tm * Tm / r3m]
Zm = sum((hsm(b, MAm) * b for b in cb_m), mp.zeros(3, 3))
rest_m = MAm - Zm
print(f"  K1(ii): geladener Teil von M_A (M_A minus HS-Projektion auf span{{1,T,T^2}}) minus P: max-Rest {mp.nstr(mxn(rest_m-Pm), 5)}")
print(f"          ungeladener Teil minus C(rho, delta_e): max-Rest {mp.nstr(mxn(Zm-Cm(rho_m, dE_m)), 5)};  <T,M_A>/3 = rho e^{{i delta}}/sqrt2: Betrag*sqrt2 = {mp.nstr(abs(hsm(Tm, MAm)/3)*r2m, 20)} , arg = {mp.nstr(mp.degrees(mp.arg(hsm(Tm, MAm))), 20)} Grad")
print(f"          ungeladener Teil von M_A hat die Parameter (rho, delta_e) = ({mp.nstr(rho_m,12)}, {mp.nstr(mp.degrees(dE_m),12)} Grad); C0 hat (1, {mp.nstr(mp.degrees(d0_m),12)} Grad): Differenz rho {mp.nstr(rho_m-1,6)}, delta {mp.nstr(mp.degrees(dE_m-d0_m),8)} Grad")
# K1 (iii): Punkte der Bahn von C0 mit geladenem Teil genau P
print("  K1(iii): Punkte M = Z + P (Z in span{1,T,T^2} hermitesch) mit Spektrum(M) = Spektrum(C0): Spur M = 3 -> Z = 1 + (rho/sqrt2)(e^{id}T + e^{-id}T^2); Spur M^2 = 6 -> rho^2 = 1-kappa^2/3; det M = det C0 -> Kubik in delta.")
rho_f = math.sqrt(1 - KAP ** 2 / 3)
def roots_delta(P, rho, tdet, n=20000):
    ds = np.linspace(0, 2 * math.pi, n + 1); fv = np.array([np.linalg.det(km.Cmat(rho, d) + P).real - tdet for d in ds])
    return [brentq(lambda d: np.linalg.det(km.Cmat(rho, d) + P).real - tdet, ds[i], ds[i + 1], xtol=1e-15) for i in range(n) if fv[i] * fv[i + 1] < 0]
rts = roots_delta(P1, rho_f, DETC0)
print(f"   Loesungen delta in [0, 2pi) bei rho = {rho_f:.10f}: {len(rts)}; delta (Grad) = {[round(float(deg(r)),6) for r in rts]}")
for r in rts: print(f"      delta = {deg(r):10.6f}: Spektrum-Abw. {np.abs(np.linalg.eigvalsh(km.Cmat(rho_f, r)+P1)-l0).max():.1e}, alle Eigenwerte > 0: {bool(np.all(np.linalg.eigvalsh(km.Cmat(rho_f, r)+P1)>0))}")
# Fortsetzung t -> 0
print("   Fortsetzung P_t = tP, rho_t = sqrt(1 - t^2 kappa^2/3), delta_t verfolgt (t = 1 -> 0):")
ends = []
for r in rts:
    d = r
    for t in np.linspace(1, 0, 401)[1:]:
        Pt = Pmat(t); rt = math.sqrt(1 - (t * KAP) ** 2 / 3)
        d = fsolve(lambda x: [np.linalg.det(km.Cmat(rt, x[0]) + Pt).real - DETC0], [d], xtol=1e-14)[0]
    ends.append(d % (2 * math.pi))
th_n = math.pi / 12 - PHI
exp_ends = sorted([(th_n + k * 2 * math.pi / 3) % (2 * math.pi) for k in range(3)] + [(-th_n - k * 2 * math.pi / 3) % (2 * math.pi) for k in range(3)])
print(f"   Endpunkte delta(0) (Grad) = {sorted(round(float(deg(e)),5) for e in ends)}; erwartet theta+{{0,120,240}} und gespiegelt = {[round(float(deg(e)),5) for e in exp_ends]}")
print(f"   Zahl der Punkte der Bahn von C0 mit geladenem Teil genau P: {len(rts)} (alle 6 haengen bei t=0 an rho = 1); je Z3-Klasse und Spiegelung einer. Die 24 Loesungen aus H496 enthalten die 6 mit Spektrum = Spektrum(C0).")
# Gesamtzaehlung 24 (H496): Eigenwerte eps_j c s_j
s_seed = np.sort(l0); cnt = {}
for eps in itertools.product((1, -1), repeat=2):
    e3 = np.array([1, eps[0], eps[1]]); c = 3.0 / np.sum(e3 * s_seed)
    r2 = (6 * c * c - 3 - KAP ** 2) / 3
    if r2 <= 0: cnt[tuple(int(v) for v in e3)] = (c, None, 0, None); continue
    rr = math.sqrt(r2); tdet = c ** 3 * np.prod(e3) * np.prod(s_seed)
    rt_ = roots_delta(P1, rr, tdet); cnt[tuple(int(v) for v in e3)] = (c, rr, len(rt_), np.sort(e3 * c * s_seed))
tot = sum(v[2] for v in cnt.values())
for k, v in cnt.items(): print(f"      Vorzeichenmuster (Seed-Eigenwerte sortiert) {k}: c = {v[0]:.6f}, rho = {v[1]}, Loesungen {v[2]}, Spektrum {v[3]}")
print(f"   Summe ueber 4 Muster (Muster und globales Vorzeichen -> 8 gaebe doppelt): {tot} Loesungen (k727: 24 mit rho = 0.99930, 1.05390, 2.07791, 2.19476)")

# ================================================================== K2
banner("K2  zweite Ordnung: W_A (M_A = W_A C0 W_A^dagger, X_A = -i log W_A senkrecht zu span{1,T,T^2}), geladener Teil von M_D, ungeladene Teile")
print("  Verfahren: M_A und C0 hermitesch mit Eigenwerten aufsteigend; V_A, V_0 Eigenvektoren (Spalten). W(phi) = V_A diag(e^{i phi_j}) V_0^dagger (loest W C0 W^dagger = M_A fuer jede Phasenwahl phi).")
print("  Eichfreiheit: Rechtsmultiplikation mit zirkulantem Unitaeren (= V_0 diag V_0^dagger) bzw. Linksmultiplikation mit Unitaeren, die mit M_A vertauschen; beides sind die 3 Phasen phi_j.")
print("  Fixierung: 3 reelle Gleichungen Re/Im<T,X_A> = 0 (komplex, 2 reell) und Im-Teil der Spur: <1,X_A> = 0; X_A = Hauptzweig -i log W (Eigenphasen in (-pi,pi]); Start phi = 0 nach Phasenausrichtung <v0_j, vA_j> > 0 reell.")
def logU(W):
    w, V = np.linalg.eig(W); ph = np.angle(w)
    return V @ np.diag(ph) @ np.linalg.inv(V)
def Xgen(MA, C):
    l0_, V0_ = np.linalg.eigh(C); lA_, VA_ = np.linalg.eigh(MA)
    for j in range(3): VA_[:, j] *= np.exp(-1j * np.angle(np.vdot(V0_[:, j], VA_[:, j])))
    def Xof(ph):
        W = VA_ @ np.diag(np.exp(1j * ph)) @ V0_.conj().T; Xm = logU(W); return (Xm + Xm.conj().T) / 2, W
    def res(ph):
        Xm, _ = Xof(ph); t = HS(Tn, Xm); return [np.trace(Xm).real, t.real, t.imag]
    sol = fsolve(res, np.zeros(3), xtol=1e-15)
    Xm, W = Xof(sol); return Xm, W, sol, np.max(np.abs(res(sol)))
def A_of_t(t):
    Pt = Pmat(t); kt = t * KAP; rho = math.sqrt(1 - kt ** 2 / 3); d = seed_delta(Pt, rho, DETC0, D0)
    return Pt, rho, d, km.Cmat(rho, d) + Pt
# H499-Form: B, b, n (Basis D)
Dm = np.diag([1.0, -1.0, 1.0]).astype(complex)
eps3 = np.zeros((3, 3, 3))
for a_, b_, c_ in ((0, 1, 2), (1, 2, 0), (2, 0, 1)): eps3[a_, b_, c_] = 1; eps3[a_, c_, b_] = -1
Lk = [-1j * eps3[k] for k in range(3)]
Ldot = lambda v: sum(v[k] * Lk[k] for k in range(3))
nhat = np.ones(3) / R3
def Bvec(P): PD = Dm @ P @ Dm; return np.array([np.trace(Lk[k] @ PD).real / 2 for k in range(3)])
def h499_basis(P):
    b = np.cross(Bvec(P), nhat); Lb = Ldot(b); Ln = Ldot(nhat)
    v = Dm @ Lb @ Dm; ten = Dm @ (Ln @ Lb + Lb @ Ln) @ Dm
    return [v / nrm(v), ten / nrm(ten)]          # orig-Basis, HS-orthonormal? (orthogonal laut H499; hier ON gemacht)
print(f"\n  {'t':>6s} {'kappa_t':>10s} | {'rho_t':>12s} {'delta_t/Grad':>13s} | Gauge-Rest | {'||X_A-X||':>11s} {'/kappa^2':>9s} {'/kappa^3':>9s} | {'||X_A||':>10s} anti sym  | Rest ausserhalb H499-Form: abs, /kappa^2, (davon anti/sym/G-Teil)")
KAPS = {}
for t in (1.0, 0.5, 0.25):
    Pt, rho, d, MAt = A_of_t(t); kt = t * KAP; KAPS[t] = kt
    Xt = solve_X(Pt, C0)
    XA, W, ph, gres = Xgen(MAt, C0)
    chk = max(np.abs(W @ C0 @ W.conj().T - MAt).max(), np.abs(expm(1j * XA) - W).max())
    dX = nrm(XA - Xt)
    xa = sum(HS(j, XA).real / 2 * j for j in JA); xs = sum(HS(q, XA) * q for q in GSYM)
    fa, fs = nrm(xa) ** 2 / nrm(XA) ** 2, nrm(xs) ** 2 / nrm(XA) ** 2
    basis = h499_basis(Pt); proj = sum(HS(b, XA) * b for b in basis); rest = XA - proj
    ra, rs, rg = split_G(rest) if False else (None, None, None)
    # Rest zerlegen: anti/sym/zirkulant
    rest_c = nrm(circ_part(rest)); rest_g = charged_part(rest)
    ra_, rs_, rr_ = split_G(rest_g)
    print(f"  {t:6.3f} {kt:10.6f} | {rho:12.10f} {deg(d):13.8f} | {gres:.1e}/{chk:.1e} | {dX:11.4e} {dX/kt**2:9.5f} {dX/kt**3:9.4f} | {nrm(XA):10.7f} {fa:.5f} {fs:.5f} | {nrm(rest):.4e} {nrm(rest)/kt**2:.5f}  (anti {ra_/kt**2:.5f}, sym {rs_/kt**2:.5f}, zirk {rest_c/kt**2:.1e}; Rest {rr_:.1e})")
    print(f"         X (erste Ordnung) in H499-Form: Rest {nrm(Xt-sum(HS(b,Xt)*b for b in basis)):.2e};  Bruchteil des Rests ||rest||^2/||X_A||^2 = {nrm(rest)**2/nrm(XA)**2:.4e}")
print("  (Phasen des Gauge-Fits: gres = max Residuum der drei Eichgleichungen, chk = max(|W C0 W^+ - M_A|, |exp(iX_A) - W|))")
# geladener Teil zweiter Ordnung von M_D
print(f"\n  geladener Teil von M_D = e^{{iX}} C0 e^{{-iX}} (X = ad(C0)^-1 P):  ||charged(M_D) - P||/kappa^2 und Zerlegung G_anti / G_sym:")
for t in (1.0, 0.5, 0.25):
    Pt = Pmat(t); kt = t * KAP; Xt = solve_X(Pt, C0); Ut = expm(1j * Xt); MDt = Ut @ C0 @ Ut.conj().T
    dq = charged_part(MDt) - Pt; a_, s_, r_ = split_G(dq)
    cMD = circ_part(MDt); _, rho, d, MAt = A_of_t(t); cMA = circ_part(MAt)
    print(f"   t={t:5.3f}: ||ch(M_D)-P|| = {nrm(dq):.5e} ({nrm(dq)/kt**2:.6f} kappa^2; /kappa^3 = {nrm(dq)/kt**3:.4f}); anti {a_/kt**2:.6f}, sym {s_/kt**2:.6f}, Rest {r_:.1e} (in kappa^2); <P,ch(M_D)-P>/(kappa^3) = {HS(Pt,dq).real/kt**3:+.5f}")
    dc = nrm(cMD - cMA)
    print(f"           ungeladene Teile: ||circ(M_D) - circ(M_A)|| = {dc:.5e}  ({dc/kt**2:.6f} kappa^2, {dc/kt**3:.4f} kappa^3);  ||circ(M_D) - C0|| = {nrm(cMD-C0):.5e} ({nrm(cMD-C0)/kt**2:.5f} kappa^2); ||circ(M_A) - C0|| = {nrm(cMA-C0):.5e} ({nrm(cMA-C0)/kt**2:.5f} kappa^2)")
Pt = P1; Xt = solve_X(Pt, C0); MDt = expm(1j * Xt) @ C0 @ expm(-1j * Xt)
print(f"\n  Mischung: M_A {fmt(MIX_A)}\n            M_D {fmt(MIX_D)}\n            Differenz M_A - M_D: " + ", ".join(f"{q}: {MIX_A[q]-MIX_D[q]:+.3e}" for q in ("s12", "s13", "s23", "dcp")) + f";  in sigma: s12 {(MIX_A['s12']-MIX_D['s12'])/SG['s12']:+.1e}, s13 {(MIX_A['s13']-MIX_D['s13'])/SG['s13']:+.1e}, s23 {(MIX_A['s23']-MIX_D['s23'])/SG['s23']:+.1e}")

# ================================================================== K3
banner("K3  Schur: aequivariante lineare Abbildungen Kopien-Dublett -> spurfreies Herm(3) (reell 8-dimensional), Zuordnungen Z00-Z11 (k475)")
def act(gm, K, M): return gm @ (np.conj(M) if K else M) @ gm.T
fam = [km.T, km.T @ km.T, -km.T, -km.T @ km.T]
G_s = []
for perm in itertools.permutations(range(3)):
    for sg in itertools.product((1, -1), repeat=3):
        if sg[0] == -1: continue
        gm = np.zeros((3, 3))
        for i, pi in enumerate(perm): gm[pi, i] = sg[i]
        for K in (False, True):
            if any(np.allclose(act(gm, K, km.T), F_) for F_ in fam): G_s.append((gm, K))
def rep_e(gm, K):
    Mx = np.zeros((3, 3))
    for j, Jb in enumerate(JA):
        Y = act(gm, K, Jb)
        Mx[:, j] = np.linalg.lstsq(np.array([Jx.imag.ravel() for Jx in JA]).T, Y.imag.ravel(), rcond=None)[0]
    return Mx
REPS = [(gm, K, rep_e(gm, K)) for gm, K in G_s]
same = lambda A, B: np.allclose(A, B, atol=1e-12)
def order(Mx):
    P_ = np.eye(3)
    for n in range(1, 7):
        P_ = P_ @ Mx
        if same(P_, np.eye(3)): return n
pairs = []
for (gt, Kt, Mt) in REPS:
    if order(Mt) != 3: continue
    for (gs, Ks, Ms) in REPS:
        if order(Ms) == 2 and same(Ms @ Mt @ Ms, Mt @ Mt): pairs.append(((gt, Kt, Mt), (gs, Ks, Ms)))
print(f"  Ortsgruppe: {len(G_s)} Elemente; zulaessige Zuordnungen: {len(pairs)} (k475: 12 / 12)")
Sc = np.zeros((3, 3)); Rr = np.zeros((3, 3))
for k in range(3): Sc[(k + 1) % 3, k] = 1; Rr[(-k) % 3, k] = 1
Dd = np.array([[1, -1, 0], [1, 1, -2]], float).T; Dd[:, 0] /= np.linalg.norm(Dd[:, 0]); Dd[:, 1] /= np.linalg.norm(Dd[:, 1])
Sd, Rd = Dd.T @ Sc @ Dd, Dd.T @ Rr @ Dd
ocopies = lambda d: np.array([math.cos(d + 2 * math.pi * k / 3) for k in range(3)])
def vrep(gm, K, basis):
    n = len(basis); M = np.zeros((n, n))
    for i, b in enumerate(basis):
        Y = act(gm, K, b); c = np.array([HS(bb, Y) for bb in basis])
        assert abs(c.imag).max() < 1e-12 and nrm(Y - sum(ci.real * bb for ci, bb in zip(c, basis))) < 1e-12
        M[:, i] = c.real
    return M
def hom(Mt, Ms, Sd_, Rd_):
    n, m = Mt.shape[0], Sd_.shape[0]
    A = np.vstack([np.kron(Sd_.T, np.eye(n)) - np.kron(np.eye(m), Mt), np.kron(Rd_.T, np.eye(n)) - np.kron(np.eye(m), Ms)])
    u, s, Vt = np.linalg.svd(A); s = np.r_[s, np.zeros(max(0, n * m - len(s)))]
    null = Vt[s < 1e-10]
    return [v.reshape(m, n).T for v in null]           # vec spaltenweise -> n x m
CIRC = [circ_s / nrm(circ_s), circ_a / nrm(circ_a)]
SUB = [("zirkulant (ungeladen)", CIRC), ("G_anti", GANTI), ("G_sym", GSYM)]
ALL8 = CIRC + GANTI + GSYM
print(f"  ON-Basis des spurfreien Herm(3): zirkulant 2 + G_anti 2 + G_sym 4; Orthonormalitaet {np.abs(np.array([[HS(a,b) for b in ALL8] for a in ALL8])-np.eye(8)).max():.1e}")
print(f"  Unterraeume invariant unter der Ortsgruppe (Rest der Darstellungsmatrix ausserhalb der Unterraeume: Assertion in vrep) -> Hom = Summe der Hom je Unterraum.")
print("\n  Dimensionen (numerisch, SVD, Schwelle 1e-10) je Zuordnung: Hom(Dublett -> Zielraum); Spalte 'Ströme k475' = Ziel span{j01,j12,j02} (k475: je 1)")
HOMS = {}
dimtab = []
for n, ((gt, Kt, Mt), (gs, Ks, Ms)) in enumerate(pairs):
    row = []
    for nm, b in SUB:
        hs_ = hom(vrep(gt, Kt, b), vrep(gs, Ks, b), Sd, Rd); row.append(len(hs_)); HOMS[(n, nm)] = hs_
    hk = hom(Mt, Ms, Sd, Rd); s1 = hom(np.eye(1) * 0 + np.array([[1.0]]), np.array([[1.0]]), np.zeros((0, 0)), np.zeros((0, 0))) if False else None
    # trivialer Anteil (Kopien-Raum R^3 = Singlett + Dublett): Zahl der Invarianten im Ziel (Hom(trivial, Ziel)) und der 1-dim. Vorzeichen-Darstellungen
    allrep_t, allrep_s = vrep(gt, Kt, ALL8), vrep(gs, Ks, ALL8)
    A_inv = np.vstack([allrep_t - np.eye(8), allrep_s - np.eye(8)]); inv_dim = 8 - np.linalg.matrix_rank(A_inv, tol=1e-10)
    dimtab.append((n, row, len(hk), inv_dim))
    print(f"   Z{n:02d}: Hom(D -> zirkulant) = {row[0]}, Hom(D -> G_anti) = {row[1]}, Hom(D -> G_sym) = {row[2]}; gesamt Herm0(3) = {sum(row)}; Ströme-Ziel (k475) = {len(hk)}; Invarianten (Singlett -> Herm0(3)) = {inv_dim}")
print(f"  Ergebnis: Dimension des Raums aller aequivarianten Abbildungen Dublett -> spurfreies Herm(3) = {set(sum(r[1]) for r in dimtab)} fuer alle 12 Zuordnungen (G_anti: {set(r[1][1] for r in dimtab)}, G_sym: {set(r[1][2] for r in dimtab)}, zirkulant: {set(r[1][0] for r in dimtab)}).")
# exakt (sympy)
print("\n  Exakte Kontrolle (sympy, rationale/Gauss-rationale Basis, Nullraum exakt):")
def Es(i, j): M = sp.zeros(3, 3); M[i, j] = 1; return M
Ts = sp.Matrix([[0, 0, 1], [-1, 0, 0], [0, -1, 0]])
isp = sp.I
b_circ = [Ts + Ts.T, isp * (Ts - Ts.T)]
b_anti = [isp * (-Es(0, 1) + Es(1, 0) + Es(1, 2) - Es(2, 1)), isp * (Es(0, 1) - Es(1, 0) + Es(1, 2) - Es(2, 1) - 2 * Es(0, 2) + 2 * Es(2, 0))]
S01, S12, S02 = Es(0, 1) + Es(1, 0), Es(1, 2) + Es(2, 1), Es(0, 2) + Es(2, 0)
d1, d2 = sp.diag(1, -1, 0), sp.diag(1, 1, -2)
cs_sp = b_circ[0]
sym5 = [S01, S12, S02, d1, d2]
hsr = lambda A, B: sum(A[i, j] * B[i, j] for i in range(3) for j in range(3))   # reelles Skalarprodukt fuer reelle sym Matrizen
# G_sym exakt: Orthogonalkomplement von cs in sym5 (reelle Koordinaten)
cx = sp.Matrix([hsr(cs_sp, m) for m in sym5])      # <cs, m_i>
G_ns = sp.Matrix.hstack(*[sp.Matrix(v) for v in (cx.T).nullspace()]) if False else None
# Gram der sym5
Gm = sp.Matrix(5, 5, lambda i, j: hsr(sym5[i], sym5[j]))
cvec = sp.Matrix([hsr(cs_sp, m) for m in sym5])
ns = (cvec.T * Gm.inv() * 0 + cvec.T).nullspace()   # Koeffizienten a mit sum a_i <cs, m_i> = 0
b_gsym = [sum((a[i] * sym5[i] for i in range(5)), sp.zeros(3, 3)) for a in ns]
assert len(b_gsym) == 4
def vecm(M): return sp.Matrix([sp.re(M[i, j]) for i in range(3) for j in range(3)] + [sp.im(M[i, j]) for i in range(3) for j in range(3)])
def actsp(gm, K, M):
    g = sp.Matrix(gm.astype(int).tolist()); return g * (M.conjugate() if K else M) * g.T
def repsp(gm, K, basis):
    Bm = sp.Matrix.hstack(*[vecm(b) for b in basis]); pinv = (Bm.T * Bm).inv() * Bm.T
    cols = []
    for b in basis:
        y = vecm(actsp(gm, K, b)); c = pinv * y
        assert sp.simplify(Bm * c - y) == sp.zeros(18, 1)
        cols.append(c)
    return sp.Matrix.hstack(*cols)
Scs, Rrs = sp.Matrix(Sc.astype(int).tolist()), sp.Matrix(Rr.astype(int).tolist())
Dsp = sp.Matrix([[1, 1], [-1, 1], [0, -2]]); pinvD = (Dsp.T * Dsp).inv() * Dsp.T
Sds, Rds = pinvD * Scs * Dsp, pinvD * Rrs * Dsp
def homsp(Mt, Ms):
    n, m = Mt.shape[0], Sds.shape[0]; L = sp.Matrix(n, m, lambda i, j: sp.Symbol(f"l{i}_{j}"))
    eqs = list(L * Sds - Mt * L) + list(L * Rds - Ms * L)
    unk = list(L); Am = sp.Matrix([[sp.diff(e, u) for u in unk] for e in eqs])
    return len(Am.nullspace())
ex = []
for n, ((gt, Kt, _), (gs, Ks, _)) in enumerate(pairs):
    r_ = [homsp(repsp(gt, Kt, b), repsp(gs, Ks, b)) for b in (b_circ, b_anti, b_gsym)]
    ex.append(r_)
print(f"   exakt je Zuordnung (zirkulant, G_anti, G_sym): {[tuple(r) for r in ex]}")
print(f"   exakt = numerisch fuer alle 12: {all(tuple(ex[i]) == tuple(dimtab[i][1]) for i in range(12))}")

# ---------------- K3 Reproduktion k475 fuer Z01 (Ziel Kantenstroeme) und P0
Z = 1
(gt, Kt, Mt), (gs, Ks, Ms) = pairs[Z]
x = PHI
do_exact = ocopies(math.pi / 6 - x) - ocopies(math.pi / 6)
Lk475 = hom(Mt, Ms, Sd, Rd)[0]
def toJ(L, o): c = L @ (Dd.T @ o); return sum(ci * Jb for ci, Jb in zip(c, JA))
def a_kappa(P_): c1, c2 = HS(km.E1, P_).real, HS(km.E2, P_).real; return math.atan2(c2, c1), math.hypot(c1, c2)
nn = np.linalg.norm(toJ(Lk475, Dd[:, 0])); Lk475 = Lk475 * 2 / nn
Pk = toJ(Lk475, do_exact); a_k, kap_k = a_kappa(Pk)
if not -40 <= deg(a_k) <= -18: Lk475 = -Lk475; Pk = -Pk; a_k, kap_k = a_kappa(Pk)
print(f"\n  Reproduktion k475 (Z01, Ziel Kantenstroeme, ||L u|| = 2): Lage a = {deg(a_k):.6f} Grad (k475: -31.134; -30 - x/2 = {-30-deg(x)/2:.6f}), kappa = {kap_k:.6f} (k475: 0.096938), Umlauf-Anteil {abs(HS((J01+J12+J02)/R3, Pk)):.1e}")
LA = HOMS[(Z, "G_anti")][0]
def toG(L, basis, o): c = L @ (Dd.T @ o); return sum(ci * b for ci, b in zip(c, basis))
LA = LA * 2 / np.linalg.norm(toG(LA, GANTI, Dd[:, 0]))
if a_kappa(toG(LA, GANTI, do_exact))[0] > 0 or not -40 <= deg(a_kappa(toG(LA, GANTI, do_exact))[0]) <= -18: LA = -LA
PA = toG(LA, GANTI, do_exact)
print(f"  Hom(D -> G_anti) (Dimension 1, Ziel E1,E2): Lage {deg(a_kappa(PA)[0]):.6f} Grad, kappa {a_kappa(PA)[1]:.6f}; ||L^T L - 4|| = {np.abs(LA.T@LA-4*np.eye(2)).max():.1e}; Differenz zu (L aus Kantenstroemen) {nrm(PA-Pk):.1e}")
P_rule = (2.0 / 3.0) * PA
print(f"  P0 (k525, lam = 2/3) minus (2/3) L_anti(Delta o): {nrm(P_rule-P1):.2e}  (kappa = {nrm(P1):.8f} gegen 2/3*{nrm(PA):.6f} = {2/3*nrm(PA):.8f})")
# Hom -> G_sym: 2-dim, orthonormieren (||L u|| = 2, Gram)
Ls = [l for l in HOMS[(Z, "G_sym")]]
for l in Ls: print(f"     Hom(D->G_sym)-Element: ||L^T L - c 1|| = {np.abs(l.T@l-(np.trace(l.T@l)/2)*np.eye(2)).max():.1e}  (c = {np.trace(l.T@l)/2:.4f})")
gram = lambda a, b: np.trace(a.T @ b) / 2
Ls[0] = Ls[0] / math.sqrt(gram(Ls[0], Ls[0])) * 2
v = Ls[1] - gram(Ls[1], Ls[0]) / gram(Ls[0], Ls[0]) * Ls[0]; Ls[1] = v / math.sqrt(gram(v, v)) * 2
print(f"  orthonormale Basis L_1, L_2 (||L u|| = 2): Gram = [[{gram(Ls[0],Ls[0]):.3f}, {gram(Ls[0],Ls[1]):.1e}], [., {gram(Ls[1],Ls[1]):.3f}]]; ||L_j Delta o|| = {[round(nrm(toG(l, GSYM, do_exact)),6) for l in Ls]} (L_anti: {nrm(PA):.6f})")
print(f"  Zerlegung der Bilder L_j(Delta o) in der Sym-Basis (Q): " + str([np.round(l @ (Dd.T @ do_exact), 5).tolist() for l in Ls]))
print(f"  Kreuzterme <L_anti(Do), L_j(Do)>_HS = 0 (verschiedene Unterraeume): {[abs(HS(PA, toG(l,GSYM,do_exact))) for l in Ls]}")
# Vergleich mit dem Sym-Teil von X (H499): Richtung in G_sym
Xs_dir = Xs / nrm(Xs)
print(f"  Zum Vergleich: Richtung von X_sym (H499) in G_sym: Anteil in span{{L_1(Do), L_2(Do)}} = {math.sqrt(sum(abs(HS(toG(l,GSYM,do_exact)/nrm(toG(l,GSYM,do_exact)), Xs_dir))**2 for l in Ls)):.4f} (die zwei Bilder liegen nicht notwendig orthogonal)")

# ---------------- K3: Mischung als Funktion von eps
def fit_masses(P, start):
    sq = np.sqrt(np.array((ME, MMU, MTAU))); tgt = sq / sq[2]
    f = lambda q: np.sort(abs(np.linalg.eigvalsh(km.Cmat(q[0], q[1]) + P)))
    res = lambda q: (f(q)[:2] / f(q)[2] - tgt[:2]) / tgt[:2]
    r = least_squares(res, start, xtol=1e-15, ftol=1e-15, gtol=1e-15)
    return (r.x, np.max(abs(r.fun))) if True else None
def mixP(P, start=None):
    q, err = fit_masses(P, [1.0, km.START_D] if start is None else start)
    if err > 1e-9: return None, q
    M = km.Cmat(q[0], q[1]) + P; Ue = km.eig_sorted(M)[1]
    return km.angles(Ue.conj().T @ UN), q
def Pprime(eta, eps):
    Lj = math.cos(rad(eta)) * Ls[0] + math.sin(rad(eta)) * Ls[1]
    return P1 + eps * (2.0 / 3.0) * toG(Lj, GSYM, do_exact)
print(f"\n  P' = (2/3)[L_anti(Do) + eps L_eta(Do)], L_eta = cos(eta) L_1 + sin(eta) L_2 (||L_eta u|| = 2); Massenfit an GEMESSENE Massen (wie full_model/solve_charged: (rho, delta_e) frei, Start (1, START_D), Fortsetzung in eps).")
print(f"  Fenster: s12, s13, s23 je <= 2 sigma von der Messung (sigma {SG}; Messung {MEAS}), delta_CP <= 5 Grad von 101,5.")
epsv = [-1, -0.5, -0.25, -0.1, -0.05, -0.02, 0, 0.02, 0.05, 0.1, 0.25, 0.5, 1]
def scan(eta, eps_list):
    out = {}; start = None
    for e in sorted(eps_list, key=lambda v: abs(v)):
        pass
    # Fortsetzung getrennt fuer positive und negative eps
    for sgn in (1, -1):
        start = None
        for e in sorted([v for v in eps_list if v * sgn >= 0], key=abs):
            A, q = mixP(Pprime(eta, e), start)
            if A is not None: start = q
            out[e] = (A, q)
    return out
print(f"  Tabelle der Mischung (eta = 0 und 90 Grad = L_1 bzw. L_2):")
for eta in (0.0, 90.0):
    sc = scan(eta, epsv)
    print(f"   eta = {eta:5.1f}:   eps | s12 s13 s23 dCP | rho delta_e/Grad | Auslastung Fenster (<=1 drin)")
    for e in epsv:
        A, q = sc[e]
        print(f"        {e:+6.2f}: " + (f"{A['s12']:.6f} {A['s13']:.6f} {A['s23']:.6f} {A['dcp']:9.4f} | {q[0]:.6f} {deg(q[1])%360:9.4f} | {wmax(A):6.3f}  {'drin' if in_window(A) else 'raus'}" if A else "kein Massenfit"))
def edge(eta, sgn):
    # groesstes |eps| im Fenster, zusammenhaengend von 0 aus (Schrittsuche, Verfeinerung durch Bisektion)
    start = None; last_ok = 0.0; step = 0.002; e = 0.0
    A, q = mixP(Pprime(eta, 0.0)); start = q
    while e < 5.0:
        en = e + step; A, q = mixP(Pprime(eta, sgn * en), start)
        if A is None: return sgn * last_ok, "kein Massenfit"
        if not in_window(A): break
        start = q; last_ok = en; e = en
    else:
        return sgn * last_ok, "Rand 5"
    lo, hi = last_ok, last_ok + step; s_lo = start
    for _ in range(40):
        mid = (lo + hi) / 2; A, q = mixP(Pprime(eta, sgn * mid), s_lo)
        if A is not None and in_window(A): lo = mid; s_lo = q
        else: hi = mid
    A, q = mixP(Pprime(eta, sgn * lo), s_lo)
    bad = max(((abs((A[k_] - MEAS[k_]) / SG[k_]) / 2, k_) for k_ in SG), key=lambda t_: t_[0]); dd = abs(wrap(A["dcp"] - REG["dcp"])) / 5
    return sgn * lo, ("begrenzt durch " + (bad[1] if bad[0] > dd else "dCP"))
print("\n  Groesstes zusammenhaengendes Fenster in eps um 0 (je eta):")
print(f"   {'eta/Grad':>8s} | {'eps_min':>9s} {'(Grund)':>22s} | {'eps_max':>9s} {'(Grund)':>22s}")
EDGES = {}
for eta in (0, 15, 30, 45, 60, 75, 90, 105, 120, 135, 150, 165):
    em, rm = edge(eta, -1); ep, rp = edge(eta, +1); EDGES[eta] = (em, ep)
    print(f"   {eta:8.1f} | {em:+9.5f} {rm:>22s} | {ep:+9.5f} {rp:>22s}")
bw = min(abs(v) for e in EDGES.values() for v in e)
print(f"   kleinstes Randintervall ueber alle eta: |eps| <= {bw:.5f} (alle Richtungen im Fenster); groesstes: {max(abs(v) for e in EDGES.values() for v in e):.5f}")
# Randwerte
print("\n  Mischung an den Intervallraendern (eta = 0 und 90):")
for eta in (0, 90):
    for e in EDGES[eta]:
        A, q = mixP(Pprime(eta, e)); A2, q2 = mixP(Pprime(eta, e * 1.0000), None)
        print(f"   eta={eta:3d} eps={e:+.5f}: {fmt(A)}  (rho {q[0]:.6f}, delta_e {deg(q[1])%360:.4f}); |P'|/|P| = {nrm(Pprime(eta,e))/nrm(P1):.5f}")

# ---------------- K3 (2): K bei rho = 1 und Seed-Fit
print("\n  K der Eigenwerte von C(1, delta0) + P' bei rho = 1, und Seed-Fit (rho, delta) mit Spektrum(M) = Spektrum(C0) (2 Gleichungen: Spur M^2 = 6, det M = det C0):")
print(f"   {'eta':>5s} {'eps':>9s} | {'||P\'||^2/kappa^2':>16s} {'K(rho=1)':>12s} {'K-2/3':>10s} {'|P\'|^2/9':>14s} | Seed-Fit: {'rho':>10s} {'delta_e/Grad':>13s} Rest   rho^2-(1-|P\'|^2/3)  Mischung (Seed-Fit)  Fenster")
def seedfit_general(P):
    f = lambda q: [np.trace(km.Cmat(q[0], q[1]) @ km.Cmat(q[0], q[1]) + 2 * km.Cmat(q[0], q[1]) @ P + P @ P).real - 6.0, np.linalg.det(km.Cmat(q[0], q[1]) + P).real - DETC0]
    q0 = [math.sqrt(max(1 - nrm(P) ** 2 / 3, 0.01)), DE_A]
    sol, info, ier, msg = fsolve(f, q0, xtol=1e-14, full_output=True)
    return sol, np.max(np.abs(f(sol))), ier
for eta in (0, 90):
    for e in (0.0, EDGES[eta][0], EDGES[eta][1], -1.0, 1.0, 3.0):
        Pp = Pprime(eta, e); Mr1 = km.Cmat(1.0, D0) + Pp; ev = np.linalg.eigvalsh(Mr1)
        Kr1 = np.sum(ev ** 2) / np.sum(ev) ** 2; sol, rs, ier = seedfit_general(Pp)
        Ma = km.Cmat(sol[0], sol[1]) + Pp; evs = np.linalg.eigvalsh(Ma)
        okfit = rs < 1e-10 and np.abs(np.sort(evs) - np.sort(l0)).max() < 1e-9
        Am = mix_from_M(Ma) if okfit else None
        print(f"   {eta:5d} {e:+9.5f} | {nrm(Pp)**2/KAP**2:16.6f} {Kr1:12.8f} {Kr1-2/3:+10.3e} {nrm(Pp)**2/9:+14.3e} | {sol[0]:10.7f} {deg(sol[1])%360:13.6f} {rs:.1e} {sol[0]**2-(1-nrm(Pp)**2/3):+.1e}  " + (f"{fmt(Am)}  {'drin' if in_window(Am) else 'raus'}" if Am else "kein Seed-Fit (Rest gross)") + f"  Eigenwerte(rho=1) {np.round(ev,5).tolist()}")
print("\n  (Spalte 'K-2/3' = K(rho=1) - 2/3; '|P'|^2/9' = erwarteter Wert: Spur(CP')=0 wegen P' in G, K = 2/3 + ||P'||^2/9.)")
print("\nFertig.")
