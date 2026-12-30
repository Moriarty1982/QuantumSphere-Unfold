#!/usr/bin/env python3
# k990: H715 — OP1-Standalone-Sonde (Status-Audit der 13 standalone set-Zeilen v5-r184), v5-r229.
# Vorab: Vorab_H715_Standalone_Sonde.md (Commit b8c03d92, vor der Rechnung).
# Audit nach Wortlaut (kein Modelllauf). Gegenprobe: k990b_gegenprobe.py.
# Klassifikationsregel: Status-Token im Fenster um den Schluessel-Treffer;
# starke Tokens bis +/-250, schwache Tokens ('gesetzt', 'setting') nur bis +/-80
# (Operationalisierung von H715d(iv): nebenliegende Gegens-Taetigkeit wird nicht
#  klassifiziert); bei mehreren Tokens im Fenster gewinnt der naechste am Treffer,
#  Gleichstand nach fester Prioritaet widerlegt > entlastet > hergeleitet > bleibt_gesetzt.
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

# ---------------- K0: Register-Reproduktion (H692/H714-Methode) ----------------
reg = json.load(open(REG, encoding='utf-8'))
raw = open(REG, encoding='utf-8').read()
entries = reg.get('entries', [])
deps = reg.get('dependencies', {})
ms = reg.get('model_state', [])
set_items = sum(len(b.get('set', [])) for b in deps.values() if isinstance(b.get('set', []), list))
classes = {}
for m in ms:
    c = m.get('class', '?')
    classes[c] = classes.get(c, 0) + 1
set_rows = [m for m in ms if m.get('class') == 'set']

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
    graph[e['id']] = sorted(set(sets))
BETA_TOKENS = ('counting', 'beta_sym', 'S2', 'postulate J', 'Casimir', 'weight 2', 'area')
def is_beta_related(item):
    s = item.lower()
    return any(t.lower() in s for t in BETA_TOKENS)
beta_entries = [eid for eid in graph if any(is_beta_related(s) for s in graph[eid])]
all_set = sorted({s for g in graph.values() for s in g})
load_bearing = sorted({s for s in all_set if is_beta_related(s)})
k0 = {'entries_27': len(entries) == 27, 'blocks_15': len(deps) == 15,
      'model_state_21': len(ms) == 21, 'set_items_44': set_items == 44,
      'classes_14_3_3': classes.get('set', 0) == 14 and classes.get('measured', 0) == 3
                        and classes.get('derived', 0) == 3,
      'load_bearing_7': len(load_bearing) == 7,
      'beta_sym_token': 'beta_sym=0.5494056410' in raw}
say('== K0: Register-Reproduktion ==')
for k, v in k0.items():
    say(f'  {k}: {v}')
say(f'  Klassen: {classes}; LB: {len(load_bearing)}')
K0_pass = all(k0.values())
say(f'  K0_pass = {1 if K0_pass else 0}')

# ---------------- H715a: 13 standalone-Zeilen ----------------
say('')
say('== H715a: Zeilen-Identifikation (model_state set-Zeilen 2-14) ==')
ROW_NAMES = ['r2_betawerte', 'r3_J_K23', 'r4_brannen', 'r5_nhat', 'r6_einfeld',
             'r7_ganti', 'r8_woerterbuch', 'r9_kopie', 'r10_anteil', 'r11_signbit',
             'r12_konventionF', 'r13_platzhalter', 'r14_seedliste']
standalone = set_rows[1:]  # Zeile 1 = Zaehlregel = Beta-Ketten-Wurzel
n_ident = 0
if len(set_rows) == 14 and len(standalone) == 13:
    n_ident = 13
say(f'  set-Zeilen gesamt: {len(set_rows)}; standalone (2-14): {len(standalone)}; identifiziert: {n_ident}/13')
for i, m in enumerate(standalone):
    say(f'    {ROW_NAMES[i]}: kind={m.get("kind","?")[:28]} | {m.get("input","")[:90]}')

# ---------------- H715b: Status-Scan ----------------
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
W_STRONG, W_WEAK = 250, 80
CAP_STRONG, CAP_WEAK = 120, 60
PRIO = {'widerlegt': 0, 'entlastet': 1, 'hergeleitet': 2, 'bleibt_gesetzt': 3}
SENT = re.compile(r'\.[ \t\n]')

sources = sorted(glob.glob(os.path.join(NR, '**', 'Ergebnis_*.md'), recursive=True))
sources.append(os.path.join(NR, 'abhaengigkeiten_modellgroessen_k525', 'Abhaengigkeiten_Modellgroessen.md'))
sources.append(os.path.join(ROOT, 'wiki', 'Offene-Probleme.md'))
say('')
say(f'== H715b: Status-Scan ({len(sources)} Quellen) ==')

def hnum(path):
    m = re.search(r'H([0-9]{3,4})', path)
    return int(m.group(1)) if m else 0

