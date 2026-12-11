"""k822 (Test H553): Kern-Kanal des Ring-Operators. Vorab: Vorab_H553_Kern_Kanal_der_Wand.md.
Definitionen woertlich aus k814 (dirac_wand_h545/k814_dirac_wand.py) kopiert, keine Imports daraus. Saat 822.
Aufruf aus diesem Ordner: python3 k822_kern_kanal.py > k822_out.txt
"""
import subprocess, numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq

# ---------------- Definitionen (wie k814) ----------------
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
rng = np.random.default_rng(822)
dirs = [(f"e{i}", nvec(i)) for i in range(1, 8)]
for i in range(20):
    v = np.zeros(8); v[1:] = rng.normal(size=7); dirs.append((f"r{i+1:02d}", v / np.linalg.norm(v)))
KS = (3, 4, 5, 6)
Rcut = 5.0
nres = []   # (Name, PASS/FAIL)
def check(name, ok, detail=""):
    nres.append((name, bool(ok))); print(f"  [{'PASS' if ok else 'FAIL'}] {name} {detail}")

print("=" * 100); print("k822 (Test H553): Kern-Kanal des Ring-Operators (volle 16 Komponenten, Galerkin im psi-Rahmen)"); print("=" * 100)
try: fm = subprocess.run(["free", "-m"], capture_output=True, text=True).stdout
except Exception as e: fm = f"free nicht verfuegbar: {e}"
print("Freier Arbeitsspeicher vor dem Lauf (free -m):"); print(fm)
print(f"K = {K}, tau0 = {tau0:.15f}, c = tau0/2pi = {tau0/(2*np.pi):.15f}, Saat 822, Rcut = {Rcut}")
for k in range(1, 9): print(f"  beta_{k} = {beta(k):.15f}")

# ---------------- V0 ----------------
print("\n--- V0 Kontrollen ---")
v0 = {}
v0['cliff'] = max(np.abs(Gam(th, n) @ Gam(th, m) + Gam(th, m) @ Gam(th, n) + 2 * (n @ m) * np.eye(16)).max()
                  for th in (0, .37, 2.1) for n in [d[1] for d in dirs[:7]] for m in [d[1] for d in dirs[:7]])
v0['anti'] = max(np.abs(Gam(.37, n) + Gam(.37, n).T).max() for _, n in dirs)
v0['J2'] = np.abs(J @ J - np.eye(16)).max()
v0['Gam_S'] = max(np.abs(Gam(th, n) - S(th) @ Gam(0, n) @ S(th).T).max() for th in (.3, 1.7, 4.0) for _, n in dirs)
v0['AS'] = np.abs(A @ S(.9) - S(.9) @ A).max(); v0['AG'] = np.abs(A @ G - G @ A).max()
v0['Gantisym'] = np.abs(G + G.T).max()
v0['herm'] = max(np.abs(H(p, n) - H(p, n).conj().T).max() for p in (0.3, 1.1, -2) for _, n in dirs)
PA = E[:, idx]; PC = E[:, [0, 8]]
v0['A=PA PA^T'] = np.abs(A - PA @ PA.T).max(); v0['C=PC PC^T'] = np.abs(C - PC @ PC.T).max()
for kk, vv in v0.items(): print(f"  {kk:10s} = {vv:.1e}")
print(f"  Rang C, A = ({np.linalg.matrix_rank(C)}, {np.linalg.matrix_rank(A)})")
check("V0 Clifford/J^2/Antisymmetrie/Hermitizitaet/Projektoren < 1e-12", all(vv < 1e-12 for vv in v0.values()) and (np.linalg.matrix_rank(C), np.linalg.matrix_rank(A)) == (2, 14))
check("V0 beta_4 = 0.549417509080936", abs(beta(4) - 0.549417509080936) < 1e-14, f"(Diff {abs(beta(4)-0.549417509080936):.1e})")

# ---------------- Galerkin ----------------
def fourier_coeffs(n, k, eps, Nf=512):
    L = 2 * np.pi / beta(k)
    l = np.arange(Nf) * L / Nf
    Q = (tau0 * G + (1j * np.pi * np.eye(16) if eps < 0 else 0)) / L
    GT = np.zeros((Nf, 16, 16), complex); GP = np.zeros((Nf, 16, 16), complex)
    for j in range(Nf):
        M = expm(l[j] / L * (tau0 * G)) * (np.exp(1j * np.pi * l[j] / L) if eps < 0 else 1.0)
        Mh = M.conj().T
        GT[j] = Mh @ Gam(K * l[j], n) @ M
        GP[j] = Mh @ (K * Lm(u(K * l[j] + np.pi / 2, n))) @ M
    return L, Q, np.fft.fft(GT, axis=0) / Nf, np.fft.fft(GP, axis=0) / Nf

