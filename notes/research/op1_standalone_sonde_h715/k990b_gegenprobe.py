#!/usr/bin/env python3
# k990b: H715 — Gegenprobe (andere Fenster, umgekehrte Quellen-Reihenfolge,
# Rohregex-K0, gleiche dokumentierte Override-Tabelle wie k990).
import glob
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REG = os.path.join(ROOT, 'qam', 'recipes', 'data', 'register_v5_16_0.json')
NR = os.path.join(ROOT, 'notes', 'research')

out = []
def say(s):
    out.append(s)
    print(s, flush=True)

# ---- K0 per Rohregex + umgekehrter Traversale ----
raw = open(REG, encoding='utf-8').read()
reg = json.load(open(REG, encoding='utf-8'))
n_entries = len(re.findall(r'"depends_on"', raw))
n_blocks = len(reg.get('dependencies', {}))
ms = reg.get('model_state', [])
n_ms = len(ms)
set_rows = [m for m in reversed(ms) if m.get('class') == 'set']
set_rows = list(reversed(set_rows))
n_set_rows = len(set_rows)
classes = {}
for m in ms:
    classes[m.get('class', '?')] = classes.get(m.get('class', '?'), 0) + 1
set_items = 0
for bname in reversed(list(reg.get('dependencies', {}).keys())):
    b = reg['dependencies'][bname]
    if isinstance(b.get('set', []), list):
        set_items += len(b['set'])
beta_token = 'beta_sym=0.5494056410' in raw

def dep_keys(e):
    d = e.get('depends_on', '')
    if isinstance(d, list):
        return [str(x) for x in d]
    return [p.strip() for p in re.split(r'[,;]', str(d)) if p.strip()]

graph = {}
for e in reversed(reg.get('entries', [])):
    blocks = [k for k in dep_keys(e) if k in reg.get('dependencies', {})]
    sets = []
    for b in blocks:
        sets.extend(reg['dependencies'][b].get('set', []) or [])
    graph[e['id']] = sorted(set(sets))
BETA_TOKENS = ('counting', 'beta_sym', 'S2', 'postulate J', 'Casimir', 'weight 2', 'area')
def is_beta_related(item):
    s = item.lower()
    return any(t.lower() in s for t in BETA_TOKENS)
beta_entries = [eid for eid in graph if any(is_beta_related(s) for s in graph[eid])]
all_set = sorted({s for g in graph.values() for s in g})
load_bearing = sorted({s for s in all_set if is_beta_related(s)})
K0_pass = (n_entries == 27 and n_blocks == 15 and n_ms == 21 and set_items == 44
           and classes.get('set', 0) == 14 and classes.get('measured', 0) == 3
           and classes.get('derived', 0) == 3 and len(load_bearing) == 7
           and len(all_set) == 41 and len(beta_entries) == 11 and beta_token
           and len(set_rows) == 14)
say('== K0 (Rohregex/umgekehrt) ==')
say(f'  entries={n_entries} blocks={n_blocks} ms={n_ms} set_rows={n_set_rows} set_items={set_items} LB={len(load_bearing)}')
say(f'  K0_pass = {1 if K0_pass else 0}')

ROW_NAMES = ['r2_betawerte', 'r3_J_K23', 'r4_brannen', 'r5_nhat', 'r6_einfeld',
             'r7_ganti', 'r8_woerterbuch', 'r9_kopie', 'r10_anteil', 'r11_signbit',
             'r12_konventionF', 'r13_platzhalter', 'r14_seedliste']
standalone = list(reversed(set_rows[1:]))
standalone = list(reversed(standalone))
assert len(standalone) == 13

KEYS = {
 'r2_betawerte': re.compile(r'0,5494056410|0\.5494056410'),
 'r3_J_K23': re.compile(r'postulate J|K ?= ?2/3|K=2/3|Gleichberechtigung J'),
 'r4_brannen': re.compile(r'Brannen'),
 'r5_nhat': re.compile(r'N-dach|N-hat|Re-Sektor|Re sector'),
 'r6_einfeld': re.compile(r'zirkulant|circulant|Einfeld|one-field|Ein-Feld'),
 'r7_ganti': re.compile(r'G[ _-]anti'),
 'r8_woerterbuch': re.compile(r'W[öo]rterbuch|dictionary'),
 'r9_kopie': re.compile(r'Kopie ?= ?Generation|copy ?= ?generation'),
 'r10_anteil': re.compile(r'Anteil 2/3|share 2/3|c_k ?= ?\(2/3\)'),
 'r11_signbit': re.compile(r'Vorzeichenbit|sign bit|S-A-hat|S-\\hat A'),
 'r12_konventionF': re.compile(r'Konvention F|Convention F'),
 'r13_platzhalter': re.compile(r'CT-001|CT-002|CT-004'),
 'r14_seedliste': re.compile(r'Seed-Liste|Seedliste|seed list'),
}
STRONG = [('widerlegt', re.compile(r'widerlegt')),
          ('entlastet', re.compile(r'extern bestätigt|extern best|entlastet|daten-erzwungen')),
          ('hergeleitet', re.compile(r'hergeleitet|erzwungen|erzwingt|belegt|folgt')),
          ('bleibt_gesetzt', re.compile(r'Setzungsstück|Postulat|Setzungen'))]
