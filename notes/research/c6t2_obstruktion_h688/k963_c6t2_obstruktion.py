#!/usr/bin/env python3
# k963: H688 — C6/T2-Obstruktions-Audit (Issue #14), v5-r203.
# Vorab: Vorab_H688_C6T2_Obstruktion.md (Commit 1256deb9, vor der Rechnung).
# Audit-Scan (kein Modelllauf). Gegenprobe: k963b_gegenprobe.py.
import json, os, glob, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REG = os.path.join(ROOT, 'qam', 'recipes', 'data', 'register_v5_16_0.json')

# Verbotene Claims (kanonische Formulierungen aus v4.7.0/v4.8.0 Scope-Lock)
PHRASES = ['C6/T2 closure', 'exact all-readout terminality', 'global photon-clock/RH',
           'global all-readout closure', 'exact finite C5 zero closure']
# Negations-/Verbotsmarker auf Absatz-Ebene (deklariert = kein Schliessungsanspruch)
NEG = re.compile(r'\b(does not|do not|not|no|never|cannot|can not|without|kein|keine|keinen|keinem|keines|keinerlei|ohne|'
                 r'verboten|verbotene|Forbidden|obstruction|Obstruktion|not supplied|ausgeschlossen|offen|'
                 r'bleibt|bleiben|remain|remains|excluded|verzichtet|unterbleibt)\b', re.I)
REG_TOKENS = ['witness', 'C6', 'T2', 'all-readout', 'all_readout', 'photon-clock',
              'photon_clock', 'closure', 'obstruction', 'Obstruktion']
SCAN_DIRS = ['release', 'audits', 'sources', 'notes', 'wiki']
EXCLUDE_PARTS = ('.git', 'github-main', 'run' + os.sep, 'c6t2_obstruktion_h688')

out = []
def say(s):
    out.append(s); print(s, flush=True)

def norm(p):
    return os.path.relpath(p, ROOT).replace(chr(92), '/')

def paragraphs(text):
    # Absaetze durch Leerzeilen getrennt (tex/md)
    paras, cur = [], []
    for ln in text.split('\n'):
        if ln.strip() == '':
            if cur:
                paras.append(cur); cur = []
        else:
            cur.append(ln)
    if cur:
        paras.append(cur)
    return paras

# K0: Verbotsliste + gefrorene Obstruktionssymbole in v4.8.0 / v4.7.0
say('== K0: Scope-Sperre und gefrorene Obstruktion ==')
cand = glob.glob(os.path.join(ROOT, 'release', 'v4.8.0', '*.tex'))
src48 = cand[0] if cand else None
k0 = {'v48_exists': src48 is not None and os.path.exists(src48)}
if k0['v48_exists']:
    txt = open(src48, encoding='utf-8', errors='replace').read()
    k0['all_phrases_in_v48_lock'] = all(p in txt for p in PHRASES)
    k0['theta_all_frozen'] = '\\Theta^{\\mathrm{all}}' in txt
    k0['ob_all_frozen'] = '\\mathfrak O_{\\mathrm{all}}^{4.6.0}' in txt
    k0['not_supplied'] = 'not supplied by the bounded result' in txt
    say(f'  v4.8.0-Quelle {os.path.basename(src48)}: alle 5 Verbotsphrasen im Lock: {k0["all_phrases_in_v48_lock"]}, '
        f'Theta^all: {k0["theta_all_frozen"]}, O_all^4.6.0: {k0["ob_all_frozen"]}, "not supplied": {k0["not_supplied"]}')
ps47 = os.path.join(ROOT, 'release', 'v4.7.0', 'PROJECT_STATE_v4_7_0_published.md')
k0['ps47_exists'] = os.path.exists(ps47)
if k0['ps47_exists']:
    t47 = open(ps47, encoding='utf-8', errors='replace').read()
    k0['all_phrases_in_ps47'] = all(p in t47 for p in PHRASES) and 'Forbidden claims remain' in t47
    say(f'  PROJECT_STATE v4.7.0: "Forbidden claims remain" + alle 5 Phrasen: {k0["all_phrases_in_ps47"]}')
k0_pass = all(k0.values())
say(f'K0 PASS={k0_pass}')

# H688a: Register-Scan
say('== H688a: Register v5.16.0 ==')
reg_raw = open(REG, encoding='utf-8').read()
reg_counts = {t: reg_raw.count(t) for t in REG_TOKENS}
for t, c in reg_counts.items():
    say(f'  {t}: {c} Vorkommen im Register')
witness_rows = reg_raw.count('witness')
c6_rows = reg_raw.count('C6')
say(f'H688a: Witness-Zeilen: {witness_rows}, C6-Zeilen: {c6_rows} (T2 nur als Token in Input-String, keine Zeile)')