def galerkin(n, k, eps, Mt=40, Nf=512, full=True, vecs=False):
    """full=True: alle 16 Komponenten je Fourier-Mode (ohne Pr); full=False: Projektion Pr auf idx wie k814."""
    L, Q, cT, cP = fourier_coeffs(n, k, eps, Nf)
    ms = np.arange(-Mt, Mt + 1); nm = len(ms)
    Hm = np.zeros((16 * nm, 16 * nm), complex)
    for a, ma in enumerate(ms):
        for b, mb in enumerate(ms):
            r = (ma - mb) % Nf
            if r > 40 and r < Nf - 40: continue
            Hm[16 * a:16 * a + 16, 16 * b:16 * b + 16] = cT[r] @ (1j * 2 * np.pi * mb / L * np.eye(16) + Q) + 0.5 * cP[r]
    herm = np.abs(Hm - Hm.conj().T).max()
    if not full:
        Pr = np.kron(np.eye(nm), E[:, idx]); Hm = Pr.T @ Hm @ Pr
    Hs = 0.5 * (Hm + Hm.conj().T)
    if vecs:
        ev, V = np.linalg.eigh(Hs); return ev, V, herm, nm
    return np.linalg.eigvalsh(Hs), None, herm, nm

def sigma_of(k, eps): return eps * (-1) ** k
def dsh(k, eps): return 0 if sigma_of(k, eps) > 0 else 1
def plat(k, d, mr=200): return np.array([(m + d / 2) * beta(k) for m in range(-mr, mr + 1)])
def pred_dir(k, d):
    pm = plat(k, d); lst = []
    for p in pm: lst += [abs(p)] * 6 + [-abs(p)] * 6
    return np.array(lst)
def pred_ker(k, d):
    pm = plat(k, d); return np.concatenate([[p + K, -(p + K), p - K, -(p - K)] for p in pm])
def cut(x): return np.sort(x[(np.abs(x) > 1e-7) & (np.abs(x) < Rcut)])
def dev(ev, lst):
    e = cut(ev); l = cut(lst)
    return np.abs(e - l).max() if len(e) == len(l) else np.inf

# ---------------- V0: 16x16 Spektrum und H_- Reproduktion ----------------
print("\n--- V0 Spektrum der 16x16-Matrix H(p,n) = p i Gam + (K/2){Gam,G}: Soll {+-|p| je 6, +-(p+K), +-(p-K)} ---")
mx = 0; mxp = None
ps = [0.0, 0.1, 0.3, 0.7, 1.1, 1.9, 2.0, 2.5, -0.7, -1.3, -2.0, -3.1, 5.0]
for nm_, n in dirs:
    for p in ps:
        ev = np.sort(np.linalg.eigvalsh(H(p, n)))
        pr = np.sort(np.concatenate([[abs(p)] * 6, [-abs(p)] * 6, [p + K, -(p + K), p - K, -(p - K)]]))
        d_ = np.abs(ev - pr).max()
        if d_ > mx: mx, mxp = d_, (nm_, p)
print(f"  27 Richtungen x {len(ps)} Impulse: max Rest = {mx:.1e} bei {mxp}")
check("H(p,n) Spektrum = {+-|p| 6x, +-(p+K), +-(p-K)} (Rest < 1e-10)", mx < 1e-10, f"(max Rest {mx:.1e})")

print("\n--- V0 Reproduktion des H_--Spektrums von k814 (Projektion Pr auf idx, Mt = 40) ---")
colmax = 0
for nm_, n in [dirs[0], dirs[3], dirs[10], dirs[20]]:
    for k in KS:
        for eps in (1, -1):
            ev, _, herm, _ = galerkin(n, k, eps, 40, full=False)
            d = dsh(k, eps)
            pm = plat(k, d, 60)
            pred = np.sort(np.concatenate([np.abs(pm)[(np.abs(pm) < Rcut) & (np.abs(pm) > 1e-9)].repeat(6)] * 2))
            nz = np.sort(np.abs(ev[(np.abs(ev) > 1e-7) & (np.abs(ev) < Rcut)]))
            dv = np.abs(nz - pred).max() if len(nz) == len(pred) else np.inf
            colmax = max(colmax, dv)
print(f"  16 Faelle (4 Richtungen x k=3..6 x eps=+-1): max Abweichung gegen +-|p_m| (je 6) = {colmax:.1e}")
check("V0 H_--Galerkin reproduziert k814 (< 1e-8)", colmax < 1e-8, f"({colmax:.1e})")

