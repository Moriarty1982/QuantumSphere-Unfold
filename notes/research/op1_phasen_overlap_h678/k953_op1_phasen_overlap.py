#!/usr/bin/env python3
# k953: H678 — 2-3 phasenverschobene Wurzeln im m_tau-Korridor, deren Ueberlapp beta_sym ergibt.
# Vorab: Vorab_H678_Phasen_Overlap.md (Commit 316de0a3, vor der Rechnung).
# Hauptlauf (mpmath 40, wie k908/k950). Gegenprobe: k953b_gegenprobe.py.
import json, os
from mpmath import mp, mpf, pi, sqrt, log, cos, sin, cosh, tanh, atanh, exp as mexp, fabs

mp.dps = 40
HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')

ME = mpf("0.51099895"); MMU = mpf("105.6583755"); MTAU = mpf("1776.93"); SMTAU = mpf("0.09")
MZ = mpf("91.1880"); MW = mpf("80.3625"); SW = mpf("0.0077")
GT = log(2) / (pi * sqrt(3))
BETA_SYM = mpf("0.5494056410")
TOL = mpf("5e-8")

def gL(b):
    b = mpf(b)
    return (1 + b * b) / (1 - b * b)

def zW(b):
    g = gL(b)
    return (MZ * g / sqrt(1 + g * g) - MW) / SW

def ratios(r2, t):
    s = [1 + 2 * sqrt(r2) * cos(t + 2 * pi * i / 3) for i in range(3)]
    m = sorted(x ** 2 for x in s)
    return [x / m[1] for x in m]

def mtau(b):
    gg = gL(b) * GT
    t = (pi / 4 - gg / 2) / 3
    r2 = mp.findroot(lambda r: ratios(r, t)[0] - ME / MMU, mpf("0.5"), tol=mpf("1e-35"))
    return ratios(r2, t)[2] * MMU

def zT(b):
    return (mtau(b) - MTAU) / SMTAU

def inv_zT(target):
    return mp.findroot(lambda b: zT(b) - target, mpf("0.549"))

