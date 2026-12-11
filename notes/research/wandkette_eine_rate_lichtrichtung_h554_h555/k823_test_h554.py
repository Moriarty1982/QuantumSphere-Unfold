"""k823 (Test H554): Bindet die Feldgleichung D_theta die Ring-/Meridianrate an die Tiefenrate ("eine Rate")?
Vorab: Vorab_H554_Eine_Rate_aus_der_Feldgleichung.md (Kriterien fest). Sedenionen-Kopf aus k814 (kopiert, nicht importiert).
Aufruf aus diesem Ordner: python3 k823_test_h554.py > k823_out.txt
"""
import subprocess, signal, itertools, time
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize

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
rng = np.random.default_rng(823)
def nvec(i):
    v = np.zeros(8); v[i] = 1.0; return v
def rand_orth_pair():
    v = np.zeros((2, 8)); v[:, 1:] = rng.normal(size=(2, 7))
    a = v[0] / np.linalg.norm(v[0]); b = v[1] - (v[1] @ a) * a; b /= np.linalg.norm(b); return a, b

npass = nfail = 0
def chk(name, val, tol=1e-12, ok=None):
    global npass, nfail
    good = (val < tol) if ok is None else ok
    if good: npass += 1
    else: nfail += 1
    print(f"{'PASS' if good else 'FAIL'}  {name}: {val if not isinstance(val, float) else format(val, '.3e')}")

print("=" * 100); print("k823 (Test H554): D_theta, Raten K_rho, K, K_perp"); print("=" * 100)
try: print(subprocess.run(["free", "-m"], capture_output=True, text=True).stdout)
except Exception as e: print("free nicht verfuegbar:", e)

# ================= Teil 0 =================
print("--- Teil 0: Kontrollen (Schranke 1e-12) ---")
ths = (0.3, 1.7, 4.0)
chk("S(th) L8 S(th)^T = L8", max(np.abs(S(t) @ L8 @ S(t).T - L8).max() for t in ths))
bas = [nvec(i) for i in range(1, 8)]
chk("S L(n) S^T = L(u_th(n)), 7 Basisrichtungen x 3 th", max(np.abs(S(t) @ Lm(np.concatenate([n, 0*n])) @ S(t).T - Gam(t, n)).max() for t in ths for n in bas))
rp = [rand_orth_pair() for _ in range(10)]
chk("S L(n) S^T = L(u_th(n)), 10 Zufallspaare (beide Vektoren)", max(np.abs(S(t) @ Lm(np.concatenate([n, 0*n])) @ S(t).T - Gam(t, n)).max() for t in ths for p in rp for n in p))
chk("S^T L(u_th(n)) S = L(n) (Rueckdrehung), 7 Basisrichtungen", max(np.abs(S(t).T @ Gam(t, n) @ S(t) - Gam(0, n)).max() for t in ths for n in bas))
def cliff(vs):
    r = 0
    for i, a in enumerate(vs):
        r = max(r, np.abs(a @ a + I16).max())
        for b in vs[i+1:]: r = max(r, np.abs(a @ b + b @ a).max())
    return r
chk("Clifford L(n_l),L(n_m),L8 paarweise antikomm., Quadrat -1, alle 42 geordneten Basispaare (l!=m)",
    max(cliff([Gam(0, bas[i]), Gam(0, bas[j]), L8]) for i in range(7) for j in range(7) if i != j))
chk("Clifford fuer 10 zufaellige orthonormale Paare", max(cliff([Gam(0, a), Gam(0, b), L8]) for a, b in rp))
chk("Clifford auch mit L(u_th(n)) statt L(n), th=0.3,1.7 (Paare e1,e2 und Zufall)", max(cliff([Gam(t, a), Gam(t, b), L8]) for t in (0.3, 1.7) for a, b in [(bas[0], bas[1])] + rp[:3]))
# Produktregel: d/dth S = G S
h = 1e-6
chk("d/dth S(th) = G S(th) (zentrale Differenz, Schranke 1e-8)", max(np.abs((S(t + h) - S(t - h)) / (2 * h) - G @ S(t)).max() for t in ths), 1e-8)
# S^T d_a (S phi) = d_a phi + K_a G phi: ueber S^T (S(th+K dx) - ...) ; Pruefung am Operator: S(-th) d/dx S(th(x)) = K G
chk("S^T d_a S = K_a G, K_a=1.3 (Differenz in x)", max(np.abs(S(1.3 * x).T @ (S(1.3 * (x + h)) - S(1.3 * (x - h))) / (2 * h) - 1.3 * G).max() for x in (0.2, 1.1)), 1e-8)
# Gesamtform V1: S^T D_th S phi = [d0 + L(nl)dl + L(nm)dm + L8 d8 + (K L(nl)+Kp L(nm)+Kr L8) G] phi
# Test: Operatorsymbol auf Ebene Wellen phi = v exp(i(p0 x0+pl l+pm m+p8 x8)), th = Kr x8 + K l + Kp m
def D_theta_symbol(x, ps, Ks, nl, nm):
    """Symbol von D_th auf f = S(th(x)) v e^{i p x}: ((i p0) + sum Gam(th,n) (d_a S v)+...) numerisch durch zentrale Differenz bestimmt, geteilt durch e^{ipx}"""
    def f(xx):
        th = Ks[0] * xx[3] + Ks[1] * xx[1] + Ks[2] * xx[2]
        return S(th)
    return f
