#!/usr/bin/env python3
# k956: H681 — kombiniertes Massen-chi2: ist beta_sym = argmin(z_W^2 + z_tau^2 + z_e^2)?
# Vorab: Vorab_H681_Massen_Chi2.md (Commit 34f0cc54, vor der Rechnung).
# Hauptlauf: K0 in mpmath 40, Scan in float. Gegenprobe: k956b_gegenprobe.py.
import json, math, os
from mpmath import mp, mpf, pi, sqrt, log

HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')

BETA_SYM = 0.5494056410
ME_PDG = 0.51099895069; SE = 1.6e-10
MMU = 105.6583755; MTAU = 1776.93; SMTAU = 0.09
MZ = 91.1880; MW = 80.3625; SW = 0.0077
GT = math.log(2) / (math.pi * math.sqrt(3))
TOL = 5e-8

def gL(b): return (1 + b * b) / (1 - b * b)
def zW(b):
    g = gL(b)
    return (MZ * g / math.sqrt(1 + g * g) - MW) / SW

def ratios(r2, t):
    s = [1 + 2 * math.sqrt(r2) * math.cos(t + 2 * math.pi * i / 3) for i in range(3)]
    m = sorted(x * x for x in s)
    return [x / m[1] for x in m]

def mtau_me(b):
    gg = gL(b) * GT
    t = (math.pi / 4 - gg / 2) / 3
    target = ME_PDG / MMU
    # Sekant mit Clamping, Fallback Bisektion auf [1e-4, 2]
    x0, x1 = 0.45, 0.55
    f0 = ratios(x0, t)[0] - target
    ok = False
    for _ in range(60):
        f1 = ratios(x1, t)[0] - target
        if abs(f1) < 1e-15: ok = True; break
        if f1 == f0: break
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        x0, f0 = x1, f1
        x1 = min(max(x2, 1e-6), 3.0)
    if not ok:
        lo, hi = 1e-4, 2.0
        flo = ratios(lo, t)[0] - target
        fhi = ratios(hi, t)[0] - target
        if flo * fhi <= 0:
            for _ in range(120):
                m = 0.5 * (lo + hi)
                fm = ratios(m, t)[0] - target
                if flo * fm <= 0: hi = m
                else: lo, flo = m, fm
            x1 = 0.5 * (lo + hi)
    r2 = x1
    rr = ratios(r2, t)
    return rr[2] * MMU, rr[0] * MMU   # m_tau, m_e

def zT(b):
    return (mtau_me(b)[0] - MTAU) / SMTAU
def zE(b):
    return (mtau_me(b)[1] - ME_PDG) / SE
def chi2(b):
    zw = zW(b)
    zt = zT(b)
    ze = zE(b)
    return zw * zw + zt * zt + ze * ze

