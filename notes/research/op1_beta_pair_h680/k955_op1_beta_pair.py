#!/usr/bin/env python3
# k955: H680 — beta_sym vs Zaehlwert beta_pair (DL/M-ABCK) auf volle Praezision.
# Vorab: Vorab_H680_Beta_Pair.md (Commit 2b004a42, vor der Rechnung).
# Hauptlauf (mpmath 40 wie k943). Gegenprobe: k955b_gegenprobe.py.
import json, os
from mpmath import mp, mpf, sqrt, exp, pi, log, fsum, findroot

mp.dps = 40
HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')

BETA_SYM_FULL = mpf("0.5494056410")     # r67-Referenz, 10 Stellen
GAMMA_L_R67   = mpf("1.8646997646")      # r67-Referenz
GAMMA_BI_REG  = mpf("0.2375330")         # Register/Postulat, 7 Stellen
TOL = mpf("5e-8")
NJ = 2000

out = []
def say(s):
    out.append(s); print(s, flush=True)

A_area = [sqrt(mpf(n) / 2 * (mpf(n) / 2 + 1)) for n in range(1, NJ + 1)]
A_flat = [mpf(n) / 2 + mpf("0.5") for n in range(1, NJ + 1)]

def gam_count(weight, area):
    f = lambda g: fsum(weight(n) * exp(-2 * pi * g * area[n - 1]) for n in range(1, NJ + 1)) - 1
    # f fallend in g; robustes Bracket + Bisektion statt festem Start
    lo, hi = mpf("1e-6"), mpf("5")
    flo = f(lo)
    for _ in range(300):
        mid = (lo + hi) / 2
        fm = f(mid)
        if flo * fm <= 0: hi = mid
        else: lo, flo = mid, fm
    return (lo + hi) / 2

def beta_of(gL):
    return sqrt((gL - 1) / (gL + 1))

# K0 + Hauptwerte: DL/M (Gewicht 2, area sqrt(j(j+1))), ABCK (j=1/2)
say('== K0/H668-Reproduktion ==')
g_M = gam_count(lambda n: 2, A_area)
g_T = findroot(lambda g: 2 * exp(-2 * pi * g * A_area[0]) - 1, mpf("0.13"))
g_P = gam_count(lambda n: n + 1, A_area)
gamL = g_M / g_T
beta_pair = beta_of(gamL)
say(f'gamma_M = {mp.nstr(g_M, 25)}')
say(f'gamma_T = {mp.nstr(g_T, 25)}  (ln2/(pi*sqrt3) = {mp.nstr(log(2)/(pi*sqrt(3)), 25)})')
say(f'gamma_P = {mp.nstr(g_P, 25)}')
say(f'gamma_L = {mp.nstr(gamL, 25)}')
say(f'beta_pair = {mp.nstr(beta_pair, 25)}')
res_M = abs(fsum([mpf(2) * exp(-2 * pi * g_M * A_area[n - 1]) for n in range(1, NJ + 1)]) - 1)
res_T = abs(2 * exp(-2 * pi * g_T * A_area[0]) - 1)
say(f'residuen: M {mp.nstr(res_M, 5)}, T {mp.nstr(res_T, 5)}')
k0_ok = (abs(g_M - mpf("0.237532957965921")) < mpf("1e-14")
         and abs(g_T - mpf("0.127384023140948")) < mpf("1e-14")
         and abs(g_P - mpf("0.274066858232830")) < mpf("1e-14")
         and abs(gamL - mpf("1.86469976460937")) < mpf("1e-12")
         and res_M < mpf("1e-30") and res_T < mpf("1e-30"))
say(f'K0 PASS={k0_ok}')

# H680a: Kern — beta_pair vs beta_sym_voll
say('== H680a: |beta_pair - beta_sym_voll| ==')
d_a = abs(beta_pair - BETA_SYM_FULL)
say(f'|beta_pair - beta_sym_voll| = {mp.nstr(d_a, 15)}')
h680a = d_a <= TOL
say(f'H680a hit = {h680a} (Kriterium <= 5e-8)')

# H680b: Kette
say('== H680b: Zaehlung vs Postulat ==')
gL_from_bs = (1 + BETA_SYM_FULL**2) / (1 - BETA_SYM_FULL**2)
say(f'|gamma_M - gamma_BI(7 Stellen)| = {mp.nstr(abs(g_M - GAMMA_BI_REG), 10)}')
say(f'|gamma_L - gamma_L(r67)| = {mp.nstr(abs(gamL - GAMMA_L_R67), 10)}')
say(f'|gamma_L(Zaehlung) - gamma_L(beta_sym_voll)| = {mp.nstr(abs(gamL - gL_from_bs), 10)}')
say(f'gamma_L(beta_sym_voll) = {mp.nstr(gL_from_bs, 20)}')

