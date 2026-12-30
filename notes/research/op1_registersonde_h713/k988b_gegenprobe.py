#!/usr/bin/env python3
# k988b: Gegenprobe zu k988 mit mpmath (50 Stellen), Bisektion statt brentq.
import json, os
from mpmath import mp, mpf, log, sqrt, pi, exp, cos

mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REG = os.path.join(ROOT, 'qam', 'recipes', 'data', 'register_v5_16_0.json')
LO_K, HI_K = mpf('0.49'), mpf('0.52')
G_LO_WIN, G_HI_WIN = mpf('0.1872520707'), mpf('0.3325609130')
SIG_K = mpf('5.08e-6')

GTH = log(2) / (pi * sqrt(3))
BETA = mpf('0.54940564097452899867')
Z3 = mpf('0.0395773')
G_Z = mpf('0.2375329580')
G_K = 6 * Z3
ME, MMU = mpf('0.51099895'), mpf('105.6583755')
MT_PDG, SMT = mpf('1776.93'), mpf('0.09')

def ratios(r2, th):
    s = [1 + 2 * sqrt(r2) * cos(th + 2 * pi * k / 3) for k in (0, 1, 2)]
    m = sorted(x * x for x in s)
    return [m[0] / m[1], m[2] / m[1]]
def th_of(g):
    return (pi / 4 - g / 2) / 3
def root_r2(g, lo=LO_K, hi=HI_K, iters=200):
    th = th_of(g)
    f = lambda r: ratios(r, th)[0] - ME / MMU
    flo, fhi = f(lo), f(hi)
    if flo == 0: return lo
    if fhi == 0: return hi
    if flo * fhi > 0: return None
    for _ in range(iters):
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2
def mtau_of(r2, g):
    return ratios(r2, th_of(g))[1] * MMU

r2_6 = root_r2(G_K)
m6 = mtau_of(r2_6, G_K)
z6 = (m6 - MT_PDG) / SMT
k0 = bool(r2_6 is not None and abs(z6 - mpf('0.427')) < mpf('0.01'))

reg = json.load(open(REG, encoding='utf-8'))
pure = []
def walk2(o):
    if isinstance(o, dict):
        for v in o.values(): walk2(v)
    elif isinstance(o, list):
        for v in o: walk2(v)
    elif isinstance(o, bool):
        return
    elif isinstance(o, (int, float)):
        pure.append(float(o))
    elif isinstance(o, str):
        try: pure.append(float(o))
        except ValueError: pass
walk2(reg)
inwin = sorted(set(mpf(str(v)) for v in pure if G_LO_WIN < v < G_HI_WIN))
rows = []
for g in inwin:
    r2 = root_r2(g)
    m = mtau_of(r2, g)
    z = (m - MT_PDG) / SMT
    Kf = (1 + 2 * r2) / 3
    zk = (Kf - mpf(2) / 3) / SIG_K
    rows.append((g, r2, m, z, zk))
n_hits_z2 = sum(1 for _, _, _, z, _ in rows if abs(z) <= 2)
n_hits_double = sum(1 for _, _, _, z, zk in rows if abs(z) <= 2 and abs(zk) <= mpf('0.1'))
min_abs_z = min((abs(z) for _, _, _, z, _ in rows), default=mpf('nan'))
z_om = next((z for g, _, _, z, _ in rows if abs(g - mpf('0.30185')) < mpf('1e-9')), mpf('nan'))
z_h9 = next((z for g, _, _, z, _ in rows if abs(g - mpf('0.30862')) < mpf('1e-9')), mpf('nan'))

def mass_minus(g):
    return abs(mtau_of(root_r2(g), g) - MT_PDG) - SMT
def band_edge(side, iters=50):
    if side == 'lo':
        a, b = G_LO_WIN, G_K
    else:
        a, b = G_K, G_HI_WIN
    for _ in range(iters):
        mid = (a + b) / 2
        if mass_minus(mid) > 0:
            if side == 'lo': a = mid
            else: b = mid
        else:
            if side == 'lo': b = mid
            else: a = mid
    return (a + b) / 2
g_lo_band = band_edge('lo')
g_hi_band = band_edge('hi')
w_band = g_hi_band - g_lo_band
w_win = G_HI_WIN - G_LO_WIN
chance = len(inwin) * w_band / w_win
traegt = bool(k0 and len(pure) == 83 and n_hits_z2 == 0 and n_hits_double == 0 and chance < mpf('0.05'))

res = {'K0_pass': bool(k0), 'n_pure': len(pure), 'n_in_window': len(inwin),
       'n_hits_z2': n_hits_z2, 'n_hits_double': n_hits_double,
       'min_abs_z_reg': str(min_abs_z), 'z_om': str(z_om), 'z_h9': str(z_h9),
       'g_lo_band': str(g_lo_band), 'g_hi_band': str(g_hi_band), 'w_band': str(w_band),
       'chance_expected': str(chance), 'urteil_traegt': traegt}
print(json.dumps(res, indent=2, ensure_ascii=False))
json.dump(res, open(os.path.join(HERE, 'k988b_daten.json'), 'w', encoding='utf-8'), indent=2)

def f10(x):
    return f'{float(x):.10f}'
def s10(x):
    return f'{float(x):+.10f}'
lines = [f'K0_pass = {1 if k0 else 0}',
         f'n_pure = {len(pure)}',
         f'n_in_window = {len(inwin)}',
         f'n_hits_z2 = {n_hits_z2}',
         f'n_hits_double = {n_hits_double}',
         f'min_abs_z_reg = {f10(min_abs_z)}',
         f'z_om = {s10(z_om)}',
         f'z_h9 = {s10(z_h9)}',
         f'g_lo_band = {f10(g_lo_band)}',
         f'g_hi_band = {f10(g_hi_band)}',
         f'w_band = {float(w_band):.10e}',
         f'chance_expected = {f10(chance)}',
         f'urteil_traegt = {1 if traegt else 0}']
open(os.path.join(HERE, 'k988b_out.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
