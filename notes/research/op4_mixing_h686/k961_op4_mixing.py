#!/usr/bin/env python3
# k961: H686 — OP4-Mixing gegen OP1-Kette: H9 (sin^2 th12 = beta_pair^2/cos^2 th13),
# H45/H46 (eta -> sin^2 th23), cot thW = gamma_L.
# Vorab: Vorab_H686_OP4_Mixing.md (Commit 2257ddea, vor der Rechnung).
# Hauptlauf (mpmath 40). Gegenprobe: k961b_gegenprobe.py.
import json, os
from mpmath import mp, mpf, sqrt, exp, pi, log, fsum, atanh, cos

mp.dps = 40
HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')

BETA_SYM_FULL = mpf("0.5494056410")
GAMMA_T = log(2) / (pi * sqrt(3))
NJ = 2000

# Daten of record (via op4_status_audit_2026_11_17)
S12_JUNO = mpf("0.3036"); S12_JUNO_S = mpf("0.0064")     # JUNO 29.09.2026
S13 = mpf("0.02203"); S13_S = mpf("0.00056")              # NuFIT v6.1
S23 = mpf("0.4715"); S23_S = mpf("0.0155")                # NuFIT v6.1 (1sigma [0,456;0,487], 2sigma-Breite 0,062)
SW = mpf("0.23121"); SW_S = mpf("0.00004")               # PDG sin^2 theta_W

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
eta = atanh(bp)
say('== K0: Kette ==')
say(f'gamma_M = {mp.nstr(g_M, 22)}')
say(f'gamma_L = {mp.nstr(gamL, 22)}')
say(f'beta_pair = {mp.nstr(bp, 25)}')
say(f'|beta_pair - beta_sym_voll| = {mp.nstr(abs(bp - BETA_SYM_FULL), 10)}')
say(f'eta = artanh(beta_pair) = {mp.nstr(eta, 20)}')
k0_ok = (abs(bp - mpf("0.549405640974528999")) < mpf("1e-15"))
say(f'K0 PASS={k0_ok}')

# H686a: H9 — sin^2 th12 pred = beta_pair^2 / cos^2 th13
say('== H686a: H9 — |U_e2|^2 = beta_pair^2, sin^2 th12 = beta_pair^2/cos^2 th13 ==')
c13sq = 1 - S13
pred12 = bp * bp / c13sq
say(f'beta_pair^2 = {mp.nstr(bp * bp, 18)}  (|U_e2|^2-Prediktion)')
say(f'pred sin^2 th12 = {mp.nstr(pred12, 12)}')
# z vs JUNO
z_juno = (pred12 - S12_JUNO) / S12_JUNO_S
say(f'z vs JUNO 29.09.2026 (0,3036 +- 0,0064): {mp.nstr(z_juno, 6)}  (Kriterium: |z|<2 vertraeglich, >=3 widerlegt; sigma 0,0064 > 0,004 -> nicht entscheidend)')
# z vs NuFIT sin^2 th12 ~ 0,303 +- 0,012 (v6.1)
z_nufit = (pred12 - mpf("0.303")) / mpf("0.012")
say(f'z vs NuFIT v6.1 (0,303 +- 0,012): {mp.nstr(z_nufit, 6)}')
h686a = 'vertraeglich' if abs(z_juno) < 2 else ('widerlegt' if abs(z_juno) >= 3 else 'unentschieden')
say(f'H686a = {h686a} (z_JUNO = {mp.nstr(z_juno, 4)}); sigma_JUNO = 0,0064 > 0,004 -> H9 nicht entschieden')

