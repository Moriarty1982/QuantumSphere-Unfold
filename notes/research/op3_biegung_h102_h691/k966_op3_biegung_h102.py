#!/usr/bin/env python3
# k966: H691 — OP3 #131: Biegung-Dictionary (pi/4-2/3 vs Register + Kombis)
# + H102-Blindcheck (interim vs PDG 2026). v5-r206.
# Vorab: Vorab_H691_OP3_Biegung_H102.md (Commit 599e21c3, vor der Rechnung).
# Hauptlauf (mpmath 40). Gegenprobe: k966b_gegenprobe.py.
import json, os, re
from mpmath import mp, mpf, sqrt, pi, log

mp.dps = 40
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REG = os.path.join(ROOT, 'qam', 'recipes', 'data', 'register_v5_16_0.json')

TOL = mpf("5e-8")
B = pi / 4 - mpf(2) / 3                      # Biegung / Kerngrösse = 0.1187314967...
M_TAU_PDG = mpf("1776.86"); M_TAU_PDG_S = mpf("0.12")   # PDG (data of record, sources/parts/03)
H102_PRED = mpf("1777.134")                   # register entry H102-mtau (fixed 2026-11-13)
KOIDE_PRED = mpf("1776.969")                  # register entry H227-mtau-koide
NUM = re.compile(r'[0-9]+(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?')

out = []
def say(s):
    out.append(s); print(s, flush=True)

reg = json.load(open(REG, encoding='utf-8'))
raw = open(REG, encoding='utf-8').read()

# K0
say('== K0: Kontrollen ==')
h102 = [e for e in reg.get('entries', []) if e.get('id') == 'H102-mtau']
k0 = {'register_loads': len(reg.get('entries', [])) == 27,
      'h102_present': len(h102) == 1 and h102[0]['prediction']['value'] == '1777.134',
      'gamma_tokens': all(t in raw for t in ('gamma_L', 'gamma_M', 'beta_sym'))}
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
pure = []
def walk2(o):
    if isinstance(o, dict):
        for v in o.values(): walk2(v)
    elif isinstance(o, list):
        for v in o: walk2(v)
    elif isinstance(o, bool):
        return
    elif isinstance(o, (int, float)): pure.append(float(o))
    elif isinstance(o, str):
        try: pure.append(float(o))
        except ValueError: pass
walk2(reg)
k0['n_pure_floats'] = len(pure)
k0['values_ok'] = len(pure) == 83
# gamma tokens from model_state input strings
gM = gL = gT = gP = bs = None
for m in reg.get('model_state', []):
    inp = str(m.get('input', ''))
    for name, pat in (('beta_sym', r'beta_sym=([0-9.]+)'), ('gamma_L', r'gamma_L=([0-9.]+)'),
                      ('gamma_M', r'gamma_M=(?:gamma_BI=)?([0-9.eE+-]+?)(?:[,;"]|$)'), ('gamma_T', r'gamma_T=([0-9.eE+-]+?)(?:[,;"]|$)'),
                      ('gamma_P', r'gamma_P=([0-9.eE+-]+?)(?:[,;"]|$)')):
        mm = re.search(pat, inp)
        if mm:
            if name == 'beta_sym': bs = mpf(mm.group(1))
            elif name == 'gamma_L': gL = mpf(mm.group(1))
            elif name == 'gamma_M': gM = mpf(mm.group(1))
            elif name == 'gamma_T': gT = mpf(mm.group(1))
            elif name == 'gamma_P': gP = mpf(mm.group(1))
if gT is None:
    gT = log(2) / (pi * sqrt(3))
k0['gamma_extracted'] = None not in (gM, gL, bs)
say(f'  entries=27: {k0["register_loads"]}, H102=1777.134: {k0["h102_present"]}, pure floats: {len(pure)}')
say(f'  beta_sym={bs}, gamma_M={mp.nstr(gM, 12) if gM else None}, gamma_L={mp.nstr(gL, 12) if gL else None}, gamma_T={mp.nstr(gT, 12)}, gamma_P={mp.nstr(gP, 12) if gP else None}')
k0_pass = all(k0.values())
say(f'K0_pass = {1 if k0_pass else 0}')

