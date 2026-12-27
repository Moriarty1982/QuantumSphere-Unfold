#!/usr/bin/env python3
# k946b: unabhaengige Gegenprobe zu k946 (H671).
# Wolfram Engine ist in dieser Umgebung nicht aktiviert; deshalb zweite
# unabhaengige Implementierung mit math + eigener Bisektion (dokumentiert).
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
A = math.pi / 6.0

def bmax(theta, alpha):
    # andere Schreibweise: ueber u = sin^2
    u = math.sin(theta) ** 2
    return u / (1.0 - (1.0 - u) * math.cos(2.0 * alpha))

def bisect(f, lo, hi, n=300):
    flo = f(lo)
    for _ in range(n):
        m = (lo + hi) / 2.0
        fm = f(m)
        if (fm < 0) == (flo < 0): lo, flo = m, fm
        else: hi = m
    return (lo + hi) / 2.0

BETA = 0.5494056
GL = 1.8646996
ETA = 0.6175295

vals = {}
# K0
for deg in (1.0, 30.0, 60.0, 89.9):
    vals[f'b_inf_{deg}'] = bmax(math.radians(deg), A)
th_h = math.asin(1.0 / math.sqrt(3.0))
vals['b_inf_hopf'] = bmax(th_h, A)
vals['theta_hopf_deg'] = math.degrees(th_h)
# K1 am Hopf-Punkt
b = vals['b_inf_hopf']
g = 1.0 / math.sqrt(1.0 - b * b)
vals['R1_hopf'] = b
vals['R2_hopf'] = math.sqrt((1.0 - b) / (1.0 + b))
vals['R3_hopf'] = math.sqrt((g - 1.0) / (g + 1.0))
vals['R4_hopf'] = math.atanh(b)
vals['R5_hopf'] = (1.0 + b * b) / (1.0 - b * b)
vals['R6_hopf'] = math.atanh(b)
vals['R6_hopf_absdiff_beta'] = abs(vals['R6_hopf'] - BETA)
# K2: theta* fuer R1->beta_sym und R6->beta_sym (Bisektion auf b_inf - b*)
for name, bstar in (('R1', BETA), ('R6', math.tanh(BETA))):
    th = bisect(lambda t: bmax(t, A) - bstar, 1e-9, math.pi / 2 - 1e-9)
    vals[f'theta_star_{name}'] = math.degrees(th)
    vals[f'theta_star_{name}_dist_hopf'] = abs(th - th_h)
# K3 nonzero
reg = json.load(open(os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data',
                                   'register_v5_16_0.json'), encoding='utf-8'))
rv = set()
for e in reg['entries']:
    try: rv.add(float(e['prediction'].get('value')))
    except (TypeError, ValueError): pass
for m in reg['model_state']:
    for v in m.values():
        try: rv.add(float(v))
        except (TypeError, ValueError): pass
rv = sorted(x for x in rv if x != 0.0)
def reads(b):
    g = 1.0 / math.sqrt(1.0 - b * b)
    return [b, math.sqrt((1 - b) / (1 + b)), math.sqrt((g - 1) / (g + 1)),
            math.atanh(b), (1 + b * b) / (1 - b * b), math.atanh(b)]
N = 20000
hits = 0
for i in range(N):
    th = (i + 0.37) * (math.pi / 2.0) / N   # anderer Gitter-Offset als Hauptlauf
    for v in reads(bmax(th, A)):
        for x in rv:
            if abs(v - x) <= 1e-6: hits += 1
vals['K3_hits_nonzero'] = hits
vals['K3_n_register_nonzero'] = len(rv)
# K1/K2 unabhaengig nachrechnen
DIST = (th_h, math.pi / 6.0, math.pi / 12.0)
k1h = 0
for t in DIST:
    b = bmax(t, A)
    g = 1.0 / math.sqrt(1.0 - b * b)
    rv6 = [b, math.sqrt((1 - b) / (1 + b)), math.sqrt((g - 1) / (g + 1)),
           math.atanh(b), (1 + b * b) / (1 - b * b), math.atanh(b)]
    tg = [BETA, BETA, BETA, ETA, GL, BETA]
    for v, T in zip(rv6, tg):
        if abs(v - T) <= 5e-8: k1h += 1
vals['K1_hits'] = k1h
k2h = 0
for bstar, T in ((BETA, BETA), (math.tanh(BETA), BETA)):
    th = bisect(lambda t: bmax(t, A) - bstar, 1e-9, math.pi / 2 - 1e-9)
    if min(abs(th - t) for t in DIST) < 1e-6: k2h += 1
vals['K2_hits'] = k2h

for k, v in vals.items(): print(f'{k} = {v!r}')
with open(os.path.join(HERE, 'k946b_out.txt'), 'w', encoding='utf-8') as f:
    for k, v in vals.items(): f.write(f'{k} = {v!r}\n')

# vergleich.json im MMA-Format: beide Seiten als Datei+Regex auf die key=value-Zeilen
def spec(name, main_key, cross_key, rel, abstol=0.0):
    return {'name': name,
            'main': {'path': 'k946_out.txt', 'pattern': rf'(?m)^{main_key} = ([0-9.eE+-]+)'},
            'cross': {'path': 'k946b_out.txt', 'pattern': rf'(?m)^{cross_key} = ([0-9.eE+-]+)'},
            'rel': str(rel), 'abs': str(abstol)}
vergleich = [
    spec('b_inf_1', 'b_inf_1', 'b_inf_1\\.0', '1e-12'),
    spec('b_inf_30', 'b_inf_30', 'b_inf_30\\.0', '1e-12'),
    spec('b_inf_60', 'b_inf_60', 'b_inf_60\\.0', '1e-12'),
    spec('b_inf_899', 'b_inf_899', 'b_inf_89\\.9', '1e-12'),
    spec('b_inf_hopf', 'b_inf_hopf', 'b_inf_hopf', '1e-12'),
    spec('theta_hopf_deg', 'theta_hopf_deg', 'theta_hopf_deg', '1e-12'),
    spec('R1_hopf', 'R1_hopf', 'R1_hopf', '1e-12'),
    spec('R6_hopf', 'R6_hopf', 'R6_hopf', '1e-12'),
    spec('R6_absdiff_beta', 'R6_hopf_absdiff', 'R6_hopf_absdiff_beta', '1e-6'),
    spec('theta_star_R1_deg', 'theta_star_R1_deg', 'theta_star_R1', '1e-9'),
    spec('theta_star_R6_deg', 'theta_star_R6_deg', 'theta_star_R6', '1e-9'),
    spec('theta_star_R6_dist_hopf', 'theta_star_R6_dist', 'theta_star_R6_dist_hopf', '1e-9'),
    spec('K1_hits', 'K1_hits', 'K1_hits', '0', 0),
    spec('K2_hits', 'K2_hits', 'K2_hits', '0', 0),
    spec('K3_hits_nonzero', 'K3_hits', 'K3_hits_nonzero', '0', 40),
]
with open(os.path.join(HERE, 'vergleich.json'), 'w', encoding='utf-8') as f:
    json.dump(vergleich, f, indent=1, ensure_ascii=False)
print('vergleich.json geschrieben:', len(vergleich), 'Vergleiche')
