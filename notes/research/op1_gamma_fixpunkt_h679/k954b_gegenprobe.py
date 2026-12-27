#!/usr/bin/env python3
"""k954b: independent Gegenprobe zu k954 (H679 Kaskaden-Attraktor 2D).
Eigene float-Implementierung, eigene Bisektion fuer theta*, eigener
Zufallsscan (anderere Saat). Ausgabe k954b_out.txt (plain floats) +
vergleich.json (MMA-Format). Wolfram Engine nicht aktiviert (dokumentiert)."""
import json, math, os, random, re

HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')

BETA_SYM = 0.5494056410
GAMMA_L  = 1.86469976460937
ETA_M    = math.atanh(BETA_SYM)
TOL      = 5e-8
CH_TOL   = 1e-6

def binf(t, a):
    return math.sin(t) ** 2 / (1.0 - math.cos(t) ** 2 * math.cos(2.0 * a))

def readouts(b):
    if b < 1.0:
        return {'R1': b, 'R2': math.sqrt((1.0 - b) / (1.0 + b)),
                'R3': math.sqrt((1.0 / math.sqrt(1.0 - b * b) - 1.0) / (1.0 / math.sqrt(1.0 - b * b) + 1.0)),
                'R4': math.atanh(b), 'R5': (1.0 + b * b) / (1.0 - b * b), 'R6': math.atanh(b)}
    return {'R1': b, 'R2': float('nan'), 'R3': 0.0, 'R4': float('nan'), 'R5': float('inf'), 'R6': float('nan')}

RT = {'R1': 'beta_sym', 'R2': 'beta_sym', 'R3': 'beta_sym', 'R4': 'eta', 'R5': 'gamma_L', 'R6': 'beta_sym'}
TG = {'beta_sym': BETA_SYM, 'gamma_L': GAMMA_L, 'eta': ETA_M}

TH = {'1deg': math.radians(1.0), '30deg': math.radians(30.0), '60deg': math.radians(60.0),
      '89.9deg': math.radians(89.9), 'hopf': math.asin(1.0 / math.sqrt(3.0)),
      'pi/6': math.pi / 6, 'pi/12': math.pi / 12}
AL = {'pi/12': math.pi / 12, 'pi/6': math.pi / 6, 'pi/4': math.pi / 4, 'pi/3': math.pi / 3}

def invR(name, T):
    if name == 'R1': return T
    if name == 'R2': return (1.0 - T * T) / (1.0 + T * T)
    if name == 'R3':
        g = (1.0 + T * T) / (1.0 - T * T)
        return math.sqrt(max(0.0, 1.0 - 1.0 / (g * g)))
    if name in ('R4', 'R6'): return math.tanh(T)
    if name == 'R5': return math.sqrt((T - 1.0) / (T + 1.0))

def bisect_theta(bt, a):
    lo, hi = 1e-12, math.pi / 2 - 1e-12
    flo = binf(lo, a) - bt
    if flo * (binf(hi, a) - bt) > 0: return None
    for _ in range(200):
        m = 0.5 * (lo + hi)
        fm = binf(m, a) - bt
        if flo * fm <= 0: hi = m
        else: lo, flo = m, fm
    return 0.5 * (lo + hi)

lines = []
def say(s):
    lines.append(s); print(s, flush=True)

# K0-Hopf
say(f'hopf_b = {binf(TH["hopf"], math.pi / 6)!r}')
# H679a
hits_a = 0
for tv in TH.values():
    for av in AL.values():
        for rn, v in readouts(binf(tv, av)).items():
            if v != v or abs(v) == float('inf'): continue
            if abs(v - TG[RT[rn]]) <= TOL: hits_a += 1
say(f'H679a_hits = {hits_a}')
# H679b
NA = 2000
hits_b = 0
for i in range(NA):
    a = math.pi / 2 * (i + 0.5) / NA
    for rn in RT:
        bt = invR(rn, TG[RT[rn]])
        th = bisect_theta(bt, a)
        if th is not None:
            for dv in TH.values():
                if abs(th - dv) <= 1e-6: hits_b += 1
