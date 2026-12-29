#!/usr/bin/env python3
# k969: H694 — OP3 #131: H102-Blindcheck vs PDG 2026 final m_tau, v5-r209.
# Vorab: Vorab_H694_OP3_H102_PDG.md (Commit 45198c1b, vor der Rechnung).
# Gegenprobe: k969b_gegenprobe.py (mpmath).
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REG = os.path.join(ROOT, 'qam', 'recipes', 'data', 'register_v5_16_0.json')

out = []
def say(s):
    out.append(s); print(s, flush=True)

reg = json.load(open(REG, encoding='utf-8'))
raw = open(REG, encoding='utf-8').read()
entries = reg.get('entries', [])

# K0
say('== K0 ==')
h102e = [e for e in entries if e.get('id') == 'H102-mtau']
k0 = {'entries_27': len(entries) == 27, 'H102_token': len(h102e) == 1}
H102 = float(h102e[0]['prediction']['value']) if h102e else None
say(f'  entries: {len(entries)}; H102-mtau prediction = {H102}')
say(f'K0_pass = {1 if all(k0.values()) else 0}')

# Daten of record
PDG_FINAL = (1776.93, 0.09)     # PDG 2026 final, rpp2026-sum-leptons.pdf (29.12.2026 gelesen)
PDG_INTERIM = (1776.86, 0.12)    # interim (H691)
KOIDE_H227 = 1776.969           # H227

say('== H694a: H102 vs PDG 2026 final ==')
m, s = PDG_FINAL
z = (H102 - m) / s
say(f'  H102 = {H102}; PDG2026 final = {m} +- {s}; z = ({H102} - {m})/{s} = {z:.6f}')
say(f'  |z| = {abs(z):.6f} > 2 (strikt): {abs(z) > 2}  -> {"WIDERLEGT" if abs(z) > 2 else "vertraeglich"}')

say('== H694b: Koide H227 vs PDG 2026 final (Kontrolle) ==')
z_k = (KOIDE_H227 - m) / s
say(f'  Koide H227 = {KOIDE_H227}; z = {z_k:.6f}; |z| <= 2: {abs(z_k) <= 2}')

say('== H694c: Reproduktion interim (H691) ==')
mi, si = PDG_INTERIM
z_i = (H102 - mi) / si
say(f'  vs interim {mi} +- {si}: z = {z_i:.6f} (H691: 2,2833) -> reproduziert: {abs(z_i - 2.2833) < 1e-3}')

say('== key values ==')
say(f'K0_pass = {1 if all(k0.values()) else 0}')
say(f'z_H102_PDG2026 = {z!r}')
say(f'verdict_widerlegt = {1 if abs(z) > 2 else 0}')
say(f'z_Koide_PDG2026 = {z_k!r}')
say(f'z_interim_repro = {z_i!r}')

with open(os.path.join(HERE, 'k969_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
json.dump({'K0': k0, 'H102': H102, 'PDG2026_final': list(PDG_FINAL), 'z_H102_PDG2026': z,
           'widerlegt': abs(z) > 2, 'z_Koide_PDG2026': z_k, 'z_interim_repro': z_i},
          open(os.path.join(HERE, 'k969_daten.json'), 'w', encoding='utf-8'), indent=2)
