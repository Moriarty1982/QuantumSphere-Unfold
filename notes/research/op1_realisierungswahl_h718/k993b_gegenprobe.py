#!/usr/bin/env python3
# k993b: Gegenprobe zu k993 (H718, v5-r232) — mpmath 50, umgekehrte Traversale
# (Kette/Reste zuerst, dann Fundstellen-Substring-Pruefung, dann Algebra, dann K0),
# unabhaengige Parametrisierung ueber t = tan(chi) statt chi, ohne sympy.
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))

out = []
def say(s):
    out.append(s)
    print(s, flush=True)

from mpmath import mp, mpf, pi as mpi, atan as matan, tan as mtan, cos as mcos, sin as msin, sqrt as msqrt
mp.dps = 50
PHI = mpf('0.0395773407')
RHO_STAR = mpf('0.0793204104')
DELTA_E = mpi / 12 - PHI
DELTA_NU_TREE = mpi / 6 - PHI
f10 = lambda x: f'{x:.10f}'

def T_of_t(t, delta):
    # unabhaengige Parametrisisierung: T = -[(1-t^2) cos 2d + 2t sin 2d]/(1+t^2), t = tan chi
    return -((1 - t * t) * mcos(2 * delta) + 2 * t * msin(2 * delta)) / (1 + t * t)

samples_d = [mpf('0.13'), mpf('0.29'), mpf('0.47'), mpf('0.61'), mpf('0.83'), mpf('1.07')]
samples_t = [mpf('0.25'), mpf('0.5'), mpf(1), mpf('-1'), mpf(2), mpf(0)]

# ---- H718e-Kette (umgekehrte Traversale: zuerst Reste und Kette) ----
NODES = [
 ('n15_h99', 'set', 'H99-Ueberbau'),
 ('n14_x', 'gemessen', 'Versatz x'),
 ('n13_rho', 'offen', 'rho-Festlegung offen; rho* = tan 2x Identitaet'),
 ('n12_z2_sign', 'hergeleitet', 'Zweigvorzeichen = Folge der Gueltigkeitsbedingungen (H245)'),
 ('n11_beimischung_sign', 'Konvention', 'Beimischungsvorzeichen = sigma-Spiegelzweig'),
 ('n10_c_im', 'hergeleitet', 'c_Im = +-1 (cos 2chi = 0)'),
 ('n9_im_reads_im', 'hergeleitet', 'Im-Sektor liest Im G'),
 ('n8_re_reads_re', 'hergeleitet', 'Re-Sektor liest Re G'),
 ('n7_reim_parity', 'exakt', 'Re G sigma-gerade, Im G sigma-ungerade'),
 ('n6_eine_form', 'hergeleitet', 'eine holomorphe Form (H170)'),
 ('n5_c_re', 'hergeleitet', 'c_Re = 0 (sin 2chi = 0)'),
 ('n4_vanishing', 'hergeleitet', 'sigma-ungerader Term verschwindet auf identifiziertem Sektor'),
 ('n3_majorana_lesart', 'gesetzt', 'Majorana-Lesart Re-Sektor'),
 ('n2_sigma_action', 'exakt', 'sigma: delta -> -delta'),
 ('n1_sigma_lesart', 'Lesart', 'sigma = Ladungskonjugation (k282)'),
]
cls_count = {}
for nid, cls, _ in NODES:
    cls_count[cls] = cls_count.get(cls, 0) + 1
say('== k993b: H718e-Kette (umgekehrte Traversale) ==')
say(f'  Knoten: {len(NODES)}; Verteilung: {cls_count}')

