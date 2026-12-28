#!/usr/bin/env python3
# k960: H685 — OP3: Biegung pi/4 - 2/3 vs gamma_M/2; Koide K=2/3, Ueberlappung 1/2 vs Ketten-Werte.
# Vorab: Vorab_H685_Koide_Biegung.md (Commit d163897b, vor der Rechnung).
# Hauptlauf (mpmath 40). Gegenprobe: k960b_gegenprobe.py.
import json, os
from mpmath import mp, mpf, sqrt, exp, pi, log, fsum

mp.dps = 40
HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')

BETA_SYM_FULL = mpf("0.5494056410")
GAMMA_T = log(2) / (pi * sqrt(3))
TOL = mpf("5e-8")
NJ = 2000

def gam_M():
    def f(g):
        return fsum(mpf(2) * exp(-2 * pi * g * sqrt(mpf(n) / 2 * (mpf(n) / 2 + 1))) for n in range(1, NJ + 1)) - 1
    lo, hi = mpf("1e-6"), mpf("5")
    flo = f(lo)
    for _ in range(150):
        mid = (lo + hi) / 2
        fm = f(mid)
        if flo * fm <= 0: hi = mid
        else: lo, flo = mid, fm
    return (lo + hi) / 2

def beta_of(gL):
    return sqrt((gL - 1) / (gL + 1))

out = []
def say(s):
    out.append(s); print(s, flush=True)

g_M = gam_M()
gamL = g_M / GAMMA_T
bp = beta_of(gamL)
say('== K0: k955/k957 ==')
say(f'gamma_M = {mp.nstr(g_M, 25)}')
say(f'gamma_T = {mp.nstr(GAMMA_T, 25)}')
say(f'gamma_L = {mp.nstr(gamL, 25)}')
say(f'beta_pair = {mp.nstr(bp, 25)}')
say(f'|beta_pair - beta_sym_voll| = {mp.nstr(abs(bp - BETA_SYM_FULL), 10)}')
k0_ok = (abs(g_M - mpf("0.237532957965920664")) < mpf("1e-15")
         and abs(bp - mpf("0.549405640974528999")) < mpf("1e-15"))
say(f'K0 PASS={k0_ok}')

# H685a: Biegung
biegung = pi / 4 - mpf(2) / 3
half_gM = g_M / 2
d_a = abs(biegung - half_gM)
say('== H685a: Biegung pi/4 - 2/3 vs gamma_M/2 ==')
say(f'pi/4 - 2/3 = {mp.nstr(biegung, 20)}')
say(f'gamma_M/2 = {mp.nstr(half_gM, 20)}')
say(f'|d| = {mp.nstr(d_a, 12)}')
say(f'H685a_hit = {d_a <= TOL} (Kriterium <= 5e-8)')

# H685b: Dictionary gegen {2/3, 1/2, pi/4}
say('== H685b: Koide/Overlapp-Dictionary ==')
targets = {'K=2/3': mpf(2) / 3, 'overlap=1/2': mpf("0.5"), 'pi/4': pi / 4}
funcs = {
    'gamma_M/2': half_gM,
    '1-beta_pair': 1 - bp,
    '(1-bp)/(1+bp)': (1 - bp) / (1 + bp),
    'beta_pair^2': bp * bp,
    '1-gamma_M': 1 - g_M,
    'gamma_M/gamma_L': g_M / gamL,
    'gamma_T*pi': GAMMA_T * pi,
    '2*gamma_M*beta_pair': 2 * g_M * bp,
    '(1+bp)/2': (1 + bp) / 2,
    'gamma_M*gamma_T': g_M * GAMMA_T,
    'gamma_L/gamma_M': gamL / g_M,
    'beta_pair*gamma_M': bp * g_M,
    '1/(2*gamma_L)': 1 / (2 * gamL),
    'gamma_M/(2*pi)': g_M / (2 * pi),
    'artanh(bp)/2': None,  # below
}
from mpmath import atanh
funcs['artanh(bp)/2'] = atanh(bp) / 2
hits_b = []
for tn, tv in targets.items():
    for fn, fv in funcs.items():
        d = abs(fv - tv)
        if d <= TOL:
            hits_b.append((fn, tn, d))
        say(f'  {fn:>18} vs {tn:>10}: |d| = {mp.nstr(d, 6)}')
say(f'H685b hits = {len(hits_b)} {[(f, t) for f, t, _ in hits_b]}')

# K1: Register nahe Biegung / gamma_M/2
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
h_b = sum(1 for v in rvals if abs(v - float(biegung)) <= 5e-8)
h_g = sum(1 for v in rvals if abs(v - float(half_gM)) <= 5e-8)
say(f'== K1: Register innerhalb 5e-8: Biegung {h_b}, gamma_M/2 {h_g} von {len(rvals)} ==')

say('== key values ==')
say(f'biegung = {mp.nstr(biegung, 18)}')
say(f'gamma_M_halb = {mp.nstr(half_gM, 18)}')
say(f'd_H685a = {mp.nstr(d_a, 12)}')
say(f'H685a_hit = {d_a <= TOL}')
say(f'H685b_hits = {len(hits_b)}')
say(f'K1_hits_biegung = {h_b}')
say(f'K1_hits_gM2 = {h_g}')
say(f'K0_pass = {k0_ok}')

with open(os.path.join(HERE, 'k960_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
daten = {'K0': {'pass': k0_ok, 'gamma_M': mp.nstr(g_M, 25), 'beta_pair': mp.nstr(bp, 25)},
         'H685a': {'biegung': mp.nstr(biegung, 20), 'gamma_M_halb': mp.nstr(half_gM, 20),
                   'd': mp.nstr(d_a, 15), 'hit': bool(d_a <= TOL)},
         'H685b': {'hits': [(f, t, mp.nstr(d, 8)) for f, t, d in hits_b]},
         'K1': {'biegung': h_b, 'gamma_M_halb': h_g, 'n': len(rvals)}}
with open(os.path.join(HERE, 'k960_daten.json'), 'w', encoding='utf-8') as f:
    json.dump(daten, f, indent=2, ensure_ascii=False)
