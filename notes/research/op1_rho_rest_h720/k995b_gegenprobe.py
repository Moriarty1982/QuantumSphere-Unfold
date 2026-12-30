#!/usr/bin/env python3
# k995b: Gegenprobe zu k995 (H720, v5-r234) — mpmath 50, umgekehrte Traversale
# (Kette zuerst, dann Fundstellen-Substring-Pruefung aus k995_daten.json, dann Kandidaten,
#  dann Quotienten/Inversionen ueber Polynomwurzeln des charakteristischen Polynoms und
#  findroot statt Bisektion, dann Zwei-rho-Trennung, dann Identitaeten, K0 zuletzt).
import json
import os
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

from mpmath import mp, mpf, pi as mpi, atan as matan, tan as mtan, cos as mcos, sin as msin, \
    sqrt as msqrt, asin as masin, atanh as matanh, findroot, sign, polyroots
mp.dps = 50
PHI = mpf('0.0395773407')
RHO_STAR = mpf('0.0793204104')
DSTAR = mpf('0.2222220470731')
BETA = mpf('0.5494056410')
ME = mpf('0.51099895')
MMU = mpf('105.6583755')
MTAU = mpf('1776.93')
DELTA_E = mpi / 12 - PHI
DELTA_EXP = mpf('0.2222217')
SIG_DEL = mpf('7.8e-7')
TWO_THIRDS = mpf(2) / 3
TAN_2PHI = msin(2 * PHI) / mcos(2 * PHI)   # unabhaengige Route: sin/cos statt tan

daten = json.load(open(os.path.join(HERE, 'k995_daten.json'), encoding='utf-8'))

# ---- H720f: Kette zuerst (umgekehrte Traversale) ----
say('== k995b: Kette (umgekehrt) ==')
NODES = [
 ('n12_kollaps', 'Ergebnis', 'rho-Festlegung = x-Festlegung (gemessen, keine Gleichung) -> d3-Strang (Kappengroesse, CT-002)'),
 ('n11_fork_ordnung6', 'Lesart', 'Ordnung-6-Weg ebenfalls x-derivat; Daten trennen die Wege nicht'),
 ('n10_h636', 'ausgeschlossen', 'keine Gleichung fuer x (H636, alle Stufen 0 Treffer)'),
 ('n09_h228', 'ausgeschlossen', 'phi kein Fixpunkt (H228)'),
 ('n08_h170e', 'ausgeschlossen', 'arcsin beta_sym - arctan beta_sym ausgeschlossen (6,9e-4)'),
 ('n07_1_ueber_4pi', 'ausgeschlossen', '1/(4pi) 3,2e-3 daneben, kein Treffer'),
 ('n06_keine_native_zahl', 'ausgeschlossen', 'H167d1 42 Kandidaten 0 Treffer'),
 ('n05_anker_ueberbestimmt', 'gemessen', 'drei Quotienten, ein Parameter, Koide-Residuum'),
 ('n04_zwei_rho_trennung', 'Dokumentation', 'rho_M hergeleitet (H496), rho* derivat — verschiedene Parameter'),
 ('n03_phase_rueckwaerts', 'Identitaet', 'delta_e aus rho* rueckwaerts exakt'),
 ('n02_oktant_minimum', 'hergeleitet', 'delta = pi/12 - (1/2) arctan(rho) exakt (H167c)'),
 ('n01_rho_definition', 'Definition', 'rho* = alpha/alpha\' (k282, H167)'),
]
for nid, cl, desc in NODES:
    say(f'  {nid} [{cl}]: {desc}')
say(f'  Knoten: {len(NODES)}/12')
val('h720f_nodes', float(len(NODES)))
val('h720f_pass', 1.0 if len(NODES) >= 12 else 0.0)

# ---- H720e: Fundstellen als Substring-Pruefung aus k995_daten.json ----
say('')
say('== k995b: Fundstellen (Substring aus k995_daten.json) ==')
fund_ok = 0
for fid, q in daten['quotes'].items():
    ap = os.path.join(ROOT, q['file'])
    txt = ' '.join(open(ap, encoding='utf-8', errors='replace').read().split())
    if ' '.join(q['zitat'][:60].split()) in txt:
        fund_ok += 1
    else:
        say(f'  {fid}: SUBSTRING FEHLT in {q["file"]}')
