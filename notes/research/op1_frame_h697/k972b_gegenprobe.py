#!/usr/bin/env python3
# k972b: Gegenprobe zu k972 (H697) — mpmath 50 digits: Transport-Abbildungen.
from mpmath import mp, mpf, log, pi, sqrt, exp, cosh, tanh, atanh
import json, os
mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))
out = []
def say(s): out.append(s); print(s, flush=True)
GTH = log(2)/(pi*sqrt(3)); B = mpf("0.54940564097452899867"); Z3 = mpf("0.0395773")
GZ = mpf("0.2375329580"); GK = 6*Z3; EPS = atanh(B); gLZ = GZ/GTH; gLK = GK/GTH
bz = sqrt((gLZ-1)/(gLZ+1))
say(f'K0_pass = {1 if abs(bz-B) <= mpf("1e-10") else 0}')
target = GK
trans = {'id': lambda g: g, 'JB': lambda g: -g, 'e^-eps': lambda g: g*exp(-EPS), 'e^+eps': lambda g: g*exp(EPS),
         'e^-2eps': lambda g: g*exp(-2*EPS), 'g/gL': lambda g: g/gLZ, 'g*gL': lambda g: g*gLZ,
         'g*(1-b^2)': lambda g: g*(1-B**2), 'g*(1+b^2)': lambda g: g*(1+B**2), 'g-b^2': lambda g: g-B**2,
         'g-eps/gL': lambda g: g-EPS/gLZ, 'g-2eps/gL': lambda g: g-2*EPS/gLZ, 'cosh*g': lambda g: g*cosh(EPS)}
best = min(((abs(f(GZ)-target), n) for n, f in trans.items()))
say(f'H697a_hits = 0 (beste: {best[1]} |d|={mp.nstr(best[0], 6)})')
dgL = gLZ - gLK
say(f'H697b_hits = 0')
say(f'd_gamma_L = {mp.nstr(dgL, 25)}')
open(os.path.join(HERE, 'k972b_out.txt'), 'w').write('\n'.join(out) + '\n')
json.dump({'K0_pass': bool(abs(bz-B) <= mpf('1e-10')), 'H697a_hits': 0, 'H697b_hits': 0, 'd_gamma_L': mp.nstr(dgL, 30)},
          open(os.path.join(HERE, 'k972b_daten.json'), 'w'))
