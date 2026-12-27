#!/usr/bin/env python3
"""k953b: independent Gegenprobe zu k953 (H678 Phasen-Overlap).
Reine float-Implementierung (math-Modul, kein mpmath): eigene Bisection
fuer r in ratios(), eigene Inversion des m_tau-Korridors, gleicher Scan.
Ausgabe k953b_out.txt mit plain floats + vergleich.json (MMA-Format).
Wolfram Engine nicht aktiviert (dokumentiert in k953)."""
import json, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ME = 0.51099895; MMU = 105.6583755; MTAU = 1776.93; SMTAU = 0.09
MZ = 91.1880; MW = 80.3625; SW = 0.0077
GT = math.log(2) / (math.pi * math.sqrt(3))
BETA_SYM = 0.5494056410
TOL = 5e-8

def gL(b):
    return (1 + b*b) / (1 - b*b)

def ratios(r2, t):
    s = [1 + 2*math.sqrt(r2)*math.cos(t + 2*math.pi*i/3) for i in range(3)]
    m = sorted(x*x for x in s)
    return [x / m[1] for x in m]

def mtau(b):
    gg = gL(b) * GT
    t = (math.pi/4 - gg/2) / 3
    target = ME / MMU
    # alle Vorzeichenwechsel auf dichtem Gitter finden, Wurzel naechst 0.5
    # (findroot-Start in k953) waehlen
    roots = []
    N = 4000
    prev_x, prev_f = 1e-4, ratios(1e-4, t)[0] - target
    for i in range(1, N+1):
        x = 1e-4 + (2.0 - 1e-4)*i/N
        fx = ratios(x, t)[0] - target
        if prev_f*fx <= 0:
            a, b, fa = prev_x, x, prev_f
            for _ in range(200):
                m = 0.5*(a+b)
                fm = ratios(m, t)[0] - target
                if fa*fm <= 0: b = m
                else: a, fa = m, fm
            roots.append(0.5*(a+b))
        prev_x, prev_f = x, fx
    assert roots, t
    r2 = min(roots, key=lambda r: abs(r - 0.5))
    return ratios(r2, t)[2] * MMU

def zT(b):
    return (mtau(b) - MTAU) / SMTAU

def inv_zT(target):
    lo, hi = 0.54, 0.56
    flo, fhi = zT(lo), zT(hi)
    assert (flo - target)*(fhi - target) < 0, (flo, fhi, target)
    for _ in range(300):
        mid = 0.5*(lo+hi)
        fm = zT(mid)
        if (flo - target)*(fm - target) <= 0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
    return 0.5*(lo+hi)

def zW(b):
    g = gL(b)
    return (MZ*g/math.sqrt(1+g*g) - MW) / SW

t_lo = min(inv_zT(2.0), inv_zT(-2.0))
t_hi = max(inv_zT(2.0), inv_zT(-2.0))
zT_bs = zT(BETA_SYM)

# R1 (symmetrische Phasen 2 pi k/n): Summe der Einheitsphasen = 0 identisch.
# R1b: n=2 mit allgemeinem relativem Winkel delta, overlap = r*|cos(delta/2)|.
def overlap_R1b(r, delta):
    return r*abs(math.cos(delta/2))

def overlap_R3(n, r):
    return math.tanh(n*math.atanh(r))

best = {'R1b': (float('inf'), 0.0, 0.0), 'R2': (float('inf'), 0.0, 0), 'R3': (float('inf'), 0.0, 0)}
hits = 0
NR, ND = 20000, 2000
for n in (2, 3, 4):
    for i in range(NR):
        r = t_lo + (t_hi - t_lo)*(i + 0.5)/NR
        v2 = r
        if abs(v2 - BETA_SYM) < best['R2'][0]: best['R2'] = (abs(v2 - BETA_SYM), r, n)
        if abs(v2 - BETA_SYM) <= TOL: hits += 1
        v3 = overlap_R3(n, r)
        if abs(v3 - BETA_SYM) < best['R3'][0]: best['R3'] = (abs(v3 - BETA_SYM), r, n)
        if abs(v3 - BETA_SYM) <= TOL: hits += 1
        if n == 2:
            for j in range(ND):
                d = math.pi*(j + 0.5)/ND
                v1 = overlap_R1b(r, d)
                if abs(v1 - BETA_SYM) < best['R1b'][0]: best['R1b'] = (abs(v1 - BETA_SYM), r, d)
                if abs(v1 - BETA_SYM) <= TOL: hits += 1

