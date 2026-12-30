#!/usr/bin/env python3
# k995: H720 — ρ-Rest-Sonde (Audit + exakte Algebra/Numerik), v5-r234.
# Vorab: Vorab_H720_rho_Rest_Sonde.md (vor der Rechnung committet).
# Gegenprobe: k995b_gegenprobe.py (mpmath 50, umgekehrte Traversale, Polynomwurzeln statt Cos-Form,
#             findroot statt Bisektion, Substring-Zitate aus k995_daten.json).
# Aufruf: python k995_h720_rho_rest.py > k995_out.txt
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

HERE = os.path.dirname(os.path.abspath(__file__))

def find_root():
    p = HERE
    for _ in range(6):
        if os.path.isfile(os.path.join(p, 'qam', 'recipes', 'data', 'register_v5_16_0.json')):
            return p
        p = os.path.dirname(p)
    raise RuntimeError('repo root not found')
ROOT = find_root()
REG = os.path.join(ROOT, 'qam', 'recipes', 'data', 'register_v5_16_0.json')

out = []
def say(s):
    out.append(s)
    print(s, flush=True)

def f10(x):
    return '%.10f' % float(x)

def f12(x):
    return '%.12f' % float(x)

def f3e(x):
    return '%.3e' % float(x)

def f4(x):
    return '%.4f' % float(x)

def f3ep(x):
    return '%+.3e' % float(x)

def val(name, x, sci=False):
    say(name + ' = ' + (f3e(x) if sci else f10(x)))

# ---------------- Konstanten (Bestand, 10 Dezimalen; Schranken nicht darunter) ----------------
from mpmath import mp, mpf, pi as mpi, atan as matan, tan as mtan, cos as mcos, sin as msin, \
    sqrt as msqrt, asin as masin, atanh as matanh, findroot, sign
mp.dps = 50
PHI = mpf('0.0395773407')            # gemessener Versatz (P0, H158d)
RHO_STAR = mpf('0.0793204104')        # Beimischung rho* = alpha/alpha' (H167d2)
DSTAR = mpf('0.2222220470731')        # gemessene Phase delta* (k362)
BETA = mpf('0.5494056410')            # beta_sym (Register)
GZ = mpf('0.2375329580')             # Zaehlwert gamma_Z (10 Dezimalen)
ME = mpf('0.51099895')               # k525 INPUTS, PDG
MMU = mpf('105.6583755')
MTAU = mpf('1776.93')
DELTA_E = mpi / 12 - PHI             # 0,2222220471
DELTA_EXP = mpf('0.2222217')          # H158d
SIG_DEL = mpf('7.8e-7')              # H158d
TWO_THIRDS = mpf(2) / 3

# ---------------- K0: Register + Basis-Numerik ----------------
reg = json.load(open(REG, encoding='utf-8'))
ms = reg.get('model_state', [])
entries = reg.get('entries', [])
deps = reg.get('dependencies', {})
set_items = sum(len(b.get('set', [])) for b in deps.values() if isinstance(b.get('set', []), list))
classes = {}
for m in ms:
    classes[m.get('class', '?')] = classes.get(m.get('class', '?'), 0) + 1

def dep_keys(e):
    d = e.get('depends_on', '')
    if isinstance(d, list):
        return [str(x) for x in d]
    return [p.strip() for p in re.split(r'[,;]', str(d)) if p.strip()]

graph = {}
for e in entries:
    blocks = [k for k in dep_keys(e) if k in deps]
    sets = []
    for b in blocks:
        sets.extend(deps[b].get('set', []) or [])
    graph[e['id']] = sorted(set(sets))
BETA_TOKENS = ('counting', 'beta_sym', 'S2', 'postulate J', 'Casimir', 'weight 2', 'area')
all_set = sorted({s for g in graph.values() for s in g})
load_bearing = sorted({s for s in all_set if any(t.lower() in s.lower() for t in BETA_TOKENS)})

k0_ok = (len(entries) == 27 and len(deps) == 15 and len(ms) == 21
         and classes.get('set', 0) == 14 and classes.get('measured', 0) == 3
         and classes.get('derived', 0) == 3
         and classes.get('derived (under S6, S8, B4)', 0) == 1
         and set_items == 44 and len(load_bearing) == 7)
say('== K0: Register (v5.16.0, nur lesend) + Basiswerte ==')
say(f'  entries {len(entries)}/27; dependencies {len(deps)}/15; model_state {len(ms)}/21; '
    f'Klassen set/measured/derived/derived-unter = {classes.get("set", 0)}/{classes.get("measured", 0)}/'
    f'{classes.get("derived", 0)}/{classes.get("derived (under S6, S8, B4)", 0)} (erwartet 14/3/3/1); '
    f'set-Items {set_items}/44; beta-LB {len(load_bearing)}/7')