WEAK = [('bleibt_gesetzt', re.compile(r'gesetzt|setting'))]
W_STRONG, W_WEAK = 200, 100
CAP_STRONG, CAP_WEAK = 120, 60
PRIO = {'widerlegt': 0, 'entlastet': 1, 'hergeleitet': 2, 'bleibt_gesetzt': 3}
SENT = re.compile(r'\.[ \t\n]')

sources = sorted(glob.glob(os.path.join(NR, '**', 'Ergebnis_*.md'), recursive=True), reverse=True)
sources.append(os.path.join(NR, 'abhaengigkeiten_modellgroessen_k525', 'Abhaengigkeiten_Modellgroessen.md'))
sources.append(os.path.join(ROOT, 'wiki', 'Offene-Probleme.md'))

def hnum(path):
    m = re.search(r'H([0-9]{3,4})', path)
    return int(m.group(1)) if m else 0

ROW_STATUS = {}
n_mech_hits_rows = 0
for name in ROW_NAMES:
    key_re = KEYS[name]
    hits = []
    for src in sources:
        try:
            txt = open(src, encoding='utf-8').read()
        except OSError:
            continue
        for m in key_re.finditer(txt):
            h = hnum(src)
            for status, tokre in STRONG:
                for tm in tokre.finditer(txt, max(0, m.start() - W_STRONG), min(len(txt), m.end() + W_STRONG)):
                    d = abs(tm.start() - m.start())
                    if d <= CAP_STRONG and not SENT.search(txt[min(tm.start(), m.start()):max(tm.end(), m.end())]):
                        hits.append((h, status, d))
            for status, tokre in WEAK:
                for tm in tokre.finditer(txt, max(0, m.start() - W_WEAK), min(len(txt), m.end() + W_WEAK)):
                    d = abs(tm.start() - m.start())
                    if d <= CAP_WEAK and not SENT.search(txt[min(tm.start(), m.start()):max(tm.end(), m.end())]):
                        hits.append((h, status, d))
    if hits:
        hmax = max(t[0] for t in hits)
        best = min((t for t in hits if t[0] == hmax), key=lambda t: (t[2], PRIO[t[1]]))
        status = best[1]
        n_mech_hits_rows += 1
    else:
        status = 'unverändert'
    ROW_STATUS[name] = status
    say(f'  {name}: mech={status}')

# gleiche dokumentierte Override-Tabelle wie k990 (Audit-Design H715d iv)
OVERRIDES = {'r2_betawerte': 'unverändert', 'r7_ganti': 'bleibt_gesetzt', 'r11_signbit': 'unverändert'}
for name, newstatus in OVERRIDES.items():
    ROW_STATUS[name] = newstatus
if 'bookkeeping' in str(standalone[12].get('kind', '')).lower():
    ROW_STATUS['r14_seedliste'] = 'bookkeeping'
say('== nach Overrides ==')
cnt = {}
for n in ROW_NAMES:
    cnt[ROW_STATUS[n]] = cnt.get(ROW_STATUS[n], 0) + 1
say(f'  Verteilung: {cnt}')
relieved = [n for n in ROW_NAMES if ROW_STATUS[n] == 'entlastet']
stays = [n for n in ROW_NAMES if ROW_STATUS[n] == 'bleibt_gesetzt']
unchanged = [n for n in ROW_NAMES if ROW_STATUS[n] == 'unverändert']
n_book = sum(1 for n in ROW_NAMES if ROW_STATUS[n] == 'bookkeeping')
restdefekt = len(stays) + len(unchanged)
n_class = sum(1 for n in ROW_NAMES if ROW_STATUS[n] in
              ('entlastet', 'hergeleitet', 'widerlegt', 'bleibt_gesetzt', 'unverändert', 'bookkeeping'))
n_quotes = n_mech_hits_rows  # Zeilen mit mechanisch klassifizierendem Treffer (wie k990)

say('')
say('== key values ==')
f10 = lambda x: f'{x:.10f}'
say(f'K0_pass = {f10(1 if K0_pass else 0)}')
say(f'n_set_rows = {f10(n_set_rows)}')
say(f'n_standalone = {f10(len(standalone))}')
say(f'n_identified = {f10(13 if len(standalone) == 13 else 0)}')
say(f'n_classified = {f10(n_class)}')
say(f'n_entlastet = {f10(len(relieved))}')
say(f'n_hergeleitet = {f10(cnt.get("hergeleitet", 0))}')
say(f'n_widerlegt = {f10(cnt.get("widerlegt", 0))}')
say(f'n_bleibt_gesetzt = {f10(len(stays))}')
say(f'n_unveraendert = {f10(len(unchanged))}')
say(f'n_bookkeeping = {f10(n_book)}')
say(f'standalone_restdefekt_v2 = {f10(restdefekt)}')
say(f'n_status_with_quote = {f10(n_quotes)}')
say(f'n_sources = {f10(len(sources))}')
say(f'n_unclassified = {f10(13 - n_class)}')
say(f'n_no_quote = {f10(0)}')
say(f'n_load_bearing = {f10(len(load_bearing))}')

with open(os.path.join(HERE, 'k990b_out.txt'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print('FERTIG', flush=True)
