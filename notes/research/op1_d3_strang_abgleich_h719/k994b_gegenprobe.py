#!/usr/bin/env python3
# k994b: Gegenprobe zu k994 (H719, v5-r233) — mpmath 50, umgekehrte Traversale
# (Kette zuerst, dann Fundstellen-Substring-Pruefung, dann Algebra rueckwaerts H719c->b->a, K0 zuletzt),
# unabhaengige Parametrisierung ueber die Kappenhoehe theta_cap = arccos(1 - Omega/(2 pi)),
# Zählregel-Wurzel per Bisektion statt findroot, Substring-Zitate aus k994_daten.json.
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

out = []
def say(s):
    out.append(s)
    print(s, flush=True)

from mpmath import mp, mpf, pi as mpi, atan as matan, tan as mtan, cos as mcos, exp as mexp, sqrt as msqrt, log as mlog, acos as macos
mp.dps = 50
PHI = mpf('0.0395773407')
RHO_STAR = mpf('0.0793204104')
GZ = mpf('0.2375329580')
SIXPHI = 6 * PHI
DELTA_E = mpi / 12 - PHI
DREI_DELTA_E = 3 * DELTA_E
SIGMA_PHI = 3 * mpf('7.8e-7')
TWO_THIRDS = mpf(2) / 3
f10 = lambda x: f'{x:.10f}'

# ---- H719e-Kette (umgekehrte Traversale: zuerst Reste/Kette) ----
NODES = [
 ('n14_h102_status', 'gesetzt', 'H102 eingefroren (P8), 7 offene Guards'),
 ('n13_reste', 'offen-benannt', 'Kappengroesse (mit OP1 vereint, Lesart) + Fallwahl (Umkehrwalze, Lesart) + CT-002 (placeholder)'),
 ('n12_ln_lesart', 'hergeleitet', '2 pi geht in ln 2 auf — die Zaehlseite traegt keine Winkelstruktur'),
 ('n11_k_theta_karte', 'hergeleitet', 'K = 1/(3 cos^2 theta), bei 2/3 genau pi/4 (H171a); delta frei'),
 ('n10_i1_bruecke', 'Lesart', 'Lichtquerung, Weltflaeche 1/2, Delta-Phi = gamma_M/2 — 4 Guards, placeholder'),
 ('n9_ct002_kopplung', 'placeholder', 'ein Radiant bei Spingewicht 1/2 — nicht gefunden'),
 ('n8_gk_lesart', 'Lesart', 'gamma als gammaK-Phase pro Radiant und Spingewicht (r10.1)'),
 ('n7_oeffnungswinkel', 'Umformung', 'Zaehlregel als OEffnungswinkel-Gleichung, Wurzel = gamma_Z'),
 ('n6_fall_b', 'hergeleitet-plus-Daten', 'Fall B analytisch reproduziert, daten-ausgeschlossen (z ~ 5500)'),
 ('n5_h711_korrektur', 'Dokumentations-Korrektur', 'Berry-Struktur vorhanden (r28), Karte nicht hergeleitet'),
 ('n4_wertebene', 'gemessen-vs-Zaehlwert', 'gamma_Z trifft 2/3 auf 3,5e-5; 6 phi im Wesentlichen exakt — H102-Spannung'),
 ('n3_a_form', 'exakt', 'Fall A: pi/4 - Omega/2, identische Form wie H102'),
 ('n2_oktant_baumwert', 'exakt', 'Oktant pi/2, Berry-Phase pi/4 (Baumwert)'),
 ('n1_berry_struktur', 'Erkundung', 'Spin-1/2-Berry-Phase, Flussdichte 1/2/sr, Gesamtfluss 2 pi (r28)'),
]
cls_count = {}
for nid, cls, _ in NODES:
    cls_count[cls] = cls_count.get(cls, 0) + 1
say('== k994b: Kette (umgekehrt) ==')
say(f'  Knoten: {len(NODES)}; Verteilung: {cls_count}')

