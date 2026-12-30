#!/usr/bin/env python3
# k986b: Gegenprobe zu k986 mit mpmath (50 Stellen).
import json, os
from mpmath import mp, mpf, log, sqrt, pi, exp, cos

mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))

GTH = log(2) / (pi * sqrt(3))
BETA = mpf('0.54940564097452899867')
Z3_FULL = mpf('0.0395773407')
G_Z = mpf('0.2375329580')

def beta_of(gL):
    return sqrt((gL - 1) / (gL + 1))

b_z = beta_of(G_Z / GTH)
k0 = abs(b_z - BETA) <= mpf('1e-10')

# H711a
res_T = abs(2 * exp(-pi * sqrt(3) * GTH) - 1)
t_pass = res_T <= mpf('1e-15')
g_L = G_Z / GTH
max_res = mpf('0')
for i in range(1, 201):
    j = mpf(i) / 2
    k = 2 * j
    ck = sqrt(k * (k + 2) / 3)
    lhs = 2 * pi * G_Z * sqrt(j * (j + 1))
    rhs = log(2) * g_L * ck
    r = abs(lhs - rhs)
    if r > max_res:
        max_res = r
bit_pass = max_res <= mpf('1e-12')

# H711b
inv = [k * pi / 12 for k in range(1, 25)] + [log(3) / 2]
targets = {'Z3': Z3_FULL, 'gamma_Z_halbe6': G_Z / 6,
           'theta_e_6phi': pi / 12 - Z3_FULL, 'theta_e_gZ': pi / 12 - G_Z / 6}
dists = {}
hits = []
for name, t in targets.items():
    d, a = min((abs(a - t), a) for a in inv)
    dists[name] = d
    if d <= mpf('5e-8'):
        hits.append(name)
n_hits = len(hits)

# H711c
res_k = abs(1 / (3 * cos(pi / 4) ** 2) - mpf(2) / 3)
k_ray_ok = res_k <= mpf('1e-15')

widerlegt = bool(k0 and t_pass and bit_pass and k_ray_ok and n_hits == 0)

res = {'K0_pass': bool(k0), 'g_L': str(g_L), 't_pass': bool(t_pass), 'bit_identity_pass': bool(bit_pass),
       'gamma_Z_halbe6': str(targets['gamma_Z_halbe6']), 'theta_e_6phi': str(targets['theta_e_6phi']),
       'theta_e_gZ': str(targets['theta_e_gZ']), 'z3_min_dist': str(dists['Z3']),
       'gz6_min_dist': str(dists['gamma_Z_halbe6']), 'theta6_min_dist': str(dists['theta_e_6phi']),
       'thetagz_min_dist': str(dists['theta_e_gZ']), 'n_hits': n_hits, 'k_ray_ok': bool(k_ray_ok),
       'urteil_widerlegt': widerlegt, 'hits': hits}
print(json.dumps(res, indent=2, ensure_ascii=False))
json.dump(res, open(os.path.join(HERE, 'k986b_daten.json'), 'w', encoding='utf-8'), indent=2)

def f10(x):
    return f'{float(x):.10f}'
lines = [f'K0_pass = {1 if k0 else 0}',
         f'g_L = {f10(g_L)}',
         f't_pass = {1 if t_pass else 0}',
         f'bit_identity_pass = {1 if bit_pass else 0}',
         f'gamma_Z_halbe6 = {f10(targets["gamma_Z_halbe6"])}',
         f'theta_e_6phi = {f10(targets["theta_e_6phi"])}',
         f'theta_e_gZ = {f10(targets["theta_e_gZ"])}',
         f'z3_min_dist = {f10(dists["Z3"])}',
         f'gz6_min_dist = {f10(dists["gamma_Z_halbe6"])}',
         f'theta6_min_dist = {f10(dists["theta_e_6phi"])}',
         f'thetagz_min_dist = {f10(dists["theta_e_gZ"])}',
         f'n_hits = {n_hits}',
         f'k_ray_ok = {1 if k_ray_ok else 0}',
         f'urteil_widerlegt = {1 if widerlegt else 0}']
open(os.path.join(HERE, 'k986b_out.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
