#!/usr/bin/env python3
# k968: H693 — OP1 global: Restdefekt-Elimination der 7 load-bearing set-Items, v5-r208.
# Vorab: Vorab_H693_OP1_Global.md (Commit 8676e793, vor der Rechnung).
# Audit/Scan (kein Modelllauf). Gegenprobe: k968b_gegenprobe.wl (Wolfram).
import json, math, os, re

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

# ---- K0: Register + 7 LB-Items (k967-Logik) ----
say('== K0: Kontrollen ==')
set_items_n = sum(len(b.get('set', [])) for b in deps.values() if isinstance(b.get('set', []), list))
BETA_TOKENS = ('counting', 'beta_sym', 'S2', 'postulate J', 'Casimir', 'weight 2', 'area')
def dep_keys(e):
    d = e.get('depends_on', '')
    if isinstance(d, list):
        return [str(x) for x in d]
    return [p.strip() for p in re.split(r'[,;]', str(d)) if p.strip()]
def is_beta_related(item):
    s = item.lower()
    return any(t.lower() in s for t in BETA_TOKENS)
graph = {}
for e in entries:
    ks = dep_keys(e)
    sets = []
    for k in ks:
        if k in deps:
            sets.extend(deps[k].get('set', []) or [])
    graph[e['id']] = sorted(set(sets))
all_set = sorted({s for g in graph.values() for s in g})
load_bearing = sorted({s for s in all_set if is_beta_related(s)})
k0 = {'entries_27': len(entries) == 27, 'blocks_15': len(deps) == 15,
      'model_state_21': len(ms) == 21, 'set_items_44': set_items_n == 44,
      'LB_7': len(load_bearing) == 7,
      'beta_sym_token': 'beta_sym=0.5494056410' in raw}
for k, v in k0.items():
    say(f'  {k}: {v}')
k0_pass = all(k0.values())
say(f'K0_pass = {1 if k0_pass else 0}')
say('  LB-Items:')
for s in load_bearing:
    say(f'    LB: {s[:110]}')

# ---- Floats + Tokens ----
vals = []
def walk(o):
    if isinstance(o, dict):
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
    elif isinstance(o, bool):
        return
    elif isinstance(o, (int, float)):
        vals.append(float(o))
    elif isinstance(o, str):
        try: vals.append(float(o))
        except ValueError:
            for m in NUM.finditer(o): vals.append(float(m.group(0)))
walk(reg)
BETA = 0.54940564097452899867          # beta_pair_voll / beta_sym_voll (H683)
BS10 = 0.5494056410                    # beta_sym Token (10-stellig)
GAMMA_L = math.cosh(2 * math.atanh(BETA))   # 1.8646998...
GAMMA_M = 2 * 0.118766478982960        # gamma_M/2 aus H685 -> gamma_M
tokens = {
    'beta_sym_voll': BETA, 'beta_sym_10': BS10, 'K_2_3': 2/3,
    'eps_artanh_beta': math.atanh(BETA), 'beta_sq': BETA * BETA,
    'gamma_L': GAMMA_L, 'gamma_M': GAMMA_M, 'ln3': math.log(3),
    'pi_4': math.pi / 4, 'half': 0.5,
}
say('== Tokens ==')
for k, v in tokens.items():
    say(f'  {k} = {v!r}')

# ---- H693a: Kandidaten-Scan gegen die LB-Zielwerte ----
say('== H693a: Kandidaten-Elimination (Shifts 0, +/-1/2, TOL 5e-8) ==')
# Kandidaten: alle Register-Floats + Tokens + einfache Token-Kombinationen
cands = list(dict.fromkeys(vals)) + list(tokens.values())
for a in tokens.values():
    for b in tokens.values():
        if b != 0:
            cands += [a + b, a - b, a * b, a / b]
    cands += [2 * a, a / 2, a * a, math.sqrt(abs(a))]
cands = list(dict.fromkeys(cands))
say(f'  Kandidaten gesamt: {len(cands)} (Floats {len(vals)} + Tokens {len(tokens)} + Kombis)')

targets = {
    'beta_sym_voll (S2/counting)': BETA,
    'K=2/3 (postulate J)': 2/3,
    'epsilon=artanh(beta_sym) (H46)': math.atanh(BETA),
    '|U_e2|^2=beta_sym^2 (reading)': BETA * BETA,
    'gamma_M (counting rule)': GAMMA_M,
}
SHIFTS = (0.0, 0.5, -0.5)
hits = {}
for tname, tv in targets.items():
    th = []
    for c in cands:
        for sh in SHIFTS:
            if abs(c + sh - tv) <= TOL:
                th.append((c, sh))
    hits[tname] = th
    say(f'  Ziel {tname} = {tv!r}: {len(th)} Treffer')
    for c, sh in th[:6]:
        say(f'    Treffer Kandidat={c!r} shift={sh} |d|={abs(c + sh - tv):.3e}')

