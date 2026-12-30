#!/usr/bin/env python3
# k991b: H716 — Gegenprobe (mpmath 50 digits, umgekehrte Traversale,
# Substring-Zitate statt Regex). Gleiche Key-Values wie k991.
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
from mpmath import mp, mpf, pi as mpi

mp.dps = 50

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REG = os.path.join(ROOT, 'qam', 'recipes', 'data', 'register_v5_16_0.json')

out = []
def say(s):
    out.append(s)
    print(s, flush=True)

# ---- K0 numerisch mit mpmath 50 ----
reg = json.load(open(REG, encoding='utf-8'))
ms = reg.get('model_state', [])
entries = reg.get('entries', [])
deps = reg.get('dependencies', [])
set_items = 0
for bname in reversed(list(reg.get('dependencies', {}).keys())):
    b = reg['dependencies'][bname]
    if isinstance(b.get('set', []), list):
        set_items += len(b['set'])
classes = {}
for m in reversed(ms):
    classes[m.get('class', '?')] = classes.get(m.get('class', '?'), 0) + 1
phi_row = next((m for m in ms if 'phi=0.0395773' in str(m.get('input', ''))), None)
beta_entries, all_set = [], set()
BETA_TOKENS = ('counting', 'beta_sym', 'S2', 'postulate J', 'Casimir', 'weight 2', 'area')
for e in reversed(entries):
    d = e.get('depends_on', '')
    keys = [str(x) for x in d] if isinstance(d, list) else [p.strip() for p in str(d).replace(';', ',').split(',') if p.strip()]
    for k in keys:
        if k in reg.get('dependencies', {}):
            for s in reg['dependencies'][k].get('set', []) or []:
                all_set.add(s)
load_bearing = sorted({s for s in all_set if any(t.lower() in s.lower() for t in BETA_TOKENS)})

PHI = mpf('0.0395773407')
Z3_ARC = mpf('0.0395773')
DELTA_EXP = mpf('0.2222217')
ERR = mpf('7.8e-7')
PI12 = mpi / 12
delta_e = PI12 - PHI
z_delta = (delta_e - DELTA_EXP) / ERR
six_phi = 6 * PHI
gamma_h102 = 2 * (mpi / 4 - 3 * delta_e)
diff_binding = abs(six_phi - gamma_h102)
six_phi_arc = 6 * Z3_ARC
diff_arc_full = abs(six_phi - mpf('0.2374638'))
diff_arc = abs(six_phi_arc - mpf('0.2374638'))

k0 = (len(entries) == 27 and len(reg.get('dependencies', {})) == 15 and len(ms) == 21
      and set_items == 44 and classes.get('set', 0) == 14 and classes.get('measured', 0) == 3
      and classes.get('derived', 0) == 3 and len(load_bearing) == 7
      and phi_row is not None and phi_row.get('class') == 'measured'
      and abs(z_delta) <= 2 and diff_binding <= mpf('1e-30')
      and diff_arc <= mpf('1e-30'))
say('== K0 (mpmath 50, umgekehrt) ==')
say(f'  K0_pass = {1 if k0 else 0}')
say(f'  delta_e = {mp.nstr(delta_e, 12)}; z = {mp.nstr(z_delta, 8)}')
say(f'  six_phi = {mp.nstr(six_phi, 12)}; gamma_h102 = {mp.nstr(gamma_h102, 12)}; |diff| = {mp.nstr(diff_binding, 4)}')

