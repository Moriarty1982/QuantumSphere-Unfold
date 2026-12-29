#!/usr/bin/env python3
# k971: H696 — Selektionsregel gamma_Z vs 6*phi (Frame/Sektor), v5-r211.
# Vorab: Vorab_H696_Selektor.md (Commit 477e60cc, vor der Rechnung). Gegenprobe: k971b (mpmath).
import json, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REG = os.path.join(ROOT, 'qam', 'recipes', 'data', 'register_v5_16_0.json')
TOL = 5e-8
NUM = re.compile(r'[0-9]+(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?')

out = []
def say(s):
    out.append(s); print(s, flush=True)

reg = json.load(open(REG, encoding='utf-8'))
raw = open(REG, encoding='utf-8').read()

GTH = math.log(2) / (math.pi * math.sqrt(3))
BETA = 0.54940564097452899867
Z3 = 0.0395773
G_Z = 0.2375329580
G_K = 6 * Z3
MT_PDG, SMT_PDG = 1776.93, 0.09

def beta_of(gL):
    return math.sqrt((gL - 1) / (gL + 1))

# m_tau via theta = (pi/4 - g/2)/3, rho^2 aus m_e/m_mu (k224-Formel)
ME, MMU = 0.51099895, 105.6583755
K3 = [0, 1, 2]
def ratios(r2, th):
    s = [1 + 2 * math.sqrt(r2) * math.cos(th + 2 * math.pi * k / 3) for k in K3]
    m = sorted(x * x for x in s)
    return [m[0] / m[1], m[2] / m[1]]
from scipy.optimize import brentq
def mtau(g):
    th = (math.pi / 4 - g / 2) / 3
    r2 = brentq(lambda r: ratios(r, th)[0] - ME / MMU, 0.49, 0.52)
    return ratios(r2, th)[1] * MMU

say('== K0: beide Pfade ==')
b_z = beta_of(G_Z / GTH)
mt_k = mtau(G_K)
say(f'  beta(gamma_Z/gamma_T) = {b_z!r}, |d| zu beta_sym = {abs(b_z - BETA):.3e} (K0a <= 1e-10: {abs(b_z - BETA) <= 1e-10})')
say(f'  m_tau(6*Z3) = {mt_k:.4f}, z vs PDG2026 = {(mt_k - MT_PDG) / SMT_PDG:.4f} (K0b: Koide traegt)')
k0 = abs(b_z - BETA) <= 1e-10 and abs((mt_k - MT_PDG) / SMT_PDG) < 1
say(f'K0_pass = {1 if k0 else 0}')

# Floats + Tokens + Kombis (wie k968)
vals = []
def walk(o):
    if isinstance(o, dict):
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
    elif isinstance(o, bool): return
    elif isinstance(o, (int, float)): vals.append(float(o))
    elif isinstance(o, str):
        try: vals.append(float(o))
        except ValueError:
            for m in NUM.finditer(o): vals.append(float(m.group(0)))
walk(reg)
tokens = {'gamma_Z': G_Z, '6Z3': G_K, 'gamma_T_half': GTH, 'beta_sym': 0.5494056410,
          'K23': 2/3, 'Z3': Z3, 'half': 0.5, 'ln3': math.log(3), 'pi_4': math.pi/4,
          'gamma_L_Z': G_Z/GTH, 'gamma_L_6Z3': G_K/GTH}
cands = list(dict.fromkeys(vals)) + list(tokens.values())
for a in tokens.values():
    for b in tokens.values():
        if b != 0:
            cands += [a+b, a-b, a*b, a/b]
    cands += [2*a, a/2, a*a, math.sqrt(abs(a))]
cands = list(dict.fromkeys(cands))

say('== H696a: Selektor-Scan r = gamma_Z/(6*Z3) ==')
r = G_Z / G_K
say(f'  r = {r!r}')
hits = [(c, sh) for c in cands for sh in (0.0, 0.5, -0.5) if abs(c + sh - r) <= TOL]
hits_real = [(c, sh) for c, sh in hits if not (sh == 0.0 and abs(c - r) < 1e-12)]
say(f'  Treffer gesamt: {len(hits)}, davon tautologisch (r selbst): {len(hits) - len(hits_real)}, echt: {len(hits_real)}')
for c, sh in hits[:8]:
    say(f'    {c!r} shift {sh} |d|={abs(c+sh-r):.2e}')

say('== H696b: Delta-gamma_L = gamma_L(Z) - gamma_L(6Z3) ==')
dgL = G_Z / GTH - G_K / GTH
say(f'  d_gamma_L = {dgL!r}')
hits2 = [(c, sh) for c in cands for sh in (0.0, 0.5, -0.5) if abs(c + sh - dgL) <= TOL]
hits2_real = [(c, sh) for c, sh in hits2 if not (sh == 0.0 and abs(c - dgL) < 1e-12)]
say(f'  Treffer gesamt: {len(hits2)}, davon tautologisch: {len(hits2) - len(hits2_real)}, echt: {len(hits2_real)}')
for c, sh in hits2[:8]:
    say(f'    {c!r} shift {sh} |d|={abs(c+sh-dgL):.2e}')

say('== H696c: Struktur (H416/H417) ==')
say('  85 Welten aus 8 diskreten Wahlen, kein Mass -> Selektor nicht aus Dynamik herleitbar;')
say('  Zuordnung (Frame-Groessen <- gamma_Z, Massen <- 6*phi) bleibt gesetzte, daten-konsistente Aufteilung.')

say('== key values ==')
say(f'K0_pass = {1 if k0 else 0}')
say(f'r = {r!r}')
say(f'hits_r = {len(hits)}'); say(f'hits_r_echt = {len(hits_real)}')
say(f'd_gamma_L = {dgL!r}')
say(f'hits_dgL = {len(hits2)}'); say(f'hits_dgL_echt = {len(hits2_real)}')
say(f'beta_via_Z = {b_z!r}')
say(f'mtau_via_6Z3 = {mt_k!r}')

with open(os.path.join(HERE, 'k971_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
json.dump({'K0_pass': bool(k0), 'r': r, 'hits_r': len(hits), 'hits_r_echt': len(hits_real), 'hits_r_list': [[c, sh] for c, sh in hits],
           'd_gamma_L': dgL, 'hits_dgL': len(hits2), 'hits_dgL_echt': len(hits2_real), 'beta_via_Z': b_z, 'mtau_via_6Z3': mt_k},
          open(os.path.join(HERE, 'k971_daten.json'), 'w', encoding='utf-8'), indent=2)
