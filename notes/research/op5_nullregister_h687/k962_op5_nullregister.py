#!/usr/bin/env python3
# k962: H687 — OP5-Nullregister-Audit (L_unr, B_HC/MM, R_HS4, D_HS5), Issue #12.
# Vorab: Vorab_H687_OP5_Nullregister.md (Commit 696ed974, vor der Rechnung).
# Audit-Scan (kein Modelllauf). Gegenprobe: k962b_gegenprobe.py.
import json, os, glob

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REG = os.path.join(ROOT, 'qam', 'recipes', 'data', 'register_v5_16_0.json')

KEYS = ['L_unr', 'B_HC/MM', 'R_HS4', 'D_HS5']
SCAN_DIRS = ['release', 'audits', 'sources', 'notes', 'wiki']
EXCLUDE_PARTS = ('.git', 'github-main', 'run' + os.sep, 'op5_nullregister_h687')

out = []
def say(s):
    out.append(s); print(s, flush=True)

def norm(p):
    return os.path.relpath(p, ROOT).replace(chr(92), '/')

def scan_tree():
    hits = {k: [] for k in KEYS}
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
                        for i, ln in enumerate(f, 1):
                            for k in KEYS:
                                if k in ln:
                                    hits[k].append((norm(p), i, ln.strip()[:160]))
                except OSError:
                    pass
    return hits

# K0: v4.8.0-Scope-Lock (Keys dort als LaTeX-Tokens unr/HS4/HS5/HC-MM)
say('== K0: v4.8.0-Scope-Lock ==')
cand = glob.glob(os.path.join(ROOT, 'release', 'v4.8.0', '*.tex'))
src48 = cand[0] if cand else None
k0 = {'v48_exists': src48 is not None and os.path.exists(src48)}
if k0['v48_exists']:
    txt = open(src48, encoding='utf-8', errors='replace').read()
    k0['all_keys_in_v48'] = all(t in txt for t in ('unr', 'HS4', 'HS5', 'HC/MM'))
    say(f'  v4.8.0-Quelle {os.path.basename(src48)}; Key-Tokens (unr/HS4/HS5/HC-MM) alle darin: {k0["all_keys_in_v48"]}')
k0_pass = all(k0.values())
say(f'K0 PASS={k0_pass}')

# H687a: Register-Scan
say('== H687a: Register v5.16.0 ==')
reg_raw = open(REG, encoding='utf-8').read()
reg_counts = {k: reg_raw.count(k) for k in KEYS}
for k, c in reg_counts.items():
    say(f'  {k}: {c} Vorkommen im Register')
h687a_zero = all(c == 0 for c in reg_counts.values())
say(f'H687a: Keys als Register-Zeilen: {"keine" if h687a_zero else "siehe oben"}')

# H687b: Belege
say('== H687b: Fundstellen der Null-Annahmen ==')
hits = scan_tree()
summary = {}
for k in KEYS:
    hs = hits[k]
    declared = [h for h in hs if h[0].startswith(('release/', 'audits/'))]
    # nachgewiesener Nullwert: notes/-Fundstelle mit expliziter Null-Aussage zum Key
    proven = [h for h in hs if h[0].startswith('notes/') and (k + ' = 0') in h[2]]
    summary[k] = {'total': len(hs), 'declared': len(declared), 'proven': len(proven)}
    say(f'  {k}: {len(hs)} Fundstellen, {len(declared)} deklariert (release/audits), {len(proven)} nachgewiesene Nullwerte (notes/)')
    for h in hs[:2]:
        say(f'    z.B. {h[0]}:{h[1]}: {h[2][:100]}')

# H687c: offene Erweiterungen
say('== H687c: offene Erweiterungen ==')
ext = ['global/all-readout closure jenseits der deklarierten Grammatik',
       'Nullregister als nachgewiesene Nullwerte statt Annahmen',
       'H96 Paarstabilitaet / native Kerndynamik (offen lt. Wiki OP5)',
       'jede Erweiterung braucht Beweis + Gegenkontrollen + Review (Issue #12)']
for e in ext:
    say(f'  - {e}')

say('== key values ==')
say(f'K0_pass = {k0_pass}')
say(f'H687a_all_zero_in_register = {h687a_zero}')
for k in KEYS:
    kk = k.replace('/', '_')
    say(f'count_{kk} = {summary[k]["total"]}')
    say(f'declared_{kk} = {summary[k]["declared"]}')
    say(f'proven_{kk} = {summary[k]["proven"]}')

with open(os.path.join(HERE, 'k962_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
daten = {'K0': k0, 'H687a': reg_counts, 'H687b': summary, 'H687c': ext}
with open(os.path.join(HERE, 'k962_daten.json'), 'w', encoding='utf-8') as f:
    json.dump(daten, f, indent=2, ensure_ascii=False)
