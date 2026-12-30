#!/usr/bin/env python3
# k974b: Gegenprobe zu k974 mit mpmath (50 Stellen).
import json, os
from mpmath import mp, mpf, log, sqrt, pi, cos, findroot

mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))

GTH = log(2) / (pi * sqrt(3))
BETA = mpf('0.54940564097452899867')
Z3 = mpf('0.0395773')
G_Z = mpf('0.2375329580')
G_K = 6 * Z3
ME, MMU = mpf('0.51099895'), mpf('105.6583755')
MT_PDG, SMT = mpf('1776.93'), mpf('0.09')

def beta_of(gL):
    return sqrt((gL - 1) / (gL + 1))
def ratios(r2, th):
    s = [1 + 2 * sqrt(r2) * cos(th + 2 * pi * k / 3) for k in (0, 1, 2)]
    m = sorted(x * x for x in s)
    return [m[0] / m[1], m[2] / m[1]]
def mtau(g):
    th = (pi / 4 - g / 2) / 3
    f = lambda r: ratios(r, th)[0] - ME / MMU
    r2 = findroot(f, (mpf('0.49'), mpf('0.52')))
    return ratios(r2, th)[1] * MMU

b_z = beta_of(G_Z / GTH)
z_k = (mtau(G_K) - MT_PDG) / SMT
k0 = abs(b_z - BETA) <= mpf('1e-10') and abs(z_k) < 1  # gleiches Kriterium wie k974

tokens = [G_Z, G_K, mpf('0.2374758275'), Z3, log(3), pi/12, pi/4, BETA, mpf('0.5'), GTH]
cands = set(tokens)
for a in tokens:
    for b in tokens:
        if b != 0:
            cands |= {a+b, a-b, a*b, a/b}
    cands |= {6*a, a/6, 2*a, a/2}
scalar_tokens = [G_K, Z3, log(3), pi/12, pi/4, log(3)/6, 6*pi/12]
hits = []
for g in sorted(cands):
    if g <= mpf('0.05') or g > mpf('1.5'):
        continue
    try:
        z = (mtau(g) - MT_PDG) / SMT
    except Exception:
        continue
    if abs(z) <= 2:
        inv = any(abs(g - v) <= mpf('1e-40') for v in scalar_tokens)
        hits.append((g, z, inv))
n_scalar = sum(1 for _, _, inv in hits if inv)
res = {'K0_pass': bool(k0), 'n_hits_z2': len(hits), 'n_hits_scalar': n_scalar,
       'six_phi_unique_scalar_hit': bool(n_scalar == 1 and any(abs(g - G_K) <= mpf('1e-40') and inv for g, _, inv in hits)),
       'beta_absdiff': str(abs(b_z - BETA)), 'z_6Z3': str(z_k),
       'hits': [[str(g), str(z), inv] for g, z, inv in hits]}
print(json.dumps(res, indent=2, ensure_ascii=False))
json.dump(res, open(os.path.join(HERE, 'k974b_daten.json'), 'w', encoding='utf-8'), indent=2)
lines = [
    f'K0_pass = {1 if res["K0_pass"] else 0}',
    f'n_hits_z2 = {res["n_hits_z2"]}',
    f'n_hits_scalar = {res["n_hits_scalar"]}',
    f'six_phi_unique_scalar_hit = {1 if res["six_phi_unique_scalar_hit"] else 0}',
    f'beta_absdiff = {res["beta_absdiff"]}',
    f'z_6Z3 = {res["z_6Z3"]}',
]
open(os.path.join(HERE, 'k974b_out.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