say(f'  phi = {PHI}; delta_e = {f10(DELTA_E)}; rho* = {RHO_STAR}; gamma_Z = {GZ}; DSTAR = {DSTAR}')
val('K0_pass', 1.0 if k0_ok else 0.0)

# ---------------- H720a: Identitaetskette (exakt + mpmath 50) ----------------
say('')
say('== H720a: Identitaetskette ==')
import sympy as sp
phi_s = sp.Symbol('phi', positive=True)
exact_gap = sp.simplify(sp.pi / 6 - 2 * (sp.pi / 12 - phi_s) - 2 * phi_s)
exact_ok = (exact_gap == 0)
say(f'  (i) sympy exakt: pi/6 - 2*(pi/12 - phi) - 2*phi = {exact_gap} '
    f'(die H167d2-Form tan(pi/6 - 2 delta*) und die H717-Form tan 2x sind dieselbe Gleichung)')
tan_2phi = mtan(2 * PHI)
rel_a = abs(tan_2phi - RHO_STAR) / RHO_STAR
say(f'  (ii) tan(2*phi) = {f12(tan_2phi)}; |tan(2*phi) - rho*|/rho* = {f3e(rel_a)} '
    f'(Schranke 1e-7; H717: 4,9e-11)')
val('h720a_tan2phi', tan_2phi)
val('h720a_rel', rel_a, sci=True)
delta_back = mpi / 12 - matan(RHO_STAR) / 2
d_back = abs(delta_back - DELTA_E)
say(f'  (iii) delta_e rueckwaerts aus pi/12 - (1/2) arctan(rho*) = {f12(delta_back)}; '
    f'|diff zu delta_e| = {f3e(d_back)} (Schranke 1e-9; H717: 2,4e-11)')
val('h720a_delta_back', delta_back)
val('h720a_dback', d_back, sci=True)
# (iv) drei Zweig-Betraege aus der Minimums-Bedingung an DSTAR (k362-Reproduktion)
targets = []
for sgv in (+1, -1):
    for m in range(3):
        for k in range(2):
            dm = sgv * DSTAR + 2 * mpi * m / 3 + k * mpi
            X_, Y_ = -mcos(2 * dm), -msin(2 * dm)
            alphap_ = -Y_
            targets.append(X_ / alphap_)
mags = sorted({mp.nint(abs(t) * mpf(10) ** 12) / mpf(10) ** 12 for t in targets})
k362_ref = [mpf('0.0793204104'), mpf('1.4530941754'), mpf('2.0998653833')]
say(f'  (iv) Zielverhaeltnisse aus 2 delta = atan2(Y, X) + pi an DSTAR: Betraege '
    f'{f10(mags[0])}, {f10(mags[1])}, {f10(mags[2])} (k362: 0,0793204104; 1,4530941754; 2,0998653833)')
for i, (mm_, rr_) in enumerate(zip(mags, k362_ref)):
    val(f'h720a_branch{i + 1}', mm_)
    val(f'h720a_branchdiff{i + 1}', abs(mm_ - rr_), sci=True)
branch_ok = all(abs(mm_ - rr_) <= mpf('1e-9') for mm_, rr_ in zip(mags, k362_ref))
a_ok = bool(exact_ok) and rel_a <= mpf('1e-7') and d_back <= mpf('1e-9') and branch_ok
say(f'  H720a: {"PASS" if a_ok else "FAIL"} (exakt {exact_ok}, rel {f3e(rel_a)} <= 1e-7, '
    f'rueckwaerts {f3e(d_back)} <= 1e-9, Zweige {branch_ok})')
val('h720a_pass', 1.0 if a_ok else 0.0)

