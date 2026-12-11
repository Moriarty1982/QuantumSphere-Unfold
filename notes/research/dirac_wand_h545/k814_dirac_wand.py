"""k814 (Test H545): Dirac-Operator D_- (H270) auf dem geschlossenen Ring der Wandkette.
Vorab: Vorab_H545_Dirac_Operator_auf_der_Wand.md. Sedenionen eigenstaendig per Cayley-Dickson (Definitionen wie k487, keine Imports daraus).
Aufruf aus diesem Ordner: python3 k814_dirac_wand.py > k814_out.txt
"""
import subprocess, numpy as np
from scipy.linalg import expm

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
idx = [j for j in range(16) if j not in (0, 8)]
def u(th, q): return np.concatenate([np.cos(th) * q, np.sin(th) * q])
def Gam(th, n): return Lm(u(th, n))
K = 2.0
tau0 = -2 * np.arctan(3 / np.sqrt(2))
beta = lambda k: 2 / (k + tau0 / (2 * np.pi))
def H(p, n):
    g = Gam(0, n); return p * 1j * g + (K / 2) * (g @ G + G @ g)
def D(p, n): return (A @ H(p, n) @ A)[np.ix_(idx, idx)]
def nvec(i): v = np.zeros(8); v[i] = 1.0; return v
rng = np.random.default_rng(814)
dirs = [(f"e{i}", nvec(i)) for i in range(1, 8)]
for i in range(20):
    v = np.zeros(8); v[1:] = rng.normal(size=7); dirs.append((f"r{i+1:02d}", v / np.linalg.norm(v)))
KS = (3, 4, 5, 6)

print("=" * 100); print("k814 (Test H545): D_- auf dem geschlossenen Ring der Wandkette"); print("=" * 100)
try:
    fm = subprocess.run(["free", "-m"], capture_output=True, text=True).stdout
except Exception as e:
    fm = f"free nicht verfuegbar: {e}"
print("Freier Arbeitsspeicher vor dem Lauf (free -m):"); print(fm)
print(f"K = {K}, tau0 = {tau0:.15f}, beta_4 = {beta(4):.15f} (Soll 0.549417509080936; Diff {abs(beta(4)-0.549417509080936):.1e})")
for k in KS: print(f"  beta_{k} = {beta(k):.15f}")

# ---------------- V0 ----------------
print("\n--- V0 Kontrollen (Schranke 1e-12; Kollokation 1e-8) ---")
v0 = {}
v0['cliff'] = max(np.abs(Gam(th, n) @ Gam(th, m) + Gam(th, m) @ Gam(th, n) + 2 * (n @ m) * np.eye(16)).max()
                  for th in (0, .37, 2.1) for n in [d[1] for d in dirs[:7]] for m in [d[1] for d in dirs[:7]])
v0['anti'] = max(np.abs(Gam(.37, n) + Gam(.37, n).T).max() for _, n in dirs)
v0['J2'] = np.abs(J @ J - np.eye(16)).max()
v0['JdiagRang'] = (np.linalg.matrix_rank(C), np.linalg.matrix_rank(A))
v0['Gam_S'] = max(np.abs(Gam(th, n) - S(th) @ Gam(th, n * 0 + n) @ S(th).T).max() for th in ()) if False else \
    max(np.abs(Gam(th, n) - S(th) @ Gam(0, n) @ S(th).T).max() for th in (.3, 1.7, 4.0) for _, n in dirs)
v0['AS'] = np.abs(A @ S(.9) - S(.9) @ A).max(); v0['AG'] = np.abs(A @ G - G @ A).max()
v0['Gantisym'] = np.abs(G + G.T).max()
v0['herm'] = max(np.abs(H(p, n) - H(p, n).conj().T).max() for p in (0.3, 1.1, -2) for _, n in dirs)
for kk, vv in v0.items(): print(f"  {kk:10s} = {vv}" if kk == 'JdiagRang' else f"  {kk:10s} = {vv:.1e}")
ok0 = all(vv < 1e-12 for kk, vv in v0.items() if kk != 'JdiagRang')
print(f"  V0 (ohne Kollokation) alle < 1e-12: {ok0}; Rang C, A = {v0['JdiagRang']}")
assert ok0, "V0 verletzt"