# ---------------- Teil a ----------------
print("\n" + "=" * 100); print("TEIL a: volles Galerkin-Spektrum (16 Komponenten je Mode), Impulsmengen, Gewichte"); print("=" * 100)
print("Hypothesen je (dR, dK) in {0,1}^2: Richtungs-Zweige +-|p|, p = (m + dR/2) beta; Kern-Zweige +-(p+K), +-(p-K), p = (m + dK/2) beta.")
print("Vergleich: sortierte Eigenwerte 1e-7 < |ev| < Rcut = 5 (Multiplizitaeten, Zaehlung muss gleich sein); Abweichung = max |ev - Formel|.")
partA_ok = True; partA_rows = []
results_mt40 = {}
for nm_, n in [dirs[0], dirs[3], dirs[10], dirs[20]]:
    for k in KS:
        for eps in (1, -1):
            ev, V, herm, nmod = galerkin(n, k, eps, 40, vecs=True)
            results_mt40[(nm_, k, eps)] = (ev, V)
            row = {}
            for dR in (0, 1):
                for dK in (0, 1):
                    lst = np.concatenate([pred_dir(k, dR), pred_ker(k, dK)])
                    row[(dR, dK)] = dev(ev, lst)
            best = min(row, key=lambda x: row[x]); dd = dsh(k, eps)
            ok = row[(dd, dd)] < 1e-8 and all(row[c] >= 1e-3 for c in row if c != (dd, dd))
            partA_ok &= ok
            nz0 = int(np.sum(np.abs(ev) <= 1e-7))
            partA_rows.append((nm_, k, eps, row))
            print(f"  n={nm_} k={k} eps={eps:+d} sigma={sigma_of(k,eps):+d}: |H herm| {herm:.1e}; Abw (dR,dK): " +
                  ", ".join(f"({a},{b}) {row[(a,b)]:.1e}" for a in (0, 1) for b in (0, 1)) + f"; beste Kombination {best}; Nullmoden gesamt {nz0}")
check("Teil a: Formel (dR = dK = d(sigma)) trifft Galerkin-Eigenwerte < 1e-8 in 32 Faellen (k=3..6, eps=+-1, 4 Richtungen) und die uebrigen Kombinationen verfehlen (>1e-3)", partA_ok)
print("  d(sigma): sigma = eps (-1)^k, d = 0 fuer sigma = +1 (p = m beta), d = 1 fuer sigma = -1 (p = (m + 1/2) beta); gleiches d fuer Richtungen und Kern.")

print("\n  Konvergenz in Mt (40 vs 60), Richtungen e1 und r04:")
conv_ok = True
for nm_, n in [dirs[0], dirs[10]]:
    for k in KS:
        for eps in (1, -1):
            ev60, _, _, _ = galerkin(n, k, eps, 60)
            ev40 = results_mt40[(nm_, k, eps)][0]
            a, b = cut(ev40), cut(ev60)
            dm = np.abs(a - b).max() if len(a) == len(b) else np.inf
            dd = dsh(k, eps); lst = np.concatenate([pred_dir(k, dd), pred_ker(k, dd)])
            d60 = dev(ev60, lst)
            z40 = int(np.sum(np.abs(ev40) <= 1e-7)); z60 = int(np.sum(np.abs(ev60) <= 1e-7))
            conv_ok &= (dm < 1e-8 and d60 < 1e-8)
            print(f"   n={nm_} k={k} eps={eps:+d}: |Mt40 - Mt60| (|ev|<5) {dm:.1e}; Mt60 gegen Formel {d60:.1e}; Nullmoden Mt40 {z40}, Mt60 {z60}; Formel-Nullmoden (p=0): {12 if dd==0 else 0}")
check("Teil a: Mt = 40 und Mt = 60 stimmen (< 1e-8) und Mt = 60 trifft die Formel (< 1e-8)", conv_ok)

# empirische Impulsmenge
print("\n  Empirische Impulsmenge (aus Galerkin-Eigenwerten, Mt = 40): Richtungs-Test |ev|/beta in Z + d/2; Kern-Test p in {e-K, -e-K, e+K, -e+K}, p/beta in Z + d/2:")
def lattice_d(t):
    for d in (0, 1):
        s = t - d / 2
        if abs(s - round(s)) < 1e-6: return d
    return None
emp_ok = True
for nm_, n in [dirs[0]]:
    for k in KS:
        for eps in (1, -1):
            ev, V = results_mt40[(nm_, k, eps)]; b = beta(k)
            e_ = cut(ev); cnt = {'dir0': 0, 'dir1': 0, 'ker0': 0, 'ker1': 0, 'both': 0, 'none': 0}
            kerms = set()
            for e in e_:
                dd_ = lattice_d(abs(e) / b)
                kd = [(lattice_d((s1 * e + s2 * K) / b), s1, s2) for s1 in (1, -1) for s2 in (1, -1)]
                kd = [x for x in kd if x[0] is not None]
                if dd_ is not None and kd: cnt['both'] += 1
                elif dd_ is not None: cnt[f'dir{dd_}'] += 1
                elif kd:
                    cnt[f'ker{kd[0][0]}'] += 1
                    for x in kd: kerms.add(round((x[1] * e + x[2] * K) / b * 2) / 2)
                else: cnt['none'] += 1
            dd = dsh(k, eps)
            okk = cnt[f'dir{1-dd}'] == 0 and cnt[f'ker{1-dd}'] == 0 and cnt['none'] == 0
            emp_ok &= okk
            ks = sorted(kerms); 
            print(f"   k={k} eps={eps:+d} (d(sigma) = {dd}): Eigenwerte {len(e_)}: Richtung d=0/d=1: {cnt['dir0']}/{cnt['dir1']}; Kern d=0/d=1: {cnt['ker0']}/{cnt['ker1']}; doppelt passend {cnt['both']}; ohne Gitter {cnt['none']}; Kern-Impulse p/beta (Auszug, |.|<=8): {[x for x in ks if abs(x)<=8][:14]}")