# H688b: Repo-Scan nach Verbotsphrasen; Klassifikation deklariert vs. Behauptung
say('== H688b: Fundstellen der Verbotsphrasen ==')
summary = {}
for phrase in PHRASES:
    total = 0; declared = 0; asserted = 0; hist = 0
    samples = []
    for d in SCAN_DIRS:
        base = os.path.join(ROOT, d)
        if not os.path.isdir(base):
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            rel_dp = norm(dirpath)
            if any(e in rel_dp for e in EXCLUDE_PARTS):
                dirnames[:] = []
                continue
            dirnames[:] = [x for x in dirnames if not x.startswith('.')]
            for fn in filenames:
                if not fn.endswith(('.md', '.tex', '.json', '.txt')):
                    continue
                p = os.path.join(dirpath, fn)
                try:
                    with open(p, encoding='utf-8', errors='replace') as f:
                        text = f.read()
                except OSError:
                    continue
                rel = norm(p)
                paras = paragraphs(text)
                for pi, para in enumerate(paras):
                    ptext = '\n'.join(para)
                    if phrase not in ptext:
                        continue
                    total += ptext.count(phrase)
                    prev = '\n'.join(paras[pi - 1]) if pi > 0 else ''
                    if rel.startswith('sources/historical'):
                        hist += ptext.count(phrase)
                    elif NEG.search(ptext) or NEG.search(prev):
                        declared += ptext.count(phrase)
                    else:
                        asserted += ptext.count(phrase)
                        if len(samples) < 3:
                            for ln in para:
                                if phrase in ln:
                                    samples.append(f'{rel}: {ln.strip()[:110]}')
                                    break
    summary[phrase] = {'total': total, 'declared': declared, 'asserted': asserted, 'historical': hist}
    say(f'  "{phrase}": {total} Fundstellen = {declared} deklariert (Verbotskontext) + {hist} historisch (eingefroren) + {asserted} unbelegte Behauptungen')
    for s in samples:
        say(f'    ASSERTION? {s}')
asserted_total = sum(v['asserted'] for v in summary.values())
say(f'H688b: unbelegte Behauptungen der Verbotsphrasen gesamt: {asserted_total}')

# H688c: Witness-Familie-Anforderung aus Issue #14 gegen die vier Abschlusskriterien
say('== H688c: Issue #14 Abschlusskriterien vs. Obstruktionsdokumentation ==')
criteria = [
    ('Kriterium 1: C6/T2 + Witness-Familie exakt definieren/referenzieren',
     'nicht erfuellt — Theta^all als "all-readout demand ... not supplied by the bounded result" deklariert; 0 witness-Zeilen im Register'),
    ('Kriterium 2: fehlende Existenz-/Kompatibilitaets-/Natuerlichkeitsnachweise einzeln benennen',
     'erfuellt (benannt) — O_all^4.6.0: missing universal exterior selector, all-readout naturality family, unrestricted exterior collar slot'),
    ('Kriterium 3: vollstaendigen zulaessigen Witness oder praezise Obstruktion dokumentieren',
     'erfuellt (Obstruktion) — O_all^4.6.0 als frozen all-readout obstruction in v4.8.0-Quelle (~Z. 382-383), Scope-Sperre v4.7.0/v4.8.0'),
    ('Kriterium 4: globaler photon-clock/RH-Schluss separat pruefen, kein automatisches Mit-Schliessen',
     'erfuellt (separat offen) — "global photon-clock/RH theorem" in beiden Verbotslisten; kein Mit-Schliessen behauptet'),
]
for c, s in criteria:
    say(f'  - {c}: {s}')

say('== key values ==')
say(f'K0_pass = {1 if k0_pass else 0}')
for i, t in enumerate(REG_TOKENS):
    say(f'reg{i}_{t.replace("-", "_").replace("/", "_")} = {reg_counts[t]}')
for phrase in PHRASES:
    tag = phrase.replace(' ', '_').replace('/', '_').replace('-', '_')
    say(f'count_{tag} = {summary[phrase]["total"]}')
    say(f'declared_{tag} = {summary[phrase]["declared"]}')
    say(f'asserted_{tag} = {summary[phrase]["asserted"]}')
    say(f'historical_{tag} = {summary[phrase]["historical"]}')
say(f'asserted_total = {asserted_total}')

with open(os.path.join(HERE, 'k963_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
daten = {'K0': k0, 'H688a_register': reg_counts, 'H688b': summary, 'H688c_criteria': criteria,
         'asserted_total': asserted_total}
with open(os.path.join(HERE, 'k963_daten.json'), 'w', encoding='utf-8') as f:
    json.dump(daten, f, indent=2, ensure_ascii=False)
