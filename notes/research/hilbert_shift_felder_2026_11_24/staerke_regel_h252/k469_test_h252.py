"""k469 (Test H252): Stärke-Regel kappa = tan x / cos a aus H207? Vorab: Vorab_H252_Staerke_Regel.md (Commit 3d3377d).
Maschinerie k463/k466 unveraendert eingebunden. Aufruf aus diesem Ordner: python3 k469_test_h252.py > k469_out.txt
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
rng = np.random.default_rng(469)
rv, Un = eig_sorted(Nhat(np.pi / 6 - X, 1))


def run(P):
    s = m.solve(P, X)
    if s is None: return None
    rho, delta, Ue = s
    return rho, Ue.conj().T @ Un


def s13(P):
    r = run(P); return None if r is None else abs(r[1][0, 2]) ** 2


print("=" * 110)
print("H252 (k469)  Staerke-Regel kappa = tan x / cos a")
print("=" * 110)

# ------------------------------------------------------------------ Teil A
print("\nTeil A (blind): theta13-Antwort erster Ordnung")
s0 = s13(0 * e1)
print(f"  Abweichung von der Vorab-Annahme: ohne Stoerung ist sin2th13 = {s0:.6f} != 0 (TM1-Baum mit Versatz x, b ~ sqrt x, H249 N2).")
print("  Die Vorab-Groesse 'U_e3 = O(eps)' ist damit falsch angesetzt; gemessen wird stattdessen die erste Ordnung der Aenderung:")
print("  s13(eps D) = s0 + g(D) eps + h(D) eps^2 + ..., g aus zentraler Differenz bei eps = +-1e-3, h aus +-1e-2.")
def gh(D):
    D = D / np.linalg.norm(D)
    sp, sm = s13(1e-3 * D), s13(-1e-3 * D); Sp, Sm = s13(1e-2 * D), s13(-1e-2 * D)
    return (sp - sm) / 2e-3, (Sp + Sm - 2 * s0) / 2e-4
gK, hK = gh(e1); gE, hE = gh(e2)
ratio = abs(gE / gK)
print(f"  K2: g = {gK:+.6f}, h = {hK:+.4f};  e2: g = {gE:+.6f}, h = {hE:+.4f}")
print(f"  A1 |g(e2)/g(K2)| = {ratio:.4f}  (Schwelle 0,05);  A2 Kreuzterm (Mischrichtung): ", end="")
gP, hP = gh((e1 + e2) / np.sqrt(2)); print(f"g((K2+e2)/sqrt2) = {gP:+.6f} vs (gK+gE)/sqrt2 = {(gK+gE)/np.sqrt(2):+.6f} (linear additiv)")
for nm in ("K+", "K-1", "K-2"):
    g_, h_ = gh(DIRS[nm]); print(f"  Basisrichtung {nm:4s}: g = {g_:+.6f}, h = {h_:+.4f}, g/g(K2) = {g_/gK:+.4f}")
G = m.G
K2n = e1 / np.linalg.norm(e1)
rr = []
for _ in range(200):
    c = rng.normal(size=len(G)); D = sum(ci * Bi for ci, Bi in zip(c, G)); D = D - ip(K2n, D) * K2n
    rr.append(abs(gh(D)[0] / gK))
rr = np.array(rr)
print(f"  Zufallskontrolle (200 Richtungen in G senkrecht zu K2): |g/g(K2)| Median {np.median(rr):.3f}, 5%-Quantil {np.quantile(rr, 0.05):.4f}, "
      f"Minimum {rr.min():.4f};  Anteil <= e2-Wert: {np.mean(rr <= ratio):.3f}")
print(f"  Bei kappa = 0,056 entlang e2 allein: s13 = {s13(0.056*e2/np.linalg.norm(e2)):.5f} (Aenderung {s13(0.056*e2/np.linalg.norm(e2))-s0:+.5f}); entlang K2: {s13(0.056*K2n)-s0:+.5f}")

# ------------------------------------------------------------------ Teil B
print("\nTeil B (blind): kappa*(a) mit sin2th13 = H207-Wert")
s13_207 = s13(np.tan(X) * NK2 * e1)
print(f"  H207 (a = 0, kappa = tan x |K-2|): sin2th13 = {s13_207:.6f}")
dirn = lambda a: np.cos(a) * e1 + np.sin(a) * e2
res = {}
for lab, adeg in (("a = -30", -30.0), ("a = -27,73 (-delta_nu)", -np.degrees(np.pi / 6 - X))):
    a = np.radians(adeg); kiii = np.tan(X) * NK2 / np.cos(a)
    f = lambda k: s13(k * dirn(a)) - s13_207
    ks = brentq(f, 0.8 * kiii, 1.2 * kiii, xtol=1e-12)
    res[lab] = (a, ks, kiii)
    print(f"  {lab:24s}: kappa* = {ks:.6f}, kappa_iii = {kiii:.6f}, kappa_ii = {np.tan(X)*NK2:.6f};  kappa*/kappa_iii - 1 = {100*(ks/kiii-1):+.3f} %")
    print(f"     K2-Anteil von kappa* = {ks*np.cos(a)/NK2:.6f} (tan x = {np.tan(X):.6f}); e2-Anteil = {ks*np.sin(a)/NK2:+.6f} (tan x tan a = {np.tan(X)*np.tan(a):+.6f})")

# ------------------------------------------------------------------ Teil C
print("\nTeil C (blind in den Zahlen): Regel (iv) kappa = kappa*(a)")
mu2 = np.sqrt(DM31 / (rv[2] ** 4 - rv[0] ** 4)); mm = mu2 * rv ** 2 * 1e3
for lab, (a, ks, kiii) in res.items():
    for rule, k in (("iv", ks), ("iii", kiii)):
        rho, V = run(k * dirn(a))
        S12, S23, S13, J, dl, a21, a31 = angles(V); zz = z(S12, S23, S13)
        mb = [abs(np.sum(V[0] ** 2 * mm)), abs(np.sum(V[0] ** 2 * mm * np.sign(rv)))]
        print(f"  {lab:24s} Regel {rule:3s}: th13 {S13:.5f} ({zz[0]:+.2f}s), th12 {S12:.5f} ({zz[1]:+.2f}s), th23 {S23:.5f} ({zz[2]:+.2f}s), "
              f"dCP {np.degrees(dl):+.2f}, J {J:+.5f}, m_bb {mb[0]:.3f}/{mb[1]:.3f} meV, rho {rho:.5f}")

# ------------------------------------------------------------------ Urteil
print("\nUrteil nach Vorab:")
dev = max(abs(ks / kiii - 1) for (a, ks, kiii) in res.values())
if ratio < 0.05 and dev < 0.01: v = "traegt"
elif dev < 0.01: v = "traegt teilweise"
elif dev < 0.03: v = "traegt teilweise (grob)"
else: v = "widerlegt"
print(f"  |g(e2)/g(K2)| = {ratio:.4f} (Schwelle 0,05), max |kappa*/kappa_iii - 1| = {100*dev:.3f} % (Schwellen 1 %, 3 %)  ->  {v}")
print("\nEnde k469.")
