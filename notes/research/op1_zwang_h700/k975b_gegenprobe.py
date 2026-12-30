#!/usr/bin/env python3
# k975b: Gegenprobe zu k975 mit mpmath (50 Stellen).
import json, os
from mpmath import mp, mpf, log, sqrt, pi, cos, exp, findroot

mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))

GTH = log(2) / (pi * sqrt(3))
BETA = mpf('0.54940564097452899867')
Z3 = mpf('0.0395773')
G_Z = mpf('0.2375329580')
G_K = 6 * Z3
G_W = mpf('0.2374758275')
ME, MMU = mpf('0.51099895'), mpf('105.6583755')
MT_PDG, SMT = mpf('1776.93'), mpf('0.09')
TOLZV = mpf('1e-9')

def beta_of(gL):
    return sqrt((gL - 1) / (gL + 1))
def ratios(r2, th):
    s = [1 + 2 * sqrt(r2) * cos(th + 2 * pi * k / 3) for k in (0, 1, 2)]
    m = sorted(x * x for x in s)
    return [m[0] / m[1], m[2] / m[1]]
def mtau(g):
    th = (pi / 4 - g / 2) / 3
    r2 = findroot(lambda r: ratios(r, th)[0] - ME / MMU, (mpf('0.49'), mpf('0.52')))
    return ratios(r2, th)[1] * MMU
def zaehl_summe(g):
    return sum(2 * exp(-2 * pi * g * sqrt(mpf(j) * (j + 1))) for j in [mpf(i) / 2 for i in range(1, 4000)])

b_z = beta_of(G_Z / GTH)
k0 = abs(b_z - BETA) <= mpf('1e-10')

tokens = [G_Z, G_K, G_W, Z3, log(3), pi/12, pi/4, BETA, mpf('0.5'), GTH]
cands = set(tokens)
for a in tokens:
    for b in tokens:
        if b != 0:
            cands |= {a+b, a-b, a*b, a/b}
    cands |= {6*a, a/6, 2*a, a/2}
cands = sorted(c for c in cands if mpf('0.05') < c <= mpf('1.5'))

rows = []
for g in cands:
    try:
        z = (mtau(g) - MT_PDG) / SMT
    except Exception:
        continue
    zv = zaehl_summe(g) - 1
    rows.append((g, z, zv))
z2 = [r for r in rows if abs(r[1]) <= 2]
zv0 = [r for r in rows if abs(r[2]) <= TOLZV]
both = [r for r in rows if abs(r[1]) <= 2 and abs(r[2]) <= TOLZV]
zgz = next((z for g, z, zv in rows if abs(g - G_Z) < mpf('1e-40')), None)
zv6 = next((zv for g, z, zv in rows if abs(g - G_K) < mpf('1e-40')), None)
unique = bool(len(both) == 0 and len(z2) >= 1)
res = {'K0_pass': bool(k0), 'n_z2': len(z2), 'n_zv0': len(zv0), 'n_both': len(both),
       'z_gamma_Z': str(zgz), 'zv_6Z3': str(zv6), 'unique_split_forced': unique,
       'z2': [[str(g), str(z), str(zv)] for g, z, zv in z2]}
print(json.dumps(res, indent=2, ensure_ascii=False))
json.dump(res, open(os.path.join(HERE, 'k975b_daten.json'), 'w', encoding='utf-8'), indent=2)
lines = [f'K0_pass = {1 if k0 else 0}', f'n_z2 = {len(z2)}', f'n_zv0 = {len(zv0)}',
         f'n_both = {len(both)}', f'z_gamma_Z = {float(zgz):+.10f}',
         f'zv_6Z3 = {float(zv6):+.12e}', f'unique_split_forced = {1 if unique else 0}']
open(os.path.join(HERE, 'k975b_out.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