# H691a: Biegung-Dictionary
say('== H691a: Biegung b = pi/4 - 2/3 vs Register + Kombis ==')
say(f'b = {mp.nstr(B, 20)}')
combos = {}
if None not in (gM, gL, bs):
    combos = {
        'gamma_M/2': gM / 2, 'gamma_T': gT, 'gamma_P': gP if gP else None,
        'gamma_M*gamma_T': gM * gT, '1-beta_sym': 1 - bs, 'beta_sym-1/2': bs - mpf('0.5'),
        'gamma_L-pi/4': gL - pi / 4, 'gamma_M*(1-beta_sym)': gM * (1 - bs),
        'gamma_T/2': gT / 2, 'pi/4-2/3=gamma_M/2?': gM / 2,
    }
    combos = {k: v for k, v in combos.items() if v is not None}
allv = [(f'reg[{i}]', mpf(repr(v))) for i, v in enumerate(vals)]
for name, c in combos.items():
    allv.append((f'combo:{name}', c))
hits = []
dmin = (None, mpf('1e300'))
for name, v in allv:
    d = abs(v - B)
    if d < dmin[1]: dmin = (name, d)
    if d <= TOL: hits.append((name, v, d))
say(f'  gescannt: {len(allv)} Werte (83 pure + Tokens + {len(combos)} Kombis); Treffer(<=5e-8): {len(hits)}')
say(f'  min|d| = {mp.nstr(dmin[1], 8)} bei {dmin[0]}')
for h in hits[:8]:
    say(f'    HIT {h[0]} v={mp.nstr(h[1], 15)} d={mp.nstr(h[2], 4)}')
# H685-Recheck gamma_M/2
if gM is not None:
    say(f'  Recheck H685: |b - gamma_M/2| = {mp.nstr(abs(B - gM / 2), 8)} (H685: 3,498e-5)')

# H691b: H102 interim blind check
say('== H691b: H102-Blindcheck (interim vs PDG 2026) ==')
z_h102 = (H102_PRED - M_TAU_PDG) / M_TAU_PDG_S
z_koide = (KOIDE_PRED - M_TAU_PDG) / M_TAU_PDG_S
say(f'  H102: pred 1777.134 vs PDG 1776.86 +- 0.12 -> z = {mp.nstr(z_h102, 6)}  (refuted_if |z|>2 strict; formell: erste PDG-Edition nach 13.11.2026)')
say(f'  Koide H227: pred 1776.969 vs PDG -> z = {mp.nstr(z_koide, 6)}')
say(f'  interim |z_H102| > 2: {abs(z_h102) > 2}')

# H691c: offene OP3-Punkte
say('== H691c: offene OP3-Punkte (Issue #131) ==')
ext = ['Ueberlappung 1/2 (Fubini-Study pi/4) herleiten oder ausschliessen — offen',
       'ladungsneutraler Drei-Generationen-Traeger — offen',
       'Kerngroesse pi/4-2/3 ohne CT-001/002/003 herleiten — offen (Biegung-Dictionary 0 Treffer)',
       'H102 formell bis erste PDG-Edition nach 13.11.2026 offen; interim z = 2,28 > 2']
for e in ext:
    say(f'  - {e}')

say('== key values ==')
say(f'K0_pass = {1 if k0_pass else 0}')
say(f'b = {mp.nstr(B, 18)}')
say(f'n_scanned = {len(allv)}')
say(f'n_combos = {len(combos)}')
say(f'dict_hits = {len(hits)}')
say(f'min_d = {mp.nstr(dmin[1], 12)}')
say(f'min_at_is_combo = {1 if dmin[0].startswith("combo") else 0}')
if gM is not None:
    say(f'd_gammaM2 = {mp.nstr(abs(B - gM / 2), 12)}')
say(f'z_h102 = {mp.nstr(z_h102, 10)}')
say(f'z_koide = {mp.nstr(z_koide, 10)}')
say(f'interim_refuted = {1 if abs(z_h102) > 2 else 0}')

with open(os.path.join(HERE, 'k966_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
daten = {'K0': k0, 'H691a': {'b': mp.nstr(B, 20), 'n_scanned': len(allv), 'hits': [(h[0], mp.nstr(h[1], 15), mp.nstr(h[2], 4)) for h in hits],
                              'min_d': mp.nstr(dmin[1], 12), 'min_at': dmin[0]},
         'H691b': {'z_h102': mp.nstr(z_h102, 10), 'z_koide': mp.nstr(z_koide, 10), 'interim_refuted': bool(abs(z_h102) > 2)},
         'H691c': ext}
with open(os.path.join(HERE, 'k966_daten.json'), 'w', encoding='utf-8') as f:
    json.dump(daten, f, indent=2, ensure_ascii=False)