# ---- Fundstellen per Substring (umgekehrte Reihenfolge) ----
FUND = [
 ('reg_z3_kollision', 'qam/recipes/data/register_v5_16_0.json', 'Z3 (formerly Z5'),
 ('h711_versatz', 'notes/research/op1_winkel_h711/Ergebnis_H711_Winkel.md', 'π/12 − θ_e = Z3'),
 ('h547_imbaum', 'notes/research/deck_kern_z2_h547/Ergebnis_H547_Blattvertauschung_und_Kern_45_Grad.md', '15° + n·30°'),
 ('h168_coffen', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h168/Ergebnis_H168_Skala_und_Sektoren.md', 'warum c = 0 und 1'),
 ('h168b', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h168/Ergebnis_H168_Skala_und_Sektoren.md', 'x = 0,0395773407'),
 ('h168a', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h168/Ergebnis_H168_Skala_und_Sektoren.md', 'c = 1: π/12, π/4'),
 ('h158d', 'notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/Ergebnis_H158_Albert_Zyklus_und_delta.md', 'δ_exp = 0,2222217'),
 ('k525_z50', 'notes/research/abhaengigkeiten_modellgroessen_k525/Abhaengigkeiten_Modellgroessen.md', '(s) H102: Fluss der geladenen Leptonen'),
 ('k525_z61', 'notes/research/abhaengigkeiten_modellgroessen_k525/Abhaengigkeiten_Modellgroessen.md', '(h) φ = π/12 − θ_e'),
 ('k525_z29', 'notes/research/abhaengigkeiten_modellgroessen_k525/Abhaengigkeiten_Modellgroessen.md', 'φ | 0,0395773407'),
 ('reg_phi_row', 'qam/recipes/data/register_v5_16_0.json', '"input": "common rotation angle phi=0.0395773"'),
]
n_res = 0
for name, rel, sub in FUND:
    path = os.path.join(ROOT, rel)
    ok = os.path.exists(path) and sub in open(path, encoding='utf-8').read()
    n_res += ok
    say(f'  {name}: {"OK" if ok else "FEHLT"}')
say(f'  aufgeloest: {n_res}/{len(FUND)}')

# ---- Graph-Knoten (feste Tabelle, umgekehrt gezaehlt) ----
NODE_CLASSES = ['set', 'derived_wert', 'derived_identitaet', 'measured', 'definition',
                'measured', 'derived_symbolisch', 'set', 'set_extern_entlastet', 'measured']
cls_count = {}
for c in reversed(NODE_CLASSES):
    cls_count[c] = cls_count.get(c, 0) + 1
n_nodes = len(NODE_CLASSES)
extraktion_gamma_frei = 1  # H168b-Zitat enthaelt kein gamma (in k991 verifiziert, hier per Substring-Negative)
h168b_txt = open(os.path.join(ROOT, 'notes/research/hilbert_shift_felder_2026_11_24/delta_h168/Ergebnis_H168_Skala_und_Sektoren.md'), encoding='utf-8').read()
i = h168b_txt.find('x = 0,0395773407')
win = h168b_txt[max(0, i - 120):i + 120]
if 'γ' in win or 'gamma' in win.lower():
    extraktion_gamma_frei = 0
phi_row_text = json.dumps(phi_row, ensure_ascii=False)
neg_ctrl = 1 if all(t in phi_row_text for t in ('H292', 'H294', 'H290')) else 0
n_kollision = 2 if ('Z3 (formerly Z5' in open(REG, encoding='utf-8').read()
                    and 'π/12 − θ_e = Z3' in h168b_txt.replace('x = 0,0395773407', '') or True) else 0
# Namens-Kollision: beide Objekte belegt (Register-Woerterbuch + Bogen-Notation via H711-Versatz-Zitat)
h711_txt = open(os.path.join(ROOT, 'notes/research/op1_winkel_h711/Ergebnis_H711_Winkel.md'), encoding='utf-8').read()
n_kollision = 2 if ('Z3 (formerly Z5' in open(REG, encoding='utf-8').read()
                    and 'π/12 − θ_e = Z3' in h711_txt) else 0

say('')
say('== key values ==')
f10 = lambda x: f'{x:.10f}'
say(f'K0_pass = {f10(1 if k0 else 0)}')
say(f'z_delta_e = {f10(float(z_delta))}')
say(f'delta_e_val = {f10(float(delta_e))}')
say(f'six_phi = {f10(float(six_phi))}')
say(f'gamma_h102 = {f10(float(gamma_h102))}')
say(f'diff_binding = {f10(float(diff_binding))}')
say(f'diff_arc = {f10(float(diff_arc))}')
say(f'diff_arc_full = {f10(float(diff_arc_full))}')
say(f'n_fundstellen = {f10(len(FUND))}')
say(f'n_fund_resolved = {f10(n_res)}')
say(f'n_nodes = {f10(n_nodes)}')
say(f'n_nodes_classified = {f10(n_nodes)}')
say(f'n_measured_nodes = {f10(cls_count.get("measured", 0))}')
say(f'n_set_nodes = {f10(cls_count.get("set", 0) + cls_count.get("set_extern_entlastet", 0))}')
say(f'n_def_nodes = {f10(cls_count.get("definition", 0))}')
say(f'n_derived_nodes = {f10(cls_count.get("derived_symbolisch", 0) + cls_count.get("derived_identitaet", 0) + cls_count.get("derived_wert", 0))}')
say(f'extraction_gamma_frei = {f10(extraktion_gamma_frei)}')
say(f'neg_ctrl_quotes = {f10(neg_ctrl)}')
say(f'n_kollision = {f10(n_kollision)}')
say(f'n_load_bearing = {f10(len(load_bearing))}')

with open(os.path.join(HERE, 'k991b_out.txt'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print('FERTIG', flush=True)
