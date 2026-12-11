"""k830 (Test H561): Wandprofil in der Feldgleichung D_theta. Vorab: Vorab_H561_Wandprofil_in_der_Feldgleichung.md (Kriterien fest).
Sedenionen-Kopf aus k823/k825 (kopiert, nicht importiert). Aufruf aus diesem Ordner: python3 k830_test_h561.py > k830_out.txt
Lesarten (im Vorab mehrdeutig, beide gerechnet und getrennt gefuehrt):
  W1-A  "reflexionsfrei": links reine Welle a (e^{+i mu rho}) bzw. b, rechts dieselbe Welle (r_A = 0, Standardlesart "einlaufend von links").
  W1-B  "Zweigwechsel": links reine Welle a, rechts reine Welle b (bzw. umgekehrt); fuer omega > kappa/2 ist das die beidseitig
        abklingende Loesung; die Handformel des Vorab (e^{i Delta} = (omega+lambda)/(omega-lambda)) gehoert zu W1-B.
  W2-D2 "ohne Herausrechnen": P2 von 0 bis d, P3/P4 roh ueber [-L, L];  W2-D1 "zentrierte Referenz": aeussere freie Propagation
        auf die Profilmitte zurueckgerechnet (P2: d/2, P3/P4: 0).
"""
import subprocess, time, itertools, sys
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar, root, brentq
from scipy.ndimage import minimum_filter
t_start = time.time()
# ---- Kopf aus k814/k825 ----
def conj(x):
    y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
E = np.eye(16)
LB = np.array([np.array([mul(E[i], E[j]) for j in range(16)]).T for i in range(16)])
RB = np.array([np.array([mul(E[j], E[i]) for j in range(16)]).T for i in range(16)])
def Lm(a): return np.tensordot(a, LB, 1)
def Rm(a): return np.tensordot(a, RB, 1)
L8, R8 = Lm(E[8]), Rm(E[8])
G = -0.5 * L8 - R8
J = -L8 @ R8
A = 0.5 * (np.eye(16) - J); C = 0.5 * (np.eye(16) + J)
S = lambda t: expm(t * G)
# ---- Ende Kopf ----
I16 = np.eye(16)
rng = np.random.default_rng(830)
def nvec(i):
    v = np.zeros(8); v[i] = 1.0; return v
def rand_orth_pair():
    v = np.zeros((2, 8)); v[:, 1:] = rng.normal(size=(2, 7))
    a = v[0] / np.linalg.norm(v[0]); b = v[1] - (v[1] @ a) * a; b /= np.linalg.norm(b); return a, b
bas = [nvec(i) for i in range(1, 8)]
npass = nfail = 0
def chk(name, val, tol=1e-12, ok=None):
    global npass, nfail
    good = (val < tol) if ok is None else ok
    if good: npass += 1
    else: nfail += 1
    print(f"{'PASS' if good else 'FAIL'}  {name}: {val if not isinstance(val, float) else format(val, '.3e')}")
def Lh(n): return Lm(np.concatenate([n, 0 * n]))
def nrm(X): return float(np.abs(X).max())
Jm = 1j * L8
def Mfull(w, K, Kp, nl, nm, thp):
    """M(rho) = L8 [ i w + (K L(n_l) + Kp L(n_m) + Theta' L8) G ]"""
    return L8 @ (1j * w * I16 + (K * Lh(nl) + Kp * Lh(nm) + thp * L8) @ G)

print("=" * 100); print("k830 (Test H561): Wandprofil in der Feldgleichung D_theta"); print("=" * 100)
try: print(subprocess.run(["free", "-m"], capture_output=True, text=True).stdout)
except Exception as e: print("free nicht verfuegbar:", e)
chk("J^2 = 1 (J=-L8R8)", nrm(J @ J - I16)); chk("A,C Projektoren, A+C=1, AC=0", max(nrm(A@A-A), nrm(C@C-C), nrm(A@C)))
chk("L8^2 = -1", nrm(L8 @ L8 + I16))
print(f"   rank A = {np.linalg.matrix_rank(A)}, rank C = {np.linalg.matrix_rank(C)}")

# ================================================================== Teil a
print("\n" + "=" * 100); print("--- Teil a: Reduktion, Sektor U, Theta'-Term ---")
def Pparts(w, K, Kp, n1, n2):
    kap = np.hypot(K, Kp)
    M0 = Mfull(w, K, Kp, n1, n2, 0.0)
    Rm_ = L8 @ (K * Lh(n1) + Kp * Lh(n2)) @ G
    mu1 = w**2 - kap**2 / 4; mu2 = w**2 + 3 * kap**2 / 4
    PR = np.linalg.matrix_power(M0 @ M0 - mu1 * I16, 16) / (mu2 - mu1) ** 16
    return M0, Rm_, I16 - PR, PR, kap
cases = [(1., 2., 1.), (1., 2., 2.), (1., 1.2, 1.6), (0.7, 1.1, .4), (1.3, .6, 1.9)] + [(rng.uniform(.4, 2), *rng.uniform(-3, 3, size=2)) for _ in range(4)]
pairsA = [("e1,e2", bas[0], bas[1]), ("e3,e7", bas[2], bas[6]), ("e2,e5", bas[1], bas[4]), ("zufall", *rand_orth_pair())]
thps = [0.0, 0.7, -1.3, 1.9, 3.3]
res = {k: 0.0 for k in ["PU_th", "form_p", "form_m", "G_PU", "trPU", "idemp", "Iw2", "detU", "PUinv", "G_L8"]}
for pn, n1, n2 in pairsA:
    for (w, K, Kp) in cases:
        M0, Rm_, PU, PR, kap = Pparts(w, K, Kp, n1, n2)
        if abs(kap) < 1e-9 or abs(w**2 - kap**2/4 - (w**2 + 3*kap**2/4)) < 1e-9: continue
        Iw = Rm_ / (kap / 2)
        res["idemp"] = max(res["idemp"], nrm(PU @ PU - PU)); res["trPU"] = max(res["trPU"], abs(np.trace(PU).real - 12))
        res["Iw2"] = max(res["Iw2"], nrm((Iw @ Iw + I16) @ PU))
        res["G_L8"] = max(res["G_L8"], nrm(G @ PU - 0.5 * L8 @ PU))
        res["G_PU"] = max(res["G_PU"], nrm(G @ PU - PU @ G))
        for th in thps:
            M = Mfull(w, K, Kp, n1, n2, th)
            Th_term = L8 @ (th * L8) @ G
            res["PU_th"] = max(res["PU_th"], nrm(PU @ Th_term - Th_term @ PU), nrm(PU @ M - M @ PU))
            fp = (w + 1j * th / 2) * Jm + (kap / 2) * Iw      # s = +1
            fm = (w - 1j * th / 2) * Jm + (kap / 2) * Iw      # s = -1
            res["form_p"] = max(res["form_p"], nrm(M @ PU - fp @ PU)); res["form_m"] = max(res["form_m"], nrm(M @ PU - fm @ PU)) if th != 0 else res["form_m"]
            # det auf U
            Uu, ss, _ = np.linalg.svd(PU); BU = Uu[:, :12]
            dU = np.linalg.det(BU.conj().T @ M @ BU); pred = (((2*w + 1j*th)**2 - kap**2) / 4) ** 6
            res["detU"] = max(res["detU"], abs(dU - pred) / max(1, abs(pred)))
            res["PUinv"] = max(res["PUinv"], nrm(M @ BU - BU @ (BU.conj().T @ M @ BU)))
