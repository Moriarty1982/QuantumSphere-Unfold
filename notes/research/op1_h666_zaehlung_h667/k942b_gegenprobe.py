# -*- coding: utf-8 -*-
"""k942b - unabhaengige Gegenprobe zu k942 (H667): reines math-Modul + Bisektion.

Wolfram Engine ist in dieser Umgebung nicht aktiviert (wolframscript ohne
Activation Key), daher ist die Gegenprobe eine zweite, unabhaengige
Implementierung (math statt mpmath, Bisektion statt Anderson, c als float aus
Fraction). Ausgabe k942b_out.txt mit denselben Namen wie k942.
Aufruf: python3 k942b_gegenprobe.py > k942b_out.txt
"""
import math
from fractions import Fraction

tau0 = -2 * math.atan(3 / math.sqrt(2))
c = tau0 / (2 * math.pi)


def gam_count(weight):
    def f(g):
        s = 0.0
        for n in range(1, 2001):
            a = math.sqrt(n / 2 * (n / 2 + 1))
            s += weight(n) * math.exp(-2 * math.pi * g * a)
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


g_T = gam_count(lambda n: 2.0 if n == 1 else 0.0)
g_M = gam_count(lambda n: 2.0)
g_P = gam_count(lambda n: n + 1.0)
GAM = {"T": g_T, "M": g_M, "P": g_P}
print("gamma_T =", repr(g_T))
print("gamma_M =", repr(g_M))
print("gamma_P =", repr(g_P))


def F(k, s, cc, area_, g, rng, gam):
    D = k + s * cc
    e = s * cc
    x = 2 * math.pi * gam / D
    if area_ in ("A1", "A3"):
        q = math.exp(-x)
        S = math.exp(-x * abs(e)) + math.exp(-x * (1 + e)) / (1 - q)
        if rng == "Z":
            S += math.exp(-x * (1 - e)) / (1 - q)
        if area_ == "A3":
            S *= math.exp(-math.pi * gam)
        return g * S - 1
    N = int(math.ceil(80 / x)) + 2
    y = 2 * math.pi * gam
    S = 0.0
    for n in range(0, N):
        nu = abs(n + e) / D
        S += math.exp(-y * math.sqrt(nu * (nu + 1)))
    if rng == "Z":
        for n in range(1, N):
            nu = abs(-n + e) / D
            S += math.exp(-y * math.sqrt(nu * (nu + 1)))
    return g * S - 1


def bisect_root(s, cc, area_, g, rng, gam, a, b):
    fa = F(a, s, cc, area_, g, rng, gam)
    for _ in range(100):
        m = (a + b) / 2
        fm = F(m, s, cc, area_, g, rng, gam)
        if fa * fm <= 0:
            b = m
        else:
            a, fa = m, fm
    return (a + b) / 2


EQS = [(area_, g, rng, gn) for area_ in ("A1", "A2", "A3") for g in (1, 2) for rng in ("Z", "N0") for gn in ("T", "M", "P")]
grid = [0.5 + 0.005 * i for i in range(2301)]
allroots = {}
for eq in EQS:
    area_, g, rng, gn = eq
    gam = GAM[gn]
    for s in (1, -1):
        v = [F(k, s, c, area_, g, rng, gam) for k in grid]
        rl = []
        for i in range(len(grid) - 1):
            if (v[i] < 0) != (v[i + 1] < 0):
                rl.append(bisect_root(s, c, area_, g, rng, gam, grid[i], grid[i + 1]))
        allroots[(s, area_, g, rng, gn)] = rl

nroots = sum(len(v) for v in allroots.values())
print("n_roots =", nroots)

minD = 1.0
minEntry = ""
for key, rl in allroots.items():
    s, area_, g, rng, gn = key
    for r in rl:
        n = round(r)
        d = abs(r - n)
        tag = "kstar_s%s_%s_g%d_%s_%s" % ("p" if s == 1 else "m", area_, g, rng, gn)
        print("%s = %.30f" % (tag, r))
        if d < minD:
            minD = d
            minEntry = "s%+d_%s_g%d_%s_%s kstar=%.30f n=%d d=%.10f" % (s, area_, g, rng, gn, r, n, d)
print("min_dist_to_int = %.12f" % minD)
print("min_dist_entry =", minEntry)

minF4 = 1.0
for eq in EQS:
    area_, g, rng, gn = eq
    for s in (1, -1):
        v = abs(F(4.0, s, c, area_, g, rng, GAM[gn]))
        if v < minF4:
            minF4 = v
print("min_abs_F_at_k4 = %.12f" % minF4)
