"""k757 (H525): Definiert der OP5-Drei-Moden-Lauf am de-Sitter-Augenblick eine Masse? i u' = [M + C/t^3] u, a^3 = J/t."""
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
c3 = 3 * np.sqrt(3) / 2; MU = 0.7500907; F = MU / c3; LO, HI = 0.7498, 0.7504
print(f"Ziel mu = {MU}, noetiger Anteil f = {F:.6f}, Fenster f in [{LO/c3:.6f}, {HI/c3:.6f}]")

print("\n== K1/K2 exakt am Original (t = 1/2)")
M = sp.Matrix([[0, -sp.I, 0], [sp.I, 0, 0], [0, 0, 0]]); C = sp.diag(1, -1, 0) / 4; t0 = sp.Rational(1, 2)
u1 = sp.Matrix([2, -1 + sp.I, 0]) / sp.sqrt(6)
Hm = M + C / t0**3; ud = -sp.I * Hm * u1; udd = -sp.I * ((-3 * C / t0**4) * u1 + Hm * ud)
re = lambda x: sp.simplify(sp.re(sp.expand(x)))
J = re((u1.H * C * u1)[0]); Jd = 2 * re((u1.H * C * ud)[0]); Jdd = 2 * (re((ud.H * C * ud)[0]) + re((u1.H * C * udd)[0]))
H = (Jd / J - 1 / t0) / 3; Hd = (Jdd / J - (Jd / J)**2 + 1 / t0**2) / 3
EM = re((u1.H * M * u1)[0]); EC = re((u1.H * (C / t0**3) * u1)[0])
print("J, J', J'' =", J, Jd, Jdd, "; H =", H, "; Hdot =", Hd, "; Omega_m = -2Hdot/(3H^2) =", -2 * Hd / (3 * H**2))
print("E_M =", EM, " E_C =", EC, " E =", EM + EC, " 3H^2 =", 3 * H**2)
cands = {"Besetzung Mode 2 in u1": sp.Rational(1, 3), "Besetzung Mode 2, beide Spalten": sp.Rational(1, 6), "J": J, "E_M/E": EM / (EM + EC), "Omega_m (K1)": -2 * Hd / (3 * H**2)}
for k, f in cands.items():
    mu = c3 * float(f); print(f"  {k:32s} f = {str(f):5s} mu = {mu:.5f}  Treffer: {LO <= mu <= HI}")

print("\n== K3 Zeit im Original (blind)")
Mn = np.array([[0, -1j, 0], [1j, 0, 0], [0, 0, 0]]); Cn = np.diag([1, -1, 0]) / 4
def rhs(t, u): return -1j * (Mn + Cn / t**3) @ u
def obs(t, u):
    Hm = Mn + Cn / t**3; ud = -1j * Hm @ u; udd = -1j * ((-3 * Cn / t**4) @ u + Hm @ ud)
    J = np.real(u.conj() @ Cn @ u); Jd = 2 * np.real(u.conj() @ Cn @ ud); Jdd = 2 * np.real(ud.conj() @ Cn @ ud + u.conj() @ Cn @ udd)
    H = (Jd / J - 1 / t) / 3; Hd = (Jdd / J - (Jd / J)**2 + 1 / t**2) / 3
    return J, H, Hd
u0 = np.array([2, -1 + 1j, 0]) / np.sqrt(6)
sol = solve_ivp(rhs, (0.5, 1.2), u0, rtol=1e-12, atol=1e-13, dense_output=True)
def q(t):
    J, H, Hd = obs(t, sol.sol(t)); Om = -2 * Hd / (3 * H**2); return J, H, Hd, Om
def root(fn, a, b, n=20000):
    ts = np.linspace(a, b, n); v = np.array([fn(t) for t in ts]); out = []
    for i in range(n - 1):
        if np.isfinite(v[i]) and np.isfinite(v[i + 1]) and v[i] * v[i + 1] < 0 and abs(v[i] - v[i + 1]) < 50: out.append(brentq(fn, ts[i], ts[i + 1], xtol=1e-14))
    return out
