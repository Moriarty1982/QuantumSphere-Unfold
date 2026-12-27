#!/usr/bin/env python3
# k947b: unabhaengige Gegenprobe zu k947 (H672).
# Wolfram Engine in dieser Umgebung nicht aktiviert; eigene Implementierung
# mit math, andere Code-Struktur (rekursive Paar-Schleife, andere Ordnung).
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
F = (15, 8, 7, 4, 3, 2, 1)   # andere Reihenfolge als Hauptlauf
BETA, GL, ETA = 0.5494056, 1.8646996, 0.6175295
TOL = 5e-8

def gen_list():
    g = []
    for a in F:
        g.append(1 / math.sqrt(a))
        g.append(float(a))
        g.append(math.log(a))
    for i, a in enumerate(F):
        for b in F[i + 1:]:
            if a <= b: continue
            r = a / b
            g.append(math.sqrt((r - 1) / (r + 1)))
            g.append(math.sin(math.pi * b / (2 * a)))
            g.append((a - b) / (a + b))
    return g

def main():
    vals = {}
    gens = gen_list()
    vals['n_generators'] = len(gens)
    vals['hopf_1sqrt3'] = 1 / math.sqrt(3)
    vals['hopf_absdiff_beta'] = abs(1 / math.sqrt(3) - BETA)
    targets = (BETA, GL, ETA)
    hits = sum(1 for v in gens for T in targets if abs(v - T) <= TOL)
    vals['H672a_hits'] = hits
    best = min((abs(v - BETA), v) for v in gens)
    vals['best1_absdiff'] = best[0]
    vals['best1_value'] = best[1]
    # bestes Paar rekonstruieren
    bestpair = None
    for i, a in enumerate(F):
        for b in F[i + 1:]:
            if a <= b: continue
            r = a / b
            v = math.sqrt((r - 1) / (r + 1))
            if abs(v - BETA) == best[0]:
                bestpair = f'beta=sqrt(({a}/{b}-1)/({a}/{b}+1))'
    vals['best1_gen'] = bestpair or ''
    # K1
    reg = json.load(open(os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data',
                                       'register_v5_16_0.json'), encoding='utf-8'))
    rv = set()
    for e in reg['entries']:
        try: rv.add(float(e['prediction'].get('value')))
        except (TypeError, ValueError): pass
    for m in reg['model_state']:
        for v in m.values():
            try: rv.add(float(v))
            except (TypeError, ValueError): pass
    rv = sorted(rv)
    chits = sum(1 for v in gens for x in rv if abs(v - x) <= TOL)
    span = max(gens)
    vals['K1_hits'] = chits
    vals['K1_expected'] = len(gens) * len(rv) * 2 * TOL / span
    vals['K1_n_register'] = len(rv)

    for k, v in vals.items(): print(f'{k} = {v!r}')
    with open(os.path.join(HERE, 'k947b_out.txt'), 'w', encoding='utf-8') as f:
        for k, v in vals.items(): f.write(f'{k} = {v!r}\n')

    def spec(name, key, rel, abstol=0.0):
        return {'name': name,
                'main': {'path': 'k947_out.txt', 'pattern': rf'(?m)^{key} = ([0-9.eE+-]+)'},
                'cross': {'path': 'k947b_out.txt', 'pattern': rf'(?m)^{key} = ([0-9.eE+-]+)'},
                'rel': str(rel), 'abs': str(abstol)}
    vergleich = [
        spec('n_generators', 'n_generators', '0', 0),
        spec('hopf_1sqrt3', 'hopf_1sqrt3', '1e-15'),
        spec('hopf_absdiff_beta', 'hopf_absdiff_beta', '1e-12'),
        spec('H672a_hits', 'H672a_hits', '0', 0),
        spec('best1_absdiff', 'best1_absdiff', '1e-12'),
        spec('best1_value', 'best1_value', '1e-12'),
        spec('K1_hits', 'K1_hits', '0', 0),
        spec('K1_expected', 'K1_expected', '1e-9'),
    ]
    with open(os.path.join(HERE, 'vergleich.json'), 'w', encoding='utf-8') as f:
        json.dump(vergleich, f, indent=1, ensure_ascii=False)
    print('vergleich.json geschrieben:', len(vergleich), 'Vergleiche')

if __name__ == '__main__':
    main()
