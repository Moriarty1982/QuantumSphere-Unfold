#!/usr/bin/env python3
# k977: H702 — weitere Regelfamilien (Shift delta, Power p): kann 6phi konsistent werden ohne gamma_Z zu zerstoeren?
# Vorab: Vorab_H702_Regelfamilien.md (Commit dee635e8, vor der Rechnung). Gegenprobe: k977b (mpmath).
import json, math, os
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
TOLZV = 1e-9

out = []
def say(s):
    out.append(s); print(s, flush=True)

GTH = math.log(2) / (math.pi * math.sqrt(3))
BETA = 0.54940564097452899867
Z3 = 0.0395773
G_Z = 0.2375329580
G_K = 6 * Z3
G_W = 0.2374758275

JS = [i / 2 for i in range(1, 4000)]
SQ = [math.sqrt(j * (j + 1)) for j in JS]

def beta_of(gL):
    return math.sqrt((gL - 1) / (gL + 1))
def zv_D(g, d):
    return sum(2 * math.exp(-2 * math.pi * g * math.sqrt((j + d) * (j + d + 1))) for j in JS) - 1
def zv_P(g, p):
    return sum(2 * math.exp(-2 * math.pi * g * (j * (j + 1)) ** (p / 2)) for j in JS) - 1

say('== K0 ==')
b_z = beta_of(G_Z / GTH)
say(f'  beta(gamma_Z/gamma_T) |d| = {abs(b_z - BETA):.12e}')
k0 = abs(b_z - BETA) <= 1e-10
say(f'K0_pass = {1 if k0 else 0}')

def root(f, g, lo, hi):
    return brentq(lambda x: f(g, x), lo, hi, xtol=1e-15, rtol=8.9e-16)

say('== H702a: Shift-Familie D, Wurzeln delta_X in [-0.5, 0.5] ==')
d_Z = root(zv_D, G_Z, -0.5, 0.5)
d_K = root(zv_D, G_K, -0.5, 0.5)
d_W = root(zv_D, G_W, -0.5, 0.5)
say(f'  delta_gamma_Z = {d_Z:.12f}, delta_6Z3 = {d_K:.12f}, delta_gamma_W = {d_W:.12f}')
zvD6_at_dZ = zv_D(G_K, d_Z)
zvDZ_at_dK = zv_D(G_Z, d_K)
say(f'  zv_D(6Z3; d_Z) = {zvD6_at_dZ:+.6e} (konsistent: {abs(zvD6_at_dZ) <= TOLZV})')
say(f'  zv_D(gamma_Z; d_6) = {zvDZ_at_dK:+.6e} (konsistent: {abs(zvDZ_at_dK) <= TOLZV})')
both_D = (abs(zvD6_at_dZ) <= TOLZV) or (abs(zvDZ_at_dK) <= TOLZV)

say('== H702b: Power-Familie P, Wurzeln p_X in [0.8, 1.2] ==')
p_Z = root(zv_P, G_Z, 0.8, 1.2)
p_K = root(zv_P, G_K, 0.8, 1.2)
p_W = root(zv_P, G_W, 0.8, 1.2)
say(f'  p_gamma_Z = {p_Z:.12f}, p_6Z3 = {p_K:.12f}, p_gamma_W = {p_W:.12f}')
zvP6_at_pZ = zv_P(G_K, p_Z)
zvPZ_at_pK = zv_P(G_Z, p_K)
say(f'  zv_P(6Z3; p_Z) = {zvP6_at_pZ:+.6e} (konsistent: {abs(zvP6_at_pZ) <= TOLZV})')
say(f'  zv_P(gamma_Z; p_6) = {zvPZ_at_pK:+.6e} (konsistent: {abs(zvPZ_at_pK) <= TOLZV})')
both_P = (abs(zvP6_at_pZ) <= TOLZV) or (abs(zvPZ_at_pK) <= TOLZV)

robust_all = 0 if (both_D or both_P) else 1
say(f'  both_D = {1 if both_D else 0}, both_P = {1 if both_P else 0} -> robust_all = {robust_all}')

say('== key values ==')
say(f'K0_pass = {1 if k0 else 0}')
say(f'delta_6Z3 = {d_K:.12f}')
say(f'delta_gamma_Z = {d_Z:.12f}')
say(f'p_6Z3 = {p_K:.12f}')
say(f'p_gamma_Z = {p_Z:.12f}')
say(f'zvD_6Z3_at_dZ = {zvD6_at_dZ:+.12e}')
say(f'zvD_gammaZ_at_d6 = {zvDZ_at_dK:+.12e}')
say(f'zvP_6Z3_at_pZ = {zvP6_at_pZ:+.12e}')
say(f'zvP_gammaZ_at_p6 = {zvPZ_at_pK:+.12e}')
say(f'both_D = {1 if both_D else 0}')
say(f'both_P = {1 if both_P else 0}')
say(f'robust_all = {robust_all}')

with open(os.path.join(HERE, 'k977_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
json.dump({'K0_pass': bool(k0), 'delta_6Z3': d_K, 'delta_gamma_Z': d_Z, 'delta_gamma_W': d_W,
           'p_6Z3': p_K, 'p_gamma_Z': p_Z, 'p_gamma_W': p_W,
           'zvD_6Z3_at_dZ': zvD6_at_dZ, 'zvD_gammaZ_at_d6': zvDZ_at_dK,
           'zvP_6Z3_at_pZ': zvP6_at_pZ, 'zvP_gammaZ_at_p6': zvPZ_at_pK,
           'both_D': bool(both_D), 'both_P': bool(both_P), 'robust_all': bool(robust_all)},
          open(os.path.join(HERE, 'k977_daten.json'), 'w', encoding='utf-8'), indent=2)
