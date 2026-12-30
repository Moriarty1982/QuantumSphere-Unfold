#!/usr/bin/env python3
# k982b: Gegenprobe zu k982 mit mpmath (50 Stellen).
import json, os
from mpmath import mp, mpf, log, sqrt, pi, exp, cosh, tanh, atanh

mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))
TOL = mpf('5e-8')

GTH = log(2) / (pi * sqrt(3))
BETA = mpf('0.54940564097452899867')
Z3 = mpf('0.0395773')
G_Z = mpf('0.2375329580')
G_K = 6 * Z3
G_W = mpf('0.2374758275')
EPS = atanh(BETA)
gL_Z = G_Z / GTH

def beta_of(gL):
    return sqrt((gL - 1) / (gL + 1))
trans = {
    'identity': lambda g: g, 'J_B': lambda g: -g,
    'e^-eps': lambda g: g * exp(-EPS), 'e^+eps': lambda g: g * exp(EPS),
    'e^-2eps': lambda g: g * exp(-2 * EPS), 'e^+2eps': lambda g: g * exp(2 * EPS),
    'g/gamma_L': lambda g: g / gL_Z, 'g*gamma_L': lambda g: g * gL_Z,
    'g*(1-beta^2)': lambda g: g * (1 - BETA**2), 'g*(1+beta^2)': lambda g: g * (1 + BETA**2),
    'g-beta^2': lambda g: g - BETA**2,
    'g-eps/gamma_L': lambda g: g - EPS / gL_Z, 'g-2eps/gamma_L': lambda g: g - 2 * EPS / gL_Z,
    'g/(1+eps/gL)': lambda g: g / (1 + EPS / gL_Z),
    'cosh-eps*g': lambda g: g * cosh(EPS), 'g-tanh(eps)/gL': lambda g: g - tanh(EPS) / gL_Z,
}
b_z = beta_of(gL_Z)
k0 = abs(b_z - BETA) <= mpf('1e-10')
hits = []
best = {}
for xn, x in (('gamma_Z', G_Z), ('6Z3', G_K)):
    bd, bn = mpf('1e9'), ''
    for name, f in trans.items():
        d = abs(f(x) - G_W)
        if d < bd:
            bd, bn = d, name
        if d <= TOL:
            hits.append([name, xn])
    best[xn] = (bn, str(bd))
cross = []
srcs = {'gamma_Z': G_Z, '6Z3': G_K, 'gamma_W': G_W}
for xn, x in srcs.items():
    for tn, t in srcs.items():
        if xn == tn:
            continue
        for name, f in trans.items():
            if abs(f(x) - t) <= TOL:
                cross.append([name, xn, tn])
te = 1 if hits else 0
res = {'K0_pass': bool(k0), 'n_hits_gW': len(hits), 'hits': hits,
       'best_d_gZ': best['gamma_Z'][1], 'best_d_6Z3': best['6Z3'][1],
       'n_cross': len(cross), 'cross': cross, 'transport_explained': bool(te)}
print(json.dumps(res, indent=2, ensure_ascii=False))
json.dump(res, open(os.path.join(HERE, 'k982b_daten.json'), 'w', encoding='utf-8'), indent=2)
lines = [f'K0_pass = {1 if k0 else 0}', f'n_hits_gW = {len(hits)}',
         f'best_d_gZ = {float(best["gamma_Z"][1]):.12e}', f'best_d_6Z3 = {float(best["6Z3"][1]):.12e}',
         f'n_cross = {len(cross)}', f'transport_explained = {te}']
open(os.path.join(HERE, 'k982b_out.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
