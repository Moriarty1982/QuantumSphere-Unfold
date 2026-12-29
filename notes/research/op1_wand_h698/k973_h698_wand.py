#!/usr/bin/env python3
# k973: H698 — gamma_W = 0,2374758275 als Wandwert-Brücke: Zaehlverletzung, m_tau, Kodierung.
# Vorab: Vorab_H697_H698_Frame_Wand.md (Commit 3b04c057). Gegenprobe: k973b (mpmath).
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
TOL = 5e-8

out = []
def say(s):
    out.append(s); print(s, flush=True)

GTH = math.log(2) / (math.pi * math.sqrt(3))
BETA = 0.54940564097452899867
Z3 = 0.0395773
G_Z = 0.2375329580
G_K = 6 * Z3
G_W = 0.2374758275          # E4 / H633
ME, MMU = 0.51099895, 105.6583755
MT_PDG, SMT = 1776.93, 0.09

def ratios(r2, th):
    s = [1 + 2 * math.sqrt(r2) * math.cos(th + 2 * math.pi * k / 3) for k in (0, 1, 2)]
    m = sorted(x * x for x in s)
    return [m[0] / m[1], m[2] / m[1]]
from scipy.optimize import brentq
def mtau(g):
    th = (math.pi / 4 - g / 2) / 3
    r2 = brentq(lambda r: ratios(r, th)[0] - ME / MMU, 0.49, 0.52)
    return ratios(r2, th)[1] * MMU

def zaehl_summe(g):
    js = [i / 2 for i in range(1, 4000)]
    return sum(2 * math.exp(-2 * math.pi * g * math.sqrt(j * (j + 1))) for j in js)

say('== K0 ==')
b_z = math.sqrt((G_Z / GTH - 1) / (G_Z / GTH + 1))
say(f'  beta(gamma_Z/gamma_T) = {b_z!r}, |d| = {abs(b_z - BETA):.3e}')
say(f'  gamma_T(1/2) = {GTH!r}')
k0 = abs(b_z - BETA) <= 1e-10
say(f'K0_pass = {1 if k0 else 0}')

say('== H698a: Zaehlverletzung gamma_W (H633: 4,7e-4) ==')
zv = zaehl_summe(G_W) - 1
zv_z = zaehl_summe(G_Z) - 1
say(f'  sum(gamma_W) - 1 = {zv:.6e}  (H633: 4,7e-4); sum(gamma_Z) - 1 = {zv_z:.3e}')

say('== H698b: m_tau(gamma_W) vs PDG 2026 ==')
mtw = mtau(G_W)
zw = (mtw - MT_PDG) / SMT
say(f'  m_tau(gamma_W) = {mtw:.4f}, z vs PDG2026 = {zw:.4f}  (H633: 1776,997, z=0,75)')
mtk = mtau(G_K)
say(f'  m_tau(6*Z3)   = {mtk:.4f}, z = {(mtk - MT_PDG) / SMT:.4f}')

say('== H698c: |6*Z3 - gamma_W| und Kodierung ==')
d = abs(G_K - G_W)
say(f'  |6*Z3 - gamma_W| = {d:.6e}  (TOL 5e-8: {"HIT" if d <= TOL else "kein Hit"})')
cands = {'ln3': math.log(3), 'ln3/2': math.log(3)/2, 'ln3/3': math.log(3)/3, 'ln3/4': math.log(3)/4,
         'ln3/5': math.log(3)/5, 'pi/12': math.pi/12, 'Z3': Z3, 'beta': BETA, 'beta/2': BETA/2,
         '1/ln3': 1/math.log(3), 'ln3/gamma_L': math.log(3)/(G_Z/GTH), 'eps/ln3': math.atanh(BETA)/math.log(3)}
hits = [(n, c, sh) for n, c in cands.items() for sh in (0.0, 0.5, -0.5) if abs(c + sh - G_W) <= TOL]
for n, c, sh in hits:
    say(f'  HIT: {n} = {c!r} shift {sh} |d|={abs(c+sh-G_W):.2e}')
say(f'  Kodierungs-Treffer fuer gamma_W: {len(hits)}')

say('== key values ==')
say(f'K0_pass = {1 if k0 else 0}')
say(f'zaehlverletzung_W = {zv:.10e}')
say(f'mtau_W = {mtw!r}')
say(f'z_W = {zw!r}')
say(f'd_6Z3_W = {d:.10e}')
say(f'hits_gamma_W = {len(hits)}')

with open(os.path.join(HERE, 'k973_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
json.dump({'K0_pass': bool(k0), 'zaehlverletzung_W': zv, 'mtau_W': mtw, 'z_W': zw,
           'd_6Z3_W': d, 'hits_gamma_W': len(hits)},
          open(os.path.join(HERE, 'k973_daten.json'), 'w', encoding='utf-8'), indent=2)