tH0 = root(lambda t: q(t)[1], 0.5, 1.2)
tend = tH0[0] if tH0 else 1.2
print("Ende der Expansion (H = 0, zugleich Maximum von a): t =", tH0)
w = lambda t: -1 + q(t)[3]
tacc = root(lambda t: w(t) + 1 / 3, 0.5001, tend - 1e-6); tw0 = root(lambda t: w(t), 0.5001, tend - 1e-6)
print("w_eff = -1/3 bei t =", tacc, "; w_eff = 0 bei t =", tw0)
special = {"w=-1/3": tacc, "w=0": tw0, "H=0": tH0}
mu1 = lambda t: c3 * q(t)[3] - MU
def mu2(t):
    Om = q(t)[3]; return c3 * Om * np.sqrt(1 - Om) - MU if Om < 1 else np.nan
for name, fn in (("mu1 = (3 sqrt3/2) Omega_m", mu1), ("mu2 = (3 sqrt3/2) Omega_m sqrt(1 - Omega_m)", mu2)):
    for ts in root(fn, 0.5001, tend - 1e-6):
        J, H, Hd, Om = q(ts); hit = any(abs(ts - s) / s < 1e-3 for v in special.values() for s in v)
        print(f"  {name}: t* = {ts:.8f}  Omega_m = {Om:.6f}  w_eff = {-1 + Om:.6f}  H = {H:.6f}  J = {J:.6f}  ausgezeichnet: {hit}")
for t in (0.5, 0.51, 0.52, 0.55, 0.6):
    J, H, Hd, Om = q(t); print(f"  Verlauf t = {t:.2f}: H = {H:.6f}  Omega_m = {Om:.6f}  w_eff = {-1 + Om:.6f}")

print("\n== K4 Kurve Hdot = 0 der Familie bei t0 = 1/2: tan 2chi = 2 sin(phi)/cos^2(phi)  (blind)")
def fam(phi):
    t2 = 2 * np.sin(phi) / np.cos(phi)**2; x2 = np.arctan(t2)       # 2 chi in (0, pi/2) fuer t2 > 0
    c, s = np.cos(x2), np.sin(x2); chi = x2 / 2
    H = (-2 * s * np.cos(phi) / c - 2) / 3; EM = s * np.sin(phi); E = EM + 2 * c
    return dict(H=H, E=E, occ=np.sin(chi)**2, occ2=np.sin(chi)**2 / 2, J=c / 4, eM=EM / E)
ph = np.linspace(1e-4, np.pi - 1e-4, 200001); ph = ph[np.abs(ph - np.pi / 2) > 1e-3]
vals = {k: np.array([fam(p)[k] for p in ph]) for k in ("H", "E", "occ", "occ2", "J", "eM")}
ext = {}
for k in ("H", "E"):
    d = np.diff(vals[k]); idx = [i for i in range(len(d) - 1) if d[i] * d[i + 1] < 0 and abs(ph[i + 1] - np.pi / 2) > 0.01]
    ext[k] = [ph[i + 1] for i in idx]
hz = [ph[i] for i in range(len(ph) - 1) if vals["H"][i] * vals["H"][i + 1] < 0 and abs(vals["H"][i] - vals["H"][i + 1]) < 1]
print("ausgezeichnete Punkte: Original phi = 3pi/4 =", 3 * np.pi / 4, "; Extrema H:", ext["H"], "; Extrema E:", ext["E"], "; H = 0:", hz)
spec = [3 * np.pi / 4] + ext["H"] + ext["E"] + hz
print("am Original: ", {k: round(float(v), 6) for k, v in fam(3 * np.pi / 4).items()})
nh = 0
for k in ("occ", "occ2", "J", "eM"):
    v = vals[k] - F; found = [ph[i] for i in range(len(ph) - 1) if v[i] * v[i + 1] < 0 and abs(v[i] - v[i + 1]) < 0.1]
    if not found: print(f"  {k}: f = {F:.5f} wird auf der Kurve nicht angenommen (Bereich {vals[k].min():.4f} bis {vals[k].max():.4f})")
    for p in found:
        hit = any(abs(p - s) / s < 1e-3 for s in spec); nh += hit
        print(f"  {k}: f = {F:.5f} bei phi = {p:.6f} ({p/np.pi:.5f} pi), H = {fam(p)['H']:.5f}, E = {fam(p)['E']:.5f}; ausgezeichnet: {hit}")
print("Treffer K4:", nh)
