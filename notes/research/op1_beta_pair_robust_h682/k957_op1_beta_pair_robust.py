#!/usr/bin/env python3
# k957: H682 — Robustheit der H680-Kette beta_pair = beta_sym:
# NJ-Konvergenz, Flaechenstoerung A_n(1+delta), Gewichtsstoerung w = 2+delta.
# Vorab: Vorab_H682_Beta_Pair_Robust.md (Commit 62956da3, vor der Rechnung).
# Hauptlauf (mpmath 40). Gegenprobe: k957b_gegenprobe.py.
import json, os
from mpmath import mp, mpf, sqrt, exp, pi, log, fsum

mp.dps = 40
HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')

BETA_SYM = mpf("0.5494056410")
GAMMA_T = log(2) / (pi * sqrt(3))
TOL = mpf("5e-8")

def beta_of(gL):
    return sqrt((gL - 1) / (gL + 1))

def gam_M(NJ, weight=mpf(2), delta=mpf(0)):
    # Summe weight*exp(-2 pi g A_n (1+delta)) = 1, A_n = sqrt(n/2 (n/2+1))
    def f(g):
        return fsum(weight * exp(-2 * pi * g * sqrt(mpf(n) / 2 * (mpf(n) / 2 + 1)) * (1 + delta))
                     for n in range(1, NJ + 1)) - 1
    lo, hi = mpf("1e-6"), mpf("5")
    flo = f(lo)
    for _ in range(90):
        mid = (lo + hi) / 2
        fm = f(mid)
        if flo * fm <= 0: hi = mid
        else: lo, flo = mid, fm
    return (lo + hi) / 2

def beta_pair(NJ, weight=mpf(2), delta=mpf(0)):
    return beta_of(gam_M(NJ, weight, delta) / GAMMA_T)

def beta_pair_fast(weight=mpf(2), delta=mpf(0)):
    return beta_pair(500, weight, delta)

out = []
def say(s):
    out.append(s); print(s, flush=True)

# K0: k955 bei NJ=2000
say('== K0: k955-Reproduktion (NJ=2000) ==')
g2000 = gam_M(2000)
bp2000 = beta_pair(2000)
say(f'gamma_M(2000) = {mp.nstr(g2000, 25)}')
say(f'beta_pair(2000) = {mp.nstr(bp2000, 25)}')
say(f'|beta_pair(2000) - beta_sym_voll| = {mp.nstr(abs(bp2000 - BETA_SYM), 10)}')
k0_ok = (abs(g2000 - mpf("0.237532957965920664")) < mpf("1e-15")
         and abs(bp2000 - mpf("0.549405640974528999")) < mpf("1e-15"))
say(f'K0 PASS={k0_ok}')

# H682a: NJ-Konvergenz
say('== H682a: NJ-Konvergenz ==')
nj_list = [50, 100, 200, 500, 1000, 2000, 5000, 10000]
nj_vals = {}
for NJ in nj_list:
    bp = beta_pair(NJ)
    nj_vals[NJ] = bp
    say(f'  NJ={NJ:>6}: beta_pair = {mp.nstr(bp, 20)}  |d| = {mp.nstr(abs(bp - BETA_SYM), 8)}')
# Limes-Abschaetzung: lineare Extrapolation in 1/NJ zwischen 5000 und 10000
b5, b10 = nj_vals[5000], nj_vals[10000]
b_inf = b10 + (b10 - b5) / (mpf(1) / 10000 - mpf(1) / 5000) * (0 - mpf(1) / 10000)
say(f'  beta_pair(inf) ~ {mp.nstr(b_inf, 20)}  |d_inf| = {mp.nstr(abs(b_inf - BETA_SYM), 8)}')
h682a = abs(b_inf - BETA_SYM) <= TOL
say(f'H682a (Limes-Treffer <= 5e-8) = {h682a}')

# H682b: Flaechenstoerung
say('== H682b: A_n -> A_n (1+delta) ==')
deltas = [mpf(0), mpf("1e-6"), mpf("-1e-6"), mpf("1e-5"), mpf("-1e-5"), mpf("1e-4"), mpf("-1e-4"),
          mpf("1e-3"), mpf("-1e-3"), mpf("1e-2"), mpf("-1e-2"), mpf("0.1"), mpf("-0.1")]