check("Teil a (empirisch): jeder Galerkin-Eigenwert liegt auf dem Gitter Z + d(sigma)/2 (Richtung oder Kern), keiner auf dem anderen d, keiner ohne Gitter", emp_ok)

# Gewichte
print("\n  Gewichte der Eigenvektoren auf C (Kern) und A (H_-), Mt = 40; Cluster gleicher Eigenwerte (Abstand < 1e-7), Cluster ohne Richtungs-Beitrag = reiner Kern-Zweig, ohne Kern-Beitrag = reiner Richtungs-Zweig:")
def weights(V, nmod):
    nb = V.shape[1]; W = V.reshape(nmod, 16, nb)
    wC = np.einsum('mab,ac,mcb->b', W.conj(), C, W).real
    return wC, 1 - wC
wsum = {}
for nm_, n in [dirs[0], dirs[3], dirs[10], dirs[20]]:
    for k in KS:
        for eps in (1, -1):
            ev, V = results_mt40[(nm_, k, eps)]
            wC, wA = weights(V, 81)
            dd = dsh(k, eps); pdir = pred_dir(k, dd); pker = pred_ker(k, dd)
            sel = np.where((np.abs(ev) > 1e-7) & (np.abs(ev) < Rcut))[0]
            cl = []; cur = [sel[0]]
            for i in sel[1:]:
                if ev[i] - ev[cur[-1]] < 1e-7: cur.append(i)
                else: cl.append(cur); cur = [i]
            cl.append(cur)
            kc = []; dc = []
            for c in cl:
                val = ev[c].mean()
                nd = np.sum(np.abs(pdir - val) < 1e-6); nk = np.sum(np.abs(pker - val) < 1e-6)
                if nd == 0 and nk > 0: kc.append((val, len(c), wC[c].mean(), wC[c].min(), wC[c].max()))
                elif nk == 0 and nd > 0: dc.append((val, len(c), wC[c].mean(), wC[c].min(), wC[c].max()))
            wsum[(nm_, k, eps)] = (kc, dc)
for (nm_, k, eps), (kc, dc) in wsum.items():
    if nm_ not in ("e1",): continue
    ka = np.array(kc); da = np.array(dc)
    print(f"   n={nm_} k={k} eps={eps:+d}: reine Kern-Cluster {len(kc)} (Eigenwerte {int(ka[:,1].sum())}): wC in [{ka[:,3].min():.6f}, {ka[:,4].max():.6f}], wA in [{1-ka[:,4].max():.6f}, {1-ka[:,3].min():.6f}]; reine Richtungs-Cluster {len(dc)} (Eigenwerte {int(da[:,1].sum())}): wC in [{da[:,3].min():.2e}, {da[:,4].max():.2e}]")
allk = np.array([x for v in wsum.values() for x in v[0]]); alld = np.array([x for v in wsum.values() for x in v[1]])
print(f"   ueber alle 32 Faelle: Kern-Zweige wC in [{allk[:,3].min():.6f}, {allk[:,4].max():.6f}] (Cluster-Mittel [{allk[:,2].min():.6f}, {allk[:,2].max():.6f}]); Richtungs-Zweige wC in [{alld[:,3].min():.2e}, {alld[:,4].max():.2e}]")
print("   Einzelner Fall (n=e1, k=4, eps=+1), Kern-Cluster (Wert, Multiplizitaet, mittleres wC):")
for v, c, m, mn, mx_ in sorted(wsum[("e1", 4, 1)][0], key=lambda x: abs(x[0]))[:12]:
    print(f"     ev = {v:+.8f}  x{c}  wC(mittel) = {m:.6f}  [{mn:.6f}, {mx_:.6f}]")
print("   Vergleich mit der 16x16-Matrix H(p,n=e1): Gewicht auf C je Zweig:")
for p in (0.3, 0.7, 1.1, 1.9, 2.5):
    w, Vh = np.linalg.eigh(H(p, dirs[0][1]))
    wc = np.einsum('ab,ac,cb->b', Vh.conj(), C, Vh).real
    lab = {}
    for target, name in ((p + K, "+(p+K)"), (-(p + K), "-(p+K)"), (p - K, "(p-K)"), (-(p - K), "-(p-K)")):
        j = np.argmin(np.abs(w - target)); lab[name] = round(float(wc[j]), 6)
    dwc = [float(wc[j]) for j in range(16) if min(abs(w[j] - t) for t in (p+K, -(p+K), p-K, -(p-K))) > 1e-8]
    print(f"     p={p}: wC Kern-Zweige {lab}; Richtungs-Zweige wC in [{min(dwc):.1e}, {max(dwc):.1e}] (n={len(dwc)})")