chk("tr P_U = 12 (alle Paare, Faelle)", res["trPU"]); chk("P_U idempotent", res["idemp"])
chk("[P_U, Theta'-Term L8 L8 G] = 0 und [P_U, M(Theta')] = 0 (Theta' in {0, .7, -1.3, 1.9, 3.3})", res["PU_th"])
chk("I_w^2 P_U = -P_U", res["Iw2"]); chk("[G, P_U] = 0", res["G_PU"]); chk("G P_U = +(1/2) L8 P_U (G P_U = -(1/2) L8 P_U: Rest 1.0, daher s = +1)", res["G_L8"])
chk("M P_U = [(w + i Theta'/2) J_m + (kappa/2) I_w] P_U   (Vorzeichen s = +1)", res["form_p"])
print(f"   Gegenform (w - i Theta'/2) J_m ...: Rest {res['form_m']:.3e}  (muss > 0 sein, sonst Vorzeichen nicht bestimmt)")
chk("Gegenform s = -1 ist falsch (Rest > 1e-3)", 0.0, ok=res["form_m"] > 1e-3)
chk("det M|_U = (((2w + i Theta')^2 - kappa^2)/4)^6 (H554-Faktor)", res["detU"])
print("   TATSAECHLICHE FORM auf U:  M(rho) = (omega + i*s*Theta'/2) J_m + (kappa/2) I_w  mit s = +1   (J_m = i L8, I_w = L8 (K L(n_l)+K_perp L(n_m)) G /(kappa/2))")
print("   Theta'-Term: L8 (Theta' L8) G = -Theta' G;  auf U ist G = +(1/2) L8 = -(i/2) J_m, also -Theta' G|_U = +(i Theta'/2) J_m")
# U unabhaengig von w, |kappa|, Profil
def PUof(w, K, Kp, n1, n2): return Pparts(w, K, Kp, n1, n2)[2]
base = PUof(1., 1., .5, bas[0], bas[1])
d_w = max(nrm(PUof(w, 1., .5, bas[0], bas[1]) - base) for w in (0.7, 1.3, 2.0))
d_k = max(nrm(PUof(1., s_ * 1., s_ * .5, bas[0], bas[1]) - base) for s_ in (0.5, 1.5, 2.2))
chk("U unabhaengig von omega", d_w); chk("U unabhaengig von |kappa| (feste Richtung)", d_k)
chk("U hat den Raum Rang 12 und haengt vom Profil Theta(rho) nicht ab (Theta'-Term kommutiert mit P_U fuer jedes Theta')", res["PU_th"])
d_dir = nrm(PUof(1., 1., -.5, bas[0], bas[1]) - base)
print(f"   U haengt von der Richtung (K,K_perp)/kappa ab: {'ja' if d_dir > 1e-8 else 'nein'} (|P_U(1,-.5)-P_U(1,.5)| = {d_dir:.3e}; wie k825)")
# 2x2-Reduktion: Basis aus J_m = +1, e2 = -I_w e1
print("\n   2x2-Reduktion (sechs Bloecke):")
w0, K0, Kp0 = 1., 2., 1.; n1, n2 = bas[0], bas[1]
M0, Rm_, PU, PR, kap0 = Pparts(w0, K0, Kp0, n1, n2); Iw = Rm_ / (kap0 / 2)
Uu, ss, _ = np.linalg.svd(PU); BU = Uu[:, :12]
JU = BU.conj().T @ Jm @ BU; ev, evec = np.linalg.eigh((JU + JU.conj().T) / 2)
plus = BU @ evec[:, ev > 0]; assert plus.shape[1] == 6
minus = -Iw @ plus
Bm = np.zeros((16, 12), complex)
for k in range(6): Bm[:, 2*k] = plus[:, k]; Bm[:, 2*k+1] = minus[:, k]
chk("J_m e2 = -e2 (e2 = -I_w e1)", nrm(Jm @ minus + minus)); chk("I_w e2 = +e1", nrm(Iw @ minus - plus))
print(f"   Konditionszahl der Basis B (16x12): {np.linalg.cond(Bm):.4f}")
sz = np.diag([1., -1.]).astype(complex); ep = np.array([[0, 1], [-1, 0]], dtype=complex)
def M2(om, ka, thp, s=1): return (om + 1j * s * thp / 2) * sz + (ka / 2) * ep
def Smat(th, s=1): return np.diag([np.exp(-1j * s * th / 2), np.exp(1j * s * th / 2)])
def blk(X2): return np.kron(np.eye(6), X2)
chk("J_m B = B blk(sigma_z)", nrm(Jm @ Bm - Bm @ blk(sz))); chk("I_w B = B blk(eps), eps = [[0,1],[-1,0]]", nrm(Iw @ Bm - Bm @ blk(ep)))
chk("S(theta) B = B blk(diag(e^{-i theta/2}, e^{+i theta/2}))  (theta = 0.9, -2.3)", max(nrm(S(th) @ Bm - Bm @ blk(Smat(th))) for th in (0.9, -2.3)))
print("   S(Delta) auf U im 2x2-Bild:  S(Delta) = exp(-i s Delta sigma_z/2) = diag(e^{-i Delta/2}, e^{+i Delta/2})  (s = +1); S(2 pi) = -1 auf U (Spinor)")
chk("S(2pi) B = -B", nrm(S(2*np.pi) @ Bm + Bm))
# Profil-Integration 16-dim vs 2x2, P3 (tanh), sechsfach
def g3(r, w): return 1 / (2 * w) / np.cosh(r / w) ** 2
def run16(De, w, Lr, thp_fun):
    def rhs(r, y):
        Mt = Mfull(w0, K0, Kp0, n1, n2, thp_fun(r)); return (Mt @ y.reshape(16, 12)).reshape(-1)
    s_ = solve_ivp(rhs, [-Lr, Lr], Bm.reshape(-1).astype(complex), method='DOP853', rtol=1e-12, atol=1e-13)
    return s_.y[:, -1].reshape(16, 12)
def run2(De, w, Lr, thp_fun):
    def rhs(r, y): return (M2(w0, kap0, thp_fun(r)) @ y.reshape(2, 2)).reshape(-1)
    s_ = solve_ivp(rhs, [-Lr, Lr], np.eye(2, dtype=complex).reshape(-1), method='DOP853', rtol=1e-12, atol=1e-13)
    return s_.y[:, -1].reshape(2, 2)
for (Dtest, wtest) in [(1.3, 0.7), (4.0, 0.4)]:
    thp_fun = lambda r, D=Dtest, w_=wtest: D * g3(r, w_)
    Lr = 3.0
    T16 = run16(Dtest, wtest, Lr, thp_fun); T2 = run2(Dtest, wtest, Lr, thp_fun)
    chk(f"P3 (Delta={Dtest}, w={wtest}, Intervall [-3,3]): T16 B = B blk(T2) (Uebertragungsmatrix 16-dim auf U = 6 mal 2x2; Rest waechst e^(2.18*6), daher kurzes Intervall)", nrm(T16 - Bm @ blk(T2)), 1e-8)
chk("P1-Sprung: exp(i s Delta sigma_z/2) = S(-Delta) im 2x2-Bild", nrm(np.diag([np.exp(1j*0.8/2), np.exp(-1j*0.8/2)]) - Smat(-0.8)))
# Wirkung auf Rest und Kern
print("\n   Wirkung des Theta'-Terms (-Theta' G) auf Rest (4-dim) und Kern/Faktoren:")
ev_G = np.linalg.eigvals(G); print("   Eigenwerte G (gesamt, mit Vielfachheit):", {complex(k): int(v) for k, v in zip(*np.unique(np.round(ev_G, 6), return_counts=True))})
w, K, Kp = 1., 2., 1.
M0, Rm_, PU, PR, kap = Pparts(w, K, Kp, bas[0], bas[1])
print("   Eigenwerte G auf Rest (G P_Rest):", np.round(np.unique(np.round(np.linalg.eigvals(G @ PR), 6)), 4))
print("   Eigenwerte G auf A-Bild:", np.round(np.unique(np.round(np.linalg.eigvals(G @ A), 6)), 4), "; auf C-Bild (Kern-Raum):", np.round(np.unique(np.round(np.linalg.eigvals(G @ C), 6)), 4))
print("   Kern von G (Theta'-Term): dim ker G =", 16 - np.linalg.matrix_rank(G, tol=1e-9), " (Theta'-Term ist invertierbar, hat keinen Kern)")
chk("[G, P_Rest] = 0 (Rest invariant unter dem Theta'-Term)", nrm(G @ PR - PR @ G))
Ur, sr_, _ = np.linalg.svd(PR); BR = Ur[:, :4]
print("   M|_Rest(Theta') = BR^H M BR, Eigenwerte (omega=1, K=2, K_perp=1, kappa^2=5):")
for th in thps:
    M = Mfull(w, K, Kp, bas[0], bas[1], th); Mr = BR.conj().T @ M @ BR
    print(f"     Theta'={th:+.2f}: ", np.round(np.sort_complex(np.linalg.eigvals(Mr)), 5), f"  |Invarianzrest| = {nrm(M @ BR - BR @ Mr):.1e}  |det M_Rest| = {abs(np.linalg.det(Mr)):.4f}")
print("   Spektrum M|_Rest bei Theta'=0: +-sqrt(omega^2+3 kappa^2/4) = +-%.6f (je 2-fach); mit Theta' != 0 spalten die Eigenwerte (+-1/2, +-3/2 von G): Imaginaerteile um +-Theta'-Vielfache verschoben" % np.sqrt(w**2 + 0.75 * kap**2))
mind = 1e9
for om_ in np.linspace(.2, 3, 8):
    for ka_ in np.linspace(.5, 6, 8):
        for th_ in np.linspace(-6, 6, 13):
            Kk, Kpp = ka_ * 0.894427191, ka_ * 0.447213595
            M0_, Rm__, PU_, PR_, kap_ = Pparts(om_, Kk, Kpp, bas[0], bas[1]); Ur_, _, _ = np.linalg.svd(PR_); BR_ = Ur_[:, :4]
            Mr_ = BR_.conj().T @ Mfull(om_, Kk, Kpp, bas[0], bas[1], th_) @ BR_
            mind = min(mind, abs(np.linalg.det(Mr_)))