# direkte Kollokation im psi-Rahmen
def collocation(n, k, eps, Mt=40, Nf=512):
    """Direkte Diskretisierung von H_Ring im psi-Rahmen (psi = M(l) phi, phi L-periodisch), Fourier-Galerkin.
    Gamma(K l) direkt aus u_theta, d/dl Gamma(K l) = K L(u_(theta+pi/2)) (nicht ueber S/G); Faltungsmatrizen aus FFT (exakt, bandbegrenzt)."""
    L = 2 * np.pi / beta(k)
    l = np.arange(Nf) * L / Nf
    Q = (tau0 * G + (1j * np.pi * np.eye(16) if eps < 0 else 0)) / L
    GT = np.zeros((Nf, 16, 16), complex); GP = np.zeros((Nf, 16, 16), complex)
    for j in range(Nf):
        M = expm(l[j] / L * (tau0 * G)) * (np.exp(1j * np.pi * l[j] / L) if eps < 0 else 1.0)
        Mh = M.conj().T
        GT[j] = Mh @ Gam(K * l[j], n) @ M
        GP[j] = Mh @ (K * Lm(u(K * l[j] + np.pi / 2, n))) @ M
    cT = np.fft.fft(GT, axis=0) / Nf; cP = np.fft.fft(GP, axis=0) / Nf     # Koeffizient r bei Index r mod Nf
    ms = np.arange(-Mt, Mt + 1); nm = len(ms)
    Hm = np.zeros((16 * nm, 16 * nm), complex)
    for a, ma in enumerate(ms):
        for b, mb in enumerate(ms):
            r = (ma - mb) % Nf
            if r > 40 and r < Nf - 40: continue
            blk = cT[r] @ (1j * 2 * np.pi * mb / L * np.eye(16) + Q) + 0.5 * cP[r]
            Hm[16 * a:16 * a + 16, 16 * b:16 * b + 16] = blk
    herm = np.abs(Hm - Hm.conj().T).max()
    Pr = np.kron(np.eye(nm), E[:, idx])
    Dr = Pr.T @ Hm @ Pr
    ev = np.linalg.eigvalsh(0.5 * (Dr + Dr.conj().T))
    return ev, herm

def pm_set(k, sigma, mrange=range(-40, 41)):
    dl = 0 if sigma > 0 else 1
    return np.array([(m + dl / 2) * beta(k) for m in mrange])

print("\n--- V0 Kollokation (direkt im psi-Rahmen, Fourier-Galerkin |m|<=40 mit exakten Faltungsmatrizen, M(l) = exp(l/L * log(eps S(tau0)))) ---")
colmax = 0
for nm, n in [dirs[0], dirs[3], dirs[10], dirs[20]]:
    for k in KS:
        for eps in (+1, -1):
            ev, herm = collocation(n, k, eps)
            s = np.real(np.diag(S(-2 * np.pi * k))[idx]).mean()     # S(tau0-KL)=S(-2 pi k) auf H_-
            sigma = eps * (1 if s > 0 else -1)
            pm = pm_set(k, sigma, range(-60, 61))
            Rcut = 5.0
            pred = np.sort(np.concatenate([np.abs(pm)[(np.abs(pm) < Rcut) & (np.abs(pm) > 1e-9)].repeat(6)] * 2))
            nzabs = np.sort(np.abs(ev[(np.abs(ev) > 1e-7) & (np.abs(ev) < Rcut)]))
            if len(nzabs) != len(pred): dev = np.inf
            else: dev = np.abs(nzabs - pred).max()
            nzero = int(np.sum(np.abs(ev) <= 1e-7))
            colmax = max(colmax, dev)
            print(f"  n={nm} k={k} eps={eps:+d} sigma={sigma:+d}: |H herm| (Galerkin, trunkiert) {herm:.1e}; #|ev|<{Rcut}: Kollokation {len(nzabs)} vs Formel {len(pred)}; max Abw. dieser Eigenwerte gegen +-|p_m| (je 6): {dev:.1e}; Nullmoden {nzero}")
print(f"  Kollokation max Abweichung = {colmax:.1e}; Schranke 1e-8 -> {'BESTAETIGT' if colmax < 1e-8 else 'NICHT BESTAETIGT'}")
colok = colmax < 1e-8