# Diagnose der Nullmoden des Galerkin-Spektrums (ueber die Formel hinaus)
print("\n  Diagnose Nullmoden |ev| <= 1e-7 (n = e1, eps = +1): Anzahl, mittlere Fourier-Lage |m| (Mt = 40 bzw. 60), Gewicht auf C:")
for k_, Mt_ in ((3, 40), (4, 40), (4, 60)):
    ev_, V_, _, nm_ = galerkin(dirs[0][1], k_, 1, Mt_, vecs=True)
    z_ = np.where(np.abs(ev_) < 1e-7)[0]
    W_ = V_[:, z_].reshape(nm_, 16, len(z_)); wm_ = (np.abs(W_) ** 2).sum(axis=1)
    msr = np.arange(-Mt_, Mt_ + 1); mean_m = (wm_ * np.abs(msr)[:, None]).sum(0)
    wC_ = np.einsum('mab,ac,mcb->b', W_.conj(), C, W_).real
    print(f"   k={k_}, Mt={Mt_}: {len(z_)} Nullmoden (Formel: {12 if dsh(k_,1)==0 else 0} bei p=0); mittleres |m| der Nullmoden {mean_m.mean():.1f} (Mt = {Mt_}), kleinstes {mean_m.min():.1f}; wC in [{wC_.min():.1e}, {wC_.max():.6f}]")
print("   Lesart: Zahl der Nullmoden ueber der Formel (16 k) ist Mt-unabhaengig und sitzt am Rand des Fourier-Bandes (|m| ~ 0,8 Mt), also Trunkierungsrand, kein Bestandteil des Spektrums mit |ev| < 5.")

# ---------------- Teil b ----------------
print("\n" + "=" * 100); print("TEIL b: Luecke des Kern-Kanals und Auswahl von k"); print("=" * 100)
print("g_Kern = min_m |(m + d/2) beta_k -+ K| (d = d(sigma), sigma = eps (-1)^k); g_Richt = kleinster Betrag != 0 der Richtungs-Zweige (beta bzw. beta/2).")
print("Form: g_Kern = |2 pi (m + d/2 - k) - tau0| / L (L = 2 pi / beta), d = 0 ('ganz') bzw. 1 ('Halbverschiebung'), gesucht ganzes m.")
rows = []
mm = np.arange(-400, 401)
for k in range(1, 9):
    for eps in (1, -1):
        b = beta(k); d = dsh(k, eps); L = 2 * np.pi / b
        pm = (mm + d / 2) * b
        gk_all = np.minimum(np.abs(pm - K), np.abs(pm + K)); i = np.argmin(gk_all); gk = gk_all[i]
        gr = b if d == 0 else b / 2
        j = np.arange(-50, 51)
        form_all = np.abs(2 * np.pi * (j + d / 2 - k) - tau0) / L; jj = np.argmin(np.abs(form_all - gk)); jf = j[jj]
        form_half = np.abs(2 * np.pi * (j + 1 / 2 - k) - tau0) / L; form_full = np.abs(2 * np.pi * (j - k) - tau0) / L
        rows.append(dict(k=k, eps=eps, d=d, b=b, gk=gk, gr=gr, m=int(mm[i]), form_rest=abs(form_all[jj] - gk), jf=int(jf),
                         rest_form_full=np.abs(np.abs(form_full - gk)).min(), rest_form_half=np.abs(form_half - gk).min()))
print(f"  {'k':>2} {'eps':>3} {'d':>1} {'beta_k':>12} {'g_Kern':>13} {'g_Kern/beta':>12} {'g_Richt':>12} {'g_K/g_R':>10} {'m*':>4} {'Rest Form(d)':>12}")
for r in rows:
    print(f"  {r['k']:>2} {r['eps']:>+3d} {r['d']:>1} {r['b']:12.9f} {r['gk']:13.10f} {r['gk']/r['b']:12.9f} {r['gr']:12.9f} {r['gk']/r['gr']:10.6f} {r['m']:>4} {r['rest_form_full'] if r['d']==0 else r['rest_form_half']:12.1e}")
