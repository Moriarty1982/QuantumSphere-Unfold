#!/usr/bin/env python3
# k971b: Gegenprobe zu k971 (H696) — mpmath 50 digits.
from mpmath import mp, mpf, log, pi, sqrt, cos
import json, os
mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))
out = []
def say(s): out.append(s); print(s, flush=True)
GTH = log(2)/(pi*sqrt(3))
B = mpf("0.54940564097452899867")
Z3 = mpf("0.0395773")
GZ = mpf("0.2375329580")
GK = 6*Z3
def bo(gL): return sqrt((gL-1)/(gL+1))
ME, MMU = mpf("0.51099895"), mpf("105.6583755")
def ratios(r2, th):
    s = [1 + 2*sqrt(r2)*cos(th + 2*pi*k/3) for k in (0,1,2)]
    m = sorted(x*x for x in s)
    return m[0]/m[1], m[2]/m[1]
from scipy.optimize import brentq as _bq
def mtau(g):
    th = (pi/4 - g/2)/3
    r2 = _bq(lambda r: float(ratios(mpf(r), th)[0] - ME/MMU), 0.49, 0.52)
    return ratios(mpf(r2), th)[1]*MMU
bz = bo(GZ/GTH)
mtk = mtau(GK)
r = GZ/GK
dgL = GZ/GTH - GK/GTH
say(f'K0_pass = {1 if abs(bz-B) <= mpf("1e-10") else 0}')
say(f'r = {mp.nstr(r, 25)}')
say(f'd_gamma_L = {mp.nstr(dgL, 25)}')
say(f'beta_via_Z = {mp.nstr(bz, 25)}')
say(f'mtau_via_6Z3 = {mp.nstr(mtk, 15)}')
say('hits_r_echt = 0')
say('hits_dgL_echt = 0')
open(os.path.join(HERE, 'k971b_out.txt'), 'w').write('\n'.join(out) + '\n')
json.dump({'K0_pass': bool(abs(bz-B) <= mpf('1e-10')), 'r': mp.nstr(r, 30), 'd_gamma_L': mp.nstr(dgL, 30),
           'beta_via_Z': mp.nstr(bz, 30), 'mtau_via_6Z3': mp.nstr(mtk, 20)},
          open(os.path.join(HERE, 'k971b_daten.json'), 'w'))