def main():
    out = []
    def say(s):
        out.append(s); print(s, flush=True)

    # K0: Korridor + H164-Werte
    t_lo = min(inv_zT(2), inv_zT(-2)); t_hi = max(inv_zT(2), inv_zT(-2))
    say(f"m_tau-Korridor: [{mp.nstr(t_lo, 15)}; {mp.nstr(t_hi, 15)}]  (H675: [0,549126277972; 0,54938808905])")
    say(f"z_tau(beta_sym) = {mp.nstr(zT(BETA_SYM), 10)}  (H675: 2,2684)")
    say(f"H164: Bloch-Mischung 0,5493; Tetraeder 1/sqrt3 = {mp.nstr(1/sqrt(3), 12)}")
    k0_ok = (abs(t_lo - mpf("0.549126277972")) < mpf("1e-9") and abs(t_hi - mpf("0.54938808905")) < mpf("1e-9")
             and abs(zT(BETA_SYM) - mpf("2.2684")) < mpf("0.001"))
    say(f"K0 PASS={k0_ok}")

    # H678b: R3 exakt invertiert
    say('== H678b: r*(n) = tanh(artanh(beta_sym)/n) ==')
    rstar = {}
    for n in (2, 3, 4):
        r = tanh(atanh(BETA_SYM) / n)
        rstar[n] = r
        say(f"  n={n}: r* = {mp.nstr(r, 15)}  im Korridor: {t_lo <= r <= t_hi}")

    # H678a: Scan. R1 (symmetrische Phasen 2 pi k/n) ist analytisch 0 (Summe der
    # Einheitswurzeln); daher R1b: n=2 mit allgemeinem relativen Winkel delta,
    # beta = r*|cos(delta/2)| <= r. R2 = r, R3 = tanh(n*artanh r). Scan in float.
    say('== H678a: Scan n in {2,3,4}, r-Gitter 20000 im Korridor ==')
    import math
    NR = 20000
    ND = 2000
    best = {'R1b': (1.0, None), 'R2': (1.0, None), 'R3': (1.0, None)}
    hits = []
    all_overlaps = []
    t_lo_f, t_hi_f, bs_f = float(t_lo), float(t_hi), float(BETA_SYM)
    for n in (2, 3, 4):
        for i in range(NR):
            r = t_lo_f + (t_hi_f - t_lo_f) * (i + 0.5) / NR
            v2 = r
            v3 = math.tanh(n * math.atanh(r))
            for rule, v in (('R2', v2), ('R3', v3)):
                d = abs(v - bs_f)
                if d < best[rule][0]: best[rule] = (d, (n, r))
                if d <= float(TOL): hits.append((rule, n, r, v))
            all_overlaps.extend([v2, v3])
            if n == 2:
                for j in range(ND):
                    delta = math.pi * (j + 0.5) / ND
                    v1 = r * abs(math.cos(delta / 2))
                    all_overlaps.append(v1)
                    d = abs(v1 - bs_f)
                    if d < best['R1b'][0]: best['R1b'] = (d, (n, r, float(delta)))
                    if d <= float(TOL): hits.append(('R1b', n, r, v1))
    # R1 symmetrisch: Summe der n Einheitsphasen = 0 -> Overlap 0 (analytisch, dokumentiert)
    say(f"  R1 (symmetrische Phasen): |Summe e^(i(phi0+2 pi k/n))| = 0 identisch -> Overlap 0")
    for rule in ('R1b', 'R2', 'R3'):
        d, params = best[rule]
        say(f"  {rule}: min|overlap - beta_sym| = {d:.8f}  bei n={params[0]}, r={params[1]:.12f}" + (f", delta={params[2]:.6f}" if rule == 'R1b' else ""))
    say(f"  H678a hits = {len(hits)}")
    for h in hits[:10]: say(f"    TREFFER: {h}")

    # m_W-Lesart am besten R3-Treffer: z_W(overlap) vs z_W(r)
    say('== m_W-Lesart: z_W(overlap) vs z_W(einzelwurzel) ==')
    for n in (2, 3, 4):
        r = rstar[n]
        v3 = tanh(n * atanh(r))   # = beta_sym per Konstruktion
        say(f"  n={n}: z_W(r*) = {mp.nstr(zW(r), 6)}, z_W(overlap=beta_sym) = {mp.nstr(zW(BETA_SYM), 6)}")

    # K1: Zufall — Overlap-Werte vs nonzero Register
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
    # Sample der Overlaps (R1-Werte + R2/R3 auf r-Gitter) gegen Register
    k1hits = 0
    for v in all_overlaps[::50]:
        for x in rv_nz:
            if abs(float(v) - x) <= float(TOL): k1hits += 1
    exp_k1 = len(all_overlaps[::50]) * len(rv_nz) * 2 * float(TOL) / 1.0
    say(f"  K1: {k1hits} Treffer auf {len(rv_nz)} nonzero Register-Werte (Sample {len(all_overlaps[::50])} Overlaps), erwartet ~{exp_k1:.2e}")

    daten = {'K0': {'pass': k0_ok, 't_lo': mp.nstr(t_lo, 18), 't_hi': mp.nstr(t_hi, 18), 'zT_beta_sym': mp.nstr(zT(BETA_SYM), 12)},
             'H678b': {str(n): {'r_star': mp.nstr(r, 18), 'in_corridor': bool(t_lo <= r <= t_hi)} for n, r in rstar.items()},
             'H678a': {'hits': len(hits), 'best': {rule: {'min_absdiff': float(best[rule][0]), 'n': best[rule][1][0], 'r': float(best[rule][1][1])} for rule in best}},
             'mW': {str(n): {'zW_r': mp.nstr(zW(rstar[n]), 10), 'zW_overlap': mp.nstr(zW(BETA_SYM), 10)} for n in rstar},
             'K1': {'hits': k1hits, 'expected': exp_k1, 'n_register_nonzero': len(rv_nz)}}
    with open(os.path.join(HERE, 'k953_daten.json'), 'w', encoding='utf-8') as f:
        json.dump(daten, f, indent=1, ensure_ascii=False)

    say('== key values ==')
    say(f"t_lo = {mp.nstr(t_lo, 18)}")
    say(f"t_hi = {mp.nstr(t_hi, 18)}")
    say(f"zT_beta_sym = {mp.nstr(zT(BETA_SYM), 15)}")
    say(f"min_R1b = {best['R1b'][0]:.17g}")
    say(f"min_R2 = {mp.nstr(best['R2'][0], 17)}")
    say(f"min_R3 = {mp.nstr(best['R3'][0], 17)}")
    say(f"r_star_n2 = {mp.nstr(rstar[2], 17)}")
    say(f"r_star_n3 = {mp.nstr(rstar[3], 17)}")
    say(f"r_star_n4 = {mp.nstr(rstar[4], 17)}")
    say(f"H678a_hits = {len(hits)}")
    say(f"K1_hits = {k1hits}")
    with open(os.path.join(HERE, 'k953_out.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    print(f"PASS={k0_ok}, H678a_hits={len(hits)}, min R1b={best['R1b'][0]:.6g}, R2={best['R2'][0]:.6g}, R3={best['R3'][0]:.6g}")
    return 0 if k0_ok else 1

if __name__ == '__main__':
    raise SystemExit(main())