def D_apply(v, x, ps, Ks, nl, nm):
    # f(x) = S(th(x)) v e^{i p.x}; x = (x0, l, m, x8); gibt D_th f(x) / e^{i p.x}
    def th_of(xx): return Ks[0] * xx[3] + Ks[1] * xx[1] + Ks[2] * xx[2]
    def f(xx): return S(th_of(xx)) @ v * np.exp(1j * (ps @ xx))
    ph = np.exp(1j * (ps @ x))
    df = []
    for a in range(4):
        e = np.zeros(4); e[a] = h
        df.append((f(x + e) - f(x - e)) / (2 * h))
    th = th_of(x)
    return (df[0] + Gam(th, nl) @ df[1] + Gam(th, nm) @ df[2] + L8 @ df[3]) / ph
def V1_symbol(v, ps, Ks, nl, nm):
    Kr, K, Kp = Ks[0], Ks[1], Ks[2]
    return 1j * ps[0] * v + Gam(0, nl) @ (1j * ps[1] * v + K * G @ v) + Gam(0, nm) @ (1j * ps[2] * v + Kp * G @ v) + L8 @ (1j * ps[3] * v + Kr * G @ v)
vtest = rng.normal(size=16)
errV1 = 0; errV1_rot = 0
for trial in range(5):
    a, b = rp[trial]; ps = rng.normal(size=4); Ks = rng.normal(size=3); x = rng.normal(size=4)
    th = Ks[0] * x[3] + Ks[1] * x[1] + Ks[2] * x[2]
    lhs = S(th).T @ D_apply(vtest, x, ps, Ks, a, b)
    errV1 = max(errV1, np.abs(lhs - V1_symbol(vtest, ps, Ks, a, b)).max())
chk("Produktregel V1: S^T D_th S phi = [d0+L(nl)dl+L(nm)dm+L8 d8+(K L(nl)+Kp L(nm)+Kr L8)G] phi (numerisch, 5 Zufallsfaelle, Schranke 1e-7)", errV1, 1e-7)
print("   Hinweis: D_theta wirkt in V1 ueber S^T L(u_th(n)) S = L(n) und S^T L8 S = L8; beides in Teil 0 oben PASS, daher entspricht V1 der tatsaechlichen Konjugation.")

# Variante V1 / V2
def Tmat(var, Kr, K, Kp, nl, nm):
    gl, gm = Gam(0, nl), Gam(0, nm)
    if var == 1: return K * gl @ G + Kp * gm @ G + Kr * L8 @ G
    return K * 0.5 * (gl @ G + G @ gl) + Kp * 0.5 * (gm @ G + G @ gm) + Kr * 0.5 * (L8 @ G + G @ L8)
def Mmat(var, w, Kr, K, Kp, nl, nm, pl=0.0, pm=0.0):
    X = 1j * w * I16 + Tmat(var, Kr, K, Kp, nl, nm) + 1j * pl * Gam(0, nl) + 1j * pm * Gam(0, nm)
    return L8 @ X
