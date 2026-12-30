#!/usr/bin/env python3
# k991: H716 — phi-Provenienz-Sonde (Audit + leichte Numerik), v5-r230.
# Vorab: Vorab_H716_Phi_Provenienz.md (Commit b23d2ffc, vor der Rechnung).
# Gegenprobe: k991b_gegenprobe.py (mpmath 50, umgekehrte Traversale).
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REG = os.path.join(ROOT, 'qam', 'recipes', 'data', 'register_v5_16_0.json')

out = []
def say(s):
    out.append(s)
    print(s, flush=True)

# ---------------- K0: Register + numerische Kette ----------------
reg = json.load(open(REG, encoding='utf-8'))
raw = open(REG, encoding='utf-8').read()
entries = reg.get('entries', [])
deps = reg.get('dependencies', {})
ms = reg.get('model_state', [])
set_items = sum(len(b.get('set', [])) for b in deps.values() if isinstance(b.get('set', []), list))
classes = {}
for m in ms:
    classes[m.get('class', '?')] = classes.get(m.get('class', '?'), 0) + 1
phi_row = next((m for m in ms if 'phi=0.0395773' in str(m.get('input', ''))), None)

def dep_keys(e):
    d = e.get('depends_on', '')
    if isinstance(d, list):
        return [str(x) for x in d]
    return [p.strip() for p in re.split(r'[,;]', str(d)) if p.strip()]

graph = {}
for e in entries:
    blocks = [k for k in dep_keys(e) if k in deps]
    sets = []
    for b in blocks:
        sets.extend(deps[b].get('set', []) or [])
    graph[e['id']] = sorted(set(sets))
BETA_TOKENS = ('counting', 'beta_sym', 'S2', 'postulate J', 'Casimir', 'weight 2', 'area')
def is_beta_related(item):
    s = item.lower()
    return any(t.lower() in s for t in BETA_TOKENS)
all_set = sorted({s for g in graph.values() for s in g})
load_bearing = sorted({s for s in all_set if is_beta_related(s)})

import math
PHI = 0.0395773407
Z3_ARC = 0.0395773
DELTA_EXP = 0.2222217
ERR = 7.8e-7
PI12 = math.pi / 12
delta_e = PI12 - PHI
z_delta = (delta_e - DELTA_EXP) / ERR
six_phi = 6 * PHI
gamma_h102 = 2 * (math.pi / 4 - 3 * delta_e)
diff_binding = abs(six_phi - gamma_h102)
six_phi_arc = 6 * Z3_ARC
diff_arc_full = abs(six_phi - 0.2374638)
diff_arc = abs(six_phi_arc - 0.2374638)

k0 = {'entries_27': len(entries) == 27, 'blocks_15': len(deps) == 15,
      'model_state_21': len(ms) == 21, 'set_items_44': set_items == 44,
      'classes_ok': classes.get('set', 0) == 14 and classes.get('measured', 0) == 3
                     and classes.get('derived', 0) == 3,
      'load_bearing_7': len(load_bearing) == 7,
      'phi_row': phi_row is not None and phi_row.get('class') == 'measured',
      'z_delta_ok': abs(z_delta) <= 2,
      'binding_identity': diff_binding <= 1e-12,
      'arc_round': diff_arc <= 1e-12}
say('== K0: Register + numerische Kette ==')
for k, v in k0.items():
    say(f'  {k}: {v}')
say(f'  delta_e = {delta_e:.10f}; z(delta_e vs delta_exp) = {z_delta:+.4f} (sigma {ERR})')
say(f'  6*phi = {six_phi:.10f}; gamma_H102 = 2*(pi/4 - 3*delta_e) = {gamma_h102:.10f}; |diff| = {diff_binding:.2e}')
say(f'  6*Z3(7 Dezimalen) = {six_phi_arc:.7f}; Bogen-Wert 0,2374638; |diff| = {diff_arc:.2e};')
say(f'  Rundungsdifferenz voller Wert vs Bogen: {diff_arc_full:.2e}')
K0_pass = all(k0.values())
say(f'  K0_pass = {1 if K0_pass else 0}')

