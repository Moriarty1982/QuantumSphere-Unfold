#!/usr/bin/env python3
# k979: H704 — ist gamma_W die Zaehlwurzel einer Variante der Zaehlgleichung? 8 Varianten (a, f, g).
# Vorab: Vorab_H704_GammaW_Quelle.md (Commit 7299534a, vor der Rechnung). Gegenprobe: k979b (mpmath).
import json, math, os
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
TOL = 5e-8
N = 3999

out = []
def say(s):
    out.append(s); print(s, flush=True)

GTH = math.log(2) / (math.pi * math.sqrt(3))
BETA = 0.54940564097452899867
Z3 = 0.0395773
G_Z = 0.2375329580
G_K = 6 * Z3
G_W = 0.2374758275

def beta_of(gL):
    return math.sqrt((gL - 1) / (gL + 1))

def make_zv(a, f, gname):
    js = [a + k / 2 for k in range(N)]  # Schritt 0.5 wie k973 (Basis a=0.5: j = 0.5, 1.0, ..., 1999.5)
    if gname == 'sqrt':
        gs = [math.sqrt(j * (j + 1)) for j in js]
    else:
        gs = js
    def zv(g):
        return f * sum(math.exp(-2 * math.pi * g * x) for x in gs) - 1
    return zv

say('== K0 ==')
b_z = beta_of(G_Z / GTH)
say(f'  beta(gamma_Z/gamma_T) |d| = {abs(b_z - BETA):.12e}')
k0 = abs(b_z - BETA) <= 1e-10
say(f'K0_pass = {1 if k0 else 0}')

say('== H704: 8 Varianten, Wurzeln und zv an gamma_W / 6Z3 / gamma_Z ==')
variants = []
for a in (0.0, 0.5):
    for f in (1.0, 2.0):
        for gname in ('sqrt', 'j'):
            zv = make_zv(a, f, gname)
            try:
                root = brentq(zv, 0.2, 0.3, xtol=1e-15, rtol=8.9e-16)
            except ValueError:
                root = float('nan')
            zw, zk, zz = zv(G_W), zv(G_K), zv(G_Z)
            name = f'a={a}, f={f}, g={gname}'
            say(f'  {name:24s}: wurzel = {root:.12f}, zv(gW) = {zw:+.3e}, zv(6Z3) = {zk:+.3e}, zv(gZ) = {zz:+.3e}')
            variants.append({'name': name, 'root': root, 'zv_gW': zw, 'zv_6Z3': zk, 'zv_gZ': zz})

hits = [v['name'] for v in variants if v['root'] == v['root'] and abs(v['root'] - G_W) <= TOL]
say(f'== Match gamma_W (<= 5e-8): {hits} ==')
match_gW = 1 if hits else 0
say(f'match_gamma_W = {match_gW}')

say('== key values ==')
say(f'K0_pass = {1 if k0 else 0}')
say(f'n_variants = {len(variants)}')
say(f'match_gamma_W = {match_gW}')
say(f'base_root = {[v["root"] for v in variants if v["name"] == "a=0.5, f=2.0, g=sqrt"][0]:.12f}')
for v in variants:
    tag = v['name'].replace(' ', '').replace(',', '_').replace('=', '')
    say(f'root_{tag} = {v["root"]:.12f}')

with open(os.path.join(HERE, 'k979_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
json.dump({'K0_pass': bool(k0), 'match_gamma_W': bool(match_gW), 'hits': hits, 'variants': variants},
          open(os.path.join(HERE, 'k979_daten.json'), 'w', encoding='utf-8'), indent=2)
