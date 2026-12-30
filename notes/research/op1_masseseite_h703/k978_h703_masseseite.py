#!/usr/bin/env python3
# k978: H703 — Anpassbarkeit der Massenseite: Koide-Winkelregel-Familien t (Skala) und c (Divisor).
# Vorab: Vorab_H703_Massenseite.md (Commit f937da2d, vor der Rechnung). Gegenprobe: k978b (mpmath).
import json, math, os
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))

out = []
def say(s):
    out.append(s); print(s, flush=True)

GTH = math.log(2) / (math.pi * math.sqrt(3))
BETA = 0.54940564097452899867
Z3 = 0.0395773
G_Z = 0.2375329580
G_K = 6 * Z3
G_W = 0.2374758275
ME, MMU = 0.51099895, 105.6583755
MT_PDG, SMT = 1776.93, 0.09

def beta_of(gL):
    return math.sqrt((gL - 1) / (gL + 1))
def ratios(r2, th):
    s = [1 + 2 * math.sqrt(r2) * math.cos(th + 2 * math.pi * k / 3) for k in (0, 1, 2)]
    m = sorted(x * x for x in s)
    return [m[0] / m[1], m[2] / m[1]]
def mtau(g, t=1.0, c=3.0):
    th = (math.pi / 4 - t * g / 2) / c
    try:
        r2 = brentq(lambda r: ratios(r, th)[0] - ME / MMU, 0.49, 0.52, xtol=1e-15, rtol=8.9e-16)
    except ValueError:
        return float('nan')
    return ratios(r2, th)[1] * MMU
def z_of(g, t=1.0, c=3.0):
    return (mtau(g, t, c) - MT_PDG) / SMT
def root_param(f, lo, hi, n=400):
    xs = [lo + (hi - lo) * i / n for i in range(n + 1)]
    prev_x, prev_f = None, None
    for x in xs:
        fx = f(x)
        if fx != fx:  # nan
            continue
        if prev_f is not None and prev_f * fx < 0:
            return brentq(f, prev_x, x, xtol=1e-15, rtol=8.9e-16)
        prev_x, prev_f = x, fx
    raise ValueError('no sign change')

say('== K0 ==')
b_z = beta_of(G_Z / GTH)
say(f'  beta(gamma_Z/gamma_T) |d| = {abs(b_z - BETA):.12e}')
k0 = abs(b_z - BETA) <= 1e-10
say(f'K0_pass = {1 if k0 else 0}')
say(f'  z(6Z3; t=1) = {z_of(G_K):+.6f}, z(gamma_Z; t=1) = {z_of(G_Z):+.6f}, z(gamma_W; t=1) = {z_of(G_W):+.6f}')

say('== H703a: Skalen-Familie M, Wurzeln t_X von z(m_tau(X; t)) = 0 in [0.8, 1.2] ==')
t_Z = root_param(lambda t: z_of(G_Z, t=t), 0.8, 1.2)
t_K = root_param(lambda t: z_of(G_K, t=t), 0.8, 1.2)
t_W = root_param(lambda t: z_of(G_W, t=t), 0.8, 1.2)
say(f'  t_gamma_Z = {t_Z:.12f}, t_6Z3 = {t_K:.12f}, t_gamma_W = {t_W:.12f}')
z6_at_tZ = z_of(G_K, t=t_Z)
zZ_at_tK = z_of(G_Z, t=t_K)
say(f'  z(6Z3; t_Z) = {z6_at_tZ:+.6f} (PDG-ok: {abs(z6_at_tZ) <= 2})')
say(f'  z(gamma_Z; t_6) = {zZ_at_tK:+.6f} (PDG-ok: {abs(zZ_at_tK) <= 2})')

say('== H703b: Divisor-Familie C, Wurzeln c_X von z(m_tau(X; c)) = 0 in [2.5, 3.5] ==')
c_Z = root_param(lambda c: z_of(G_Z, c=c), 2.5, 3.5)
c_K = root_param(lambda c: z_of(G_K, c=c), 2.5, 3.5)
c_W = root_param(lambda c: z_of(G_W, c=c), 2.5, 3.5)
say(f'  c_gamma_Z = {c_Z:.12f}, c_6Z3 = {c_K:.12f}, c_gamma_W = {c_W:.12f}')
z6_at_cZ = z_of(G_K, c=c_Z)
zZ_at_cK = z_of(G_Z, c=c_K)
say(f'  z(6Z3; c_Z) = {z6_at_cZ:+.6f} (PDG-ok: {abs(z6_at_cZ) <= 2})')
say(f'  z(gamma_Z; c_6) = {zZ_at_cK:+.6f} (PDG-ok: {abs(zZ_at_cK) <= 2})')

both_M = (abs(z6_at_tZ) <= 2) or (abs(zZ_at_tK) <= 2) or (abs(z6_at_cZ) <= 2) or (abs(zZ_at_cK) <= 2)
robust_mass = 0 if both_M else 1
say(f'  both_M = {1 if both_M else 0} -> robust_mass = {robust_mass}')

say('== key values ==')
say(f'K0_pass = {1 if k0 else 0}')
say(f't_gamma_Z = {t_Z:.12f}')
say(f't_6Z3 = {t_K:.12f}')
say(f'c_gamma_Z = {c_Z:.12f}')
say(f'c_6Z3 = {c_K:.12f}')
say(f'z_6Z3_at_tZ = {z6_at_tZ:+.10f}')
say(f'z_gammaZ_at_t6 = {zZ_at_tK:+.10f}')
say(f'z_6Z3_at_cZ = {z6_at_cZ:+.10f}')
say(f'z_gammaZ_at_c6 = {zZ_at_cK:+.10f}')
say(f'both_M = {1 if both_M else 0}')
say(f'robust_mass = {robust_mass}')

with open(os.path.join(HERE, 'k978_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
json.dump({'K0_pass': bool(k0), 't_gamma_Z': t_Z, 't_6Z3': t_K, 't_gamma_W': t_W,
           'c_gamma_Z': c_Z, 'c_6Z3': c_K, 'c_gamma_W': c_W,
           'z_6Z3_at_tZ': z6_at_tZ, 'z_gammaZ_at_t6': zZ_at_tK,
           'z_6Z3_at_cZ': z6_at_cZ, 'z_gammaZ_at_c6': zZ_at_cK,
           'both_M': bool(both_M), 'robust_mass': bool(robust_mass)},
          open(os.path.join(HERE, 'k978_daten.json'), 'w', encoding='utf-8'), indent=2)