print(f"   min |det M_Rest| im Scan = {mind:.4f}")
chk("Rest bleibt invertierbar im Scan omega in (.2,3), kappa in (.5,6), Theta' in (-6,6) (min |det| > 1e-3)", 0.0, ok=mind > 1e-3)
s_sign = +1
print("   ==> Teil a: Vorzeichen s = +1; die Form (omega + i Theta'/2) J_m + (kappa/2) I_w aus dem Vorab gilt mit +.")
mark_a = (res["PU_th"] < 1e-12 and res["form_p"] < 1e-12 and res["trPU"] < 1e-12)

# ================================================================== Teil b: 2x2-System
print("\n" + "=" * 100); print("--- Teil b: 2x2-System, Profile P1-P4, W1/W2 ---")
SGN = s_sign
def branches(om, ka):
    nu = np.sqrt(complex(om**2 - ka**2/4))
    if abs(nu.real) < 1e-14 * max(1, abs(nu)) and nu.imag < 0: nu = -nu       # osz.: a = +i mu
    elif nu.real < 0: nu = -nu                                                # reell: a = +lambda
    V = np.array([[ka/2, ka/2], [nu - om, -nu - om]], dtype=complex)
    return nu, V
def prof_g(kind, w):
    if kind == 'P3': return (lambda r: 1/(2*w)/np.cosh(r/w)**2), 18*w          # Theta = (D/2)(1+tanh(r/w))
    if kind == 'P4': return (lambda r: np.exp(-(r/w)**2)/(w*np.sqrt(np.pi))), 6.6*w   # Theta = (D/2)(1+erf(r/w))
def _rhs_factory(om, ka, De, g, N):
    def rhs(r, y):
        Y = y.reshape(N, 2, -1); gg = g(r); a = om + 0.5j * SGN * De * gg
        out = np.empty_like(Y)
        out[:, 0, :] = a[:, None] * Y[:, 0, :] + (ka/2) * Y[:, 1, :]
        out[:, 1, :] = -(ka/2) * Y[:, 0, :] - a[:, None] * Y[:, 1, :]
        return out.reshape(-1)
    return rhs
NSTEP = [0]
def integ_batch(kind, om, ka, De, w, Lfac=1.0, rtol=1e-12, atol=1e-13):
    De = np.atleast_1d(np.asarray(De, float)); N = len(De)
    g, L = prof_g(kind, w); L *= Lfac
    nu, V = branches(om, ka); rhs = _rhs_factory(om, ka, De, g, N)
    if abs(nu.imag) < 1e-12 * max(1, abs(nu)):    # reell: nur normierte Vektoren
        y0L = np.broadcast_to(V / np.linalg.norm(V, axis=0), (N, 2, 2)).astype(complex); y0R = y0L
    else:
        y0L = np.broadcast_to(V * np.array([np.exp(-nu*L), np.exp(nu*L)]), (N, 2, 2)).astype(complex)
        y0R = np.broadcast_to(V * np.array([np.exp(nu*L), np.exp(-nu*L)]), (N, 2, 2)).astype(complex)
    sl = solve_ivp(rhs, [-L, 0], y0L.reshape(-1), method='DOP853', rtol=rtol, atol=atol)
    sr = solve_ivp(rhs, [L, 0], y0R.reshape(-1), method='DOP853', rtol=rtol, atol=atol)
    NSTEP[0] += sl.t.size + sr.t.size
    return sl.y[:, -1].reshape(N, 2, 2), sr.y[:, -1].reshape(N, 2, 2)
def integ_full(kind, om, ka, De, w, Lfac=1.0, rtol=1e-12, atol=1e-13):
    De = np.atleast_1d(np.asarray(De, float)); N = len(De)
    g, L = prof_g(kind, w); L *= Lfac
    rhs = _rhs_factory(om, ka, De, g, N)
    y0 = np.broadcast_to(np.eye(2, dtype=complex), (N, 2, 2)).reshape(-1).copy()
    s_ = solve_ivp(rhs, [-L, L], y0, method='DOP853', rtol=rtol, atol=atol)
    return s_.y[:, -1].reshape(N, 2, 2), L
def nd(a, b):   # normierte Determinante
    return (a[..., 0] * b[..., 1] - a[..., 1] * b[..., 0]) / (np.linalg.norm(a, axis=-1) * np.linalg.norm(b, axis=-1))
def Fmodes(WL, WR):
    """normierte Determinanten (Nullstellen = W1-Bedingungen); Spalten a=0, b=1. Rueckgabe dict."""
    La, Lb, Ra, Rb = WL[..., :, 0], WL[..., :, 1], WR[..., :, 0], WR[..., :, 1]
    return {'A': nd(Ra, La), 'A2': nd(Lb, Rb), 'B': nd(La, Rb), 'B2': nd(Ra, Lb)}
def Tc_from(WL, WR): return np.linalg.solve(WR, WL)
def rcoef(T):
    return {'A': -T[..., 1, 0] / T[..., 1, 1], 'A2': -T[..., 0, 1] / T[..., 0, 0], 'B': -T[..., 0, 0] / T[..., 0, 1], 'B2': -T[..., 1, 1] / T[..., 1, 0]}
def Tphi_closed(kind, om, ka, p):
    if kind == 'P1': D = p; return np.diag([np.exp(1j*SGN*D/2), np.exp(-1j*SGN*D/2)])
    if kind == 'P2': d, Kr = p; return expm(M2(om, ka, Kr, SGN) * d)
def Tinv_closed(kind, om, ka, p):
    if kind == 'P1': D = p; return np.diag([np.exp(-1j*SGN*D/2), np.exp(1j*SGN*D/2)])
    if kind == 'P2': d, Kr = p; return expm(-M2(om, ka, Kr, SGN) * d)
def Fmodes_closed(kind, om, ka, p):
    nu, V = branches(om, ka); T = np.linalg.solve(V, Tphi_closed(kind, om, ka, p) @ V)
    # W_L = V, W_R = Tphi^-1 V: Fmodes ueber normierte Determinanten
    WL = V[None]; WR = (Tinv_closed(kind, om, ka, p) @ V)[None]
    return {k: v[0] for k, v in Fmodes(WL, WR).items()}, T
def Fmodes_any(kind, om, ka, p, w=None):
    if kind in ('P1', 'P2'): return Fmodes_closed(kind, om, ka, p)[0]
    WL, WR = integ_batch(kind, om, ka, [p], w); return {k: v[0] for k, v in Fmodes(WL, WR).items()}
# ---- Kontrollen ----
tau0 = -2 * np.arctan(3 / np.sqrt(2)); atau = abs(tau0)
print("   --- Kontrollen P1 (geschlossen) gegen Vorab-Formel Delta = 2 arctan(mu/omega) ---")
for k2 in (5., 8.):
    om, ka = 1., np.sqrt(k2); mu = np.sqrt(ka**2/4 - om**2); Dv = 2*np.arctan(mu/om)
    fB2 = lambda D: abs(Fmodes_closed('P1', om, ka, D)[0]['B2']); fB = lambda D: abs(Fmodes_closed('P1', om, ka, D)[0]['B'])
    r1 = minimize_scalar(fB2, bounds=(Dv-0.2, Dv+0.2), method='bounded', options={'xatol': 1e-14}); r2 = minimize_scalar(fB, bounds=(2*np.pi-Dv-0.2, 2*np.pi-Dv+0.2), method='bounded', options={'xatol': 1e-14})
    print(f"   kappa^2={k2:g}: Vorab-Formel Delta = {Dv:.10f}; W1-B2 (links b, rechts a): Nullstelle {r1.x:.10f} (|F|={r1.fun:.1e}); W1-B (links a, rechts b): {r2.x:.10f} = 2pi - Vorab ({2*np.pi-Dv:.10f}), |F|={r2.fun:.1e}")
    chk(f"P1 kappa^2={k2:g}: Nullstelle von B2 = 2 arctan(mu/omega) (Vorab-Handformel)", abs(r1.x - Dv), 1e-9); chk(f"P1 kappa^2={k2:g}: Nullstelle von B = 2 pi - 2 arctan(mu/omega)", abs(r2.x - (2*np.pi - Dv)), 1e-9)
    Dg = np.linspace(0.01, 2*np.pi-0.01, 20001); fa = np.array([abs(Fmodes_closed('P1', om, ka, D)[0]['A']) for D in Dg]); print(f"        W1-A (reflexionsfrei) P1: min |F_A| im Scan (0,2pi) = {fa.min():.3e} (nur Delta = 0 mod 2 pi)")
    chk(f"P1 kappa^2={k2:g}: W1-A hat keine Nullstelle bei Delta in (0.01, 2 pi - 0.01)", 0.0, ok=fa.min() > 1e-3)
