#!/usr/bin/env python3
# k976: H701 — Anpassbarkeit der Zaehlregel: Skalen-Familie zv(gamma; s), Wurzeln s_X, Robustheit der Spaltung.
# Vorab: Vorab_H701_Zaehlregel_Anpassung.md (Commit 32f3c4d1, vor der Rechnung). Gegenprobe: k976b (mpmath).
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

def beta_of(gL):
    return math.sqrt((gL - 1) / (gL + 1))
def zaehl_summe(g, s=1.0):
    js = [i / 2 for i in range(1, 4000)]
    return sum(2 * math.exp(-2 * math.pi * s * g * math.sqrt(j * (j + 1))) for j in js)
def zv(g, s=1.0):
    return zaehl_summe(g, s) - 1

say('== K0 ==')
b_z = beta_of(G_Z / GTH)
say(f'  beta(gamma_Z/gamma_T) |d| = {abs(b_z - BETA):.12e}')
k0 = abs(b_z - BETA) <= 1e-10
say(f'K0_pass = {1 if k0 else 0}')

say('== H701a: Wurzeln s_X von zv(X; s) = 0 in [0.9, 1.1] ==')
def root_s(g):
    return brentq(lambda s: zv(g, s), 0.9, 1.1, xtol=1e-15, rtol=8.9e-16)
s_Z = root_s(G_Z)
s_K = root_s(G_K)
s_W = root_s(G_W)
say(f'  s_gamma_Z = {s_Z:.12f} (rel_adj = {abs(s_Z - 1):.3e})')
say(f'  s_6Z3     = {s_K:.12f} (rel_adj = {abs(s_K - 1):.3e})')
say(f'  s_gamma_W = {s_W:.12f} (rel_adj = {abs(s_W - 1):.3e})')

say('== H701b: Kreuz-Konsistenz ==')
zv6_at_sZ = zv(G_K, s_Z)
zvZ_at_sK = zv(G_Z, s_K)
zvW_at_sK = zv(G_W, s_K)
zv6_at_sW = zv(G_K, s_W)
say(f'  zv(6Z3; s_Z)  = {zv6_at_sZ:+.6e}  (konsistent: {abs(zv6_at_sZ) <= TOLZV})')
say(f'  zv(gamma_Z; s_6Z3) = {zvZ_at_sK:+.6e}  (konsistent: {abs(zvZ_at_sK) <= TOLZV})')
say(f'  zv(gamma_W; s_6Z3) = {zvW_at_sK:+.6e}')
say(f'  zv(6Z3; s_W)  = {zv6_at_sW:+.6e}')
both = (abs(zv6_at_sZ) <= TOLZV) or (abs(zvZ_at_sK) <= TOLZV)
robust = 0 if both else 1
say(f'  both_consistent = {1 if both else 0} -> robust_split = {robust}')

say('== key values ==')
say(f'K0_pass = {1 if k0 else 0}')
say(f's_6Z3 = {s_K:.12f}')
say(f's_gamma_Z = {s_Z:.12f}')
say(f'rel_adj_6Z3 = {abs(s_K - 1):.12e}')
say(f'zv_6Z3_at_sZ = {zv6_at_sZ:+.12e}')
say(f'zv_gammaZ_at_s6 = {zvZ_at_sK:+.12e}')
say(f'both_consistent = {1 if both else 0}')
say(f'robust_split = {robust}')

with open(os.path.join(HERE, 'k976_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
json.dump({'K0_pass': bool(k0), 's_6Z3': s_K, 's_gamma_Z': s_Z, 's_gamma_W': s_W,
           'rel_adj_6Z3': abs(s_K - 1), 'zv_6Z3_at_sZ': zv6_at_sZ, 'zv_gammaZ_at_s6': zvZ_at_sK,
           'zv_gammaW_at_s6': zvW_at_sK, 'zv_6Z3_at_sW': zv6_at_sW,
           'both_consistent': bool(both), 'robust_split': bool(robust)},
          open(os.path.join(HERE, 'k976_daten.json'), 'w', encoding='utf-8'), indent=2)
