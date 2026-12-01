"""k546c: Nachtrag zu H323 (nachtraeglich, nicht im Kriterium).  Wo verlaesst der Lauf G1 (beta^2 = Omega_M(z)) den Bereich,
in dem H102 eine Loesung hat (theta_e = 0 bei beta = 0,921941, H319), und wie gross sind die nicht begrenzten Registergroessen bei Oklo?
Aufruf: python k546c_nachtrag.py > k546c_out.txt"""
import math
import numpy as np
from scipy.optimize import brentq, minimize_scalar

BETA = 0.5494056410
OM0, OR = BETA ** 2, 9.1e-5
OL = 1 - OM0 - OR
ME, MMU = 0.51099895, 105.6583755
GS = math.log(2) / (math.pi * math.sqrt(3))
K3 = np.arange(3)
gL = lambda b: (1 + b * b) / (1 - b * b)
g1 = lambda z: math.sqrt(OM0 * (1 + z) ** 3 / (OM0 * (1 + z) ** 3 + OR * (1 + z) ** 4 + OL))


def ratios(r2, th):
    m = np.sort((1 + 2 * np.sqrt(r2) * np.cos(th + 2 * np.pi * K3 / 3)) ** 2)
    return m / m[1]


def mtau(b):
    th = (math.pi / 4 - gL(b) * GS / 2) / 3
    r2 = brentq(lambda r: ratios(r, th)[0] - ME / MMU, 0.49, 0.52, xtol=1e-15)
    return ratios(r2, th)[2] * MMU


zmax = minimize_scalar(lambda z: -g1(z), bounds=(1, 200), method="bounded", options={"xatol": 1e-9}).x
print(f"G1: groesstes beta = {g1(zmax):.6f} bei z = {zmax:.3f}")
zc = brentq(lambda z: g1(z) - 0.921941, 0, zmax)
print(f"G1 erreicht beta = 0,921941 (theta_e = 0, H102 ohne Loesung im Registerzweig) bei z = {zc:.4f}")
bo = 0.623997
print(f"Oklo (G1, beta = {bo}): m_W/m_Z = {gL(bo) / math.sqrt(1 + gL(bo) ** 2):.5f} (heute {gL(BETA) / math.sqrt(1 + gL(BETA) ** 2):.5f}); "
      f"sin^2 theta_W = {1 / (1 + gL(bo) ** 2):.5f} (heute {1 / (1 + gL(BETA) ** 2):.5f}); sin^2 theta_12 = {bo * bo / (1 - 0.02215):.4f} (heute 0,3087); "
      f"m_tau = {mtau(bo):.1f} MeV (heute {mtau(BETA):.1f})")
