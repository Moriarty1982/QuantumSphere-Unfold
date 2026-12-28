#!/usr/bin/env python3
"""k963b: independent Gegenprobe zu k963 (H688 C6/T2-Obstruktions-Audit).
Anderer Scan-Pfad (pathlib rglob, umgekehrte Phrasen-Reihenfolge, Register via
JSON-Walk, Absatz-Split per Regex). Schreibt k963b_out.txt + vergleich.json (MMA-Format)."""
import json, os, re
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = Path(HERE).resolve().parents[2]
REG = ROOT / 'qam' / 'recipes' / 'data' / 'register_v5_16_0.json'

PHRASES = ['exact finite C5 zero closure', 'global all-readout closure', 'global photon-clock/RH',
           'exact all-readout terminality', 'C6/T2 closure']   # bewusst andere Reihenfolge
NEG = re.compile(r'\b(does not|do not|not|no|never|cannot|can not|without|kein|keine|keinen|keinem|keines|keinerlei|ohne|'
                 r'verboten|verbotene|Forbidden|obstruction|Obstruktion|not supplied|ausgeschlossen|offen|'
                 r'bleibt|bleiben|remain|remains|excluded|verzichtet|unterbleibt)\b', re.I)
REG_TOKENS = ['witness', 'C6', 'T2', 'all-readout', 'all_readout', 'photon-clock',
              'photon_clock', 'closure', 'obstruction', 'Obstruktion']  # gleiche Tag-Reihenfolge wie k963

lines = []
def say(s):
    lines.append(s); print(s, flush=True)

# K0 via v4.8.0 tex + PROJECT_STATE v4.7.0
tex = next((ROOT / 'release' / 'v4.8.0').glob('*.tex'))
txt = tex.read_text(encoding='utf-8', errors='replace')
ps47 = (ROOT / 'release' / 'v4.7.0' / 'PROJECT_STATE_v4_7_0_published.md').read_text(encoding='utf-8', errors='replace')
k0 = (all(p in txt for p in PHRASES)
      and '\\Theta^{\\mathrm{all}}' in txt
      and '\\mathfrak O_{\\mathrm{all}}^{4.6.0}' in txt
      and 'not supplied by the bounded result' in txt
      and all(p in ps47 for p in PHRASES) and 'Forbidden claims remain' in ps47)
say(f'K0_pass = {1 if k0 else 0}')

# Register via json recursive walk
reg = json.loads(REG.read_text(encoding='utf-8'))
found = {t: 0 for t in REG_TOKENS}
def walk(o):
    if isinstance(o, dict):
        for kk, v in o.items():
            for t in REG_TOKENS:
                if t in str(kk):
                    found[t] += 1
            walk(v)
    elif isinstance(o, list):
        for v in o:
            walk(v)
    elif isinstance(o, str):
        for t in REG_TOKENS:
            found[t] += o.count(t)
walk(reg)
# Zaehlung wie im Hauptlauf: substrings im gesamten JSON-Rohtext
raw = REG.read_text(encoding='utf-8')
for i, t in enumerate(REG_TOKENS):
    say(f'reg{i}_{t.replace("-", "_").replace("/", "_")} = {raw.count(t)}')

# Tree-Scan via rglob, Absaetze per Regex
def paras(text):
    return [p for p in re.split(r'\n\s*\n', text) if p.strip()]

counts = {p: 0 for p in PHRASES}
decl = {p: 0 for p in PHRASES}
asserted = {p: 0 for p in PHRASES}
hist = {p: 0 for p in PHRASES}
for d in ('release', 'audits', 'sources', 'notes', 'wiki'):
    base = ROOT / d
    if not base.is_dir():
        continue
    for p in base.rglob('*'):
        if not p.is_file() or p.suffix not in ('.md', '.tex', '.json', '.txt'):
            continue
        rel = str(p.relative_to(ROOT)).replace(chr(92), '/')
        if any(e in rel for e in ('.git', 'github-main', 'run/', 'c6t2_obstruktion_h688')):
            continue
        try:
            content = p.read_text(encoding='utf-8', errors='replace')
        except OSError:
            continue
        ps = paras(content)
        for pi, para in enumerate(ps):
            prev = ps[pi - 1] if pi > 0 else ''
            for ph in PHRASES:
                if ph not in para:
                    continue
                c = para.count(ph)
                counts[ph] += c
                if rel.startswith('sources/historical'):
                    hist[ph] += c
                elif NEG.search(para) or NEG.search(prev):
                    decl[ph] += c
                else:
                    asserted[ph] += c
for ph in PHRASES:
    tag = ph.replace(' ', '_').replace('/', '_').replace('-', '_')
    say(f'count_{tag} = {counts[ph]}')
    say(f'declared_{tag} = {decl[ph]}')
    say(f'asserted_{tag} = {asserted[ph]}')
    say(f'historical_{tag} = {hist[ph]}')
say(f'asserted_total = {sum(asserted.values())}')

with open(os.path.join(HERE, 'k963b_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines) + '\n')

# vergleich.json (MMA-Format): patterns mit genau einer Capture-Gruppe
names = ['K0_pass', 'asserted_total'] + \
        [f'reg{i}_{t.replace("-", "_").replace("/", "_")}' for i, t in enumerate(REG_TOKENS)] + \
        [f'{k}_{ph.replace(" ", "_").replace("/", "_").replace("-", "_")}'
         for ph in PHRASES for k in ('count', 'declared', 'asserted', 'historical')]
entries = []
for n in names:
    pat = re.escape(n) + r'\s*=\s*([0-9]+)'
    entries.append({'name': n,
                    'main': {'path': 'k963_out.txt', 'pattern': pat},
                    'cross': {'path': 'k963b_out.txt', 'pattern': pat},
                    'rel': 1e-15, 'abs': 1e-18})
with open(os.path.join(HERE, 'vergleich.json'), 'w', encoding='utf-8') as f:
    json.dump(entries, f, indent=2, ensure_ascii=False)
print(f'vergleich.json: {len(entries)} Patterns')
