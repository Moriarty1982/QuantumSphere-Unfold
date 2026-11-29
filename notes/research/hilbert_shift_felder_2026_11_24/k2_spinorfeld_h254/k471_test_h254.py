"""k471 (Test H254): K2-Term direkt am Spinorfeld der drei Kopien. Vorab: Vorab_H254_K2_Spinorfeld.md (Commit b74d63b).
Sedenionen wie k464, Modell-Maschinerie k463/k466 unveraendert eingebunden (wie k469/k470).
Aufruf aus diesem Ordner: python3 k471_test_h254.py > k471_out.txt
"""
import os, sys, io, contextlib
import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
H249 = os.path.join(HERE, "..", "mischung_spinor_h249")
sys.path.insert(0, H249)
cwd = os.getcwd(); os.chdir(H249)
src = open("k466_test_h249.py").read().split("# ------------------------------------------------------------------ Teil C")[0]
ns = {"__name__": "k466_import", "__file__": os.path.join(H249, "k466_test_h249.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, ns)
from k466_angles import angles
os.chdir(cwd)
m, X, e1, e2, DIRS, Nhat, eig_sorted, z = (ns[k] for k in ("m", "X", "e1", "e2", "DIRS", "Nhat", "eig_sorted", "z"))
NK2 = np.linalg.norm(DIRS["K-2"]); DM31 = 2.511e-3
ip = lambda A, B: np.real(np.trace(A.conj().T @ B))
rv, Un = eig_sorted(Nhat(np.pi / 6 - X, 1))
r2, r3 = np.sqrt(2), np.sqrt(3)
rng = np.random.default_rng(471)

# ------------------------------------------------------------------ Sedenionen (wie k464)
NS = 16


def conj(x):
    y = -x.copy(); y[0] = x[0]; return y


def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])


E = np.eye(NS)
def Lm(x): return np.array([mul(x, E[k]) for k in range(NS)]).T
def Rm(x): return np.array([mul(E[k], x) for k in range(NS)]).T
def u(t, p7):
    v = np.zeros(NS); v[1:8] = np.cos(t) * p7; v[9:16] = np.sin(t) * p7; return v
def kern(x): return x[0] + 1j * x[8]                      # (d2): a + b e8 -> a + i b
def comm(x, y): return mul(x, y) - mul(y, x)
def adm(x): return Lm(x) - Rm(x)                          # ad(x) y = [x, y]
def K2form(Psi): A = adm(Psi); return A.T @ A             # A_Psi = ad^T ad


KAP45 = (E[0] + E[8]) / r2
def kap_rigid(d): return np.cos(3 * d) * E[0] - np.sin(3 * d) * E[8]


def field(d, p, rigid=False):
    return (kap_rigid(d) if rigid else KAP45) + u(-d, p)


def copies(p): return [u(2 * np.pi * k / 3, p) for k in range(3)]


# ------------------------------------------------------------------ Kantenstroeme in der Ortsbasis
def jab(a, b):
    M = np.zeros((3, 3), complex); M[a, b] = 1j; M[b, a] = -1j; return M
j01, j12, j02 = jab(0, 1), jab(1, 2), jab(0, 2)
UML = j01 + j12 + j02
EDGE = {"gegenueber": {1: (0, 2), 2: (0, 1), 0: (1, 2)}, "andere": {1: (0, 2), 0: (0, 1), 2: (1, 2)}}


def place(zs, orient="gegenueber"):
    P = np.zeros((3, 3), complex)
    for k, zk in enumerate(zs):
        i, j = EDGE[orient][k]; P[i, j] += zk; P[j, i] += np.conj(zk)
    return P