Tt = Fmodes_closed('P1', 1., np.sqrt(5), 0.0)[1]; chk("P1 Delta=0: T_c = 1", nrm(Tt - np.eye(2)))
print("   --- Numerik-Kontrollen P3/P4 ---")
om, ka = 1., np.sqrt(5)
for kind in ('P3', 'P4'):
    WL, WR = integ_batch(kind, om, ka, [0.0, 1.3, 4.0], 0.6); T = Tc_from(WL, WR)
    chk(f"{kind} Delta=0: T_c = 1", nrm(T[0] - np.eye(2)), 1e-9); chk(f"{kind}: det T_c = 1 (tr M = 0)", nrm(np.linalg.det(T) - 1), 1e-8)
    WL1, WR1 = integ_batch(kind, om, ka, [1.3, 4.0], 0.6, Lfac=1.0); WL2, WR2 = integ_batch(kind, om, ka, [1.3, 4.0], 0.6, Lfac=1.5)
    chk(f"{kind}: T_c konvergiert gegen die Intervalllaenge (L -> 1.5 L)", nrm(Tc_from(WL1, WR1) - Tc_from(WL2, WR2)), 1e-8)
    WL3, WR3 = integ_batch(kind, om, ka, [1.3, 4.0], 0.6, rtol=1e-10, atol=1e-11); chk(f"{kind}: T_c unabhaengig von rtol (1e-12 vs 1e-10)", nrm(Tc_from(WL1, WR1) - Tc_from(WL3, WR3)), 1e-7)
for kind in ('P3', 'P4'):
    errs = []
    for w_ in (0.004, 0.002):
        WL, WR = integ_batch(kind, om, ka, [1.5], w_); T = Tc_from(WL, WR)[0]; nu, V = branches(om, ka); T1 = np.linalg.solve(V, Tphi_closed('P1', om, ka, 1.5) @ V); errs.append(nrm(T - T1))
    print(f"   {kind}: |T_c(w) - T_c(P1)| bei w=0.004: {errs[0]:.3e}, w=0.002: {errs[1]:.3e}")
    chk(f"{kind} -> P1 fuer w -> 0 (Fehler halbiert sich mit w, Faktor 1.6..2.6)", 0.0, ok=1.6 < errs[0]/errs[1] < 2.6)
# P2 Numerik vs expm
Kr_, d_ = 2.0, 0.6
s_ = solve_ivp(lambda r, y: (M2(1., np.sqrt(5), Kr_, SGN) @ y.reshape(2, 2)).reshape(-1), [0, d_], np.eye(2, dtype=complex).reshape(-1), method='DOP853', rtol=1e-12, atol=1e-13)
chk("P2: expm(M_in d) = ODE-Integration", nrm(s_.y[:, -1].reshape(2, 2) - expm(M2(1., np.sqrt(5), Kr_, SGN) * d_)), 1e-10)
# f-Rahmen-Check: S(Theta) M0 S(Theta)^-1 = M(Theta') + Theta' G (Kontrolle der Beziehung f = S phi) im 2x2-Bild
th = 0.9; chk("f-Gleichung: S(th) M2(th'=0) S(th)^-1 = M2(th') + (-i s th'/2) sz fuer th'=0.5 (G|_U = -(i/2) sigma_z)", nrm(Smat(th) @ M2(1.1, 2.3, 0) @ np.linalg.inv(Smat(th)) - np.array([[1.1, 1.15*np.exp(-1j*SGN*th)], [-1.15*np.exp(1j*SGN*th), -1.1]])))
print("   Definition r: f links = e^{i mu rho} v_a + r e^{-i mu rho} v_b (a: Eigenwert +i mu), rechts f = S(Delta)[t e^{i mu rho} v_a]  (W1-A); W1-B: links reine a-Welle, rechts reine b-Welle.")
print("   Definition W2: T_f = S(Theta(rho2)) T_phi S(Theta(rho1))^-1 (f = S phi); D2: P2 von 0 bis d, P3/P4 roh [-L,L]; D1: aeussere freie Propagation zur Profilmitte zurueckgerechnet.")
# ---- W2-Funktionen ----
def Tf_P2(om, ka, d, Kr, ref):
    Mi = M2(om, ka, Kr, SGN); T = expm(Mi * d)
    if ref == 'D1': M0 = M2(om, ka, 0.0, SGN); E_ = expm(-M0 * d / 2); T = E_ @ T @ E_
    return Smat(Kr * d, SGN) @ T
def Tf_num(kind, om, ka, De, w, ref, Lfac=1.0):
    T, L = integ_full(kind, om, ka, De, w, Lfac)
    De = np.atleast_1d(De)
    if ref == 'D1':
        E_ = expm(-M2(om, ka, 0.0, SGN) * L); T = np.einsum('ij,njk,kl->nil', E_, T, E_)
    return np.array([Smat(D_, SGN) @ T[i] for i, D_ in enumerate(De)])
def discs(T):
    tr = np.trace(T, axis1=-2, axis2=-1); dt = np.linalg.det(T); dis = tr**2 - 4*dt
    return dis, np.abs(dis) / (np.abs(tr)**2 + 4*np.abs(dt)), tr, dt
def not_prop_1(T): return nrm(T - np.trace(T)/2 * np.eye(2)) / max(nrm(T), 1e-300)

# ---- generische 1D-/2D-Wurzelsuche ----
def roots_1d(Fb, xs, tol=1e-9, thresh=0.1):
    """Fb(array)->complex array. lokale Minima von |F| verfeinern (Brent auf |F|, dann Polieren der Nullstelle von Re(F conj(c)), c = F'); Rueckgabe (Nullstellen, bestes |F|)"""
    F = np.abs(Fb(xs)); idx = [i for i in range(1, len(xs)-1) if F[i] <= F[i-1] and F[i] <= F[i+1]]
    sols = []; best = F.min()
    f1 = lambda x: complex(Fb(np.array([x]))[0])
    for i in idx:
        if F[i] > thresh: continue
        lo, hi = xs[i-1], xs[i+1]
        r = minimize_scalar(lambda x: abs(f1(x)), bounds=(lo, hi), method='bounded', options={'xatol': 1e-14})
        x0, fv = float(r.x), float(r.fun)
        if fv < 1e-5:
            h = 1e-6; c = (f1(x0 + h) - f1(x0 - h)) / (2*h)
            if abs(c) > 0:
                g = lambda x: (f1(x) * np.conj(c)).real
                try:
                    xr = brentq(g, x0 - 1e-6, x0 + 1e-6, xtol=1e-15, rtol=1e-15)
                    if abs(f1(xr)) < fv: x0, fv = xr, abs(f1(xr))
                except Exception: pass
        if fv < tol:
            if not any(abs(x0 - s_) < 1e-6 for s_ in sols): sols.append(x0)
        best = min(best, fv)
    return sorted(sols), best
def roots_2d(Ff, x1, x2, tol=1e-9, thresh=0.3, bound1=None, bound2=None):
    """Ff(p1,p2)->complex (skalar). Raster, lokale Minima, root-Verfeinerung."""
    Z = np.array([[abs(Ff(a, b)) for a in x1] for b in x2])
    mf = minimum_filter(Z, size=3, mode='nearest'); cand = np.argwhere((Z == mf) & (Z < thresh)); sols = []
    for (i, j) in cand:
        f = lambda p: [Ff(p[0], p[1]).real, Ff(p[0], p[1]).imag]
        try: r = root(f, [x1[j], x2[i]], tol=1e-14, method='hybr')
        except Exception: continue
        if abs(complex(*f(r.x))) < tol:
            p = (float(r.x[0]), float(r.x[1]))
            if not any(abs(p[0]-q[0]) < 1e-5 and abs(p[1]-q[1]) < 1e-5 for q in sols): sols.append(p)
    return sols, float(Z.min())
def jac_rank(Ff_full, p0, h=1e-5):
    """Ff_full(array of 4 params) -> complex; Jacobian (2x4) singulaere Werte"""
    Jc = np.zeros((2, len(p0)))
    for k in range(len(p0)):
        pp = np.array(p0, float); pm = pp.copy(); pp[k] += h; pm[k] -= h
        d = (Ff_full(pp) - Ff_full(pm)) / (2*h); Jc[:, k] = [d.real, d.imag]
    return np.linalg.svd(Jc, compute_uv=False)
def mod2pi_ok(D, eps=1e-3): return abs(D - 2*np.pi*np.round(D/(2*np.pi))) > eps

# ---------- Rasterwerkzeuge fuer die Lösungsmengen ----------
MODES_OSC = ['A', 'A2', 'B', 'B2']
def refine(Z, x1, x2, Ff, tol=1e-9, thresh=0.3):
    mf = minimum_filter(Z, size=3, mode='nearest'); cand = np.argwhere((Z == mf) & (Z < thresh)); sols = []
    for (i, j) in cand:
        f = lambda p: [Ff(p[0], p[1]).real, Ff(p[0], p[1]).imag]
        try: r = root(f, [x1[j], x2[i]], tol=1e-14, method='hybr')
        except Exception: continue
        if abs(complex(*f(r.x))) < tol:
            p = (float(r.x[0]), float(r.x[1]))
            if not any(abs(p[0]-q[0]) < 1e-5 and abs(p[1]-q[1]) < 1e-5 for q in sols): sols.append(p)
    return sols