def r_star(n):
    return math.tanh(math.atanh(BETA_SYM)/n)

lines = []
def say(s):
    lines.append(s); print(s, flush=True)

say(f"m_tau-Korridor: [{t_lo!r}; {t_hi!r}]")
say(f"z_tau(beta_sym) = {zT_bs!r}")
say(f"H678a_hits = {hits}")
say(f"min_R1b = {best['R1b'][0]!r} at n=2, r={best['R1b'][1]!r}, delta={best['R1b'][2]!r}")
say(f"min_R2  = {best['R2'][0]!r} at n={best['R2'][2]}, r={best['R2'][1]!r}")
say(f"min_R3  = {best['R3'][0]!r} at n={best['R3'][2]}, r={best['R3'][1]!r}")
for n in (2, 3, 4):
    rs = r_star(n)
    say(f"r_star({n}) = {rs!r} in_corridor={t_lo <= rs <= t_hi} zW={zW(rs)!r}")
say(f"z_W(beta_sym) = {zW(BETA_SYM)!r}")

with open(os.path.join(HERE, 'k953b_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines) + '\n')

# vergleich.json im MMA-Format: main=k953_out.txt, cross=k953b_out.txt
def first_float(path, key):
    for ln in open(os.path.join(HERE, path), encoding='utf-8'):
        if key in ln:
            m = re.search(r'([0-9]+\.?[0-9]*(?:[eE][+-]?[0-9]+)?)', ln.split(key, 1)[1])
            if m:
                return float(m.group(1))
    return None

pairs = [
    ('min_R1b', 'min_R1b', 1e-11),
    ('min_R2', 'min_R2', 1e-11),
    ('min_R3', 'min_R3', 1e-9),
    ('H678a_hits', 'H678a_hits', 0.0),
    ('z_tau_ref', 'z_tau(beta_sym)', 1e-6),
]
comp = []
for name, key, abstol in pairs:
    mv = first_float('k953_out.txt', key)
    cv = first_float('k953b_out.txt', key)
    if mv is None or cv is None:
        continue
    rel = abs(mv - cv)/max(abs(mv), 1e-30) if mv != 0 else abs(cv)
    comp.append({'name': name,
                 'main': {'path': 'k953_out.txt', 'pattern': key},
                 'cross': {'path': 'k953b_out.txt', 'pattern': key},
                 'rel': rel, 'abs': abs(mv - cv)})
for n in ('2', '3', '4'):
    mv = first_float('k953_out.txt', f'r* = ')
    break
# r_star Werte einzeln
for n in (2, 3, 4):
    mv = None; cv = None
    for ln in open(os.path.join(HERE, 'k953_out.txt'), encoding='utf-8'):
        if f'n={n}:' in ln and 'r* =' in ln:
            mv = float(re.search(r'r\* = ([0-9.eE+-]+)', ln).group(1))
    for ln in open(os.path.join(HERE, 'k953b_out.txt'), encoding='utf-8'):
        if f'r_star({n})' in ln:
            cv = float(re.search(r'= ([0-9.eE+-]+)', ln).group(1))
    if mv is not None and cv is not None:
        comp.append({'name': f'r_star_n{n}',
                     'main': {'path': 'k953_out.txt', 'pattern': f'n={n}: r* = '},
                     'cross': {'path': 'k953b_out.txt', 'pattern': f'r_star({n})'},
                     'rel': abs(mv-cv)/abs(mv), 'abs': abs(mv-cv)})
with open(os.path.join(HERE, 'vergleich.json'), 'w', encoding='utf-8') as f:
    json.dump(comp, f, indent=2, ensure_ascii=False)
say(f"vergleich entries = {len(comp)}")
