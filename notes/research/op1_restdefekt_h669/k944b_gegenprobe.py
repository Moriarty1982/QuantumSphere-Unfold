# -*- coding: utf-8 -*-
"""k944b - unabhaengige Gegenprobe zu k944 (H669): eigene JSON-Auswertung.

Reimplementierung ohne Uebernahme von k944-Funktionen: zaehlt entries/deps/
model_state, Klassifikation per eigener Regex, beta-Diffs aus k943_daten.json.
Ausgabe k944b_out.txt. Aufruf: python3 k944b_gegenprobe.py > k944b_out.txt
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
reg = json.load(open(ROOT / 'qam/recipes/data/register_v5_16_0.json', encoding='utf-8'))
k943 = json.load(open(ROOT / 'notes/research/op1_zaehlregeln_h666_h668/k943_daten.json', encoding='utf-8'))

entries = reg['entries']
deps = reg['dependencies']
ms = reg['model_state']
print("n_entries =", len(entries))
print("n_dependencies =", len(deps))
print("n_model_state =", len(ms))

dangling = [e['id'] for e in entries if e.get('depends_on') not in deps]
print("n_dangling =", len(dangling))

beta_chain = [m for m in ms if 'computed from the postulate' in m['kind']]
set_items = [m for m in ms if m['class'] == 'set' and 'computed from the postulate' not in m['kind']]
measured = [m for m in ms if m['class'] == 'measured']
other = [m for m in ms if m['class'] not in ('set', 'measured')]
print("n_beta_chain =", len(beta_chain))
print("n_set_standalone =", len(set_items))
print("n_measured =", len(measured))
print("n_derived_other =", len(other))
print("n_set_wo_source =", sum(1 for m in set_items if not m.get('source')))

m_beta = beta_chain[0]['input']
beta_reg = float(re.search(r'beta_sym=([0-9.]+)', m_beta).group(1))
beta_pair = float(k943['beta_pair'])
print("beta_register = %.13f" % beta_reg)
print("beta_pair_H668 = %.20f" % beta_pair)
print("diff_register_pair = %.6e" % abs(beta_reg - beta_pair))
print("diff_Z1_pair = %.6e" % abs(0.5494056 - beta_pair))

frames = sorted({v['frame'] for v in deps.values()})
print("frames =", frames)
print("set_total_in_deps =", sum(len(v['set']) for v in deps.values()))
