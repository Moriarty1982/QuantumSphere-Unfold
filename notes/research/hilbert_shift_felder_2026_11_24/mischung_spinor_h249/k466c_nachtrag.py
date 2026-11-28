"""k466c (Nachtrag zu H249, nachtraeglich, nicht gewertet): Staerke-Regel 'K2-Anteil bleibt tan x' (kappa = tan x / cos a) bei a = -pi/6,
und Startwerte fuer die Wolfram-Gegenprobe. Aufruf aus diesem Ordner: python3 k466c_nachtrag.py > k466c_out.txt
"""
import numpy as np
src = open("k466_test_h249.py").read().split("# ------------------------------------------------------------------ Teil C")[0]
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
NK2 = np.linalg.norm(DIRS["K-2"])
def run(P):
    rho, delta, Ue = m.solve(P, X)
    rv, Un = eig_sorted(Nhat(np.pi / 6 - X, 1)); V = Ue.conj().T @ Un
    return rho, delta, V, rv
from k466_angles import angles
for lab, a, k in (("a = -pi/6, kappa = tan x (Modell ii)", -np.pi / 6, np.tan(X) * NK2),
                  ("a = -pi/6, kappa = tan x / cos a (K2-Anteil = tan x)", -np.pi / 6, np.tan(X) * NK2 / np.cos(np.pi / 6))):
    P = k * (np.cos(a) * e1 + np.sin(a) * e2)
    rho, delta, V, rv = run(P)
    s12, s23, s13, J, dl, a21, a31 = angles(V); zz = z(s12, s23, s13)
    mu2 = np.sqrt(DM31 / (rv[2] ** 4 - rv[0] ** 4)); mm = mu2 * rv ** 2 * 1e3
    print(f"{lab}:")
    print(f"   rho = {rho:.15f}, delta = {delta:.15f}")
    print(f"   sin2th13 = {s13:.5f} ({zz[0]:+.2f}s), sin2th12 = {s12:.5f} ({zz[1]:+.2f}s), sin2th23 = {s23:.5f} ({zz[2]:+.2f}s), delta_CP = {np.degrees(dl):+.2f} Grad")
    print(f"   m_bb (+++) = {abs(np.sum(V[0]**2*mm)):.3f} meV, m_bb (Vorzeichen) = {abs(np.sum(V[0]**2*mm*np.sign(rv))):.3f} meV, m_beta = {np.sqrt(np.sum(abs(V[0])**2*mm**2)):.3f} meV")
