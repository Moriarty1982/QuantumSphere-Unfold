#!/usr/bin/env python3
"""k958b: independent Gegenprobe zu k958 (H683 Zwang der Zaehlregel).
Float + numpy (eigene su(2)-Matrizen, eigener j0-Scan). k958b_out.txt (plain
floats) + vergleich.json (MMA-Format). Wolfram Engine nicht aktiviert."""
import json, math, os, re
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')

BETA_SYM = 0.5494056410
TOL = 5e-8
NJ = 500

def gam_M():
    def f(g):
        return sum(2.0 * math.exp(-2 * math.pi * g * math.sqrt(n / 2 * (n / 2 + 1))) for n in range(1, NJ + 1)) - 1.0
    lo, hi = 1e-6, 5.0
    flo = f(lo)
    for _ in range(150):
        mid = 0.5 * (lo + hi)
        fm = f(mid)
        if flo * fm <= 0: hi = mid
        else: lo, flo = mid, fm
    return 0.5 * (lo + hi)

def beta_of(gL):
    return math.sqrt((gL - 1.0) / (gL + 1.0))

def casimir_check(j):
    d = int(2 * j + 1)
    Jz = np.diag([j - m for m in range(d)]).astype(complex)
    Jp = np.zeros((d, d), dtype=complex)
    for m in range(d - 1):
        Jp[m + 1, m] = math.sqrt(j * (j + 1) - (j - m) * (j - m - 1))
    Jm = Jp.T.conj()
    Jx = (Jp + Jm) / 2
    Jy = (Jp - Jm) / (2j)
    J2 = Jx @ Jx + Jy @ Jy + Jz @ Jz
    ev = np.linalg.eigvalsh(J2)
    return max(abs(ev - j * (j + 1)))

lines = []
def say(s):
    lines.append(s); print(s, flush=True)

g_M = gam_M()
GAMMA_T_HALF = math.log(2) / (math.pi * math.sqrt(3))
bp = beta_of(g_M / GAMMA_T_HALF)
say(f'beta_pair = {bp!r}')
say(f'd_K0 = {abs(bp - BETA_SYM)!r}')

say('== H683a (float, numpy eigvalsh) ==')
casimir_ok = True
for j in (0.5, 1.0, 1.5, 2.0, 2.5, 3.0):
    dev = casimir_check(j)
    ok = dev < 1e-10
    casimir_ok = casimir_ok and ok
    say(f'j_{j:g}_casimir_dev = {dev!r}')
say(f'H683a_casimir = {casimir_ok}')

say('== H683c j0-Scan (float) ==')
j0_list = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0]
hits = []
for j0 in j0_list:
    A = math.sqrt(j0 * (j0 + 1))
    gT = math.log(2) / (2 * math.pi * A)
    b = beta_of(g_M / gT)
    d = abs(b - BETA_SYM)
    hit = d <= TOL
    if hit: hits.append(j0)
    say(f'beta_j0_{j0:g} = {b!r}')
    say(f'd_j0_{j0:g} = {d!r}')
say(f'H683c_hits = {hits}')
say(f'H683c_only_half = {hits == [0.5]}')
say(f'gamma_M = {g_M!r}')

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
hit_betas = [beta_of(g_M / (math.log(2) / (2 * math.pi * math.sqrt(j0 * (j0 + 1))))) for j0 in hits]
say(f'K1_hits = {sum(1 for v in rvals for b in hit_betas if abs(v - b) <= TOL)}')

with open(os.path.join(HERE, 'k958b_out.txt'), 'w', encoding='utf-8') as f:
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
    mv = first_float('k958_out.txt', key); cv = first_float('k958b_out.txt', key)
    if mv is None or cv is None: return
    rel = abs(mv - cv) / max(abs(mv), 1e-30) if mv != 0 else abs(cv)
    comp.append({'name': name, 'main': {'path': 'k958_out.txt', 'pattern': re.escape(key) + r'\s*=\s*' + R},
                 'cross': {'path': 'k958b_out.txt', 'pattern': re.escape(key) + r'\s*=\s*' + R},
                 'rel': rel * 1.001 + 1e-15, 'abs': abs(mv - cv) * 1.001 + 1e-18})
for key in ('beta_pair', 'd_K0', 'gamma_M', 'beta_j0_0.5', 'd_j0_0.5', 'beta_j0_1.0', 'd_j0_1.0',
            'beta_j0_2.0', 'd_j0_2.0', 'beta_j0_5.0', 'd_j0_5.0', 'K1_hits',
            'j_0.5_casimir_dev', 'j_3.0_casimir_dev'):
    add(key, key)
with open(os.path.join(HERE, 'vergleich.json'), 'w', encoding='utf-8') as f:
    json.dump(comp, f, indent=2, ensure_ascii=False)
say(f'vergleich entries = {len(comp)}')