# ---------------- H720b: Zwei-rho-Trennung ----------------
say('')
say('== H720b: Zwei-rho-Trennung (rho_M hergeleitet aus phi vs rho* derivat aus x) ==')
kappa = 4 * msqrt(mpf(2) / 3) * msin(PHI / 2)
kappa2 = 32 * msin(PHI / 2) ** 2 / 3
rho_m = msqrt((16 * mcos(PHI) - 7) / 9)
kappa_check = 1 - rho_m ** 2 - kappa2 / 3
rho_m_ref = mpf('0.9993036858')      # H496: Seed-Fit 0,9993036858181
say(f'  rho_M = sqrt((16 cos phi - 7)/9) = {f12(rho_m)} (H496: 0,9993036858; Seed-Fit-Rest 6,9e-42)')
say(f'  kappa = 4*sqrt(2/3)*sin(phi/2) = {f10(kappa)}; Kontrolle 1 - rho_M^2 - kappa^2/3 = {f3e(kappa_check)}')
say(f'  rho* = tan 2 phi = {f10(tan_2phi)}; Trennung: |rho_M - 1| = {f3e(1 - rho_m)} gegen rho* = {f3e(tan_2phi)} '
    f'(Faktor ~114) — zwei verschiedene Parameter: rho_M aus der Spur-Bedingung der vollen Matrix (H496, hergeleitet), '
    f'rho* aus der Minimums-Bedingung des Oktant-Zweigs (H167c, Identitaet auf x)')
val('h720b_rho_m', rho_m)
val('h720b_rhom_diff', abs(rho_m - rho_m_ref), sci=True)
val('h720b_kappa', kappa)
val('h720b_kappa_check', kappa_check, sci=True)
val('h720b_rhom_minus_1', 1 - rho_m)
b_ok = abs(rho_m - rho_m_ref) <= mpf('1e-8') and abs(kappa_check) <= mpf('1e-40')
say(f'  H720b: {"PASS" if b_ok else "FAIL"}')
val('h720b_pass', 1.0 if b_ok else 0.0)

# ---------------- H720c: gemessene Anker, Ueberbestimmung quantifiziert ----------------
say('')
say('== H720c: gemessene Anker — Oktant-Relation gegen die drei Quotienten (k525-Massen, PDG) ==')
K_meas = (ME + MMU + MTAU) / (msqrt(ME) + msqrt(MMU) + msqrt(MTAU)) ** 2
K_dev = K_meas - TWO_THIRDS
say(f'  K gemessen (sum m / (sum sqrt m)^2, k525-Massen {ME}, {MMU}, {MTAU}) = {f10(K_meas)}; '
    f'K - 2/3 = {f3e(K_dev)} (k727: -2,203e-6)')

def lam_k(d, k):
    return 1 + msqrt(2) * mcos(d + 2 * mpi * k / 3)

def evs(d):
    return sorted([lam_k(d, 0), lam_k(d, 1), lam_k(d, 2)])

def delta_of(rho):
    return mpi / 12 - matan(rho) / 2

d_star = delta_of(tan_2phi)
ev = evs(d_star)
say(f'  Oktant-Zweig: delta(rho*) = pi/12 - (1/2) arctan(rho*) = {f12(d_star)} (= delta_e, exakt); '
    f'Spektrum (a = 1, r = 1/sqrt2) ev_s/ev_m/ev_l = {f10(ev[0])} / {f10(ev[1])} / {f10(ev[2])}')
val('h720c_ev_s', ev[0])
val('h720c_ev_m', ev[1])
val('h720c_ev_l', ev[2])
K_model = (ev[0] ** 2 + ev[1] ** 2 + ev[2] ** 2) / (ev[0] + ev[1] + ev[2]) ** 2
say(f'  Modell-K am Punkt: {f12(K_model)} (exakt 2/3, die Spur des Zirkulanten; Rest {f3e(K_model - TWO_THIRDS)})')
val('h720c_K_model_dev', K_model - TWO_THIRDS, sci=True)

R_em_m = (ev[0] / ev[1]) ** 2
R_mt_m = (ev[1] / ev[2]) ** 2
R_et_m = (ev[0] / ev[2]) ** 2
R_em_meas = ME / MMU
R_mt_meas = MMU / MTAU
R_et_meas = ME / MTAU
res_em = (R_em_m - R_em_meas) / R_em_meas
res_mt = (R_mt_m - R_mt_meas) / R_mt_meas
res_et = (R_et_m - R_et_meas) / R_et_meas
say(f'  m_e/m_mu: Modell {f10(R_em_m)} gegen gemessen {f10(R_em_meas)}; relativ {f3ep(res_em)}')
say(f'  m_mu/m_tau: Modell {f10(R_mt_m)} gegen gemessen {f10(R_mt_meas)}; relativ {f3ep(res_mt)}')
say(f'  m_e/m_tau: Modell {f10(R_et_m)} gegen gemessen {f10(R_et_meas)}; relativ {f3ep(res_et)}')
val('h720c_R_em_model', R_em_m)
val('h720c_R_mt_model', R_mt_m)
val('h720c_R_et_model', R_et_m)
val('h720c_R_em_meas', R_em_meas)
val('h720c_R_mt_meas', R_mt_meas)
val('h720c_R_et_meas', R_et_meas)
val('h720c_res_em', res_em, sci=True)
val('h720c_res_mt', res_mt, sci=True)
val('h720c_res_et', res_et, sci=True)

