# -*- coding: utf-8 -*-
"""k943b - unabhaengige Gegenprobe zu k943 (H668): math + Bisektion.

Wolfram Engine nicht aktiviert (wie H667 dokumentiert). Gegengeprueft: die drei
gamma-Wurzeln, gamma_L, beta_pair, |beta_pair - beta_sym| und ein fester
Stoerungs-Spotcheck (delta = 5e-4) je Regel. Ausgabe k943b_out.txt.
Aufruf: python3 k943b_gegenprobe.py > k943b_out.txt
"""
import math

NJ = 2000
A = [math.sqrt(n / 2 * (n / 2 + 1)) for n in range(1, NJ + 1)]


def gam_count(weight, area=None):
    ar = area if area is not None else A
    def f(g):
        s = 0.0
        for n in range(1, NJ + 1):
            s += weight(n) * math.exp(-2 * math.pi * g * ar[n - 1])
        return s - 1.0
    lo, hi = 0.05, 0.6
    flo = f(lo)
    for _ in range(200):
        mid = (lo + hi) / 2
        if flo * f(mid) <= 0:
            hi = mid
        else:
            lo, flo = mid, f(mid)
    return (lo + hi) / 2


g_M = gam_count(lambda n: 2.0)
g_P = gam_count(lambda n: n + 1.0)


def g_T(area=None):
    a0 = (area[0] if area else A[0])
    lo, hi = 0.05, 0.6
    flo = 2 * math.exp(-2 * math.pi * lo * a0) - 1
    for _ in range(200):
        mid = (lo + hi) / 2
        if flo * (2 * math.exp(-2 * math.pi * mid * a0) - 1) <= 0:
            hi = mid
        else:
            lo, flo = mid, 2 * math.exp(-2 * math.pi * mid * a0) - 1
    return (lo + hi) / 2


g_T_root = g_T()
gamL = g_M / g_T_root
beta_pair = math.sqrt((gamL - 1) / (gamL + 1))
beta_sym = 0.5494056
print("gamma_M_DL_M = %.30f" % g_M)
print("gamma_T_ABCK = %.30f" % g_T_root)
print("gamma_P_Casimir = %.30f" % g_P)
print("gamma_L = %.30f" % gamL)
print("beta_pair = %.25f" % beta_pair)
print("abs_beta_diff = %.15e" % abs(beta_pair - beta_sym))

# Spotcheck Stoerung delta = 5e-4
d = 5e-4
Ap = [a * (1 + d) for a in A]
r_M = gam_count(lambda n: 2.0, Ap)
r_T = g_T(Ap)
r_P = gam_count(lambda n: n + 1.0, Ap)
print("spot_delta = 0.0005")
print("gamma_M_pert = %.30f" % r_M)
print("gamma_T_pert = %.30f" % r_T)
print("gamma_P_pert = %.30f" % r_P)
