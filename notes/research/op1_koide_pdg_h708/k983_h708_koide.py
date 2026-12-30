#!/usr/bin/env python3
# k983: H708 — Koide K = 2/3 direkt gegen PDG 2026: K, sigma_K, z_K, exaktes m_tau*.
# Vorab: Vorab_H708_Koide_PDG.md (Commit 91c9601c, vor der Rechnung). Gegenprobe: k983b (mpmath).
import json, math, os
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))

out = []
def say(s):
    out.append(s); print(s, flush=True)

GTH = math.log(2) / (math.pi * math.sqrt(3))
BETA = 0.54940564097452899867
G_Z = 0.2375329580
ME, MMU = 0.51099895, 105.6583755
MT_PDG, SMT = 1776.93, 0.09

def beta_of(gL):
    return math.sqrt((gL - 1) / (gL + 1))
def K(mt):
    return (ME + MMU + mt) / (math.sqrt(ME) + math.sqrt(MMU) + math.sqrt(mt)) ** 2

say('== K0 ==')
b_z = beta_of(G_Z / GTH)
say(f'  beta(gamma_Z/gamma_T) |d| = {abs(b_z - BETA):.12e}')
k0 = abs(b_z - BETA) <= 1e-10
say(f'K0_pass = {1 if k0 else 0}')

say('== H708a: K(m_tau) mit PDG 2026 ==')
k_pdg = K(MT_PDG)
h = 1e-4 * MT_PDG
dK = (K(MT_PDG + h) - K(MT_PDG - h)) / (2 * h)
sigK = abs(dK) * SMT
zK = (k_pdg - 2 / 3) / sigK
say(f'  K = {k_pdg:.10f}, dK/dm_tau = {dK:.6e}, sigma_K = {sigK:.6e}, z_K = {zK:+.6f}')

say('== H708b: exaktes m_tau* mit K = 2/3 ==')
mt_star = brentq(lambda mt: K(mt) - 2 / 3, 1700.0, 1850.0, xtol=1e-12, rtol=8.9e-16)
z_star = (mt_star - MT_PDG) / SMT
say(f'  m_tau* = {mt_star:.6f} MeV, z* = {z_star:+.6f} sigma')

say('== key values ==')
say(f'K0_pass = {1 if k0 else 0}')
say(f'K_pdg = {k_pdg:.12f}')
say(f'sigma_K = {sigK:.12e}')
say(f'z_K = {zK:+.10f}')
say(f'm_tau_star = {mt_star:.8f}')
say(f'z_star = {z_star:+.10f}')
koide_ok = 1 if abs(zK) <= 2 else 0
say(f'koide_pdg_ok = {koide_ok}')

with open(os.path.join(HERE, 'k983_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
json.dump({'K0_pass': bool(k0), 'K_pdg': k_pdg, 'sigma_K': sigK, 'z_K': zK,
           'm_tau_star': mt_star, 'z_star': z_star, 'koide_pdg_ok': bool(koide_ok)},
          open(os.path.join(HERE, 'k983_daten.json'), 'w', encoding='utf-8'), indent=2)
