#!/usr/bin/env python3
# k981b: Gegenprobe zu k981 mit mpmath (50 Stellen).
import json, os
from mpmath import mp, mpf, log, sqrt, pi, cos, exp, findroot

mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))

GTH = log(2) / (pi * sqrt(3))
BETA = mpf('0.54940564097452899867')
Z3 = mpf('0.0395773')
G_Z = mpf('0.2375329580')
ME, MMU = mpf('0.51099895'), mpf('105.6583755')
MT_PDG, SMT = mpf('1776.93'), mpf('0.09')

def beta_of(gL):
    return sqrt((gL - 1) / (gL + 1))
def ratios(r2, th):
    s = [1 + 2 * sqrt(r2) * cos(th + 2 * pi * k / 3) for k in (0, 1, 2)]
    m = sorted(x * x for x in s)
    return [m[0] / m[1], m[2] / m[1]]
def mtau(g):
    th = (pi / 4 - g / 2) / 3
    try:
        r2 = findroot(lambda r: ratios(r, th)[0] - ME / MMU, (mpf('0.49'), mpf('0.52')))
    except Exception:
        return mpf('nan')
    return ratios(r2, th)[1] * MMU
def z_of(g):
    return (mtau(g) - MT_PDG) / SMT
def zaehl_summe(g):
    return sum(2 * exp(-2 * pi * g * sqrt(mpf(j) * (j + 1))) for j in [mpf(i) / 2 for i in range(1, 4000)])
def root_param(f, lo, hi, n=800):
    xs = [mpf(lo) + (mpf(hi) - mpf(lo)) * i / n for i in range(n + 1)]
    px, pf = None, None
    for x in xs:
        fx = f(x)
        if fx != fx:
            continue
        if pf is not None and pf * fx < 0:
            return findroot(f, (px, x))
        px, pf = x, fx
    raise ValueError('no sign change')

b_z = beta_of(G_Z / GTH)
k0 = abs(b_z - BETA) <= mpf('1e-10')
c_lo = root_param(lambda c: z_of(c * Z3) + 2, '4', '8')
c_hi = root_param(lambda c: z_of(c * Z3) - 2, '4', '8')
int_hits = [c for c in range(4, 9) if c_lo <= c <= c_hi]
zv_int = {c: zaehl_summe(c * Z3) - 1 for c in range(4, 9)}
n_zv_int = sum(1 for v in zv_int.values() if abs(v) <= mpf('1e-9'))
c_Z = G_Z / Z3
z6 = z_of(6 * Z3)
unique6 = 1 if int_hits == [6] else 0
res = {'K0_pass': bool(k0), 'c_lo': str(c_lo), 'c_hi': str(c_hi), 'int_hits': int_hits,
       'unique_integer_6': bool(unique6), 'n_zv_int': n_zv_int, 'c_Z': str(c_Z), 'z_6Z3': str(z6),
       'zv_int': {str(k): str(v) for k, v in zv_int.items()}}
print(json.dumps(res, indent=2, ensure_ascii=False))
json.dump(res, open(os.path.join(HERE, 'k981b_daten.json'), 'w', encoding='utf-8'), indent=2)
lines = [f'K0_pass = {1 if k0 else 0}', f'c_lo = {float(c_lo):.10f}', f'c_hi = {float(c_hi):.10f}',
         f'n_int_hits = {len(int_hits)}', f'int_hits_6_only = {unique6}', f'n_zv_int = {n_zv_int}',
         f'c_Z = {float(c_Z):.10f}', f'z_6Z3 = {float(z6):+.10f}']
open(os.path.join(HERE, 'k981b_out.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
