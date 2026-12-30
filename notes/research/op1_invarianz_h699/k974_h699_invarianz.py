#!/usr/bin/env python3
# k974: H699 — Selektor durch Invarianz: einziger invariant treffender gamma-Kanal fuer m_tau = 6 phi?
# Vorab: Vorab_H699_Invarianz.md (Commit cb79fc7c, vor der Rechnung). Gegenprobe: k974b (mpmath).
import json, math, os
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
TOL = 5e-8

out = []
def say(s):
    out.append(s); print(s, flush=True)

GTH = math.log(2) / (math.pi * math.sqrt(3))
BETA = 0.54940564097452899867
Z3 = 0.0395773
G_Z = 0.2375329580
G_K = 6 * Z3
G_W = 0.2374758275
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

say('== K0 ==')
b_z = beta_of(G_Z / GTH)
z_k = (mtau(G_K) - MT_PDG) / SMT
say(f'  beta(gamma_Z/gamma_T) |d| = {abs(b_z - BETA):.12e}; m_tau(6Z3) z = {z_k:.10f}')
k0 = abs(b_z - BETA) <= 1e-10 and abs(z_k) < 1
say(f'K0_pass = {1 if k0 else 0}')

say('== H699a: Invarianz-Status ==')
say('  gamma_Z: haengt an frame-abhaengiger Zaehlregel-Zuordnung (H98/H15) -> variant')
say('  6*Z3 = 6*phi: skalarer Versatz (Z3 Messzahl) -> invariant')
say('  gamma_W: Wandwert, verletzt Zaehlgleichung (H698) -> eigener Kandidat, nicht skalar kodiert')

say('== H699b: Eindeutigkeit — Kandidaten-gamma, m_tau(gamma) vs PDG 2026, |z|<=2 ==')
tokens = {'gamma_Z': G_Z, '6Z3': G_K, 'gamma_W': G_W, 'Z3': Z3, 'ln3': math.log(3),
          'pi_12': math.pi/12, 'pi_4': math.pi/4, 'beta': BETA, 'half': 0.5, 'gamma_T': GTH}
cands = set(tokens.values())
for a in tokens.values():
    for b in tokens.values():
        if b != 0:
            cands |= {a+b, a-b, a*b, a/b}
    cands |= {6*a, a/6, 2*a, a/2}
cands = sorted(cands)
# skalar kodierte Kandidaten: aus skalaren Bausteinen Z3, pi, ln3 (nicht aus gamma_Z/gamma_T/beta)
scalar_tokens = {'6Z3': G_K, 'Z3': Z3, 'ln3': math.log(3), 'pi_12': math.pi/12, 'pi_4': math.pi/4,
                 '6*Z3': 6*Z3, 'ln3/6': math.log(3)/6, 'pi/12*6': 6*math.pi/12}
hits = []
for g in cands:
    if g <= 0.05 or g > 1.5:
        continue
    try:
        z = (mtau(g) - MT_PDG) / SMT
    except Exception:
        continue
    if abs(z) <= 2:
        is_scalar = any(abs(g - v) <= TOL for v in scalar_tokens.values())
        hits.append((g, z, is_scalar))
say(f'  treffende Kandidaten (|z|<=2): {len(hits)}')
for g, z, inv in sorted(hits, key=lambda h: abs(h[1]))[:10]:
    say(f'    gamma = {g:.10f}, z = {z:+.10f}, skalar-kodiert: {inv}')
n_scalar = sum(1 for _, _, inv in hits if inv)
say(f'  davon skalar-kodiert: {n_scalar}; davon 6*Z3: {any(abs(g - G_K) <= TOL and inv for g, _, inv in hits)}')

say('== key values ==')
say(f'K0_pass = {1 if k0 else 0}')
say(f'n_hits_z2 = {len(hits)}')
say(f'n_hits_scalar = {n_scalar}')
say(f'six_phi_unique_scalar_hit = {1 if n_scalar == 1 and any(abs(g - G_K) <= TOL for g, _, _ in hits if _) else 0}')

with open(os.path.join(HERE, 'k974_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
json.dump({'K0_pass': bool(k0), 'n_hits_z2': len(hits), 'n_hits_scalar': n_scalar,
           'hits': [[g, z, inv] for g, z, inv in hits]},
          open(os.path.join(HERE, 'k974_daten.json'), 'w', encoding='utf-8'), indent=2)