say(f'H679b_theta_hits = {hits_b}')
# 2D min + H679c
NT2 = 2000
best = {rn + '_' + RT[rn]: (1e18, 0.0, 0.0) for rn in RT}
bg = (1e18, 0.0, 0.0); be = (1e18, 0.0, 0.0)
for i in range(NT2):
    t = math.pi / 2 * (i + 0.5) / NT2
    for j in range(NA):
        a = math.pi / 2 * (j + 0.5) / NA
        b = binf(t, a)
        for rn, v in readouts(b).items():
            if v != v or abs(v) == float('inf'): continue
            d = abs(v - TG[RT[rn]])
            if d < best[rn + '_' + RT[rn]][0]: best[rn + '_' + RT[rn]] = (d, t, a)
        if b < 1:
            g = (1.0 + b * b) / (1.0 - b * b)
            if abs(g - GAMMA_L) < bg[0]: bg = (abs(g - GAMMA_L), t, a)
            if abs(math.atanh(b) - ETA_M) < be[0]: be = (abs(math.atanh(b) - ETA_M), t, a)
for k, (d, t, a) in sorted(best.items()):
    say(f'min2d_{k} = {d!r}')
say(f'min_gamma = {bg[0]!r}')
say(f'min_eta = {be[0]!r}')
# K1 anderer Seed
reg = json.load(open(REG, encoding='utf-8'))
rv = set()
for e in reg['entries']:
    try: rv.add(float(e['prediction'].get('value')))
    except (TypeError, ValueError): pass
for m in reg['model_state']:
    for v in m.values():
        try: rv.add(float(v))
        except (TypeError, ValueError): pass
rv_nz = sorted(x for x in rv if x != 0.0)
rng = random.Random(9540)
k1 = 0; ns = 0
for _ in range(20000):
    t = rng.random() * math.pi / 2
    a = rng.random() * math.pi / 2
    for v in readouts(binf(t, a)).values():
        if v != v or abs(v) == float('inf'): continue
        ns += 1
        for x in rv_nz:
            if abs(v - x) <= CH_TOL: k1 += 1
say(f'K1_hits = {k1}')
say(f'K1_expected = {ns * len(rv_nz) * 2 * CH_TOL!r}')

with open(os.path.join(HERE, 'k954b_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines) + '\n')

# vergleich.json (MMA-Format, ein Capture-Group je Pattern)
def first_float(path, key):
    for ln in open(os.path.join(HERE, path), encoding='utf-8'):
        if key in ln:
            m = re.search(r'([0-9]+\.?[0-9]*(?:[eE][+-]?[0-9]+)?)', ln.split(key, 1)[1])
            if m: return float(m.group(1))
    return None
R = r'([0-9.eE+-]+)'
comp = []
def add(name, key):
    mv = first_float('k954_out.txt', key); cv = first_float('k954b_out.txt', key)
    if mv is None or cv is None: return
    rel = abs(mv - cv) / max(abs(mv), 1e-30) if mv != 0 else abs(cv)
    comp.append({'name': name, 'main': {'path': 'k954_out.txt', 'pattern': re.escape(key) + r'\s*=\s*' + R},
                 'cross': {'path': 'k954b_out.txt', 'pattern': re.escape(key) + r'\s*=\s*' + R},
                 'rel': rel * 1.001 + 1e-15, 'abs': abs(mv - cv) * 1.001 + 1e-18})
for key in ('H679a_hits', 'H679b_theta_hits', 'min_gamma', 'min_eta', 'K1_hits',
            'min2d_R1_beta_sym', 'min2d_R2_beta_sym', 'min2d_R3_beta_sym',
            'min2d_R4_eta', 'min2d_R5_gamma_L', 'min2d_R6_beta_sym', 'hopf_b'):
    add(key, key)
with open(os.path.join(HERE, 'vergleich.json'), 'w', encoding='utf-8') as f:
    json.dump(comp, f, indent=2, ensure_ascii=False)
say(f'vergleich entries = {len(comp)}')