# H686b: H45/H46 — Fenster sin^2 th23 in [0,4913; 0,4975] vs NuFIT 1sigma/2sigma
say('== H686b: H45/H46 — eta = artanh(beta_pair), Fenster sin^2 th23 [0,4913; 0,4975] ==')
lo_w, hi_w = mpf("0.4913"), mpf("0.4975")
s1_lo, s1_hi = S23 - S23_S, S23 + S23_S
s2_lo, s2_hi = S23 - 2 * S23_S, S23 + 2 * S23_S
touch1 = not (s1_hi < lo_w or s1_lo > hi_w)
touch2 = not (s2_hi < lo_w or s2_lo > hi_w)
width2 = s2_hi - s2_lo
say(f'NuFIT v6.1 sin^2 th23 = {mp.nstr(S23, 6)} +- {mp.nstr(S23_S, 4)}: 1sigma [{mp.nstr(s1_lo, 5)}; {mp.nstr(s1_hi, 5)}], 2sigma [{mp.nstr(s2_lo, 5)}; {mp.nstr(s2_hi, 5)}] (Breite {mp.nstr(width2, 5)})')
say(f'1sigma beruehrt Fenster: {touch1}; 2sigma beruehrt Fenster: {touch2}')
if not touch2:
    h686b = 'widerlegt'
elif touch1 and width2 < mpf("0.06"):
    h686b = 'bestaetigt'
else:
    h686b = 'unentschieden'
say(f'H686b = {h686b} (Kriterium H46 wie vorab)')
# Abstand Bestwert zu Fenster
d_bw = min(abs(S23 - lo_w), abs(S23 - hi_w))
say(f'Abstand Bestwert zu Fenster = {mp.nstr(d_bw, 6)} = {mp.nstr(d_bw / S23_S, 4)} sigma')

# H686c: cot thW = gamma_L
say('== H686c: cot theta_W vs gamma_L ==')
cotW = sqrt((1 - SW) / SW)
# sigma von cotW per Fehlerfortpflanzung: dcot/dx, x = sin^2
x = SW
dcot = -1 / (2 * x * sqrt(x * (1 - x)))
s_cot = abs(dcot) * SW_S
z_cot = (gamL - cotW) / s_cot
say(f'sin^2 thW = {mp.nstr(SW, 8)} +- {mp.nstr(SW_S, 6)} -> cot thW = {mp.nstr(cotW, 10)} +- {mp.nstr(s_cot, 4)}')
say(f'gamma_L(beta_pair) = {mp.nstr(gamL, 10)}')
say(f'z = {mp.nstr(z_cot, 6)}')

# K1: Register nahe beta_pair^2 und eta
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
h1 = sum(1 for v in rvals if abs(v - float(bp * bp)) <= 5e-8)
h2 = sum(1 for v in rvals if abs(v - float(eta)) <= 5e-8)
say(f'== K1: Register innerhalb 5e-8: beta_pair^2 {h1}, eta {h2} von {len(rvals)} ==')

say('== key values ==')
say(f'beta_pair = {mp.nstr(bp, 20)}')
say(f'pred_s12 = {mp.nstr(pred12, 15)}')
say(f'z_H686a_juno = {mp.nstr(z_juno, 8)}')
say(f'H686a = {h686a}')
say(f'H686b = {h686b}')
say(f'touch1 = {touch1}')
say(f'touch2 = {touch2}')
say(f'z_H686c = {mp.nstr(z_cot, 8)}')
say(f'cotW = {mp.nstr(cotW, 12)}')
say(f'gamma_L = {mp.nstr(gamL, 15)}')
say(f'eta = {mp.nstr(eta, 15)}')
say(f'K1_hits_bp2 = {h1}')
say(f'K1_hits_eta = {h2}')
say(f'K0_pass = {k0_ok}')

with open(os.path.join(HERE, 'k961_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
daten = {'K0': {'pass': k0_ok, 'beta_pair': mp.nstr(bp, 25), 'gamma_L': mp.nstr(gamL, 20), 'eta': mp.nstr(eta, 20)},
         'H686a': {'pred_s12': mp.nstr(pred12, 15), 'z_juno': mp.nstr(z_juno, 8), 'verdict': h686a, 'sigma_juno': 0.0064},
         'H686b': {'touch1': bool(touch1), 'touch2': bool(touch2), 'width2': mp.nstr(width2, 6), 'verdict': h686b},
         'H686c': {'cotW': mp.nstr(cotW, 12), 'z': mp.nstr(z_cot, 8)},
         'K1': {'bp2': h1, 'eta': h2, 'n': len(rvals)}}
with open(os.path.join(HERE, 'k961_daten.json'), 'w', encoding='utf-8') as f:
    json.dump(daten, f, indent=2, ensure_ascii=False)