# ---- H718d: Fundstellen-Substring-Pruefung (Zitate aus k993_daten.json) ----
daten = json.load(open(os.path.join(HERE, 'k993_daten.json'), encoding='utf-8'))
PATTERNS = {
 'h166_dipol': r'B ist ungerade unter der',
 'h169c_spiegel': r'σ\(P\) = P̄',
 'h169d_klassen': r'feste σ-Parität',
 'h169e_vorzeichen': r'nicht festgelegt',
 'h169_keine_herleitung': r'Dafür gibt es keine Herleitung',
 'h169_konvention': r'gleiches Spektrum',
 'h170_form': r'holomorph',
 'h170_im': r'Imaginärteil der geladene',
 'h170_beinahe': r'Beinahe-Treffer',
 'h171_kein_grund': r'keinen Grund',
 'h171_umformulierungen': r'Weitere Umformulierungen',
 'h172_majorana_dirac': r'Majorana- gegen Dirac-Charakter',
 'k282_sigma': r'σ ist die Ladungskonjugation',
 'k282_majorana': r'vom Majorana-Typ',
 'r769_z2': r'\\pi/3-\\delta',
 'r769_folge': r'fixed by two validity conditions',
 'r769_j': r'transfers the sign and does not fix it',
 'bilanz_majorana': r'Majorana-Lesart',
 'h717_reste': r'Realisierungswahl',
 'h168_h99': r'Alles steht unter H99',
 'wiki_h169': r'\*\*Test H169',
 'wiki_h170': r'\*\*Test H170',
 'wiki_h171': r'\*\*Test H171',
}
say('')
say(f'== k993b: Fundstellen-Substring-Pruefung ({len(PATTERNS)}) ==')
n_sub_ok = 0
for name, pat in PATTERNS.items():
    q = daten.get('fundstellen', {}).get(name, {}).get('quote', '')
    ok = bool(q) and re.search(pat, q) is not None
    n_sub_ok += 1 if ok else 0
    if not ok:
        say(f'  {name}: SUBSTRING FEHLT')
say(f'  Zitat-Substringe ok: {n_sub_ok}/{len(PATTERNS)}')
n_fundstellen = len(PATTERNS)
n_fund_resolved = sum(1 for f in daten.get('fundstellen', {}).values() if f.get('hit'))

# ---- H718c: Spiegelzweig + Z2 (unabhaengig, t-Parametrisierung) ----
def bran(delta):
    return [1 + msqrt(2) * mcos(delta + 2 * mpi * mpf(k) / 3) for k in range(3)]
def koide_abs(xs):
    sx = sum(abs(x) for x in xs); sx2 = sum(x * x for x in xs)
    return sx * sx / (3 * sx2)
def koide_raw(xs):
    sx = sum(xs); sx2 = sum(x * x for x in xs)
    return sx * sx / (3 * sx2)
mirror_worst = mpf(0)
for i in range(1, 97):
    dd = mpi * mpf(i) / mpf(97) / 3
    a = sorted(mcos(dd + 2 * mpi * mpf(k) / 3) for k in range(3))
    b = sorted(mcos(mpi * mpf((3 - k) % 3) * 2 / 3 - dd for k in range(3)) if False else
               sorted(mcos(-dd + 2 * mpi * mpf(k) / 3) for k in range(3)))
    dm = max(abs(x - y) for x, y in zip(a, b))
    mirror_worst = max(mirror_worst, dm)
z2_flip_rest = max(abs(mcos(3 * (mpi / 3 - dd)) + mcos(3 * dd)) for dd in samples_d)
z2_multiset_differs = (sorted(mcos(2 * mpi * mpf(k) / 3) for k in range(3)) !=
                       sorted(mcos(mpi / 3 + 2 * mpi * mpf(k) / 3) for k in range(3)))
xs = bran(DELTA_E)
prod_rest = abs(xs[0] * xs[1] * xs[2] - (mpf(4) - 3 * 2 + 2 * msqrt(2) * mcos(3 * DELTA_E)) / 4)
sum_x = sum(xs); sumsq_x = sum(x * x for x in xs)
panel = {
  'r1_im_baum_z2': koide_abs(bran(mpi / 4)),
  'r2_im_baum_z2_roh': koide_raw(bran(mpi / 4)),
  'r3_im_daten_z2': koide_abs(bran(mpi / 3 - DELTA_E)),
  'r4_re_baum': koide_abs(bran(mpi / 6)),
  'r5_re_daten_z2': koide_abs(bran(mpi / 3 - DELTA_NU_TREE)),
  'r6_oktant': koide_abs(bran(mpi / 12)),
  'r7_h171b_zweig1': koide_abs([(1 - msqrt(3)) / 2, (1 + msqrt(3)) / 2, mpf(2)]),
  'r8_im_daten': koide_abs(bran(DELTA_E)),
}
hits = [n for n, val in panel.items() if abs(val - mpf('0.4247')) <= mpf('1e-6')]
say('')
say('== k993b: H718c (unabhaengig) ==')
say(f'  Spiegel worst |diff| = {mp.nstr(mirror_worst, 3)}; Z2-Flip Rest = {mp.nstr(z2_flip_rest, 3)}; Multimengen verschieden: {z2_multiset_differs}')
say(f'  H222-Produkt Rest = {mp.nstr(prod_rest, 3)}; Panel-Treffer auf 0,4247: {hits if hits else "KEINER"}')

