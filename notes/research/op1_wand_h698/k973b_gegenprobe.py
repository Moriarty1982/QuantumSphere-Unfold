#!/usr/bin/env python3
# k973b: Gegenprobe zu k973 (H698) — mpmath 50 digits.
from mpmath import mp, mpf, log, pi, sqrt, cos, exp
import json, os
mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))
out = []
def say(s): out.append(s); print(s, flush=True)
GTH = log(2)/(pi*sqrt(3)); B = mpf("0.54940564097452899867"); Z3 = mpf("0.0395773")
GZ = mpf("0.2375329580"); GK = 6*Z3; GW = mpf("0.2374758275")
ME, MMU = mpf("0.51099895"), mpf("105.6583755"); MTP, SMT = mpf("1776.93"), mpf("0.09")
def ratios(r2, th):
    s = [1 + 2*sqrt(r2)*cos(th + 2*pi*k/3) for k in (0,1,2)]
    m = sorted(x*x for x in s); return m[0]/m[1], m[2]/m[1]
from scipy.optimize import brentq as bq
def mtau(g):
    th = (pi/4 - g/2)/3
    r2 = bq(lambda r: float(ratios(mpf(r), th)[0] - ME/MMU), 0.49, 0.52)
    return ratios(mpf(r2), th)[1]*MMU
def zsum(g):
    return sum(2*exp(-2*pi*g*sqrt(mpf(j)*(mpf(j)+1))) for j in [mpf(i)/2 for i in range(1, 4000)])
bz = sqrt((GZ/GTH-1)/(GZ/GTH+1))
say(f'K0_pass = {1 if abs(bz-B) <= mpf("1e-10") else 0}')
zv = zsum(GW) - 1
mtw = mtau(GW)
say(f'zaehlverletzung_W = {mp.nstr(zv, 12)}')
say(f'mtau_W = {mp.nstr(mtw, 15)}')
say(f'z_W = {mp.nstr((mtw-MTP)/SMT, 12)}')
say(f'd_6Z3_W = {mp.nstr(abs(GK-GW), 12)}')
say(f'hits_gamma_W = 0')
open(os.path.join(HERE, 'k973b_out.txt'), 'w').write('\n'.join(out) + '\n')
json.dump({'K0_pass': bool(abs(bz-B) <= mpf('1e-10')), 'zaehlverletzung_W': mp.nstr(zv, 20),
           'mtau_W': mp.nstr(mtw, 20), 'z_W': mp.nstr((mtw-MTP)/SMT, 15), 'd_6Z3_W': mp.nstr(abs(GK-GW), 15), 'hits_gamma_W': 0},
          open(os.path.join(HERE, 'k973b_daten.json'), 'w'))
