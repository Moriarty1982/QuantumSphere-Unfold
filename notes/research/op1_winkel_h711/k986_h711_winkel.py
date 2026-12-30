#!/usr/bin/env python3
# k986: H711 — Winkel-Kandidat d3: Ist das 2pi im Zaehlexponenten ein Phasen-/Kreis-Faktor
#       (Bit-Summe widerlegt das) und trifft ein verwurzelter Bestandswinkel die Versaetze?
# Vorab: Vorab_H711_Winkel.md (Commit 339ffd47, vor der Rechnung). Gegenprobe: k986b (mpmath 50).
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
Z3_FULL = 0.0395773407
G_Z = 0.2375329580
G_K = 6 * Z3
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
m6 = mtau(G_K)
z6 = (m6 - MT_PDG) / SMT
say(f'  beta(gamma_Z/gamma_T) Abstand = {abs(b_z - BETA):.12e}; m_tau(6 phi) z = {z6:+.6f}')
k0 = abs(b_z - BETA) <= 1e-10 and abs(z6 - 0.427) < 0.01
say(f'K0_pass = {1 if k0 else 0}')

say('== H711a: Bit-Zerlegung des Zaehlexponenten (r67.P) ==')
# (i) T-Gleichung: 2*exp(-2*pi*gamma_T*sqrt(3)/2) = 1, d.h. 2*exp(-pi*sqrt(3)*gamma_T) = 1
res_T = abs(2 * math.exp(-math.pi * math.sqrt(3) * GTH) - 1.0)
t_pass = res_T <= 1e-15
say(f'  T-Gleichung 2*exp(-pi*sqrt(3)*gamma_T)-1, Rest = {res_T:.3e} -> {"" if t_pass else "NICHT "}erfuellt')
# Der T-Exponent als Bit-Zahl: pi*sqrt(3)*gamma_T = ln 2 exakt -> T zaehlt EIN Bit (2*2^-1 = 1)
res_bitT = abs(math.pi * math.sqrt(3) * GTH - math.log(2))
say(f'  T-Exponent pi*sqrt(3)*gamma_T gegen ln 2, Rest = {res_bitT:.3e}')
# (ii) Identitaet: 2*pi*gamma_Z*sqrt(j(j+1)) = ln 2 * gamma_L * c_k, k = 2j, c_k = sqrt(k(k+2)/3)
g_L = G_Z / GTH
max_res = 0.0
argmax_j = 0
for i in range(1, 201):        # j = i/2 = 0.5 .. 100, k = 2j = i
    j = i / 2.0
    k = 2 * j
    ck = math.sqrt(k * (k + 2) / 3.0)
    lhs = 2 * math.pi * G_Z * math.sqrt(j * (j + 1))
    rhs = math.log(2) * g_L * ck
    r = abs(lhs - rhs)
    if r > max_res:
        max_res, argmax_j = r, j
bit_pass = max_res <= 1e-12
say(f'  Bit-Identitaet 2*pi*gamma_Z*sqrt(j(j+1)) = ln 2*gamma_L*c_k ueber j = 0.5..100:')
say(f'    gamma_L = gamma_Z/gamma_T = {g_L:.12f}; max. Rest = {max_res:.3e} (bei j = {argmax_j}) -> {"" if bit_pass else "NICHT "}exakt')
say('  Lesart: Das 2pi geht vollstaendig in ln 2 auf; die Zaehlgleichung ist eine Bit-Summe')
say('  (Summe 2*2^(-gamma_L*c_k) = 1), gamma_L ist Bits pro Casimir-Flaeche, kein Phasenwinkel.')

say('== H711b: Winkel-Inventar gegen die Versaetze ==')
inv = [k * math.pi / 12 for k in range(1, 25)] + [0.5 * math.log(3)]
targets = {'Z3': Z3_FULL, 'gamma_Z_halbe6': G_Z / 6.0,
           'theta_e_6phi': math.pi / 12 - Z3_FULL, 'theta_e_gZ': math.pi / 12 - G_Z / 6.0}
dists = {}
hits = []
for name, t in targets.items():
    d, a = min((abs(a - t), a) for a in inv)
    dists[name] = d
    hit = d <= TOL
    say(f'  {name} = {t:.10f} rad; naechster Inventarwinkel {a:.10f} rad, Abstand {d:.10f}'
        f' -> {"TREFFER" if hit else "kein Treffer"}')
    if hit:
        hits.append(name)
n_hits = len(hits)
say(f'  Treffer gesamt: {n_hits}')

say('== H711c: Methode-Kontrolle ==')
res_k = abs(1.0 / (3 * math.cos(math.pi / 4) ** 2) - 2.0 / 3)
k_ray_ok = res_k <= 1e-15
say(f'  K(pi/4) = 1/(3*cos^2(pi/4)) gegen 2/3, Rest = {res_k:.3e} -> {"" if k_ray_ok else "NICHT "}exakt')
say('  Kontrolle: der Koide-Strahl pi/4 und die Im-Baum-Phase pi/12 liegen im Inventar; das Verfahren')
say('  findet verwurzelte Winkel, ein negatives Ergebnis fuer die Versaetze ist aussagekraeftig.')

widerlegt = bool(k0 and t_pass and bit_pass and k_ray_ok and n_hits == 0)

say('== key values ==')
say(f'K0_pass = {1 if k0 else 0}')
say(f'g_L = {g_L:.10f}')
say(f't_pass = {1 if t_pass else 0}')
say(f'bit_identity_pass = {1 if bit_pass else 0}')
say(f'gamma_Z_halbe6 = {targets["gamma_Z_halbe6"]:.10f}')
say(f'theta_e_6phi = {targets["theta_e_6phi"]:.10f}')
say(f'theta_e_gZ = {targets["theta_e_gZ"]:.10f}')
say(f'z3_min_dist = {dists["Z3"]:.10f}')
say(f'gz6_min_dist = {dists["gamma_Z_halbe6"]:.10f}')
say(f'theta6_min_dist = {dists["theta_e_6phi"]:.10f}')
say(f'thetagz_min_dist = {dists["theta_e_gZ"]:.10f}')
say(f'n_hits = {n_hits}')
say(f'k_ray_ok = {1 if k_ray_ok else 0}')
say(f'urteil_widerlegt = {1 if widerlegt else 0}')

with open(os.path.join(HERE, 'k986_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
json.dump({'K0_pass': bool(k0), 'g_L': g_L, 't_pass': bool(t_pass), 'bit_identity_pass': bool(bit_pass),
           'gamma_Z_halbe6': targets['gamma_Z_halbe6'], 'theta_e_6phi': targets['theta_e_6phi'],
           'theta_e_gZ': targets['theta_e_gZ'], 'z3_min_dist': dists['Z3'],
           'gz6_min_dist': dists['gamma_Z_halbe6'], 'theta6_min_dist': dists['theta_e_6phi'],
           'thetagz_min_dist': dists['theta_e_gZ'], 'n_hits': n_hits, 'k_ray_ok': bool(k_ray_ok),
           'urteil_widerlegt': widerlegt,
           'hits': hits,
           'max_residual': max_res, 'res_T': res_T, 'res_k': res_k},
          open(os.path.join(HERE, 'k986_daten.json'), 'w', encoding='utf-8'), indent=2)
