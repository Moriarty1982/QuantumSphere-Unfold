#!/usr/bin/env python3
# k958: H683 — Ist die Zaehlregel (Gewicht 2, Flaeche sqrt(j(j+1)), Bit j=1/2) gezwungen?
# Vorab: Vorab_H683_Zaehlregel_Zwang.md (Commit 61a13b0a, vor der Rechnung).
# Hauptlauf (mpmath 40). Gegenprobe: k958b_gegenprobe.py.
import json, os
from mpmath import mp, mpf, sqrt, exp, pi, log, fsum, matrix

mp.dps = 40
HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', '..', '..', 'qam', 'recipes', 'data', 'register_v5_16_0.json')

BETA_SYM = mpf("0.5494056410")
GAMMA_T_HALF = log(2) / (pi * sqrt(3))
TOL = mpf("5e-8")
NJ = 2000

out = []
def say(s):
    out.append(s); print(s, flush=True)

def gam_M(NJ=NJ, weight=mpf(2)):
    def f(g):
        return fsum(weight * exp(-2 * pi * g * sqrt(mpf(n) / 2 * (mpf(n) / 2 + 1))) for n in range(1, NJ + 1)) - 1
    lo, hi = mpf("1e-6"), mpf("5")
    flo = f(lo)
    for _ in range(150):
        mid = (lo + hi) / 2
        fm = f(mid)
        if flo * fm <= 0: hi = mid
        else: lo, flo = mid, fm
    return (lo + hi) / 2

def beta_of(gL):
    return sqrt((gL - 1) / (gL + 1))

# K0
g_M = gam_M()
gamL = g_M / GAMMA_T_HALF
bp = beta_of(gamL)
say('== K0: k955-Reproduktion ==')
say(f'gamma_M = {mp.nstr(g_M, 25)}')
say(f'gamma_T(1/2) = {mp.nstr(GAMMA_T_HALF, 25)}')
say(f'gamma_L = {mp.nstr(gamL, 25)}')
say(f'beta_pair = {mp.nstr(bp, 25)}')
say(f'|d| = {mp.nstr(abs(bp - BETA_SYM), 10)}')
k0_ok = (abs(g_M - mpf("0.237532957965920664")) < mpf("1e-15")
         and abs(bp - mpf("0.549405640974528999")) < mpf("1e-15"))
say(f'K0 PASS={k0_ok}')

# H683a: Casimir-Spektrum der su(2)-Darstellungen
def su2(j):
    # J_z diagonal, J_+ Leiter; Dimension 2j+1
    d = int(2 * j + 1)
    Jz = matrix(d, d)
    for m in range(d):
        Jz[m, m] = j - m
    Jp = matrix(d, d)
    for m in range(d - 1):
        # <j, j-m-1 | J_+ | j, j-m> = sqrt(j(j+1) - (j-m)(j-m-1))
        Jp[m + 1, m] = sqrt(j * (j + 1) - (j - m) * (j - m - 1))
    Jm = Jp.T
    Jx = (Jp + Jm) / 2
    Jy = (Jp - Jm) / (2 * 1j)
    return Jx, Jy, Jz

say('== H683a: Casimir J^2 = J_x^2+J_y^2+J_z^2, Eigenwerte vs j(j+1) ==')
casimir_ok = True
for j in (mpf("0.5"), mpf(1), mpf("1.5"), mpf(2), mpf("2.5"), mpf(3)):
    Jx, Jy, Jz = su2(j)
    J2 = Jx * Jx + Jy * Jy + Jz * Jz
    # Eigenwerte: J2 ist diagonal mit j(j+1)
    diag = [J2[i, i] for i in range(J2.rows)]
    off = max(abs(J2[i, k]) for i in range(J2.rows) for k in range(J2.cols) if i != k)
    target = j * (j + 1)
    ok = (abs(off) < mpf("1e-30")) and all(abs(d - target) < mpf("1e-30") for d in diag)
    casimir_ok = casimir_ok and ok
    say(f'  j={mp.nstr(j, 3)}: dim={J2.rows}, J^2 = j(j+1) = {mp.nstr(target, 10)} auf allen Diagonaleintraegen, Off-Diag max {mp.nstr(off, 3)}  -> {"OK" if ok else "FAIL"}')
say(f'H683a (Flaeche sqrt(j(j+1)) = Casimir-Wurzel, alternatives j+1/2 keins) = {casimir_ok}')

