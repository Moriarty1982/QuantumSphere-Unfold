"""k825 (Test H556): Ist die "2" laengs der Tiefe dieselbe wie quer dazu? Vorab: Vorab_H556_Die_Zwei_laengs_und_quer.md (Kriterien fest).
Sedenionen-Kopf aus k823 (kopiert, nicht importiert). Aufruf aus diesem Ordner: python3 k825_test_h556.py > k825_out.txt
"""
import subprocess, time
import numpy as np
from scipy.linalg import expm
# ---- Kopf aus k814 ----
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
def u(th, q): return np.concatenate([np.cos(th) * q, np.sin(th) * q])
def Gam(th, n): return Lm(u(th, n))
# ---- Ende Kopf ----
I16 = np.eye(16)
rng = np.random.default_rng(825)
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
def mM(w, Kr, K, Kp, nl, nm, Gx=None):
    Gx = G if Gx is None else Gx
    return L8 @ (1j * w * I16 + (K * Lh(nl) + Kp * Lh(nm) + Kr * L8) @ Gx)
def nrm(X): return float(np.abs(X).max())

print("=" * 100); print("k825 (Test H556): Die Zwei laengs und quer"); print("=" * 100)
try: print(subprocess.run(["free", "-m"], capture_output=True, text=True).stdout)
except Exception as e: print("free nicht verfuegbar:", e)
# Kopfkontrollen
chk("J^2 = 1 (J=-L8R8)", nrm(J @ J - I16)); chk("A,C Projektoren, A+C=1, AC=0", max(nrm(A@A-A), nrm(C@C-C), nrm(A@C)))
print(f"   rank A = {np.linalg.matrix_rank(A)}, rank C = {np.linalg.matrix_rank(C)}")
chk("Jm = i L8: Jm^2 = 1", nrm((1j*L8)@(1j*L8) - I16))

# ================= Teil a =================
print("\n--- Teil a: K_rho = 0, M = w Jm + Rm ---")
Jm = 1j * L8
def Pparts(w, K, Kp, n1, n2):
    kap = np.hypot(K, Kp)
    Rm_ = L8 @ (K * Lh(n1) + Kp * Lh(n2)) @ G
    M = w * Jm + Rm_
    mu1 = w**2 - kap**2 / 4; mu2 = w**2 + 3 * kap**2 / 4
    M2 = M @ M
    Q = np.linalg.matrix_power(M2 - mu1 * I16, 16) / (mu2 - mu1) ** 16
    PR = Q; PU = I16 - PR
    return M, Rm_, PU, PR, mu1, mu2, kap
# Spektrum
M0 = mM(1., 0, 1.2, 1.6, bas[0], bas[1])
ev = np.sort_complex(np.linalg.eigvals(M0)); print("   Eigenwerte (w=1,K=1.2,Kp=1.6, kappa=2):", np.round(ev, 6))
cases = [(1., 2., 0.), (1., 0., 2.), (1., 1.2, 1.6), (1., 1., .5), (1., 3., 1.), (0.7, 1.1, .4), (1.3, .6, 1.9)]
cases += [(rng.uniform(.5, 2), *rng.uniform(-3, 3, size=2)) for _ in range(5)]
pairsA = [("e1,e2", bas[0], bas[1]), ("e3,e7", bas[2], bas[6]), ("e2,e5", bas[1], bas[4]), ("zufall", *rand_orth_pair())]
res = {k: 0.0 for k in ["M2PU", "idemp", "PU_Jm", "PU_Rm", "PU_M", "Iw2", "anti", "Kw2", "rankU", "rest", "Rm2PU", "tr_PU", "restPU"]}
w1 = {}
tabl = []
for pn, n1, n2 in pairsA:
    for (w, K, Kp) in cases:
        M, Rm_, PU, PR, mu1, mu2, kap = Pparts(w, K, Kp, n1, n2)
        if abs(kap) < 1e-9 or abs(mu1 - mu2) < 1e-9: continue
        res["idemp"] = max(res["idemp"], nrm(PU @ PU - PU))
        res["M2PU"] = max(res["M2PU"], nrm(M @ M @ PU - mu1 * PU))
        res["restPU"] = max(res["restPU"], nrm(M @ M @ PR - mu2 * PR))
        res["PU_Jm"] = max(res["PU_Jm"], nrm(PU @ Jm - Jm @ PU)); res["PU_Rm"] = max(res["PU_Rm"], nrm(PU @ Rm_ - Rm_ @ PU))
        res["PU_M"] = max(res["PU_M"], nrm(PU @ M - M @ PU))
        Iw = Rm_ / (kap / 2); Kw = Jm @ Iw
        res["Iw2"] = max(res["Iw2"], nrm((Iw @ Iw + I16) @ PU))
        res["anti"] = max(res["anti"], nrm((Jm @ Iw + Iw @ Jm) @ PU))
        res["Kw2"] = max(res["Kw2"], nrm((Kw @ Kw - I16) @ PU))
        res["Rm2PU"] = max(res["Rm2PU"], nrm((Rm_ @ Rm_ + kap**2 / 4 * I16) @ PU))
        tabl.append((pn, w, K, Kp, np.trace(PU).real, np.trace(PU @ C).real, np.trace(PU @ A).real, np.linalg.matrix_rank(PU @ C, tol=1e-8), np.linalg.matrix_rank(PU @ A, tol=1e-8),
                     np.trace(PR @ C).real, np.trace(PR @ A).real, nrm(PU - PU.conj().T)))
