#!/usr/bin/env python3
# k967: H692 — OP1 #10 Restdefekt-Abhängigkeitsgraph, v5-r207.
# Vorab: Vorab_H692_OP1_Restdefekt_Graph.md (Commit 6e5cffe1, vor der Rechnung).
# Audit (kein Modelllauf). Gegenprobe: k967b_gegenprobe.py.
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REG = os.path.join(ROOT, 'qam', 'recipes', 'data', 'register_v5_16_0.json')
TOL = 5e-8
NUM = re.compile(r'[0-9]+(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?')

out = []
def say(s):
    out.append(s); print(s, flush=True)

reg = json.load(open(REG, encoding='utf-8'))
raw = open(REG, encoding='utf-8').read()
entries = reg.get('entries', [])
deps = reg.get('dependencies', {})
ms = reg.get('model_state', [])

# K0
say('== K0: Kontrollen ==')
set_items = sum(len(b.get('set', [])) for b in deps.values() if isinstance(b.get('set', []), list))
k0 = {'entries_27': len(entries) == 27, 'blocks_15': len(deps) == 15,
      'model_state_21': len(ms) == 21, 'set_items_44': set_items == 44,
      'beta_sym_token': 'beta_sym=0.5494056410' in raw}
for k, v in k0.items():
    say(f'  {k}: {v}')
k0_pass = all(k0.values())
say(f'K0_pass = {1 if k0_pass else 0}')

# H692a: Graph-Trace entry -> depends_on (split on / and ,) -> block -> set items
def dep_keys(e):
    d = e.get('depends_on', '')
    if isinstance(d, list):
        return [str(x) for x in d]
    return [p.strip() for p in re.split(r'[,;]', str(d)) if p.strip()]

graph = {}
for e in entries:
    ks = dep_keys(e)
    blocks = [k for k in ks if k in deps]
    sets = []
    for b in blocks:
        sets.extend(deps[b].get('set', []) or [])
    graph[e['id']] = {'blocks': blocks, 'set_items': sorted(set(sets))}
say('== H692a: Graph-Trace ==')
say(f'  entries mit depends_on: {sum(1 for e in entries if dep_keys(e))}/{len(entries)}')
noblock = [e['id'] for e in entries if dep_keys(e) and not graph[e['id']]['blocks']]
say(f'  entries ohne auflösbaren Block: {len(noblock)} {noblock[:5]}')

# H692b: Klassifikation load-bearing fuer die beta-Kette
# beta-Kette = entries whose set_items mention counting postulate / beta_sym / S2 / counting rule
BETA_TOKENS = ('counting', 'beta_sym', 'S2', 'postulate J', 'Casimir', 'weight 2', 'area')
def is_beta_related(item):
    s = item.lower()
    return any(t.lower() in s for t in BETA_TOKENS)
beta_entries = [eid for eid, g in graph.items() if any(is_beta_related(s) for s in g['set_items'])]
all_set = sorted({s for g in graph.values() for s in g['set_items']})
beta_set = sorted({s for eid in beta_entries for s in graph[eid]['set_items']})
load_bearing = sorted({s for s in all_set if is_beta_related(s)})
say('== H692b: Klassifikation ==')
say(f'  entries gesamt: {len(entries)}; beta-ketten-relevant (set erwähnt counting/beta_sym/S2/postulate J): {len(beta_entries)}')
say(f'  distinct set-Items gesamt: {len(all_set)}; davon load-bearing für beta-Kette: {len(load_bearing)}')
for s in load_bearing:
    say(f'    LB: {s[:100]}')
# model_state set-Klassen
classes = {}
for m in ms:
    c = m.get('class', m.get('kind', '?'))
    classes[c] = classes.get(c, 0) + 1
say(f'  model_state Klassen: {classes}')

# H692c: negative Kontrolle — entries NICHT beta-relevant; prüfe Nähe zu beta_pair
say('== H692c: negative Kontrolle ==')
vals = []
def walk(o):
    if isinstance(o, dict):
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
    elif isinstance(o, bool):
        return
    elif isinstance(o, (int, float)): vals.append(float(o))
    elif isinstance(o, str):
        try: vals.append(float(o))
        except ValueError:
            for m in NUM.finditer(o): vals.append(float(m.group(0)))
walk(reg)
beta_pair_v = 0.54940564097452899867
nonbeta = [e['id'] for e in entries if e['id'] not in beta_entries]
say(f'  entries ohne beta-Bezug: {len(nonbeta)} von {len(entries)}')
hits_bp = sum(1 for v in vals if abs(v - beta_pair_v) <= TOL)
hits_bs = sum(1 for v in vals if abs(v - 0.5494056410) <= TOL)
say(f'  K1-artig: Werte innerhalb 5e-8 von beta_pair_voll: {hits_bp}, von beta_sym(10-stellig): {hits_bs} (von {len(vals)})')

# H692d: offene Punkte Issue #10
say('== H692d: offene Punkte (Issue #10) ==')
ext = ['Restdefekt = ' + f'{len(load_bearing)} load-bearing set-Items der beta-Kette + 13 standalone set (v5-r184)',
       'Restdefekt/Zusatzannahmen als Graph dokumentiert (dieser Audit)',
       'Gegenbeispiele/negative Kontrollen: K1 0 Treffer; H678/H679/H681 widerlegt',
       'unabhängige Prüfung / menschliches Gegenlesen steht aus',
       'jede Erweiterung braucht Beweis + Gegenkontrollen + Review']
for e in ext:
    say(f'  - {e}')

say('== key values ==')
say(f'K0_pass = {1 if k0_pass else 0}')
say(f'n_entries = {len(entries)}')
say(f'n_blocks = {len(deps)}')
say(f'n_model_state = {len(ms)}')
say(f'n_set_items = {set_items}')
say(f'n_distinct_set = {len(all_set)}')
say(f'n_beta_entries = {len(beta_entries)}')
say(f'n_nonbeta_entries = {len(nonbeta)}')
say(f'n_load_bearing = {len(load_bearing)}')
say(f'n_entries_no_block = {len(noblock)}')
say(f'K1_hits_bp = {hits_bp}')
say(f'K1_hits_bs = {hits_bs}')
say(f'set_class_count = {classes.get("set", 0)}')

with open(os.path.join(HERE, 'k967_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
daten = {'K0': k0, 'H692a': {'beta_entries': beta_entries, 'no_block': noblock},
         'H692b': {'all_set': all_set, 'load_bearing': load_bearing, 'classes': classes},
         'H692c': {'nonbeta': nonbeta, 'K1_hits_bp': hits_bp, 'K1_hits_bs': hits_bs, 'n_vals': len(vals)},
         'H692d': ext}
with open(os.path.join(HERE, 'k967_daten.json'), 'w', encoding='utf-8') as f:
    json.dump(daten, f, indent=2, ensure_ascii=False)
