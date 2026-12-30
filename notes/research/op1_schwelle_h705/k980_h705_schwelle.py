#!/usr/bin/env python3
# k980: H705 — Schwellenempfindlichkeit: bei welchem T (z-Schwelle) bzw. V (zv-Toleranz) kippt n_both auf >= 1?
# Vorab: Vorab_H705_Schwellenempfindlichkeit.md (Commit 6897c7d0, vor der Rechnung). Gegenprobe: k980b (mpmath).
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

rows = []
for g in cands:
    try:
        z = (mtau(g) - MT_PDG) / SMT
    except Exception:
        continue
    zv = zaehl_summe(g) - 1
    rows.append((g, z, zv))

TOLZV0 = 1e-9
n_both_2 = sum(1 for g, z, zv in rows if abs(z) <= 2 and abs(zv) <= TOLZV0)
n_z2 = sum(1 for g, z, zv in rows if abs(z) <= 2)
n_zv0 = sum(1 for g, z, zv in rows if abs(zv) <= TOLZV0)

# T*: kleinste z-Schwelle mit n_both >= 1 (zv-Toleranz fest 1e-9)
T_star = None
t = 1.5
while t <= 3.5 + 1e-12:
    if any(abs(z) <= t and abs(zv) <= TOLZV0 for g, z, zv in rows):
        T_star = t
        break
    t += 1e-3
# V*: kleinste zv-Toleranz mit n_both >= 1 (z-Schwelle fest 2)
V_star = None
v = 1e-9
while v <= 1e-2:
    if any(abs(z) <= 2 and abs(zv) <= v for g, z, zv in rows):
        V_star = v
        break
    v *= 1.5
zgz = next(z for g, z, zv in rows if abs(g - G_Z) < 1e-12)
zv6 = next(zv for g, z, zv in rows if abs(g - G_K) < 1e-12)

say(f'== H705: n_both(T=2, V=1e-9) = {n_both_2}, n_z2 = {n_z2}, n_zv0 = {n_zv0} ==')
say(f'  T* = {T_star:.4f} (z(gamma_Z) = {zgz:.6f}), V* = {V_star:.6e} (zv(6Z3) = {zv6:.6e})')
robust = 1 if (T_star is not None and T_star <= 2 and V_star is not None and V_star <= TOLZV0) else 0
say(f'  robust = {robust} (T*<=2 und V*<=1e-9)')

say('== key values ==')
say(f'K0_pass = {1 if k0 else 0}')
say(f'n_both_2 = {n_both_2}')
say(f'n_z2 = {n_z2}')
say(f'n_zv0 = {n_zv0}')
say(f'T_star = {T_star:.6f}')
say(f'V_star = {V_star:.9e}')
say(f'z_gamma_Z = {zgz:+.10f}')
say(f'zv_6Z3 = {zv6:+.12e}')
say(f'robust = {robust}')

with open(os.path.join(HERE, 'k980_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
json.dump({'K0_pass': bool(k0), 'n_both_2': n_both_2, 'n_z2': n_z2, 'n_zv0': n_zv0,
           'T_star': T_star, 'V_star': V_star, 'z_gamma_Z': zgz, 'zv_6Z3': zv6, 'robust': bool(robust)},
          open(os.path.join(HERE, 'k980_daten.json'), 'w', encoding='utf-8'), indent=2)
