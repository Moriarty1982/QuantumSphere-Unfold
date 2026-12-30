#!/usr/bin/env python3
# k992b: H717 — Gegenprobe (mpmath 50, umgekehrte Traversale, Substring-Zitate).
# Gleiche Key-Values wie k992.
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
from mpmath import mp, mpf, pi as mpi, atan as matan, tan as mtan, cos as mcos, sin as msin

mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REG = os.path.join(ROOT, 'qam', 'recipes', 'data', 'register_v5_16_0.json')

out = []
def say(s):
    out.append(s)
    print(s, flush=True)

# ---- K0 (umgekehrte Traversale) ----
reg = json.load(open(REG, encoding='utf-8'))
ms = reg.get('model_state', [])
entries = reg.get('entries', [])
deps = reg.get('dependencies', {})
set_items = 0
for bname in reversed(list(deps.keys())):
    b = deps[bname]
    if isinstance(b.get('set', []), list):
        set_items += len(b['set'])
classes = {}
for m in reversed(ms):
    classes[m.get('class', '?')] = classes.get(m.get('class', '?'), 0) + 1
all_set = set()
for e in reversed(entries):
    d = e.get('depends_on', '')
    keys = [str(x) for x in d] if isinstance(d, list) else [p.strip() for p in str(d).replace(';', ',').split(',') if p.strip()]
    for k in keys:
        if k in deps:
            for s in deps[k].get('set', []) or []:
                all_set.add(s)
BETA_TOKENS = ('counting', 'beta_sym', 'S2', 'postulate J', 'Casimir', 'weight 2', 'area')
load_bearing = sorted({s for s in all_set if any(t.lower() in s.lower() for t in BETA_TOKENS)})

PHI = mpf('0.0395773407')
RHO_STAR = mpf('0.0793204104')
chi = matan(1)
tan_2phi = mtan(2 * PHI)
diff_rho = abs(tan_2phi - RHO_STAR)
def lhs(c, d):
    return -mcos(2 * (d - matan(c)))
def rhs(c, d):
    return ((c * c - 1) * mcos(2 * d) - 2 * c * msin(2 * d)) / (1 + c * c)
diff_ident = max(abs(lhs(c, d) - rhs(c, d)) for c, d in
                 [(mpf('1'), mpf('0.7')), (mpf('-1'), mpf('1.1')), (mpf('0'), mpf('0.9')),
                  (mpf('0.5'), mpf('0.3')), (mpf('2'), mpf('0.45'))])
parity_cos_c1 = abs((1 - 1) / 2)
parity_sin_c0 = abs(-2 * 0 / 1)
mixed_cos_c05 = abs((mpf('0.25') - 1) / mpf('1.25'))
mixed_sin_c05 = abs(-2 * mpf('0.5') / mpf('1.25'))
delta_e_back = mpi / 12 - mpf('0.5') * matan(RHO_STAR)
diff_back = abs(delta_e_back - (mpi / 12 - PHI))

k0 = (len(entries) == 27 and len(deps) == 15 and len(ms) == 21 and set_items == 44
      and classes.get('set', 0) == 14 and classes.get('measured', 0) == 3
      and classes.get('derived', 0) == 3 and len(load_bearing) == 7
      and abs(chi - mpi / 4) <= mpf('1e-40') and diff_rho <= mpf('1e-7')
      and diff_ident <= mpf('1e-30') and parity_cos_c1 <= mpf('1e-40')
      and parity_sin_c0 <= mpf('1e-40') and mixed_cos_c05 > 0 and mixed_sin_c05 > 0
      and diff_back <= mpf('1e-9'))
say(f'== K0 (mpmath 50, umgekehrt) == K0_pass = {1 if k0 else 0}')
say(f'  tan(2 phi) = {mp.nstr(tan_2phi, 12)}, |diff zu rho*| = {mp.nstr(diff_rho, 4)}')