# Vorzeichen: L8 d8 phi = -[...] phi => d8 phi = -L8^{-1}[...] = L8[...]
a, b = bas[0], bas[1]
for w, Kr, K, Kp in [(1., 2., 2., 2.), (0.7, 0.3, 1.1, 0.4)]:
    Mx = Mmat(1, w, Kr, K, Kp, a, b)
    # Gleichung: L8*(M phi) + (i w + K L G + Kp L G) phi + Kr L8 G phi = 0
    res = L8 @ Mx + 1j * w * I16 + K * Gam(0, a) @ G + Kp * Gam(0, b) @ G + Kr * L8 @ G
    chk(f"Vorzeichen: L8 M + [i w + K L(nl)G + Kp L(nm)G + Kr L8 G] = 0 (V1, w={w})", np.abs(res).max())
chk("L8^{-1} = -L8", np.abs(L8 @ (-L8) - I16).max())

# ================= Teil a =================
print("\n--- Teil a: Exponential-Mode M_exp = -L8^{-1}(i w + k_l L(u_l) + k_m L(u_m)), M^2 = w^2 - k_l^2 - k_m^2 ---")
ea = 0; cnt = 0
pairs_a = [(bas[i], bas[j]) for i in range(7) for j in range(7) if i != j] + rp
for (n1, n2) in pairs_a:
    for th in (0.0, 0.7, 2.2):
        for _ in range(3):
            w, kl, km = rng.normal(size=3) * 2
            Mx = -np.linalg.inv(L8) @ (1j * w * I16 + kl * Gam(th, n1) + km * Gam(th, n2))
            ea = max(ea, np.abs(Mx @ Mx - (w**2 - kl**2 - km**2) * I16).max()); cnt += 1
chk(f"M_exp^2 = (w^2-k_l^2-k_m^2) 1 ({cnt} Faelle: 42+10 Paare x 3 th x 3 Zufallswerte)", ea)
print("   Folgerung (nicht blind): Null-Bedingung w^2 = k_l^2 + k_m^2 (runder Kegel); unter K_a/2 <-> k_a/w: K_rho^2 = K^2 + K_perp^2 in dieser Lesart (Tiefe zaehlt als dritte Richtung nicht mit).")

# ================= Teil b =================
print("\n--- Teil b: M_V1, M_V2, Gitter {0,.5,1,1.5,2,2.5,3,4}^3, w=1 ---")
vals = [0, 0.5, 1, 1.5, 2, 2.5, 3, 4]
def analyse(M, tolr=1e-9):
    sv = np.linalg.svd(M, compute_uv=False)
    r1 = int(np.sum(sv > tolr))
    M2 = M @ M; r2 = int(np.sum(np.linalg.svd(M2, compute_uv=False) > tolr))
    Mn = np.linalg.matrix_power(M, 16); r16 = int(np.sum(np.linalg.svd(Mn, compute_uv=False) > tolr))
    return 16 - r1, 16 - r2, 16 - r16, sv[-1]     # dim ker M, dim ker M^2, gen. Eigenraum dim, kleinster SV
pairsb = [("e1,e2", bas[0], bas[1]), ("e3,e7", bas[2], bas[6]), ("e2,e5", bas[1], bas[4]), ("zufall", rp[0][0], rp[0][1])]
ort = {}   # (var, pair) -> (Nullpunkte, Jordanpunkte)
for var in (1, 2):
    for pn, n1, n2 in pairsb:
        Z = []; Jd = []
        for Kr, K, Kp in itertools.product(vals, repeat=3):
            M = Mmat(var, 1.0, Kr, K, Kp, n1, n2)
            k1, k2, kg, s16 = analyse(M)
            if k1 > 0 or kg > 0 or s16 < 1e-9:
                Z.append((Kr, K, Kp, k1, k2, kg))
                if k2 > k1: Jd.append((Kr, K, Kp, k1, k2, kg))
        ort[(var, pn)] = (Z, Jd)
        print(f"  V{var} Paar {pn}: Gitterpunkte mit Eigenwert 0 (ker M oder gen. Eigenraum > 0): {len(Z)}; davon Jordan-Block (dim ker M^2 > dim ker M): {len(Jd)}")
        if Z: print(f"      Nullpunkte (Kr,K,Kp,dim ker M,dim ker M^2,dim gen): {Z}")
        if Jd: print(f"      Jordanpunkte: {Jd}")
for var in (1, 2):
    same = all(ort[(var, pn)] == ort[(var, pairsb[0][0])] for pn, _, _ in pairsb)
    chk(f"V{var}: Ort (Nullpunkte und Jordanpunkte auf dem Gitter) unabhaengig vom Richtungspaar (4 Paare)", 0.0, ok=same)
chk("Gitter: ueberhaupt ein Punkt mit Eigenwert 0 (Information, FAIL = keiner)", 0.0, ok=any(ort[k][0] for k in ort))