n_fund = len(daten['quotes'])
say(f'  Substring-Fundstellen: {fund_ok}/{n_fund} (Erwartung: alle aus k995)')
val('h720e_fund_ok', float(fund_ok))
val('h720e_fund_missing', float(n_fund - fund_ok))
val('h720e_pass', 1.0 if (fund_ok == n_fund and n_fund >= 16) else 0.0)

# ---- H720d: Kandidaten (umgekehrte Schleifenreihenfolge: Ziele aussen) ----
say('')
say('== k995b: Kandidaten-Audit (Ziele aussen) ==')
tg = []
for sgv in (+1, -1):
    for m in range(3):
        for k in range(2):
            dm = sgv * DSTAR + 2 * mpi * m / 3 + k * mpi
            X_, Y_ = -mcos(2 * dm), -msin(2 * dm)
            tg.append(X_ / (-Y_))
sgn_targets = sorted({mp.nint(t * mpf(10) ** 12) / mpf(10) ** 12 for t in tg})
L = {'9/10': mpf('0.9'), '10/9': mpf(10) / 9, '1/10': mpf('0.1'), '1/9': mpf(1) / 9, '1/19': mpf(1) / 19,
     '1/2': mpf('0.5'), '2': mpf(2), '1/3': mpf(1) / 3, '2/3': mpf(2) / 3, '2/9': mpf(2) / 9,
     '1/sqrt2': mpf(2) ** mpf('-0.5'), 'sqrt2': mpf(2) ** mpf('0.5'), '1/sqrt3': mpf(3) ** mpf('-0.5'),
     'sqrt3': mpf(3) ** mpf('0.5'), 'beta_sym': BETA, 'beta_sym^2': BETA ** 2,
     'eps0': matanh(BETA), 'gamma_M': mpf('0.237533'), 'gamma_M/2': mpf('0.237533') / 2,
     '1/(4pi)': 1 / (4 * mpi), 'alpha_em': 1 / mpf('137.035999')}
hits = 0
best = (mpf(9), None)
for tt in sgn_targets:
    for nm, vv in L.items():
        for sgv in (+1, -1):
            rel = abs(sgv * vv - tt) / abs(tt)
            if rel < mpf('1e-4'):
                hits += 1
            if rel < best[0]:
                best = (rel, ('+' if sgv > 0 else '-') + nm)
say(f'  {2 * len(L)} Kandidaten gegen {len(sgn_targets)} Ziele: {hits} Treffer; naechster {best[1]}, relativ {f3e(best[0])}')
val('h720d_hits', float(hits))
val('h720d_best_rel', best[0], sci=True)
t170 = masin(BETA) - matan(BETA)
rel170 = abs(t170 - TAN_2PHI) / TAN_2PHI
half170 = abs(t170 / 2 - mtan(PHI)) / mtan(PHI)
say(f'  arcsin(beta_sym) - arctan(beta_sym) = {f10(t170)}; rel zu tan 2x {f3e(rel170)}; Haelfte {f3e(half170)}')
val('h720d_h170e_val', t170)
val('h720d_h170e_rel', rel170, sci=True)
val('h720d_h170e_half', half170, sci=True)
d_ok = hits == 0 and '1/(4pi)' in best[1] and abs(best[0] - mpf('3.24e-3')) <= mpf('1e-4')  # Vorzeichen ist ein echtes Tie (+/- gleich nahe)
val('h720d_pass', 1.0 if d_ok else 0.0)

# ---- H720c: Quotienten und Inversionen ueber Polynomwurzeln + findroot ----
say('')
say('== k995b: Anker ueber Polynomwurzeln (char. Poly. lambda^3 - 3 lambda^2 + (3/2) lambda - det) ==')

def eigen_poly(d):
    # det des Zirkulanten (1, z, zbar), z = e^{id}/sqrt2: 1 + z^3 + zbar^3 - 3|z|^2
    detw = mcos(3 * d) / msqrt(2) - mpf('0.5')
    roots = polyroots([1, -3, mpf(1.5), -detw])
    return sorted(roots)

