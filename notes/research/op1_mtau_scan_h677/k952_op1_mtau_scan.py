#!/usr/bin/env python3
# k952: H677 — registerweiter Scan des m_tau-2sigma-Korridors in beta.
# Vorab: Vorab_H677_mtau_Scan.md (Commit e1fa1579, vor der Rechnung).
# Hauptlauf (mpmath 40, wie k908/k950). Gegenprobe: k952b_gegenprobe.py.
import json, os
from mpmath import mp, mpf, pi, sqrt, log, cos, findroot

mp.dps = 40
HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')

ME = mpf("0.51099895"); MMU = mpf("105.6583755"); MTAU = mpf("1776.93"); SMTAU = mpf("0.09")
GT = log(2) / (pi * sqrt(3))
BETA_SYM = mpf("0.5494056410")
GL668 = mpf("1.86469976460937")

def gL(b):
    b = mpf(b)
    return (1 + b * b) / (1 - b * b)

def ratios(r2, t):
    s = [1 + 2 * sqrt(r2) * cos(t + 2 * pi * i / 3) for i in range(3)]
    m = sorted(x ** 2 for x in s)
    return [x / m[1] for x in m]

def mtau(b):
    gg = gL(b) * GT
    t = (pi / 4 - gg / 2) / 3
    r2 = findroot(lambda r: ratios(r, t)[0] - ME / MMU, mpf("0.5"), tol=mpf("1e-35"))
    return ratios(r2, t)[2] * MMU

def zT(b):
    return (mtau(b) - MTAU) / SMTAU

def inv_zT(target):
    return findroot(lambda b: zT(b) - target, mpf("0.549"))

def collect_register_values(reg):
    """Alle numerischen Werte mit Quelle. Gibt Liste (quelle, wert)."""
    out = []
    def walk(o, path):
        if isinstance(o, dict):
            for k, v in o.items(): walk(v, path + '/' + str(k))
        elif isinstance(o, list):
            for i, v in enumerate(o): walk(v, path + f'[{i}]')
        elif isinstance(o, (int, float)) and not isinstance(o, bool):
            out.append((path, float(o)))
        elif isinstance(o, str):
            try: out.append((path, float(o)))
            except ValueError: pass
    walk(reg, '')
    return out

def main():
    out = []
    def say(s):
        out.append(s); print(s, flush=True)

    # K0: Korridor reproduzieren
    t_lo = min(inv_zT(2), inv_zT(-2)); t_hi = max(inv_zT(2), inv_zT(-2))
    say(f"m_tau-2sigma-Korridor: [{mp.nstr(t_lo, 15)}; {mp.nstr(t_hi, 15)}]  (H675: [0,549126277972; 0,54938808905])")
    say(f"z_tau(beta_sym) = {mp.nstr(zT(BETA_SYM), 10)}  (H675: 2,2684)")
    k0_ok = (abs(t_lo - mpf("0.549126277972")) < mpf("1e-9") and abs(t_hi - mpf("0.54938808905")) < mpf("1e-9")
             and abs(zT(BETA_SYM) - mpf("2.2684")) < mpf("0.001"))
    say(f"K0 PASS={k0_ok}")

    reg = json.load(open(REG, encoding='utf-8'))
    vals = collect_register_values(reg)
    say(f"Register-Werte gesammelt: {len(vals)}")

    # H677a: Werte im Korridor
    in_c = [(p, v) for p, v in vals if t_lo <= v <= t_hi]
    say(f"== H677a: Register-Werte im m_tau-Korridor: {len(in_c)} ==")
    for p, v in sorted(in_c, key=lambda x: x[1]):
        say(f"  {v:.12f}   <- {p}")
    # derived-Werte im Korridor?
    derived_in = [(p, v) for p, v in in_c if '/derived' in p or '/derived[' in p]
    say(f"  davon derived: {len(derived_in)}")

    # H677b: ausgezeichnete Strukturwerte
    fix = findroot(lambda b: b - 2 ** (1 - gL(b)), mpf("0.5493"))
    distinguished = {
        "ln3/2": log(3) / 2,
        "1/sqrt3": 1 / sqrt(3),
        "sqrt2/2": sqrt(2) / 2,
        "Fixpunkt": fix,
        "2^(1-gamma_L)": 2 ** (1 - gL(BETA_SYM)),
        "beta_pair_H668": sqrt((GL668 - 1) / (GL668 + 1)),
        "beta_sym_Z1": BETA_SYM,
    }
    say("== H677b: ausgezeichnete Strukturwerte im Korridor ==")
    dist_in = []
    for name, v in distinguished.items():
        inside = t_lo <= v <= t_hi
        if inside: dist_in.append(name)
        say(f"  {name:<16} = {mp.nstr(v, 15)}  im Korridor: {inside}")
    say(f"  im Korridor: {dist_in}")

    # K1: Zufallserwartung
    allv = [v for _, v in vals]
    span = max(allv) - min(allv)
    expected = len(allv) * float(t_hi - t_lo) / span if span > 0 else 0.0
    say(f"== K1: erwartet ~{expected:.3f} Register-Werte im Korridor (Breite {mp.nstr(t_hi - t_lo, 6)} ueber Spanne {span:.4f}), beobachtet {len(in_c)} ==")

    daten = {'K0': {'pass': k0_ok, 't_lo': mp.nstr(t_lo, 18), 't_hi': mp.nstr(t_hi, 18), 'zT_beta_sym': mp.nstr(zT(BETA_SYM), 12)},
             'H677a': {'n_in_corridor': len(in_c), 'in_corridor': [{'value': v, 'source': p} for p, v in sorted(in_c, key=lambda x: x[1])],
                       'n_derived_in': len(derived_in)},
             'H677b': {'distinguished_in': dist_in, 'all': {k: mp.nstr(v, 18) for k, v in distinguished.items()}},
             'K1': {'n_register_values': len(vals), 'expected': expected, 'observed': len(in_c)}}
    with open(os.path.join(HERE, 'k952_daten.json'), 'w', encoding='utf-8') as f:
        json.dump(daten, f, indent=1, ensure_ascii=False)

    say('== key values ==')
    say(f"t_lo = {mp.nstr(t_lo, 18)}")
    say(f"t_hi = {mp.nstr(t_hi, 18)}")
    say(f"zT_beta_sym = {mp.nstr(zT(BETA_SYM), 15)}")
    say(f"n_in_corridor = {len(in_c)}")
    say(f"n_derived_in = {len(derived_in)}")
    say(f"dist_in = {','.join(dist_in)}")
    say(f"K1_expected = {expected:.10g}")
    with open(os.path.join(HERE, 'k952_out.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    print(f"PASS={k0_ok}, in_corridor={len(in_c)}, derived_in={len(derived_in)}, dist_in={dist_in}")
    return 0 if k0_ok else 1

if __name__ == '__main__':
    raise SystemExit(main())
