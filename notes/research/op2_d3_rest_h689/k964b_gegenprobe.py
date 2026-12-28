#!/usr/bin/env python3
"""k964b: independent Gegenprobe zu k964 (H689 OP2/D3-Rest-Scan).
Anderer Pfad: Rohtext-Regex ueber das Register (keine JSON-Walk), Targets/Shifts
in umgekehrter Reihenfolge, reine Floats ueber JSON-Walk. Schreibt k964b_out.txt
+ vergleich.json (MMA-Format)."""
import json, os, re
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = Path(HERE).resolve().parents[2]
REG = ROOT / 'qam' / 'recipes' / 'data' / 'register_v5_16_0.json'
LAYERS = ROOT / 'sources' / 'research' / 'parts' / 'v5-research-layers.tex'

BETA_SYM = 0.5494056410
BETA_PAIR_VOLL = 0.54940564097452899867
TOL = 5e-8
NUM = re.compile(r'[0-9]+(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?')

lines = []
def say(s):
    lines.append(s); print(s, flush=True)

raw = REG.read_text(encoding='utf-8')
layers = LAYERS.read_text(encoding='utf-8', errors='replace')
reg = json.loads(raw)

# K0
pure = []
def walk(o):
    if isinstance(o, dict):
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
    elif isinstance(o, bool):
        return
    elif isinstance(o, (int, float)):
        pure.append(float(o))
    elif isinstance(o, str):
        try: pure.append(float(o))
        except ValueError: pass
walk(reg)
allnums = [float(m.group(0)) for m in NUM.finditer(raw)]
k0 = ('0.5494056410' in raw or '0.54940564' in raw) and ('sec:v5-r184-op1-restdefekt' in layers) and len(pure) >= 83
say(f'K0_pass = {1 if k0 else 0}')
say(f'n_register_values = {len(allnums)}')
say(f'n_pure_floats = {len(pure)}')

# H689a: umgekehrte Reihenfolge
targets = [('beta_pair_voll', BETA_PAIR_VOLL), ('beta_sym_voll', BETA_SYM)]
results = {}
for tname, target in targets:
    for shift in (-0.5, 0.5, 0.0):
        hits = 0; dmin = 1e300
        for v in allnums:
            d = abs((v + shift) - target)
            if d < dmin: dmin = d
            if d <= TOL: hits += 1
        results[f'{tname}_shift{shift:+.1f}'] = (hits, dmin)
total_hits = sum(h for h, _ in results.values())
say(f'total_hits = {total_hits}')
for k, (h, d) in results.items():
    tag = k.replace('.', '_').replace('+', 'p').replace('-', 'm')
    say(f'hits_{tag} = {h}')
    say(f'min_d_{tag} = {d!r}')

# H689b: Inventur
ms = reg.get('model_state', [])
classes = {}
for item in ms:
    cls = item.get('class', item.get('kind', '?'))
    classes[cls] = classes.get(cls, 0) + 1
set_items = sum(len(b.get('set', [])) for b in reg.get('dependencies', {}).values() if isinstance(b.get('set', []), list))
say(f'model_state_len = {len(ms)}')
say(f'set_items = {set_items}')
say(f'set_class_count = {classes.get("set", 0)}')

with open(os.path.join(HERE, 'k964b_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines) + '\n')

# vergleich.json (MMA-Format)
names = ['K0_pass', 'n_pure_floats', 'total_hits',
         'model_state_len', 'set_items', 'set_class_count'] + \
        [f'{t}_{k}' for t in ('hits', 'min_d') for k in
         (f'{tn}_shift{s:+.1f}'.replace('.', '_').replace('+', 'p').replace('-', 'm')
          for tn, _ in targets for s in (-0.5, 0.5, 0.0))]
entries = []
for n in names:
    pat = re.escape(n) + r'\s*=\s*([0-9.eE+-]+)'
    entries.append({'name': n,
                    'main': {'path': 'k964_out.txt', 'pattern': pat},
                    'cross': {'path': 'k964b_out.txt', 'pattern': pat},
                    'rel': 1.001e-12, 'abs': 1.001e-18})
with open(os.path.join(HERE, 'vergleich.json'), 'w', encoding='utf-8') as f:
    json.dump(entries, f, indent=2, ensure_ascii=False)
print(f'vergleich.json: {len(entries)} Patterns')
