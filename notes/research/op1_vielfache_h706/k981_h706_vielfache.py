#!/usr/bin/env python3
# k981: H706 — Scan gamma = c*Z3, c in [4,8]: PDG-Fenster, ganzzahlige Treffer, Zaehlkonsistenz.
# Vorab: Vorab_H706_Vielfache.md (Commit a443acf8, vor der Rechnung). Gegenprobe: k981b (mpmath).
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
ME, MMU = 0.51099895, 105.6583755
MT_PDG, SMT = 1776.93, 0.09

def beta_of(gL):
    return math.sqrt((gL - 1) / (gL + 1))
def ratios(r2, th):
    s = [1 + 2 * math.sqrt(r2) * math.cos(th + 2 * math.pi * k / 3) for k in (0, 1, 2)]
    m = sorted(x * x for x in s)
    return [m[0] / m[1], m[2] / m[1]]
def mtau(g):
    th = (math.pi / 4 - g / 2) / 3
    try:
        r2 = brentq(lambda r: ratios(r, th)[0] - ME / MMU, 0.49, 0.52, xtol=1e-15, rtol=8.9e-16)
    except ValueError:
        return float('nan')
    return ratios(r2, th)[1] * MMU
def z_of(g):
    return (mtau(g) - MT_PDG) / SMT
def zaehl_summe(g):
    js = [i / 2 for i in range(1, 4000)]
    return sum(2 * math.exp(-2 * math.pi * g * math.sqrt(j * (j + 1))) for j in js)

def root_param(f, lo, hi, n=800):
    xs = [lo + (hi - lo) * i / n for i in range(n + 1)]
    px, pf = None, None
    for x in xs:
        fx = f(x)
        if fx != fx:
            continue
        if pf is not None and pf * fx < 0:
            return brentq(f, px, x, xtol=1e-15, rtol=8.9e-16)
        px, pf = x, fx
    raise ValueError('no sign change')

say('== K0 ==')
b_z = beta_of(G_Z / GTH)
say(f'  beta(gamma_Z/gamma_T) |d| = {abs(b_z - BETA):.12e}')
k0 = abs(b_z - BETA) <= 1e-10
say(f'K0_pass = {1 if k0 else 0}')

say('== H706a: PDG-Fenster in c (z(c*Z3) = +-2) ==')
c_lo = root_param(lambda c: z_of(c * Z3) + 2, 4.0, 8.0)
c_hi = root_param(lambda c: z_of(c * Z3) - 2, 4.0, 8.0)
say(f'  c_lo = {c_lo:.8f} (z=-2), c_hi = {c_hi:.8f} (z=+2)')
int_hits = [c for c in range(4, 9) if c_lo <= c <= c_hi]
say(f'  ganzzahlige c im PDG-Fenster: {int_hits}')
say(f'  z(6*Z3) = {z_of(6 * Z3):+.6f}')

say('== H706b: Zaehlkonsistenz der ganzen c in [4,8] ==')
zv_int = {}
for c in range(4, 9):
    zv = zaehl_summe(c * Z3) - 1
    zv_int[c] = zv
    say(f'  c = {c}: zv = {zv:+.6e} (konsistent: {abs(zv) <= 1e-9})')
n_zv_int = sum(1 for v in zv_int.values() if abs(v) <= 1e-9)
c_Z = G_Z / Z3
say(f'  c_Z = gamma_Z/Z3 = {c_Z:.8f} (Zaehlwurzel, nicht ganzzahlig: {abs(c_Z - round(c_Z)) > 1e-6})')

unique6 = 1 if int_hits == [6] else 0
say(f'unique_integer_6 = {unique6} (n_zv_int = {n_zv_int})')

say('== key values ==')
say(f'K0_pass = {1 if k0 else 0}')
say(f'c_lo = {c_lo:.10f}')
say(f'c_hi = {c_hi:.10f}')
say(f'n_int_hits = {len(int_hits)}')
say(f'int_hits_6_only = {unique6}')
say(f'n_zv_int = {n_zv_int}')
say(f'c_Z = {c_Z:.10f}')
say(f'z_6Z3 = {z_of(6 * Z3):+.10f}')

with open(os.path.join(HERE, 'k981_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
json.dump({'K0_pass': bool(k0), 'c_lo': c_lo, 'c_hi': c_hi, 'int_hits': int_hits,
           'unique_integer_6': bool(unique6), 'n_zv_int': n_zv_int, 'c_Z': c_Z,
           'z_6Z3': z_of(6 * Z3), 'zv_int': {str(k): v for k, v in zv_int.items()}},
          open(os.path.join(HERE, 'k981_daten.json'), 'w', encoding='utf-8'), indent=2)
