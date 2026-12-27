#!/usr/bin/env python3
"""k956b: independent Gegenprobe zu k956 (H681 Massen-chi2).
Reine float-Implementierung, eigene Bisektion (kein Sekant), anderes Gitter.
k956b_out.txt (plain floats) + vergleich.json (MMA-Format).
Wolfram Engine nicht aktiviert (dokumentiert in k956)."""
import json, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')

BETA_SYM = 0.5494056410
ME_PDG = 0.51099895069; SE = 1.6e-10
MMU = 105.6583755; MTAU = 1776.93; SMTAU = 0.09
MZ = 91.1880; MW = 80.3625; SW = 0.0077
GT = math.log(2) / (math.pi * math.sqrt(3))
TOL = 5e-8

def gL(b): return (1 + b * b) / (1 - b * b)
def zW(b):
    g = gL(b)
    return (MZ * g / math.sqrt(1 + g * g) - MW) / SW

def ratios(r2, t):
    s = [1 + 2 * math.sqrt(r2) * math.cos(t + 2 * math.pi * i / 3) for i in range(3)]
    m = sorted(x * x for x in s)
    return [x / m[1] for x in m]

def root_r2(t):
    target = ME_PDG / MMU
    # eigene Bisektion: Vorzeichenwechsel auf Gitter suchen, Wurzel naechst 0.5
    best = None
    px, pf = 1e-4, ratios(1e-4, t)[0] - target
    N = 800
    for i in range(1, N + 1):
        x = 1e-4 + (2.0 - 1e-4) * i / N
        fx = ratios(x, t)[0] - target
        if pf * fx <= 0:
            a, b, fa = px, x, pf
            for _ in range(150):
                m = 0.5 * (a + b)
                fm = ratios(m, t)[0] - target
                if fa * fm <= 0: b = m
                else: a, fa = m, fm
            r = 0.5 * (a + b)
            if best is None or abs(r - 0.5) < abs(best - 0.5): best = r
        px, pf = x, fx
    return best

def mtau_me(b):
    gg = gL(b) * GT
    t = (math.pi / 4 - gg / 2) / 3
    rr = ratios(root_r2(t), t)
    return rr[2] * MMU, rr[0] * MMU

def zT(b): return (mtau_me(b)[0] - MTAU) / SMTAU
def zE(b): return (mtau_me(b)[1] - ME_PDG) / SE

lines = []
def say(s):
    lines.append(s); print(s, flush=True)

N = 50000
best = (float('inf'), None)
bzw = (float('inf'), None); bzt = (float('inf'), None); bze = (float('inf'), None)
for i in range(N):
    b = 0.50 + 0.10 * (i + 0.5) / N
    zw = zW(b); zt = zT(b); ze = zE(b)
    c = zw * zw + zt * zt + ze * ze
    if c < best[0]: best = (c, b)
    if abs(zw) < bzw[0]: bzw = (abs(zw), b)
    if abs(zt) < bzt[0]: bzt = (abs(zt), b)
    if abs(ze) < bze[0]: bze = (abs(ze), b)
beta_star, chi2_min = best[1], best[0]
chi2_bs = zW(BETA_SYM)**2 + zT(BETA_SYM)**2 + zE(BETA_SYM)**2
say(f'beta_star = {beta_star!r}')
say(f'chi2_min = {chi2_min!r}')
say(f'chi2_beta_sym = {chi2_bs!r}')
say(f'd_H681a = {abs(beta_star - BETA_SYM)!r}')
say(f'H681a_hit = {abs(beta_star - BETA_SYM) <= TOL}')
say(f'dchi2 = {chi2_bs - chi2_min!r}')
say(f'argmin_zw = {bzw[1]!r}')
say(f'argmin_zt = {bzt[1]!r}')
say(f'argmin_ze = {bze[1]!r}')
say(f'zW_bs = {zW(BETA_SYM)!r}')
say(f'zT_bs = {zT(BETA_SYM)!r}')
say(f'zE_bs = {zE(BETA_SYM)!r}')
reg = json.load(open(REG, encoding='utf-8'))
rvals = []
def walk(o):
    if isinstance(o, dict):
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
    elif isinstance(o, (int, float)) and not isinstance(o, bool): rvals.append(float(o))
    elif isinstance(o, str):
        try: rvals.append(float(o))
        except ValueError: pass
walk(reg)
hits = sum(1 for v in rvals if abs(v - beta_star) <= TOL)
say(f'K1_hits = {hits}')

with open(os.path.join(HERE, 'k956b_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines) + '\n')

def first_float(path, key):
    for ln in open(os.path.join(HERE, path), encoding='utf-8'):
        if key in ln:
            m = re.search(r'([0-9]+\.?[0-9]*(?:[eE][+-]?[0-9]+)?)', ln.split(key, 1)[1])
            if m: return float(m.group(1))
    return None
R = r'([0-9.eE+-]+)'
comp = []
def add(name, key):
    mv = first_float('k956_out.txt', key); cv = first_float('k956b_out.txt', key)
    if mv is None or cv is None: return
    rel = abs(mv - cv) / max(abs(mv), 1e-30) if mv != 0 else abs(cv)
    comp.append({'name': name, 'main': {'path': 'k956_out.txt', 'pattern': re.escape(key) + r'\s*=\s*' + R},
                 'cross': {'path': 'k956b_out.txt', 'pattern': re.escape(key) + r'\s*=\s*' + R},
                 'rel': rel * 1.001 + 1e-15, 'abs': abs(mv - cv) * 1.001 + 1e-18})
for key in ('beta_star', 'chi2_min', 'chi2_beta_sym', 'd_H681a', 'dchi2', 'argmin_zw', 'argmin_zt',
            'argmin_ze', 'zW_bs', 'zT_bs', 'zE_bs', 'K1_hits'):
    add(key, key)
with open(os.path.join(HERE, 'vergleich.json'), 'w', encoding='utf-8') as f:
    json.dump(comp, f, indent=2, ensure_ascii=False)
say(f'vergleich entries = {len(comp)}')
