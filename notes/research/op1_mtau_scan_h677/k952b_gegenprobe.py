#!/usr/bin/env python3
# k952b: unabhaengige Gegenprobe zu k952 (H677). Wolfram Engine nicht aktiviert;
# float + eigene Bisektion, eigene Registersammlung.
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')
ME = 0.51099895; MMU = 105.6583755; MTAU = 1776.93; SMTAU = 0.09
GT = math.log(2) / (math.pi * math.sqrt(3))
BETA_SYM = 0.5494056410

def gL(b): return (1 + b * b) / (1 - b * b)
def ratios(r2, t):
    s = [1 + 2 * math.sqrt(r2) * math.cos(t + 2 * math.pi * i / 3) for i in range(3)]
    m = sorted(x * x for x in s)
    return [x / m[1] for x in m]

def mtau(b):
    gg = gL(b) * GT
    t = (math.pi / 4 - gg / 2) / 3
    f = lambda r: ratios(r, t)[0] - ME / MMU
    grid = [0.3 + i * 1e-3 for i in range(701)]
    best = None
    for i in range(len(grid) - 1):
        if (f(grid[i]) < 0) != (f(grid[i + 1]) < 0):
            d = abs(0.5 * (grid[i] + grid[i + 1]) - 0.5)
            if best is None or d < best[0]: best = (d, grid[i], grid[i + 1])
    lo, hi = best[1], best[2]; flo = f(lo)
    for _ in range(300):
        mid = 0.5 * (lo + hi)
        if (f(mid) < 0) == (flo < 0): lo = mid
        else: hi = mid
    return ratios(0.5 * (lo + hi), t)[2] * MMU

def zT(b): return (mtau(b) - MTAU) / SMTAU

def bisect(f, lo, hi, n=300):
    flo = f(lo)
    for _ in range(n):
        m = 0.5 * (lo + hi)
        if (f(m) < 0) == (flo < 0): lo = m
        else: hi = m
    return 0.5 * (lo + hi)

t_lo = bisect(lambda b: zT(b) - 2, 0.549, 0.550)
t_hi = bisect(lambda b: zT(b) + 2, 0.548, 0.550)
t_lo, t_hi = min(t_lo, t_hi), max(t_lo, t_hi)

reg = json.load(open(REG, encoding='utf-8'))
vals = []
def walk(o, path):
    if isinstance(o, dict):
        for k, v in o.items(): walk(v, path + '/' + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, path + f'[{i}]')
    elif isinstance(o, (int, float)) and not isinstance(o, bool):
        vals.append((path, float(o)))
    elif isinstance(o, str):
        try: vals.append((path, float(o)))
        except ValueError: pass
walk(reg, '')
in_c = [(p, v) for p, v in vals if t_lo <= v <= t_hi]
derived_in = [x for x in in_c if '/derived' in x[0]]
allv = [v for _, v in vals]
span = max(allv) - min(allv)
expected = len(allv) * (t_hi - t_lo) / span
fix = bisect(lambda b: b - 2 ** (1 - gL(b)), 0.54, 0.56)
dist = {"ln3/2": math.log(3) / 2, "Fixpunkt": fix, "2^(1-gamma_L)": 2 ** (1 - gL(BETA_SYM)),
        "beta_sym_Z1": BETA_SYM}
dist_in = [k for k, v in dist.items() if t_lo <= v <= t_hi]

out = {'t_lo': t_lo, 't_hi': t_hi, 'zT_beta_sym': zT(BETA_SYM), 'n_in_corridor': len(in_c),
       'n_derived_in': len(derived_in), 'dist_in': ','.join(dist_in), 'K1_expected': expected,
       'n_register_values': len(vals)}
for k, v in out.items(): print(f'{k} = {v!r}')
with open(os.path.join(HERE, 'k952b_out.txt'), 'w', encoding='utf-8') as f:
    for k, v in out.items(): f.write(f'{k} = {v!r}\n')

def spec(name, key, rel, abstol=0.0):
    return {'name': name,
            'main': {'path': 'k952_out.txt', 'pattern': rf'(?m)^{key} = ([0-9.eE+-]+)'},
            'cross': {'path': 'k952b_out.txt', 'pattern': rf'(?m)^{key} = (.+)'},
            'rel': str(rel), 'abs': str(abstol)}
vergleich = [
    spec('t_lo', 't_lo', '1e-12'),
    spec('t_hi', 't_hi', '1e-12'),
    spec('zT_beta_sym', 'zT_beta_sym', '1e-9'),
    spec('n_in_corridor', 'n_in_corridor', '0', 0),
    spec('n_derived_in', 'n_derived_in', '0', 0),
    spec('K1_expected', 'K1_expected', '0', 1e-4),
    {'name': 'dist_in', 'main': {'path': 'k952_out.txt', 'pattern': r'(?m)^dist_in = (.+)'},
     'cross': {'path': 'k952b_out.txt', 'pattern': r'(?m)^dist_in = (.+)'}, 'rel': '0', 'abs': '0'},
]
with open(os.path.join(HERE, 'vergleich.json'), 'w', encoding='utf-8') as f:
    json.dump(vergleich, f, indent=1, ensure_ascii=False)
print('vergleich.json geschrieben:', len(vergleich))
