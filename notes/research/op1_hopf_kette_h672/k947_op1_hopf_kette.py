#!/usr/bin/env python3
# k947: H672 — Hopf-Kette S^15->S^8->S^4->S^2 als direkte beta_sym-Quelle?
# Vorab: Vorab_H672_Hopf_Kette.md (Commit 9e018856, vor der Rechnung).
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')

F = [1, 2, 3, 4, 7, 8, 15]                       # Faser-Dims 1,3,7; Basis-Dims 2,4,8,15
BETA_SYM = 0.5494056                          # Z1, +-5e-8
GAMMA_L  = 1.8646996                           # +-5e-8
ETA_M    = 0.6175295                           # +-5e-8
TOL      = 5e-8
TARGETS  = {'beta_sym': BETA_SYM, 'gamma_L': GAMMA_L, 'eta': ETA_M}

def generators():
    """Alle Generatorwerte mit Namen. Readouts nur eigene Lesarten des Bestands."""
    out = []
    for a in F:
        out.append((f'1/sqrt({a})', 1.0 / math.sqrt(a), 'beta_sym'))       # Hopf-Wert (H352)
        out.append((f'gamma={a}', float(a), 'gamma_L'))
        out.append((f'eta=ln({a})', math.log(a), 'eta'))
    for a in F:
        for b in F:
            if a <= b: continue
            g = a / b
            out.append((f'beta=sqrt(({a}/{b}-1)/({a}/{b}+1))', math.sqrt((g - 1) / (g + 1)), 'beta_sym'))  # H668
            out.append((f'beta=sin(pi*{b}/(2*{a}))', math.sin(math.pi * b / (2 * a)), 'beta_sym'))            # H352
            out.append((f'beta=({a}-{b})/({a}+{b})', (a - b) / (a + b), 'beta_sym'))
    return out

def main():
    out = []
    def say(s):
        out.append(s); print(s)

    gens = generators()
    say(f'Generatoren: {len(gens)}')

    # K0: bekannte Werte
    say('== K0 bekannte Werte ==')
    hopf = 1.0 / math.sqrt(3.0)
    k0 = {'hopf_1/sqrt3': hopf, 'hopf_absdiff_beta': abs(hopf - BETA_SYM),
          '1/sqrt2': 1.0 / math.sqrt(2.0), '1/sqrt2_absdiff_beta': abs(1.0 / math.sqrt(2.0) - BETA_SYM)}
    say(f"  1/sqrt(3) = {hopf:.10f}, |d| zu beta_sym = {k0['hopf_absdiff_beta']:.7f} (H352: 0,0279448)")
    say(f"  1/sqrt(2) = {k0['1/sqrt2']:.10f}, |d| = {k0['1/sqrt2_absdiff_beta']:.7f}")
    k0_ok = abs(k0['hopf_absdiff_beta'] - 0.0279448) < 1e-6 and k0['hopf_absdiff_beta'] > TOL

    # H672a: Treffer gegen die Ziele mit 5e-8
    say('== H672a Treffer gegen beta_sym/gamma_L/eta, Schranke 5e-8 ==')
    hits = []
    best = []
    for name, v, tkey in gens:
        T = TARGETS[tkey]
        d = abs(v - T)
        best.append((d, name, v, tkey))
        if d <= TOL:
            hits.append({'gen': name, 'value': v, 'target': tkey, 'absdiff': d})
    best.sort()
    for d, name, v, tkey in best[:8]:
        say(f'  naechste: {name} = {v:.12f} vs {tkey} |d|={d:.3e}')
    say(f'  H672a hits = {len(hits)}')
    for h in hits: say(f'    TREFFER: {h}')

    # K1: Zufallskontrolle gegen alle numerischen Register-Werte, gleiche Schranke
    say('== K1 Zufallskontrolle: alle Generatoren x Register-Werte, 5e-8 ==')
    reg = json.load(open(REG, encoding='utf-8'))
    rv = []
    for e in reg['entries']:
        try: rv.append(float(e['prediction'].get('value')))
        except (TypeError, ValueError): pass
    for m in reg['model_state']:
        for v in m.values():
            try: rv.append(float(v))
            except (TypeError, ValueError): pass
    rv = sorted(set(rv))
    say(f'  Register-Werte: {len(rv)}')
    chits = 0
    cexamples = []
    for name, v, _ in gens:
        for x in rv:
            if abs(v - x) <= TOL:
                chits += 1
                if len(cexamples) < 10: cexamples.append({'gen': name, 'value': v, 'register': x})
    # Erwartung: Wertebereich der Generatoren ca. (0, 15); Dichte 2*TOL pro Wert
    span = max(v for _, v, _ in gens)
    expected = len(gens) * len(rv) * (2 * TOL) / span
    say(f'  K1 hits = {chits}, expected ~ {expected:.2e}')
    for c in cexamples: say(f'    z.B. {c}')

    daten = {'K0': k0, 'K0_pass': k0_ok, 'n_generators': len(gens),
             'H672a_hits': hits, 'best': [{'absdiff': d, 'gen': n, 'value': v, 'target': t} for d, n, v, t in best[:20]],
             'K1': {'hits': chits, 'expected': expected, 'n_register': len(rv), 'tol': TOL, 'examples': cexamples},
             'params': {'tol': TOL, 'beta_sym': BETA_SYM, 'gamma_L': GAMMA_L, 'eta': ETA_M, 'F': F}}
    with open(os.path.join(HERE, 'k947_daten.json'), 'w', encoding='utf-8') as f:
        json.dump(daten, f, indent=1, ensure_ascii=False)

    # key=value fuer die Gegenprobe
    say('== key values ==')
    say(f'n_generators = {len(gens)}')
    say(f'hopf_1sqrt3 = {hopf:.17g}')
    say(f'hopf_absdiff_beta = {k0["hopf_absdiff_beta"]:.17g}')
    say(f'H672a_hits = {len(hits)}')
    say(f'best1_absdiff = {best[0][0]:.17g}')
    say(f'best1_gen = {best[0][1]}')
    say(f'best1_value = {best[0][2]:.17g}')
    say(f'K1_hits = {chits}')
    say(f'K1_expected = {expected:.17g}')
    with open(os.path.join(HERE, 'k947_out.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    print(f'PASS={k0_ok}, H672a_hits={len(hits)}, K1={chits}/{expected:.2e}')
    return 0 if k0_ok else 1

if __name__ == '__main__':
    raise SystemExit(main())