def ganti(P):
    """Projektion auf G_anti = span{e1, e2} nach Abzug des Umlaufs; Rueckgabe (a, kappa, f_anti, Umlauf-Anteil)"""
    Pu = ip(UML, P) / ip(UML, UML) * UML
    R = P - Pu
    c1, c2 = ip(e1, R), ip(e2, R)
    nR = np.linalg.norm(R)
    f = (c1 ** 2 + c2 ** 2) / nR ** 2 if nR > 1e-14 else np.nan
    return np.arctan2(c2, c1), np.hypot(c1, c2), f, ip(UML, P) / ip(UML, UML)


dirn = lambda a: np.cos(a) * e1 + np.sin(a) * e2


def run(P):
    s = m.solve(P, X)
    if s is None: return None
    rho, delta, Ue = s
    return rho, Ue.conj().T @ Un


def s13(P):
    r = run(P); return None if r is None else abs(r[1][0, 2]) ** 2


s13_207 = s13(np.tan(X) * NK2 * e1)


def kstar(a):
    kiii = np.tan(X) * NK2 / max(abs(np.cos(a)), 0.2)
    f = lambda k: s13(k * dirn(a)) - s13_207
    grid = np.linspace(0.3 * kiii, 2.5 * kiii, 40); prev = None
    for k in grid:
        v = f(k) if s13(k * dirn(a)) is not None else np.nan
        if prev is not None and np.isfinite(v) and np.isfinite(prev[1]) and prev[1] * v < 0:
            return brentq(f, prev[0], k, xtol=1e-12)
        prev = (k, v)
    return None


def report(lab, P):
    rr = run(P)
    if rr is None: print(f"    {lab}: kein Massenfit"); return None
    V = rr[1]; S12, S23, S13, J, dl, a21, a31 = angles(V); zz = z(S12, S23, S13)
    mu2 = np.sqrt(DM31 / (rv[2] ** 4 - rv[0] ** 4)); mm = mu2 * rv ** 2 * 1e3
    mb = [abs(np.sum(V[0] ** 2 * mm)), abs(np.sum(V[0] ** 2 * mm * np.sign(rv)))]
    print(f"    {lab}: th13 {S13:.5f} ({zz[0]:+.2f}s), th12 {S12:.5f} ({zz[1]:+.2f}s), th23 {S23:.5f} ({zz[2]:+.2f}s), "
          f"dCP {np.degrees(dl):+.2f}, J {J:+.5f}, m_bb {mb[0]:.3f}/{mb[1]:.3f} meV, rho {rr[0]:.5f}")
    return V


print("=" * 110)
print("H254 (k471)  K2-Term direkt am Spinorfeld der drei Kopien")
print("=" * 110)
dnu, de = np.pi / 6 - X, np.pi / 12 - X
print(f"x = phi = {X:.7f}; delta_nu = {np.degrees(dnu):.4f} Grad, delta_e = {np.degrees(de):.4f} Grad; H207-Wert sin2th13 = {s13_207:.6f}")

# ------------------------------------------------------------------ R: Rueckwaertssuche
print("\nR (nicht blind): G_anti in Kantenstroemen der Ortsbasis")
K2n = e1
def coeffs(M): return np.linalg.lstsq(np.array([np.r_[B.real.ravel(), B.imag.ravel()] for B in (j01, j12, j02)]).T,
                                     np.r_[M.real.ravel(), M.imag.ravel()], rcond=None)
for nm, M in (("e1 = K-2/|K-2|", e1), ("e2", e2)):
    c, res, *_ = coeffs(M)
    print(f"  {nm:15s} = {c[0]:+.6f} j01 {c[1]:+.6f} j12 {c[2]:+.6f} j02   (Rest {np.sqrt(res[0]) if len(res) else 0:.1e})")
