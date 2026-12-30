#!/usr/bin/env python3
# k985: H710 — Doppel-Anker-Selektion: Selektieren PDG 2026 (|z|<=2) und das Koide-exakte
#       m_tau* (|z_diff|<=0.1) zusammen den 6*phi-Kanal eindeutig, ohne die Skalar-Praemisse?
# Vorab: Vorab_H710_Doppelanker.md (Commit a4278e95, vor der Rechnung). Gegenprobe: k985b (mpmath 50).
import json, math, os
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
TOL = 5e-8
ZDIFF_TOL = 0.1
ZDIFF_MARGIN_MIN = 0.2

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
def K(mt):
    return (ME + MMU + mt) / (math.sqrt(ME) + math.sqrt(MMU) + math.sqrt(mt)) ** 2

say('== K0 ==')
b_z = beta_of(G_Z / GTH)
say(f'  beta(gamma_Z/gamma_T) Abstand = {abs(b_z - BETA):.12e}')
mt_star = brentq(lambda mt: K(mt) - 2 / 3, 1700.0, 1850.0, xtol=1e-12, rtol=8.9e-16)
m_6 = mtau(G_K)
z_6 = (m_6 - MT_PDG) / SMT
zd_6 = (m_6 - mt_star) / SMT
say(f'  m_tau(6 phi) = {m_6:.8f} MeV, z_PDG = {z_6:+.6f}, z_diff = {zd_6:+.6f}')
say(f'  m_tau* (K=2/3) = {mt_star:.8f} MeV')
k0 = abs(b_z - BETA) <= 1e-10 and abs(z_6 - 0.427) < 0.01 and abs(mt_star - 1776.96903) < 1e-4
say(f'K0_pass = {1 if k0 else 0}')

say('== H710a: Anker-Tabelle (z_PDG vs PDG 2026, z_diff vs Koide-exaktes m_tau*) ==')
rows = []
for name, g in (('gamma_Z', G_Z), ('6phi', G_K), ('gamma_W', G_W)):
    m = mtau(g)
    z = (m - MT_PDG) / SMT
    zd = (m - mt_star) / SMT
    rows.append((name, m, z, zd))
    say(f'  {name}: m_tau = {m:.8f} MeV, z_PDG = {z:+.10f}, z_diff = {zd:+.10f}')

say('== H710b: Doppel-Anker-Scan, H699-Kandidatenmenge ==')
tokens = {'gamma_Z': G_Z, '6Z3': G_K, 'gamma_W': G_W, 'Z3': Z3, 'ln3': math.log(3),
          'pi_12': math.pi / 12, 'pi_4': math.pi / 4, 'beta': BETA, 'half': 0.5, 'gamma_T': GTH}
cands = set(tokens.values())
for a in tokens.values():
    for b in tokens.values():
        if b != 0:
            cands |= {a + b, a - b, a * b, a / b}
    cands |= {6 * a, a / 6, 2 * a, a / 2}
cands = sorted(cands)
hits = []
for g in cands:
    if g <= 0.05 or g > 1.5:
        continue
    try:
        m = mtau(g)
    except Exception:
        continue
    z = (m - MT_PDG) / SMT
    if abs(z) <= 2:
        zd = (m - mt_star) / SMT
        hits.append((g, z, zd))
hits.sort(key=lambda h: abs(h[2]))
n_z2 = len(hits)
n_both = sum(1 for g, z, zd in hits if abs(zd) <= ZDIFF_TOL)
six_in = any(abs(g - G_K) <= TOL and abs(zd) <= ZDIFF_TOL for g, z, zd in hits)
margin = min((abs(zd) for g, z, zd in hits if abs(g - G_K) > TOL), default=float('nan'))
say(f'  Kandidaten mit |z_PDG|<=2: {n_z2}')
for g, z, zd in hits[:10]:
    say(f'    g = {g:.10f}, z_PDG = {z:+.10f}, z_diff = {zd:+.10f}, ist-6phi: {abs(g - G_K) <= TOL}')
say(f'  n_both(0.1) = {n_both}; 6phi darunter: {six_in}; Abstand bester Nicht-6phi: {margin:.10f}')

say('== H710c: c*Z3-Fenster unter Doppel-Anker vs PDG-Fenster ==')
def c_for_mass(target):
    return brentq(lambda c: mtau(c * Z3) - target, 5.9, 6.1, xtol=1e-13, rtol=8.9e-16)