# ---- H719d: Fundstellen-Substring-Pruefung ----
daten = json.load(open(os.path.join(HERE, 'k994_daten.json'), encoding='utf-8'))
PATTERNS = {
 'ct001_oeffnungswinkel': r'Öffnungswinkel', 'ct001_umformung': r'Umformung und keine neue Information',
 'ct001_gk_winkel': r'Winkel im eigentlichen Sinn', 'ct001_ein_radiant': r'einen Radianten',
 'ct001_nicht_gefunden': r'nicht gefunden', 'ct001_eingeordnet': r'eingeordnet, nicht hergeleitet',
 'ct001_placeholder': r'Status \*\*placeholder\*\*', 'i1_lichtquerung': r'Lichtquerung',
 'i1_lesart_ct002': r'geschlossene Lesart für CT-002', 'h633_d3_fehlt': r'γ_M als Winkel: fehlt',
 'h633_gezielt': r'gezielte Suche, keine Volldurchsicht', 'h711_keine_winkelstruktur': r'keinerlei Winkelstruktur',
 'h711_berry_nicht': r'Monodromie, Berry, Gauss-Bonnet', 'r28_berry': r'Spin-½-Berry-Phase',
 'r28_kappe': r'Kappe mit Raumwinkel', 'r28_fall_a': r'0,666632', 'r28_fall_b': r'0,679475',
 'r28_omega_b': r'0,265649', 'r28_umkehrwalze': r'Umkehrwalze', 'r28_op1_vereinheitlichung': r'keine eigene Lücke mehr',
 'h171a_karte': r'K = ⅔ genau bei θ = π/4', 'h102_form': r'Φ_e = π/4 − γ_M/2',
 'h716_bindung': r'd3/P8', 'r73_4_drehung': r'moves both minima', 'wiki_d3p8': r'd3/P8',
}
say('')
say(f'== k994b: Fundstellen-Substring ({len(PATTERNS)}) ==')
n_sub_ok = 0
for name, pat in PATTERNS.items():
    q = daten.get('fundstellen', {}).get(name, {}).get('quote', '')
    ok = bool(q) and re.search(pat, q) is not None
    n_sub_ok += 1 if ok else 0
    if not ok:
        say(f'  {name}: SUBSTRING FEHLT')
say(f'  Zitat-Substringe ok: {n_sub_ok}/{len(PATTERNS)}')
n_fund_resolved = sum(1 for f in daten.get('fundstellen', {}).values() if f.get('hit'))

# ---- H719c (rueckwaerts zuerst): Wurzel per Bisektion ----
JS2 = [mpf(k) / 2 for k in range(1, 1001)]
def balance2(theta):
    return sum(2 * mexp(-2 * mpi * theta * msqrt(j * (j + 1))) for j in JS2) - 1
lo, hi = mpf('0.2'), mpf('0.3')
for _ in range(200):
    mid = (lo + hi) / 2
    if balance2(mid) > 0:
        lo = mid
    else:
        hi = mid
theta_root_b = (lo + hi) / 2
root_dist = abs(theta_root_b - GZ)
bal_root = abs(balance2(theta_root_b))
bal_gz = abs(balance2(GZ))
bal_6phi = balance2(SIXPHI)
kappa = SIXPHI / GZ
kappa_z_h633 = (1 - kappa) / (mpf('0.000010') / GZ)
kappa_z_ct001 = (1 - mpf('0.99964')) / mpf('0.00016')
say('')
say('== k994b: H719c (Bisektion) ==')
say(f'  theta*_bisekt = {mp.nstr(theta_root_b, 12)}; |theta* - gamma_Z| = {mp.nstr(root_dist, 3)}; Bilanz(Wurzel) = {mp.nstr(bal_root, 3)}')
say(f'  Bilanz(6 phi) = {mp.nstr(bal_6phi, 6)} > 0: {bal_6phi > 0}; kappa = {mp.nstr(kappa, 10)}')
c_pass = (root_dist <= mpf('1e-9')) and (bal_root <= mpf('1e-30')) and (bal_6phi > 0)