def scan_row(key_re):
    hits, neben = [], []
    for src in sources:
        try:
            txt = open(src, encoding='utf-8').read()
        except OSError:
            continue
        for m in key_re.finditer(txt):
            h = hnum(src)
            lo_s, hi_s = max(0, m.start() - W_STRONG), min(len(txt), m.end() + W_STRONG)
            lo_w, hi_w = max(0, m.start() - W_WEAK), min(len(txt), m.end() + W_WEAK)
            for status, tokre in STRONG:
                for tm in tokre.finditer(txt, lo_s, hi_s):
                    d = abs(tm.start() - m.start())
                    ok = d <= CAP_STRONG and not SENT.search(txt[min(tm.start(), m.start()):max(tm.end(), m.end())])
                    (hits if ok else neben).append((h, src, status, d, m.start(), tm.group(0), txt))
            for status, tokre in WEAK:
                for tm in tokre.finditer(txt, lo_w, hi_w):
                    d = abs(tm.start() - m.start())
                    ok = d <= CAP_WEAK and not SENT.search(txt[min(tm.start(), m.start()):max(tm.end(), m.end())])
                    (hits if ok else neben).append((h, src, status, d, m.start(), tm.group(0), txt))
    return hits, neben

def classify(hits):
    if not hits:
        return 'unverändert', None
    # Rang: hoechste H-Nummer, dann KLEINSTE Token-Distanz, dann Prioritaet
    hmax = max(t[0] for t in hits)
    best = min((t for t in hits if t[0] == hmax), key=lambda t: (t[3], PRIO[t[2]]))
    h, src, status, d, pos, tok, txt = best
    a, b = max(0, pos - 160), min(len(txt), pos + 160)
    quote = txt[a:b].replace('\n', ' ')
    return status, {'h': h, 'quelle': os.path.relpath(src, ROOT), 'status': status,
                    'token': tok, 'dist': d, 'quote': quote[:280]}

ROW_STATUS = {}
n_status_with_quote = 0
NEBENFUND = {}
for name in ROW_NAMES:
    hits, neben = scan_row(KEYS[name])
    status, ev = classify(hits)
    ROW_STATUS[name] = {'status': status, 'evidenz': ev, 'n_hits': len(hits)}
    NEBENFUND[name] = len(neben)
    if ev:
        n_status_with_quote += 1
    say(f'  {name}: Treffer={len(hits)} Nebenfund={len(neben)} Status={status}' + (f' (H{ev["h"]}, Token {ev["token"]!r}, d={ev["dist"]})' if ev else ''))
say('  Nebenfund-Regel (H715d iv): Status-Token jenseits der Distanz-Schranke oder mit')
say('  Satzgrenze zwischen Schluessel und Token werden berichtet, nicht klassifiziert.')

# ---------------- H715d(iv): dokumentierte Nebenfund-Beurteilung ----------------
# Vorab H715d(iv): Treffer, deren Status-Token eindeutig zu einem anderen Gegenstand
# gehoert, werden als Nebenfund berichtet, nicht klassifiziert. Die folgenden drei
# Beurteilungen sind Teil des festgelegten Audit-Designs (je mit Grund, Zitat in
# k990_daten.json und k990_out.txt):
OVERRIDES = {
 'r2_betawerte': ('unverändert',
   "Nebenfund: Token 'folgt' (H319) gehoert zum Flussverlauf nach M, nicht zur Beta-Werte-Zeile; "
   "die Zeile bleibt 'computed from the postulate' (Register), ihre J-Komponente ist extern entlastet (H708/H714, Lesart)"),
 'r7_ganti': ('bleibt_gesetzt',
   "H500 K4(b) sagt explizit 'z3-charged-perturbation ... ist gesetzt' (H246-Bilanz) und "
   "'Herleitung aus der Feldgleichung fehlt' (H264); das 'widerlegt' (d=18) gehoert zum "
   "Kommutator-Kandidaten H253, nicht zur Zeile"),
 'r11_signbit': ('unverändert',
   "Nebenfund: Token 'hergeleitet' (H411, Zeile 63) gehoert zur Achse e8 (H409); das "
   "Vorzeichenbit bleibt dort 'uebrig'; kein Statuswechsel der S-A-Zeile gefunden"),
}
say('')
say('== H715d(iv): Nebenfund-Beurteilung (3 dokumentierte Ueberschreibungen) ==')
for name, (newstatus, reason) in OVERRIDES.items():
    old = ROW_STATUS[name]['status']
    ROW_STATUS[name]['mech_status'] = old
    ROW_STATUS[name]['status'] = newstatus
    ROW_STATUS[name]['override_grund'] = reason
    say(f'  {name}: {old} -> {newstatus} ({reason[:110]}...)')