# ---------------- H545a ----------------
print("\n--- H545a: Periode P und Naht ---")
grid = np.arange(1, int(round(4 * np.pi / (np.pi / 360))) + 1) * (np.pi / 360)   # (0, 4pi]
Sg = {i: S(t) for i, t in enumerate(grid)}
Pmax = {}
res_special = {}
for nm, n in dirs:
    g0 = Gam(0, n)
    for xn, X in (("A G A", A @ g0 @ A), ("C G A", C @ g0 @ A)):
        r = np.array([np.abs(Sg[i] @ X @ Sg[i].T - X).max() for i in range(len(grid))])
        hit = np.where(r < 1e-12)[0]
        P = grid[hit[0]] if len(hit) else None
        res_special[(nm, xn)] = (r[int(round(np.pi / (np.pi / 360))) - 1], r[int(round(2 * np.pi / (np.pi / 360))) - 1], r[-1], P, np.sort(r)[:1])
# gemeinsame Periode je Richtung (beide X gleichzeitig)
Pdir = {}
for nm, n in dirs:
    g0 = Gam(0, n); X1 = A @ g0 @ A; X2 = C @ g0 @ A
    r = np.array([max(np.abs(Sg[i] @ X1 @ Sg[i].T - X1).max(), np.abs(Sg[i] @ X2 @ Sg[i].T - X2).max()) for i in range(len(grid))])
    hit = np.where(r < 1e-12)[0]
    Pdir[nm] = (grid[hit[0]] if len(hit) else None, r[179], r[359], r[719])   # theta = pi/2? index 359 -> pi
print("  Rest ||S X S^T - X|| bei theta = pi, 2pi, 4pi und kleinste Periode P auf dem Raster pi/360 (beide X gemeinsam):")
for nm, _ in dirs:
    p_, rpi, r2pi, r4pi = None, None, None, None
    g0 = Gam(0, dict(dirs)[nm])
    X1 = A @ g0 @ A; X2 = C @ g0 @ A
    rr = lambda t: max(np.abs(S(t) @ X1 @ S(t).T - X1).max(), np.abs(S(t) @ X2 @ S(t).T - X2).max())
    r1 = lambda t, X: np.abs(S(t) @ X @ S(t).T - X).max()
    print(f"   {nm}: gemeinsam pi {rr(np.pi):.1e}, 2pi {rr(2*np.pi):.1e}, 4pi {rr(4*np.pi):.1e}; P = {Pdir[nm][0]/np.pi if Pdir[nm][0] else None} pi;  einzeln (A G A | C G A) bei pi: {r1(np.pi,X1):.1e} | {r1(np.pi,X2):.1e}, bei 2pi: {r1(2*np.pi,X1):.1e} | {r1(2*np.pi,X2):.1e}")
Pvals = set(round(v[0] / np.pi, 6) for v in Pdir.values() if v[0])
print(f"  Menge der P/pi ueber alle 27 Richtungen: {sorted(Pvals)}; Richtungen ohne Periode <= 4pi: {[nm for nm,v in Pdir.items() if v[0] is None]}")
print("  Naht der Koeffizienten: Gamma_n(theta + K L) = S(tau0) Gamma_n(theta) S(tau0)^T, K L = 2 pi k + tau0:")
st = S(tau0)
for k in KS:
    mx = 0; mxX = 0
    for nm, n in dirs:
        for th in (0.0, .4, 1.9, 3.3, 5.0):
            lhs = Gam(th + 2 * np.pi * k + tau0, n); rhs = st @ Gam(th, n) @ st.T
            mx = max(mx, np.abs(lhs - rhs).max())
            for Pm in (A, C):
                Ql = {'A': A, 'C': C}
            X = lambda t: A @ Gam(t, n) @ A
            Y = lambda t: C @ Gam(t, n) @ A
            mxX = max(mxX, np.abs(A @ lhs @ A - st @ (A @ Gam(th, n) @ A) @ st.T).max(), np.abs(C @ lhs @ A - st @ (C @ Gam(th, n) @ A) @ st.T).max())
    print(f"   k={k}: max Rest Gamma {mx:.1e}; auf A.A und C.A-Bloecken {mxX:.1e}")
print("  Gegenprobe: bei einer Verfehlung K L = 2 pi k + tau0 + d (d = pi, pi/2) ist der Rest:")
for d in (np.pi, np.pi / 2, 0.01):
    print(f"   d={d:.4f}: max Rest {max(np.abs(Gam(0.4 + 2*np.pi*4 + tau0 + d, n) - st @ Gam(0.4, n) @ st.T).max() for _, n in dirs):.2e}")

