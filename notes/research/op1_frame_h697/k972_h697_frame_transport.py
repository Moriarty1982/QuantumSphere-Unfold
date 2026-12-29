#!/usr/bin/env python3
# k972: H697 — Frame-Transport: bildet eine Bestand-Transport-Abbildung gamma_Z auf 6*Z3 ab?
# Vorab: Vorab_H697_H698_Frame_Wand.md (Commit 3b04c057, vor der Rechnung). Gegenprobe: k972b (mpmath).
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
EPS = math.atanh(BETA)          # 0,6175296
gL_Z = G_Z / GTH
gL_K = G_K / GTH

def beta_of(gL):
    return math.sqrt((gL - 1) / (gL + 1))

say('== K0 ==')
b_z = beta_of(gL_Z)
say(f'  beta(gamma_Z/gamma_T) = {b_z!r}, |d| = {abs(b_z - BETA):.3e} (<=1e-10: {abs(b_z-BETA) <= 1e-10})')
say(f'  gamma_L(Z) = {gL_Z!r}, gamma_L(6Z3) = {gL_K!r}')
k0 = abs(b_z - BETA) <= 1e-10
say(f'K0_pass = {1 if k0 else 0}')

say('== H697a: Transport-Abbildungen f(gamma_Z) vs 6*Z3 ==')
target = G_K
trans = {
    'identity': lambda g: g,
    'J_B (Vorzeichen)': lambda g: -g,
    'Maske e^-eps': lambda g: g * math.exp(-EPS),
    'Maske e^+eps': lambda g: g * math.exp(EPS),
    'Maske e^-2eps': lambda g: g * math.exp(-2 * EPS),
    'Maske e^+2eps': lambda g: g * math.exp(2 * EPS),
    'g/gamma_L': lambda g: g / gL_Z,
    'g*gamma_L': lambda g: g * gL_Z,
    'g*(1-beta^2)': lambda g: g * (1 - BETA**2),
    'g*(1+beta^2)': lambda g: g * (1 + BETA**2),
    'g - beta^2': lambda g: g - BETA**2,
    'g - eps/gamma_L': lambda g: g - EPS / gL_Z,
    'g - 2eps/gamma_L': lambda g: g - 2 * EPS / gL_Z,
    'g/(1+eps/gL)': lambda g: g / (1 + EPS / gL_Z),
    'cosh-eps * g': lambda g: g * math.cosh(EPS),
    'g - tanh(eps)/gL': lambda g: g - math.tanh(EPS) / gL_Z,
}
hits = []
for name, f in trans.items():
    v = f(G_Z)
    d = abs(v - target)
    say(f'  {name:22s}: f(gZ) = {v:.12f}, |d zu 6Z3| = {d:.3e} {"HIT" if d <= TOL else ""}')
    if d <= TOL:
        hits.append(name)
say(f'H697a hits: {hits}')

say('== H697b: Delta gamma_L = 5.429e-4 gegen Frame-Groessen ==')
dgL = gL_Z - gL_K
say(f'  d_gamma_L = {dgL!r}')
frame_cands = {'beta': BETA, 'beta^2': BETA**2, '1/gamma_L': 1/gL_Z, 'eps': EPS,
               'eps/gamma_L': EPS/gL_Z, 'beta^2/gamma_L': BETA**2/gL_Z, '2eps/gamma_L': 2*EPS/gL_Z,
               '1-cosh^-1': 1 - 1/math.cosh(EPS), 'beta/gamma_L': BETA/gL_Z, 'eps*beta': EPS*BETA}
hits2 = []
for name, c in frame_cands.items():
    for sh in (0.0, 0.5, -0.5):
        if abs(c + sh - dgL) <= TOL:
            hits2.append((name, sh))
            say(f'  HIT: {name} shift {sh} |d|={abs(c+sh-dgL):.2e}')
say(f'H697b hits: {hits2}')

say('== key values ==')
say(f'K0_pass = {1 if k0 else 0}')
say(f'H697a_hits = {len(hits)}')
say(f'H697b_hits = {len(hits2)}')
say(f'd_gamma_L = {dgL!r}')

with open(os.path.join(HERE, 'k972_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
json.dump({'K0_pass': bool(k0), 'H697a_hits': hits, 'H697b_hits': hits2, 'd_gamma_L': dgL},
          open(os.path.join(HERE, 'k972_daten.json'), 'w', encoding='utf-8'), indent=2)