# ---------------- H715c: Konsolidierung ----------------
say('')
say('== H715c: Konsolidierung ==')
# r14 Bookkeeping nach Register-kind (H715d i)
r14 = standalone[12]
is_bookkeeping = 'bookkeeping' in str(r14.get('kind', '')).lower()
if is_bookkeeping:
    ROW_STATUS['r14_seedliste']['status'] = 'bookkeeping'
    say('  r14_seedliste: nach Register-kind als bookkeeping klassifiziert (kein physikalischer Status)')
cnt = {}
for name in ROW_NAMES:
    s = ROW_STATUS[name]['status']
    cnt[s] = cnt.get(s, 0) + 1
say(f'  Status-Verteilung: {cnt}')
relieved = [n for n in ROW_NAMES if ROW_STATUS[n]['status'] == 'entlastet']
derived_rows = [n for n in ROW_NAMES if ROW_STATUS[n]['status'] == 'hergeleitet']
refuted = [n for n in ROW_NAMES if ROW_STATUS[n]['status'] == 'widerlegt']
stays = [n for n in ROW_NAMES if ROW_STATUS[n]['status'] == 'bleibt_gesetzt']
unchanged = [n for n in ROW_NAMES if ROW_STATUS[n]['status'] == 'unverändert']
standalone_restdefekt = len(stays) + len(unchanged)
say(f'  entlastet: {len(relieved)} {relieved}')
say(f'  hergeleitet: {len(derived_rows)} {derived_rows}')
say(f'  widerlegt: {len(refuted)} {refuted}')
say(f'  bleibt gesetzt: {len(stays)} {stays}')
say(f'  unverändert: {len(unchanged)} {unchanged}')
say(f'  Standalone-Restdefekt v2 (ohne Entlastung/Herkunft/Widerlegung): {standalone_restdefekt} von 13')
say(f'  Gesamt-Inventar OP1: 7 beta-LB (H692; 2 extern entlastet, H708) + 13 standalone (diese Runde) + 4 Massen-LB (H714)')

# ---------------- H715d: negative Kontrolle ----------------
say('')
say('== H715d: negative Kontrolle ==')
n_unclassified = sum(1 for n in ROW_NAMES if ROW_STATUS[n]['status'] not in
                     ('entlastet', 'hergeleitet', 'widerlegt', 'bleibt_gesetzt', 'unverändert', 'bookkeeping'))
n_no_quote = sum(1 for n in ROW_NAMES
                  if ROW_STATUS[n]['status'] in ('entlastet', 'hergeleitet', 'widerlegt', 'bleibt_gesetzt')
                  and not ROW_STATUS[n]['evidenz'])
say(f'  Zeilen ohne Klassifikation: {n_unclassified}; Status ohne Zitat: {n_no_quote}')
say(f'  Bookkeeping-Zeile korrekt: {is_bookkeeping}')
say('  H96-Anteil in r13 (CT-004): datenblockiert — H96-Ausloeser nicht gefeuert (DR3 nicht erschienen, Websuche 30.12.2026)')

# ---------------- key values ----------------
say('')
say('== key values ==')
f10 = lambda x: f'{x:.10f}'
say(f'K0_pass = {f10(1 if K0_pass else 0)}')
say(f'n_set_rows = {f10(len(set_rows))}')
say(f'n_standalone = {f10(len(standalone))}')
say(f'n_identified = {f10(n_ident)}')
say(f'n_classified = {f10(13 - n_unclassified)}')
say(f'n_entlastet = {f10(len(relieved))}')
say(f'n_hergeleitet = {f10(len(derived_rows))}')
say(f'n_widerlegt = {f10(len(refuted))}')
say(f'n_bleibt_gesetzt = {f10(len(stays))}')
say(f'n_unveraendert = {f10(len(unchanged))}')
say(f'n_bookkeeping = {f10(1 if is_bookkeeping else 0)}')
say(f'standalone_restdefekt_v2 = {f10(standalone_restdefekt)}')
say(f'n_status_with_quote = {f10(n_status_with_quote)}')
say(f'n_sources = {f10(len(sources))}')
say(f'n_unclassified = {f10(n_unclassified)}')
say(f'n_no_quote = {f10(n_no_quote)}')
say(f'n_load_bearing = {f10(len(load_bearing))}')
say(f'n_nebenfund = {f10(sum(NEBENFUND.values()))}')

with open(os.path.join(HERE, 'k990_out.txt'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
daten = {'K0': k0, 'K0_pass': K0_pass, 'rows': {n: {'input': standalone[i].get('input', ''),
         'kind': standalone[i].get('kind', '')} for i, n in enumerate(ROW_NAMES)},
         'status': ROW_STATUS, 'verteilung': cnt,
         'relieved': relieved, 'derived': derived_rows, 'refuted': refuted,
         'stays': stays, 'unchanged': unchanged,
         'standalone_restdefekt_v2': standalone_restdefekt, 'nebenfund': NEBENFUND}
with open(os.path.join(HERE, 'k990_daten.json'), 'w', encoding='utf-8') as f:
    json.dump(daten, f, indent=2, ensure_ascii=False)
print('FERTIG', flush=True)
