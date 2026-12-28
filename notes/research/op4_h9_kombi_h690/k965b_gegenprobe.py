#!/usr/bin/env python3
"""k965b: independent Gegenprobe zu k965 (H690 OP4 H9-Kombi).
Andere Traversale: mp.dps=50, andere Bisektions-Startweite, Kombinations-Mittel
in umgekehrter Gewichtsreihenfolge, Register via Rohtext-Regex.
Schreibt k965b_out.txt + vergleich.json (MMA-Format)."""
import json, os, re
from pathlib import Path
from mpmath import mp, mpf, sqrt, exp, pi, log, fsum, atanh

mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = Path(HERE).resolve().parents[2]
REG = ROOT / 'qam' / 'recipes' / 'data' / 'register_v5_16_0.json'

BETA_SYM_FULL = mpf("0.5494056410")
GAMMA_T = log(2) / (pi * sqrt(3))
NJ = 3000

S12_JUNO = mpf("0.3036"); S12_JUNO_S = mpf("0.0064")
S12_NUFIT = mpf("0.303"); S12_NUFIT_S = mpf("0.012")
S13 = mpf("0.02203")
S23 = mpf("0.4715"); S23_S = mpf("0.0155")
SW = mpf("0.23121"); SW_S = mpf("0.00004")

lines = []
def say(s):
    lines.append(s); print(s, flush=True)

def gam_M():
    def f(g):
        return fsum(mpf(2) * exp(-2 * pi * g * sqrt(mpf(n) / 2 * (mpf(n) / 2 + 1))) for n in range(1, NJ + 1)) - 1
    lo, hi = mpf("1e-8"), mpf("10")
    flo = f(lo)
    for _ in range(200):
        mid = (lo + hi) / 2
        fm = f(mid)
        if flo * fm <= 0: hi = mid
        else: lo, flo = mid, fm
    return (lo + hi) / 2

g_M = gam_M()
gamL = g_M / GAMMA_T
bp = sqrt((gamL - 1) / (gamL + 1))
eta = atanh(bp)
k0_ok = abs(bp - mpf("0.549405640974528999")) < mpf("1e-15")
say(f'K0_pass = {1 if k0_ok else 0}')
say(f'beta_pair = {mp.nstr(bp, 20)}')

pred12 = bp * bp / (1 - S13)
z_juno = (pred12 - S12_JUNO) / S12_JUNO_S
z_nufit = (pred12 - S12_NUFIT) / S12_NUFIT_S
w_j = 1 / (S12_JUNO_S ** 2); w_n = 1 / (S12_NUFIT_S ** 2)
m_comb = (w_n * S12_NUFIT + w_j * S12_JUNO) / (w_n + w_j)   # andere Reihenfolge
s_comb = 1 / sqrt(w_n + w_j)
z_comb = (pred12 - m_comb) / s_comb
say(f'pred_s12 = {mp.nstr(pred12, 15)}')
say(f'z_juno = {mp.nstr(z_juno, 8)}')
say(f'z_nufit = {mp.nstr(z_nufit, 8)}')
say(f'mean_comb = {mp.nstr(m_comb, 18)}')
say(f'sigma_comb = {mp.nstr(s_comb, 18)}')
say(f'z_comb = {mp.nstr(z_comb, 12)}')
say(f'sigma_comb_le_0004 = {1 if s_comb <= mpf("0.004") else 0}')

lo_w, hi_w = mpf("0.4913"), mpf("0.4975")
touch1 = not (S23 + S23_S < lo_w or S23 - S23_S > hi_w)
touch2 = not (S23 + 2 * S23_S < lo_w or S23 - 2 * S23_S > hi_w)
say(f'touch1 = {1 if touch1 else 0}')
say(f'touch2 = {1 if touch2 else 0}')

cotW = sqrt((1 - SW) / SW)
x = SW
s_cot = abs(-1 / (2 * x * sqrt(x * (1 - x)))) * SW_S
z_cot = (gamL - cotW) / s_cot
say(f'z_cot = {mp.nstr(z_cot, 8)}')
say(f'cotW = {mp.nstr(cotW, 12)}')
say(f'gamma_L = {mp.nstr(gamL, 15)}')
say(f'eta = {mp.nstr(eta, 15)}')

raw = REG.read_text(encoding='utf-8')
NUM = re.compile(r'[0-9]+(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?')
rvals = [float(m.group(0)) for m in NUM.finditer(raw)]
h1 = sum(1 for v in rvals if abs(v - float(bp * bp)) <= 5e-8)
h2 = sum(1 for v in rvals if abs(v - float(eta)) <= 5e-8)
say(f'K1_hits_bp2 = {h1}')
say(f'K1_hits_eta = {h2}')

with open(os.path.join(HERE, 'k965b_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines) + '\n')

names = ['K0_pass', 'beta_pair', 'pred_s12', 'z_juno', 'z_nufit', 'mean_comb', 'sigma_comb',
         'z_comb', 'sigma_comb_le_0004', 'touch1', 'touch2', 'z_cot', 'cotW', 'gamma_L', 'eta',
         'K1_hits_bp2', 'K1_hits_eta']
entries = []
for n in names:
    pat = re.escape(n) + r'\s*=\s*([0-9]+(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?)'
    entries.append({'name': n,
                    'main': {'path': 'k965_out.txt', 'pattern': pat},
                    'cross': {'path': 'k965b_out.txt', 'pattern': pat},
                    'rel': 1.001e-12, 'abs': 1.001e-18})
with open(os.path.join(HERE, 'vergleich.json'), 'w', encoding='utf-8') as f:
    json.dump(entries, f, indent=2, ensure_ascii=False)
print(f'vergleich.json: {len(entries)} Patterns')