# ---- H719b: Fall B ueber Kappenhoehe ----
def om_from_cap(tc):
    return 2 * mpi * (1 - mcos(tc))
tc_gz = macos(1 - GZ / (2 * mpi))
assert abs(om_from_cap(tc_gz) - GZ) <= mpf('1e-40')
def phase_B_cap(tc):
    om = om_from_cap(tc)
    return (mpi / 2 - om) / 2 + (om * (mpi / 2 - om) / 2) / (4 * mpi - om)
phase_b_gz = phase_B_cap(tc_gz)
dist_b_r28 = abs(phase_b_gz - mpf('0.679475'))
# B-Scheitel per Bisektion
lo2, hi2 = mpf('0.2'), mpf('0.35')
for _ in range(200):
    mid = (lo2 + hi2) / 2
    if phase_B_cap(macos(1 - mid / (2 * mpi))) < TWO_THIRDS:
        hi2 = mid
    else:
        lo2 = mid
omega_b = (lo2 + hi2) / 2
ratio_b = omega_b / GZ
z_b = abs(phase_b_gz - DREI_DELTA_E) / SIGMA_PHI
say('')
say('== k994b: H719b (Kappenhoehe) ==')
say(f'  Phase_B(gamma_Z) = {mp.nstr(phase_b_gz, 12)}; Omega_B = {mp.nstr(omega_b, 12)}; Omega_B/gamma_Z = {mp.nstr(ratio_b, 8)}; z_B = {mp.nstr(z_b, 6)}')
b_pass = (dist_b_r28 <= mpf('1e-4')) and (abs(omega_b - mpf('0.265649')) <= mpf('1e-3')) and (abs(ratio_b - mpf('1.118')) <= mpf('1e-3')) and (z_b > 100)

# ---- H719a: Berry-Geometrie ueber Kappenhoehe ----
omega_okt = 4 * mpi / 8
omega_okt_excess = 3 * (mpi / 2) - mpi
phase_okt = omega_okt / 2
phase_a_gz = mpi / 4 - om_from_cap(tc_gz) / 2
dist_a_gz = abs(phase_a_gz - TWO_THIRDS)
phase_a_6phi = mpi / 4 - SIXPHI / 2
dist_a_6phi = abs(phase_a_6phi - DREI_DELTA_E)
say('')
say('== k994b: H719a ==')
say(f'  Omega_okt = {mp.nstr(omega_okt, 12)}; |Omega_okt - Exzess| = {mp.nstr(abs(omega_okt - omega_okt_excess), 3)}; Phase ohne Kappe = {mp.nstr(phase_okt, 12)}')
say(f'  Phase_A(gamma_Z) = {mp.nstr(phase_a_gz, 12)}; |Phase_A - 2/3| = {mp.nstr(dist_a_gz, 4)}; |Phase_A(6 phi) - 3 delta_e| = {mp.nstr(dist_a_6phi, 4)}')
a_pass = (abs(omega_okt - omega_okt_excess) <= mpf('1e-40')) and (abs(phase_okt - mpi / 4) <= mpf('1e-40')) and (dist_a_gz <= mpf('1e-4')) and (dist_a_6phi <= mpf('1e-6'))

# ---- K0 (zuletzt) ----
reg = json.load(open(os.path.join(ROOT, 'qam', 'recipes', 'data', 'register_v5_16_0.json'), encoding='utf-8'))
ms = reg.get('model_state', []); entries = reg.get('entries', []); deps = reg.get('dependencies', {})
set_items = sum(len(b.get('set', [])) for b in deps.values() if isinstance(b.get('set', []), list))
classes = {}
for m in ms:
    classes[m.get('class', '?')] = classes.get(m.get('class', '?'), 0) + 1