# Kommutation mit J
print("\n  Verträglichkeit mit den Projektoren A, C (Kommutator [M, J], Stichproben):")
for var in (1, 2):
    cm = max(np.abs(Mmat(var, 1.0, *r, bas[0], bas[1]) @ J - J @ Mmat(var, 1.0, *r, bas[0], bas[1])).max() for r in [(2, 2, 2), (0, 2, 0), (1, 0.5, 1.5), (0, 0, 0), (2, 0, 0)])
    print(f"   V{var}: max |[M, J]| = {cm:.3e} -> M {'kommutiert' if cm < 1e-12 else 'kommutiert NICHT'} mit J (keine Blocktrennung Kern/Richtungen)")
cm_L8J = np.abs(L8 @ J - J @ L8).max(); cm_G = np.abs(G @ J - J @ G).max()
print(f"   Einzelteile: |[L8,J]| = {cm_L8J:.1e}, |[G,J]| = {cm_G:.1e}, |[L(e1),J]| = {np.abs(Gam(0,bas[0]) @ J - J @ Gam(0,bas[0])).max():.1e}")
print(f"   Rang A = {np.linalg.matrix_rank(A)}, Rang C = {np.linalg.matrix_rank(C)}")
for var in (1, 2):
    M = Mmat(var, 1.0, 2, 2, 2, bas[0], bas[1])
    off = np.abs(A @ M @ C).max(), np.abs(C @ M @ A).max()
    print(f"   V{var} (2,2,2): |A M C| = {off[0]:.3e}, |C M A| = {off[1]:.3e}")

# ---------- sympy ----------
print("\n--- Symbolisch (sympy, exakte rationale 16x16-Matrizen, Paar (e1,e2)) ---")
import sympy as sp
class TO(Exception): pass
def _h(s, f): raise TO()
signal.signal(signal.SIGALRM, _h)
Rat = lambda A_: sp.Matrix(16, 16, lambda i, j: sp.nsimplify(float(A_[i, j]), rational=True))
w_, Kr_, K_, Kp_, lam, pl_, pm_ = sp.symbols('w Kr K Kp lam pl pm')
g_, l8_, a_, b_ = Rat(G), Rat(L8), Rat(Gam(0, bas[0])), Rat(Gam(0, bas[1]))
I_ = sp.eye(16)
chk("sympy-Matrizen exakt gleich den numerischen (G, L8)", float(max(abs(np.array(g_.tolist(), dtype=float) - G).max(), abs(np.array(l8_.tolist(), dtype=float) - L8).max())))
def Msym(var, p=False):
    if var == 1: T = K_ * a_ * g_ + Kp_ * b_ * g_ + Kr_ * l8_ * g_
    else: T = K_ * (a_ * g_ + g_ * a_) / 2 + Kp_ * (b_ * g_ + g_ * b_) / 2 + Kr_ * (l8_ * g_ + g_ * l8_) / 2
    X = sp.I * w_ * I_ + T
    if p: X = X + sp.I * pl_ * a_ + sp.I * pm_ * b_
    return l8_ * X
sym = {}
for var in (1, 2):
    M = Msym(var)
    dd = sp.factor(M.det(method='berkowitz'))
    sym[var] = (None, dd)
    print(f"  V{var}: det M = {dd}")
    sc = sp.simplify(dd.subs({w_: 2 * w_, Kr_: 2 * Kr_, K_: 2 * K_, Kp_: 2 * Kp_}) / dd)
    print(f"  V{var}: det(2*raten, 2*w)/det = {sc}  (2^16 => homogen in (w, Kr, K, Kp): Ort skaliert mit w)")
    chk(f"V{var}: det M homogen vom Grad 16 in (w,Kr,K,Kp)", 0.0, ok=(sc == 2**16))
    # charakteristisches Polynom: voll (90 s), sonst Spezialfaelle
    try:
        signal.alarm(90)
        t0 = time.time()
        cp = sp.factor(M.charpoly(lam).as_expr(), extension=sp.I)
        signal.alarm(0)
        sym[var] = (cp, None)
        print(f"  V{var}: charakteristisches Polynom voll (faktorisiert, {time.time()-t0:.1f}s):\n     {cp}")
    except TO:
        signal.alarm(0); print(f"  V{var}: volles charpoly in 5 Symbolen: Zeitueberschreitung (90 s) -> Spezialfaelle")
        for lab, sub in [("K=Kp=0", {K_: 0, Kp_: 0}), ("Kp=0", {Kp_: 0}), ("Kr=2w", {Kr_: 2 * w_}), ("Kr=0", {Kr_: 0}), ("w=1,Kr=2,K=Kp (fest)", {w_: 1, Kr_: 2})]:
            try:
                signal.alarm(120); t0 = time.time()
                cps = sp.factor(M.subs(sub).charpoly(lam).as_expr(), extension=sp.I); signal.alarm(0)
                print(f"     V{var} charpoly[{lab}] ({time.time()-t0:.1f}s): {cps}")
            except TO:
                signal.alarm(0); print(f"     V{var} charpoly[{lab}]: Zeitueberschreitung (120 s)")
