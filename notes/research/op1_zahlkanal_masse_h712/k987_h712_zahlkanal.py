#!/usr/bin/env python3
# k987: H712 — Kann der Zaehlkanal eine frame-neutrale Masse tragen?
#       Frame-Indizierung der Zaehlwerte (r67.P) gegen die Koide-Region der Massenformel.
# Vorab: Vorab_H712_Zahlkanal.md (Commit 8421732f, vor der Rechnung). Gegenprobe: k987b (mpmath 50).
import json, math, os
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
LO_K, HI_K = 0.49, 0.52   # Koide-Region der Massenformel (r2 = 1/2 ist K = 2/3)
SIG_K = 5.08e-6           # sigma_K aus H708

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
    return [m[0] / m[1], m[2] / m[1]], s
def th_of(g):
    return (math.pi / 4 - g / 2) / 3
def root_r2(g, lo, hi):
    th = th_of(g)
    f = lambda r: ratios(r, th)[0][0] - ME / MMU
    flo, fhi = f(lo), f(hi)
    if flo == 0:
        return lo
    if fhi == 0:
        return hi
    if flo * fhi > 0:
        return None
    return brentq(f, lo, hi, xtol=1e-15, rtol=8.9e-16)
def mtau_of(r2, g):
    rr, _ = ratios(r2, th_of(g))
    return rr[1] * MMU
def K_direct(mt):
    return (ME + MMU + mt) / (math.sqrt(ME) + math.sqrt(MMU) + math.sqrt(mt)) ** 2
def zaehl_summe(g):
    s = -1.0
    for i in range(1, 4000):
        j = i / 2
        s += 2 * math.exp(-2 * math.pi * g * math.sqrt(j * (j + 1)))
    return s

say('== K0 ==')
b_z = beta_of(G_Z / GTH)
res_T = abs(2 * math.exp(-math.pi * math.sqrt(3) * GTH) - 1.0)
zv = zaehl_summe(G_Z)
r2_6 = root_r2(G_K, LO_K, HI_K)
m6 = mtau_of(r2_6, G_K)
z6 = (m6 - MT_PDG) / SMT
say(f'  beta Abstand = {abs(b_z - BETA):.3e}; T-Gleichung Rest = {res_T:.3e}; zv(M) = {zv:+.3e}')
say(f'  m_tau(6phi) = {m6:.6f} MeV, z = {z6:+.4f}')
zv_pass = abs(zv) <= 1e-9
k0 = (abs(b_z - BETA) <= 1e-10 and res_T <= 1e-15 and zv_pass
      and r2_6 is not None and abs(z6 - 0.427) < 0.01)
say(f'K0_pass = {1 if k0 else 0}')

say('== H712a: Frame-Indizierung der Zaehlwerte (r67.P) ==')
g_L = G_Z / GTH
say(f'  T zaehlt Spin 1/2: gamma_T = ln2/(pi*sqrt(3)) = {GTH:.10f}')
say(f'  M zaehlt alle Spins: gamma_M = gamma_Z = {G_Z:.10f} (zv = {zv:+.3e})')
say(f'  Verhaeltnis gamma_L = gamma_M/gamma_T = {g_L:.10f} -> die Zaehlwerte sind per Regel frame-gebettet')

say('== H712b: Existenzregion der Massenformel (Wurzel r2 in [0.49, 0.52]) ==')
def exists(g):
    return root_r2(g, LO_K, HI_K) is not None
grid = [0.05 + i * 0.0005 for i in range(1901)]
marks = [exists(g) for g in grid]
inside = [g for g, m in zip(grid, marks) if m]
if not inside:
    g_min = g_max = float('nan')
else:
    g_min, g_max = min(inside), max(inside)
    # Grenzen per Bisektion verfeinern
    lo, hi = max(g_min - 0.0005, 0.0), g_min
    for _ in range(40):
        mid = (lo + hi) / 2
        if exists(mid): hi = mid
        else: lo = mid
    g_min = hi
    lo, hi = g_max, min(g_max + 0.0005, 1.2)
    for _ in range(40):
        mid = (lo + hi) / 2
        if exists(mid): lo = mid
        else: hi = mid
    g_max = lo
say(f'  Existenzregion: g in [{g_min:.6f}, {g_max:.6f}] (Wurzel in der Koide-Region [0.49, 0.52])')
rows = {}
k_id_res = 0.0
for name, g in (('gamma_T', GTH), ('6phi', G_K), ('gamma_W', G_W), ('gamma_M', G_Z)):
    r2 = root_r2(g, LO_K, HI_K)
    if r2 is None:
        rows[name] = None
        say(f'  {name} = {g:.10f}: KEINE Wurzel in der Koide-Region')
    else:
        m = mtau_of(r2, g)
        z = (m - MT_PDG) / SMT
        Kf = (1 + 2 * r2) / 3
        Kd = K_direct(m)
        k_id_res = max(k_id_res, abs(Kf - Kd))
        zk = (Kf - 2 / 3) / SIG_K
        rows[name] = (r2, m, z, Kf, zk)
        say(f'  {name} = {g:.10f}: r2 = {r2:.10f}, m_tau = {m:.6f} MeV (z = {z:+.4f}), '
            f'K = {Kf:.10f} (z_K = {zk:+.4f})')