c_abs = abs(tau0) / (2 * np.pi)
print(f"  |c| = |tau0|/2pi = {c_abs:.12f}; 1/2 - |c| = {0.5-c_abs:.12f}")
rest_form = max(r['form_rest'] for r in rows)
check("Teil b: g_Kern = |2 pi (j + d/2 - k) - tau0| / L fuer ganzes j gilt fuer alle k = 1..8, eps = +-1 (Rest < 1e-10)", rest_form < 1e-10, f"(max Rest {rest_form:.1e})")
# Galerkin-Pruefung k=3..6
print("  Direkter Vergleich an k = 3..6 (Galerkin, n = e1, Mt = 40; Kern-Kanal = nach Abzug der Richtungs-Eigenwerte uebrig bleibende, kleinste |ev| > 1e-7):")
gb_ok = True
for k in KS:
    for eps in (1, -1):
        ev, _ = results_mt40[("e1", k, eps)]; d = dsh(k, eps)
        e = list(cut(ev)); rem = []
        dl = list(cut(pred_dir(k, d)))
        for x in dl:
            j = int(np.argmin(np.abs(np.array(e) - x))); 
            if abs(e[j] - x) < 1e-6: e.pop(j)
        rem = np.array(e)
        gk_g = np.abs(rem).min(); r = [q for q in rows if q['k'] == k and q['eps'] == eps][0]
        # kleinster Betrag insgesamt
        gall = np.abs(cut(ev)).min()
        gb_ok &= abs(gk_g - r['gk']) < 1e-8
        print(f"   k={k} eps={eps:+d}: g_Kern Galerkin {gk_g:.12f} vs Formel {r['gk']:.12f} (Diff {abs(gk_g-r['gk']):.1e}); uebrig {len(rem)} Eigenwerte (Soll {len(cut(pred_ker(k,d)))}); kleinster |ev| ueberhaupt {gall:.9f}")
check("Teil b: g_Kern aus Galerkin (Kern-Rest) = Formel fuer k = 3..6, eps = +-1 (< 1e-8)", gb_ok)
# Nullmode
mn = min(rows, key=lambda r: r['gk'])
print(f"  Kleinstes g_Kern ueber k = 1..8, eps = +-1: {mn['gk']:.10f} bei k = {mn['k']}, eps = {mn['eps']:+d}; exakte Nullmode (g_Kern < 1e-10): {[ (r['k'], r['eps']) for r in rows if r['gk'] < 1e-10]}")
print("  Kleinstes g_Kern je k:")
for k in range(1, 9):
    rr = min([r for r in rows if r['k'] == k], key=lambda r: r['gk'])
    print(f"    k={k}: g_Kern = {rr['gk']:.10f} bei eps = {rr['eps']:+d} (d = {rr['d']}), g_Kern/beta = {rr['gk']/rr['b']:.9f}")
vals_b = {}
for r in rows: vals_b.setdefault(r['eps'], []).append((r['k'], r['gk'] / r['b'], r['gk'] / r['gr']))
print("  Abhaengigkeit von k:")
for eps in (1, -1):
    s1 = sorted(set(round(x[1], 9) for x in vals_b[eps])); s2 = sorted(set(round(x[2], 9) for x in vals_b[eps]))
    print(f"    eps={eps:+d}: verschiedene Werte g_Kern/beta_k ueber k=1..8: {s1}; g_Kern/g_Richt: {s2}")
by_sigma = {}
for r in rows: by_sigma.setdefault(sigma_of(r['k'], r['eps']), set()).add(round(r['gk'] / r['b'], 9))
print(f"    nach sigma geordnet: g_Kern/beta_k = {{sigma=+1: {sorted(by_sigma[1])}, sigma=-1: {sorted(by_sigma[-1])}}} (je k-unabhaengig: {all(len(v)==1 for v in by_sigma.values())})")
by_sigma2 = {}
for r in rows: by_sigma2.setdefault(sigma_of(r['k'], r['eps']), set()).add(round(r['gk'] / r['gr'], 9))
print(f"    nach sigma geordnet: g_Kern/g_Richt = {{sigma=+1: {sorted(by_sigma2[1])}, sigma=-1: {sorted(by_sigma2[-1])}}}")
dep_k_fixed_eps = any(len(set(round(x[1], 9) for x in vals_b[e])) > 1 or len(set(round(x[2], 9) for x in vals_b[e])) > 1 for e in (1, -1))
dep_k_fixed_sigma = any(len(v) > 1 for v in by_sigma.values()) or any(len(v) > 1 for v in by_sigma2.values())
null_k = sorted(set(r['k'] for r in rows if r['gk'] < 1e-10))
print(f"  Zusammenfassung: Abhaengigkeit von k bei festem eps: {dep_k_fixed_eps}; bei festem sigma: {dep_k_fixed_sigma}; Nullmode fuer k: {null_k}")
check("Teil b: g_Kern/beta_k bei festem sigma unabhaengig von k (gerechnet)", not dep_k_fixed_sigma)
check("Teil b: keine exakte Nullmode im Kern-Kanal fuer k <= 8 (gerechnet)", len(null_k) == 0)

