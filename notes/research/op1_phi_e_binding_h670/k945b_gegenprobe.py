# -*- coding: utf-8 -*-
"""k945b - unabhaengige Gegenprobe zu k945 (H670): math + eigene Bisektion.

Wolfram Engine nicht aktiviert (wie H667 dokumentiert). Gegengeprueft: die vier
m_tau-Lesarten, d_sigma, scan_hits=0. Ausgabe k945b_out.txt.
Aufruf: python3 k945b_gegenprobe.py > k945b_out.txt
"""
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ME, MMU, MTAU = 0.51099895, 105.6583755, 1776.93
SMTAU = 0.09
Z3 = 0.0395773407
S_PHI = 1.6e-6
G_M = 0.2375329579659206643583771
G_T = math.log(2) / (math.pi * math.sqrt(3))
BW = math.log(3) / 2
G_W = (1 + BW ** 2) / (1 - BW ** 2) * G_T
BETA_Z = 0.5494056
G_Z = (1 + BETA_Z ** 2) / (1 - BETA_Z ** 2) * G_T
G_SELF = math.pi / 2 - 4 / 3
G_STAR = 6 * Z3


def ratios(r2, t):
    s = [1 + 2 * math.sqrt(r2) * math.cos(t + 2 * math.pi * i / 3) for i in range(3)]
    m = sorted(x * x for x in s)
    return [x / m[1] for x in m]


def mtau(gg):
    t = (math.pi / 4 - gg / 2) / 3
    f = lambda r: ratios(r, t)[0] - ME / MMU
    # Vorzeichenwechsel auf einem Gitter suchen, Wurzel naechst 0.5 (Start von k908) waehlen
    grid = [0.01 + 0.001 * i for i in range(3000)]
    roots = []
    for a, b in zip(grid, grid[1:]):
        if f(a) * f(b) <= 0:
            lo, hi = a, b
            flo = f(lo)
            for _ in range(100):
                mid = (lo + hi) / 2
                if flo * f(mid) <= 0:
                    hi = mid
                else:
                    lo, flo = mid, f(mid)
            roots.append((lo + hi) / 2)
    r2 = min(roots, key=lambda r: abs(r - 0.5))
    return ratios(r2, t)[2] * MMU


for name, gg in (("Z_count", G_Z), ("W", G_W), ("self", G_SELF), ("Z_meas", G_STAR)):
    mt = mtau(gg)
    z = (mt - MTAU) / SMTAU
    print("mtau_%s = %.10f  z = %.12f" % (name, mt, z))

x_gM = G_M / 6
d = abs(Z3 - x_gM) / S_PHI
print("x_gammaM = %.15f" % x_gM)
print("d_sigma = %.10f" % d)

reg = json.load(open(ROOT / 'qam/recipes/data/register_v5_16_0.json', encoding='utf-8'))
hits = 0
targets = [Z3, math.pi / 4 - G_M / 2]


def scan(obj):
    global hits
    if isinstance(obj, dict):
        for v in obj.values():
            scan(v)
    elif isinstance(obj, list):
        for v in obj:
            scan(v)
    elif isinstance(obj, str):
        for m in re.finditer(r'([0-9]+\.[0-9]+(?:e-?[0-9]+)?)', obj):
            v = float(m.group(1))
            if any(abs(v - t) < 1e-6 for t in targets):
                hits += 1


for m in reg['model_state']:
    if 'derived' in m['kind'].lower() or 'computed' in m['kind'].lower():
        scan(m)
for e in reg['entries']:
    scan(e.get('prediction', {}))
for nr in reg.get('not_registered', []):
    scan(nr)
print("scan_hits =", hits)
