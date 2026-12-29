#!/usr/bin/env python3
# k970: H695 — OP1 via Koide-Pfad: beta_pair(gamma_M/gamma_T) mit gamma_M = 6*Z3 vs beta_sym, v5-r210.
# Vorab: Vorab_H695_OP1_Koide.md (Commit 2ae4e63b, vor der Rechnung). Gegenprobe: k970b (mpmath).
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
TOL = 5e-8

out = []
def say(s):
    out.append(s); print(s, flush=True)

GAMMA_T_HALF = math.log(2) / (math.pi * math.sqrt(3))
BETA_SYM = 0.54940564097452899867   # beta_pair_voll / beta_sym_voll (H683)
Z3 = 0.0395773                        # phi, Messzahl (Register)
G_M_Z = 0.2375329580                  # Zaehlregel (H683)
G_M_K = 6 * Z3                        # Koide-Lesart gamma = 6 phi

def beta_of(gL):
    return math.sqrt((gL - 1) / (gL + 1))

say('== K0: H683-Kontrolle (gamma_Z) ==')
gL_z = G_M_Z / GAMMA_T_HALF
b_z = beta_of(gL_z)
say(f'  gamma_T(1/2) = {GAMMA_T_HALF!r}')
say(f'  gamma_Z = {G_M_Z!r} -> gamma_L = {gL_z!r}, beta = {b_z!r}, |d| = {abs(b_z - BETA_SYM):.3e}')
k0_pass = abs(b_z - BETA_SYM) <= 1e-10
say(f'K0_pass = {1 if k0_pass else 0}')

say('== H695a: Koide-Pfad gamma_M = 6*Z3 ==')
gL_k = G_M_K / GAMMA_T_HALF
b_k = beta_of(gL_k)
d_k = abs(b_k - BETA_SYM)
say(f'  gamma_M = 6*Z3 = {G_M_K!r} -> gamma_L = {gL_k!r}, beta = {b_k!r}')
say(f'  |d| zu beta_sym_voll = {d_k:.6e}  (TOL 5e-8) -> Treffer: {d_k <= TOL}')

say('== H695b: Rueckwaerts gamma_M* aus beta_sym ==')
gL_star = (1 + BETA_SYM**2) / (1 - BETA_SYM**2)
gM_star = gL_star * GAMMA_T_HALF
say(f'  gamma_L* = {gL_star!r}, gamma_M* = {gM_star!r}')
say(f'  gamma_M*/Z3 = {gM_star / Z3!r}  (6 waere Koide)')
say(f'  |gamma_M* - gamma_Z| = {abs(gM_star - G_M_Z):.3e}; |gamma_M* - 6*Z3| = {abs(gM_star - G_M_K):.3e}')

say('== H695c: informativ — z-Kette ==')
# PDG-2026-m_tau-Sigma auf beta uebertragen (informativ): d(beta)/beta_sym ~ 1.2e-4; PDG sigma 0.09 MeV -> z=2.27 bei H102
say(f'  H102-z (PDG 2026) = 2.2667; Koide-beta-Abweichung = {d_k:.3e} (Faktor {d_k / TOL:.0f} ueber TOL)')

say('== key values ==')
say(f'K0_pass = {1 if k0_pass else 0}')
say(f'beta_koide = {b_k!r}')
say(f'd_koide = {d_k:.15e}')
say(f'hit_5e-8 = {1 if d_k <= TOL else 0}')
say(f'gamma_M_star = {gM_star!r}')
say(f'gamma_M_star_over_Z3 = {gM_star / Z3!r}')

with open(os.path.join(HERE, 'k970_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
json.dump({'K0_pass': bool(k0_pass), 'beta_koide': b_k, 'd_koide': d_k,
           'hit': bool(d_k <= TOL), 'gamma_M_star': gM_star, 'gamma_M_star_over_Z3': gM_star / Z3,
           'beta_Z': b_z, 'd_Z': abs(b_z - BETA_SYM)},
          open(os.path.join(HERE, 'k970_daten.json'), 'w', encoding='utf-8'), indent=2)
