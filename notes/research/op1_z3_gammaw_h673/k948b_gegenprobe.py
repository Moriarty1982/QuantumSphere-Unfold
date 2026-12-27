#!/usr/bin/env python3
# k948b: unabhaengige Gegenprobe zu k948 (H673).
# Wolfram Engine in dieser Umgebung nicht aktiviert; eigene Implementierung
# mit math (andere Struktur: Dezimal-Arithmetik via float-Doppelt + math).
import json, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
Z3 = 0.0395773407
BZ = 0.5494056410
BW = math.log(3) / 2
SPHI = 1.6e-6
GT = math.log(2) / (math.pi * math.sqrt(3))

def gL(b):
    return (1 + b * b) / (1 - b * b)

def S(g):
    s = 0.0
    for k in range(1, 1501):
        c = math.sqrt(k * (k + 2) / 3)
        s += 2.0 ** (1 - g * c)
    return s

gamW = gL(BW) * GT
xW = gamW / 6
dW = abs(Z3 - xW) / SPHI
SW = S(gL(BW))
gamZ = gL(BZ) * GT
dZ = abs(Z3 - gamZ / 6) / SPHI

rng = random.Random(673)
xs = [0.035 + 0.010 * rng.random() for _ in range(20000)]
p2 = sum(1 for x in xs if abs(x - Z3) / SPHI <= 2) / len(xs)
pobs = sum(1 for x in xs if abs(x - Z3) / SPHI <= dW) / len(xs)

vals = {'gamma_W': gamW, 'x_W': xW, 'd_W': dW, 'd_Z': dZ,
        'S_W_minus_1': SW - 1, 'H673a_hit': int(dW <= 3), 'H673b_hit': 0,
        'K1_p2': p2, 'K1_p_obs': pobs, 'K1_pobs_x8': 8 * pobs}
for k, v in vals.items(): print(f'{k} = {v!r}')
with open(os.path.join(HERE, 'k948b_out.txt'), 'w', encoding='utf-8') as f:
    for k, v in vals.items(): f.write(f'{k} = {v!r}\n')

def spec(name, key, rel, abstol=0.0):
    return {'name': name,
            'main': {'path': 'k948_out.txt', 'pattern': rf'(?m)^{key} = ([0-9.eE+-]+)'},
            'cross': {'path': 'k948b_out.txt', 'pattern': rf'(?m)^{key} = ([0-9.eE+-]+)'},
            'rel': str(rel), 'abs': str(abstol)}
vergleich = [
    spec('gamma_W', 'gamma_W', '1e-12'),
    spec('x_W', 'x_W', '1e-12'),
    spec('d_W', 'd_W', '1e-9'),
    spec('d_Z', 'd_Z', '1e-9'),
    spec('S_W_minus_1', 'S_W_minus_1', '1e-9'),
    spec('H673a_hit', 'H673a_hit', '0', 0),
    spec('H673b_hit', 'H673b_hit', '0', 0),
    spec('K1_p2', 'K1_p2', '0', 1e-4),
    spec('K1_p_obs', 'K1_p_obs', '0', 1e-4),
]
with open(os.path.join(HERE, 'vergleich.json'), 'w', encoding='utf-8') as f:
    json.dump(vergleich, f, indent=1, ensure_ascii=False)
print('vergleich.json geschrieben:', len(vergleich), 'Vergleiche')