# Inversionen: jeder gemessene Quotient einzeln gegen die Oktant-Relation
def ratio_of(rho, which):
    e = evs(delta_of(rho))
    if which == 'em':
        return (e[0] / e[1]) ** 2
    if which == 'mt':
        return (e[1] / e[2]) ** 2
    return (e[0] / e[2]) ** 2

def invert(target, which):
    lo, hi = mpf('1e-8'), mpf('0.5')
    f_lo, f_hi = ratio_of(lo, which) - target, ratio_of(hi, which) - target
    assert sign(f_lo) != sign(f_hi), f'Monotonie-Verletzung bei {which}'
    for _ in range(200):
        mid = (lo + hi) / 2
        if sign(ratio_of(mid, which) - target) == sign(f_lo):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2

rho_em = invert(R_em_meas, 'em')
rho_mt = invert(R_mt_meas, 'mt')
rho_et = invert(R_et_meas, 'et')
spread = max(rho_em, rho_mt, rho_et) - min(rho_em, rho_mt, rho_et)
spread_rel = spread / tan_2phi
say('  Inversionen (Bisektion, 200 Iterationen):')
say(f'    aus m_e/m_mu:   rho = {f12(rho_em)} (relativ zu tan 2phi: {f3ep((rho_em - tan_2phi) / tan_2phi)})')
say(f'    aus m_mu/m_tau: rho = {f12(rho_mt)} (relativ zu tan 2phi: {f3ep((rho_mt - tan_2phi) / tan_2phi)})')
say(f'    aus m_e/m_tau:  rho = {f12(rho_et)} (relativ zu tan 2phi: {f3ep((rho_et - tan_2phi) / tan_2phi)})')
say(f'  Spread der drei Inversionen: {f3e(spread)} (relativ {f3e(spread_rel)}; Schranke 1e-3) — '
    f'das Koide-Residuum im rho*-Raum: ein Parameter, drei gemessene Quotienten')
val('h720c_rho_em_inv', rho_em)
val('h720c_rho_mt_inv', rho_mt)
val('h720c_rho_et_inv', rho_et)
val('h720c_spread_rel', spread_rel, sci=True)
# Eindeutigkeit: genau ein Vorzeichenwechsel je Quotient auf 400 Stuetzpunkten
uniq_ok = True
for which, target in (('em', R_em_meas), ('mt', R_mt_meas), ('et', R_et_meas)):
    xs = [mpf('1e-8') + (mpf('0.5') - mpf('1e-8')) * i / 400 for i in range(401)]
    fs = [ratio_of(x, which) - target for x in xs]
    changes = sum(1 for i in range(400) if sign(fs[i]) != sign(fs[i + 1]))
    say(f'    Eindeutigkeit {which}: {changes} Vorzeichenwechsel auf 401 Stuetzpunkten (erwartet 1)')
    uniq_ok = uniq_ok and (changes == 1)

# Phasen-Anker (H158d): delta_exp -> rho_exp
rho_exp = mtan(mpi / 6 - 2 * DELTA_EXP)
sig_rho = 2 * (1 + rho_exp ** 2) * SIG_DEL
z_rho = (tan_2phi - rho_exp) / sig_rho
say(f'  Phasen-Anker: rho_exp = tan(pi/6 - 2*delta_exp) = {f10(rho_exp)} ± {f3e(sig_rho)}; '
    f'z(tan 2phi vs rho_exp) = {f4(z_rho)} (dieselbe 0,445-Spanne wie H716, umgekehrtes Vorzeichen der Richtung)')
val('h720c_rho_exp', rho_exp)
val('h720c_z_rho_exp', z_rho)
c_ok = (spread_rel <= mpf('1e-3') and uniq_ok
        and abs(z_rho) <= 1 and abs(K_dev + mpf('2.203e-6')) <= mpf('1e-8'))
say(f'  H720c: {"PASS" if c_ok else "FAIL"} (Spread {f3e(spread_rel)} <= 1e-3; Eindeutigkeit {uniq_ok}; '
    f'K-Abweichung reproduziert: {f3e(K_dev)})')
val('h720c_K_dev', K_dev, sci=True)
val('h720c_pass', 1.0 if c_ok else 0.0)