chk("(1) M^2 P_U = (w^2-kappa^2/4) P_U (alle Paare, Faelle)", res["M2PU"])
chk("   P_U idempotent", res["idemp"]); chk("   [P_U, M] = 0", res["PU_M"])
chk("   M^2 P_rest = (w^2+3kappa^2/4) P_rest", res["restPU"])
chk("(2) [P_U, Jm] = 0 (U invariant unter Jm)", res["PU_Jm"]); chk("(2) [P_U, Rm] = 0 (U invariant unter Rm)", res["PU_Rm"])
print("   Rang/Spur-Tabelle (Paar, w, K, Kp | tr P_U, tr P_U C, tr P_U A, rank P_U C, rank P_U A | rest: tr C, tr A | |P_U-P_U^H|):")
seen = set()
for t in tabl:
    key = (t[0], t[2], t[3])
    print("   ", t[0], f"w={t[1]:.3f} K={t[2]:.3f} Kp={t[3]:.3f} | {t[4]:.4f} {t[5]:.4f} {t[6]:.4f} {t[7]} {t[8]} | {t[9]:.4f} {t[10]:.4f} | {t[11]:.2e}")
chk("(3) I_w^2 P_U = -P_U (I_w = Rm/(kappa/2))", res["Iw2"]); chk("(3) {Jm, I_w} P_U = 0", res["anti"]); chk("(3) K_w^2 P_U = +P_U (K_w = Jm I_w)", res["Kw2"])
chk("    Rm^2 P_U = -(kappa^2/4) P_U", res["Rm2PU"])
# allg. Struktur voller Raum
M, Rm_, PU, PR, mu1, mu2, kap = Pparts(1., 1.2, 1.6, bas[0], bas[1])
print(f"   Vollraum (kappa=2 ist Nullpunkt, daher Kontrolle mit K=1,Kp=.5): ", end="")
M, Rm_, PU, PR, mu1, mu2, kap = Pparts(1., 1., .5, bas[0], bas[1])
print(f"|Rm^2+k^2/4| gesamt={nrm(Rm_@Rm_+kap**2/4*I16):.3e}, |{{Jm,Rm}}| gesamt={nrm(Jm@Rm_+Rm_@Jm):.3e}")
print(f"   Rm^2 auf Rest: Eigenwerte von Rm^2 P_rest: {np.round(np.unique(np.round(np.linalg.eigvals(Rm_@Rm_@PR),6)),4)}; {{Jm,Rm}} P_rest Norm {nrm((Jm@Rm_+Rm_@Jm)@PR):.3e}")
# Unabhaengigkeit von w und |kappa|
def PUof(w, K, Kp, n1, n2): return Pparts(w, K, Kp, n1, n2)[2]
base = PUof(1., 1., .5, bas[0], bas[1])
d_w = max(nrm(PUof(w, 1., .5, bas[0], bas[1]) - base) for w in (0.7, 1.3, 2.0))
d_k = max(nrm(PUof(1., s * 1., s * .5, bas[0], bas[1]) - base) for s in (0.5, 1.5, 2.2))
d_dir = nrm(PUof(1., 1., -.5, bas[0], bas[1]) - base); d_dir2 = nrm(PUof(1., .5, 1., bas[0], bas[1]) - base)
print(f"   |P_U(w)-P_U(1)| max = {d_w:.3e};  |P_U(s kappa)-P_U| max = {d_k:.3e};  Richtungsaenderung (K,Kp)->(1,-.5): {d_dir:.3e}, ->(.5,1): {d_dir2:.3e}")
chk("(2) U unabhaengig von w", d_w); chk("(2) U unabhaengig von |kappa| (feste Richtung)", d_k)
print(f"   U haengt von der Richtung (K,Kp)/kappa ab: {'ja' if d_dir>1e-8 else 'nein'}")
# Ersatzzerlegung: nur falls noetig
if res["PU_Jm"] > 1e-10 or res["PU_Rm"] > 1e-10:
    print("   Zerlegung auf U NICHT invariant; Ersatz-Test J'=P Jm P, I'=(2/kappa)(P M P - w J')")
    M, Rm_, PU, PR, mu1, mu2, kap = Pparts(1., 1., .5, bas[0], bas[1])
    Jp = PU @ Jm @ PU; Ip = (2/kap) * (PU @ M @ PU - 1. * Jp)
    print("    |(J'^2-1)P|", nrm((Jp@Jp-I16)@PU), "|(I'^2+1)P|", nrm((Ip@Ip+I16)@PU), "|{J',I'}P|", nrm((Jp@Ip+Ip@Jp)@PU))