print(f"  Soll: e1 = (-j01 + j12)/2 -> (-0.500000, +0.500000, 0); e2 = (j01 + j12 - 2 j02)/(2 sqrt3) -> ({1/(2*r3):+.6f}, {1/(2*r3):+.6f}, {-1/r3:+.6f})")
print(f"  Umlauf senkrecht zu G_anti: <U,e1> = {ip(UML, e1):+.1e}, <U,e2> = {ip(UML, e2):+.1e}; dim span{{j01,j12,j02}} = 3 = G_anti + Umlauf")
for nm, J in (("+j12", j12), ("-j01", -j01), ("+j02", j02), ("-j12", -j12), ("+j01", j01), ("-j02", -j02)):
    a, k, f, _ = ganti(J); print(f"  Kante {nm}: a = {np.degrees(a):+8.3f} Grad, |G_anti-Teil| = {k:.6f}")
Pm30 = -r2 * np.tan(X) * j01
a30, k30, f30, _ = ganti(Pm30)
print(f"  P = -sqrt2 tan x j01: a = {np.degrees(a30):+.4f} Grad, kappa = {k30:.6f}; Regel (iii) kappa_iii(-30) = {np.tan(X)*NK2/np.cos(np.radians(30)):.6f}")
print(f"  P01 = -i sqrt2 tan x = {(-1j*r2*np.tan(X)):.6f}; sqrt2 o_2 = -sqrt2 sin x = {-r2*np.sin(X):+.6f}")
ks30 = kstar(np.radians(-30))
print(f"  Regel (iv): kappa*(-30) = {ks30:.6f} -> P01 = -i {ks30*2/r3/r2:.6f}")
# B4: Umlauf faellt im Fit heraus
print("\n  B4 (blind): -kappa (sqrt3/2) j01 ohne Abzug des Umlaufs gegen kappa X(-30)")
k_ = ks30
Va = run(k_ * dirn(np.radians(-30)))[1]
aj, kj, *_ = ganti(-j01); Pj = -(k_ / kj) * j01
Vb = run(Pj)[1]
print(f"  G_anti-Teil von -j01: a = {np.degrees(aj):+.4f}, Betrag {kj:.6f} (= 2/sqrt3: {2/r3:.6f}; Massstab e1 = (-j01 + j12)/2); max||V_a| - |V_b|| = {np.abs(abs(Va)-abs(Vb)).max():.1e}, "
      f"Jarlskog-Diff {abs(angles(Va)[3]-angles(Vb)[3]):.1e}")

# ------------------------------------------------------------------ N und B1: Kernanteile im Sedenionen-Produkt
print("\nN/B1: Kernanteile am Spinorfeld (Richtung p zufaellig, Einheitsvektor in Im O)")
p = rng.normal(size=7); p /= np.linalg.norm(p)
W = copies(p)
for lab, d in (("nu (Vakuum)", dnu), ("e (Vakuum)", de)):
    Psi = field(d, p); A = K2form(Psi)
    o = np.cos(d + 2 * np.pi * np.arange(3) / 3); oh = np.sin(d + 2 * np.pi * np.arange(3) / 3)
    b = Psi[8]
    J_ = [kern(-0.5 * (mul(Psi, w) + mul(w, Psi))) for w in W]
    C_ = [kern(0.5 * comm(Psi, w)) for w in W]
    A8 = [E[8] @ A @ w for w in W]
    K2v = [np.sum(comm(Psi, w) ** 2) for w in W]
    print(f"  {lab}: b = {b:.6f}")
    for k in range(3):
        print(f"    k={k}: Jordan-Kern {J_[k]:+.6f} (o_k {o[k]:+.6f});  Kommutator-Kern {C_[k]:+.6f} (-i oh_k {-1j*oh[k]:+.6f});  "
              f"<e8,A w_k> {A8[k]:+.6f} (-4b o_k {-4*b*o[k]:+.6f});  K2(Psi,w_k) {K2v[k]:.6f} (4b^2+4(1-o_k^2) {4*b*b+4*(1-o[k]**2):.6f})")