# ---------------- H720d: Kandidaten-Audit (nur lesend, kein Fishing) ----------------
say('')
say('== H720d: Kandidaten-Audit — Reproduktion der bestehenden Suchen, keine neue Suche ==')
sgn_targets = sorted({mp.nint(t * mpf(10) ** 12) / mpf(10) ** 12 for t in targets})
L = {'9/10': mpf('0.9'), '10/9': mpf(10) / 9, '1/10': mpf('0.1'), '1/9': mpf(1) / 9, '1/19': mpf(1) / 19,
     '1/2': mpf('0.5'), '2': mpf(2), '1/3': mpf(1) / 3, '2/3': mpf(2) / 3, '2/9': mpf(2) / 9,
     '1/sqrt2': mpf(2) ** mpf('-0.5'), 'sqrt2': mpf(2) ** mpf('0.5'), '1/sqrt3': mpf(3) ** mpf('-0.5'),
     'sqrt3': mpf(3) ** mpf('0.5'), 'beta_sym': BETA, 'beta_sym^2': BETA ** 2,
     'eps0': matanh(BETA), 'gamma_M': mpf('0.237533'), 'gamma_M/2': mpf('0.237533') / 2,
     '1/(4pi)': 1 / (4 * mpi), 'alpha_em': 1 / mpf('137.035999')}
hits = 0
best = (mpf(9), None, None)
for nm, vv in L.items():
    for sgv in (+1, -1):
        for tt in sgn_targets:
            rel = abs(sgv * vv - tt) / abs(tt)
            if rel < mpf('1e-4'):
                hits += 1
            if rel < best[0]:
                best = (rel, ('+' if sgv > 0 else '-') + nm, tt)
say(f'  H167d1 reproduziert: {2 * len(L)} Kandidaten (21 Werte x 2 Vorzeichen) gegen {len(sgn_targets)} Zielverhaeltnisse, '
    f'Schwelle rel < 1e-4: {hits} Treffer (k362: 0)')
say(f'  naechster Kandidat: {best[1]} gegen {f10(best[2])}, relativ {f3e(best[0])} (k362: +1/(4pi) gegen +0,079320, 3,24e-3)')
val('h720d_hits', float(hits))
val('h720d_best_rel', best[0], sci=True)
d1_ok = hits == 0 and abs(best[0] - mpf('3.24e-3')) <= mpf('1e-4') and best[1] == '+1/(4pi)'

t170 = masin(BETA) - matan(BETA)
rel170 = abs(t170 - tan_2phi) / tan_2phi
half170 = abs(t170 / 2 - mtan(PHI)) / mtan(PHI)
say(f'  H170e reproduziert: arcsin(beta_sym) - arctan(beta_sym) = {f10(t170)} (k371: 0,0792660); '
    f'relativ zu tan 2x: {f3e(rel170)} (k371: 6,9e-4); Haelfte gegen tan x: {f3e(half170)} (k371: 8,8e-4) — als Gleichung ausgeschlossen')
val('h720d_h170e_val', t170)
val('h720d_h170e_rel', rel170, sci=True)
val('h720d_h170e_half', half170, sci=True)
e170_ok = (abs(t170 - mpf('0.0792660')) <= mpf('1e-6') and abs(rel170 - mpf('6.9e-4')) <= mpf('1e-4'))

one_over_4pi = 1 / (4 * mpi)
say(f'  Negativkontrolle: 1/(4pi) = {f10(one_over_4pi)} liegt {f3e(abs(one_over_4pi - RHO_STAR) / RHO_STAR)} neben rho* — '
    f'bei einer Eingabepraezision von 4e-10 (x_A-Sigma 3,88e-10) ist das kein Treffer und wird nicht gefoerdert')
say('  H170e-Beinahe-Treffer ebenso: 6,9e-4 >> 4e-10 — ausgeschlossen (H170e), kein Fishing')
d_ok = d1_ok and e170_ok
say(f'  H720d: {"PASS" if d_ok else "FAIL"} (H167d1 {d1_ok}; H170e {e170_ok}; keine neue Kandidaten-Suche)')
val('h720d_pass', 1.0 if d_ok else 0.0)

