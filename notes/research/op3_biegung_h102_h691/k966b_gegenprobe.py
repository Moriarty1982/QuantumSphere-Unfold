#!/usr/bin/env python3
"""k966b: independent Gegenprobe zu k966 (H691 OP3 Biegung+H102).
Andere Traversale: mp.dps=50, Kombis aus Rohtext-Regex statt model_state-Walk,
Register via Rohtext-Regex. Schreibt k966b_out.txt + vergleich.json (MMA-Format)."""
import json, os, re
from pathlib import Path
from mpmath import mp, mpf, sqrt, pi, log

mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = Path(HERE).resolve().parents[2]
REG = ROOT / 'qam' / 'recipes' / 'data' / 'register_v5_16_0.json'

TOL = mpf("5e-8")
B = pi / 4 - mpf(2) / 3
M_TAU_PDG = mpf("1776.86"); M_TAU_PDG_S = mpf("0.12")
H102_PRED = mpf("1777.134")
KOIDE_PRED = mpf("1776.969")
NUM = re.compile(r'[0-9]+(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?')

lines = []
def say(s):
    lines.append(s); print(s, flush=True)

raw = REG.read_text(encoding='utf-8')
reg = json.loads(raw)
h102 = [e for e in reg.get('entries', []) if e.get('id') == 'H102-mtau']
gM = mpf(re.search(r'gamma_BI=([0-9.]+)', raw).group(1))
gL = mpf(re.search(r'gamma_L=([0-9.]+)', raw).group(1))
bs = mpf(re.search(r'beta_sym=([0-9.]+)', raw).group(1))
gT = log(2) / (pi * sqrt(3))
pure = []
def walk(o):
    if isinstance(o, dict):
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
    elif isinstance(o, bool):
        return
    elif isinstance(o, (int, float)): pure.append(float(o))
    elif isinstance(o, str):
        try: pure.append(float(o))
        except ValueError: pass
walk(reg)
k0 = (len(reg.get('entries', [])) == 27 and len(h102) == 1
      and h102[0]['prediction']['value'] == '1777.134' and len(pure) == 83)
say(f'K0_pass = {1 if k0 else 0}')

vals = [mpf(m.group(0)) for m in NUM.finditer(raw)]
combos = {'c_gM2': gM / 2, 'c_gT': gT, 'c_gM_gT': gM * gT, 'c_1mbs': 1 - bs,
          'c_bs_m_half': bs - mpf('0.5'), 'c_gL_m_pi4': gL - pi / 4,
          'c_gM_1mbs': gM * (1 - bs), 'c_gT2': gT / 2, 'c_gL_m_gM': gL - gM}
allv = vals + list(combos.values())
hits = 0; dmin = mpf('1e300'); dmin_at = None
for i, v in enumerate(allv):
    d = abs(v - B)
    if d < dmin: dmin, dmin_at = d, i
    if d <= TOL: hits += 1
say(f'b = {mp.nstr(B, 18)}')
say(f'n_scanned = {len(allv)}')
say(f'n_combos = {len(combos)}')
say(f'dict_hits = {hits}')
say(f'min_d = {mp.nstr(dmin, 12)}')
say(f'min_at_is_combo = {1 if dmin_at is not None and dmin_at >= len(vals) else 0}')
say(f'd_gammaM2 = {mp.nstr(abs(B - gM / 2), 12)}')
z_h102 = (H102_PRED - M_TAU_PDG) / M_TAU_PDG_S
z_koide = (KOIDE_PRED - M_TAU_PDG) / M_TAU_PDG_S
say(f'z_h102 = {mp.nstr(z_h102, 10)}')
say(f'z_koide = {mp.nstr(z_koide, 10)}')
say(f'interim_refuted = {1 if abs(z_h102) > 2 else 0}')

with open(os.path.join(HERE, 'k966b_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines) + '\n')

names = ['K0_pass', 'b', 'n_combos', 'dict_hits', 'min_d', 'min_at_is_combo',
         'd_gammaM2', 'z_h102', 'z_koide', 'interim_refuted']
entries = []
for n in names:
    pat = re.escape(n) + r'\s*=\s*([0-9]+(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?)'
    entries.append({'name': n,
                    'main': {'path': 'k966_out.txt', 'pattern': pat},
                    'cross': {'path': 'k966b_out.txt', 'pattern': pat},
                    'rel': 1.001e-12, 'abs': 1.001e-18})
with open(os.path.join(HERE, 'vergleich.json'), 'w', encoding='utf-8') as f:
    json.dump(entries, f, indent=2, ensure_ascii=False)
print(f'vergleich.json: {len(entries)} Patterns')
