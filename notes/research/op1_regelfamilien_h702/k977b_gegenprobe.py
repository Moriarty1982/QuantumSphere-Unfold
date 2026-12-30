#!/usr/bin/env python3
# k977b: Gegenprobe zu k977 mit mpmath (50 Stellen).
import json, os
from mpmath import mp, mpf, log, sqrt, pi, exp, findroot

mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))
TOLZV = mpf('1e-9')

GTH = log(2) / (pi * sqrt(3))
BETA = mpf('0.54940564097452899867')
Z3 = mpf('0.0395773')
G_Z = mpf('0.2375329580')
G_K = 6 * Z3
G_W = mpf('0.2374758275')

JS = [mpf(i) / 2 for i in range(1, 4000)]

def beta_of(gL):
    return sqrt((gL - 1) / (gL + 1))
def zv_D(g, d):
    return sum(2 * exp(-2 * pi * g * sqrt((j + d) * (j + d + 1))) for j in JS) - 1
def zv_P(g, p):
    return sum(2 * exp(-2 * pi * g * (j * (j + 1)) ** (p / 2)) for j in JS) - 1
def root(f, g, lo, hi):
    return findroot(lambda x: f(g, x), (mpf(lo), mpf(hi)))

b_z = beta_of(G_Z / GTH)
k0 = abs(b_z - BETA) <= mpf('1e-10')
d_Z = root(zv_D, G_Z, '-0.5', '0.5')
d_K = root(zv_D, G_K, '-0.5', '0.5')
d_W = root(zv_D, G_W, '-0.5', '0.5')
p_Z = root(zv_P, G_Z, '0.8', '1.2')
p_K = root(zv_P, G_K, '0.8', '1.2')
p_W = root(zv_P, G_W, '0.8', '1.2')
zvD6_at_dZ = zv_D(G_K, d_Z)
zvDZ_at_dK = zv_D(G_Z, d_K)
zvP6_at_pZ = zv_P(G_K, p_Z)
zvPZ_at_pK = zv_P(G_Z, p_K)
both_D = abs(zvD6_at_dZ) <= TOLZV or abs(zvDZ_at_dK) <= TOLZV
both_P = abs(zvP6_at_pZ) <= TOLZV or abs(zvPZ_at_pK) <= TOLZV
robust_all = 0 if (both_D or both_P) else 1
res = {'K0_pass': bool(k0), 'delta_6Z3': str(d_K), 'delta_gamma_Z': str(d_Z), 'delta_gamma_W': str(d_W),
       'p_6Z3': str(p_K), 'p_gamma_Z': str(p_Z), 'p_gamma_W': str(p_W),
       'zvD_6Z3_at_dZ': str(zvD6_at_dZ), 'zvD_gammaZ_at_d6': str(zvDZ_at_dK),
       'zvP_6Z3_at_pZ': str(zvP6_at_pZ), 'zvP_gammaZ_at_p6': str(zvPZ_at_pK),
       'both_D': bool(both_D), 'both_P': bool(both_P), 'robust_all': bool(robust_all)}
print(json.dumps(res, indent=2, ensure_ascii=False))
json.dump(res, open(os.path.join(HERE, 'k977b_daten.json'), 'w', encoding='utf-8'), indent=2)
lines = [f'K0_pass = {1 if k0 else 0}',
         f'delta_6Z3 = {float(d_K):.12f}', f'delta_gamma_Z = {float(d_Z):.12f}',
         f'p_6Z3 = {float(p_K):.12f}', f'p_gamma_Z = {float(p_Z):.12f}',
         f'zvD_6Z3_at_dZ = {float(zvD6_at_dZ):+.12e}', f'zvD_gammaZ_at_d6 = {float(zvDZ_at_dK):+.12e}',
         f'zvP_6Z3_at_pZ = {float(zvP6_at_pZ):+.12e}', f'zvP_gammaZ_at_p6 = {float(zvPZ_at_pK):+.12e}',
         f'both_D = {1 if both_D else 0}', f'both_P = {1 if both_P else 0}', f'robust_all = {1 if robust_all else 0}']
open(os.path.join(HERE, 'k977b_out.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