# ---------------- H545b ----------------
print("\n--- H545b: Spinor-Vorzeichen sigma = eps (-1)^k ---")
for k in KS:
    Sm = S(tau0 - K * (2 * np.pi / beta(k)))[np.ix_(idx, idx)]       # S(tau0 - K L) auf H_-
    s = np.real(np.trace(Sm)) / 14
    print(f"  k={k}: S(tau0 - K L) auf H_- = {s:+.12f} * 1 (Rest {np.abs(Sm - s*np.eye(14)).max():.1e}); (-1)^k = {(-1)**k:+d}; sigma(eps=+1) = {int(np.sign(s)):+d}, sigma(eps=-1) = {-int(np.sign(s)):+d}; Kontrolle sigma = eps (-1)^k: {int(np.sign(s)) == (-1)**k}")
print("\n  Kandidaten-Fakten (i)-(iii), nur berechenbare Groessen:")
ts = np.linspace(0, 1, 21)
dets = [np.linalg.det(S(t * tau0)) for t in ts]
print(f"   (i)  t -> S(t tau0), t in [0,1]: S(0) = 1 (Rest {np.abs(S(0)-np.eye(16)).max():.1e}); det = {np.round(min(dets),12)}..{np.round(max(dets),12)}; stetiger Pfad ab 1 endet in +S(tau0) (eps = +1 per Konstruktion); -S(tau0) liegt nicht auf diesem Pfad, ||S(tau0) + 1|| = {np.abs(S(tau0)+np.eye(16)).max():.3f}")
print(f"        tr S(tau0) auf H_- = {np.real(np.trace(S(tau0)[np.ix_(idx,idx)])):.9f}, auf Kern = {np.real(np.trace(S(tau0)[np.ix_([0,8],[0,8])])):.9f}")
GA = (A @ G @ A)[np.ix_(idx, idx)]; GC = (C @ G @ C)[np.ix_([0, 8], [0, 8])]
chA = sorted(set(np.round(np.linalg.eigvals(GA).imag, 6))); chC = sorted(set(np.round(np.linalg.eigvals(GC).imag, 6)))
print(f"        Ladungen (Eigenwerte i*q von G): H_-: q in {chA}; Kern: q in {chC}")
print(f"        Eigenphasen S(tau0) = e^(i q tau0): H_-: {[round(float(q*tau0),9) for q in chA]} rad; Kern: {[round(float(q*tau0),9) for q in chC]} rad")
print(f"   (ii) S(2 pi) = {np.round(np.unique(np.round(np.diag(S(2*np.pi)),9)),6)} (Diagonale, alle 16); Rest ||S(2pi)+1|| = {np.abs(S(2*np.pi)+np.eye(16)).max():.1e}; S(pi) auf H_-: Eigenphasen {sorted(set(np.round(np.angle(np.linalg.eigvals(S(np.pi)[np.ix_(idx,idx)])),6)))}")
print(f"   (iii) Versatz 1/2: q in H_- ist halbzahlig ({chA}), also S(2 pi) = -1 auf H_- (Versatz 1/2 des Kopien-Kreises, H270 P5); auf dem Kern q = {chC}, S(2pi) = {np.round(np.exp(2j*np.pi*np.array(chC)),6)}")
print("   Ob (i), (ii), (iii) dasselbe eps geben: (i) liefert eps=+1 (Pfadanschluss); (ii) und (iii) liefern als Zahl nur S(2pi)=-1 auf H_- bzw. Versatz 1/2, keine Aussage ueber eps ohne weitere Setzung.")

