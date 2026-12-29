#!/usr/bin/env python3
# k969b: Gegenprobe zu k969 (H694) — mpmath 50 digits, eigene z-Formel.
from mpmath import mp, mpf
import json, os
mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))
out = []
def say(s): out.append(s); print(s, flush=True)
H102 = mpf("1777.134")
PDG = (mpf("1776.93"), mpf("0.09"))   # PDG 2026 final
K227 = mpf("1776.969")
z = (H102 - PDG[0]) / PDG[1]
zk = (K227 - PDG[0]) / PDG[1]
zi = (H102 - mpf("1776.86")) / mpf("0.12")
import json as _j, os as _o
_reg = _j.load(open(_o.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json'), encoding='utf-8'))
say(f'K0_pass = {1 if len(_reg.get("entries", [])) == 27 else 0}')
say(f'z_H102_PDG2026 = {mp.nstr(z, 20)}')
say(f'verdict_widerlegt = {1 if abs(z) > 2 else 0}')
say(f'z_Koide_PDG2026 = {mp.nstr(zk, 20)}')
say(f'z_interim_repro = {mp.nstr(zi, 20)}')
open(os.path.join(HERE, 'k969b_out.txt'), 'w').write('\n'.join(out) + '\n')
json.dump({'z_H102_PDG2026': mp.nstr(z, 30), 'widerlegt': bool(abs(z) > 2),
           'z_Koide_PDG2026': mp.nstr(zk, 30), 'z_interim_repro': mp.nstr(zi, 30)},
          open(os.path.join(HERE, 'k969b_daten.json'), 'w'))
