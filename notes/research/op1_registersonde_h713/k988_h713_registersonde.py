#!/usr/bin/env python3
# k988: H713 — Register-Sonde: Koennen Bestandszahlen (83 pure floats) den Massenkanal
#       mimikryfaehig sein? Doppel-Anker (PDG 2sigma + Koide 0,1sigma_K) + Zufallskontrolle.
# Vorab: Vorab_H713_Registersonde.md (Commit ff608595, vor der Rechnung). Gegenprobe: k988b (mpmath 50).
import json, math, os
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REG = os.path.join(ROOT, 'qam', 'recipes', 'data', 'register_v5_16_0.json')
LO_K, HI_K = 0.49, 0.52
G_LO_WIN, G_HI_WIN = 0.1872520707, 0.3325609130   # H712
SIG_K = 5.08e-6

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
def th_of(g):
    return (math.pi / 4 - g / 2) / 3
def root_r2(g, lo=LO_K, hi=HI_K):
    th = th_of(g)
    f = lambda r: ratios(r, th)[0] - ME / MMU
    flo, fhi = f(lo), f(hi)
    if flo == 0: return lo
    if fhi == 0: return hi
    if flo * fhi > 0: return None
    return brentq(f, lo, hi, xtol=1e-15, rtol=8.9e-16)
def mtau_of(r2, g):
    return ratios(r2, th_of(g))[1] * MMU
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
r2_6 = root_r2(G_K)
m6 = mtau_of(r2_6, G_K)
z6 = (m6 - MT_PDG) / SMT
zv_pass = abs(zv) <= 1e-9
k0 = (abs(b_z - BETA) <= 1e-10 and res_T <= 1e-15 and zv_pass
      and r2_6 is not None and abs(z6 - 0.427) < 0.01)
say(f'  beta Abstand {abs(b_z - BETA):.3e}; T-Rest {res_T:.3e}; zv {zv:+.3e}; m_tau(6phi) z {z6:+.4f}')
say(f'K0_pass = {1 if k0 else 0}')

say('== H713a: Register-Skan (83 pure floats, H691-Konvention) ==')
reg = json.load(open(REG, encoding='utf-8'))
pure = []
def walk2(o):
    if isinstance(o, dict):
        for v in o.values(): walk2(v)
    elif isinstance(o, list):
        for v in o: walk2(v)
    elif isinstance(o, bool):
        return
    elif isinstance(o, (int, float)):
        pure.append(float(o))
    elif isinstance(o, str):
        try: pure.append(float(o))
        except ValueError: pass
walk2(reg)
say(f'  pure floats: {len(pure)}')
inwin = sorted(set(v for v in pure if G_LO_WIN < v < G_HI_WIN))
say(f'  im Existenzfenster [{G_LO_WIN:.7f}, {G_HI_WIN:.7f}]: {len(inwin)}')
rows = []
for g in inwin:
    r2 = root_r2(g)
    if r2 is None:
        say(f'    g = {g:.10f}: keine Wurzel (unerwartet)')
        continue
    m = mtau_of(r2, g)
    z = (m - MT_PDG) / SMT
    Kf = (1 + 2 * r2) / 3
    zk = (Kf - 2 / 3) / SIG_K
    rows.append((g, r2, m, z, zk))
    say(f'    g = {g:.10f}: r2 = {r2:.8f}, m_tau = {m:.4f} MeV, z = {z:+.2f}, z_K = {zk:+.2f}')
n_hits_z2 = sum(1 for _, _, _, z, _ in rows if abs(z) <= 2)
n_hits_double = sum(1 for _, _, _, z, zk in rows if abs(z) <= 2 and abs(zk) <= 0.1)
min_abs_z = min((abs(z) for _, _, _, z, _ in rows), default=float('nan'))
say(f'  Register-Floats mit |z_PDG| <= 2: {n_hits_z2}; mit zusaetzlich |z_K| <= 0.1: {n_hits_double}')
say(f'  kleinstes |z| unter Register-Floats: {min_abs_z:.2f}')