# Spektren
print("\n  Spektrum von D_-(p) = A H(p) A auf H_- (14 Richtungen), alle 27 Richtungen, alle k, beide eps, m = -40..40:")
dev_all = 0; lmin_all = {}; lminnz_all = {}
for k in KS:
    for eps in (+1, -1):
        s = (-1) ** k; sigma = eps * s
        pm = pm_set(k, sigma)
        dmax = 0; lm = 1e9; lmn = 1e9
        for nm, n in dirs:
            for p in pm:
                ev = np.sort(np.linalg.eigvalsh(D(p, n)))
                pred = np.sort(np.concatenate([[abs(p)] * 6, [-abs(p)] * 6, [0, 0]]))
                dmax = max(dmax, np.abs(ev - pred).max())
            ev_all = np.concatenate([np.linalg.eigvalsh(D(p, n)) for p in pm])
            lm = min(lm, np.abs(ev_all).min()); nzv = np.abs(ev_all)[np.abs(ev_all) > 1e-9]
            lmn = min(lmn, nzv.min() if len(nzv) else np.nan)
            lminnz_all.setdefault((k, eps), []).append(nzv.min() if len(nzv) else np.nan)
        dev_all = max(dev_all, dmax); lmin_all[(k, eps)] = lm; lminnz_all[(k, eps)] = (min(lminnz_all[(k, eps)]), max(lminnz_all[(k, eps)]))
        print(f"   k={k} eps={eps:+d} sigma={sigma:+d} delta={0 if sigma>0 else 1}: beta={beta(k):.12f}; max |spec - {{+-|p| (6 je), 0 (2)}}| = {dmax:.1e}; kleinste |ev| (alle) = {lm:.3e}; kleinste |ev|>1e-9 = {lmn:.12f}")
print(f"  Dispersion D_-(p): max Abweichung ueber alle: {dev_all:.1e}")

print("\n  Dispersionstabelle D_-(p), Richtung e1 und r01 (sortiert, Vielfachheit):")
for nm in ("e1", "r01"):
    n = dict(dirs)[nm]
    for p in (0, .25, .5, 1, 1.5, 2, 3):
        ev = np.round(np.linalg.eigvalsh(D(p, n)), 10) + 0.0
        vals, cnt = np.unique(ev, return_counts=True)
        print(f"   {nm} p={p}: " + ", ".join(f"{v:+.6f} x{c}" for v, c in zip(vals, cnt)))
print("  Insbes. A {Gamma_n(0), G} A = 0 ? max Rest ueber 27 Richtungen:", max(np.abs(A @ (Gam(0, n) @ G + G @ Gam(0, n)) @ A).max() for _, n in dirs))
print("  A Gamma A bei p: Spektrum von i*A Gamma A auf H_- : ", np.round(np.linalg.eigvalsh((1j*A@Gam(0,dirs[0][1])@A)[np.ix_(idx,idx)]),6).tolist())
# Anteil der Nullmoden: Eigenvektoren
w, V = np.linalg.eigh(D(1.0, dirs[0][1]))
nul = V[:, np.abs(w) < 1e-9]
print("  Nullmoden (p=1, n=e1) liegen auf den H_--Koordinaten (idx):", [idx[i] for i in np.where(np.abs(nul).sum(axis=1) > 1e-6)[0]])

# ---------------- H545c ----------------
print("\n--- H545c: Ort von beta im Spektrum ---")
print("  lambda_min (a) wortlich = kleinster Betrag ALLER Eigenwerte von D_-,Ring; (b) ohne die p-unabhaengigen Nullmoden (|ev|>1e-9).")
print("  Vorhersage: min_m |m beta - 1| (sigma=+1) bzw. min_m |(m+1/2) beta - 1| (sigma=-1), m in Z.")
rows = []
c_ok_a = True; c_ok_b = True
for k in KS:
    for eps in (+1, -1):
        sigma = eps * (-1) ** k; dl = 0 if sigma > 0 else 1
        b = beta(k)
        mm = np.arange(-400, 401)
        pred = np.abs((mm + dl / 2) * b - 1).min()
        rows.append((k, eps, sigma, b, lmin_all[(k, eps)], lminnz_all[(k, eps)], pred))
        la = lmin_all[(k, eps)]; lb = lminnz_all[(k, eps)]
        print(f"  k={k} eps={eps:+d} sigma={sigma:+d}: beta={b:.12f}; lambda_min(a)={la:.3e}; lambda_min(b) in [{lb[0]:.12f}, {lb[1]:.12f}] (alle 27 n); Vorhersage {pred:.12f}; Rest (a) {abs(la-pred):.3e}, Rest (b, n-Spanne) {abs(lb[0]-pred):.3e}/{abs(lb[1]-pred):.3e}; min|p_m| = {np.abs((np.arange(-400,401)+dl/2)*b).min():.12f}")
        if abs(la - pred) > 1e-10: c_ok_a = False
        if abs(lb[0] - pred) > 1e-10 or abs(lb[1] - pred) > 1e-10: c_ok_b = False
