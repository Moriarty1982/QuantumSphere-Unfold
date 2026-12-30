#!/usr/bin/env python3
# k984b: Gegenprobe zu k984 mit mpmath (50 Stellen).
import json, os
from mpmath import mp, mpf, log, sqrt, pi, cos, findroot

mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))

GTH = log(2) / (pi * sqrt(3))
BETA = mpf('0.54940564097452899867')
Z3 = mpf('0.0395773')
G_Z = mpf('0.2375329580')
G_K = 6 * Z3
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
def K(mt):
    return (ME + MMU + mt) / (sqrt(ME) + sqrt(MMU) + sqrt(mt)) ** 2

b_z = beta_of(G_Z / GTH)
k0 = abs(b_z - BETA) <= mpf('1e-10')
mt_model = mtau(G_K)
mt_star = findroot(lambda mt: K(mt) - mpf(2) / 3, (mpf('1700'), mpf('1850')))
z_model = (mt_model - MT_PDG) / SMT
z_diff = (mt_model - mt_star) / SMT
match = abs(z_diff) <= mpf('0.1')
res = {'K0_pass': bool(k0), 'm_tau_6Z3': str(mt_model), 'm_tau_star': str(mt_star),
       'diff_MeV': str(mt_model - mt_star), 'z_model': str(z_model), 'z_diff': str(z_diff),
       'koide_exact_match': bool(match)}
print(json.dumps(res, indent=2, ensure_ascii=False))
json.dump(res, open(os.path.join(HERE, 'k984b_daten.json'), 'w', encoding='utf-8'), indent=2)
lines = [f'K0_pass = {1 if k0 else 0}', f'm_tau_6Z3 = {float(mt_model):.10f}',
         f'm_tau_star = {float(mt_star):.10f}', f'diff_MeV = {float(mt_model - mt_star):+.10f}',
         f'z_model = {float(z_model):+.10f}', f'z_diff = {float(z_diff):+.10f}',
         f'koide_exact_match = {1 if match else 0}']
open(os.path.join(HERE, 'k984b_out.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
