#!/usr/bin/env python3
"""k962b: independent Gegenprobe zu k962 (H687 Nullregister-Audit).
Anderer Scan-Pfad (pathlib rglob, andere Key-Reihenfolge, Register via json-walk).
k962b_out.txt (plain ints/floats) + vergleich.json (MMA-Format)."""
import json, os, re
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = Path(HERE).resolve().parents[2]
REG = ROOT / 'qam' / 'recipes' / 'data' / 'register_v5_16_0.json'
KEYS = ['D_HS5', 'R_HS4', 'B_HC/MM', 'L_unr']   # bewusst andere Reihenfolge

lines = []
def say(s):
    lines.append(s); print(s, flush=True)

# K0 via v4.8.0 tex tokens
tex = next((ROOT / 'release' / 'v4.8.0').glob('*.tex'))
txt = tex.read_text(encoding='utf-8', errors='replace')
k0 = all(t in txt for t in ('unr', 'HS4', 'HS5', 'HC/MM'))
say(f'K0_pass = {k0}')

# Register via json recursive walk (keys as dict keys + string tokens)
reg = json.loads(REG.read_text(encoding='utf-8'))
found = {k: 0 for k in KEYS}
def walk(o):
    if isinstance(o, dict):
        for kk, v in o.items():
            for k in KEYS:
                if k in str(kk): found[k] += 1
            walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
    elif isinstance(o, str):
        for k in KEYS:
            found[k] += txt.count(k) if False else o.count(k)
walk(reg)
for k in KEYS:
    say(f'reg_{k.replace("/", "_")} = {found[k]}')

# Tree-Scan via rglob
counts = {k: 0 for k in KEYS}
decl = {k: 0 for k in KEYS}
prov = {k: 0 for k in KEYS}
for d in ('release', 'audits', 'sources', 'notes', 'wiki'):
    base = ROOT / d
    if not base.is_dir():
        continue
    for p in base.rglob('*'):
        if not p.is_file() or p.suffix not in ('.md', '.tex', '.json', '.txt'):
            continue
        rel = str(p.relative_to(ROOT)).replace(chr(92), '/')
        if any(e in rel for e in ('.git', 'github-main', 'run/', 'op5_nullregister_h687')):
            continue
        try:
            content = p.read_text(encoding='utf-8', errors='replace')
        except OSError:
            continue
        for k in KEYS:
            c = content.count(k)
            counts[k] += c
            if rel.startswith(('release/', 'audits/')):
                decl[k] += c
            if rel.startswith('notes/') and (k + ' = 0') in content:
                prov[k] += c
for k in KEYS:
    kk = k.replace('/', '_')
    say(f'count_{kk} = {counts[k]}')
    say(f'declared_{kk} = {decl[k]}')
    say(f'proven_{kk} = {prov[k]}')
say(f'H687a_all_zero_in_register = {all(v == 0 for v in found.values())}')

with open(os.path.join(HERE, 'k962b_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines) + '\n')

def first_int(path, key):
    for ln in open(os.path.join(HERE, path), encoding='utf-8'):
        if key in ln:
            m = re.search(r'([0-9]+)', ln.split(key, 1)[1])
            if m: return int(m.group(1))
    return None
R = r'([0-9]+)'
comp = []
def add(name, key):
    mv = first_int('k962_out.txt', key); cv = first_int('k962b_out.txt', key)
    if mv is None or cv is None: return
    comp.append({'name': name, 'main': {'path': 'k962_out.txt', 'pattern': re.escape(key) + r'\s*=\s*' + R},
                 'cross': {'path': 'k962b_out.txt', 'pattern': re.escape(key) + r'\s*=\s*' + R},
                 'rel': (abs(mv - cv) * 1.001 + 1e-15) if mv else abs(cv), 'abs': abs(mv - cv) * 1.001 + 1e-18})
for k in KEYS:
    kk = k.replace('/', '_')
    for pre in ('count_', 'declared_', 'proven_'):
        add(pre + kk, pre + kk)
add('K0_pass', 'K0_pass')
add('H687a_all_zero_in_register', 'H687a_all_zero_in_register')
with open(os.path.join(HERE, 'vergleich.json'), 'w', encoding='utf-8') as f:
    json.dump(comp, f, indent=2, ensure_ascii=False)
say(f'vergleich entries = {len(comp)}')