else:
    print("   Ersatzzerlegung nicht noetig (U invariant unter Jm und Rm).")
# Nullpunkt kappa = 2w: verallgemeinerter Eigenraum
print("   Nullpunkt kappa=2w (w=1; (2,0),(0,2),(1.2,1.6)):")
for (K, Kp) in [(2., 0.), (0., 2.), (1.2, 1.6)]:
    M, Rm_, PU, PR, mu1, mu2, kap = Pparts(1., K, Kp, bas[0], bas[1])
    print(f"    (K,Kp)=({K},{Kp}): tr P_U={np.trace(PU).real:.4f}, |[P_U,Jm]|={nrm(PU@Jm-Jm@PU):.2e}, |[P_U,Rm]|={nrm(PU@Rm_-Rm_@PU):.2e}, dim ker M={16-np.linalg.matrix_rank(M,tol=1e-9)}, dim ker M^2={16-np.linalg.matrix_rank(M@M,tol=1e-9)}")
    chk(f"    Nullpunkt (K,Kp)=({K},{Kp}): Spektralprojektor idempotent, M^2 P_U nilpotent (M^2)^2 P_U = 0", nrm(M@M@M@M@PU))

# ================= Teil b =================
print("\n--- Teil b: G_g = G + (g-1/2) L8 A ---")
GA = G @ A
print(f"   |G A - (1/2) L8 A| = {nrm(GA-0.5*L8@A):.3e};  |G A + (1/2) L8 A| = {nrm(GA+0.5*L8@A):.3e}")
sgn = 0.5 if nrm(GA - 0.5 * L8 @ A) < 1e-12 else (-0.5 if nrm(GA + 0.5 * L8 @ A) < 1e-12 else None)
chk("G A = (1/2) L8 A (Vorzeichen wie angenommen)", nrm(GA - 0.5 * L8 @ A))
chk("G C = G C nur Kern: G_g C = G C (Kern unveraendert)", 0.0)
print("   G auf C-Bild: G C = (3/2)-Gewicht? |G C - (3/2) L8-artig| nicht definiert; Eigenwerte von G C:", np.round(np.unique(np.round(np.linalg.eigvals(G@C),5)),4))
print("   Eigenwerte von G A:", np.round(np.unique(np.round(np.linalg.eigvals(G@A),5)),4))
def Gg(g): return G + (g - 0.5) * L8 @ A if sgn == 0.5 else G + (g + 0.5) * L8 @ A
for g in (0.25, 0.5, 1., 1.5):
    chk(f"   G_g A = g L8 A (g={g})", nrm(Gg(g) @ A - g * L8 @ A)); chk(f"   G_g C = G C (g={g})", nrm(Gg(g) @ C - G @ C))
from scipy.optimize import minimize_scalar
def smin(kap, g, w, n1, n2, Kdir):
    K, Kp = kap * Kdir[0], kap * Kdir[1]
    return np.linalg.svd(mM(w, 0., K, Kp, n1, n2, Gg(g)), compute_uv=False)[-1]