area_vals = {}
for d in deltas:
    bp = beta_pair_fast(delta=d)
    area_vals[str(d)] = bp
    say(f'  delta={mp.nstr(d, 3):>7}: beta_pair = {mp.nstr(bp, 18)}  |d| = {mp.nstr(abs(bp - BETA_SYM), 6)}')
# kritisches delta* per Bisektion auf |d(delta)| = TOL (monoton wachsend in |delta|)
def absd(delta):
    return abs(beta_pair_fast(delta=delta) - BETA_SYM)
lo, hi = mpf("0"), mpf("0.5")
for _ in range(70):
    mid = (lo + hi) / 2
    if absd(mid) < TOL: lo = mid
    else: hi = mid
delta_star_area = lo
say(f'  delta*_area = {mp.nstr(delta_star_area, 8)} (ab hier |d| > 5e-8)')

# H682c: Gewichtsstoerung w = 2 + delta
say('== H682c: w = 2 + delta ==')
wvals = {}
for d in deltas:
    bp = beta_pair_fast(weight=mpf(2) + d)
    wvals[str(d)] = bp
    say(f'  w-2={mp.nstr(d, 3):>7}: beta_pair = {mp.nstr(bp, 18)}  |d| = {mp.nstr(abs(bp - BETA_SYM), 6)}')
def absd_w(delta):
    return abs(beta_pair_fast(weight=mpf(2) + delta) - BETA_SYM)
lo, hi = mpf("0"), mpf("2")
for _ in range(70):
    mid = (lo + hi) / 2
    if absd_w(mid) < TOL: lo = mid
    else: hi = mid
delta_star_w = lo
say(f'  delta*_w = {mp.nstr(delta_star_w, 8)}')

# K1: Register nahe beta_pair(inf)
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
hits = sum(1 for v in rvals if abs(v - float(b_inf)) <= 5e-8)
span = max(rvals) - min(rvals)
say(f'== K1: {hits} von {len(rvals)} Register-Werten innerhalb 5e-8 von beta_pair(inf) (erwartet ~{len(rvals)*2*5e-8/span:.2e}) ==')

say('== key values ==')
say(f'beta_pair_2000 = {mp.nstr(bp2000, 20)}')
say(f'beta_pair_inf = {mp.nstr(b_inf, 20)}')
say(f'd_H682a = {mp.nstr(abs(b_inf - BETA_SYM), 10)}')
say(f'H682a_hit = {h682a}')
say(f'delta_star_area = {mp.nstr(delta_star_area, 10)}')
say(f'delta_star_w = {mp.nstr(delta_star_w, 10)}')
say(f'gamma_M_2000 = {mp.nstr(g2000, 18)}')
say(f'K1_hits = {hits}')
say(f'K0_pass = {k0_ok}')

with open(os.path.join(HERE, 'k957_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
daten = {'K0': {'pass': k0_ok, 'gamma_M_2000': mp.nstr(g2000, 25), 'beta_pair_2000': mp.nstr(bp2000, 25)},
         'H682a': {'nj': {str(k): mp.nstr(v, 20) for k, v in nj_vals.items()},
                   'beta_pair_inf': mp.nstr(b_inf, 25), 'd_inf': mp.nstr(abs(b_inf - BETA_SYM), 12), 'hit': bool(h682a)},
         'H682b': {'delta_star_area': mp.nstr(delta_star_area, 12),
                   'vals': {k: mp.nstr(v, 20) for k, v in area_vals.items()}},
         'H682c': {'delta_star_w': mp.nstr(delta_star_w, 12),
                   'vals': {k: mp.nstr(v, 20) for k, v in wvals.items()}},
         'K1': {'hits': hits, 'n': len(rvals)}}
with open(os.path.join(HERE, 'k957_daten.json'), 'w', encoding='utf-8') as f:
    json.dump(daten, f, indent=2, ensure_ascii=False)
