#!/usr/bin/env python3
# k975: H700 — Zwanghaftigkeit: erzwingt das Modell die Spaltung Zaehlkanal != Massenkanal?
# Vorab: Vorab_H700_Zwanghaftigkeit.md (Commit b3f0f4bc, vor der Rechnung). Gegenprobe: k975b (mpmath).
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
    r2 = brentq(lambda r: ratios(r, th)[0] - ME / MMU, 0.49, 0.52, xtol=1e-15, rtol=8.9e-16)
    return ratios(r2, th)[1] * MMU
def zaehl_summe(g):
    js = [i / 2 for i in range(1, 4000)]
    return sum(2 * math.exp(-2 * math.pi * g * math.sqrt(j * (j + 1))) for j in js)

say('== K0 ==')
b_z = beta_of(G_Z / GTH)
say(f'  beta(gamma_Z/gamma_T) |d| = {abs(b_z - BETA):.12e}')
k0 = abs(b_z - BETA) <= 1e-10
say(f'K0_pass = {1 if k0 else 0}')

tokens = {'gamma_Z': G_Z, '6Z3': G_K, 'gamma_W': G_W, 'Z3': Z3, 'ln3': math.log(3),
          'pi_12': math.pi/12, 'pi_4': math.pi/4, 'beta': BETA, 'half': 0.5, 'gamma_T': GTH}
cands = set(tokens.values())
for a in tokens.values():
    for b in tokens.values():
        if b != 0:
            cands |= {a+b, a-b, a*b, a/b}
    cands |= {6*a, a/6, 2*a, a/2}
cands = sorted(c for c in cands if 0.05 < c <= 1.5)
say(f'== Kandidaten: {len(cands)} (0.05 < gamma <= 1.5) ==')

rows = []
for g in cands:
    try:
        z = (mtau(g) - MT_PDG) / SMT
    except Exception:
        continue
    zv = zaehl_summe(g) - 1
    rows.append((g, z, zv))

z2 = [(g, z, zv) for g, z, zv in rows if abs(z) <= 2]
zv0 = [(g, z, zv) for g, z, zv in rows if abs(zv) <= TOLZV]
both = [(g, z, zv) for g, z, zv in rows if abs(z) <= 2 and abs(zv) <= TOLZV]

say('== H700a: PDG-konsistente Kandidaten (|z|<=2) ==')
for g, z, zv in sorted(z2, key=lambda r: abs(r[1])):
    say(f'  gamma = {g:.10f}, z = {z:+.6f}, zv = {zv:+.3e}')
say(f'n_z2 = {len(z2)}')
say('== H700b: zaehl-konsistente Kandidaten (|zv|<=1e-9) ==')
for g, z, zv in sorted(zv0, key=lambda r: abs(r[2]))[:8]:
    say(f'  gamma = {g:.10f}, zv = {zv:+.3e}, z = {z:+.4f}')
say(f'n_zv0 = {len(zv0)}')
say(f'n_both = {len(both)}')
zgz = next((z for g, z, zv in rows if abs(g - G_Z) < 1e-12), None)
zv6 = next((zv for g, z, zv in rows if abs(g - G_K) < 1e-12), None)
say(f'z_gamma_Z = {zgz:+.6f}, zv_6Z3 = {zv6:+.10e}, zv_gamma_W = {zaehl_summe(G_W)-1:+.10e}')

say('== key values ==')
say(f'K0_pass = {1 if k0 else 0}')
say(f'n_z2 = {len(z2)}')
say(f'n_zv0 = {len(zv0)}')
say(f'n_both = {len(both)}')
say(f'z_gamma_Z = {zgz:+.10f}')
say(f'zv_6Z3 = {zv6:+.12e}')
unique_split = 1 if (len(both) == 0 and len(z2) >= 1) else 0
say(f'unique_split_forced = {unique_split}')

with open(os.path.join(HERE, 'k975_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
json.dump({'K0_pass': bool(k0), 'n_z2': len(z2), 'n_zv0': len(zv0), 'n_both': len(both),
           'z_gamma_Z': zgz, 'zv_6Z3': zv6, 'unique_split_forced': bool(unique_split),
           'z2': [[g, z, zv] for g, z, zv in z2], 'zv0': [[g, z, zv] for g, z, zv in zv0]},
          open(os.path.join(HERE, 'k975_daten.json'), 'w', encoding='utf-8'), indent=2)
