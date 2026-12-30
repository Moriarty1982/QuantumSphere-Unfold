#!/usr/bin/env python3
# k985b: Gegenprobe zu k985 mit mpmath (50 Stellen), Bisektion statt brentq/findroot.
import json, os
from mpmath import mp, mpf, log, sqrt, pi, cos

mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))

GTH = log(2) / (pi * sqrt(3))
BETA = mpf('0.54940564097452899867')
Z3 = mpf('0.0395773')
G_Z = mpf('0.2375329580')
G_K = 6 * Z3
G_W = mpf('0.2374758275')
ME, MMU = mpf('0.51099895'), mpf('105.6583755')
MT_PDG, SMT = mpf('1776.93'), mpf('0.09')

def beta_of(gL):
    return sqrt((gL - 1) / (gL + 1))
def ratios(r2, th):
    s = [1 + 2 * sqrt(r2) * cos(th + 2 * pi * k / 3) for k in (0, 1, 2)]
    m = sorted(x * x for x in s)
    return [m[0] / m[1], m[2] / m[1]]
def bisect(f, lo, hi, iters=200):
    flo, fhi = f(lo), f(hi)
    if flo == 0:
        return lo
    if fhi == 0:
        return hi
    if flo * fhi > 0:
        raise ValueError('kein Vorzeichenwechsel im Intervall')
    for _ in range(iters):
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2
def mtau(g):
    th = (pi / 4 - g / 2) / 3
    r2 = bisect(lambda r: ratios(r, th)[0] - ME / MMU, mpf('0.49'), mpf('0.52'))
    return ratios(r2, th)[1] * MMU
def K(mt):
    return (ME + MMU + mt) / (sqrt(ME) + sqrt(MMU) + sqrt(mt)) ** 2

b_z = beta_of(G_Z / GTH)
k0 = abs(b_z - BETA) <= mpf('1e-10')
mt_star = bisect(lambda mt: K(mt) - mpf(2) / 3, mpf('1700'), mpf('1850'))
m_6 = mtau(G_K)
z_6 = (m_6 - MT_PDG) / SMT
zd_6 = (m_6 - mt_star) / SMT

rows = []
for g in (G_Z, G_K, G_W):
    m = mtau(g)
    rows.append((m, (m - MT_PDG) / SMT, (m - mt_star) / SMT))
(m_gz, z_gz, zd_gz), (m_k, z_k, zd_k), (m_gw, z_gw, zd_gw) = rows

tokens = {'gamma_Z': G_Z, '6Z3': G_K, 'gamma_W': G_W, 'Z3': Z3, 'ln3': log(3),
          'pi_12': pi / 12, 'pi_4': pi / 4, 'beta': BETA, 'half': mpf('0.5'), 'gamma_T': GTH}
cands = set(tokens.values())
for a in tokens.values():
    for b in tokens.values():
        if b != 0:
            cands |= {a + b, a - b, a * b, a / b}
    cands |= {6 * a, a / 6, 2 * a, a / 2}
TOL = mpf('5e-8')
ZDIFF_TOL = mpf('0.1')
hits = []
for g in sorted(cands):
    if g <= mpf('0.05') or g > mpf('1.5'):
        continue
    try:
        m = mtau(g)
    except Exception:
        continue
    z = (m - MT_PDG) / SMT
    if abs(z) <= 2:
        hits.append((g, z, (m - mt_star) / SMT))
n_z2 = len(hits)
n_both = sum(1 for g, z, zd in hits if abs(zd) <= ZDIFF_TOL)
six_in = any(abs(g - G_K) <= TOL and abs(zd) <= ZDIFF_TOL for g, z, zd in hits)
margin = min((abs(zd) for g, z, zd in hits if abs(g - G_K) > TOL), default=mpf('nan'))

def c_for_mass(target):
    return bisect(lambda c: mtau(c * Z3) - target, mpf('5.9'), mpf('6.1'))
c_lo = c_for_mass(mt_star - ZDIFF_TOL * SMT)
c_hi = c_for_mass(mt_star + ZDIFF_TOL * SMT)
c_lo_pdg = c_for_mass(MT_PDG - 2 * SMT)
c_hi_pdg = c_for_mass(MT_PDG + 2 * SMT)
ints = [c for c in range(int(mp.floor(c_lo)), int(mp.floor(c_hi)) + 1) if c_lo <= c <= c_hi]
wr = (c_hi_pdg - c_lo_pdg) / (c_hi - c_lo)
unique_ok = (n_both == 1 and six_in and margin >= mpf('0.2'))
window_ok = (len(ints) == 1 and ints[0] == 6)

res = {'K0_pass': bool(k0), 'm_tau_star': str(mt_star), 'm_tau_6phi': str(m_6),
       'z_pdg_6phi': str(z_6), 'z_diff_6phi': str(zd_6),
       'm_tau_gz': str(m_gz), 'z_pdg_gz': str(z_gz), 'z_diff_gz': str(zd_gz),
       'm_tau_gw': str(m_gw), 'z_pdg_gw': str(z_gw), 'z_diff_gw': str(zd_gw),
       'n_z2': n_z2, 'n_both': n_both, 'margin': str(margin),
       'c_lo': str(c_lo), 'c_hi': str(c_hi), 'c_lo_pdg': str(c_lo_pdg), 'c_hi_pdg': str(c_hi_pdg),
       'width_ratio': str(wr), 'ints_in_window': ints,
       'unique_ok': bool(unique_ok), 'window_ok': bool(window_ok),
       'urteil_traegt': bool(unique_ok and window_ok)}
print(json.dumps(res, indent=2, ensure_ascii=False))
json.dump(res, open(os.path.join(HERE, 'k985b_daten.json'), 'w', encoding='utf-8'), indent=2)

def f10(x):
    return f'{float(x):+.10f}'
def u10(x):
    return f'{float(x):.10f}'
lines = [f'K0_pass = {1 if k0 else 0}',
         f'm_tau_star = {u10(mt_star)}',
         f'm_tau_6phi = {u10(m_6)}',
         f'z_pdg_6phi = {f10(z_6)}',
         f'z_diff_6phi = {f10(zd_6)}',
         f'm_tau_gz = {u10(m_gz)}',
         f'z_pdg_gz = {f10(z_gz)}',
         f'z_diff_gz = {f10(zd_gz)}',
         f'm_tau_gw = {u10(m_gw)}',
         f'z_pdg_gw = {f10(z_gw)}',
         f'z_diff_gw = {f10(zd_gw)}',
         f'n_z2 = {n_z2}',
         f'n_both = {n_both}',
         f'margin = {u10(margin)}',
         f'c_lo = {u10(c_lo)}',
         f'c_hi = {u10(c_hi)}',
         f'c_lo_pdg = {u10(c_lo_pdg)}',
         f'c_hi_pdg = {u10(c_hi_pdg)}',
         f'width_ratio = {u10(wr)}',
         f'ints_in_window = {len(ints)}',
         f'unique_ok = {1 if unique_ok else 0}',
         f'window_ok = {1 if window_ok else 0}',
         f'urteil_traegt = {1 if (unique_ok and window_ok) else 0}']
open(os.path.join(HERE, 'k985b_out.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