# ---------------- Teil c ----------------
print("\n" + "=" * 100); print("TEIL c: Formenliste (11 Zahlen, 4 Groessen = g_Kern(4,eps) und g_Kern(4,eps)/beta_4 je eps, 44 Vergleiche, Treffer nur rel. Abstand < 1e-6)"); print("=" * 100)
b4 = beta(4)
forms = [("1/2", .5), ("1/4", .25), ("1/3", 1 / 3), ("2/3", 2 / 3), ("b4-1/2", b4 - .5), ("2b4-1", 2 * b4 - 1), ("1-b4", 1 - b4), ("b4^2", b4 ** 2), ("b4/2", b4 / 2), ("1/2 ln3 - 1/2", .5 * np.log(3) - .5), ("1/(2pi)", 1 / (2 * np.pi))]
qs = []
for eps in (1, -1):
    r = [q for q in rows if q['k'] == 4 and q['eps'] == eps][0]
    qs += [(f"g_Kern(4,{eps:+d})", r['gk']), (f"g_Kern(4,{eps:+d})/b4", r['gk'] / b4)]
print(f"  Formen: " + ", ".join(f"{n}={v:.9f}" for n, v in forms))
hdr = f"  {'Groesse':>18} {'Wert':>13} | " + " ".join(f"{n:>13}" for n, _ in forms)
print(hdr)
best = (np.inf, None, None); hits = []
for qn, qv in qs:
    rel = [abs(qv - fv) / abs(fv) for _, fv in forms]
    print(f"  {qn:>18} {qv:13.9f} | " + " ".join(f"{x:13.3e}" for x in rel))
    for (fn, fv), x in zip(forms, rel):
        if x < best[0]: best = (x, qn, fn)
        if x < 1e-6: hits.append((qn, fn, x))
print(f"  Bester relativer Abstand: {best[0]:.3e} ({best[1]} gegen {best[2]}); Treffer < 1e-6: {hits if hits else 'keine'}; Vergleiche: {len(qs)*len(forms)}")
check("Teil c: kein Treffer < 1e-6 in 44 Vergleichen (gerechnet)", len(hits) == 0, f"(bester Abstand {best[0]:.3e})")

# ---------------- Teil d ----------------
print("\n" + "=" * 100); print("TEIL d: Schur-Komplement D_eff(E) = AHA - AHC (CHC - E)^-1 CHA fuer festes p"); print("=" * 100)
PAm = E[:, idx]; PCm = E[:, [0, 8]]
def schur_parts(p, n):
    Hp = H(p, n)
    return PAm.T @ Hp @ PAm, PAm.T @ Hp @ PCm, PCm.T @ Hp @ PCm, Hp
def Deff(E_, parts):
    AHA, AHC, CHC, _ = parts
    w_, U_ = np.linalg.eigh(CHC); B_ = AHC @ U_; out = AHA.copy()
    for i_ in range(2):                    # (CHC - E)^-1 ueber die Eigenzerlegung; ungekoppelte Eigenvektoren (B = 0) tragen nichts bei
        if np.linalg.norm(B_[:, i_]) > 1e-9: out = out - np.outer(B_[:, i_], B_[:, i_].conj()) / (w_[i_] - E_)
    return out