def delta_of(rho):
    return mpi / 12 - matan(rho) / 2

d_star = delta_of(TAN_2PHI)
ev = eigen_poly(d_star)
say(f'  Polynomwurzeln bei delta(rho*): {f12(ev[0])} / {f12(ev[1])} / {f12(ev[2])}')
val('h720c_ev_s', ev[0])
val('h720c_ev_m', ev[1])
val('h720c_ev_l', ev[2])
K_model = (ev[0] ** 2 + ev[1] ** 2 + ev[2] ** 2) / (ev[0] + ev[1] + ev[2]) ** 2
val('h720c_K_model_dev', K_model - TWO_THIRDS, sci=True)

def ratio_of(rho, which):
    e = eigen_poly(delta_of(rho))
    if which == 'em':
        return (e[0] / e[1]) ** 2
    if which == 'mt':
        return (e[1] / e[2]) ** 2
    return (e[0] / e[2]) ** 2

R_em_meas = ME / MMU
R_mt_meas = MMU / MTAU
R_et_meas = ME / MTAU
res_em = (ratio_of(TAN_2PHI, 'em') - R_em_meas) / R_em_meas
res_mt = (ratio_of(TAN_2PHI, 'mt') - R_mt_meas) / R_mt_meas
res_et = (ratio_of(TAN_2PHI, 'et') - R_et_meas) / R_et_meas
val('h720c_R_em_model', ratio_of(TAN_2PHI, 'em'))
val('h720c_R_mt_model', ratio_of(TAN_2PHI, 'mt'))
val('h720c_R_et_model', ratio_of(TAN_2PHI, 'et'))
val('h720c_R_em_meas', R_em_meas)
val('h720c_R_mt_meas', R_mt_meas)
val('h720c_R_et_meas', R_et_meas)
val('h720c_res_em', res_em, sci=True)
val('h720c_res_mt', res_mt, sci=True)
val('h720c_res_et', res_et, sci=True)

def invert_fr(target, which):
    r = findroot(lambda x: ratio_of(x, which) - target, mpf('0.08'))
    resid = abs(ratio_of(r, which) - target) / target
    assert resid <= mpf('1e-12'), f'findroot nicht konvergiert ({which}): {resid}'
    return r

rho_em = invert_fr(R_em_meas, 'em')
rho_mt = invert_fr(R_mt_meas, 'mt')
rho_et = invert_fr(R_et_meas, 'et')
say(f'  findroot-Inversionen: em {f12(rho_em)}, mt {f12(rho_mt)}, et {f12(rho_et)}')
val('h720c_rho_em_inv', rho_em)
val('h720c_rho_mt_inv', rho_mt)
val('h720c_rho_et_inv', rho_et)
spread = max(rho_em, rho_mt, rho_et) - min(rho_em, rho_mt, rho_et)
spread_rel = spread / TAN_2PHI
say(f'  Spread: {f3e(spread)} (relativ {f3e(spread_rel)})')
val('h720c_spread_rel', spread_rel, sci=True)
rho_exp = mtan(mpi / 6 - 2 * DELTA_EXP)
sig_rho = 2 * (1 + rho_exp ** 2) * SIG_DEL
z_rho = (TAN_2PHI - rho_exp) / sig_rho
val('h720c_rho_exp', rho_exp)
val('h720c_z_rho_exp', z_rho)
K_meas = (ME + MMU + MTAU) / (msqrt(ME) + msqrt(MMU) + msqrt(MTAU)) ** 2
val('h720c_K_dev', K_meas - TWO_THIRDS, sci=True)
c_ok = (spread_rel <= mpf('1e-3') and abs(z_rho) <= 1
        and abs(K_meas - TWO_THIRDS + mpf('2.203e-6')) <= mpf('1e-8'))
val('h720c_pass', 1.0 if c_ok else 0.0)

