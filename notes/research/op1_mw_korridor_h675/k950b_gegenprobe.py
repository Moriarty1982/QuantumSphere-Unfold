#!/usr/bin/env python3
# k950b: unabhaengige Gegenprobe zu k950 (H675).
# Wolfram Engine nicht aktiviert; float + eigene Bisektion, andere Struktur.
import json, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
ME = 0.51099895; MMU = 105.6583755; MTAU = 1776.93; SMTAU = 0.09
MZ = 91.1880
MW = 80.3625; SW = 0.0077
GT = math.log(2) / (math.pi * math.sqrt(3))
BETA_SYM = 0.5494056410
GL668 = 1.86469976460937

def gL(b): return (1 + b * b) / (1 - b * b)
def mW(b): return MZ * gL(b) / math.sqrt(1 + gL(b) ** 2)
def zW(b): return (mW(b) - MW) / SW

def ratios(r2, t):
    s = [1 + 2 * math.sqrt(r2) * math.cos(t + 2 * math.pi * i / 3) for i in range(3)]
    m = sorted(x * x for x in s)
    return [x / m[1] for x in m]

def mtau(b):
    gg = gL(b) * GT
    t = (math.pi / 4 - gg / 2) / 3
    f = lambda r: ratios(r, t)[0] - ME / MMU
    # ratios[0] ist nicht monoton in r^2: feines Gitter, naechster Vorzeichenwechsel zu 0.5 (wie findroot(0.5) in k908)
    grid = [0.3 + i * 1e-3 for i in range(701)]
    best = None
    for i in range(len(grid) - 1):
        if f(grid[i]) == 0 or (f(grid[i]) < 0) != (f(grid[i + 1]) < 0):
            d = abs(0.5 * (grid[i] + grid[i + 1]) - 0.5)
            if best is None or d < best[0]:
                best = (d, grid[i], grid[i + 1])
    lo, hi = best[1], best[2]
    flo = f(lo)
    for _ in range(300):
        mid = 0.5 * (lo + hi)
        if (f(mid) < 0) == (flo < 0): lo = mid
        else: hi = mid
    r2 = 0.5 * (lo + hi)
    return ratios(r2, t)[2] * MMU

def zT(b): return (mtau(b) - MTAU) / SMTAU

def bisect(f, lo, hi, n=300):
    flo = f(lo)
    for _ in range(n):
        m = 0.5 * (lo + hi)
        if (f(m) < 0) == (flo < 0): lo = m
        else: hi = m
    return 0.5 * (lo + hi)

# Fixpunkt
fix = bisect(lambda b: b - 2 ** (1 - gL(b)), 0.54, 0.56)
CANDS = {"beta_sym_Z1": BETA_SYM,
         "beta_pair_H668": math.sqrt((GL668 - 1) / (GL668 + 1)),
         "2^(1-gamma_L)": 2 ** (1 - gL(BETA_SYM)),
         "Fixpunkt": fix,
         "ln3/2": math.log(3) / 2}

vals = {}
for name, b in CANDS.items():
    vals[f"zW_{name}"] = zW(b)
    vals[f"zT_{name}"] = zT(b)
w_lo = bisect(lambda b: zW(b) + 2, 0.548, 0.550)
w_hi = bisect(lambda b: zW(b) - 2, 0.549, 0.551)
t_lo = bisect(lambda b: zT(b) - 2, 0.549, 0.550)   # z_tau faellt mit beta
t_hi = bisect(lambda b: zT(b) + 2, 0.548, 0.550)
vals['w_lo'] = min(w_lo, w_hi); vals['w_hi'] = max(w_lo, w_hi)
vals['t_lo'] = min(t_lo, t_hi); vals['t_hi'] = max(t_lo, t_hi)

rng = random.Random(675)
N = 20000
lo, hi = vals['w_lo'], vals['w_hi']
nboth = 0
zt_sym = abs(vals['zT_beta_sym_Z1'])
cnt = 0
argmin = (9.0, 0.0)
for _ in range(N):
    b = lo + (hi - lo) * rng.random()
    zw = zW(b); zt = zT(b)
    if abs(zw) <= 2 and abs(zt) <= 2: nboth += 1
    if abs(zt) <= zt_sym: cnt += 1
    if abs(zw) < argmin[0]: argmin = (abs(zw), b)
vals['K1_p_both'] = nboth / N
vals['K1_pct_sym'] = 100.0 * cnt / N
vals['argmin_zW_beta'] = argmin[1]

for k, v in vals.items(): print(f'{k} = {v!r}')
with open(os.path.join(HERE, 'k950b_out.txt'), 'w', encoding='utf-8') as f:
    for k, v in vals.items(): f.write(f'{k} = {float(v)!r}\n')

def spec(name, key, rel, abstol=0.0):
    return {'name': name,
            'main': {'path': 'k950_out.txt', 'pattern': rf'(?m)^{key} = ([0-9.eE+-]+)'},
            'cross': {'path': 'k950b_out.txt', 'pattern': rf'(?m)^{key} = ([0-9.eE+-]+)'},
            'rel': str(rel), 'abs': str(abstol)}
vergleich = [spec('zW_beta_sym_Z1', 'zW_beta_sym_Z1', '1e-9'),
            spec('zT_beta_sym_Z1', 'zT_beta_sym_Z1', '1e-9'),
            spec('zW_ln3/2', 'zW_ln3/2', '1e-9'),
            spec('zT_ln3/2', 'zT_ln3/2', '1e-9'),
            spec('zW_Fixpunkt', 'zW_Fixpunkt', '1e-9'),
            spec('zT_Fixpunkt', 'zT_Fixpunkt', '1e-9'),
            spec('w_lo', 'w_lo', '1e-12'), spec('w_hi', 'w_hi', '1e-12'),
            spec('t_lo', 't_lo', '1e-12'), spec('t_hi', 't_hi', '1e-12'),
            spec('K1_p_both', 'K1_p_both', '0', 0.01),
            spec('K1_pct_sym', 'K1_pct_sym', '0', 1.0),
            spec('argmin_zW_beta', 'argmin_zW_beta', '1e-9')]
with open(os.path.join(HERE, 'vergleich.json'), 'w', encoding='utf-8') as f:
    json.dump(vergleich, f, indent=1, ensure_ascii=False)
print('vergleich.json geschrieben:', len(vergleich))