say('== H713b: Referenz-Reihen (gamma-Cluster, keine Register-Floats) ==')
for name, g in (('gamma_Z', G_Z), ('gamma_W', G_W), ('6phi', G_K)):
    r2 = root_r2(g)
    m = mtau_of(r2, g)
    z = (m - MT_PDG) / SMT
    zk = ((1 + 2 * r2) / 3 - 2 / 3) / SIG_K
    say(f'  {name} = {g:.10f}: z = {z:+.4f}, z_K = {zk:+.4f} (bekannt aus H694/H708-H712)')
z_om = next((z for g, _, _, z, _ in rows if abs(g - 0.30185) < 1e-9), float('nan'))
z_h9 = next((z for g, _, _, z, _ in rows if abs(g - 0.30862) < 1e-9), float('nan'))
say(f'  z(Omega_M = beta^2 = 0.30185) = {z_om:+.2f}; z(H9-s12 = 0.30862) = {z_h9:+.2f}')

say('== H713c: Zufallskontrolle ==')
def mass_minus(g):
    return abs(mtau_of(root_r2(g), g) - MT_PDG) - SMT
def band_edge(side):
    if side == 'lo':
        a, b = G_LO_WIN, G_K
    else:
        a, b = G_K, G_HI_WIN
    for _ in range(60):
        mid = (a + b) / 2
        if mass_minus(mid) > 0:
            if side == 'lo':
                a = mid
            else:
                b = mid
        else:
            if side == 'lo':
                b = mid
            else:
                a = mid
    return (a + b) / 2
g_lo_band = band_edge('lo')
g_hi_band = band_edge('hi')
w_band = g_hi_band - g_lo_band
w_win = G_HI_WIN - G_LO_WIN
chance = len(inwin) * w_band / w_win
say(f'  2sigma-PDG-Band in g: [{g_lo_band:.7f}, {g_hi_band:.7f}], Breite {w_band:.3e}')
say(f'  Fensterbreite {w_win:.7f}; Zufallserwartung unter {len(inwin)} gleichverteilten Werten: {chance:.4f}')

traegt = bool(k0 and len(pure) == 83 and n_hits_z2 == 0 and n_hits_double == 0 and chance < 0.05)

say('== key values ==')
say(f'K0_pass = {1 if k0 else 0}')
say(f'n_pure = {len(pure)}')
say(f'n_in_window = {len(inwin)}')
say(f'n_hits_z2 = {n_hits_z2}')
say(f'n_hits_double = {n_hits_double}')
say(f'min_abs_z_reg = {min_abs_z:.10f}')
say(f'z_om = {z_om:+.10f}')
say(f'z_h9 = {z_h9:+.10f}')
say(f'g_lo_band = {g_lo_band:.10f}')
say(f'g_hi_band = {g_hi_band:.10f}')
say(f'w_band = {w_band:.10e}')
say(f'chance_expected = {chance:.10f}')
say(f'urteil_traegt = {1 if traegt else 0}')

with open(os.path.join(HERE, 'k988_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
json.dump({'K0_pass': bool(k0), 'n_pure': len(pure), 'n_in_window': len(inwin),
           'n_hits_z2': n_hits_z2, 'n_hits_double': n_hits_double,
           'min_abs_z_reg': min_abs_z, 'z_om': z_om, 'z_h9': z_h9,
           'g_lo_band': g_lo_band, 'g_hi_band': g_hi_band, 'w_band': w_band,
           'chance_expected': chance, 'urteil_traegt': traegt,
           'in_window_values': inwin,
           'rows': [{'g': g, 'r2': r2, 'm_tau': m, 'z': z, 'z_K': zk} for g, r2, m, z, zk in rows]},
          open(os.path.join(HERE, 'k988_daten.json'), 'w', encoding='utf-8'), indent=2)