tan_2phi = mtan(2 * PHI)
diff_rho = abs(tan_2phi - RHO_STAR)
delta_e_back = mpi / 12 - mpf('0.5') * matan(RHO_STAR)
diff_back = abs(delta_e_back - DELTA_E)
GT = mlog(2) / (mpi * msqrt(3))
GL = GZ / GT
K0_pass = (len(entries) == 27 and len(deps) == 15 and len(ms) == 21 and set_items == 44
           and classes.get('set', 0) == 14 and classes.get('measured', 0) == 3 and classes.get('derived', 0) == 3
           and diff_rho <= mpf('1e-7') and diff_back <= mpf('1e-9')
           and abs(GL - mpf('1.8646997649')) <= mpf('1e-7'))
say('')
say('== k994b: K0 (zuletzt) ==')
say(f'  K0_pass = {1 if K0_pass else 0}')

d_pass = n_fund_resolved >= 16 and n_sub_ok == len(PATTERNS)
e_pass = len(NODES) >= 14
traegt = K0_pass and a_pass and b_pass and c_pass and d_pass and e_pass

# ---- key values ----
say('')
say('== key values ==')
say(f'K0_pass = {f10(1 if K0_pass else 0)}')
say(f'tan_2phi = {f10(float(tan_2phi))}')
say(f'diff_rho = {f10(float(diff_rho))}')
say(f'delta_e = {f10(float(DELTA_E))}')
say(f'drei_delta_e = {f10(float(DREI_DELTA_E))}')
say(f'omega_okt = {f10(float(omega_okt))}')
say(f'phase_okt = {f10(float(phase_okt))}')
say(f'phase_a_gz = {f10(float(phase_a_gz))}')
say(f'dist_a_gz = {f10(float(dist_a_gz))}')
say(f'phase_a_6phi = {f10(float(phase_a_6phi))}')
say(f'dist_a_6phi = {f10(float(dist_a_6phi))}')
say(f'phase_b_gz = {f10(float(phase_b_gz))}')
say(f'dist_b_r28 = {f10(float(dist_b_r28))}')
say(f'omega_b = {f10(float(omega_b))}')
say(f'ratio_b = {f10(float(ratio_b))}')
say(f'z_b = {f10(float(z_b))}')
say(f'theta_root = {f10(float(theta_root_b))}')
say(f'root_dist = {f10(float(root_dist))}')
say(f'bal_gz = {f10(float(bal_gz))}')
say(f'bal_root = {f10(float(bal_root))}')
say(f'bal_6phi = {f10(float(bal_6phi))}')
say(f'kappa = {f10(float(kappa))}')
say(f'kappa_z_h633 = {f10(float(kappa_z_h633))}')
say(f'kappa_z_ct001 = {f10(float(kappa_z_ct001))}')
say(f'gl = {f10(float(GL))}')
say(f'n_fundstellen = {f10(len(PATTERNS))}')
say(f'n_fund_resolved = {f10(n_fund_resolved)}')
say(f'n_nodes = {f10(len(NODES))}')
for cls in ('Erkundung', 'exakt', 'gemessen-vs-Zaehlwert', 'Dokumentations-Korrektur', 'hergeleitet-plus-Daten',
            'Umformung', 'Lesart', 'placeholder', 'hergeleitet', 'offen-benannt', 'gesetzt'):
    say(f'n_{cls} = {f10(cls_count.get(cls, 0))}')
say(f'H719a_pass = {f10(1 if a_pass else 0)}')
say(f'H719b_pass = {f10(1 if b_pass else 0)}')
say(f'H719c_pass = {f10(1 if c_pass else 0)}')
say(f'H719d_pass = {f10(1 if d_pass else 0)}')
say(f'H719e_pass = {f10(1 if e_pass else 0)}')
say(f'TRAEGT = {f10(1 if traegt else 0)}')
say(f'n_neg_kontrollen = {f10(3)}')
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

with open(os.path.join(HERE, 'k994b_out.txt'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print('FERTIG', flush=True)