sd_missing = []; sd_extra = []; sd_rows = []
tested = 0
for nm_, n in [dirs[0], dirs[3], dirs[10]]:
    for p in (0.3, 0.7, 1.1, 1.9, 2.5, -0.7):
        parts = schur_parts(p, n); AHA, AHC, CHC, Hp = parts
        wfull, Vf = np.linalg.eigh(Hp)
        wA = np.einsum('ab,ac,cb->b', Vf.conj(), A, Vf).real
        pole = np.sort(np.linalg.eigvalsh(CHC))
        coupl = [np.linalg.norm(AHC @ np.linalg.eigh(CHC)[1][:, i]) for i in range(2)]
        Emax = abs(p) + K + 1.5
        edges = [-Emax] + [x for x, cp in zip(np.linalg.eigh(CHC)[0], coupl) if cp > 1e-9] + [Emax]
        edges = sorted(edges); edges = [e0 for i0, e0 in enumerate(edges) if i0 == 0 or e0 - edges[i0 - 1] > 1e-9]   # doppelte Pole zusammenfassen
        roots = []
        for lo, hi in zip(edges[:-1], edges[1:]):
            lo2 = lo + (1e-7 if lo != -Emax else 0); hi2 = hi - (1e-7 if hi != Emax else 0)
            grid = np.linspace(lo2, hi2, 6001)
            g = np.array([np.linalg.eigvalsh(Deff(x, parts)) - x for x in grid])      # (N,14), sortiert
            for i in range(14):
                sc = np.where(np.sign(g[:-1, i]) * np.sign(g[1:, i]) < 0)[0]
                for s in sc:
                    f = lambda x, i=i: np.linalg.eigvalsh(Deff(x, parts))[i] - x
                    try:
                        r = brentq(f, grid[s], grid[s + 1], xtol=1e-14, rtol=1e-14)
                        if abs(f(r)) < 1e-8: roots.append(r)
                    except Exception: pass
                zs = np.where(g[:, i] == 0)[0]
                for z_ in zs: roots.append(grid[z_])
        roots = np.sort(np.array(roots))
        # Vergleich mit vollem Spektrum: Eigenwerte mit A-Gewicht
        fullA = np.sort(wfull[wA > 1e-9]); pureC = np.sort(wfull[wA <= 1e-9])
        # multiset matching
        pool = list(fullA); extra = []
        for r in roots:
            if len(pool) == 0: extra.append(r); continue
            j = int(np.argmin(np.abs(np.array(pool) - r)))
            if abs(pool[j] - r) < 1e-7: pool.pop(j)
            else: extra.append(r)
        missing = pool
        # nicht im vollen Spektrum (egal welche Gewichtung)?
        notfull = [r for r in roots if np.min(np.abs(wfull - r)) > 1e-7]
        # Residuum des kleinsten Singulaerwerts an vollen Eigenwerten mit A-Gewicht (Nicht-Pole)
        res = [np.linalg.svd(Deff(e_, parts) - e_ * np.eye(14), compute_uv=False).min() for e_ in fullA if np.min(np.abs(e_ - np.linalg.eigvalsh(CHC))) > 1e-6]
        tested += 1
        sd_rows.append((nm_, p, len(roots), len(fullA), len(pureC), len(missing), len(extra), len(notfull), max(res) if res else np.nan))
        if missing: sd_missing.append((nm_, p, missing))
        if notfull: sd_extra.append((nm_, p, notfull))
        print(f"  n={nm_} p={p:+.1f}: Schur-Wurzeln {len(roots)}; volle Eigenwerte mit A-Gewicht (wA > 1e-9) {len(fullA)}, reine Kern-Moden (wA <= 1e-9) {len(pureC)} {np.round(pureC,6).tolist()}; fehlend im Schur-Bild (A-Gewicht) {len(missing)}; Wurzeln ohne Partner {len(extra)}; Wurzeln nicht im vollen Spektrum {len(notfull)}; max sigma_min(D_eff(E)-E) an vollen Eigenwerten {max(res) if res else float('nan'):.1e}; Pole (CHC) {np.round(pole,6).tolist()}")
print(f"  {tested} (Richtung, p)-Faelle: Faelle mit fehlenden A-Eigenwerten {len(sd_missing)}, Faelle mit Wurzeln nicht im vollen Spektrum {len(sd_extra)}")
tot_pureC = sum(r[4] for r in sd_rows)
print(f"  reine Kern-Moden (kein A-Gewicht) ueber alle Faelle: {tot_pureC} (Mittel {tot_pureC/tested:.2f} je Fall)")
print("  Hinweis: Eigenwerte der vollen Matrix mit A-Gewicht = Schur-Wurzeln (det(H-E) = det(CHC-E) det(D_eff-E)); reine Kern-Moden wie Eigenwerte von CHC ohne Kopplung stehen nicht im Schur-Bild.")
check("Teil d: jede Schur-Wurzel steht im vollen Spektrum (< 1e-7)", len(sd_extra) == 0)
check("Teil d: jeder volle Eigenwert mit A-Gewicht ist Schur-Wurzel (Multiplizitaet)", len(sd_missing) == 0)

# ---------------- Zusammenfassung ----------------
print("\n" + "=" * 100); print("ZUSAMMENFASSUNG"); print("=" * 100)
npass = sum(1 for _, o in nres if o)
print(f"Kontrollen: {npass} PASS, {len(nres)-npass} FAIL von {len(nres)}")
for nme, o in nres: print(f"  {'PASS' if o else 'FAIL'}: {nme}")
aA = partA_ok and conv_ok and emp_ok and mx < 1e-8
print("\nKriterien nach Wortlaut der Vorab-Notiz (ohne Gesamturteil):")
print(f"  H553a (Zweige +-|p|, +-(p+K), +-(p-K) mit Impulsen aus der Nahtbedingung, Abw. < 1e-8): {'erfuellt' if aA else 'nicht erfuellt'}")
b_wording = dep_k_fixed_eps or dep_k_fixed_sigma or (len(null_k) == 1)
print(f"  H553b (g_Kern/beta_k oder g_Kern/g_Richt haengt von k ab, oder exakte Nullmode fuer genau ein k <= 8): {'erfuellt' if b_wording else 'nicht erfuellt'}"
      f"  [Wortlaut: bei festem eps alterniert der Wert mit k ({dep_k_fixed_eps}), bei festem sigma = eps(-1)^k ist er k-unabhaengig ({not dep_k_fixed_sigma}); Nullmode: {null_k}]")
print(f"  H553c (ein Treffer der Formenliste < 1e-6): {'erfuellt' if hits else 'nicht erfuellt'}")
print(f"  H553d (Schur-Komplement liefert Eigenwerte, die nicht im vollen Spektrum stehen): {'erfuellt' if sd_extra else 'nicht erfuellt'}")
print("Ende k822.")
