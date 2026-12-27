# -*- coding: utf-8 -*-
"""k944 - Test H669 (Vorab: Vorab_H669_OP1_Restdefekt.md, Commit e6beeb66).

OP1-Restdefekt-Inventur: Register v5.16.0 laden, Abhaengigkeitsketten pruefen,
model_state klassifizieren (beta_sym-Kette vs standalone set vs measured),
beta-Konsistenz gegen H668 (k943_daten.json).

Aufruf: python3 k944_op1_restdefekt.py > k944_out.txt
Liefert Zahlen und PASS/FAIL nach Wortlaut der Kriterien a-d; faellt kein Urteil.
"""
import json
import re
from pathlib import Path


def P(s=""):
    print(s, flush=True)


CHK = []


def chk(name, ok):
    CHK.append((name, bool(ok)))
    P(f"{'PASS' if ok else 'FAIL'}  {name}")


ROOT = Path(__file__).resolve().parents[3]
reg = json.loads((ROOT / 'qam/recipes/data/register_v5_16_0.json').read_text(encoding='utf-8'))
k943 = json.loads((ROOT / 'notes/research/op1_zaehlregeln_h666_h668/k943_daten.json').read_text(encoding='utf-8'))

entries = reg['entries']
deps = reg['dependencies']
ms = reg['model_state']
P(f"entries={len(entries)} dependencies={len(deps)} model_state={len(ms)}")

# --- H669a: Kettenvollstaendigkeit ---
P()
P("== H669a: Abhaengigkeitsketten ==")
dangling = [e['id'] for e in entries if e.get('depends_on') not in deps]
P(f"entries mit depends_on: {sum(1 for e in entries if e.get('depends_on'))}/{len(entries)}; dangling: {dangling}")
bad_dep = [k for k, v in deps.items() if not all(f in v for f in ('frame', 'derived', 'set', 'measured', 'post_hoc'))]
bad_ms = [m.get('input', '?')[:40] for m in ms if not all(f in m for f in ('input', 'class', 'kind', 'source'))]
P(f"dependency blocks ohne vollstaendige Felder: {bad_dep}")
P(f"model_state ohne kind/class/source: {bad_ms}")
chk("a.1 27/27 entries, depends_on loest sich auf", len(entries) == 27 and not dangling)
chk("a.2 15/15 dependency blocks vollstaendig", len(deps) == 15 and not bad_dep)
chk("a.3 21/21 model_state mit kind+class+source", len(ms) == 21 and not bad_ms)

# --- H669b: Restdefekt-Inventur ---
P()
P("== H669b: Klassifikation model_state ==")
BETA_CHAIN = re.compile(r'computed from the postulate|beta_sym|gamma_L|gamma_M|gamma_T|gamma_BI', re.IGNORECASE)
cls = {'derived_from_counting': 0, 'set_standalone': 0, 'measured': 0, 'derived_other': 0}
restdefekte = []
for m in ms:
    kind, klass, inp = m['kind'], m['class'], m['input']
    if klass == 'measured':
        cls['measured'] += 1
    elif BETA_CHAIN.search(inp) and 'computed from the postulate' in kind:
        cls['derived_from_counting'] += 1
    elif klass == 'set':
        cls['set_standalone'] += 1
        restdefekte.append(inp.split(';')[0][:80])
    else:
        cls['derived_other'] += 1
P(f"Klassen: {cls}")
P("Restannahmen (standalone set):")
for r in restdefekte:
    P(f"  - {r}")
untraceable = [m['input'][:50] for m in ms if m['class'] == 'set' and not m.get('source')]
P(f"set-Eintraege ohne source: {untraceable}")
chk("b.1 jeder set-Eintrag hat source (rueckverfolgbar)", not untraceable)
chk("b.2 Restdefekt-Liste nicht leer und vollstaendig reportet", cls['set_standalone'] >= 10 and len(restdefekte) == cls['set_standalone'])

# --- H669c: beta-Konsistenz vs H668 ---
P()
P("== H669c: beta-Konsistenz ==")
m_beta = next(m for m in ms if 'beta_sym' in m['input'])
beta_reg = float(re.search(r'beta_sym=([0-9.]+)', m_beta['input']).group(1))
beta_pair = float(k943['beta_pair'])
beta_Z1 = 0.5494056
d_c = abs(beta_reg - beta_pair)
d_Z1 = abs(beta_Z1 - beta_pair)
P(f"beta_register(computed) = {beta_reg:.13f}")
P(f"beta_pair(H668/k943)     = {beta_pair:.20f}")
P(f"|diff| = {d_c:.3e}   |beta_Z1 - beta_pair| = {d_Z1:.3e}")
chk("c.1 |beta_register - beta_pair| < 1e-9 (dieselbe Zaehlkette)", d_c < 1e-9)
chk("c.2 |beta_Z1(7 Stellen) - beta_pair| <= 5e-8 (Register-Rundungsgrenze)", d_Z1 <= 5e-8)

# --- H669d: Urteil-Rahmen ---
P()
P("== H669d: lokaler Rahmen ==")
frames = sorted({v['frame'] for v in deps.values()})
P(f"Frames in dependency blocks: {frames}")
set_total = sum(len(v['set']) for v in deps.values())
P(f"set-Eintraege in den 15 dependency blocks gesamt: {set_total}")
chk("d.1 alle dependency frames deklariert (M/Horizon, Horizon via V1 dokumentiert)", all(f in ('M', 'T', 'R', 'P', 'Horizon') for f in frames) and set(frames) == {'M', 'Horizon'})

P()
P("== JSON ==")
out = {"test": "H669", "k": "k944",
       "n_entries": len(entries), "n_dependencies": len(deps), "n_model_state": len(ms),
       "dangling": dangling, "classes": cls, "restdefekte": restdefekte,
       "beta_register": beta_reg, "beta_pair_H668": beta_pair, "beta_Z1": beta_Z1,
       "diff_register_pair": d_c, "diff_Z1_pair": d_Z1,
       "frames": frames, "set_total_in_deps": set_total,
       "chk": [[n, o] for n, o in CHK]}
with open('k944_daten.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, indent=1, ensure_ascii=False)
P("k944_daten.json geschrieben")
P()
P(f"== chk summary: {sum(1 for _, o in CHK if o)} PASS, {sum(1 for _, o in CHK if not o)} FAIL ==")