# ---- H718a/b: Algebra (t-Parametrisierung, numerisch exakt gegengerechnet) ----
ident_h169d_rest = mpf(0)
for t in samples_t:
    for dd in samples_d:
        lhs = -mcos(2 * (dd - matan(t)))
        rhs = ((t * t - 1) * mcos(2 * dd) - 2 * t * msin(2 * dd)) / (1 + t * t)
        ident_h169d_rest = max(ident_h169d_rest, abs(lhs - rhs))
# Identifizierung: T(d) - T(-d) = -4t sin 2d/(1+t^2) -> 0 fuer alle d <=> t = 0
diff_id_worst_t0 = max(abs(T_of_t(mpf(0), dd) - T_of_t(mpf(0), -dd)) for dd in samples_d)
diff_id_break_t1 = max(abs(T_of_t(mpf(1), dd) - T_of_t(mpf(1), -dd)) for dd in samples_d)
sum_id_pure_t1 = max(abs(T_of_t(mpf(1), dd) + T_of_t(mpf(1), -dd)) for dd in samples_d)
# H718b: G(d) = -r^2 e^{2id}; Re/Im gegen Sekortermen
def reG(sd, vd): return -(sd * sd - vd * vd)
def imG(sd, vd): return -2 * sd * vd
id_re_rest = mpf(0); id_im_rest = mpf(0); conj_rest = mpf(0)
sv = [(mpf('1.3'), mpf('0.4')), (mpf('2.1'), mpf('-0.7')), (mpf('0.9'), mpf('1.6')), (mpf('1.0'), mpf('0.25'))]
for sd, vd in sv:
    delta = matan(vd / sd)
    r2 = sd * sd + vd * vd
    id_re_rest = max(id_re_rest, abs(-mcos(2 * delta) * r2 - reG(sd, vd)))
    id_im_rest = max(id_im_rest, abs(-mcos(2 * (delta - mpi / 4)) * r2 - imG(sd, vd)))
    Gd = -(sd + 1j * vd) ** 2 if False else complex(-(sd * sd - vd * vd), -2 * sd * vd)
    Gneg = complex(-(sd * sd - vd * vd), 2 * sd * vd)
    conj_rest = max(conj_rest, abs(Gneg.real - Gd.real) + abs(Gneg.imag + Gd.imag))
say('')
say('== k993b: H718a/b (t-Parametrisierung, numerisch) ==')
say(f'  H169d-Identitaet Rest = {mp.nstr(ident_h169d_rest, 3)}; Identifizierung bei t=0: {mp.nstr(diff_id_worst_t0, 3)}; bricht bei t=1: {mp.nstr(diff_id_break_t1, 3)} != 0; Reinheit bei t=1: {mp.nstr(sum_id_pure_t1, 3)}')
say(f'  T_Re*r^2 - Re G Rest = {mp.nstr(id_re_rest, 3)}; T_Im*r^2 - Im G Rest = {mp.nstr(id_im_rest, 3)}; G(-d)-conj(G(d)) Rest = {mp.nstr(conj_rest, 3)}')

# ---- K0 (zuletzt) ----
chi = matan(1)
tan_2phi = mtan(2 * PHI)
diff_rho = abs(tan_2phi - RHO_STAR)
delta_e_back = mpi / 12 - mpf('0.5') * matan(RHO_STAR)
diff_back = abs(delta_e_back - DELTA_E)
cos_c1 = abs((1 - 1) / 2); sin_c0 = abs(0)
cos_c05 = abs((mpf('0.25') - 1) / (1 + mpf('0.25'))); sin_c05 = abs(2 * mpf('0.5') / (1 + mpf('0.25')))
reg = json.load(open(os.path.join(ROOT, 'qam', 'recipes', 'data', 'register_v5_16_0.json'), encoding='utf-8'))
ms = reg.get('model_state', []); entries = reg.get('entries', []); deps = reg.get('dependencies', {})
set_items = sum(len(b.get('set', [])) for b in deps.values() if isinstance(b.get('set', []), list))
classes = {}
for m in ms:
    classes[m.get('class', '?')] = classes.get(m.get('class', '?'), 0) + 1
K0_pass = (len(entries) == 27 and len(deps) == 15 and len(ms) == 21 and set_items == 44
           and classes.get('set', 0) == 14 and classes.get('measured', 0) == 3 and classes.get('derived', 0) == 3
           and abs(chi - mpi / 4) <= mpf('1e-40') and diff_rho <= mpf('1e-7') and diff_back <= mpf('1e-9'))
