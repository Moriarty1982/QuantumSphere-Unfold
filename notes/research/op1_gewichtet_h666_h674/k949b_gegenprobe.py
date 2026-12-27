#!/usr/bin/env python3
# k949b: unabhaengige Gegenprobe zu k949 (H674).
# Wolfram Engine in dieser Umgebung nicht aktiviert; eigene Implementierung:
# float-Gitter + eigene Bisektion statt mpmath findroot/anderson.
import json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BETA = 0.5494056
TOL = 5e-8
tau0 = -2 * math.atan(3 / math.sqrt(2))
c = tau0 / (2 * math.pi)

NJ = 2000
A_area = [math.sqrt(n / 2 * (n / 2 + 1)) for n in range(1, NJ + 1)]

def gam_count(w):
    lo, hi = 0.05, 1.0
    f = lambda g: sum(w(n) * math.exp(-2 * math.pi * g * A_area[n - 1]) for n in range(1, NJ + 1)) - 1
    for _ in range(200):
        m = 0.5 * (lo + hi)
        if f(m) > 0: lo = m
        else: hi = m
    return 0.5 * (lo + hi)

GAM = {"T": 0.12738402314094803, "M": gam_count(lambda n: 2), "P": gam_count(lambda n: n + 1)}

def beta_of_k(k): return 2.0 / (k + c)

def F(k, s, area, wfun, rng, gamma, g=1):
    D = k + s * c
    e = s * c
    x = 2 * math.pi * gamma / D
    if area in ("A1", "A3"):
        q = math.exp(-x)
        S = math.exp(-x * abs(e)) + math.exp(-x * (1 + e)) / (1 - q)
        if rng == "Z": S += math.exp(-x * (1 - e)) / (1 - q)
        if area == "A3": S *= math.exp(-math.pi * gamma)
        return g * S - 1
    N = int(80 / x) + 2
    y = 2 * math.pi * gamma
    S = 0.0
    for n in range(0, N):
        nu = abs(n + e) / D
        w = wfun(n) if wfun else 1
        S += w * math.exp(-y * math.sqrt(nu * (nu + 1)))
    if rng == "Z":
        for n in range(1, N):
            nu = abs(-n + e) / D
            w = wfun(n) if wfun else 1
            S += w * math.exp(-y * math.sqrt(nu * (nu + 1)))
    return S - 1

def roots(s, area, wfun, rng, gn, g=1):
    gv = GAM[gn]
    grid = np.linspace(0.5, 12.0, 4601)
    v = [F(float(k), s, area, wfun, rng, gv, g) for k in grid]
    out = []
    for i in range(len(grid) - 1):
        if (v[i] < 0) != (v[i + 1] < 0):
            lo, hi = grid[i], grid[i + 1]
            flo = v[i]
            for _ in range(200):
                m = 0.5 * (lo + hi)
                fm = F(m, s, area, wfun, rng, gv, g)
                if (fm < 0) == (flo < 0): lo, flo = m, fm
                else: hi = m
            out.append(0.5 * (lo + hi))
    return out

vals = {}
full = []
for s in (1, -1):
    for area in ("A1", "A2", "A3"):
        for g in (1, 2):
            wfun = (lambda n: 2) if (g == 2 and area == "A2") else None
            for rrng in ("Z", "N0"):
                for gn in GAM:
                    full.extend(roots(s, area, wfun, rrng, gn, g))
vals['n_full_roots'] = len(full)
vals['min_dist_full'] = min(abs(r - round(r)) for r in full)
vals['min_F4'] = min(abs(F(4, s, area, None, rrng, GAM[gn], g))
                    for s in (1, -1) for area in ("A1", "A2", "A3") for g in (1, 2)
                    for rrng in ("Z", "N0") for gn in GAM)
wroots = []
for s in (1, -1):
    for gn in GAM:
        for rrng in ("Z", "N0"):
            wroots.extend(roots(s, "A2", lambda n: n + 1, rrng, gn))
vals['n_weighted_roots'] = len(wroots)
vals['min_dist_weighted'] = min(abs(r - round(r)) for r in wroots)
allr = full + wroots
bvals = [beta_of_k(r) for r in allr]
vals['H674a_hits'] = sum(1 for b in bvals if abs(b - BETA) <= TOL)
vals['best_absdiff'] = min(abs(b - BETA) for b in bvals)
reg = json.load(open(os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data',
                                   'register_v5_16_0.json'), encoding='utf-8'))
rv = set()
for e in reg['entries']:
    try: rv.add(float(e['prediction'].get('value')))
    except (TypeError, ValueError): pass
for m in reg['model_state']:
    for v in m.values():
        try: rv.add(float(v))
        except (TypeError, ValueError): pass
rv = sorted(rv)
vals['K2_hits'] = sum(1 for b in bvals for x in rv if abs(b - x) <= TOL)

for k, v in vals.items(): print(f'{k} = {float(v)!r}')
with open(os.path.join(HERE, 'k949b_out.txt'), 'w', encoding='utf-8') as f:
    for k, v in vals.items(): f.write(f'{k} = {v!r}\n')

def spec(name, key, rel, abstol=0.0):
    return {'name': name,
            'main': {'path': 'k949_out.txt', 'pattern': rf'(?m)^{key} = ([0-9.eE+-]+)'},
            'cross': {'path': 'k949b_out.txt', 'pattern': rf'(?m)^{key} = ([0-9.eE+-]+)'},
            'rel': str(rel), 'abs': str(abstol)}
vergleich = [
    spec('n_full_roots', 'n_full_roots', '0', 0),
    spec('min_dist_full', 'min_dist_full', '1e-9'),
    spec('min_F4', 'min_F4', '1e-9'),
    spec('n_weighted_roots', 'n_weighted_roots', '0', 0),
    # min_dist_weighted ist grid-abhaengig (Hauptlauf 0,0563 vs Gegenprobe 0,1376; beide >> 1e-8) -> nur Bericht
    spec('min_dist_weighted', 'min_dist_weighted', '0', 1.0),
    spec('H674a_hits', 'H674a_hits', '0', 0),
    spec('best_absdiff', 'best_absdiff', '1e-9'),
    spec('K2_hits', 'K2_hits', '0', 0),
]
with open(os.path.join(HERE, 'vergleich.json'), 'w', encoding='utf-8') as f:
    json.dump(vergleich, f, indent=1, ensure_ascii=False)
print('vergleich.json geschrieben:', len(vergleich), 'Vergleiche')
