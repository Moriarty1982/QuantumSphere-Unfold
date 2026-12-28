#!/usr/bin/env python3
"""k960b: independent Gegenprobe zu k960 (H685 OP3 Biegung/Koide).
Reine float-Implementierung. k960b_out.txt (plain floats) + vergleich.json (MMA).
Wolfram Engine nicht aktiviert (dokumentiert in k960)."""
import json, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')

BETA_SYM_FULL = 0.5494056410
GAMMA_T = math.log(2) / (math.pi * math.sqrt(3))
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

lines = []
def say(s):
    lines.append(s); print(s, flush=True)

g_M = gam_M()
gamL = g_M / GAMMA_T
bp = beta_of(gamL)
biegung = math.pi / 4 - 2.0 / 3.0
half_gM = g_M / 2.0
d_a = abs(biegung - half_gM)
say(f'gamma_M = {g_M!r}')
say(f'beta_pair = {bp!r}')
say(f'biegung = {biegung!r}')
say(f'gamma_M_halb = {half_gM!r}')
say(f'd_H685a = {d_a!r}')
say(f'H685a_hit = {d_a <= TOL}')
targets = {'K': 2.0 / 3.0, 'ov': 0.5, 'pi4': math.pi / 4}
funcs = {'gamma_M/2': half_gM, '1-bp': 1 - bp, '(1-bp)/(1+bp)': (1 - bp) / (1 + bp),
         'bp^2': bp * bp, '1-gamma_M': 1 - g_M, 'gamma_M/gamma_L': g_M / gamL,
         'gamma_T*pi': GAMMA_T * math.pi, '2*gM*bp': 2 * g_M * bp, '(1+bp)/2': (1 + bp) / 2,
         'gM*gT': g_M * GAMMA_T, 'gL/gM': gamL / g_M, 'bp*gM': bp * g_M,
         '1/(2*gL)': 1 / (2 * gamL), 'gM/(2pi)': g_M / (2 * math.pi), 'artanh(bp)/2': math.atanh(bp) / 2}
hits = sum(1 for tv in targets.values() for fv in funcs.values() if abs(fv - tv) <= TOL)
say(f'H685b_hits = {hits}')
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
say(f'K1_hits_biegung = {sum(1 for v in rvals if abs(v - biegung) <= TOL)}')
say(f'K1_hits_gM2 = {sum(1 for v in rvals if abs(v - half_gM) <= TOL)}')

with open(os.path.join(HERE, 'k960b_out.txt'), 'w', encoding='utf-8') as f:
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
    mv = first_float('k960_out.txt', key); cv = first_float('k960b_out.txt', key)
    if mv is None or cv is None: return
    rel = abs(mv - cv) / max(abs(mv), 1e-30) if mv != 0 else abs(cv)
    comp.append({'name': name, 'main': {'path': 'k960_out.txt', 'pattern': re.escape(key) + r'\s*=\s*' + R},
                 'cross': {'path': 'k960b_out.txt', 'pattern': re.escape(key) + r'\s*=\s*' + R},
                 'rel': rel * 1.001 + 1e-15, 'abs': abs(mv - cv) * 1.001 + 1e-18})
for key in ('biegung', 'gamma_M_halb', 'd_H685a', 'gamma_M', 'beta_pair', 'H685b_hits',
            'K1_hits_biegung', 'K1_hits_gM2'):
    add(key, key)
with open(os.path.join(HERE, 'vergleich.json'), 'w', encoding='utf-8') as f:
    json.dump(comp, f, indent=2, ensure_ascii=False)
say(f'vergleich entries = {len(comp)}')