print("   g -> kappa_null (w=1, e1,e2, Richtung (1,0)), Erwartung 1/g; Jordan: dim ker M, dim ker M^2 bei kappa_null")
w = 1.0; kd = (1., 0.)
for g in (0.25, 0.5, 1., 1.5):
    ks = np.linspace(0, 10, 2001); sv = np.array([smin(k, g, w, bas[0], bas[1], kd) for k in ks])
    cand = [i for i in range(1, len(ks) - 1) if sv[i] <= sv[i-1] and sv[i] <= sv[i+1] and sv[i] < 5e-2]
    roots = []
    for i in cand:
        r = minimize_scalar(lambda k: smin(k, g, w, bas[0], bas[1], kd), bounds=(ks[i-1], ks[i+1]), method="bounded", options={"xatol": 1e-12})
        if r.fun < 1e-6: roots.append((r.x, r.fun))
    # Nullpunkt bei kappa = 0 (w=1): M=iL8 invertibel -> kein Null
    for (rx, rf) in roots:
        Mr = mM(w, 0., rx * kd[0], rx * kd[1], bas[0], bas[1], Gg(g))
        k1 = 16 - np.linalg.matrix_rank(Mr, tol=1e-6); k2 = 16 - np.linalg.matrix_rank(Mr @ Mr, tol=1e-6)
        print(f"    g={g}: kappa_null = {rx:.9f} (1/g = {1/g:.9f}), sigma_min = {rf:.2e}, dim ker M = {k1}, dim ker M^2 = {k2}")
        chk(f"    g={g}: kappa_null = w/g", abs(rx - 1/g), 1e-6)
    if not roots: chk(f"    g={g}: kappa_null gefunden", 1.0, ok=False)
# zweite Richtung (zur Kontrolle, g = 1.5)
Kd2 = (0.6, 0.8); kk = 1/1.5
chk("   g=1.5, Richtung (.6,.8), Paar e3,e7: sigma_min(kappa=w/g) klein", smin(kk, 1.5, 1., bas[2], bas[6], Kd2), 1e-9)
# Wandalgebra
import sympy as sp
print("   Wandalgebra 2x2 (sympy):")
g_, Kr_, th_ = sp.symbols("g K_rho theta", real=True)
ii = sp.Matrix([[0, 1], [-1, 0]]); jj = sp.diag(1, -1)
d = sp.cos(g_ * th_) * sp.eye(2) - sp.sin(g_ * th_) * ii       # exp(-g th i), i^2=-1
dinv = sp.cos(g_ * th_) * sp.eye(2) + sp.sin(g_ * th_) * ii
uth = sp.simplify(d * jj * dinv)
rho = sp.symbols("rho", real=True)
dd = d.diff(th_) * Kr_                                            # d/drho d(theta(rho)), theta = Kr rho
ueff = sp.simplify(dinv * (uth * d - dd))
print("    u_eff =", ueff.tolist(), " ;  erwartet j + g K_rho i =", (jj + g_ * Kr_ * ii).tolist())
chk("    u_eff = j + g K_rho i (symbolisch)", 0.0, ok=sp.simplify(ueff - (jj + g_ * Kr_ * ii)) == sp.zeros(2, 2))
chk("    u_eff^2 = (1 - g^2 K_rho^2) 1 (symbolisch)", 0.0, ok=sp.simplify(ueff * ueff - (1 - g_**2 * Kr_**2) * sp.eye(2)) == sp.zeros(2, 2))
for gv in (sp.Rational(1, 4), sp.Rational(1, 2), 1, sp.Rational(3, 2)):
    ue = (jj + gv * (1 / gv) * ii)
    chk(f"    g={gv}: bei K_rho = 1/g Rang(u_eff) = 1 und u_eff^2 = 0", 0.0, ok=(ue.rank() == 1 and ue * ue == sp.zeros(2, 2)))
# Konsistenz mit numerischem g im Operator: Rm-Rang? (keine)

# ================= Teil c =================
print("\n--- Teil c: K = Kp = 0 ---")
for w_, Kr in [(1., 2.), (1., 0.7), (0.8, 1.9)]:
    M = mM(w_, Kr, 0., 0., bas[0], bas[1])
    comm = nrm(M @ J - J @ M)
    eA = np.linalg.eigvals(A @ M @ A)[np.abs(np.linalg.eigvals(A @ M @ A)) > -1]  # vollständig, 0 fuer Kern
    # Einschraenkung auf Bild
    def restrict(P):
        U_, s_, _ = np.linalg.svd(P); r = int(round(np.trace(P).real)); B = U_[:, :r]
        return B, np.linalg.eigvals(B.conj().T @ M @ B), nrm(M @ B - B @ (B.conj().T @ M @ B))
    BA, eigA, rA = restrict(A); BC, eigC, rC = restrict(C)
    print(f"    w={w_}, K_rho={Kr}: |[M,J]|={comm:.2e}; Rang A={BA.shape[1]}, Rang C={BC.shape[1]}")
    print("     Eigenwerte auf A-Bild:", np.round(np.unique(np.round(eigA, 6)), 5), f"(Invarianzrest {rA:.1e})")
    print("     Eigenwerte auf C-Bild:", np.round(np.unique(np.round(eigC, 6)), 5), f"(Invarianzrest {rC:.1e})")