def W2F_P2(om, ka, d, Kr, ref):
    T = Tf_P2(om, ka, d, Kr, ref); dis, rel, tr, dt = discs(T); return dis / (abs(tr)**2 + 4*abs(dt))
def grid_P2_W1(om, ka, ds, Ks):
    Zs = {m: np.zeros((len(Ks), len(ds))) for m in MODES_OSC}
    for i, Kr in enumerate(Ks):
        for j, d in enumerate(ds):
            f = Fmodes_closed('P2', om, ka, (d, Kr))[0]
            for m in MODES_OSC: Zs[m][i, j] = abs(f[m])
    return Zs
def grid_num_W1(kind, om, ka, Ds, ws):
    Zs = {m: np.zeros((len(ws), len(Ds))) for m in MODES_OSC}
    for i, w_ in enumerate(ws):
        WL, WR = integ_batch(kind, om, ka, Ds, w_); f = Fmodes(WL, WR)
        for m in MODES_OSC: Zs[m][i] = np.abs(f[m])
    return Zs
def grid_num_W2(kind, om, ka, Ds, ws, ref):
    Z = np.zeros((len(ws), len(Ds)))
    for i, w_ in enumerate(ws):
        T = Tf_num(kind, om, ka, Ds, w_, ref); dis, rel, tr, dt = discs(T); Z[i] = rel
    return Z
def W2F_num(kind, om, ka, D, w_, ref):
    T = Tf_num(kind, om, ka, [D], w_, ref)[0]; dis, rel, tr, dt = discs(T); return dis / (abs(tr)**2 + 4*abs(dt))
results = {}   # (profil, bedingung) -> Liste (Konfig, Loesungen)
CFG_OSC = [(1.0, np.sqrt(5)), (1.0, np.sqrt(8)), (0.6, 2.0), (1.7, 4.5)]
CFG_DEC = [(1.0, 1.5), (2.0, 2.5)]
def cfg_name(c): return f"omega={c[0]:g}, kappa={c[1]:.4f} (kappa/2omega={c[1]/(2*c[0]):.3f})"
print("\n   ===== P1 (scharfer Knick, geschlossen): Lösungsmengen in Delta (1D) =====")
for (om, ka) in CFG_OSC:
    out = {}
    xs = np.linspace(0.005, 4*np.pi - 0.005, 8001)
    for m in MODES_OSC:
        Fb = lambda x, m=m: np.array([Fmodes_closed('P1', om, ka, D)[0][m] for D in x]); sols, best = roots_1d(Fb, xs, tol=1e-12)
        out[m] = [round(s_, 8) for s_ in sols if mod2pi_ok(s_)]
    print(f"   {cfg_name((om,ka))}: Nullstellen Delta in (0,4pi), Delta !=0 mod 2pi:", out)
for (om, ka) in CFG_DEC:
    xs = np.linspace(0.005, 4*np.pi - 0.005, 8001)
    Fb = lambda x: np.array([Fmodes_closed('P1', om, ka, D)[0]['B'] for D in x]); sols, best = roots_1d(Fb, xs, tol=1e-12)
    print(f"   {cfg_name((om,ka))} [abklingend]: Nullstellen von W1-B (beidseitig abklingend) in (0,4pi): {[round(s_,8) for s_ in sols]}, bestes |F| = {best:.3e}  (Vorab: keine, rechte Seite reell > 1)")
    chk(f"P1 omega>kappa/2 ({cfg_name((om,ka))}): keine beidseitig abklingende Loesung (min |F| > 1e-3)", 0.0, ok=best > 1e-3)

# ===================== P2 (Rampe): 2D in (d, K_rho) =====================
print("\n   ===== P2 (Rampe, Theta' = K_rho auf [0,d], Delta = K_rho d): W1/W2 Lösungen in (d, K_rho) bei festem (omega, kappa) =====")
ds = np.linspace(0.05, 4*np.pi, 241); Ks = np.linspace(-6, 6, 241)
P2sol = {}
def P2_filter(sols): return [(d, K) for (d, K) in sols if 0.05 <= d <= 4*np.pi + 1e-9 and 1e-3 < abs(K) <= 6.0 and mod2pi_ok(K*d)]
for ci, (om, ka) in enumerate(CFG_OSC):
    Zs = grid_P2_W1(om, ka, ds, Ks)
    for m in MODES_OSC:
        sols = refine(Zs[m], ds, Ks, lambda d, K, m=m: Fmodes_closed('P2', om, ka, (d, K))[0][m])
        allk = len(sols); sols = P2_filter(sols); P2sol[('W1', m, om, ka)] = sols
        print(f"   P2 W1-{m:2s} {cfg_name((om,ka))}: {len(sols)} Nullstellen (d,K_rho) mit Delta !=0 mod 2pi, |K|>1e-3 (roh {allk}); erste:", [(round(a, 5), round(b, 5)) for a, b in sols[:5]])
    for ref in ('D2', 'D1'):
        Z = np.array([[abs(W2F_P2(om, ka, d, K, ref)) for d in ds] for K in Ks])
        sols = refine(Z, ds, Ks, lambda d, K: W2F_P2(om, ka, d, K, ref), thresh=0.05)
        sols = [(d, K) for (d, K) in sols if 0.05 <= d <= 4*np.pi + 1e-9 and 1e-3 < abs(K) <= 6.0 and not_prop_1(Tf_P2(om, ka, d, K, ref)) > 1e-6]
        P2sol[('W2' + ref, '', om, ka)] = sols
        print(f"   P2 W2-{ref} {cfg_name((om,ka))}: {len(sols)} Nullstellen der rel. Diskriminante (T nicht prop. 1); erste:", [(round(a, 5), round(b, 5)) for a, b in sols[:5]])
for ci, (om, ka) in enumerate(CFG_DEC):
    Zb = np.array([[abs(Fmodes_closed('P2', om, ka, (d, K))[0]['B']) for d in ds] for K in Ks])
    sols = P2_filter(refine(Zb, ds, Ks, lambda d, K: Fmodes_closed('P2', om, ka, (d, K))[0]['B'])); P2sol[('W1', 'Bdec', om, ka)] = sols
    print(f"   P2 W1-B (beidseitig abklingend) {cfg_name((om,ka))}: {len(sols)} Nullstellen; erste:", [(round(a, 5), round(b, 5)) for a, b in sols[:5]])
    Z = np.array([[abs(W2F_P2(om, ka, d, K, 'D2')) for d in ds] for K in Ks])
    sols = refine(Z, ds, Ks, lambda d, K: W2F_P2(om, ka, d, K, 'D2'), thresh=0.05)
    sols = [(d, K) for (d, K) in sols if 0.05 <= d <= 4*np.pi + 1e-9 and 1e-3 < abs(K) <= 6.0 and not_prop_1(Tf_P2(om, ka, d, K, 'D2')) > 1e-6]; P2sol[('W2D2', '', om, ka)] = sols
    print(f"   P2 W2-D2 {cfg_name((om,ka))}: {len(sols)} Nullstellen; erste:", [(round(a, 5), round(b, 5)) for a, b in sols[:5]])
# Kodimension: Jacobian-Rang in (d, K, omega, kappa)
print("\n   --- Kodimension P2 (Jacobian [Re F; Im F] nach (d, K_rho, omega, kappa); zwei positive singulaere Werte = zwei unabhaengige reelle Bedingungen) ---")
codim = {}
for key, sols in P2sol.items():
    if not sols: continue
    cond, m, om, ka = key
    if cond == 'W1':
        mm = 'B' if m == 'Bdec' else m
        Ffull = lambda p, mm=mm: Fmodes_closed('P2', p[2], p[3], (p[0], p[1]))[0][mm]
    else:
        ref = cond[2:]; Ffull = lambda p, ref=ref: W2F_P2(p[2], p[3], p[0], p[1], ref)
    sv = [jac_rank(Ffull, [d, K, om, ka]) for (d, K) in sols[:3]]
    codim[key] = sv; print(f"   {cond}{('-'+m) if m else ''} {cfg_name((om,ka))}: singulaere Werte (erste Loesungen):", [np.round(x_, 4).tolist() for x_ in sv])

