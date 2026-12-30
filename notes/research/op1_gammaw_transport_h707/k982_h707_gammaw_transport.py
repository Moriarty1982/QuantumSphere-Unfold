#!/usr/bin/env python3
# k982: H707 — ist gamma_W Transport-Bild von gamma_Z oder 6phi unter den 16 Frame-Maps (k972)?
# Vorab: Vorab_H707_GammaW_Transport.md (Commit b3c17303, vor der Rechnung). Gegenprobe: k982b (mpmath).
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
TOL = 5e-8

out = []
def say(s):
    out.append(s); print(s, flush=True)

GTH = math.log(2) / (math.pi * math.sqrt(3))
BETA = 0.54940564097452899867
Z3 = 0.0395773
G_Z = 0.2375329580
G_K = 6 * Z3
G_W = 0.2374758275
EPS = math.atanh(BETA)
gL_Z = G_Z / GTH

def beta_of(gL):
    return math.sqrt((gL - 1) / (gL + 1))

trans = {
    'identity': lambda g: g,
    'J_B': lambda g: -g,
    'e^-eps': lambda g: g * math.exp(-EPS),
    'e^+eps': lambda g: g * math.exp(EPS),
    'e^-2eps': lambda g: g * math.exp(-2 * EPS),
    'e^+2eps': lambda g: g * math.exp(2 * EPS),
    'g/gamma_L': lambda g: g / gL_Z,
    'g*gamma_L': lambda g: g * gL_Z,
    'g*(1-beta^2)': lambda g: g * (1 - BETA**2),
    'g*(1+beta^2)': lambda g: g * (1 + BETA**2),
    'g-beta^2': lambda g: g - BETA**2,
    'g-eps/gamma_L': lambda g: g - EPS / gL_Z,
    'g-2eps/gamma_L': lambda g: g - 2 * EPS / gL_Z,
    'g/(1+eps/gL)': lambda g: g / (1 + EPS / gL_Z),
    'cosh-eps*g': lambda g: g * math.cosh(EPS),
    'g-tanh(eps)/gL': lambda g: g - math.tanh(EPS) / gL_Z,
}

say('== K0 ==')
b_z = beta_of(gL_Z)
say(f'  beta(gamma_Z/gamma_T) |d| = {abs(b_z - BETA):.12e}')
k0 = abs(b_z - BETA) <= 1e-10
say(f'K0_pass = {1 if k0 else 0}')

say('== H707a: Maps f(X) vs gamma_W fuer X in {gamma_Z, 6Z3} ==')
hits = []
best = {}
for X_name, X in (('gamma_Z', G_Z), ('6Z3', G_K)):
    best_d, best_name = 1e9, ''
    for name, f in trans.items():
        d = abs(f(X) - G_W)
        if d < best_d:
            best_d, best_name = d, name
        if d <= TOL:
            hits.append((name, X_name))
    say(f'  X = {X_name}: best |d| = {best_d:.3e} ({best_name})')
    best[X_name] = (best_name, best_d)
say(f'  Matches (<= 5e-8): {hits}')

say('== H707b: Kreuz-Matches unter allen Paaren {gamma_Z, 6Z3, gamma_W} ==')
cross = []
srcs = {'gamma_Z': G_Z, '6Z3': G_K, 'gamma_W': G_W}
for xn, x in srcs.items():
    for tn, t in srcs.items():
        if xn == tn:
            continue
        for name, f in trans.items():
            if abs(f(x) - t) <= TOL:
                cross.append((name, xn, tn))
say(f'  Kreuz-Matches: {cross}')

transport_explained = 1 if hits else 0
say(f'transport_explained = {transport_explained}')

say('== key values ==')
say(f'K0_pass = {1 if k0 else 0}')
say(f'n_hits_gW = {len(hits)}')
say(f'best_d_gZ = {best["gamma_Z"][1]:.12e}')
say(f'best_d_6Z3 = {best["6Z3"][1]:.12e}')
say(f'n_cross = {len(cross)}')
say(f'transport_explained = {transport_explained}')

with open(os.path.join(HERE, 'k982_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
json.dump({'K0_pass': bool(k0), 'hits': hits, 'best': {k: [v[0], v[1]] for k, v in best.items()},
           'cross': cross, 'transport_explained': bool(transport_explained)},
          open(os.path.join(HERE, 'k982_daten.json'), 'w', encoding='utf-8'), indent=2)
