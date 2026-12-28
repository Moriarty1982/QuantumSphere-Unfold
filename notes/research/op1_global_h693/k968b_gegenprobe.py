#!/usr/bin/env python3
# k968b: Gegenprobe zu k968 (H693) — UNABHAENGIGE Implementierung (mpmath, anderer
# Kandidatenaufbau: nur Token-Paare ohne vals, plus vals via anderer Traversale/Sortierung).
# Wolfram-Teil (WA-API, da lokale Engine nicht aktiviert): eps, K-Variante, eps-Rekon — siehe k968b_wa_out.txt.
import json, math, os, re
from mpmath import mp, mpf, atanh as mp_atanh, acosh as mp_acosh, cosh as mp_cosh

mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REG = os.path.join(ROOT, 'qam', 'recipes', 'data', 'register_v5_16_0.json')
TOL = mpf('5e-8')

out = []
def say(s):
    out.append(s); print(s, flush=True)

reg = json.load(open(REG, encoding='utf-8'))
raw = open(REG, encoding='utf-8').read()
entries = reg.get('entries', [])
deps = reg.get('dependencies', {})
ms = reg.get('model_state', [])

# K0 (andere Traversale: rekursiv via json-String-Suche nach set-Items)
set_items_n = sum(len(b.get('set', [])) for b in deps.values() if isinstance(b.get('set', []), list))
BETA_TOKENS = ('counting', 'beta_sym', 's2', 'postulate j', 'casimir', 'weight 2', 'area')
all_set = set()
def dep_keys(e):
    d = e.get('depends_on', '')
    if isinstance(d, list):
        return [str(x) for x in d]
    return [p.strip() for p in re.split(r'[,;]', str(d)) if p.strip()]
for e in entries:
    for k in dep_keys(e):
        if k in deps:
            all_set.update(deps[k].get('set', []) or [])
load_bearing = sorted(s for s in all_set if any(t in s.lower() for t in BETA_TOKENS))
k0 = {'entries_27': len(entries) == 27, 'blocks_15': len(deps) == 15,
      'model_state_21': len(ms) == 21, 'set_items_44': set_items_n == 44,
      'LB_7': len(load_bearing) == 7, 'beta_sym_token': 'beta_sym=0.5494056410' in raw}
say('== K0 =='); say(f'  {k0}'); say(f'K0_pass = {1 if all(k0.values()) else 0}')
say(f'n_load_bearing = {len(load_bearing)}')

# vals via anderer Traversale (Regex ueber Rohtext)
NUM = re.compile(r'[0-9]+(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?')
vals = sorted(set(mpf(m.group(0)) for m in NUM.finditer(raw)))
say(f'n_vals = {len(vals)}')

beta = mpf('0.54940564097452899867')
gammaL = mp_cosh(2 * mp_atanh(beta))
gammaM = 2 * mpf('0.118766478982960')
tokens = [beta, mpf('0.5494056410'), mpf(2)/3, mp_atanh(beta), beta**2, gammaL, gammaM, mp.log(3), mp.pi/4, mpf('0.5')]

# Kandidaten: NUR Token-Paare + Token-Abbildungen + vals (andere Struktur als k968: keine vals in Paaren)
cands = set(vals) | set(tokens)
for a in tokens:
    for b in tokens:
        if b != 0:
            cands |= {a + b, a - b, a * b, a / b}
    cands |= {2 * a, a / 2, a * a, mp.sqrt(abs(a))}
cands = sorted(cands)
say(f'n_cands = {len(cands)}')

targets = {'beta_sym_voll': beta, 'K_2_3': mpf(2)/3, 'eps': mp_atanh(beta), 'beta_sq': beta**2, 'gamma_M': gammaM}
shifts = [mpf(0), mpf('0.5'), mpf('-0.5')]
say('== Treffer (TOL 5e-8, mpmath) ==')
hits = {}
for tname, tv in targets.items():
    n = 0
    for c in cands:
        for sh in shifts:
            if abs(c + sh - tv) <= TOL:
                n += 1
    hits[tname] = n
    say(f'  hits[{tname}] = {n}')

# H693b K-Varianten
js = [mpf(1)/2, 1, mpf(3)/2]; js2 = js + [mpf(1)/2]
def kv(js_):
    sj = sum(js_); sjj = sum(j * (j + 1) for j in js_)
    return [sj * sj / (2 * sjj), sj * sj / sjj]
kVars = kv(js) + kv(js2)
k_follows = any(abs(v - mpf(2)/3) <= TOL for v in kVars)
say('== K-Varianten =='); say(f'  kVars = {[str(v)[:20] for v in kVars]}')
say(f'k_follows_from_H683 = {1 if k_follows else 0}')

# H693c eps-Rekonstruktion
eps_recon = mp_acosh(gammaL) / 2
eps_ident = abs(eps_recon - mp_atanh(beta)) < mpf('1e-40')
say(f'eps_recon_ident = {1 if eps_ident else 0}  (eps={mp.nstr(mp_atanh(beta), 20)})')

say('== key values ==')
say(f'K0_pass = {1 if all(k0.values()) else 0}')
say(f'n_load_bearing = {len(load_bearing)}')
say(f'n_cands = {len(cands)}')
for t, n in hits.items():
    say(f'hits[{t!r}] = {n}')
say(f'k_follows_from_H683 = {1 if k_follows else 0}')
say(f'eps_recon_ident = {1 if eps_ident else 0}')

with open(os.path.join(HERE, 'k968b_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
daten = {'K0': k0, 'n_load_bearing': len(load_bearing), 'n_cands': len(cands),
         'hits': hits, 'k_follows_from_H683': bool(k_follows), 'eps_recon_ident': bool(eps_ident)}
with open(os.path.join(HERE, 'k968b_daten.json'), 'w', encoding='utf-8') as f:
    json.dump(daten, f, indent=2)
