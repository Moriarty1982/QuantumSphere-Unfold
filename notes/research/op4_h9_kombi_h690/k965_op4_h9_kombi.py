#!/usr/bin/env python3
# k965: H690 — OP4 #11 Folgetest: H9-Entscheidung mit kombiniertem JUNO+NuFIT (sin^2 th12),
# H46-Fenster-Recheck, cot thW-Kontrolle, K1-Register-Scan. v5-r205.
# Vorab: Vorab_H690_OP4_H9_Kombi.md (Commit 26ba7778, vor der Rechnung).
# Hauptlauf (mpmath 40). Gegenprobe: k965b_gegenprobe.py.
import json, os
from mpmath import mp, mpf, sqrt, exp, pi, log, fsum, atanh

mp.dps = 40
HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')

BETA_SYM_FULL = mpf("0.5494056410")
GAMMA_T = log(2) / (pi * sqrt(3))
NJ = 2000

# Daten of record (via op4_status_audit_2026_11_17)
S12_JUNO = mpf("0.3036"); S12_JUNO_S = mpf("0.0064")     # JUNO 29.09.2026
S12_NUFIT = mpf("0.303"); S12_NUFIT_S = mpf("0.012")      # NuFIT v6.1
S13 = mpf("0.02203"); S13_S = mpf("0.00056")              # NuFIT v6.1
S23 = mpf("0.4715"); S23_S = mpf("0.0155")                # NuFIT v6.1
SW = mpf("0.23121"); SW_S = mpf("0.00004")               # PDG sin^2 theta_W

out = []
def say(s):
    out.append(s); print(s, flush=True)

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
say(f'K0_pass = {1 if k0_ok else 0}')

# H690a: H9 with combined JUNO+NuFIT
say('== H690a: H9 — pred sin^2 th12 vs kombiniertes JUNO+NuFIT ==')
c13sq = 1 - S13
pred12 = bp * bp / c13sq
say(f'beta_pair^2 = {mp.nstr(bp * bp, 18)}')
say(f'pred sin^2 th12 = {mp.nstr(pred12, 12)}')
z_juno = (pred12 - S12_JUNO) / S12_JUNO_S
z_nufit = (pred12 - S12_NUFIT) / S12_NUFIT_S
say(f'z vs JUNO (0,3036 +- 0,0064): {mp.nstr(z_juno, 6)}')
say(f'z vs NuFIT (0,303 +- 0,012): {mp.nstr(z_nufit, 6)}')
w_j = 1 / (S12_JUNO_S ** 2); w_n = 1 / (S12_NUFIT_S ** 2)
m_comb = (S12_JUNO * w_j + S12_NUFIT * w_n) / (w_j + w_n)
s_comb = 1 / sqrt(w_j + w_n)
z_comb = (pred12 - m_comb) / s_comb
say(f'kombiniert: mean={mp.nstr(m_comb, 10)}, sigma={mp.nstr(s_comb, 8)}')
say(f'z_comb: {mp.nstr(z_comb, 8)}  (Kriterium: |z|<2 vertraeglich, >=3 widerlegt; sigma<=0,004 -> entscheidbar)')
say(f'sigma_comb <= 0,004: {s_comb <= mpf("0.004")}')
if abs(z_comb) < 2:
    h690a = 'vertraeglich'
elif abs(z_comb) >= 3:
    h690a = 'widerlegt'
else:
    h690a = 'unentschieden'
say(f'H690a = {h690a} (z_comb: {mp.nstr(z_comb, 4)}; sigma: {mp.nstr(s_comb, 5)})')