# Richtungen q senkrecht zu p
q = rng.normal(size=7); q -= (q @ p) * p; q /= np.linalg.norm(q)
Psi = field(dnu, p); A = K2form(Psi)
print(f"  Richtung q senkrecht p: max |Kernanteil von <., A u_t(q)>| = {max(abs(E[0] @ A @ u(t, q)) + abs(E[8] @ A @ u(t, q)) for t in np.linspace(0, 2*np.pi, 13)):.1e}; "
      f"Kommutator {max(abs(kern(comm(Psi, u(t, q)))) for t in np.linspace(0, 2*np.pi, 13)):.1e}")
# K2 zwischen den Sektoren
Pe, Pn = field(de, p), field(dnu, p)
Ce = comm(Pe, Pn)
print(f"  Sektor-Sektor: K2(Psi_e, Psi_nu) = {np.sum(Ce**2):.8f}; bei x = 0: {np.sum(comm(field(np.pi/12, p), field(np.pi/6, p))**2):.8f} (haengt nur an delta_nu - delta_e)")
print(f"     Kernanteil von [Psi_e, Psi_nu]: {kern(Ce):+.2e}")

# ------------------------------------------------------------------ Kandidaten
def cand(name, d, p, rigid=False):
    Psi = field(d, p, rigid); W = copies(p)
    if name == "W2":
        A = K2form(Psi); b = Psi[8]
        return [1j * (E[8] @ A @ w) / (4 * b) * r2 for w in W]
    if name == "W1":
        return [kern(0.5 * comm(Psi, w)) * r2 for w in W]
    raise ValueError


def zs_of(name, d_vac, d_tree, p, rigid=False):
    if name == "W2D":
        a = cand("W2", d_vac, p, rigid); b = cand("W2", d_tree, p, rigid)
        return [ai - bi for ai, bi in zip(a, b)]
    return cand(name, d_vac, p, rigid)


print("\nTests A, B, C je Kandidat (Hauptfall: nu-Feld, Kern bei 45 Grad, Gegenueber-Regel, Feld zuerst)")
summary = {}
inwin = []
SETUPS = [("nu", dnu, np.pi / 6), ("e", de, np.pi / 12)]
for sect, dv, dt in SETUPS:
    for rigid in (False, True):
        for orient in ("gegenueber", "andere"):
            main = (sect == "nu" and not rigid and orient == "gegenueber")
            hdr = f"[{sect}, Kern {'starr' if rigid else '45'}, {orient}]"
            for name in ("W2", "W1", "W2D"):
                zs = zs_of(name, dv, dt, p, rigid)
                P = place(zs, orient)
                a, kap, f, uml = ganti(P)
                ad = np.degrees(a); adm_ = (ad + 360) % 360 - 180
                Bp = -40 <= ad <= -18; Bm = -40 <= adm_ <= -18
                line = f"  {hdr:34s} {name:3s}: z = [{', '.join(f'{c:+.5f}' for c in zs)}]  f_anti {f:.6f}, Umlauf {uml:+.5f}, a = {ad:+8.3f} (gegen: {adm_:+8.3f}), kappa {kap:.6f}"
                print(line)
                if main or (sect == "nu" and Bp | Bm):
                    if Bp or Bm:
                        aw = a if Bp else np.radians(adm_)
                        ks = kstar(aw)
                        rat = kap / ks if ks else np.nan
                        print(f"      -> B erfuellt {'ohne' if Bp else 'nur mit'} Vorzeichenwechsel (c2 bzw. Reihenfolge); kappa*(a_W) = {ks:.6f}; kappa_W/kappa* = {rat:.4f}"
                              f" ({100*(rat-1):+.2f} %), mit Faktor 2/3: {2*rat/3:.4f} ({100*(2*rat/3-1):+.2f} %) [nachtraeglich]")
                        if main: inwin.append((name, aw, ks, kap, Bp))
                    elif main:
                        print(f"      -> B nicht erfuellt (weder a noch a+180 im Fenster)")
                    if main:
                        Cok = Bp and abs(kap / kstar(a) - 1) < 0.05 if Bp else False
                        summary[name] = (Bp, Bm, Cok, f)