say(f'  Identitaet K = (1+2*r2)/3 gegen direktes K aus Massen: max. Rest = {k_id_res:.3e}')

say('== H712c: T-Zweig im weiten Intervall [0.30, 0.52] (H494-Konvention) ==')
r2_T = root_r2(GTH, 0.30, 0.52)
if r2_T is None:
    m_T = float('nan'); z_T = float('nan'); K_T = float('nan'); zk_T = float('nan')
    say('  keine Wurzel im weiten Intervall -> der T-Zweig traegt gar keine Masse')
else:
    rr, s_T = ratios(r2_T, th_of(GTH))
    all_pos = all(x > 0 for x in s_T)
    m_T = rr[1] * MMU
    z_T = (m_T - MT_PDG) / SMT
    K_T = (1 + 2 * r2_T) / 3
    zk_T = (K_T - 2 / 3) / SIG_K
    say(f'  gamma_T: r2 = {r2_T:.10f} (alle s_k > 0: {all_pos}), m_tau = {m_T:.6f} MeV, '
        f'z = {z_T:+.2f}, K = {K_T:.10f}, z_K = {zk_T:+.2f}')

say('== H712d: Frame-Spreizung des Zaehlkanals ==')
m_M = rows['gamma_M'][1]
spread_ctrl = abs(m_M - m6) / SMT
spread_MT = abs(m_M - m_T) / SMT
say(f'  |m_tau(gamma_M) - m_tau(6phi)|/sigma = {spread_ctrl:.4f} (Kontrolle, bekannt ~1.84)')
say(f'  |m_tau(gamma_M) - m_tau(gamma_T)|/sigma = {spread_MT:.2f} (Zaehlkanal-interne Frame-Spreizung)')

traegt = bool(k0 and rows['gamma_T'] is None and abs(zk_T) >= 100 and spread_MT >= 100)

say('== key values ==')
say(f'K0_pass = {1 if k0 else 0}')
say(f'g_L = {g_L:.10f}')
say(f'zv_pass = {1 if zv_pass else 0}')
say(f'g_min = {g_min:.10f}')
say(f'g_max = {g_max:.10f}')
say(f'gamma_T_inside = {1 if rows["gamma_T"] is not None else 0}')
say(f'r2_6phi = {rows["6phi"][0]:.10f}')
say(f'z_k_6phi = {rows["6phi"][4]:+.10f}')
say(f'r2_gM = {rows["gamma_M"][0]:.10f}')
say(f'z_k_gM = {rows["gamma_M"][4]:+.10f}')
say(f'r2_gW = {rows["gamma_W"][0]:.10f}')
say(f'z_k_gW = {rows["gamma_W"][4]:+.10f}')
say(f'r2_T = {r2_T:.10f}')
say(f'm_tau_gT = {m_T:.10f}')
say(f'z_pdg_gT = {z_T:+.10f}')
say(f'z_k_T = {zk_T:+.10f}')
say(f'spread_ctrl = {spread_ctrl:.10f}')
say(f'spread_MT = {spread_MT:.10f}')
say(f'k_identity_pass = {1 if k_id_res <= 1e-9 else 0}')
say(f'urteil_traegt = {1 if traegt else 0}')

with open(os.path.join(HERE, 'k987_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
json.dump({'K0_pass': bool(k0), 'g_L': g_L, 'zv_pass': bool(zv_pass),
           'g_min': g_min, 'g_max': g_max,
           'gamma_T_inside': rows['gamma_T'] is not None,
           'r2_6phi': rows['6phi'][0], 'z_k_6phi': rows['6phi'][4],
           'r2_gM': rows['gamma_M'][0], 'z_k_gM': rows['gamma_M'][4],
           'r2_gW': rows['gamma_W'][0], 'z_k_gW': rows['gamma_W'][4],
           'r2_T': r2_T, 'm_tau_gT': m_T, 'z_pdg_gT': z_T, 'z_k_T': zk_T,
           'spread_ctrl': spread_ctrl, 'spread_MT': spread_MT,
           'k_identity_res': k_id_res, 'urteil_traegt': traegt},
          open(os.path.join(HERE, 'k987_daten.json'), 'w', encoding='utf-8'), indent=2)