# Nullstellen reeller Raten
print("\n  Reelle Nullstellen von det M (w reell, Raten reell):")
for var in (1, 2):
    if var not in sym: continue
    dd = sym[var][1]
    for fac, mult in sp.factor_list(dd)[1]:
        re_, im_ = sp.re(sp.expand(fac)), sp.im(sp.expand(fac))
        re_ = sp.expand(re_.subs({s: s for s in ()})); 
        print(f"   V{var} Faktor (Vielfachheit {mult}): {fac}")
    # Real-/Imaginaerteil unter reellen Symbolen
    wr, Krr, Kr2, Kpr = sp.symbols('wr Krr Kr2 Kpr', real=True)
    sub = {w_: wr, Kr_: Krr, K_: Kr2, Kp_: Kpr}
    for fac, mult in sp.factor_list(dd)[1]:
        f = sp.expand(fac.subs(sub)); R_, I_im = sp.simplify(sp.re(f)), sp.simplify(sp.im(f))
        print(f"      Re = {sp.factor(R_)} ; Im = {sp.factor(I_im)}")
        sol = sp.solve([R_, I_im], [Krr], dict=True)
        print(f"      Losung Re=Im=0 (nach Kr aufgeloest; w=1 reell): {[s_ for s_ in sp.solve([R_.subs(wr,1), I_im.subs(wr,1)], [Krr, Kr2, Kpr], dict=True)]}")

# Spezialfaelle
print("\n--- Spezialfall-Bericht ---")
print("  Ort fuer K = Kperp = 0: aus der Faktorisierung (nur Kr bleibt):")
for var in (1, 2):
    if var in sym:
        d0 = sp.factor(sym[var][1].subs({K_: 0, Kp_: 0}))
        print(f"   V{var}: det M(K=Kp=0) = {d0}; reelle Nullstellen Kr (w=1): {sp.solve(sp.Poly(sp.expand(d0.subs(w_,1)), Kr_).as_expr(), Kr_, domain=sp.S.Reals) if True else ''}")
# numerisch: min SV als Funktion von Kr bei K=Kp=0
for var in (1, 2):
    krs = np.arange(-6, 6.0001, 0.01)
    s = [np.linalg.svd(Mmat(var, 1.0, kr, 0, 0, bas[0], bas[1]), compute_uv=False)[-1] for kr in krs]
    print(f"   V{var} numerisch: min_Kr sigma_min(M(Kr,0,0)) = {min(s):.6f} bei Kr = {krs[int(np.argmin(s))]:.2f}; Eigenwert 0 bei K=Kp=0: {'JA' if min(s) < 1e-9 else 'NEIN'}; Kr=+-2w liegt nicht darauf: sigma_min(Kr=2) = {np.linalg.svd(Mmat(var,1.0,2,0,0,bas[0],bas[1]),compute_uv=False)[-1]:.4f}")