# ---------------- H720e: Fundstellen (je Datei + Muster + Zitat) ----------------
say('')
say('== H720e: Fundstellen-Audit ==')
FUND = [
 ('f01_h166_vorlage', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h166/Ergebnis_H166_Phase_der_Nebendiagonale.md',
  r'Messgr', 'Definition (delta* als Messgroesse, Vorlage von H167)'),
 ('f02_h167_rho_def', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h167/Ergebnis_H167_Skala_Setzung_Dipol.md',
  r'ρ\* = α/α′ = ±tan\(π/6 − 2δ', 'Definition (rho* = alpha/alpha\')'),
 ('f03_h167d2_identitaet', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h167/Ergebnis_H167_Skala_Setzung_Dipol.md',
  r'hergeleitet ist ρ\* nicht', 'Identitaet + offene Stelle (rho* nicht hergeleitet, kein Treffer)'),
 ('f04_h167d1_kandidaten', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h167/Ergebnis_H167_Skala_Setzung_Dipol.md',
  r'42 Kandidaten gegen 6 Zielverhältnisse', 'ausgeschlossene Suche (42 Kandidaten, 0 Treffer)'),
 ('f05_h167c_arctan', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h167/Ergebnis_H167_Skala_Setzung_Dipol.md',
  r'δ − π/12 = −½ arctan\(α/α′\)', 'hergeleitet (Oktant-Minimums-Bedingung)'),
 ('f06_h167c_exponent', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h167/Ergebnis_H167_Skala_Setzung_Dipol.md',
  r'2,0013', 'gemessen (m_e/m_tau gegen alpha/alpha\', Exponent 2,0013)'),
 ('f07_h167_fork', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h167/Ergebnis_H167_Skala_Setzung_Dipol.md',
  r'q/α′ = −0,0852479', 'Lesart-Fork (Ordnung-6-Weg, ebenfalls klein)'),
 ('f08_h168_zweige', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h168/Ergebnis_H168_Skala_und_Sektoren.md',
  r'Zweig', 'Kontext (Zweigwahl, Skala und Sektoren)'),
 ('f09_h169e_beimischung', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h169/Ergebnis_H169_Projektor_und_Ladungsmischung.md',
  r'0,0793204 \(= tan 2x\)', 'Identitaet (Beimischung tan 2x, beide Sektoren)'),
 ('f10_h169_bilanz', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h169/Ergebnis_H169_Projektor_und_Ladungsmischung.md',
  r'die Beimischung tan 2x', 'offene Stelle (H169-Bilanz)'),
 ('f11_h170e_84', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h170/Ergebnis_H170_c_mal_minus_i_Minkowski.md',
  r'84 Vergleiche', 'ausgeschlossene Suche (84 Vergleiche, Beinahe-Treffer 6,9e-4)'),
 ('f12_h170e_wert', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h170/Ergebnis_H170_c_mal_minus_i_Minkowski.md',
  r'0,0792660', 'ausgeschlossener Kandidat (arcsin beta_sym - arctan beta_sym)'),
 ('f13_h228_kein_fixpunkt', 'notes/research/hilbert_shift_felder_2026_11_24/asymptote_phi_h228/Ergebnis_H228_Asymptote_phi.md',
  r'\*\*keiner\*\*', 'ausgeschlossene Suche (kein Fixpunkt im 2-Sigma-Fenster)'),
 ('f14_h228_27sigma', 'notes/research/hilbert_shift_felder_2026_11_24/asymptote_phi_h228/Ergebnis_H228_Asymptote_phi.md',
  r'27σ', 'ausgeschlossene Suche (naechster Fixpunkt 27 sigma)'),
 ('f15_h496_rho_m', 'notes/research/hilbert_shift_felder_2026_11_24/rho_folge_oder_fit_h496/Ergebnis_H496.md',
  r'ρ = 0,9993003786', 'Kontrast (das andere rho: Matrix-rho, hergeleitet)'),
 ('f16_h496_form', 'notes/research/hilbert_shift_felder_2026_11_24/rho_folge_oder_fit_h496/Ergebnis_H496.md',
  r'\(16 cos φ − 7\)/9', 'hergeleitet (geschlossene Form fuer rho_M)'),
 ('f17_h636_widerlegt', 'notes/research/gleichung_versatz_h636/Ergebnis_H636_Gleichung_Versatz.md',
  r'Widerlegt nach Wortlaut', 'ausgeschlossene Suche (keine Gleichung fuer x)'),
 ('f18_h636_kontrolle', 'notes/research/gleichung_versatz_h636/Ergebnis_H636_Gleichung_Versatz.md',
  r'0,0793204104', 'Kontrolle ((cos 2x, sin 2x) gibt rho*)'),
 ('f19_h716_gemessen', 'notes/research/op1_phi_provenienz_h716/Ergebnis_H716_Phi_Provenienz.md',
  r'\+0,445σ', 'gemessen (x an H158d, +0,445 sigma)'),
 ('f20_h717_identitaet', 'notes/research/op1_c_status_sonde_h717/Ergebnis_H717_c_Status_Sonde.md',
  r'4,9e-11', 'Identitaet (tan 2phi = rho* auf 4,9e-11 bestaetigt)'),
 ('f21_h717_rest', 'notes/research/op1_c_status_sonde_h717/Ergebnis_H717_c_Status_Sonde.md',
  r'ρ-Festlegung', 'offene Stelle (H717-Restliste)'),
 ('f22_h718_rest', 'notes/research/op1_realisierungswahl_h718/Ergebnis_H718_Realisierungswahl_Sonde.md',
  r'ρ-Festlegung', 'offene Stelle (H718-Restliste)'),
 ('f23_h719_rest', 'notes/research/op1_d3_strang_abgleich_h719/Ergebnis_H719_d3_Strang_Abgleich.md',
  r'ρ-Festlegung', 'offene Stelle (H719: azimutale Wertfrage = rho-Festlegung)'),
 ('f24_register_beta', 'qam/recipes/data/register_v5_16_0.json',
  r'beta_sym=0.5494056410', 'Register (beta_sym-Wert, Kandidat von H167d1/H170e)'),
 ('f25_wiki_forschungsstand', 'wiki/Forschungsstand.md',
  r'azimutale Wertfrage bleibt die ρ-Festlegung', 'Dokumentations-Lage (Wiki v5-r233-Zeile)'),
 ('f26_wiki_op', 'wiki/Offene-Probleme.md',
  r'azimutale Wertfrage = ρ-Festlegung', 'Dokumentations-Lage (Wiki OP-Zeile v5-r233)'),
 ('f27_tex_r231', 'sources/research/parts/v5-research-layers.tex',
  r'rho-fixing, x', 'Dokumentations-Lage (Tex v5-r231: Reste benannt)'),
 ('f28_tex_identitaet', 'sources/research/parts/v5-research-layers.tex',
  r'\\rho\^\{\*\}=\\tan 2x', 'Dokumentations-Lage (Tex: rho* = tan 2x verbindet c- und x-Kette)'),
]
fund_ok = 0
fund_miss = []
quotes = {}
for fid, rel_path, pat, cls in FUND:
    ap = os.path.join(ROOT, rel_path)
    hit = None
    if os.path.isfile(ap):
        txt = open(ap, encoding='utf-8', errors='replace').read()
        m = re.search(pat, txt)
        if m:
            hit = m.group(0)
            i = max(0, m.start() - 60)
            quotes[fid] = {'file': rel_path, 'klasse': cls,
                           'zitat': txt[i:m.end() + 60].replace('\n', ' ')[:160]}
    if hit:
        fund_ok += 1
        say(f'  {fid}: OK [{cls}] «{hit[:60]}» ({rel_path.split("/")[-1]})')
    else:
        fund_miss.append(fid)
        say(f'  {fid}: FEHLT ({rel_path})')