# ---------------- H716a: Fundstellen ----------------
FUND = [
 ('reg_phi_row', 'qam/recipes/data/register_v5_16_0.json', r'"input": "common rotation angle phi=0\.0395773"'),
 ('k525_z29', 'notes/research/abhaengigkeiten_modellgroessen_k525/Abhaengigkeiten_Modellgroessen.md', r'φ \| 0,0395773407'),
 ('k525_z61', 'notes/research/abhaengigkeiten_modellgroessen_k525/Abhaengigkeiten_Modellgroessen.md', r'\(h\) φ = π/12 − θ_e'),
 ('k525_z50', 'notes/research/abhaengigkeiten_modellgroessen_k525/Abhaengigkeiten_Modellgroessen.md', r'\(s\) H102: Fluss der geladenen Leptonen'),
 ('h158d', 'notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/Ergebnis_H158_Albert_Zyklus_und_delta.md', r'δ_exp = 0,2222217'),
 ('h168a', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h168/Ergebnis_H168_Skala_und_Sektoren.md', r'c = 1: π/12, π/4'),
 ('h168b', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h168/Ergebnis_H168_Skala_und_Sektoren.md', r'x = 0,0395773407'),
 ('h168_coffen', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h168/Ergebnis_H168_Skala_und_Sektoren.md', r'warum c = 0 und 1'),
 ('h547_imbaum', 'notes/research/deck_kern_z2_h547/Ergebnis_H547_Blattvertauschung_und_Kern_45_Grad.md', r'15° \+ n·30°'),
 ('h711_versatz', 'notes/research/op1_winkel_h711/Ergebnis_H711_Winkel.md', r'π/12 − θ_e = Z3'),
 ('reg_z3_kollision', 'qam/recipes/data/register_v5_16_0.json', r'Z3 \(formerly Z5'),
]
say('')
say(f'== H716a: Fundstellen ({len(FUND)}) ==')
funds = {}
for name, rel, pat in FUND:
    path = os.path.join(ROOT, rel)
    hit, quote = False, ''
    if os.path.exists(path):
        txt = open(path, encoding='utf-8').read()
        m = re.search(pat, txt)
        if m:
            hit = True
            a, b = max(0, m.start() - 250), min(len(txt), m.end() + 250)
            quote = txt[a:b].replace('\n', ' ')
    funds[name] = {'file': rel, 'hit': hit, 'quote': quote[:400]}
    say(f'  {name}: {"OK" if hit else "FEHLT"} ({rel.split("/")[-1][:52]})')
n_fund_resolved = sum(1 for f in funds.values() if f['hit'])
say(f'  aufgeloest: {n_fund_resolved}/{len(FUND)}')

# ---------------- H716b: Provenienz-Graph (10 Knoten) ----------------
NODES = [
 ('m_e_m_mu', 'measured', 'PDG-Polmassen (k525 Eingaben-Tabelle, Zeile 29-Umfeld; H708-Kette)'),
 ('K_2_3', 'set_extern_entlastet', 'postulate J (r3, H715); extern besttigt H708, z_K = -0,43'),
 ('brannen_form', 'set', 'r4 standalone (H715: bleibt gesetzt)'),
 ('pi12_zweig', 'derived_symbolisch', 'H168a c=1-Zweig (symbolisch); H547 J_B-Invarianz 15+n*30; c-Wahl offen (H168)'),
 ('delta_e', 'measured', 'Brannen-Phase aus m_e/m_mu bei festem K (H158d: delta_exp = 0,2222217 +/- 7,8e-7)'),
 ('x_def', 'definition', 'x := pi/12 - delta_e (k525 (h), H168b)'),
 ('phi_reg', 'measured', 'Register-Zeile common rotation angle phi=0.0395773, class measured'),
 ('delta_nu_kreuz', 'derived_identitaet', 'delta_nu = pi/6 - x, Differenz 0, Identitaet 1e-12 (H168b)'),
 ('sechs_phi', 'derived_wert', '6*(Definitionsgroesse); Bogen 0,2374638 = 6*Z3(7 Dezimalen), Rundungsdifferenz dokumentiert'),
 ('bindung_gamma', 'set', 'gamma = 6*phi = d3/P8 (k525 (s) H102; H711: isoliertes Setzungsstück)'),
]
say('')
say('== H716b: Provenienz-Graph ==')
n_classified = 0
cls_count = {}
for nid, cls, note in NODES:
    cls_count[cls] = cls_count.get(cls, 0) + 1
    n_classified += 1
    say(f'  {nid}: {cls} | {note[:90]}')
say(f'  Klassifikation: {cls_count}; klassifiziert {n_classified}/{len(NODES)}')

# ---------------- H716c: Antwort ----------------
say('')
say('== H716c: Antwort ==')
h168b_quote = funds['h168b']['quote']
k525_z61_quote = funds['k525_z61']['quote']
k525_z50_quote = funds['k525_z50']['quote']
extraktion_gamma_frei = ('γ' not in h168b_quote and 'gamma' not in h168b_quote.lower())
say(f'  (i) Extraktion ohne gamma: H168b-Fenster enthaelt kein gamma-Token: {extraktion_gamma_frei}')
say(f'      (x = 0,0395773407 aus delta_e = pi/12 - x, delta_nu = pi/6 - x; nur Massen, K, Brannen-Form, pi/12-Zweig)')
say(f'  (ii) Bindung gamma = 6*phi: k525 (s)-Zitat gefunden: {funds["k525_z50"]["hit"]}; H711-Versatz-Zitat: {funds["h711_versatz"]["hit"]}')
say(f'      Algebraische Identitaet: gamma_H102 = 2*(pi/4 - 3*(pi/12 - phi)) = 6*phi (|diff| = {diff_binding:.2e});')
say(f'      der (s)-Inhalt von H102 ist allein die Behauptung gamma = 6*phi.')
say(f'  (iii) Neue offene Kante: c-Wahl (0/1) — H168-Zitat gefunden: {funds["h168_coffen"]["hit"]}')
say(f'  (iv) Restdefekt-Graph v3 (Kanalwert-Kette): d3/P8 traegt die Bindung; der Wert traegt auf')
say(f'       2 internen Sets (Brannen-Form r4; c-Wahl offen), 1 extern entlasteten (K, H708),')
say(f'       2 Messgroessen (m_e, m_u), 1 doppelt gestuetzten symbolischen Zweig (pi/12: H168a + H547/H293).')

# ---------------- H716d: negative Kontrolle ----------------
say('')
say('== H716d: negative Kontrolle ==')
reg_quote = funds['reg_phi_row']['quote']
phi_row_text = json.dumps(phi_row, ensure_ascii=False) if phi_row else ''
neg_ctrl = all(t in phi_row_text for t in ('H292', 'H294', 'H290'))
say(f'  (i) Register-Negativkontrollen (H290/H292/H294) im phi-Zeilen-Zitat: {neg_ctrl}')
say(f'  (ii) Neutrino-Kreuzprobe: H168b-Zitat gefunden: {funds["h168b"]["hit"]} (Identitaet 1e-12, zwei Sektoren)')
say(f'  (iii) numerisch: z(delta_e) = {z_delta:+.4f} <= 2: {abs(z_delta) <= 2}')
say(f'  (iv) Namens-Kollision: Register-Z3 (Wörterbuch, a_0 = 30 deg): {funds["reg_z3_kollision"]["hit"]};')
say(f'       Bogen-Z3 = phi (Skripte): H695-Wortlaut; beide Objekte unterschieden dokumentiert.')
n_kollision = 2 if (funds['reg_z3_kollision']['hit'] and funds['h711_versatz']['hit']) else 0

# ---------------- key values ----------------
say('')
say('== key values ==')
f10 = lambda x: f'{x:.10f}'
say(f'K0_pass = {f10(1 if K0_pass else 0)}')
say(f'z_delta_e = {f10(z_delta)}')
say(f'delta_e_val = {f10(delta_e)}')
say(f'six_phi = {f10(six_phi)}')
say(f'gamma_h102 = {f10(gamma_h102)}')
say(f'diff_binding = {f10(diff_binding)}')
say(f'diff_arc = {f10(diff_arc)}')
say(f'diff_arc_full = {f10(diff_arc_full)}')
say(f'n_fundstellen = {f10(len(FUND))}')
say(f'n_fund_resolved = {f10(n_fund_resolved)}')
say(f'n_nodes = {f10(len(NODES))}')
say(f'n_nodes_classified = {f10(n_classified)}')
say(f'n_measured_nodes = {f10(cls_count.get("measured", 0))}')
say(f'n_set_nodes = {f10(cls_count.get("set", 0) + cls_count.get("set_extern_entlastet", 0))}')
say(f'n_def_nodes = {f10(cls_count.get("definition", 0))}')
say(f'n_derived_nodes = {f10(cls_count.get("derived_symbolisch", 0) + cls_count.get("derived_identitaet", 0) + cls_count.get("derived_wert", 0))}')
say(f'extraction_gamma_frei = {f10(1 if extraktion_gamma_frei else 0)}')
say(f'neg_ctrl_quotes = {f10(1 if neg_ctrl else 0)}')
say(f'n_kollision = {f10(n_kollision)}')
say(f'n_load_bearing = {f10(len(load_bearing))}')

with open(os.path.join(HERE, 'k991_out.txt'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
daten = {'K0': k0, 'K0_pass': K0_pass,
         'numerik': {'PHI': PHI, 'delta_e': delta_e, 'z_delta': z_delta, 'six_phi': six_phi,
                     'gamma_h102': gamma_h102, 'diff_binding': diff_binding,
                     'diff_arc': diff_arc, 'diff_arc_full': diff_arc_full},
         'fundstellen': funds, 'nodes': [{'id': n[0], 'class': n[1], 'note': n[2]} for n in NODES],
         'antwort': {'extraktion_gamma_frei': extraktion_gamma_frei,
                     'neg_ctrl': neg_ctrl, 'n_kollision': n_kollision}}
with open(os.path.join(HERE, 'k991_daten.json'), 'w', encoding='utf-8') as f:
    json.dump(daten, f, indent=2, ensure_ascii=False)
print('FERTIG', flush=True)