print(f"  Kriterium c woertlich (a) erfuellt: {c_ok_a}; mit Nullmoden abgetrennt (b): {c_ok_b}")
print(f"  Ausgang: lambda_min Vorhersage 2 beta_4 - 1 = {2*beta(4)-1:.15f}; beta_4 - 1/2 = {beta(4)-.5:.15f}")

# 20-Formen-Suche
print("\n  Vorab festgelegte Suche: 20 Formen |a beta - b| (a in {1/2,1,3/2,2,3}, b in {1/2,1,3/2,3}); Look-elsewhere-Zahl 20.")
avals = [.5, 1, 1.5, 2, 3]; bvals = [.5, 1, 1.5, 3]
def search(label, entries, which):
    found = []
    for a in avals:
        for bb in bvals:
            if all(abs(abs(a * beta(k) - bb) - lam) < 1e-10 for k, lam in entries): found.append((a, bb))
    print(f"   {label} [{which}]: Treffer {found if found else 'keine'}")
    return found
for which, getter in (("(a) literal", lambda k, e: lmin_all[(k, e)]), ("(b) ohne Nullmoden, n=e1", lambda k, e: lminnz_all[(k, e)][0])):
    for eps in (+1, -1):
        search(f"alle vier k, eps={eps:+d}", [(k, getter(k, eps)) for k in KS], which)
    for sg in (+1, -1):
        ent = [(k, getter(k, e)) for k in KS for e in (+1, -1) if e * (-1) ** k == sg]
        search(f"alle (k,eps) mit sigma={sg:+d}", ent, which)
print("  Zusatz: bester Rest je Form ueber alle Eintraege (b), kleinster max-Abstand:")
best = []
for a in avals:
    for bb in bvals:
        d = max(abs(abs(a * beta(k) - bb) - lminnz_all[(k, e)][0]) for k in KS for e in (+1, -1))
        best.append((d, a, bb))
best.sort(); print("   ", [(f"{d:.3e}", a, bb) for d, a, bb in best[:4]])
print("  Richtungsabhaengigkeit von lambda_min(b): max Spanne ueber 27 Richtungen =", max(lminnz_all[(k, e)][1] - lminnz_all[(k, e)][0] for k in KS for e in (+1, -1)))

# ---------------- Bericht ohne Kriterium ----------------
print("\n--- Bericht ohne Kriterium: Kern-Block C H(p) C und volle 16x16-Matrix H(p) ---")
n = dirs[0][1]
for p in (0, .25, .5, 1, 1.5, 2, 3):
    ck = np.linalg.eigvalsh((C @ H(p, n) @ C)[np.ix_([0, 8], [0, 8])])
    fv = np.linalg.eigvalsh(H(p, n))
    vals, cnt = np.unique(np.round(fv, 8) + 0.0, return_counts=True)
    print(f"  p={p}: Kern-Block {np.round(ck,8).tolist()}; volle H(p): " + ", ".join(f"{v:+.5f}x{c}" for v, c in zip(vals, cnt)) + f"; Nullmoden voll: {int(np.sum(np.abs(fv)<1e-9))}")
mxd = 0
for p in (.3, 1.2, 2.5):
    ref = np.linalg.eigvalsh(H(p, dirs[0][1])); ref_c = np.linalg.eigvalsh((C @ H(p, dirs[0][1]) @ C)[np.ix_([0, 8], [0, 8])])
    for _, n in dirs:
        mxd = max(mxd, np.abs(np.linalg.eigvalsh(H(p, n)) - ref).max(), np.abs(np.linalg.eigvalsh((C @ H(p, n) @ C)[np.ix_([0, 8], [0, 8])]) - ref_c).max())
print(f"  Richtungsabhaengigkeit der vollen/Kern-Spektren: max Abweichung ueber 27 Richtungen {mxd:.1e}")
print(f"  Kern-Block C H C: ist er nur ein Teil von G? (C {{Gam,G}} C) max {max(np.abs(C @ (Gam(0,n)@G+G@Gam(0,n)) @ C).max() for _, n in dirs):.1e}")

print("\n--- Zusammenfassung nach Wortlaut (kein Urteil) ---")
print(f"  Formel H(p) durch Kollokation bestaetigt: {colok}")
print(f"  H545a: P/pi ueber alle Richtungen = {sorted(Pvals)}")
print(f"  H545c (a) woertlich: {c_ok_a}; (b) ohne Nullmoden: {c_ok_b}")
print("Ende k814.")