def main():
    out = []
    def say(s):
        out.append(s); print(s, flush=True)

    # K0 in mpmath: z_W(beta_sym), z_tau(beta_sym), Korridor
    mp.dps = 40
    def gLm(b):
        b = mpf(b); return (1 + b * b) / (1 - b * b)
    def zWm(b):
        g = gLm(b)
        return (mpf("91.1880") * g / mp.sqrt(1 + g * g) - mpf("80.3625")) / mpf("0.0077")
    def ratiosm(r2, t):
        s = [1 + 2 * mp.sqrt(r2) * mp.cos(t + 2 * mp.pi * i / 3) for i in range(3)]
        m = sorted(x ** 2 for x in s)
        return [x / m[1] for x in m]
    def mtaum(b):
        gg = gLm(b) * (mp.log(2) / (mp.pi * mp.sqrt(3)))
        t = (mp.pi / 4 - gg / 2) / 3
        r2 = mp.findroot(lambda r: ratiosm(r, t)[0] - mpf("0.51099895069") / mpf("105.6583755"), mpf("0.5"), tol=mpf("1e-35"))
        return ratiosm(r2, t)[2] * mpf("105.6583755")
    def zTm(b):
        return (mtaum(b) - mpf("1776.93")) / mpf("0.09")
    def inv_zT(target):
        return mp.findroot(lambda b: zTm(b) - target, mpf("0.549"))
    t_lo = min(inv_zT(2), inv_zT(-2)); t_hi = max(inv_zT(2), inv_zT(-2))
    zw_bs = zWm(BETA_SYM); zt_bs = zTm(BETA_SYM)
    say(f'K0: z_W(beta_sym) = {mp.nstr(zw_bs, 8)}  (H675: -0,1317)')
    say(f'K0: z_tau(beta_sym) = {mp.nstr(zt_bs, 8)}  (H675/H677: 2,2684)')
    say(f'K0: m_tau-Korridor = [{mp.nstr(t_lo, 13)}; {mp.nstr(t_hi, 13)}]  (H677: [0,5491262780; 0,5493880890])')
    k0_ok = (abs(zw_bs - mpf("-0.1317")) < mpf("0.001") and abs(zt_bs - mpf("2.2684")) < mpf("0.001")
             and abs(t_lo - mpf("0.549126277972")) < mpf("1e-9") and abs(t_hi - mpf("0.54938808905")) < mpf("1e-9"))
    say(f'K0 PASS={k0_ok}')

    # H681: Scan chi2 auf 200000-Gitter in [0.50; 0.60]
    say('== H681: chi2(beta) = z_W^2 + z_tau^2 + z_e^2, Gitter 200000 in [0.50; 0.60] ==')
    N = 100000
    best = (float('inf'), None)
    best_zw = (float('inf'), None); best_zt = (float('inf'), None); best_ze = (float('inf'), None)
    for i in range(N):
        b = 0.50 + 0.10 * (i + 0.5) / N
        zw = zW(b); zt = zT(b); ze = zE(b)
        c = zw * zw + zt * zt + ze * ze
        if c < best[0]: best = (c, b)
        if abs(zw) < best_zw[0]: best_zw = (abs(zw), b)
        if abs(zt) < best_zt[0]: best_zt = (abs(zt), b)
        if abs(ze) < best_ze[0]: best_ze = (abs(ze), b)
    beta_star, chi2_min = best[1], best[0]
    # chi2 an beta_sym (feiner, eigener Wert)
    chi2_bs_exact = chi2(BETA_SYM)
    say(f'beta* (argmin chi2) = {beta_star!r}')
    say(f'chi2_min = {chi2_min!r}')
    say(f'chi2(beta_sym_voll) = {chi2_bs_exact!r}')
    say(f'd_H681a = {abs(beta_star - BETA_SYM)!r}')
    say(f'H681a_hit = {abs(beta_star - BETA_SYM) <= TOL}')
    dchi = chi2_bs_exact - chi2_min
    say(f'dchi2 = {dchi!r}  (1sigma<=1, 2sigma<=4)')
    say(f'|beta* - beta_sym| = {abs(beta_star - BETA_SYM):.6e}')
    say(f'argmin|z_W| = {best_zw[1]!r} (|z_W|={best_zw[0]:.4f})')
    say(f'argmin|z_tau| = {best_zt[1]!r} (|z_tau|={best_zt[0]:.4f})')
    say(f'argmin|z_e| = {best_ze[1]!r} (|z_e|={best_ze[0]:.4f})')
    say(f'z_W(beta*) = {zW(beta_star)!r}, z_tau(beta*) = {zT(beta_star)!r}, z_e(beta*) = {zE(beta_star)!r}')
    say(f'z_W(beta_sym) = {zW(BETA_SYM)!r}, z_tau(beta_sym) = {zT(BETA_SYM)!r}, z_e(beta_sym) = {zE(BETA_SYM)!r}')

    # K1: Register-Werte innerhalb 5e-8 von beta*
    reg = json.load(open(REG, encoding='utf-8'))
    rvals = []
    def walk(o):
        if isinstance(o, dict):
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
        elif isinstance(o, (int, float)) and not isinstance(o, bool):
            rvals.append(float(o))
        elif isinstance(o, str):
            try: rvals.append(float(o))
            except ValueError: pass
    walk(reg)
    hits = sum(1 for v in rvals if abs(v - beta_star) <= TOL)
    span = max(rvals) - min(rvals)
    exp_k1 = len(rvals) * 2 * TOL / span
    say(f'K1: {hits} von {len(rvals)} Register-Werten innerhalb 5e-8 von beta* (erwartet ~{exp_k1:.2e})')

    say('== key values ==')
    say(f'beta_star = {beta_star!r}')
    say(f'chi2_min = {chi2_min!r}')
    say(f'chi2_beta_sym = {chi2_bs_exact!r}')
    say(f'd_H681a = {abs(beta_star - BETA_SYM)!r}')
    say(f'H681a_hit = {abs(beta_star - BETA_SYM) <= TOL}')
    say(f'dchi2 = {dchi!r}')
    say(f'argmin_zw = {best_zw[1]!r}')
    say(f'argmin_zt = {best_zt[1]!r}')
    say(f'argmin_ze = {best_ze[1]!r}')
    say(f'zW_bs = {zW(BETA_SYM)!r}')
    say(f'zT_bs = {zT(BETA_SYM)!r}')
    say(f'zE_bs = {zE(BETA_SYM)!r}')
    say(f'K1_hits = {hits}')
    say(f'K0_pass = {k0_ok}')

    with open(os.path.join(HERE, 'k956_out.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    daten = {'K0': {'pass': k0_ok, 'zW_bs': mp.nstr(zw_bs, 10), 'zT_bs': mp.nstr(zt_bs, 10),
                    'corridor': [mp.nstr(t_lo, 15), mp.nstr(t_hi, 15)]},
             'H681a': {'beta_star': beta_star, 'chi2_min': chi2_min, 'd': abs(beta_star - BETA_SYM), 'hit': bool(abs(beta_star - BETA_SYM) <= TOL)},
             'H681b': {'chi2_beta_sym': chi2_bs_exact, 'dchi2': dchi},
             'H681c': {'argmin_zw': best_zw[1], 'argmin_zt': best_zt[1], 'argmin_ze': best_ze[1]},
             'K1': {'hits': hits, 'n': len(rvals), 'expected': exp_k1}}
    with open(os.path.join(HERE, 'k956_daten.json'), 'w', encoding='utf-8') as f:
        json.dump(daten, f, indent=2, ensure_ascii=False)

main()