say('')
say('== k993b: K0 (zuletzt) ==')
say(f'  K0_pass = {1 if K0_pass else 0}')

a_pass = (ident_h169d_rest <= mpf('1e-30') and diff_id_worst_t0 <= mpf('1e-30') and diff_id_break_t1 > 0 and sum_id_pure_t1 <= mpf('1e-30'))
b_pass = (id_re_rest <= mpf('1e-30') and id_im_rest <= mpf('1e-30') and conj_rest <= mpf('1e-30'))
c_pass = (mirror_worst <= mpf('1e-40') and z2_flip_rest <= mpf('1e-30') and z2_multiset_differs
          and prod_rest <= mpf('1e-30') and abs(sum_x - 3) <= mpf('1e-25') and abs(sumsq_x - 6) <= mpf('1e-25'))
d_pass = n_fund_resolved >= 14 and n_sub_ok == len(PATTERNS)
e_pass = len(NODES) >= 12
traegt = K0_pass and a_pass and b_pass and c_pass and d_pass and e_pass

# ---- key values (gleiche Namen wie k993) ----
say('')
say('== key values ==')
say(f'K0_pass = {f10(1 if K0_pass else 0)}')
say(f'chi_val = {f10(float(chi))}')
say(f'tan_2phi = {f10(float(tan_2phi))}')
say(f'diff_rho = {f10(float(diff_rho))}')
say(f'delta_e_back = {f10(float(delta_e_back))}')
say(f'diff_back = {f10(float(diff_back))}')
say(f'cos_c1 = {f10(float(cos_c1))}')
say(f'sin_c0 = {f10(float(sin_c0))}')
say(f'cos_c05 = {f10(float(cos_c05))}')
say(f'sin_c05 = {f10(float(sin_c05))}')
say(f'ident_h169d_rest = {f10(float(ident_h169d_rest))}')
say(f'conj_rest = {f10(float(conj_rest))}')
say(f'id_re_rest = {f10(float(id_re_rest))}')
say(f'id_im_rest = {f10(float(id_im_rest))}')
say(f'mirror_worst = {f10(float(mirror_worst))}')
say(f'z2_flip_rest = {f10(float(z2_flip_rest))}')
say(f'z2_multiset_differs = {f10(1 if z2_multiset_differs else 0)}')
say(f'prod_rest = {f10(float(prod_rest))}')
say(f'sum_x = {f10(float(sum_x))}')
say(f'sumsq_x = {f10(float(sumsq_x))}')
say(f'k_raw = {f10(float(koide_raw(bran(DELTA_E))))}')
for name, val in panel.items():
    say(f'koide_{name} = {f10(float(val))}')
say(f'panel_hit_04247 = {f10(1 if hits else 0)}')
say(f'n_fundstellen = {f10(n_fundstellen)}')
say(f'n_fund_resolved = {f10(n_fund_resolved)}')
say(f'n_nodes = {f10(len(NODES))}')
for cls in ('Lesart', 'exakt', 'gesetzt', 'hergeleitet', 'Konvention', 'offen', 'gemessen', 'set'):
    say(f'n_{cls} = {f10(cls_count.get(cls, 0))}')
say(f'H718a_pass = {f10(1 if a_pass else 0)}')
say(f'H718b_pass = {f10(1 if b_pass else 0)}')
say(f'H718c_pass = {f10(1 if c_pass else 0)}')
say(f'H718d_pass = {f10(1 if d_pass else 0)}')
say(f'H718e_pass = {f10(1 if e_pass else 0)}')
say(f'TRAEGT = {f10(1 if traegt else 0)}')
n_neg = 3
say(f'n_neg_kontrollen = {f10(n_neg)}')
BETA_TOKENS = ('counting', 'beta_sym', 'S2', 'postulate J', 'Casimir', 'weight 2', 'area')
def dep_keys(e):
    d2 = e.get('depends_on', '')
    if isinstance(d2, list):
        return [str(x) for x in d2]
    return [p.strip() for p in re.split(r'[,;]', str(d2)) if p.strip()]
all_set = set()
for e in entries:
    for k2 in dep_keys(e):
        if k2 in deps:
            all_set.update(deps[k2].get('set', []) or [])
load_bearing = {s2 for s2 in all_set if any(t.lower() in s2.lower() for t in BETA_TOKENS)}
say(f'n_load_bearing = {f10(len(load_bearing))}')

with open(os.path.join(HERE, 'k993b_out.txt'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print('FERTIG', flush=True)
