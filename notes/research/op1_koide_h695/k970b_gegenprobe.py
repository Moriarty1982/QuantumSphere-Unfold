#!/usr/bin/env python3
# k970b: Gegenprobe zu k970 (H695) — mpmath 50 digits.
from mpmath import mp, mpf, log, pi, sqrt
import json, os
mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))
out = []
def say(s): out.append(s); print(s, flush=True)
GTH = log(2)/(pi*sqrt(3))
B = mpf("0.54940564097452899867")
Z3 = mpf("0.0395773")
GMZ = mpf("0.2375329580")
def bo(gL): return sqrt((gL-1)/(gL+1))
bz = bo(GMZ/GTH)
bk = bo(6*Z3/GTH)
gLs = (1+B**2)/(1-B**2)
gMs = gLs*GTH
say(f'K0_pass = {1 if abs(bz-B) <= mpf("1e-10") else 0}')
say(f'beta_koide = {mp.nstr(bk, 25)}')
say(f'd_koide = {mp.nstr(abs(bk-B), 10)}')
say(f'hit_5e-8 = {1 if abs(bk-B) <= mpf("5e-8") else 0}')
say(f'gamma_M_star = {mp.nstr(gMs, 25)}')
say(f'gamma_M_star_over_Z3 = {mp.nstr(gMs/Z3, 15)}')
open(os.path.join(HERE, 'k970b_out.txt'), 'w').write('\n'.join(out) + '\n')
json.dump({'beta_koide': mp.nstr(bk, 30), 'd_koide': mp.nstr(abs(bk-B), 20), 'hit': bool(abs(bk-B) <= mpf('5e-8')),
           'gamma_M_star': mp.nstr(gMs, 30), 'gamma_M_star_over_Z3': mp.nstr(gMs/Z3, 20)},
          open(os.path.join(HERE, 'k970b_daten.json'), 'w'))