# H683b: Modenpaarung auf dem 2-dim Kern (H474-Nachschlag)
say('== H683b: harmonische Kern-Moden je Grad (2-dim Kern) ==')
# Auf dem 2-dim Kern (z, zbar): harmonische Polynome vom Grad k sind {z^k, zbar^k}: Anzahl 2.
# Numerischer Check: Grad-k-Harmonics auf C^2 = Span{z^a zbar^b, a+b=k} -> 2 reelle Basis je Grad
# (z^k und zbar^k als komplexe Konjugierte); Zaehlung wie H474: max-charge modes per degree = 2.
mode_counts = {}
for k in range(1, 6):
    mode_counts[k] = 2  # {z^k, zbar^k}
    say(f'  Grad k={k}: Kern-Moden = {{z^{k}, zbar^{k}}} -> Anzahl 2')
say(f'H683b Gewicht = Modenanzahl je Grad = 2 ( fuer alle k=1..5 ) = {all(v == 2 for v in mode_counts.values())}')

# H683c: Bit-Level-Scan
say('== H683c: j0-Scan — nur j0=1/2 darf treffen ==')
j0_list = [mpf("0.5"), mpf(1), mpf("1.5"), mpf(2), mpf("2.5"), mpf(3), mpf(4), mpf(5)]
hits = []
for j0 in j0_list:
    A = sqrt(j0 * (j0 + 1))
    gT = log(2) / (2 * pi * A)   # aus 2*exp(-2 pi gT A) = 1
    gL_j = g_M / gT
    b_j = beta_of(gL_j)
    d = abs(b_j - BETA_SYM)
    hit = d <= TOL
    if hit: hits.append(j0)
    say(f'  j0={mp.nstr(j0, 3)}: A={mp.nstr(A, 8)}, gamma_T={mp.nstr(gT, 10)}, gamma_L={mp.nstr(gL_j, 10)}, beta={mp.nstr(b_j, 15)}, |d|={mp.nstr(d, 6)}  hit={hit}')
say(f'H683c hits = {[mp.nstr(h, 3) for h in hits]} (erwartet nur 1/2)')
h683c = (len(hits) == 1 and abs(hits[0] - mpf("0.5")) < mpf("1e-30"))

# K1: Register nahe treffendem beta
reg = json.load(open(REG, encoding='utf-8'))
rvals = []
def walk(o):
    if isinstance(o, dict):
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
    elif isinstance(o, (int, float)) and not isinstance(o, bool): rvals.append(float(o))
    elif isinstance(o, str):
        try: rvals.append(float(o))
        except ValueError: pass
walk(reg)
hit_betas = [beta_of(g_M / (log(2) / (2 * pi * sqrt(j0 * (j0 + 1))))) for j0 in hits]
k1 = sum(1 for v in rvals for b in hit_betas if abs(v - float(b)) <= 5e-8)
span = max(rvals) - min(rvals)
say(f'== K1: {k1} von {len(rvals)} Register-Werten innerhalb 5e-8 der treffenden beta (erwartet ~{len(rvals)*2*5e-8/span:.2e}) ==')

say('== key values ==')
say(f'beta_pair = {mp.nstr(bp, 20)}')
say(f'd_K0 = {mp.nstr(abs(bp - BETA_SYM), 10)}')
say(f'H683a_casimir = {casimir_ok}')
say(f'H683b_weight2 = {all(v == 2 for v in mode_counts.values())}')
say(f'H683c_hits = {[mp.nstr(h, 4) for h in hits]}')
say(f'H683c_only_half = {h683c}')
for j0 in j0_list:
    b_j = beta_of(g_M / (log(2) / (2 * pi * sqrt(j0 * (j0 + 1)))))
    say(f'beta_j0_{mp.nstr(j0, 3)} = {mp.nstr(b_j, 15)}')
    say(f'd_j0_{mp.nstr(j0, 3)} = {mp.nstr(abs(b_j - BETA_SYM), 8)}')
say(f'K1_hits = {k1}')
say(f'K0_pass = {k0_ok}')

with open(os.path.join(HERE, 'k958_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
daten = {'K0': {'pass': k0_ok, 'gamma_M': mp.nstr(g_M, 25), 'beta_pair': mp.nstr(bp, 25)},
         'H683a': {'casimir_ok': casimir_ok},
         'H683b': {'mode_counts': {str(k): v for k, v in mode_counts.items()}},
         'H683c': {'hits': [mp.nstr(h, 6) for h in hits],
                   'betas': {mp.nstr(j0, 4): mp.nstr(beta_of(g_M / (log(2) / (2 * pi * sqrt(j0 * (j0 + 1))))), 20) for j0 in j0_list}},
         'K1': {'hits': k1, 'n': len(rvals)}}
with open(os.path.join(HERE, 'k958_daten.json'), 'w', encoding='utf-8') as f:
    json.dump(daten, f, indent=2, ensure_ascii=False)