# ---- H693b: Struktur-Check K=2/3 aus H683-Zutaten (Casimir j(j+1), Gewicht 2, j0=1/2) ----
say('== H693b: Struktur-Check K=2/3 (postulate J) ==')
# H683: Zählregel gezwungen via (a) Casimir J^2=j(j+1), (b) Gewicht 2 auf 2-dim Kern,
# (c) Bit j0=1/2. Frage: folgt K=2/3 daraus ohne gesetztes Vorzeichen?
# Koide-artige Varianten mit j in {1/2,1,3/2} (Casimir j(j+1)) und Gewicht 2:
variants = {}
js = [0.5, 1.0, 1.5]
sj = sum(js); sjj = sum(j * (j + 1) for j in js)
variants['K=(sum j)^2/(2 sum j(j+1))'] = sj * sj / (2 * sjj)
variants['K=(sum j)^2/(sum j(j+1))'] = sj * sj / sjj
# mit Gewicht 2 auf Kern (j=1/2 doppelt):
js2 = [0.5, 0.5, 1.0, 1.5]
sj2 = sum(js2); sjj2 = sum(j * (j + 1) for j in js2)
variants['K gewichtet (sum j)^2/(2 sum j(j+1))'] = sj2 * sj2 / (2 * sjj2)
variants['K gewichtet (sum j)^2/(sum j(j+1))'] = sj2 * sj2 / sjj2
for k, v in variants.items():
    say(f'  {k} = {v!r}  |d zu 2/3| = {abs(v - 2/3):.3e}  Treffer(5e-8): {abs(v - 2/3) <= TOL}')
k_follows = any(abs(v - 2/3) <= TOL for v in variants.values())
say(f'  K=2/3 folgt aus H683-Zutaten ohne Vorzeichenwahl: {k_follows}')
say('  H386/H475/H476: Kernprojektor-Wahl (Seite des Lichtrands) bleibt gesetzt -> Vorzeichen gesetzt.')

# ---- H693c: beta-Readings (H46 epsilon, |U_e2|^2) ----
say('== H693c: beta-Readings ==')
# epsilon = artanh(beta_sym) ist Rapiditaet R->M, Definition aus H45/H134 (Maske exp(eps W)):
# das ist die Ablesung selbst, keine Herleitung von beta_sym. Pruefe Kandidaten-Scan (oben) + 
# ob artanh(beta_sym) aus gamma_L = cosh(2 eta) rekonstruierbar ist (Identitaet, kein Zusatz):
eps_check = 0.5 * math.acosh(tokens['gamma_L'])
say(f'  Rekonstruktion eps aus gamma_L: 0.5*acosh(gamma_L) = {eps_check!r}, |d| zu artanh(beta) = {abs(eps_check - math.atanh(BETA)):.3e} (Identitaet cosh(2e)=cosh(2 atanh b))')
say(f'  H693c Kandidaten-Treffer fuer eps und beta^2 siehe H693a.')

# ---- H693d: negative Kontrolle ----
say('== H693d: negative Kontrolle ==')
self_hits = {t: sum(1 for c, sh in th if sh == 0.0 and abs(c - tv) <= TOL) for t, th in hits.items() for tv in [targets[t]]}
for t, n in self_hits.items():
    say(f'  Ziel {t}: Treffer bei shift=0 innerhalb 5e-8: {n} (nur Token selbst erwartet)')
n_shift_hits = {t: sum(1 for c, sh in th if sh != 0.0) for t, th in hits.items()}
for t, n in n_shift_hits.items():
    say(f'  Ziel {t}: Treffer bei shift +/-1/2: {n}')

# ---- key values ----
say('== key values ==')
say(f'K0_pass = {1 if k0_pass else 0}')
say(f'n_load_bearing = {len(load_bearing)}')
say(f'n_cands = {len(cands)}')
for t in targets:
    say(f'hits[{t!r}] = {len(hits[t])}')
say(f'k_follows_from_H683 = {1 if k_follows else 0}')
say(f'eps_recon_ident = {1 if abs(eps_check - math.atanh(BETA)) < 1e-12 else 0}')

with open(os.path.join(HERE, 'k968_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
daten = {
    'K0': k0, 'load_bearing': load_bearing,
    'targets': targets, 'hits': {k: [[c, sh] for c, sh in v] for k, v in hits.items()},
    'n_cands': len(cands), 'K_variants': variants, 'k_follows_from_H683': k_follows,
    'eps_recon_ident': abs(eps_check - math.atanh(BETA)) < 1e-12,
    'shift_hits': n_shift_hits,
}
with open(os.path.join(HERE, 'k968_daten.json'), 'w', encoding='utf-8') as f:
    json.dump(daten, f, indent=2, ensure_ascii=False)