say(f'  Fundstellen: {fund_ok}/{len(FUND)} aufgeloest (Schranke: >= 16), fehlend: {fund_miss or "keine"}')
val('h720e_fund_ok', float(fund_ok))
val('h720e_fund_missing', float(len(fund_miss)))
e_ok = fund_ok >= 16 and not fund_miss
val('h720e_pass', 1.0 if e_ok else 0.0)

# ---------------- H720f: Kette (12 Knoten klassifiziert) + Kollaps ----------------
say('')
say('== H720f: Kette und Kollaps ==')
NODES = [
 ('n01_rho_definition', 'Definition', 'rho* = alpha/alpha\', das Verhaeltnis der beiden Terme der Algebra (k282-Zerlegung, H167)'),
 ('n02_oktant_minimum', 'hergeleitet', 'delta = pi/12 - (1/2) arctan(rho) exakt am Oktant-Zweig (H167c) — die Identitaet rho* = tan 2x ist diese Bedingung, keine Zutat'),
 ('n03_phase_rueckwaerts', 'Identitaet', 'delta_e = pi/12 - (1/2) arctan(rho*) rueckwaerts exakt (H717: 2,4e-11; hier reproduziert)'),
 ('n04_zwei_rho_trennung', 'Dokumentation', 'rho_M (Matrix, 0,9993) hergeleitet aus phi (H496, (16 cos phi - 7)/9); rho* (Beimischung, 0,0793) derivat aus x — zwei verschiedene Parameter'),
 ('n05_anker_ueberbestimmt', 'gemessen', 'drei gemessene Quotienten, ein Parameter: Inversionen bis auf das Koide-Residuum konsistent (hier quantifiziert, Spread <= 1e-3)'),
 ('n06_keine_native_zahl', 'ausgeschlossen', 'H167d1: 42 Kandidaten gegen 6 Zielverhaeltnisse, 0 Treffer'),
 ('n07_1_ueber_4pi', 'ausgeschlossen', 'naechster Kandidat 1/(4pi), relativ 3,2e-3 >> Praezision — kein Treffer, nicht foerderbar'),
 ('n08_h170e', 'ausgeschlossen', 'arcsin(beta_sym) - arctan(beta_sym) = 0,0792660 (6,9e-4) als Gleichung ausgeschlossen (H170e)'),
 ('n09_h228', 'ausgeschlossen', 'phi ist kein Fixpunkt einer Schleife und kein Fluss-Zwischenstand (H228 widerlegt) — x ohne dynamische Herkunft'),
 ('n10_h636', 'ausgeschlossen', 'keine Bedingung unter den zulaessigen Termen loest auf x (H636 widerlegt, T0/T1/T2 alle 0)'),
 ('n11_fork_ordnung6', 'Lesart', 'der Ordnung-6-Weg (q/alpha\' = -0,0852) ist ebenfalls x-derivat ((cos 2x, cos(pi/4 - 3x)), H636-Kontrolle); die Daten trennen die Wege nicht (H167)'),
 ('n12_kollaps', 'Ergebnis', 'rho-Festlegung = x-Festlegung: x gemessen (+0,445 sigma an H158d), keine Gleichung (H636) — die Wertfrage muendet in den d3-Strang (Kappengroesse Omega = gamma_M, mit OP1 vereint; CT-002-Kopplung)'),
]
cls_count = {}
for nid, cl, _ in NODES:
    cls_count[cl] = cls_count.get(cl, 0) + 1
