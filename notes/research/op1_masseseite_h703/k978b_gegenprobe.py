#!/usr/bin/env python3
# k978b: Gegenprobe zu k978 mit mpmath (50 Stellen).
import json, os
from mpmath import mp, mpf, log, sqrt, pi, cos, findroot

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

def beta_of(gL):
    return sqrt((gL - 1) / (gL + 1))
def ratios(r2, th):
    s = [1 + 2 * sqrt(r2) * cos(th + 2 * pi * k / 3) for k in (0, 1, 2)]
    m = sorted(x * x for x in s)
    return [m[0] / m[1], m[2] / m[1]]
def mtau(g, t=mpf(1), c=mpf(3)):
    th = (pi / 4 - t * g / 2) / c
    try:
        r2 = findroot(lambda r: ratios(r, th)[0] - ME / MMU, (mpf('0.49'), mpf('0.52')))
    except Exception:
        return mpf('nan')
    return ratios(r2, th)[1] * MMU
def z_of(g, t=mpf(1), c=mpf(3)):
    return (mtau(g, t, c) - MT_PDG) / SMT
def root_param(f, lo, hi, n=400):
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
t_Z = root_param(lambda t: z_of(G_Z, t=t), '0.8', '1.2')
t_K = root_param(lambda t: z_of(G_K, t=t), '0.8', '1.2')
t_W = root_param(lambda t: z_of(G_W, t=t), '0.8', '1.2')
c_Z = root_param(lambda c: z_of(G_Z, c=c), '2.5', '3.5')
c_K = root_param(lambda c: z_of(G_K, c=c), '2.5', '3.5')
c_W = root_param(lambda c: z_of(G_W, c=c), '2.5', '3.5')
z6_at_tZ = z_of(G_K, t=t_Z)
zZ_at_tK = z_of(G_Z, t=t_K)
z6_at_cZ = z_of(G_K, c=c_Z)
zZ_at_cK = z_of(G_Z, c=c_K)
both_M = any(abs(v) <= 2 for v in (z6_at_tZ, zZ_at_tK, z6_at_cZ, zZ_at_cK))
robust_mass = 0 if both_M else 1
res = {'K0_pass': bool(k0), 't_gamma_Z': str(t_Z), 't_6Z3': str(t_K), 't_gamma_W': str(t_W),
       'c_gamma_Z': str(c_Z), 'c_6Z3': str(c_K), 'c_gamma_W': str(c_W),
       'z_6Z3_at_tZ': str(z6_at_tZ), 'z_gammaZ_at_t6': str(zZ_at_tK),
       'z_6Z3_at_cZ': str(z6_at_cZ), 'z_gammaZ_at_c6': str(zZ_at_cK),
       'both_M': bool(both_M), 'robust_mass': bool(robust_mass)}
print(json.dumps(res, indent=2, ensure_ascii=False))
json.dump(res, open(os.path.join(HERE, 'k978b_daten.json'), 'w', encoding='utf-8'), indent=2)
lines = [f'K0_pass = {1 if k0 else 0}',
         f't_gamma_Z = {float(t_Z):.12f}', f't_6Z3 = {float(t_K):.12f}',
         f'c_gamma_Z = {float(c_Z):.12f}', f'c_6Z3 = {float(c_K):.12f}',
         f'z_6Z3_at_tZ = {float(z6_at_tZ):+.10f}', f'z_gammaZ_at_t6 = {float(zZ_at_tK):+.10f}',
         f'z_6Z3_at_cZ = {float(z6_at_cZ):+.10f}', f'z_gammaZ_at_c6 = {float(zZ_at_cK):+.10f}',
         f'both_M = {1 if both_M else 0}', f'robust_mass = {1 if robust_mass else 0}']
open(os.path.join(HERE, 'k978b_out.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
