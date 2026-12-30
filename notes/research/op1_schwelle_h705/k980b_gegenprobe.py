#!/usr/bin/env python3
# k980b: Gegenprobe zu k980 mit mpmath (50 Stellen). T*/V* hier exakt als Minima statt Gitter.
import json, os
from mpmath import mp, mpf, log, sqrt, pi, cos, exp, findroot

mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))
TOLZV0 = mpf('1e-9')

GTH = log(2) / (pi * sqrt(3))
BETA = mpf('0.54940564097452899867')
Z3 = mpf('0.0395773')
G_Z = mpf('0.2375329580')
G_K = 6 * Z3
G_W = mpf('0.2374758275')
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
n_both_2 = sum(1 for g, z, zv in rows if abs(z) <= 2 and abs(zv) <= TOLZV0)
n_z2 = sum(1 for g, z, zv in rows if abs(z) <= 2)
n_zv0 = sum(1 for g, z, zv in rows if abs(zv) <= TOLZV0)
T_star = min(abs(z) for g, z, zv in rows if abs(zv) <= TOLZV0)
V_star = min(abs(zv) for g, z, zv in rows if abs(z) <= 2)
zgz = next(z for g, z, zv in rows if abs(g - G_Z) < mpf('1e-40'))
zv6 = next(zv for g, z, zv in rows if abs(g - G_K) < mpf('1e-40'))
robust = 1 if (T_star <= 2 and V_star <= TOLZV0) else 0
res = {'K0_pass': bool(k0), 'n_both_2': n_both_2, 'n_z2': n_z2, 'n_zv0': n_zv0,
       'T_star': str(T_star), 'V_star': str(V_star), 'z_gamma_Z': str(zgz), 'zv_6Z3': str(zv6),
       'robust': bool(robust)}
print(json.dumps(res, indent=2, ensure_ascii=False))
json.dump(res, open(os.path.join(HERE, 'k980b_daten.json'), 'w', encoding='utf-8'), indent=2)
lines = [f'K0_pass = {1 if k0 else 0}', f'n_both_2 = {n_both_2}', f'n_z2 = {n_z2}', f'n_zv0 = {n_zv0}',
         f'T_star = {float(T_star):.6f}', f'V_star = {float(V_star):.9e}',
         f'z_gamma_Z = {float(zgz):+.10f}', f'zv_6Z3 = {float(zv6):+.12e}', f'robust = {robust}']
open(os.path.join(HERE, 'k980b_out.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