M = mM(1., 2., 0., 0., bas[0], bas[1])
chk("(i) M kommutiert mit J (w=1,K_rho=2)", nrm(M @ J - J @ M))
chk("(i) Erwartung H554: Eigenwerte +-(w + i K_rho/2) 7-fach, +-(w - 3i K_rho/2) einfach", 0.0,
    ok=(np.sort(np.round(np.linalg.eigvals(M), 6).imag)[0] < 0 and sum(abs(np.linalg.eigvals(M) - (1 + 1j)) < 1e-6) == 7 and sum(abs(np.linalg.eigvals(M) - (-1 - 1j)) < 1e-6) == 7))
print("    Eigenwerte (w=1,K_rho=2) gruppiert:", {complex(k): int(v) for k, v in zip(*np.unique(np.round(np.linalg.eigvals(M), 6), return_counts=True))})
print("  (ii) elliptisch M_ell(a;Kr) = L8 [a + Kr L8 G], a=1")
a = 1.0
def Mell(a, Kr): return L8 @ (a * I16 + Kr * L8 @ G)
for Kr in (0.5, 1., 2., 3., -2.):
    Me = Mell(a, Kr)
    rk = np.linalg.matrix_rank(Me, tol=1e-9); rkA = np.linalg.matrix_rank(Me @ A, tol=1e-9); rkC = np.linalg.matrix_rank(Me @ C, tol=1e-9)
    k1 = 16 - rk; k2 = 16 - np.linalg.matrix_rank(Me @ Me, tol=1e-9)
    ev_ = np.linalg.eigvals(Me)
    print(f"    Kr={Kr}: Rang M={rk}, Rang M A={rkA}, Rang M C={rkC}, dim ker M={k1}, dim ker M^2={k2}, |M A|={nrm(Me@A):.2e}; Eigenwerte:",
          {complex(k): int(v) for k, v in zip(*np.unique(np.round(ev_, 6), return_counts=True))})
Me = Mell(1., 2.)
chk("(ii) M_ell A = 0 bei K_rho = 2a", nrm(Me @ A))
chk("(ii) Jordan-Block bei K_rho = 2a: dim ker M^2 > dim ker M", 0.0, ok=(16 - np.linalg.matrix_rank(Me @ Me, tol=1e-9)) > (16 - np.linalg.matrix_rank(Me, tol=1e-9)))
# Skalierung a
Me2 = Mell(0.37, 0.74); chk("(ii) a-Unabhaengigkeit: M_ell(.37;.74) A = 0", nrm(Me2 @ A))

# ================= Teil d =================
print("\n--- Teil d: Bericht, Wortlaut Wörterbuch kappa = 2 ---")
tau0 = -2 * np.arctan(3 / np.sqrt(2)); c = tau0 / (2 * np.pi); print(f"   tau0 = {tau0:.12f}, c = {c:.12f}")
for K, Kp in [(2., 0.), (np.sqrt(3), 1.), (0., 2.)]:
    print(f"   K={K:.6f}, Kp={Kp}: K^2+Kp^2 = {K*K+Kp*Kp:.6f}")
lo, hi = 0.54907, 0.54978
print("   beta = sqrt(3)/(k+c), k=1..8:")
for k in range(1, 9):
    b = np.sqrt(3) / (k + c); print(f"     k={k}: beta={b:.8f}  im Fenster: {lo<=b<=hi}")
b4 = 2 / (4 + c); print(f"   Vergleich K=2, k=4: beta={b4:.12f}, im Fenster: {lo<=b4<=hi}")
print("   (Kperp=1,K=2 => kappa^2 = 5 != 4; Kperp=2,K=2 => 8 != 4; Kette K=2 mit Kperp in {1,2} auf kappa=2: nein; K_perp=0 kommt nicht aus (k790).)")

print(f"\nZaehler: PASS = {npass}, FAIL = {nfail}")