# H680c: Register-Uniqueness um beta_pair / beta_sym_voll
reg = json.load(open(REG, encoding='utf-8'))
rvals = []      # numerisch nur (wie H677: 83 Werte)
rvals_str = []  # Zusaetzlich Zahlen-Tokens aus Strings (z.B. model_state input)
def walk(o, path):
    if isinstance(o, dict):
        for k, v in o.items(): walk(v, path + '/' + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, path + f'[{i}]')
    elif isinstance(o, (int, float)) and not isinstance(o, bool):
        rvals.append((float(o), path))
    elif isinstance(o, str):
        try:
            rvals.append((float(o), path))          # ganze Zeichenkette numerisch (wie H677: 83 Werte)
        except ValueError:
            import re as _re
            for tok in _re.findall(r'-?[0-9]+\.?[0-9]*(?:[eE][+-]?[0-9]+)?', o):
                try: rvals_str.append((float(tok), path))   # in laengeren Strings eingebettet
                except ValueError: pass
walk(reg, '')
hits_pair = [(v, src) for v, src in rvals if abs(v - float(beta_pair)) <= 5e-8]
hits_bs = [(v, src) for v, src in rvals if abs(v - float(BETA_SYM_FULL)) <= 5e-8]
hits_pair_str = [(v, src) for v, src in rvals_str if abs(v - float(beta_pair)) <= 5e-8]
say(f'== H680c: numerische Register-Werte innerhalb 5e-8 von beta_pair: {len(hits_pair)} {hits_pair}')
say(f'== H680c: numerische Register-Werte innerhalb 5e-8 von beta_sym_voll: {len(hits_bs)} {hits_bs}')
say(f'== H680c: String-Tokens innerhalb 5e-8 von beta_pair: {len(hits_pair_str)} {hits_pair_str}')
span = max(v for v, _ in rvals) - min(v for v, _ in rvals)
exp_c = len(rvals) * 2 * 5e-8 / span
say(f'Zufallserwartung ~ {exp_c:.2e} von {len(rvals)} numerischen Werten')

# H680d: Varianten-Spezifitaet
say('== H680d: Varianten ==')
variants = {}
for w in (1, 2, 3, 4):
    g = gam_count(lambda n, w=w: w, A_area)
    variants[f'gewicht_{w}_sqrtjj1'] = beta_of(g / g_T)
g_flat = gam_count(lambda n: 2, A_flat)
variants['gewicht_2_flach_jhalb'] = beta_of(g_flat / g_T)
for k, v in variants.items():
    say(f'  {k}: beta = {mp.nstr(v, 15)}  |d zu beta_sym_voll| = {mp.nstr(abs(v - BETA_SYM_FULL), 8)}')

say('== key values ==')
say(f'beta_pair = {mp.nstr(beta_pair, 20)}')
say(f'd_H680a = {mp.nstr(d_a, 12)}')
say(f'H680a_hit = {h680a}')
say(f'gamma_M = {mp.nstr(g_M, 18)}')
say(f'gamma_L = {mp.nstr(gamL, 18)}')
say(f'd_gammaM_BI = {mp.nstr(abs(g_M - GAMMA_BI_REG), 8)}')
say(f'd_gammaL_r67 = {mp.nstr(abs(gamL - GAMMA_L_R67), 8)}')
say(f'd_gammaL_bs = {mp.nstr(abs(gamL - gL_from_bs), 8)}')
say(f'reg_hits_pair = {len(hits_pair)}')
say(f'reg_hits_bs = {len(hits_bs)}')
say(f'string_hits_pair = {len(hits_pair_str)}')
for w in (1, 2, 3, 4):
    say(f'd_variant_gewicht_{w} = {mp.nstr(abs(variants[f"gewicht_{w}_sqrtjj1"] - BETA_SYM_FULL), 10)}')
say(f'd_variant_gewicht_2_flach = {mp.nstr(abs(variants["gewicht_2_flach_jhalb"] - BETA_SYM_FULL), 10)}')
say(f'K0_pass = {k0_ok}')

with open(os.path.join(HERE, 'k955_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
daten = {'K0': {'pass': k0_ok},
         'H680a': {'beta_pair': mp.nstr(beta_pair, 25), 'd': mp.nstr(d_a, 15), 'hit': bool(h680a)},
         'H680b': {'d_gammaM_BI': mp.nstr(abs(g_M - GAMMA_BI_REG), 12),
                   'd_gammaL_r67': mp.nstr(abs(gamL - GAMMA_L_R67), 12),
                   'd_gammaL_bs': mp.nstr(abs(gamL - gL_from_bs), 12)},
         'H680c': {'reg_hits_pair': len(hits_pair), 'reg_hits_bs': len(hits_bs),
                   'string_hits_pair': len(hits_pair_str), 'expected': float(exp_c), 'n': len(rvals)},
         'H680d': {k: mp.nstr(v, 20) for k, v in variants.items()}}
with open(os.path.join(HERE, 'k955_daten.json'), 'w', encoding='utf-8') as f:
    json.dump(daten, f, indent=2, ensure_ascii=False)