print("  Ort bei Kr = 2w in der (K, Kp)-Ebene (Raster 0..4 Schritt 0.05) und Nullstellensuche:")
ax = np.arange(0, 4.0001, 0.05)
for var in (1, 2):
    SV = np.array([[np.linalg.svd(Mmat(var, 1.0, 2.0, K, Kp, bas[0], bas[1]), compute_uv=False)[-1] for Kp in ax] for K in ax])
    i, j = np.unravel_index(np.argmin(SV), SV.shape)
    print(f"   V{var}: min sigma_min auf dem Raster = {SV.min():.6f} bei (K, Kp) = ({ax[i]:.2f}, {ax[j]:.2f}); Gitterpunkte mit sigma_min<1e-9: {int(np.sum(SV < 1e-9))}")
    best = np.inf
    for _ in range(30):
        x0 = rng.uniform(-4, 4, 2)
        r = minimize(lambda x: np.linalg.svd(Mmat(var, 1.0, 2.0, x[0], x[1], bas[0], bas[1]), compute_uv=False)[-1], x0, method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-13, maxiter=2000))
        best = min(best, r.fun)
    print(f"      Nullstellensuche (30 Starts, Nelder-Mead, K,Kp frei reell): kleinster sigma_min = {best:.6f} -> Eigenwert 0 bei Kr=2w: {'JA' if best < 1e-6 else 'NEIN'}")
    # Jordan-Test am Raster (nur falls Nullpunkte)
    nj = 0
    for ii, K in enumerate(ax):
        for jj, Kp in enumerate(ax):
            if SV[ii, jj] < 1e-9:
                k1, k2, kg, _ = analyse(Mmat(var, 1.0, 2.0, K, Kp, bas[0], bas[1])); nj += (k2 > k1)
    print(f"      Jordan-Block an Rasterpunkten mit Eigenwert 0: {nj}")
# Ort in der (K,Kp)-Ebene mit Kr = 0: Kreis K^2+Kp^2 = 4 w^2 (V1)
print("  Auswertung des V1-Ortes (Kr = 0, K^2+Kp^2 = 4w^2): numerische Pruefung (Winkel 0..2pi, 8 Punkte) mit Jordan-Test, Paare:")
for var in (1, 2):
    for pn, n1, n2 in pairsb:
        out = []
        for ph in np.linspace(0, 2 * np.pi, 8, endpoint=False):
            M = Mmat(var, 1.0, 0.0, 2 * np.cos(ph), 2 * np.sin(ph), n1, n2)
            k1, k2, kg, s16 = analyse(M); out.append((round(2*np.cos(ph),3), round(2*np.sin(ph),3), k1, k2, kg, f"{s16:.1e}"))
        print(f"   V{var} {pn}: (K,Kp,dim ker M,dim ker M^2,dim gen,sigma_min) = {out}")
# Kreis mit w: Skalierung
print("  Skalierung: Ort K^2+Kp^2 = 4 w^2 bei w = 0.5, 2 (V1, Kr=0, K=2w, Kp=0):")
for w in (0.5, 1.0, 2.0):
    k1, k2, kg, s16 = analyse(Mmat(1, w, 0.0, 2 * w, 0.0, bas[0], bas[1]))
    print(f"   w={w}: dim ker M = {k1}, dim ker M^2 = {k2}, dim gen = {kg}, sigma_min = {s16:.1e}")

# ================= Teil c =================
print("\n--- Teil c: ausgewaehlte Punkte (Kr,K,Kp), w = 1, Paar (e1,e2) ---")
for pt in [(2, 2, 2), (2, 2, 1), (2, 0, 0), (2, 2, 0)]:
    for var in (1, 2):
        M = Mmat(var, 1.0, *pt, bas[0], bas[1])
        ev = np.linalg.eigvals(M)
        k1, k2, kg, s16 = analyse(M)
        # eindeutige Eigenwerte mit Vielfachheit
        uniq = []
        for e in sorted(ev, key=lambda z: (round(z.real, 6), round(z.imag, 6))):
            for uu in uniq:
                if abs(uu[0] - e) < 1e-5: uu[1] += 1; break
            else: uniq.append([e, 1])
        print(f"  (Kr,K,Kp)={pt} V{var}: Eigenwerte (Wert x Vielfachheit) = " + "; ".join(f"{e.real:+.6f}{e.imag:+.6f}j x{m}" for e, m in uniq))
        print(f"      dim ker M = {k1}, dim ker M^2 = {k2}, sigma_min = {s16:.3e}, Jordan-Block zu 0: {'JA' if k2 > k1 else 'nein'}; Eigenwert 0: {'JA' if (k1 > 0 or kg > 0) else 'nein'}")

# ================= Teil d =================
print("\n--- Teil d (Bericht): phi ~ exp(i pl l + i pm m); M += L8 (i pl L(nl) + i pm L(nm)) ---")
for var in (1, 2):
    if var in sym:
        try:
            signal.alarm(150)
            Mp = Msym(var, p=True)
            ddp = sp.factor(Mp.det(method='berkowitz'))
            signal.alarm(0)
            print(f"  V{var}: det M(p) = {ddp}")
        except TO:
            signal.alarm(0); print(f"  V{var}: det mit p symbolisch Zeitueberschreitung")