# ===================== P3/P4 (glatt): 2D in (Delta, w) =====================
print("\n   ===== P3 (tanh) / P4 (erf): W1/W2 Lösungen in (Delta, w) bei festem (omega, kappa) =====")
Dg = np.linspace(0.05, 4*np.pi, 96); wg = [0.15, 0.25, 0.4, 0.6, 0.8, 1.0, 1.3, 1.7, 2.2, 3.0]
NUMsol = {}
def NUM_filter(sols): return [(D, w_) for (D, w_) in sols if 0.1 <= w_ <= 3.2 and 0.05 <= D <= 4*np.pi + 1e-9 and mod2pi_ok(D)]   # nur im abgesuchten Bereich (Delta,w); w>3.2 / Delta<0.05 waeren stoerungstheoretische Fast-Nullen
for kind in ('P3', 'P4'):
    for (om, ka) in CFG_OSC:
        t0 = time.time(); Zs = grid_num_W1(kind, om, ka, Dg, wg)
        for m in MODES_OSC:
            sols = refine(Zs[m], Dg, wg, lambda D, w_, m=m: Fmodes_any(kind, om, ka, D, w_)[m], thresh=0.08)
            allk = len(sols); sols = NUM_filter(sols); NUMsol[(kind, 'W1', m, om, ka)] = sols
            print(f"   {kind} W1-{m:2s} {cfg_name((om,ka))}: {len(sols)} Nullstellen (Delta,w) mit Delta !=0 mod 2pi (roh {allk}); erste:", [(round(a, 5), round(b, 5)) for a, b in sols[:4]])
        Z2 = grid_num_W2(kind, om, ka, Dg, wg, 'D1')
        sols = refine(Z2, Dg, wg, lambda D, w_: W2F_num(kind, om, ka, D, w_, 'D1'), thresh=0.05)
        sols = NUM_filter(sols); NUMsol[(kind, 'W2D1', '', om, ka)] = sols
        print(f"   {kind} W2-D1 {cfg_name((om,ka))}: {len(sols)} Nullstellen der rel. Diskriminante; erste:", [(round(a, 5), round(b, 5)) for a, b in sols[:4]], f"  [{time.time()-t0:.0f} s]")
    for (om, ka) in CFG_OSC:
        Z2 = grid_num_W2(kind, om, ka, Dg, wg, 'D2')
        sols = NUM_filter(refine(Z2, Dg, wg, lambda D, w_: W2F_num(kind, om, ka, D, w_, 'D2'), thresh=0.05)); NUMsol[(kind, 'W2D2', '', om, ka)] = sols
        print(f"   {kind} W2-D2 (roh, L = L0) {cfg_name((om,ka))}: {len(sols)} Nullstellen der rel. Diskriminante; erste:", [(round(a, 5), round(b, 5)) for a, b in sols[:4]])
    om, ka = CFG_DEC[0]
    Zs = grid_num_W1(kind, om, ka, Dg, wg)
    sols = NUM_filter(refine(Zs['B'], Dg, wg, lambda D, w_: Fmodes_any(kind, om, ka, D, w_)['B'], thresh=0.08)); NUMsol[(kind, 'W1', 'Bdec', om, ka)] = sols
    print(f"   {kind} W1-B (beidseitig abklingend) {cfg_name((om,ka))}: {len(sols)} Nullstellen; erste:", [(round(a, 5), round(b, 5)) for a, b in sols[:4]], f" min |F| Raster = {Zs['B'].min():.3e}")
print("\n   --- Kodimension P3/P4 (Jacobian nach (Delta, w, omega, kappa)) ---")
for key, sols in NUMsol.items():
    if not sols: continue
    kind, cond, m, om, ka = key
    if cond == 'W1': mm = 'B' if m == 'Bdec' else m; Ffull = lambda p, kind=kind, mm=mm: Fmodes_any(kind, p[2], p[3], p[0], p[1])[mm]
    else: Ffull = lambda p, kind=kind: W2F_num(kind, p[2], p[3], p[0], p[1], 'D1')
    sv = [jac_rank(Ffull, [D, w_, om, ka], h=2e-5) for (D, w_) in sols[:2]]
    codim[key] = sv; print(f"   {kind} {cond}{('-'+m) if m else ''} {cfg_name((om,ka))}: singulaere Werte:", [np.round(x_, 4).tolist() for x_ in sv])
# W2 roh (D2) fuer P3/P4: Abhaengigkeit von der Intervalllaenge
print("\n   --- W2-D1 (zentriert) gegen W2-D2 (roh ueber [-L,L]): Abhaengigkeit von der Intervalllaenge L; 1D-Scan in Delta bei dem (vollpraezisen) w der gefundenen 2D-Nullstelle ---")
def Lscan(kind, om, ka, w_, ref):
    out = {}
    xs = np.linspace(0.05, 4*np.pi, 2001)
    for lf in (1.0, 1.1, 1.3):
        def Fb(x, lf=lf):
            T = Tf_num(kind, om, ka, x, w_, ref, Lfac=lf); dis, rel, tr, dt = discs(T); return dis / (np.abs(tr)**2 + 4*np.abs(dt))
        sols, best = roots_1d(Fb, xs, tol=1e-8, thresh=0.1); out[lf] = [round(s_, 6) for s_ in sols]
    return out
for kind, (om, ka), ref in (('P3', (1.7, 4.5), 'D1'), ('P4', (1.0, np.sqrt(8)), 'D1'), ('P3', (0.6, 2.0), 'D2')):
    sl = NUMsol.get((kind, 'W2' + ref, '', om, ka), [])
    if not sl: print(f"   {kind} {cfg_name((om,ka))}: keine {ref}-Nullstelle zum Testen vorhanden"); continue
    D0, w0_ = sl[0]; out = Lscan(kind, om, ka, w0_, ref)
    print(f"   {kind} {cfg_name((om,ka))}, w={w0_:.6f} (2D-Nullstelle Delta={D0:.6f}, {ref}): Nullstellen in Delta bei L/L0 = 1, 1.1, 1.3: {out}")
    if ref == 'D1': chk(f"{kind}: W2-D1 unabhaengig von der Intervalllaenge (Nullstelle bleibt bei Delta = {D0:.5f}, L/L0 = 1, 1.1, 1.3)", 0.0, ok=all(any(abs(x - D0) < 1e-5 for x in out[k]) for k in (1.0, 1.1, 1.3)))
    else: print(f"   {kind}: W2-D2 (roh): Nullstelle bleibt bei Delta = {D0:.5f} fuer L/L0 = 1.1 / 1.3?  {[any(abs(x - D0) < 1e-5 for x in out[k]) for k in (1.1, 1.3)]} -> {'L-abhaengig' if not all(any(abs(x - D0) < 1e-5 for x in out[k]) for k in (1.1, 1.3)) else 'L-unabhaengig'}")

# ===================== Zusammenfassung Teil b =====================
print("\n   ===== Zusammenfassung Teil b (Lösungsmengen) =====")
def nonempty(prof, cond, modes):
    n = 0; ex = None
    for key, sols in (P2sol.items() if prof == 'P2' else NUMsol.items()):
        if prof == 'P2':
            c, m, om, ka = key
            ok = (c == 'W1' and m in modes) or (c.startswith('W2') and c in modes)
        else:
            kd, c, m, om, ka = key
            if kd != prof: continue
            ok = (c == 'W1' and m in modes) or (c.startswith('W2') and c in modes)
        if ok and sols:
            n += len(sols); ex = ex or (key, sols[0])
    return n, ex
LES = {'W1-A (reflexionsfrei)': ['A', 'A2'], 'W1-B (Zweigwechsel/abklingend)': ['B', 'B2', 'Bdec'], 'W2-D1 (zentriert)': ['W2D1'], 'W2-D2 (Vorab-Wortlaut)': ['W2D2']}
verd = {}
for lname, modes in LES.items():
    cnt = {p: nonempty(p, None, modes)[0] for p in ('P2', 'P3', 'P4')}
    verd[lname] = cnt; print(f"   {lname:34s}: Zahl der Nullstellen (Delta !=0 mod 2pi, summiert ueber die abgesuchten (omega, kappa)): P2 {cnt['P2']}, P3 {cnt['P3']}, P4 {cnt['P4']}")
allk = ['A', 'A2', 'B', 'B2', 'Bdec', 'W2D1', 'W2D2']
cntall = {p: nonempty(p, None, allk)[0] for p in ('P2', 'P3', 'P4')}
print(f"   alle Lesarten zusammen: {cntall}")
rank2 = [np.round(v[0], 3).tolist() for k, v in codim.items()]
ranks = {}
for k, v in codim.items():
    for sv in v: ranks.setdefault(int(np.sum(np.array(sv) > 1e-6)), 0); ranks[int(np.sum(np.array(sv) > 1e-6))] += 1
print("   Rang der Jacobi-Matrizen [Re F; Im F] an allen untersuchten Nullstellen (Rang: Anzahl):", ranks, " (Rang 2 = zwei unabhaengige reelle Bedingungen = Kodimension 2; Rang 1 = Kodimension 1)")
print("   --- Klassifikation der Lösungsmenge je Profil und Bedingung (abgesuchter Bereich; Rang an den gefundenen Nullstellen) ---")
for prof in ('P2', 'P3', 'P4'):
    for lname, modes in LES.items():
        rk = []
        for key, sv in codim.items():
            if prof == 'P2': c, m = key[0], key[1]; okp = True
            else: okp = key[0] == prof; c, m = key[1], key[2]
            if okp and ((c == 'W1' and m in modes) or (c.startswith('W2') and c in modes)): rk += [int(np.sum(np.array(x_) > 1e-6)) for x_ in sv]
        n_ = verd[lname][prof]
        print(f"   {prof} {lname:34s}: {'LEER im abgesuchten Bereich' if n_ == 0 else str(n_) + ' Nullstellen, Rang(Jacobi) ' + str(sorted(set(rk))) + ' -> ' + ('Kodimension 2' if rk and min(rk) == 2 else 'Kodimension 1 oder gemischt')}")
