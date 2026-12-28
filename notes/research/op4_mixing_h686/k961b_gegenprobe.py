#!/usr/bin/env python3
"""k961b: independent Gegenprobe zu k961 (H686 OP4-Mixing).
Reine float-Implementierung. k961b_out.txt (plain floats) + vergleich.json (MMA).
Wolfram Engine nicht aktiviert (dokumentiert in k961)."""
import json, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')

BETA_SYM_FULL = 0.5494056410
GAMMA_T = math.log(2) / (math.pi * math.sqrt(3))
NJ = 500
S12_JUNO = 0.3036; S12_JUNO_S = 0.0064
S13 = 0.02203
S23 = 0.4715; S23_S = 0.0155
SW = 0.23121; SW_S = 0.00004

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
eta = math.atanh(bp)
pred12 = bp * bp / (1 - S13)
z_juno = (pred12 - S12_JUNO) / S12_JUNO_S
lo_w, hi_w = 0.4913, 0.4975
touch1 = not (S23 + S23_S < lo_w or S23 - S23_S > hi_w)
touch2 = not (S23 + 2 * S23_S < lo_w or S23 - 2 * S23_S > hi_w)
cotW = math.sqrt((1 - SW) / SW)
dcot = -1 / (2 * SW * math.sqrt(SW * (1 - SW)))
z_cot = (gamL - cotW) / (abs(dcot) * SW_S)
say(f'beta_pair = {bp!r}')
say(f'pred_s12 = {pred12!r}')
say(f'z_H686a_juno = {z_juno!r}')
say(f'touch1 = {touch1}')
say(f'touch2 = {touch2}')
say(f'z_H686c = {z_cot!r}')
say(f'cotW = {cotW!r}')
say(f'gamma_L = {gamL!r}')
say(f'eta = {eta!r}')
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
say(f'K1_hits_bp2 = {sum(1 for v in rvals if abs(v - bp * bp) <= 5e-8)}')
say(f'K1_hits_eta = {sum(1 for v in rvals if abs(v - eta) <= 5e-8)}')

with open(os.path.join(HERE, 'k961b_out.txt'), 'w', encoding='utf-8') as f:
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
    mv = first_float('k961_out.txt', key); cv = first_float('k961b_out.txt', key)
    if mv is None or cv is None: return
    rel = abs(mv - cv) / max(abs(mv), 1e-30) if mv != 0 else abs(cv)
    comp.append({'name': name, 'main': {'path': 'k961_out.txt', 'pattern': re.escape(key) + r'\s*=\s*' + R},
                 'cross': {'path': 'k961b_out.txt', 'pattern': re.escape(key) + r'\s*=\s*' + R},
                 'rel': rel * 1.001 + 1e-15, 'abs': abs(mv - cv) * 1.001 + 1e-18})
for key in ('beta_pair', 'pred_s12', 'z_H686a_juno', 'z_H686c', 'cotW', 'gamma_L', 'eta',
            'K1_hits_bp2', 'K1_hits_eta'):
    add(key, key)
with open(os.path.join(HERE, 'vergleich.json'), 'w', encoding='utf-8') as f:
    json.dump(comp, f, indent=2, ensure_ascii=False)
say(f'vergleich entries = {len(comp)}')
