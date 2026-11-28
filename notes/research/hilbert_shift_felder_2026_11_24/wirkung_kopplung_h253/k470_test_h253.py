"""k470 (Test H253): Wirkung mit Kommutator-Kopplung der Sektorfelder. Vorab: Vorab_H253_Wirkung_Kopplung.md (Commit d33b77b).
Maschinerie k463/k466 unveraendert eingebunden (wie k469). Aufruf aus diesem Ordner: python3 k470_test_h253.py > k470_out.txt
"""
import os, sys, io, contextlib
import numpy as np
from scipy.optimize import brentq, minimize_scalar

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
C = m.k370["C"]
NK2 = np.linalg.norm(DIRS["K-2"])
ip = lambda A, B: np.real(np.trace(A.conj().T @ B))
N = Nhat(np.pi / 6 - X, 1).astype(complex)
rv, Un = eig_sorted(N.real)
G, Gs = m.G, m.G_sym
Ga = [e1, e2]
dirn = lambda a: np.cos(a) * e1 + np.sin(a) * e2
comm = lambda A, B: A @ B - B @ A


def proj(D, B): return sum(ip(Bi, D) * Bi for Bi in B)


def V1(A): return np.linalg.norm(comm(A, N)) ** 2
def V2(A): return np.linalg.norm(comm(A @ A, N @ N)) ** 2
def grad1(A): return 2 * comm(N, comm(N, A))
def grad2(A):
    N2 = N @ N; Y = comm(N2, comm(A @ A, N2)); return -2 * (A @ Y + Y @ A)


def run(P):
    s = m.solve(P, X)
    if s is None: return None
    rho, delta, Ue = s
    return rho, delta, Ue.conj().T @ Un


def s13(P):
    r = run(P); return None if r is None else abs(r[2][0, 2]) ** 2


def Vfit(V, P):
    r = run(P)
    if r is None: return np.nan
    return V(C(r[0], r[1]) + P)


print("=" * 110)
print("H253 (k470)  Wirkung mit Kommutator-Kopplung V = ||[M_e, M_nu]||^2 (W1) bzw. ||[M_e^2, M_nu^2]||^2 (W2)")
print("=" * 110)
rho0, d0, _ = run(0 * e1)
A0 = C(rho0, d0)
print(f"Ausgangspunkt (P = 0, Massen gefittet): rho = {rho0:.6f}, delta_e = {np.degrees(d0):.4f} Grad")
s13_207 = s13(np.tan(X) * NK2 * e1)
print(f"H207-Wert sin2th13 = {s13_207:.6f}")