print("   Deutung: W1-B/W2 sind je EINE komplexe Gleichung in den vier reellen Parametern (Profilparameter 1, 2, omega, kappa): Loesungsmenge = Flaeche (Kodimension 2) im 4-dim. Raum; bei festem (omega, kappa) isolierte Punkte (Delta, w) bzw. (d, K_rho).")
print("   Die Loesungsmenge faellt nicht mit kappa = 2 omega zusammen: gefundene Nullstellen bei kappa/(2 omega) in", sorted(set(round(c_[1]/(2*c_[0]), 3) for c_ in CFG_OSC)), "(alle > 1; auf kappa=2 omega waere mu = 0)")

# ================================================================== Teil c
print("\n" + "=" * 100); print("--- Teil c: Zahlen der Kette (omega = 1, kappa^2 in {5, 8}) ---")
lg3 = np.log(3); dtarget = [0.5*lg3, np.pi, 2*np.pi]; Dtarget = [lg3, atau, 2*np.pi - atau, np.pi]
print(f"   |tau0| = {atau:.10f}, 2pi - |tau0| = {2*np.pi-atau:.10f}, ln 3 = {lg3:.10f}, (1/2) ln 3 = {0.5*lg3:.10f}")
print("   --- c1: Rampe K_rho = 2, d = (1/2) ln 3 ---")
c1_hit = False
for k2 in (5., 8.):
    om, ka = 1., np.sqrt(k2); d_ = 0.5*lg3; Kr = 2.0
    f, T = Fmodes_closed('P2', om, ka, (d_, Kr)); nu, V = branches(om, ka); Tc = np.linalg.solve(V, Tphi_closed('P2', om, ka, (d_, Kr)) @ V); rr = rcoef(Tc)
    print(f"   kappa^2={k2:g}: |F| (normierte Det.) A {abs(f['A']):.4e}, A2 {abs(f['A2']):.4e}, B {abs(f['B']):.4e}, B2 {abs(f['B2']):.4e};  |r|: A {abs(rr['A']):.4e}, A2 {abs(rr['A2']):.4e}, B {abs(rr['B']):.4e}, B2 {abs(rr['B2']):.4e}")
    for ref in ('D2', 'D1'):
        T2 = Tf_P2(om, ka, d_, Kr, ref); dis, rel, tr, dt = discs(T2)
        print(f"        W2-{ref}: tr = {tr:.6f}, det = {dt:.6f}, disc = {dis:.6f}, rel. Diskriminante = {rel:.4e}")
        if rel < 1e-6: c1_hit = True
    if min(abs(rr[m]) for m in MODES_OSC) < 1e-6: c1_hit = True
print(f"   c1 Treffer (|r| bzw. relative Diskriminante < 1e-6): {'JA' if c1_hit else 'nein'}")
# c2
print("   --- c2: Rampe K_rho = 2, d frei in (0, 4pi] ---")
xs_d = np.linspace(0.05, 4*np.pi, 20001)   # d < 0.05: T -> 1 (trivial, proportional zu 1), ausgeschlossen
c2_roots = {}; c2_hits = []; c2_N = 0; c2_N_triv = 0
for k2 in (5., 8.):
    om, ka = 1., np.sqrt(k2)
    for cond in MODES_OSC + ['W2D2', 'W2D1']:
        if cond in MODES_OSC: Fb = lambda x, cond=cond: np.array([Fmodes_closed('P2', om, ka, (d, 2.0))[0][cond] for d in x])
        else:
            ref = cond[2:]; Fb = lambda x, ref=ref: np.array([W2F_P2(om, ka, d, 2.0, ref) for d in x])
        sols, best = roots_1d(Fb, xs_d, tol=1e-9, thresh=0.2)
        # Filter: W2 nicht proportional zu 1
        if cond.startswith('W2'): sols = [x for x in sols if not_prop_1(Tf_P2(om, ka, x, 2.0, cond[2:])) > 1e-6]
        nontriv = [x for x in sols if mod2pi_ok(2*x)]; triv = [x for x in sols if not mod2pi_ok(2*x)]
        c2_roots[(k2, cond)] = (sols, best)
        # naechster Abstand zu Zielen
        near = {round(t, 4): min(abs(Fb(np.array([x]))[0]) for x in np.linspace(t*(1-1e-3), t*(1+1e-3), 41)) for t in dtarget}
        print(f"   kappa^2={k2:g} {cond:5s}: Nullstellen d: nichttrivial (Delta=2d !=0 mod 2pi) {[round(x, 6) for x in nontriv]}, Delta=0 mod 2pi {[round(x, 6) for x in triv]}; bestes |F| im Raster {best:.3e}; min |F| im +-1e-3-Fenster um d=(1/2)ln3, pi, 2pi: {near}")
        c2_N += len(nontriv); c2_N_triv += len(triv)
        for x in sols:
            for t in dtarget:
                if abs(x - t) < 1e-3*t: c2_hits.append((k2, cond, x, t, mod2pi_ok(2*x)))
c2_width = sum(2e-3*t for t in dtarget); c2_rng = 4*np.pi
c2_exp = c2_N * c2_width / c2_rng; c2_exp_all = (c2_N + c2_N_triv) * c2_width / c2_rng
print(f"   c2: Zahl der Nullstellen im Bereich (nichttrivial / inkl. Delta=0): {c2_N} / {c2_N + c2_N_triv}; Trefferbreite {c2_width:.5f}, Bereich {c2_rng:.5f}; Zufallserwartung = {c2_exp:.5f} (inkl. trivialer {c2_exp_all:.5f})")
print(f"   c2 Treffer (Nullstelle bei d in {{(1/2)ln3, pi, 2pi}} relativ 1e-3): {c2_hits if c2_hits else 'keine'}")
# c3
print("   --- c3: P3/P4, w in {1, (1/2) ln 3}, Delta frei in (0, 2pi) ---")
xs_D = np.linspace(0.004, 2*np.pi - 0.004, 1571)
c3_N = 0; c3_hits = []; c3_list = []
for kind in ('P3', 'P4'):
    for w_ in (1.0, 0.5*lg3):
        for k2 in (5., 8.):
            om, ka = 1., np.sqrt(k2)
            cache = {}
            def allF(x):
                key = (x.tobytes()); 
                if key not in cache:
                    WL, WR = integ_batch(kind, om, ka, x, w_); cache[key] = Fmodes(WL, WR)
                return cache[key]
            for cond in MODES_OSC + ['W2D1']:
                if cond in MODES_OSC: Fb = lambda x, cond=cond: allF(x)[cond]
                else: Fb = lambda x: (lambda T: (lambda dd: dd[0] / (np.abs(dd[2])**2 + 4*np.abs(dd[3])))(discs(T)))(Tf_num(kind, om, ka, x, w_, 'D1'))
                sols, best = roots_1d(Fb, xs_D, tol=1e-9, thresh=0.1)
                sols = [x for x in sols if mod2pi_ok(x)]
                near = {round(t, 4): float(min(np.abs(Fb(np.linspace(t*(1-1e-3), t*(1+1e-3), 21))))) for t in Dtarget}
                print(f"   {kind} w={w_:.4f} kappa^2={k2:g} {cond:5s}: {len(sols)} Nullstellen Delta in (0,2pi): {[round(x, 6) for x in sols]}; bestes |F| Raster {best:.3e}; min |F| in den Ziel-Fenstern (ln3, |tau0|, 2pi-|tau0|, pi): {near}")
                c3_N += len(sols)
                for x in sols:
                    c3_list.append((kind, w_, k2, cond, x))
                    for t in Dtarget:
                        if abs(x - t) < 1e-3*t: c3_hits.append((kind, w_, k2, cond, x, t))
c3_width = sum(2e-3*t for t in Dtarget); c3_rng = 2*np.pi; c3_exp = c3_N * c3_width / c3_rng
print(f"   c3: Zahl der Nullstellen im Bereich: {c3_N}; Trefferbreite {c3_width:.5f}, Bereich {c3_rng:.5f}; Zufallserwartung = {c3_exp:.5f}")
print(f"   c3 Treffer (Delta in {{ln3, |tau0|, 2pi-|tau0|, pi}} relativ 1e-3): {c3_hits if c3_hits else 'keine'}")
c_sum_exp = c2_exp + c3_exp
print(f"   Summe der Zufallserwartung c2 + c3 = {c_sum_exp:.5f}  (Kriterium: <= 0.05)")
c_hit = c1_hit or bool(c2_hits) or bool(c3_hits)
print(f"   Treffer in c1, c2 oder c3: {'JA' if c_hit else 'nein'}")

