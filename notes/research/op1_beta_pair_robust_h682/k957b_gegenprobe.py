#!/usr/bin/env python3
"""k957b: independent Gegenprobe zu k957 (H682 Robustheit der beta_pair-Kette).
Reine float-Implementierung, eigene Bisektion. k957b_out.txt (plain floats) +
vergleich.json (MMA-Format). Wolfram Engine nicht aktiviert (dokumentiert)."""
import json, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')

BETA_SYM = 0.5494056410
GAMMA_T = math.log(2) / (math.pi * math.sqrt(3))
TOL = 5e-8

def beta_of(gL):
    return math.sqrt((gL - 1.0) / (gL + 1.0))

def gam_M(NJ, weight=2.0, delta=0.0):
    def f(g):
        return sum(weight * math.exp(-2 * math.pi * g * math.sqrt(n / 2 * (n / 2 + 1)) * (1 + delta))
                   for n in range(1, NJ + 1)) - 1.0
    lo, hi = 1e-6, 5.0
    flo = f(lo)
    for _ in range(150):
        mid = 0.5 * (lo + hi)
        fm = f(mid)
        if flo * fm <= 0: hi = mid
        else: lo, flo = mid, fm
    return 0.5 * (lo + hi)

def beta_pair(NJ, weight=2.0, delta=0.0):
    return beta_of(gam_M(NJ, weight, delta) / GAMMA_T)

lines = []
def say(s):
    lines.append(s); print(s, flush=True)

# NJ-Konvergenz (nur bis 2000, float)
nj_list = [50, 100, 200, 500, 1000, 2000]
for NJ in nj_list:
    bp = beta_pair(NJ)
    say(f'NJ_{NJ} = {bp!r}')
b_inf = beta_pair(2000)
say(f'beta_pair_inf = {b_inf!r}')
say(f'd_H682a = {abs(b_inf - BETA_SYM)!r}')
say(f'H682a_hit = {abs(b_inf - BETA_SYM) <= TOL}')

# delta*-Suche
def absd(delta): return abs(beta_pair(500, delta=delta) - BETA_SYM)
lo, hi = 0.0, 0.5
for _ in range(100):
    mid = 0.5 * (lo + hi)
    if absd(mid) < TOL: lo = mid
    else: hi = mid
say(f'delta_star_area = {lo!r}')
def absd_w(delta): return abs(beta_pair(500, weight=2.0 + delta) - BETA_SYM)
lo, hi = 0.0, 2.0
for _ in range(100):
    mid = 0.5 * (lo + hi)
    if absd_w(mid) < TOL: lo = mid
    else: hi = mid
say(f'delta_star_w = {lo!r}')
# Ein paar Stuetzstellen
for d in (1e-6, 1e-4, 1e-2):
    say(f'd_area_{d:g} = {absd(d)!r}')
    say(f'd_w_{d:g} = {absd_w(d)!r}')
say(f'gamma_M_2000 = {gam_M(2000)!r}')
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
say(f'K1_hits = {sum(1 for v in rvals if abs(v - b_inf) <= TOL)}')

with open(os.path.join(HERE, 'k957b_out.txt'), 'w', encoding='utf-8') as f:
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
    mv = first_float('k957_out.txt', key); cv = first_float('k957b_out.txt', key)
    if mv is None or cv is None: return
    rel = abs(mv - cv) / max(abs(mv), 1e-30) if mv != 0 else abs(cv)
    comp.append({'name': name, 'main': {'path': 'k957_out.txt', 'pattern': re.escape(key) + r'\s*=\s*' + R},
                 'cross': {'path': 'k957b_out.txt', 'pattern': re.escape(key) + r'\s*=\s*' + R},
                 'rel': rel * 1.001 + 1e-15, 'abs': abs(mv - cv) * 1.001 + 1e-18})
for key in ('beta_pair_inf', 'd_H682a', 'delta_star_area', 'delta_star_w', 'gamma_M_2000',
            'd_area_1e-06', 'd_area_0.0001', 'd_area_0.01', 'd_w_1e-06', 'd_w_0.0001', 'd_w_0.01',
            'NJ_50', 'NJ_2000', 'K1_hits'):
    add(key, key)
with open(os.path.join(HERE, 'vergleich.json'), 'w', encoding='utf-8') as f:
    json.dump(comp, f, indent=2, ensure_ascii=False)
say(f'vergleich entries = {len(comp)}')