# ------------------------------------------------------------------ B2: volle Sedenionen-Form, 200 Richtungen
print("\nB2 (blind): 200 zufaellige p; Streuung von a_W und kappa_W je Kandidat (Hauptfall)")
for name in ("W2", "W1", "W2D"):
    aa, kk, ff = [], [], []
    for _ in range(200):
        pp = rng.normal(size=7); pp /= np.linalg.norm(pp)
        a, kap, f, _ = ganti(place(zs_of(name, dnu, np.pi / 6, pp)))
        aa.append(np.degrees(a)); kk.append(kap); ff.append(f)
    print(f"  {name:3s}: a_W {np.mean(aa):+.6f} +- {np.ptp(aa):.1e} (Spannweite), kappa_W {np.mean(kk):.6f} +- {np.ptp(kk):.1e}, f_anti min {min(ff):.9f}")
# nicht-normierte Richtung (p nicht Einheitsvektor) als Kontrolle
pp = 1.7 * p
print(f"  Kontrolle |p| = 1,7 (Feld nicht mehr Einheitsnorm): W2 a = {np.degrees(ganti(place(zs_of('W2', dnu, np.pi/6, pp)))[0]):+.4f}")

# ------------------------------------------------------------------ B5: Kopie-Kopie-Block
print("\nB5 (blind): Kopie-Kopie-Block <w_k, A_nu w_l> in der Ladungsbasis -> Ortsbasis, Anteil in G_anti")
A = K2form(field(dnu, p)); W = copies(p)
Mcc = np.array([[W[k] @ A @ W[l] for l in range(3)] for k in range(3)]).astype(complex)
print(f"  Block (reell symmetrisch): {np.round(Mcc.real, 6).tolist()}")
D = m.Tb @ Mcc @ m.Tb.conj().T
DG = sum(ip(B, D) * B for B in m.G)
nDG = np.linalg.norm(DG)
fa = (ip(e1, DG) ** 2 + ip(e2, DG) ** 2) / nDG ** 2 if nDG > 1e-12 else np.nan
print(f"  |D| = {np.linalg.norm(D):.6f}, |D_G| = {nDG:.6f}, Anteil von D_G in G_anti = {fa:.6f}")

# ------------------------------------------------------------------ B3: volles Modell mit Regel (iv)
print("\nB3 (blind in den Zahlen): volles Modell mit Regel (iv) bei den Fensterwinkeln (Hauptfall)")
report("Referenz a = -30,00 (H252)", ks30 * dirn(np.radians(-30)))
for name, aw, ks, kap, Bp in inwin:
    report(f"{name:3s} a = {np.degrees(aw):+.2f}{'' if Bp else ' (Vz. gesetzt)'}", ks * dirn(aw))
    report(f"{name:3s} a = {np.degrees(aw):+.2f} mit kappa_W  ", kap * dirn(aw))
    report(f"{name:3s} a = {np.degrees(aw):+.2f} mit 2/3 kappa_W", 2 * kap / 3 * dirn(aw))

# ------------------------------------------------------------------ Urteil
print("\nUrteil nach Vorab:")
for k, (Bp, Bm, Cok, f) in summary.items():
    print(f"  {k:3s}: A (f_anti = 1) {abs(f-1) < 1e-9}, B ohne gesetztes Bit {Bp}, B mit gesetztem Bit {Bm}, C {Cok}")
W2B, W2Bm, W2C, _ = summary["W2"]
if W2B and W2C: v = "traegt"
elif W2B or W2C or summary["W1"][0] or summary["W1"][1] or summary["W2D"][0] or summary["W2D"][1]: v = "traegt teilweise"
else: v = "widerlegt"
w2v = "traegt" if (W2B and W2C) else ("traegt teilweise" if (W2B or W2C) else "widerlegt")
print(f"  K2 im Wortlaut (W2): {w2v}")
print(f"  Gesamt: {v}")
print("\nEnde k471.")