# ================================================================== Teil d
print("\n" + "=" * 100); print("--- Teil d: Bericht (kein Kriterium) ---")
print("   d1: omega frei, Rampe K_rho = 2 (d, omega) 2D-Nullstellen, kappa^2 in {5, 8}, omega in (0.2, kappa/2):")
for k2 in (5., 8.):
    ka = np.sqrt(k2); oms = np.linspace(0.2, ka/2 - 0.01, 121); dd = np.linspace(0.05, 4*np.pi, 241)
    for cond in MODES_OSC + ['W2D2', 'W2D1']:
        if cond in MODES_OSC: Ff = lambda d, om, cond=cond: Fmodes_closed('P2', om, ka, (d, 2.0))[0][cond]
        else: Ff = lambda d, om, cond=cond: W2F_P2(om, ka, d, 2.0, cond[2:])
        Z = np.array([[abs(Ff(d, om)) for d in dd] for om in oms])
        sols = [(d, om) for (d, om) in refine(Z, dd, oms, Ff, thresh=0.1) if d > 0.02 and 0.2 < om < ka/2 - 1e-4 and (cond in MODES_OSC and mod2pi_ok(2*d) or cond.startswith('W2'))]
        print(f"     kappa^2={k2:g} {cond:5s}: {len(sols)} Nullstellen (d, omega); erste:", [(round(a, 5), round(b, 5)) for a, b in sols[:4]])
print("   d2: elliptische Lesart (iomega -> reelle Rate a, omega -> -i a), a = 1, Rampe (d, K_rho):")
for k2 in (5., 8.):
    ka = np.sqrt(k2); om = -1j*1.0
    nu0, V0 = branches(om, ka); print(f"     kappa^2={k2:g}: Aussen nu0^2 = {nu0**2:.4f} (stets < 0: rein oszillierend, a^2 + kappa^2/4 = {1 + k2/4:.4f}); Jordan-Block nur bei kappa = 0 und K_rho = 2a")
    for cond in MODES_OSC + ['W2D2']:
        if cond in MODES_OSC: Ff = lambda d, K, cond=cond: Fmodes_closed('P2', om, ka, (d, K))[0][cond]
        else: Ff = lambda d, K: W2F_P2(om, ka, d, K, 'D2')
        Z = np.array([[abs(Ff(d, K)) for d in ds] for K in Ks]); sols = refine(Z, ds, Ks, Ff, thresh=0.1)
        sols = [(d, K) for (d, K) in sols if 0.05 <= d <= 4*np.pi + 1e-9 and 1e-3 < abs(K) <= 6.0 and mod2pi_ok(K*d)]
        print(f"     kappa^2={k2:g} {cond:5s}: {len(sols)} Nullstellen (d, K_rho) mit Delta !=0; erste:", [(round(a, 5), round(b, 5)) for a, b in sols[:3]])
        if cond in ('A', 'A2') and sols:
            # Diagnose: T_phi = +-1 (sin(chi d) = 0)? chi^2 = (a - K/2)^2 + kappa^2/4
            devs = []; trdev = []
            for (d, K) in sols:
                chi = np.sqrt((1.0 - K/2)**2 + k2/4); n_ = np.round(d*chi/np.pi); devs.append(abs(d*chi - n_*np.pi))
                Tp = Tphi_closed('P2', -1j*1.0, ka, (d, K)); trdev.append(min(nrm(Tp - np.eye(2)), nrm(Tp + np.eye(2))))
            print(f"        Diagnose: {len(sols)} Nullstellen, max |chi d - n pi| = {max(devs):.2e}, max |T_phi -+ 1| = {max(trdev):.2e}  (T_phi = +-1 auf den Kurven d = n pi/chi(K), chi^2 = (a-K/2)^2 + kappa^2/4)")
        if sols:
            if cond in MODES_OSC: Fe = lambda p, cond=cond: Fmodes_closed('P2', -1j*p[2], p[3], (p[0], p[1]))[0][cond]
            else: Fe = lambda p: W2F_P2(-1j*p[2], p[3], p[0], p[1], 'D2')
            print("        Jacobi-singulaere Werte (d, K, a, kappa):", [np.round(jac_rank(Fe, [d, K, 1.0, ka]), 4).tolist() for (d, K) in sols[:3]])
print("   d3: Verhalten am Null-Punkt kappa = 2 omega (omega = 1):")
d_, Kr = 0.5*lg3, 2.0
for eps in (0.1, 0.01, 1e-3, 1e-4):
    ka = 2*(1 - eps); f, T_ = Fmodes_closed('P2', 1., ka, (d_, Kr)); nu, V = branches(1., ka); Tc = np.linalg.solve(V, Tphi_closed('P2', 1., ka, (d_, Kr)) @ V); rr = rcoef(Tc)
    print(f"     kappa/2omega = {1-eps:.4f}: |r_A| = {abs(rr['A']):.5f}, |r_A2| = {abs(rr['A2']):.5f}, |r_B| = {abs(rr['B']):.5f}, |r_B2| = {abs(rr['B2']):.5f}; cond(V) = {np.linalg.cond(V):.2e}")
for om in (0.5, 1.0, 2.0):
    out = []
    for eps in (0.2, 0.05, 0.01):
        ka = 2*om*(1 - eps); mu = np.sqrt(ka**2/4 - om**2) if ka**2/4 > om**2 else None
        out.append(None)
    # P1: Delta-Nullstelle von B2 bei kappa -> 2 omega von oben
    vals = [(round(k_, 4), round(2*np.arctan(np.sqrt(k_**2/4 - om**2)/om), 6)) for k_ in (2*om*1.2, 2*om*1.05, 2*om*1.01, 2*om*1.001)]
    print(f"     P1: omega={om}: (kappa, Delta_B2 = 2 arctan(mu/omega)) fuer kappa -> 2 omega von oben: {vals}  -> Delta -> 0 (Null-Punkt faellt auf die triviale Loesung Delta = 0)")
Mnil = M2(1., 2., 0.); print("     kappa = 2 omega: M0 = ", Mnil.tolist(), f"; M0^2 = {nrm(Mnil@Mnil):.1e}, M0 != 0: Jordan-Block; Aussentransfer 1 + M0 x ist selbst parabolisch (tr = 2)")
for ref in ('D2', 'D1'):
    T2 = Tf_P2(1., 2., 0.5*lg3, 2.0, ref); dis, rel, tr, dt = discs(T2); print(f"     P2 (K_rho=2, d=(1/2)ln3) bei kappa=2 omega: W2-{ref}: rel. Diskriminante = {rel:.4e}, tr = {tr:.5f}")
print("   d4: Rest (4-dim): M|_Rest hat bei Theta'=0 Eigenwerte +-sqrt(omega^2 + 3 kappa^2/4) (nie 0), mit Theta' Imaginaerteile verschoben (Teil a, Tabelle); det M_Rest nie 0 im Scan; der Rest traegt weder Wand noch Jordan-Block.")

# ================================================================== Bilanz
print("\n" + "=" * 100); print("--- Bilanz ---")
print(f"Zaehler: PASS = {npass}, FAIL = {nfail}")
a_ok = mark_a and res["detU"] < 1e-12
print(f"H561a: {'erfuellt (numerisch; Wolfram-Gegenprobe k830b offen)' if a_ok else 'NICHT erfuellt'}: Reste M P_U - Form: {res['form_p']:.2e}, [P_U, Theta'-Term]: {res['PU_th']:.2e}, tr P_U = 12 ({res['trPU']:.1e}), Vorzeichen s = +1, U profilunabhaengig.")
def lesart_b(names): return sum(1 for p in ('P2', 'P3', 'P4') if sum(verd[n][p] for n in names) > 0)
for lname_set, label in [(list(LES), 'alle Lesarten (W1-A, W1-B, W2-D1, W2-D2)'), (['W1-A (reflexionsfrei)'], 'nur W1-A (reflexionsfrei, Standard-r)'), (['W1-B (Zweigwechsel/abklingend)'], 'nur W1-B (Zweigwechsel; Vorab-Handformel)'), (['W2-D1 (zentriert)', 'W2-D2 (Vorab-Wortlaut)'], 'nur W2 (D1 oder D2)'), (['W2-D2 (Vorab-Wortlaut)'], 'nur W2-D2 (Vorab-Wortlaut roh)'), (['W1-A (reflexionsfrei)', 'W2-D2 (Vorab-Wortlaut)'], 'W1-A oder W2-D2 (wortgetreu)')]:
    n = lesart_b(lname_set); print(f"H561b [{label}]: Profile aus P2-P4 mit nichtleerer Loesungsmenge (Delta !=0, Kodim. 2, kappa != 2 omega): {n} von 3 -> {'erfuellt' if n >= 2 else 'nicht erfuellt'}")
print(f"H561c: Treffer c1/c2/c3: {'JA' if c_hit else 'nein'}; Zufallserwartung c2+c3 = {c_sum_exp:.5f} (<= 0.05: {'ja' if c_sum_exp <= 0.05 else 'nein'}) -> {'erfuellt' if (c_hit and c_sum_exp <= 0.05) else 'nicht erfuellt'}")
print(f"Laufzeit {time.time()-t_start:.0f} s, ODE-Schritte {NSTEP[0]}")