summary = {}
for name, V, grad in (("W1", V1, grad1), ("W2", V2, grad2)):
    print(f"\n---------------- Variante {name} ----------------")
    g = grad(A0)
    # Kontrolle des analytischen Gradienten durch zentrale Differenz entlang zufaelliger hermitescher Richtung
    rng = np.random.default_rng(470)
    H = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); H = (H + H.conj().T) / 2
    fd = (V(A0 + 1e-6 * H) - V(A0 - 1e-6 * H)) / 2e-6
    print(f"  Gradientenkontrolle: analytisch {ip(g, H):+.8e}, Differenz {fd:+.8e}")
    D = -g
    DG = proj(D, G); Da = proj(D, Ga); Ds = proj(D, Gs)
    nD, nG = np.linalg.norm(D), np.linalg.norm(DG)
    f_out = 1 - nG ** 2 / nD ** 2
    f_anti = np.linalg.norm(Da) ** 2 / nG ** 2; f_sym = np.linalg.norm(Ds) ** 2 / nG ** 2
    print(f"  Teil A: |D| = {nD:.6f}; Anteil ausserhalb G (neutral, im Fit aufgefangen) = {f_out:.4f}; in G: f_anti = {f_anti:.4f}, Rest in G (T-gerade) = {1-f_anti:.4f}")
    print(f"          (Bericht: |Projektion auf die Liste G_sym aus k463|^2/|D_G|^2 = {f_sym:.4f}; diese Liste liegt nicht ganz in G, daher nicht verwendet)")
    A_ok = f_anti >= 0.9
    print(f"  Kriterium A (f_anti >= 0,9): {'erfuellt' if A_ok else 'nicht erfuellt'}")
    aW = np.arctan2(ip(e2, Da), ip(e1, Da))
    dist = lambda t: abs((np.degrees(aW) - t + 180) % 360 - 180)
    B_ok = -40 <= np.degrees(aW) <= -18
    print(f"  Teil B: a_W = {np.degrees(aW):+.4f} Grad; Abstand zu -27,73: {dist(-27.73):.2f}, zu -30: {dist(-30):.2f}; "
          f"Kriterium B (Fenster [-40, -18]): {'erfuellt' if B_ok else 'nicht erfuellt'}")
    # Teil C: Linienminimum entlang X(a_W) mit Massenfit
    Xw = dirn(aW)
    ks = np.linspace(0.0, 0.6, 121); vs = []; rhos = []
    for k in ks:
        rr_ = run(k * Xw)
        if rr_ is None or (rhos and abs(rr_[0] - rhos[-1]) > 0.01): break   # Ende des stetigen Fit-Zweigs
        rhos.append(rr_[0]); vs.append(V(C(rr_[0], rr_[1]) + k * Xw))
    k_end = ks[len(vs) - 1]; ks = ks[:len(vs)]; vs = np.array(vs); fin = np.isfinite(vs)
    print(f"  Teil C: stetiger Fit-Zweig ab kappa = 0 reicht bis kappa = {k_end:.3f} (danach Sprung von rho bzw. kein Fit)")
    i0 = int(np.nanargmin(np.where(fin, vs, np.inf)))
    mono = bool(np.all(np.diff(vs) < 0))
    print(f"          V(0) = {vs[0]:.6e}, Minimum auf dem Zweig bei kappa = {ks[i0]:.3f}, V = {vs[i0]:.6e}; V monoton fallend: {mono}")
    if i0 == len(ks) - 1: print("          -> kein inneres Minimum: V faellt bis zum Zweigende; kappa_W = Zweigende (kein stationaerer Punkt)")
    lo, hi = ks[max(i0 - 1, 0)], ks[min(i0 + 1, len(ks) - 1)]
    if 0 < i0 < len(ks) - 1 and fin[i0 - 1] and fin[i0 + 1]:
        r = minimize_scalar(lambda k: Vfit(V, k * Xw), bounds=(lo, hi), method="bounded", options={"xatol": 1e-10})
        kW = r.x
    else:
        kW = ks[i0]
    # kappa*(a_W)
    f = lambda k: s13(k * Xw) - s13_207
    grid = np.linspace(0.005, 0.3, 60); kst = None; prev = None
    for k in grid:
        v = f(k) if s13(k * Xw) is not None else np.nan
        if prev is not None and np.isfinite(v) and np.isfinite(prev[1]) and prev[1] * v < 0:
            kst = brentq(f, prev[0], k, xtol=1e-12); break
        prev = (k, v)
    print(f"  kappa_W = {kW:.6f};  kappa*(a_W) = {kst if kst is None else round(kst, 6)};  kappa_H207 = {np.tan(X)*NK2:.6f}")
    C_ok = kst is not None and abs(kW / kst - 1) < 0.05
    print(f"  Kriterium C (|kappa_W/kappa* - 1| < 5 %): " + (f"{100*(kW/kst-1):+.2f} % -> {'erfuellt' if C_ok else 'nicht erfuellt'}" if kst else "kappa* nicht gefunden -> nicht erfuellt"))
    for lab, P in (("(a_W, kappa_W)", kW * Xw), ("(a_W, kappa*)", (kst or 0) * Xw)):
        rr = run(P)
        if rr is None or np.linalg.norm(P) == 0: print(f"    {lab}: kein Massenfit / leer"); continue
        S12, S23, S13, J, dl, a21, a31 = angles(rr[2]); zz = z(S12, S23, S13)
        print(f"    {lab:16s}: th13 {S13:.5f} ({zz[0]:+.2f}s), th12 {S12:.5f} ({zz[1]:+.2f}s), th23 {S23:.5f} ({zz[2]:+.2f}s), dCP {np.degrees(dl):+.2f}, J {J:+.5f}, rho {rr[0]:.5f}")
    am = (np.degrees(aW) + 360) % 360 - 180
    print(f"  Kontrolle Vorzeichen von lambda (abstossende Kopplung, Richtung -D): a = {am:+.4f} Grad, im Fenster: {-40 <= am <= -18}")
    # Kontrolle: volle Richtung in G
    XG = DG / nG
    ks2 = np.linspace(0.0, 0.6, 61); vs2 = np.array([Vfit(V, k * XG) for k in ks2]); fin2 = np.isfinite(vs2)
    j0 = int(np.nanargmin(np.where(fin2, vs2, np.inf)))
    kG = ks2[j0]
    if 0 < j0 < len(ks2) - 1 and fin2[j0 - 1] and fin2[j0 + 1]:
        kG = minimize_scalar(lambda k: Vfit(V, k * XG), bounds=(ks2[j0 - 1], ks2[j0 + 1]), method="bounded", options={"xatol": 1e-10}).x
    rr = run(kG * XG)
    if rr is not None and kG > 0:
        S12, S23, S13, J, dl, a21, a31 = angles(rr[2]); zz = z(S12, S23, S13)
        print(f"  Kontrolle volle Richtung in G: kappa = {kG:.5f}: th13 {S13:.5f} ({zz[0]:+.2f}s), th12 {S12:.5f} ({zz[1]:+.2f}s), th23 {S23:.5f} ({zz[2]:+.2f}s), dCP {np.degrees(dl):+.2f}")
    else:
        print(f"  Kontrolle volle Richtung in G: Minimum bei kappa = {kG:.5f} (Rand oder ohne Massenfit)")
    n_ok = sum([A_ok, B_ok, C_ok])
    v = "traegt" if n_ok == 3 else ("traegt teilweise" if n_ok >= 1 else "widerlegt")
    summary[name] = (v, A_ok, B_ok, C_ok)
    print(f"  Urteil {name}: A {A_ok}, B {B_ok}, C {C_ok} -> {v}")

print("\nUrteil nach Vorab:")
order = {"traegt": 2, "traegt teilweise": 1, "widerlegt": 0}
best = max(summary, key=lambda k: order[summary[k][0]])
for k, (v, *_ ) in summary.items(): print(f"  {k}: {v}")
print(f"  Gesamt (bessere Variante {best}): {summary[best][0]}")
print("\nEnde k470.")