# H690b: H46 window recheck
say('== H690b: H46 — Fenster sin^2 th23 [0,4913; 0,4975] vs NuFIT v6.1 ==')
lo_w, hi_w = mpf("0.4913"), mpf("0.4975")
s1_lo, s1_hi = S23 - S23_S, S23 + S23_S
s2_lo, s2_hi = S23 - 2 * S23_S, S23 + 2 * S23_S
touch1 = not (s1_hi < lo_w or s1_lo > hi_w)
touch2 = not (s2_hi < lo_w or s2_lo > hi_w)
width2 = s2_hi - s2_lo
say(f'1sigma [{mp.nstr(s1_lo, 5)}; {mp.nstr(s1_hi, 5)}] beruehrt Fenster: {touch1}; 2sigma-Beruehrung: {touch2} (Breite {mp.nstr(width2, 5)})')
d_bw = min(abs(S23 - lo_w), abs(S23 - hi_w))
say(f'Abstand Bestwert zu Fenster = {mp.nstr(d_bw, 6)} = {mp.nstr(d_bw / S23_S, 4)} sigma')
if not touch2:
    h690b = 'widerlegt'
elif touch1 and width2 < mpf("0.06"):
    h690b = 'bestaetigt'
else:
    h690b = 'unentschieden'
say(f'H690b = {h690b}')

# H690c: cot thW vs gamma_L
say('== H690c: cot theta_W vs gamma_L ==')
cotW = sqrt((1 - SW) / SW)
x = SW
dcot = -1 / (2 * x * sqrt(x * (1 - x)))
s_cot = abs(dcot) * SW_S
z_cot = (gamL - cotW) / s_cot
say(f'cot thW = {mp.nstr(cotW, 10)} +- {mp.nstr(s_cot, 4)}; gamma_L = {mp.nstr(gamL, 10)}; z = {mp.nstr(z_cot, 6)}')

# K1: register hits near beta_pair^2 and eta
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
say(f'K0_pass = {1 if k0_ok else 0}')
say(f'beta_pair = {mp.nstr(bp, 20)}')
say(f'pred_s12 = {mp.nstr(pred12, 15)}')
say(f'z_juno = {mp.nstr(z_juno, 8)}')
say(f'z_nufit = {mp.nstr(z_nufit, 8)}')
say(f'mean_comb = {mp.nstr(m_comb, 18)}')
say(f'sigma_comb = {mp.nstr(s_comb, 18)}')
say(f'z_comb = {mp.nstr(z_comb, 12)}')
say(f'sigma_comb_le_0004 = {1 if s_comb <= mpf("0.004") else 0}')
say(f'H690a = {h690a}')
say(f'H690b = {h690b}')
say(f'touch1 = {1 if touch1 else 0}')
say(f'touch2 = {1 if touch2 else 0}')
say(f'z_cot = {mp.nstr(z_cot, 8)}')
say(f'cotW = {mp.nstr(cotW, 12)}')
say(f'gamma_L = {mp.nstr(gamL, 15)}')
say(f'eta = {mp.nstr(eta, 15)}')
say(f'K1_hits_bp2 = {h1}')
say(f'K1_hits_eta = {h2}')

with open(os.path.join(HERE, 'k965_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
daten = {'K0': {'pass': bool(k0_ok), 'beta_pair': mp.nstr(bp, 25), 'gamma_L': mp.nstr(gamL, 20), 'eta': mp.nstr(eta, 20)},
         'H690a': {'pred_s12': mp.nstr(pred12, 15), 'z_juno': mp.nstr(z_juno, 8), 'z_nufit': mp.nstr(z_nufit, 8),
                   'mean_comb': mp.nstr(m_comb, 12), 'sigma_comb': mp.nstr(s_comb, 10), 'z_comb': mp.nstr(z_comb, 8), 'verdict': h690a},
         'H690b': {'touch1': bool(touch1), 'touch2': bool(touch2), 'verdict': h690b},
         'H690c': {'z_cot': mp.nstr(z_cot, 8)},
         'K1': {'hits_bp2': h1, 'hits_eta': h2, 'n': len(rvals)}}
with open(os.path.join(HERE, 'k965_daten.json'), 'w', encoding='utf-8') as f:
    json.dump(daten, f, indent=2, ensure_ascii=False)
