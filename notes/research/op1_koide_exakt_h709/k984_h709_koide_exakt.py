#!/usr/bin/env python3
# k984: H709 — Modell-Masse m_tau(6 phi) vs Koide-exaktes m_tau* (PDG-verankert).
# Vorab: Vorab_H709_Koide_Exakt.md (Commit 5605ee32, vor der Rechnung). Gegenprobe: k984b (mpmath).
import json, math, os
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))

out = []
def say(s):
    out.append(s); print(s, flush=True)

GTH = math.log(2) / (math.pi * math.sqrt(3))
BETA = 0.54940564097452899867
Z3 = 0.0395773
G_Z = 0.2375329580
G_K = 6 * Z3
ME, MMU = 0.51099895, 105.6583755
MT_PDG, SMT = 1776.93, 0.09

def beta_of(gL):
    return math.sqrt((gL - 1) / (gL + 1))
def ratios(r2, th):
    s = [1 + 2 * math.sqrt(r2) * math.cos(th + 2 * math.pi * k / 3) for k in (0, 1, 2)]
    m = sorted(x * x for x in s)
    return [m[0] / m[1], m[2] / m[1]]
def mtau(g):
    th = (math.pi / 4 - g / 2) / 3
    r2 = brentq(lambda r: ratios(r, th)[0] - ME / MMU, 0.49, 0.52, xtol=1e-15, rtol=8.9e-16)
    return ratios(r2, th)[1] * MMU
def K(mt):
    return (ME + MMU + mt) / (math.sqrt(ME) + math.sqrt(MMU) + math.sqrt(mt)) ** 2

say('== K0 ==')
b_z = beta_of(G_Z / GTH)
say(f'  beta(gamma_Z/gamma_T) |d| = {abs(b_z - BETA):.12e}')
k0 = abs(b_z - BETA) <= 1e-10
say(f'K0_pass = {1 if k0 else 0}')

say('== H709: m_tau(6Z3) vs m_tau* (Koide-exakt) vs PDG ==')
mt_model = mtau(G_K)
mt_star = brentq(lambda mt: K(mt) - 2 / 3, 1700.0, 1850.0, xtol=1e-12, rtol=8.9e-16)
z_model = (mt_model - MT_PDG) / SMT
z_diff = (mt_model - mt_star) / SMT
say(f'  m_tau(6Z3) = {mt_model:.8f} MeV (z vs PDG = {z_model:+.6f})')
say(f'  m_tau*     = {mt_star:.8f} MeV (K = 2/3 exakt)')
say(f'  diff = {mt_model - mt_star:+.8f} MeV = {z_diff:+.6f} sigma')
match = 1 if abs(z_diff) <= 0.1 else 0
say(f'koide_exact_match (|z_diff| <= 0.1) = {match}')

say('== key values ==')
say(f'K0_pass = {1 if k0 else 0}')
say(f'm_tau_6Z3 = {mt_model:.10f}')
say(f'm_tau_star = {mt_star:.10f}')
say(f'diff_MeV = {mt_model - mt_star:+.10f}')
say(f'z_model = {z_model:+.10f}')
say(f'z_diff = {z_diff:+.10f}')
say(f'koide_exact_match = {match}')

with open(os.path.join(HERE, 'k984_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
json.dump({'K0_pass': bool(k0), 'm_tau_6Z3': mt_model, 'm_tau_star': mt_star,
           'diff_MeV': mt_model - mt_star, 'z_model': z_model, 'z_diff': z_diff,
           'koide_exact_match': bool(match)},
          open(os.path.join(HERE, 'k984_daten.json'), 'w', encoding='utf-8'), indent=2)