# ---- Fundstellen per Substring (umgekehrt) ----
FUND = [
 ('wiki_h170', 'wiki/Offene-Probleme.md', 'Test H170'),
 ('wiki_h169', 'wiki/Offene-Probleme.md', 'Test H169'),
 ('k278_r42', 'notes/research/hilbert_shift_felder_2026_11_24/rueckwaerts/k278/README.md', 'Prüfen, ob r42 die Ladungsmischung a festlegt'),
 ('h170_beinahe', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h170/Ergebnis_H170_c_mal_minus_i_Minkowski.md', 'Imaginärteil'),
 ('h170_isteil', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h170/Ergebnis_H170_c_mal_minus_i_Minkowski.md', 'Imaginärteil'),
 ('h169e_vorzeichen', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h169/Ergebnis_H169_Projektor_und_Ladungsmischung.md', 'nicht festgelegt'),
 ('h169d_parity', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h169/Ergebnis_H169_Projektor_und_Ladungsmischung.md', 'feste Parität'),
 ('h169a_projektor', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h169/Ergebnis_H169_Projektor_und_Ladungsmischung.md', 'erzwingt c = 1 nicht'),
 ('h168_h99', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h168/Ergebnis_H168_Skala_und_Sektoren.md', 'Alles steht unter H99'),
 ('h168_coffen', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h168/Ergebnis_H168_Skala_und_Sektoren.md', 'warum c = 0 und 1'),
 ('h168a_zweige', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h168/Ergebnis_H168_Skala_und_Sektoren.md', 'c = 1: π/12, π/4'),
 ('h167d1_kandidaten', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h167/Ergebnis_H167_Skala_Setzung_Dipol.md', '42 Kandidaten'),
 ('h167c_rho', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h167/Ergebnis_H167_Skala_Setzung_Dipol.md', '0,0793204104'),
 ('h167b_ordnung6', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h167/Ergebnis_H167_Skala_Setzung_Dipol.md', 'Ordnung 6'),
 ('h167a_oktant', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h167/Ergebnis_H167_Skala_Setzung_Dipol.md', 'allein den Oktant'),
 ('h166_dipol', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h166/Ergebnis_H166_Phase_der_Nebendiagonale.md', 'Dipol'),
]
n_res = 0
for name, rel, sub in FUND:
    path = os.path.join(ROOT, rel)
    ok = os.path.exists(path) and sub in open(path, encoding='utf-8').read()
    n_res += ok
    say(f'  {name}: {"OK" if ok else "FEHLT"}')
say(f'  aufgeloest: {n_res}/{len(FUND)}')

# ---- Kette (feste Tabelle, umgekehrt gezaehlt) ----
NODE_CLASSES = ['set', 'identitaet', 'gemessen', 'offen', 'hergeleitet', 'hergeleitet', 'offen',
                'hergeleitet', 'hergeleitet', 'hergeleitet', 'widerlegt']
cls_count = {}
for c in reversed(NODE_CLASSES):
    cls_count[c] = cls_count.get(c, 0) + 1
h169_volltext = open(os.path.join(ROOT, 'notes/research/hilbert_shift_felder_2026_11_24/delta_h169/Ergebnis_H169_Projektor_und_Ladungsmischung.md'), encoding='utf-8').read()
widerlegt_zitat = 1 if 'erzwingt c = 1 nicht' in h169_volltext and 'zurückgenommen' in h169_volltext else 0
n_neg = 3 if all(s in open(os.path.join(ROOT, p), encoding='utf-8').read() for s, p in
                [('42 Kandidaten', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h167/Ergebnis_H167_Skala_Setzung_Dipol.md'),
                 ('nicht festgelegt', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h169/Ergebnis_H169_Projektor_und_Ladungsmischung.md'),
                 ('Imaginärteil', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h170/Ergebnis_H170_c_mal_minus_i_Minkowski.md')]) else 0

say('')
say('== key values ==')
f10 = lambda x: f'{x:.10f}'
say(f'K0_pass = {f10(1 if k0 else 0)}')
say(f'chi_val = {f10(float(chi))}')
say(f'tan_2phi = {f10(float(tan_2phi))}')
say(f'diff_rho = {f10(float(diff_rho))}')
say(f'diff_ident = {f10(float(diff_ident))}')
say(f'parity_cos_c1 = {f10(float(parity_cos_c1))}')
say(f'parity_sin_c0 = {f10(float(parity_sin_c0))}')
say(f'mixed_cos_c05 = {f10(float(mixed_cos_c05))}')
say(f'mixed_sin_c05 = {f10(float(mixed_sin_c05))}')
say(f'delta_e_back = {f10(float(delta_e_back))}')
say(f'diff_back = {f10(float(diff_back))}')
say(f'n_fundstellen = {f10(len(FUND))}')
say(f'n_fund_resolved = {f10(n_res)}')
say(f'n_nodes = {f10(len(NODE_CLASSES))}')
say(f'n_widerlegt = {f10(cls_count.get("widerlegt", 0))}')
say(f'n_hergeleitet = {f10(cls_count.get("hergeleitet", 0))}')
say(f'n_offen = {f10(cls_count.get("offen", 0))}')
say(f'n_gemessen = {f10(cls_count.get("gemessen", 0))}')
say(f'n_identitaet = {f10(cls_count.get("identitaet", 0))}')
say(f'n_set = {f10(cls_count.get("set", 0))}')
say(f'widerlegt_zitat = {f10(widerlegt_zitat)}')
say(f'n_neg_kontrollen = {f10(n_neg)}')
say(f'n_load_bearing = {f10(len(load_bearing))}')

with open(os.path.join(HERE, 'k992b_out.txt'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print('FERTIG', flush=True)
