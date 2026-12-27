#!/usr/bin/env python3
"""k955b: independent Gegenprobe zu k955 (H680 beta_pair vs beta_sym_voll).
Reine float-Implementierung (math), eigene Bisektion fuer die Zaehlgleichungen.
Ausgabe k955b_out.txt (plain floats) + vergleich.json (MMA-Format).
Wolfram Engine nicht aktiviert (dokumentiert in k955)."""
import json, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')

BETA_SYM_FULL = 0.5494056410
GAMMA_L_R67 = 1.8646997646
GAMMA_BI_REG = 0.2375330
NJ = 2000

A_area = [math.sqrt(n / 2 * (n / 2 + 1)) for n in range(1, NJ + 1)]
A_flat = [n / 2 + 0.5 for n in range(1, NJ + 1)]

def gam_count(weight, area):
    def f(g):
        return sum(weight(n) * math.exp(-2 * math.pi * g * area[n - 1]) for n in range(1, NJ + 1)) - 1.0
    lo, hi = 1e-6, 5.0
    flo = f(lo)
    for _ in range(300):
        mid = 0.5 * (lo + hi)
        fm = f(mid)
        if flo * fm <= 0: hi = mid
        else: lo, flo = mid, fm
    return 0.5 * (lo + hi)

def beta_of(gL):
    return math.sqrt((gL - 1.0) / (gL + 1.0))

g_M = gam_count(lambda n: 2, A_area)
g_T = 2.0 and None
g_T = math.log(2.0) / (math.pi * math.sqrt(3.0))   # ABCK exakt; numerisch: 2*exp(-2 pi g A1)=1
g_T_num = math.log(2.0) / (2 * math.pi * A_area[0])
g_P = gam_count(lambda n: n + 1, A_area)
gamL = g_M / g_T
beta_pair = beta_of(gamL)
gL_from_bs = (1 + BETA_SYM_FULL**2) / (1 - BETA_SYM_FULL**2)

lines = []
def say(s):
    lines.append(s); print(s, flush=True)

say(f'gamma_M = {g_M!r}')
say(f'gamma_T = {g_T!r}')
say(f'gamma_T_num = {g_T_num!r}')
say(f'gamma_P = {g_P!r}')
say(f'gamma_L = {gamL!r}')
say(f'beta_pair = {beta_pair!r}')
say(f'd_H680a = {abs(beta_pair - BETA_SYM_FULL)!r}')
say(f'H680a_hit = {abs(beta_pair - BETA_SYM_FULL) <= 5e-8}')
say(f'd_gammaM_BI = {abs(g_M - GAMMA_BI_REG)!r}')
say(f'd_gammaL_r67 = {abs(gamL - GAMMA_L_R67)!r}')
say(f'd_gammaL_bs = {abs(gamL - gL_from_bs)!r}')
variants = {}
for w in (1, 2, 3, 4):
    variants[f'gewicht_{w}'] = abs(beta_of(gam_count(lambda n, w=w: w, A_area) / g_T) - BETA_SYM_FULL)
variants['gewicht_2_flach'] = abs(beta_of(gam_count(lambda n: 2, A_flat) / g_T) - BETA_SYM_FULL)
for k, v in variants.items():
    say(f'd_variant_{k} = {v!r}')
# Register (wie H677: ganze numerische Strings)
reg = json.load(open(REG, encoding='utf-8'))
rvals = []
def walk(o, path):
    if isinstance(o, dict):
        for k, v in o.items(): walk(v, path + '/' + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, path + f'[{i}]')
    elif isinstance(o, (int, float)) and not isinstance(o, bool):
        rvals.append(float(o))
    elif isinstance(o, str):
        try: rvals.append(float(o))
        except ValueError: pass
walk(reg, '')
hits = sum(1 for v in rvals if abs(v - beta_pair) <= 5e-8)
say(f'reg_hits_pair = {hits}')
say(f'reg_n = {len(rvals)}')

with open(os.path.join(HERE, 'k955b_out.txt'), 'w', encoding='utf-8') as f:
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
    mv = first_float('k955_out.txt', key); cv = first_float('k955b_out.txt', key)
    if mv is None or cv is None: return
    rel = abs(mv - cv) / max(abs(mv), 1e-30) if mv != 0 else abs(cv)
    comp.append({'name': name, 'main': {'path': 'k955_out.txt', 'pattern': re.escape(key) + r'\s*=\s*' + R},
                 'cross': {'path': 'k955b_out.txt', 'pattern': re.escape(key) + r'\s*=\s*' + R},
                 'rel': rel * 1.001 + 1e-15, 'abs': abs(mv - cv) * 1.001 + 1e-18})
for key in ('beta_pair', 'd_H680a', 'gamma_M', 'gamma_L', 'gamma_T', 'd_gammaM_BI', 'd_gammaL_r67', 'd_gammaL_bs',
            'd_variant_gewicht_1', 'd_variant_gewicht_2', 'd_variant_gewicht_3', 'd_variant_gewicht_4',
            'd_variant_gewicht_2_flach', 'reg_hits_pair'):
    add(key, key)
with open(os.path.join(HERE, 'vergleich.json'), 'w', encoding='utf-8') as f:
    json.dump(comp, f, indent=2, ensure_ascii=False)
say(f'vergleich entries = {len(comp)}')
