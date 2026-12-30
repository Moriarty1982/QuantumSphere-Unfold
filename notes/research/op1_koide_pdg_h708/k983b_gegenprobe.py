#!/usr/bin/env python3
# k983b: Gegenprobe zu k983 mit mpmath (50 Stellen).
import json, os
from mpmath import mp, mpf, log, sqrt, pi, findroot

mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))

GTH = log(2) / (pi * sqrt(3))
BETA = mpf('0.54940564097452899867')
G_Z = mpf('0.2375329580')
ME, MMU = mpf('0.51099895'), mpf('105.6583755')
MT_PDG, SMT = mpf('1776.93'), mpf('0.09')

def beta_of(gL):
    return sqrt((gL - 1) / (gL + 1))
def K(mt):
    return (ME + MMU + mt) / (sqrt(ME) + sqrt(MMU) + sqrt(mt)) ** 2

b_z = beta_of(G_Z / GTH)
k0 = abs(b_z - BETA) <= mpf('1e-10')
k_pdg = K(MT_PDG)
h = mpf('1e-4') * MT_PDG
dK = (K(MT_PDG + h) - K(MT_PDG - h)) / (2 * h)
sigK = abs(dK) * SMT
zK = (k_pdg - mpf(2) / 3) / sigK
mt_star = findroot(lambda mt: K(mt) - mpf(2) / 3, (mpf('1700'), mpf('1850')))
z_star = (mt_star - MT_PDG) / SMT
koide_ok = abs(zK) <= 2
res = {'K0_pass': bool(k0), 'K_pdg': str(k_pdg), 'sigma_K': str(sigK), 'z_K': str(zK),
       'm_tau_star': str(mt_star), 'z_star': str(z_star), 'koide_pdg_ok': bool(koide_ok)}
print(json.dumps(res, indent=2, ensure_ascii=False))
json.dump(res, open(os.path.join(HERE, 'k983b_daten.json'), 'w', encoding='utf-8'), indent=2)
lines = [f'K0_pass = {1 if k0 else 0}', f'K_pdg = {float(k_pdg):.12f}',
         f'sigma_K = {float(sigK):.12e}', f'z_K = {float(zK):+.10f}',
         f'm_tau_star = {float(mt_star):.8f}', f'z_star = {float(z_star):+.10f}',
         f'koide_pdg_ok = {1 if koide_ok else 0}']
open(os.path.join(HERE, 'k983b_out.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