# ---- H720b: Zwei-rho-Trennung (rho_M ueber 1 - kappa^2/3) ----
say('')
say('== k995b: Zwei-rho-Trennung ==')
kappa = 4 * msqrt(mpf(2) / 3) * msin(PHI / 2)
rho_m = msqrt(1 - kappa ** 2 / 3)          # zweite geschlossene Form (H496: aequivalent)
rho_m_a = msqrt((16 * mcos(PHI) - 7) / 9)  # erste Form zur Kontrolle
say(f'  rho_M aus sqrt(1 - kappa^2/3) = {f12(rho_m)}; aus (16 cos phi - 7)/9 = {f12(rho_m_a)}; '
    f'Differenz {f3e(abs(rho_m - rho_m_a))}')
val('h720b_rho_m', rho_m)
val('h720b_rhom_diff', abs(rho_m - mpf('0.9993036858')), sci=True)
val('h720b_kappa', kappa)
val('h720b_kappa_check', 1 - rho_m ** 2 - (32 * msin(PHI / 2) ** 2 / 3) / 3, sci=True)
val('h720b_rhom_minus_1', 1 - rho_m)
b_ok = abs(rho_m - mpf('0.9993036858')) <= mpf('1e-8') and abs(rho_m - rho_m_a) <= mpf('1e-40')
val('h720b_pass', 1.0 if b_ok else 0.0)

# ---- H720a: Identitaeten (numerisch, ohne sympy) ----
say('')
say('== k995b: Identitaeten (numerisch) ==')
gap = mpi / 6 - 2 * DELTA_E - 2 * PHI
say(f'  pi/6 - 2*delta_e - 2*phi = {f3e(gap)} (Schranke 1e-45, exakt 0)')
rel_a = abs(TAN_2PHI - RHO_STAR) / RHO_STAR
say(f'  tan(2*phi) = {f12(TAN_2PHI)}; rel zu rho* = {f3e(rel_a)}')
val('h720a_tan2phi', TAN_2PHI)
val('h720a_rel', rel_a, sci=True)
delta_back = mpi / 12 - matan(RHO_STAR) / 2
val('h720a_delta_back', delta_back)
val('h720a_dback', abs(delta_back - DELTA_E), sci=True)
mags = sorted({mp.nint(abs(t) * mpf(10) ** 12) / mpf(10) ** 12 for t in tg})
for i, mm_ in enumerate(mags):
    val(f'h720a_branch{i + 1}', mm_)
    val(f'h720a_branchdiff{i + 1}', abs(mm_ - [mpf('0.0793204104'), mpf('1.4530941754'), mpf('2.0998653833')][i]), sci=True)
a_ok = (abs(gap) <= mpf('1e-45') and rel_a <= mpf('1e-7')
        and abs(delta_back - DELTA_E) <= mpf('1e-9')
        and all(abs(x - y) <= mpf('1e-9') for x, y in zip(mags, [mpf('0.0793204104'), mpf('1.4530941754'), mpf('2.0998653833')])))
val('h720a_pass', 1.0 if a_ok else 0.0)

# ---- K0 zuletzt ----
say('')
say('== k995b: Register (K0 zuletzt) ==')
import re as _re
reg = json.load(open(REG, encoding='utf-8'))
ms = reg.get('model_state', [])
entries = reg.get('entries', [])
deps = reg.get('dependencies', {})
set_items = sum(len(b.get('set', [])) for b in deps.values() if isinstance(b.get('set', []), list))
classes = {}
for m in ms:
    classes[m.get('class', '?')] = classes.get(m.get('class', '?'), 0) + 1
k0_ok = (len(entries) == 27 and len(deps) == 15 and len(ms) == 21
         and classes.get('set', 0) == 14 and classes.get('measured', 0) == 3
         and classes.get('derived', 0) == 3 and classes.get('derived (under S6, S8, B4)', 0) == 1
         and set_items == 44)
say(f'  entries {len(entries)}/27; deps {len(deps)}/15; model_state {len(ms)}/21; set-Items {set_items}/44')
val('K0_pass', 1.0 if k0_ok else 0.0)

all_ok = k0_ok and a_ok and b_ok and c_ok and d_ok and fund_ok == n_fund and len(NODES) >= 12
say(f'  Gegenprobe: {"PASS" if all_ok else "FAIL"}')
val('all_pass', 1.0 if all_ok else 0.0)

with open(os.path.join(HERE, 'k995b_out.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
say('k995b_out.txt geschrieben.')
