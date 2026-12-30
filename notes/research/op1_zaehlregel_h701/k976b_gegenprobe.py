#!/usr/bin/env python3
# k976b: Gegenprobe zu k976 mit mpmath (50 Stellen).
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

def beta_of(gL):
    return sqrt((gL - 1) / (gL + 1))
def zv(g, s=mpf(1)):
    return sum(2 * exp(-2 * pi * s * g * sqrt(mpf(j) * (j + 1))) for j in [mpf(i) / 2 for i in range(1, 4000)]) - 1
def root_s(g):
    return findroot(lambda s: zv(g, s), (mpf('0.99'), mpf('1.01')))

b_z = beta_of(G_Z / GTH)
k0 = abs(b_z - BETA) <= mpf('1e-10')
s_Z = root_s(G_Z)
s_K = root_s(G_K)
s_W = root_s(G_W)
zv6_at_sZ = zv(G_K, s_Z)
zvZ_at_sK = zv(G_Z, s_K)
zvW_at_sK = zv(G_W, s_K)
zv6_at_sW = zv(G_K, s_W)
both = abs(zv6_at_sZ) <= TOLZV or abs(zvZ_at_sK) <= TOLZV
robust = 0 if both else 1
res = {'K0_pass': bool(k0), 's_6Z3': str(s_K), 's_gamma_Z': str(s_Z), 's_gamma_W': str(s_W),
       'rel_adj_6Z3': str(abs(s_K - 1)), 'zv_6Z3_at_sZ': str(zv6_at_sZ),
       'zv_gammaZ_at_s6': str(zvZ_at_sK), 'zv_gammaW_at_s6': str(zvW_at_sK),
       'zv_6Z3_at_sW': str(zv6_at_sW), 'both_consistent': bool(both), 'robust_split': bool(robust),
       'ratio_gZ_over_6Z3': str(G_Z / G_K)}
print(json.dumps(res, indent=2, ensure_ascii=False))
json.dump(res, open(os.path.join(HERE, 'k976b_daten.json'), 'w', encoding='utf-8'), indent=2)
lines = [f'K0_pass = {1 if k0 else 0}',
         f's_6Z3 = {float(s_K):.12f}',
         f's_gamma_Z = {float(s_Z):.12f}',
         f'rel_adj_6Z3 = {float(abs(s_K - 1)):.12e}',
         f'zv_6Z3_at_sZ = {float(zv6_at_sZ):+.12e}',
         f'zv_gammaZ_at_s6 = {float(zvZ_at_sK):+.12e}',
         f'both_consistent = {1 if both else 0}',
         f'robust_split = {robust}']
open(os.path.join(HERE, 'k976b_out.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
