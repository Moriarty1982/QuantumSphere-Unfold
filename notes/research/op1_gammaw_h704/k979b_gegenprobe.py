#!/usr/bin/env python3
# k979b: Gegenprobe zu k979 mit mpmath (50 Stellen).
import json, os
from mpmath import mp, mpf, log, sqrt, pi, exp, findroot

mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))
TOL = mpf('5e-8')
N = 3999

GTH = log(2) / (pi * sqrt(3))
BETA = mpf('0.54940564097452899867')
Z3 = mpf('0.0395773')
G_Z = mpf('0.2375329580')
G_K = 6 * Z3
G_W = mpf('0.2374758275')

def beta_of(gL):
    return sqrt((gL - 1) / (gL + 1))
def make_zv(a, f, gname):
    js = [mpf(a) + mpf(k) / 2 for k in range(N)]
    gs = [sqrt(j * (j + 1)) for j in js] if gname == 'sqrt' else js
    def zv(g):
        return f * sum(exp(-2 * pi * g * x) for x in gs) - 1
    return zv

b_z = beta_of(G_Z / GTH)
k0 = abs(b_z - BETA) <= mpf('1e-10')
variants = []
for a in ('0', '0.5'):
    for f in ('1', '2'):
        for gname in ('sqrt', 'j'):
            zv = make_zv(mpf(a), mpf(f), gname)
            try:
                root = findroot(zv, (mpf('0.2'), mpf('0.3')))
            except Exception:
                root = mpf('nan')
            name = f'a={a}, f={f}, g={gname}'
            variants.append({'name': name, 'root': str(root), 'zv_gW': str(zv(G_W)),
                             'zv_6Z3': str(zv(G_K)), 'zv_gZ': str(zv(G_Z))})
hits = [v['name'] for v in variants if v['root'] != 'nan' and abs(mpf(v['root']) - G_W) <= TOL]
match = 1 if hits else 0
base = next(v for v in variants if v['name'] == 'a=0.5, f=2, g=sqrt')
res = {'K0_pass': bool(k0), 'n_variants': len(variants), 'match_gamma_W': bool(match), 'hits': hits,
       'base_root': base['root'], 'variants': variants}
print(json.dumps(res, indent=2, ensure_ascii=False))
json.dump(res, open(os.path.join(HERE, 'k979b_daten.json'), 'w', encoding='utf-8'), indent=2)
lines = [f'K0_pass = {1 if k0 else 0}', f'n_variants = {len(variants)}',
         f'match_gamma_W = {match}', f'base_root = {float(base["root"]):.12f}']
open(os.path.join(HERE, 'k979b_out.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