c_lo = c_for_mass(mt_star - ZDIFF_TOL * SMT)
c_hi = c_for_mass(mt_star + ZDIFF_TOL * SMT)
c_lo_pdg = c_for_mass(MT_PDG - 2 * SMT)
c_hi_pdg = c_for_mass(MT_PDG + 2 * SMT)
ints = [c for c in range(math.floor(c_lo), math.floor(c_hi) + 1) if c_lo <= c <= c_hi]
wr = (c_hi_pdg - c_lo_pdg) / (c_hi - c_lo)
say(f'  Doppel-Anker-Fenster (|z_PDG|<=2 und |z_diff|<=0.1): c in [{c_lo:.6f}, {c_hi:.6f}], ganze Zahlen: {ints}')
say(f'  PDG-Fenster (|z_PDG|<=2, H706): c in [{c_lo_pdg:.6f}, {c_hi_pdg:.6f}]')
say(f'  Breiten-Verhaeltnis PDG/Doppel-Anker: {wr:.4f}')

say('== H710d: Schwellen-Robustheit ==')
for t in (0.05, 0.1, 0.2, 0.3, 0.5, 1.0, 2.0):
    n = sum(1 for g, z, zd in hits if abs(zd) <= t)
    say(f'  z_diff-Toleranz {t:.2f}: Treffer beide Anker: {n}')
say(f'  Eindeutigkeit haelt bis |z_diff| <= {margin:.6f} (darunter nur 6 phi)')

unique_ok = (n_both == 1 and six_in and margin >= ZDIFF_MARGIN_MIN)
window_ok = (len(ints) == 1 and ints[0] == 6)

say('== key values ==')
say(f'K0_pass = {1 if k0 else 0}')
say(f'm_tau_star = {mt_star:.10f}')
say(f'm_tau_6phi = {m_6:.10f}')
say(f'z_pdg_6phi = {z_6:+.10f}')
say(f'z_diff_6phi = {zd_6:+.10f}')
say(f'm_tau_gz = {rows[0][1]:.10f}')
say(f'z_pdg_gz = {rows[0][2]:+.10f}')
say(f'z_diff_gz = {rows[0][3]:+.10f}')
say(f'm_tau_gw = {rows[2][1]:.10f}')
say(f'z_pdg_gw = {rows[2][2]:+.10f}')
say(f'z_diff_gw = {rows[2][3]:+.10f}')
say(f'n_z2 = {n_z2}')
say(f'n_both = {n_both}')
say(f'margin = {margin:.10f}')
say(f'c_lo = {c_lo:.10f}')
say(f'c_hi = {c_hi:.10f}')
say(f'c_lo_pdg = {c_lo_pdg:.10f}')
say(f'c_hi_pdg = {c_hi_pdg:.10f}')
say(f'width_ratio = {wr:.10f}')
say(f'ints_in_window = {len(ints)}')
say(f'unique_ok = {1 if unique_ok else 0}')
say(f'window_ok = {1 if window_ok else 0}')
say(f'urteil_traegt = {1 if (unique_ok and window_ok) else 0}')

with open(os.path.join(HERE, 'k985_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
json.dump({'K0_pass': bool(k0), 'm_tau_star': mt_star, 'm_tau_6phi': m_6,
           'z_pdg_6phi': z_6, 'z_diff_6phi': zd_6,
           'm_tau_gz': rows[0][1], 'z_pdg_gz': rows[0][2], 'z_diff_gz': rows[0][3],
           'm_tau_gw': rows[2][1], 'z_pdg_gw': rows[2][2], 'z_diff_gw': rows[2][3],
           'n_z2': n_z2, 'n_both': n_both, 'margin': margin,
           'c_lo': c_lo, 'c_hi': c_hi, 'c_lo_pdg': c_lo_pdg, 'c_hi_pdg': c_hi_pdg,
           'width_ratio': wr, 'ints_in_window': ints,
           'unique_ok': bool(unique_ok), 'window_ok': bool(window_ok),
           'urteil_traegt': bool(unique_ok and window_ok),
           'hits': [{'g': g, 'z_pdg': z, 'z_diff': zd, 'is_6phi': abs(g - G_K) <= TOL} for g, z, zd in hits]},
          open(os.path.join(HERE, 'k985_daten.json'), 'w', encoding='utf-8'), indent=2)
