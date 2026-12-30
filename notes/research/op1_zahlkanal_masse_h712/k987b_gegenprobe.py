#!/usr/bin/env python3
# k987b: Gegenprobe zu k987 mit mpmath (50 Stellen), Bisektion statt brentq.
import json, os
from mpmath import mp, mpf, log, sqrt, pi, exp, cos

mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))
LO_K, HI_K = mpf('0.49'), mpf('0.52')
SIG_K = mpf('5.08e-6')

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
    return [m[0] / m[1], m[2] / m[1]], s
def th_of(g):
    return (pi / 4 - g / 2) / 3
def root_r2(g, lo, hi, iters=200):
    th = th_of(g)
    f = lambda r: ratios(r, th)[0][0] - ME / MMU
    flo, fhi = f(lo), f(hi)
    if flo == 0:
        return lo
    if fhi == 0:
        return hi
    if flo * fhi > 0:
        return None
    for _ in range(iters):
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2
def mtau_of(r2, g):
    rr, _ = ratios(r2, th_of(g))
    return rr[1] * MMU
def K_direct(mt):
    return (ME + MMU + mt) / (sqrt(ME) + sqrt(MMU) + sqrt(mt)) ** 2
def zaehl_summe(g):
    s = mpf(-1)
    for i in range(1, 4000):
        j = mpf(i) / 2
        s += 2 * exp(-2 * pi * g * sqrt(j * (j + 1)))
    return s

b_z = beta_of(G_Z / GTH)
res_T = abs(2 * exp(-pi * sqrt(3) * GTH) - 1)
zv = zaehl_summe(G_Z)
zv_pass = abs(zv) <= mpf('1e-9')
r2_6 = root_r2(G_K, LO_K, HI_K)
m6 = mtau_of(r2_6, G_K)
z6 = (m6 - MT_PDG) / SMT
k0 = (abs(b_z - BETA) <= mpf('1e-10') and res_T <= mpf('1e-15') and zv_pass
      and r2_6 is not None and abs(z6 - mpf('0.427')) < mpf('0.01'))

g_L = G_Z / GTH

def exists(g):
    return root_r2(g, LO_K, HI_K) is not None

grid = [mpf('0.05') + i * mpf('0.0005') for i in range(1901)]
inside = [g for g in grid if exists(g)]
g_min, g_max = min(inside), max(inside)
lo, hi = g_min - mpf('0.0005'), g_min
for _ in range(60):
    mid = (lo + hi) / 2
    if exists(mid):
        hi = mid
    else:
        lo = mid
g_min = hi
lo, hi = g_max, g_max + mpf('0.0005')
for _ in range(60):
    mid = (lo + hi) / 2
    if exists(mid):
        lo = mid
    else:
        hi = mid
g_max = lo

rows = {}
for name, g in (('gamma_T', GTH), ('6phi', G_K), ('gamma_W', G_W), ('gamma_M', G_Z)):
    r2 = root_r2(g, LO_K, HI_K)
    if r2 is None:
        rows[name] = None
    else:
        m = mtau_of(r2, g)
        Kf = (1 + 2 * r2) / 3
        rows[name] = (r2, m, (m - MT_PDG) / SMT, Kf, (Kf - mpf(2) / 3) / SIG_K)

r2_T = root_r2(GTH, mpf('0.30'), mpf('0.52'))
rr, s_T = ratios(r2_T, th_of(GTH))
assert all(x > 0 for x in s_T)
m_T = rr[1] * MMU
z_T = (m_T - MT_PDG) / SMT
K_T = (1 + 2 * r2_T) / 3
zk_T = (K_T - mpf(2) / 3) / SIG_K

m_M = rows['gamma_M'][1]
spread_ctrl = abs(m_M - m6) / SMT
spread_MT = abs(m_M - m_T) / SMT
traegt = bool(k0 and rows['gamma_T'] is None and abs(zk_T) >= 100 and spread_MT >= 100)

res = {'K0_pass': bool(k0), 'g_L': str(g_L), 'zv_pass': bool(zv_pass),
       'g_min': str(g_min), 'g_max': str(g_max),
       'gamma_T_inside': rows['gamma_T'] is not None,
       'r2_6phi': str(rows['6phi'][0]), 'z_k_6phi': str(rows['6phi'][4]),
       'r2_gM': str(rows['gamma_M'][0]), 'z_k_gM': str(rows['gamma_M'][4]),
       'r2_gW': str(rows['gamma_W'][0]), 'z_k_gW': str(rows['gamma_W'][4]),
       'r2_T': str(r2_T), 'm_tau_gT': str(m_T), 'z_pdg_gT': str(z_T), 'z_k_T': str(zk_T),
       'spread_ctrl': str(spread_ctrl), 'spread_MT': str(spread_MT),
       'urteil_traegt': traegt}
print(json.dumps(res, indent=2, ensure_ascii=False))
json.dump(res, open(os.path.join(HERE, 'k987b_daten.json'), 'w', encoding='utf-8'), indent=2)

def f10(x):
    return f'{float(x):.10f}'
def s10(x):
    return f'{float(x):+.10f}'
lines = [f'K0_pass = {1 if k0 else 0}',
         f'g_L = {f10(g_L)}',
         f'zv_pass = {1 if zv_pass else 0}',
         f'g_min = {f10(g_min)}',
         f'g_max = {f10(g_max)}',
         f'gamma_T_inside = {1 if rows["gamma_T"] is not None else 0}',
         f'r2_6phi = {f10(rows["6phi"][0])}',
         f'z_k_6phi = {s10(rows["6phi"][4])}',
         f'r2_gM = {f10(rows["gamma_M"][0])}',
         f'z_k_gM = {s10(rows["gamma_M"][4])}',
         f'r2_gW = {f10(rows["gamma_W"][0])}',
         f'z_k_gW = {s10(rows["gamma_W"][4])}',
         f'r2_T = {f10(r2_T)}',
         f'm_tau_gT = {f10(m_T)}',
         f'z_pdg_gT = {s10(z_T)}',
         f'z_k_T = {s10(zk_T)}',
         f'spread_ctrl = {f10(spread_ctrl)}',
         f'spread_MT = {f10(spread_MT)}',
         f'urteil_traegt = {1 if traegt else 0}']
open(os.path.join(HERE, 'k987b_out.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
