#!/usr/bin/env python3
# k964: H689 — OP2/D3-Rest-Scan (Issues #189/#10), v5-r204.
# Vorab: Vorab_H689_OP2_D3_Rest.md (Commit 924ef1be, vor der Rechnung).
# Frage: Liefert der gezwungene OP2-Spektralversatz 1/2 plus ein Register-Rest beta_sym_voll
# (bzw. beta_pair_voll) — also schliesst sich D3 ueber 1/2 + Registerwert?
# Dazu: Restdefekt-Inventur des Registers (Abgleich mit v5-r184: 13 set, 44 set-Items).
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REG = os.path.join(ROOT, 'qam', 'recipes', 'data', 'register_v5_16_0.json')
LAYERS = os.path.join(ROOT, 'sources', 'research', 'parts', 'v5-research-layers.tex')

BETA_SYM = 0.5494056410            # Register-Rundung (v5-r184/v5-r195)
BETA_PAIR_VOLL = 0.54940564097452899867  # H682: beta_pair(inf) = beta_sym_voll auf 2,55e-11
TOL = 5e-8
NUM = re.compile(r'[0-9]+(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?')

out = []
def say(s):
    out.append(s); print(s, flush=True)

def collect_register_values(reg):
    vals = []
    def walk(o, path):
        if isinstance(o, dict):
            for k, v in o.items():
                walk(v, path + '/' + str(k))
        elif isinstance(o, list):
            for i, v in enumerate(o):
                walk(v, path + f'[{i}]')
        elif isinstance(o, bool):
            return
        elif isinstance(o, (int, float)):
            vals.append((path, float(o)))
        elif isinstance(o, str):
            try:
                vals.append((path, float(o)))
            except ValueError:
                for m in NUM.finditer(o):
                    vals.append((path + '~token', float(m.group(0))))
    walk(reg, '')
    return vals

# K0
say('== K0: Kontrollen ==')
reg = json.load(open(REG, encoding='utf-8'))
reg_raw = open(REG, encoding='utf-8').read()
layers = open(LAYERS, encoding='utf-8', errors='replace').read()
k0 = {
    'beta_sym_in_register': '0.5494056410' in reg_raw or '0.54940564' in reg_raw,
    'v5r184_label_present': 'sec:v5-r184-op1-restdefekt' in layers,
}
vals = collect_register_values(reg)
k0['n_register_values'] = len(vals)
k0['values_extractable'] = len(vals) >= 83
say(f'  beta_sym im Register: {k0["beta_sym_in_register"]}, v5-r184-Label: {k0["v5r184_label_present"]}, Register-Werte: {len(vals)}')
k0_pass = all(k0.values())
say(f'K0 PASS={1 if k0_pass else 0}')

# H689a: D3-Rest-Scan
say('== H689a: D3-Rest-Scan (Versatz 1/2 + Register-Rest vs beta_sym/beta_pair) ==')
targets = {'beta_sym_voll': BETA_SYM, 'beta_pair_voll': BETA_PAIR_VOLL}
results = {}
for tname, target in targets.items():
    for shift in (0.0, 0.5, -0.5):
        hits = []
        dmin = (None, 1e300)
        for path, v in vals:
            d = abs((v + shift) - target)
            if d < dmin[1]:
                dmin = (f'{path} v={v!r}', d)
            if d <= TOL:
                hits.append((path, v, d))
        results[f'{tname}_shift{shift:+.1f}'] = {'hits': len(hits), 'min_d': dmin[1], 'min_at': dmin[0]}
        say(f'  {tname} shift={shift:+.1f}: Treffer(<=5e-8)={len(hits)}, min|d|={dmin[1]:.3e} bei {dmin[0][:90]}')
        for h in hits[:5]:
            say(f'    HIT {h[0]} v={h[1]!r} d={h[2]:.3e}')
total_hits = sum(r['hits'] for r in results.values())
say(f'H689a: Treffer gesamt (alle Targets/Shifts): {total_hits}')

# H689b: Restdefekt-Inventur (Abgleich v5-r184)
say('== H689b: Restdefekt-Inventur ==')
ms = reg.get('model_state', [])
classes = {}
for item in ms:
    cls = item.get('class', item.get('kind', '?'))
    classes[cls] = classes.get(cls, 0) + 1
say(f'  model_state: {len(ms)} Eintraege, Klassen: {classes}')
set_items = 0
for blk in reg.get('dependencies', {}).values():
    s = blk.get('set', [])
    if isinstance(s, list):
        set_items += len(s)
say(f'  set-Items in Dependency-Bloecken: {set_items}')
inventur = {'model_state_len': len(ms), 'classes': classes, 'set_items': set_items}
say(f'  Abgleich v5-r184: 21 model-state, 13 standalone set, 44 set items — Ist: {len(ms)} / {classes.get("set", classes)} / {set_items}')

# H689c: offene OP2-Punkte (Issue #189)
say('== H689c: offene OP2-Punkte ==')
ext = ['D3 Spektralauslesung: Versatz 1/2 gezwungen, Rest beta_sym-1/2 = Rest von OP1 (H270/H684)',
       'ART/QFT-Sondenzuordnung zu den M/T-Kristallen (offen)',
       'nativer Reparaturterm (offen)',
       'Bruecke 1/2 = Zaehl-Bit j0=1/2 dokumentiert (H683c/H684)',
       'jede Erweiterung braucht Beweis + Gegenkontrollen + Review (Issues #189/#10)']
for e in ext:
    say(f'  - {e}')

say('== key values ==')
say(f'K0_pass = {1 if k0_pass else 0}')
say(f'n_register_values = {len(vals)}')
say(f'n_pure_floats = {sum(1 for p, _ in vals if not p.endswith("~token"))}')
say(f'total_hits = {total_hits}')
for k, r in results.items():
    tag = k.replace('.', '_').replace('+', 'p').replace('-', 'm')
    say(f'hits_{tag} = {r["hits"]}')
    say(f'min_d_{tag} = {r["min_d"]!r}')
say(f'model_state_len = {len(ms)}')
say(f'set_items = {set_items}')
set_cls = classes.get('set', 0)
say(f'set_class_count = {set_cls}')

with open(os.path.join(HERE, 'k964_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
daten = {'K0': k0, 'H689a': results, 'H689b': inventur, 'H689c': ext, 'total_hits': total_hits}
with open(os.path.join(HERE, 'k964_daten.json'), 'w', encoding='utf-8') as f:
    json.dump(daten, f, indent=2, ensure_ascii=False)