for nid, cl, desc in NODES:
    say(f'  {nid} [{cl}]: {desc}')
say(f'  Knoten: {len(NODES)}/12 (Schranke >= 12); Verteilung: {cls_count}')
say('  Kollaps: keine Fundstelle legt rho* nativ fest (unabhaengig von x, delta_e, Lepton-Daten); '
    'die Restfrage rho-Festlegung reduziert sich dokumentiert auf die x-Festlegung (gemessen) und damit auf die '
    'Wertfrage des d3-Strangs (Kappengroesse/CT-002, H719). OP1 bleibt offen.')
val('h720f_nodes', float(len(NODES)))
val('h720f_pass', 1.0 if len(NODES) >= 12 else 0.0)

# ---------------- Bilanz ----------------
say('')
say('== Bilanz ==')
all_ok = k0_ok and a_ok and b_ok and c_ok and d_ok and e_ok and len(NODES) >= 12
say(f'  K0 {k0_ok}; H720a {a_ok}; H720b {b_ok}; H720c {c_ok}; H720d {d_ok}; H720e {e_ok}; H720f {len(NODES) >= 12}')
say(f'  Urteil-Vorbereitung: {"traegt-Kandidat" if all_ok else "Luecken benennen"} — rho* ist rein derivat '
    '(zwei gemessene Anker auf denselben Punkt, Identitaet exakt, keine native Zahl in vier unabhaengigen Suchen: '
    'H167d1, H170e, H228, H636); der Kollaps auf die x-Festlegung ist dokumentiert.')
val('all_pass', 1.0 if all_ok else 0.0)

# ---------------- Daten fuer Gegenprobe + Vergleich ----------------
daten = {
 'quotes': quotes,
 'fund_ok': fund_ok, 'fund_missing': fund_miss, 'nodes': len(NODES),
 'werte': {
  'tan_2phi': str(tan_2phi), 'rho_star': str(RHO_STAR), 'delta_e': str(DELTA_E),
  'rho_m': str(rho_m), 'kappa': str(kappa),
  'ev_s': str(ev[0]), 'ev_m': str(ev[1]), 'ev_l': str(ev[2]),
  'R_em_model': str(R_em_m), 'R_mt_model': str(R_mt_m), 'R_et_model': str(R_et_m),
  'R_em_meas': str(R_em_meas), 'R_mt_meas': str(R_mt_meas), 'R_et_meas': str(R_et_meas),
  'rho_em_inv': str(rho_em), 'rho_mt_inv': str(rho_mt), 'rho_et_inv': str(rho_et),
  't170': str(t170), 'one_over_4pi': str(one_over_4pi), 'rho_exp': str(rho_exp),
  'branch1': str(mags[0]), 'branch2': str(mags[1]), 'branch3': str(mags[2]),
 },
}
with open(os.path.join(HERE, 'k995_daten.json'), 'w', encoding='utf-8') as f:
    json.dump(daten, f, ensure_ascii=False, indent=1)
with open(os.path.join(HERE, 'k995_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
say('')
say('k995_daten.json und k995_out.txt geschrieben.')
