#!/usr/bin/env python3
"""k967b: independent Gegenprobe zu k967 (H692 Restdefekt-Graph).
Andere Traversale: depends_on-Split nur an Komma, Block-Match per Mengenschluessel,
umgekehrte Iterationsreihenfolge, Werte via Rohtext-Regex. Schreibt k967b_out.txt
+ vergleich.json (MMA-Format)."""
import json, os, re
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = Path(HERE).resolve().parents[2]
REG = ROOT / 'qam' / 'recipes' / 'data' / 'register_v5_16_0.json'
TOL = 5e-8
NUM = re.compile(r'[0-9]+(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?')
BETA_TOKENS = ('counting', 'beta_sym', 's2', 'postulate j', 'casimir', 'weight 2', 'area')

lines = []
def say(s):
    lines.append(s); print(s, flush=True)

raw = REG.read_text(encoding='utf-8')
reg = json.loads(raw)
entries = reg.get('entries', [])
deps = reg.get('dependencies', {})
ms = reg.get('model_state', [])

set_items = sum(len(b.get('set', [])) for b in deps.values() if isinstance(b.get('set', []), list))
k0 = (len(entries) == 27 and len(deps) == 15 and len(ms) == 21 and set_items == 44
      and 'beta_sym=0.5494056410' in raw)
say(f'K0_pass = {1 if k0 else 0}')
say(f'n_entries = {len(entries)}')
say(f'n_blocks = {len(deps)}')
say(f'n_model_state = {len(ms)}')
say(f'n_set_items = {set_items}')

# Graph: Blockschluessel als ganze depends_on-Zeichenkette (kein Split noetig)
graph = {}
for e in reversed(entries):   # umgekehrte Reihenfolge
    d = str(e.get('depends_on', ''))
    keys = [p.strip() for p in d.split(',') if p.strip()]
    blocks = [k for k in keys if k in deps] or ([d] if d in deps else [])
    sets = []
    for b in blocks:
        sets.extend(deps[b].get('set', []) or [])
    graph[e['id']] = sorted(set(sets))
noblock = [eid for eid, g in graph.items() if str([e for e in entries if e['id'] == eid][0].get('depends_on', '')) not in deps and not any(k in deps for k in str([e for e in entries if e['id'] == eid][0].get('depends_on', '')).split(','))]
say(f'n_entries_no_block = {len(noblock)}')

all_set = sorted({s for g in graph.values() for s in g})
beta_entries = [eid for eid, g in graph.items() if any(any(t in s.lower() for t in BETA_TOKENS) for s in g)]
load_bearing = sorted({s for s in all_set if any(t in s.lower() for t in BETA_TOKENS)})
nonbeta = [e['id'] for e in entries if e['id'] not in beta_entries]
classes = {}
for m in reversed(ms):
    c = m.get('class', m.get('kind', '?'))
    classes[c] = classes.get(c, 0) + 1
say(f'n_distinct_set = {len(all_set)}')
say(f'n_beta_entries = {len(beta_entries)}')
say(f'n_nonbeta_entries = {len(nonbeta)}')
say(f'n_load_bearing = {len(load_bearing)}')

vals = [float(m.group(0)) for m in NUM.finditer(raw)]
hits_bp = sum(1 for v in vals if abs(v - 0.54940564097452899867) <= TOL)
hits_bs = sum(1 for v in vals if abs(v - 0.5494056410) <= TOL)
say(f'K1_hits_bp = {hits_bp}')
say(f'K1_hits_bs = {hits_bs}')
say(f'set_class_count = {classes.get("set", 0)}')

with open(os.path.join(HERE, 'k967b_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines) + '\n')

names = ['K0_pass', 'n_entries', 'n_blocks', 'n_model_state', 'n_set_items', 'n_distinct_set',
         'n_beta_entries', 'n_nonbeta_entries', 'n_load_bearing', 'n_entries_no_block',
         'K1_hits_bp', 'K1_hits_bs', 'set_class_count']
entries_v = []
for n in names:
    pat = re.escape(n) + r'\s*=\s*([0-9]+)'
    entries_v.append({'name': n,
                      'main': {'path': 'k967_out.txt', 'pattern': pat},
                      'cross': {'path': 'k967b_out.txt', 'pattern': pat},
                      'rel': 1.001e-15, 'abs': 1.001e-18})
with open(os.path.join(HERE, 'vergleich.json'), 'w', encoding='utf-8') as f:
    json.dump(entries_v, f, indent=2, ensure_ascii=False)
print(f'vergleich.json: {len(entries_v)} Patterns')