ps_list = [(0, 0), (0.5, 0), (0, 0.5), (0.5, 0.5), (1, 0), (0, 1), (1, 1), (1, 0.5), (0.5, 1)]
for var in (1, 2):
    print(f"  V{var}: Stichproben p=(pl,pm), kleinstes sigma_min ueber die Raten (Nelder-Mead, 40 Starts, w=1, Raten reell frei) und Nullraten-Test:")
    for pl, pm in ps_list:
        f = lambda x: np.linalg.svd(Mmat(var, 1.0, x[0], x[1], x[2], bas[0], bas[1], pl, pm), compute_uv=False)[-1]
        best = (np.inf, None)
        for _ in range(40):
            r = minimize(f, rng.uniform(-4, 4, 3), method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-13, maxiter=3000))
            if r.fun < best[0]: best = (r.fun, r.x)
        s0 = f([0, 0, 0])
        print(f"   p=({pl},{pm}): min sigma_min = {best[0]:.3e} bei (Kr,K,Kp) = ({best[1][0]:+.4f},{best[1][1]:+.4f},{best[1][2]:+.4f}); Eigenwert 0: {'JA' if best[0] < 1e-6 else 'NEIN'}; sigma_min(0,0,0) = {s0:.3f}")
# Testpunkt auf dem Kreis
print("  Kontrolle V1 mit p: Kr=0, (K,Kp)=(2,0), w=1, jeweils sigma_min:")
for pl, pm in ps_list:
    print(f"   p=({pl},{pm}): sigma_min = {np.linalg.svd(Mmat(1,1.0,0,2,0,bas[0],bas[1],pl,pm),compute_uv=False)[-1]:.3e}")

# ================= Auswertung =================
print("\n" + "=" * 100); print("Auswertung gegen H554a, H554b, H554c (Wortlaut der Vorab-Notiz; kein Gesamturteil)"); print("=" * 100)
for var in (1, 2):
    Z, Jd = ort[(var, "e1,e2")]
    print(f"\nVariante V{var}:")
    print(f"  Nichtleerer Ort mit Jordan-Block zum Eigenwert 0 auf dem Gitter: {'ja' if Jd else 'nein'} ({len(Jd)} Gitterpunkte); Gitterpunkte mit Eigenwert 0 ueberhaupt: {len(Z)}")
    if var in sym:
        print(f"  Symbolisch det M = {sym[var][1]}")
print("""
(Bitte die Zeilen oben zu den Nullstellen lesen; die Kriterienauswertung unten ist aus den gedruckten Zahlen abgeleitet.)""")
for var in (1, 2):
    Z, Jd = ort[(var, "e1,e2")]
    z200 = [z for z in Z if z[:3] == (2, 0, 0)]
    kk0 = [z for z in Z if z[1] == 0 and z[2] == 0]
    a_ok = bool(Jd) and (bool(z200) or any(abs(z[0]) == 2 for z in kk0))
    kr2 = [z for z in Z if z[0] == 2]
    b_ok = any(z[0] == 2 and z[1] == z[0] for z in Z)
    pt222 = [z for z in Z if z[:3] in ((2, 2, 2), (2, 2, 1))]
    print(f"V{var}: H554a (Ort mit Jordan-Block nichtleer UND ((2,0,0) darauf ODER K_rho=+-2w bei K=Kp=0)): {'erfuellt' if a_ok else 'nicht erfuellt'}"
          f"  [Jordanpunkte Gitter: {len(Jd)}; (2,0,0) auf Null-Ort: {bool(z200)}; Null-Ort bei K=Kp=0: {kk0}]")
    print(f"V{var}: H554b (auf dem Ort bei Kr=2w liegen (2,2,2) oder (2,2,1), K/Kr endlich viele Werte inkl. 1): {'erfuellt' if (a_ok and pt222) else 'nicht erfuellt'}  [Null-Ort-Punkte mit Kr=2: {kr2}; (2,2,2)/(2,2,1) darauf: {pt222}]")
    print(f"V{var}: H554c (Ringrate allein auf dem Ort bei Kr=2w festgelegt): {'erfuellt' if (a_ok and kr2) else 'nicht erfuellt'}  [Null-Ort-Punkte mit Kr=2: {kr2}]")
print("\n" + "=" * 100)
print(f"PASS: {npass}   FAIL: {nfail}")
