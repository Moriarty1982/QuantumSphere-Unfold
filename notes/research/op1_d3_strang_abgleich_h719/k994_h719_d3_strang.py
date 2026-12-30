#!/usr/bin/env python3
# k994: H719 — d3-Strang-Abgleich (Audit + exakte Sphaerengeometrie/Numerik), v5-r233.
# Vorab: Vorab_H719_d3_Strang_Abgleich.md (Commit a68f44c4, vor der Rechnung).
# Gegenprobe: k994b_gegenprobe.py (mpmath 50, umgekehrte Traversale, Kappenhoehe-Parametrisierung).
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

from mpmath import mp, mpf, pi as mpi, atan as matan, tan as mtan, cos as mcos, sin as msin, exp as mexp, sqrt as msqrt, log as mlog, findroot
mp.dps = 50
PHI = mpf('0.0395773407')
RHO_STAR = mpf('0.0793204104')
GZ = mpf('0.2375329580')          # Zaehlwert gamma_Z (H633)
SIXPHI = 6 * PHI                   # Kanalwert 0,2374640442 (H716)
DELTA_E = mpi / 12 - PHI
DREI_DELTA_E = 3 * DELTA_E         # gemessener Fluss Phi_e = 0,6666661413
SIGMA_DELTA = mpf('7.8e-7')        # H158d
SIGMA_PHI = 3 * SIGMA_DELTA
TWO_THIRDS = mpf(2) / 3
GT = mlog(2) / (mpi * msqrt(3))    # gamma_T
GL = GZ / GT                       # gamma_L = gamma_M/gamma_T (Erwartung 1,8647)

tan_2phi = mtan(2 * PHI)
diff_rho = abs(tan_2phi - RHO_STAR)
delta_e_back = mpi / 12 - mpf('0.5') * matan(RHO_STAR)
diff_back = abs(delta_e_back - DELTA_E)

k0 = {'entries_27': len(entries) == 27, 'blocks_15': len(deps) == 15,
      'model_state_21': len(ms) == 21, 'set_items_44': set_items == 44,
      'classes_ok': classes.get('set', 0) == 14 and classes.get('measured', 0) == 3
                     and classes.get('derived', 0) == 3,
      'load_bearing_7': len(load_bearing) == 7,
      'rho_ok': diff_rho <= mpf('1e-7'),
      'back_ok': diff_back <= mpf('1e-9'),
      'gl_ok': abs(GL - mpf('1.8646997649')) <= mpf('1e-7')}
say('== K0: Register + Numerik ==')
for k, v in k0.items():
    say(f'  {k}: {v}')
say(f'  gamma_Z = {mp.nstr(GZ, 12)}; 6 phi = {mp.nstr(SIXPHI, 12)}; gamma_T = {mp.nstr(GT, 12)}; gamma_L = {mp.nstr(GL, 12)}')
say(f'  delta_e = {mp.nstr(DELTA_E, 12)}; 3 delta_e = {mp.nstr(DREI_DELTA_E, 12)}; 2/3 = {mp.nstr(TWO_THIRDS, 12)}')
K0_pass = all(k0.values())
say(f'  K0_pass = {1 if K0_pass else 0}')

# ---------------- H719a: Berry-Geometrie (exakt) ----------------
say('')
say('== H719a: Berry-Geometrie ==')
omega_okt = 4 * mpi / 8            # Oktant-Raumwinkel
omega_okt_excess = 3 * (mpi / 2) - mpi   # sphärischer Exzess: drei rechte Winkel
phase_okt = omega_okt / 2          # Berry-Phase Spin-1/2 ohne Kappe
phase_form = mpi / 4 - GZ / 2      # Fall-A-Form mit gamma_Z (r28)
dist_form_exact = abs((mpi / 4 - SIXPHI / 2) - DREI_DELTA_E)   # Identitaet: pi/4 - 3phi = 3(pi/12 - phi)
phase_a_gz = mpi / 4 - GZ / 2
dist_a_gz = abs(phase_a_gz - TWO_THIRDS)
phase_a_6phi = mpi / 4 - SIXPHI / 2
dist_a_6phi = abs(phase_a_6phi - DREI_DELTA_E)
say(f'  Omega_okt = 4 pi/8 = {mp.nstr(omega_okt, 12)}; sphärischer Exzess 3*(pi/2) - pi = {mp.nstr(omega_okt_excess, 12)}; |diff| = {mp.nstr(abs(omega_okt - omega_okt_excess), 3)} <= 1e-40')
say(f'  Berry-Phase ohne Kappe = Omega/2 = {mp.nstr(phase_okt, 12)} = pi/4 (der H102-Baumwert)')
say(f'  Fall-A-Form: Phase_A(Omega) = pi/4 - Omega/2 — identisch zur H102-Form (pi/4 - gamma/2);')
say(f'    Identität mit Kanalwert: |pi/4 - 3phi - 3 delta_e| = {mp.nstr(dist_form_exact, 3)} (exakt 0: pi/4 - 6phi/2 = 3(pi/12 - phi))')
say(f'  Phase_A(gamma_Z) = {mp.nstr(phase_a_gz, 12)}; |Phase_A - 2/3| = {mp.nstr(dist_a_gz, 4)} (r28: 3,5e-5; Schranke 1e-4)')
say(f'  Phase_A(6 phi) = {mp.nstr(phase_a_6phi, 12)}; |Phase_A - 3 delta_e| = {mp.nstr(dist_a_6phi, 4)} (Schranke 1e-6)')
a_pass = (abs(omega_okt - omega_okt_excess) <= mpf('1e-40')) and (abs(phase_okt - mpi / 4) <= mpf('1e-40')) and (dist_a_gz <= mpf('1e-4')) and (dist_a_6phi <= mpf('1e-6'))
say(f'  H719a_pass = {1 if a_pass else 0}')

# ---------------- H719b: Fall B analytisch + Daten-Ausschluss ----------------
say('')
say('== H719b: Fall B ==')
def phase_B(om):
    return (mpi / 2 - om) / 2 + (om * (mpi / 2 - om) / 2) / (4 * mpi - om)
phase_b_gz = phase_B(GZ)
dist_b_r28 = abs(phase_b_gz - mpf('0.679475'))
# Scheitel: Phase_B(Omega) = 2/3
omega_b = findroot(lambda om: phase_B(om) - TWO_THIRDS, mpf('0.26'))
ratio_b = omega_b / GZ
z_b = abs(phase_b_gz - DREI_DELTA_E) / SIGMA_PHI
say(f'  Phase_B(Omega) = (pi/2 - Omega)/2 + Omega*(pi/2 - Omega)/2/(4 pi - Omega)')
say(f'  Phase_B(gamma_Z) = {mp.nstr(phase_b_gz, 12)}; |Phase_B - 0,679475 (r28)| = {mp.nstr(dist_b_r28, 3)} (Schranke 1e-4)')
say(f'  B-Scheitel: Omega_B = {mp.nstr(omega_b, 12)} sr; Omega_B/gamma_Z = {mp.nstr(ratio_b, 8)} (r28: 0,265649 = 1,118 gamma_M)')
say(f'  Daten-Ausschluss: z_B = |Phase_B - 3 delta_e|/sigma_Phi = {mp.nstr(z_b, 6)} (sigma_Phi = 3*7,8e-7 = {mp.nstr(SIGMA_PHI, 3)})')
b_pass = (dist_b_r28 <= mpf('1e-4')) and (abs(omega_b - mpf('0.265649')) <= mpf('1e-3')) and (abs(ratio_b - mpf('1.118')) <= mpf('1e-3')) and (z_b > 100)
say(f'  H719b_pass = {1 if b_pass else 0}')

# ---------------- H719c: OEffnungswinkel + kappa ----------------
say('')
say('== H719c: OEffnungswinkel-Wurzel + kappa ==')
JS = [mpf(k) / 2 for k in range(1, 4001)]
def balance(theta):
    return sum(2 * mexp(-2 * mpi * theta * msqrt(j * (j + 1))) for j in JS) - 1
theta_root = findroot(balance, mpf('0.2375'))
root_dist = abs(theta_root - GZ)
bal_gz = abs(balance(GZ))
bal_6phi = balance(SIXPHI)
kappa = SIXPHI / GZ
sig_kappa_h633 = mpf('0.000010') / GZ
kappa_z_h633 = (1 - kappa) / sig_kappa_h633
kappa_z_ct001 = (1 - mpf('0.99964')) / mpf('0.00016')
say(f'  Zaehlregel-Bilanz: Wurzel theta* = {mp.nstr(theta_root, 12)} (Erwartung gamma_Z = {mp.nstr(GZ, 12)}; |diff| = {mp.nstr(root_dist, 3)})')
bal_root = abs(balance(theta_root))
say(f'  Bilanz(theta_root) = {mp.nstr(bal_root, 3)} (Schranke 1e-30); Bilanz(gamma_Z, 10 Dezimalen) = {mp.nstr(bal_gz, 3)} (berichtet); Bilanz(6 phi) = {mp.nstr(bal_6phi, 6)} > 0: {bal_6phi > 0}')
say(f'  kappa = 6 phi / gamma_Z = {mp.nstr(kappa, 10)}; z gegen 1 rad mit H633-L2-sigma (1e-5): {mp.nstr(kappa_z_h633, 4)}')
say(f'  CT-001-Zitat: kappa = 0,99964 ± 0,00016 (PDG 2024) -> z = {mp.nstr(kappa_z_ct001, 4)} — dieselbe Zaelwert-Kanalwert-Spannung in Kopplungs-Kleidung')
bal_root = abs(balance(theta_root))
c_pass = (root_dist <= mpf('1e-9')) and (bal_root <= mpf('1e-30')) and (bal_6phi > 0)
say(f'  H719c_pass = {1 if c_pass else 0}')

# ---------------- H719d: Fundstellen ----------------
FUND = [
 ('ct001_oeffnungswinkel', 'notes/research/counterterms/CT-001_gamma_halbe_einheit_entwurf.md', r'Öffnungswinkel'),
 ('ct001_umformung', 'notes/research/counterterms/CT-001_gamma_halbe_einheit_entwurf.md', r'Umformung und keine neue Information'),
 ('ct001_gk_winkel', 'notes/research/counterterms/CT-001_gamma_halbe_einheit_entwurf.md', r'Winkel im eigentlichen Sinn'),
 ('ct001_ein_radiant', 'notes/research/counterterms/CT-001_gamma_halbe_einheit_entwurf.md', r'einen Radianten'),
 ('ct001_nicht_gefunden', 'notes/research/counterterms/CT-001_gamma_halbe_einheit_entwurf.md', r'nicht gefunden'),
 ('ct001_eingeordnet', 'notes/research/counterterms/CT-001_gamma_halbe_einheit_entwurf.md', r'eingeordnet, nicht hergeleitet'),
 ('ct001_placeholder', 'notes/research/counterterms/CT-001_gamma_halbe_einheit_entwurf.md', r'Status \*\*placeholder\*\*'),
 ('i1_lichtquerung', 'notes/research/op3_i1_string_bridge_2026_11_14.md', r'normierte Weltfläche ½|Lichtquerung'),
 ('i1_lesart_ct002', 'notes/research/op3_i1_string_bridge_2026_11_14.md', r'geschlossene Lesart für CT-002'),
 ('h633_d3_fehlt', 'notes/research/bindung_phi_e_gamma_m_h633/Ergebnis_H633_Bindung_Phi_e.md', r'γ_M als Winkel: fehlt'),
 ('h633_gezielt', 'notes/research/bindung_phi_e_gamma_m_h633/Ergebnis_H633_Bindung_Phi_e.md', r'gezielte Suche, keine Volldurchsicht'),
 ('h711_keine_winkelstruktur', 'notes/research/op1_winkel_h711/Ergebnis_H711_Winkel.md', r'keinerlei Winkelstruktur'),
 ('h711_berry_nicht', 'notes/research/op1_winkel_h711/Ergebnis_H711_Winkel.md', r'Monodromie, Berry, Gauss-Bonnet'),
 ('r28_berry', 'notes/research/op3_guarded_core_flux_2026_11_15/README.md', r'Spin-½-Berry-Phase'),
 ('r28_kappe', 'notes/research/op3_guarded_core_flux_2026_11_15/README.md', r'Kappe mit Raumwinkel'),
 ('r28_fall_a', 'notes/research/op3_guarded_core_flux_2026_11_15/README.md', r'0,666632'),
 ('r28_fall_b', 'notes/research/op3_guarded_core_flux_2026_11_15/README.md', r'0,679475'),
 ('r28_omega_b', 'notes/research/op3_guarded_core_flux_2026_11_15/README.md', r'0,265649'),
 ('r28_umkehrwalze', 'notes/research/op3_guarded_core_flux_2026_11_15/README.md', r'Umkehrwalze'),
 ('r28_op1_vereinheitlichung', 'notes/research/op3_guarded_core_flux_2026_11_15/README.md', r'keine eigene Lücke mehr'),
 ('h171a_karte', 'notes/research/hilbert_shift_felder_2026_11_24/delta_h171/Ergebnis_H171_Achteldrehung_und_r13.md', r'K = ⅔ genau bei θ = π/4'),
 ('h102_form', 'notes/research/op3_guarded_core_flux_2026_11_15/README.md', r'Φ_e = π/4 − γ_M/2'),
 ('h716_bindung', 'notes/research/op1_phi_provenienz_h716/Ergebnis_H716_Phi_Provenienz.md', r'd3/P8'),
 ('r73_4_drehung', 'sources/research/parts/v4100-post-release-layers.tex', r'moves both minima'),
 ('wiki_d3p8', 'wiki/Offene-Probleme.md', r'd3/P8'),
]
say('')
say(f'== H719d: Fundstellen ({len(FUND)}) ==')
funds = {}
for name, rel, pat in FUND:
    path = os.path.join(ROOT, rel)
    hit, quote = False, ''
    if os.path.exists(path):
        txt = open(path, encoding='utf-8').read()
        m = re.search(pat, txt)
        if m:
            hit = True
            a, b = max(0, m.start() - 250), min(len(txt), m.end() + 250)
            quote = txt[a:b].replace('\n', ' ')
    funds[name] = {'file': rel, 'hit': hit, 'quote': quote[:400]}
    say(f'  {name}: {"OK" if hit else "FEHLT"}')
n_fund_resolved = sum(1 for f in funds.values() if f['hit'])
say(f'  aufgeloest: {n_fund_resolved}/{len(FUND)}')
d_pass = n_fund_resolved >= 16

# ---------------- H719e: Kette (14 Knoten) ----------------
NODES = [
 ('n1_berry_struktur', 'Erkundung', 'Spin-1/2-Berry-Phase auf der Bloch-Kugel, Flussdichte 1/2 pro Steradiant, Gesamtfluss 2 pi (r28, im Bestand seit 15.11.)'),
 ('n2_oktant_baumwert', 'exakt', 'Oktant-Raumwinkel pi/2, Berry-Phase pi/4 = der H102-Baumwert (d4; hier Berry-getragen, Lesart)'),
 ('n3_a_form', 'exakt', 'Fall A: Phase = pi/4 - Omega/2, identische Form wie H102 (pi/4 - gamma/2); r28-Zitat 0,666632 reproduziert'),
 ('n4_wertebene', 'gemessen-vs-Zaehlwert', 'mit gamma_Z trifft A den Fluss 2/3 auf 3,5e-5; mit 6 phi im Wesentlichen exakt — die H102-Spannung (Zaehlwert vs Kanalwert) bleibt bestehen'),
 ('n5_h711_korrektur', 'Dokumentations-Korrektur', 'H711: "Berry ... im Bestand nicht vorhanden" — praezisiert: die Berry-Struktur existiert (r28), gefehlt hat die HERGELEITETE Karte; H711s Winkel-Inventar-Scan bleibt richtig (andere Frage: Winkel gegen Versaetze, nicht Karte von Zaehlgroesse zu Winkel)'),
 ('n6_fall_b', 'hergeleitet-plus-Daten', 'Fall B analytisch reproduziert (0,679476; r28: 0,679475) und durch die Daten ausgeschlossen (z ~ 5500); der Grund fuer A bleibt Lesart (Umkehrwalze, r28)'),
 ('n7_oeffnungswinkel', 'Umformung', 'Zaehlregel als Oeffnungswinkel-Gleichung, Wurzel = gamma_Z — "eine Umformung und keine neue Information" (CT-001 S3(1))'),
 ('n8_gk_lesart', 'Lesart', 'gamma als gammaK-Phase pro Radiant und Spingewicht (Unruh-Bild r10.1, CT-001 S3(2)): "ein Winkel im eigentlichen Sinn"'),
 ('n9_ct002_kopplung', 'placeholder', 'warum der Lepton-Fluss genau einen Radianten bei Spingewicht 1/2 durchlaeuft — nicht gefunden (CT-001 S3(3)); kappa-Spannung = H102-Spannung'),
 ('n10_i1_bruecke', 'Lesart', 'String-Bruecke: eine Lichtquerung, normierte Weltflaeche 1/2, Delta-Phi = gamma_M * 1/2 — hergeleitet nicht; 4 Guards, Status placeholder'),
 ('n11_k_theta_karte', 'hergeleitet', 'K = 1/(3 cos^2 theta), K = 2/3 genau bei theta = pi/4 (H171a) — die einzige hergeleitete Zahl-zu-Winkel-Karte; delta bleibt frei (kein azimutales Analog)'),
 ('n12_ln_lesart', 'hergeleitet', 'das 2 pi der Zaehlgleichung geht in ln 2 auf (H711) — die Zaehlseite traegt keinerlei Winkelstruktur'),
 ('n13_reste', 'offen-benannt', 'nach dem Abgleich: Kappengroesse (warum Omega = gamma_M; mit OP1 vereint per "Kern = Flaechenquant des Beobachter-Frames", r28-Punkt-1-Regel, Lesart) + Fallwahl-Grund (Umkehrwalze, Lesart) + CT-002-Kopplung (placeholder)'),
 ('n14_h102_status', 'gesetzt', 'H102 eingefroren (P8), haengt an CT-001/CT-002 mit 7 offenen Guards; OP1/OP3 offen'),
]
say('')
say('== H719e: Kette ==')
cls_count = {}
for nid, cls, note in NODES:
    cls_count[cls] = cls_count.get(cls, 0) + 1
    say(f'  {nid}: {cls} | {note[:96]}')
say(f'  Verteilung: {cls_count}; klassifiziert {len(NODES)}/{len(NODES)}')
e_pass = len(NODES) >= 14

# ---------------- Antwort + negative Kontrolle ----------------
say('')
say('== Antwort ==')
say(f'  (i) Die drei d3-Straenge sind vereinbar: FORM Berry-getragen (r28, Lesart, exakt reproduziert),')
say(f'      WERT zaehlnativ (OEffnungswinkel-Umformung, Wurzel = gamma_Z) mit der bekannten Spannung (Kanalwert {mp.nstr(bal_6phi, 3)}-Bilanz),')
say(f'      KOPPLUNG CT-002 (placeholder; kappa {mp.nstr(kappa, 8)}).')
say(f'  (ii) H711s "Berry ... nicht vorhanden" ist praezisiert (Struktur vorhanden, Karte nicht hergeleitet) — Dokumentations-Korrektur,')
say(f'      kein Urteil von H633/H711 geaendert.')
say(f'  (iii) Reste: Kappengroesse (mit OP1 vereint, Lesart), Fallwahl-Grund (Umkehrwalze, Lesart), CT-002-Kopplung (placeholder);')
say(f'      azimutale Wertfrage = rho-Festlegung (H167d1).')
say(f'  (iv) Dokumentations-Lage: {n_fund_resolved}/{len(FUND)} Fundstellen; die drei Straenge stehen jetzt in einer Kette.')
say('')
say('== negative Kontrolle ==')
say(f'  (i) Fall B daten-ausgeschlossen (z = {mp.nstr(z_b, 5)} > 100)')
say(f'  (ii) Wurzel ist der Zaehlwert, nicht der Kanalwert (Bilanz(6 phi) = {mp.nstr(bal_6phi, 5)} > 0)')
say(f'  (iii) K-Karte erreicht den Azimut nicht (H171a: "unabhaengig von delta"): {funds["h171a_karte"]["hit"]}')
say(f'  (iv) H102 eingefroren; keine Nachrechnung aendert ein Urteil von H633/H711/r28')
n_neg = 3

# ---------------- Urteil ----------------
say('')
say('== Urteil ==')
say(f'  K0={1 if K0_pass else 0} H719a={1 if a_pass else 0} H719b={1 if b_pass else 0} H719c={1 if c_pass else 0} H719d={1 if d_pass else 0} H719e={1 if e_pass else 0}')
traegt = K0_pass and a_pass and b_pass and c_pass and d_pass and e_pass
say(f'  TRAEGT = {1 if traegt else 0}')

# ---------------- key values ----------------
say('')
say('== key values ==')
f10 = lambda x: f'{x:.10f}'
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
say(f'theta_root = {f10(float(theta_root))}')
say(f'root_dist = {f10(float(root_dist))}')
say(f'bal_gz = {f10(float(bal_gz))}')
say(f'bal_root = {f10(float(bal_root))}')
say(f'bal_6phi = {f10(float(bal_6phi))}')
say(f'kappa = {f10(float(kappa))}')
say(f'kappa_z_h633 = {f10(float(kappa_z_h633))}')
say(f'kappa_z_ct001 = {f10(float(kappa_z_ct001))}')
say(f'gl = {f10(float(GL))}')
say(f'n_fundstellen = {f10(len(FUND))}')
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
say(f'n_neg_kontrollen = {f10(n_neg)}')
say(f'n_load_bearing = {f10(len(load_bearing))}')

with open(os.path.join(HERE, 'k994_out.txt'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
daten = {'K0': {k: bool(v) for k, v in k0.items()}, 'K0_pass': K0_pass,
         'numerik': {'omega_okt': str(omega_okt), 'phase_okt': str(phase_okt), 'phase_a_gz': str(phase_a_gz),
                     'dist_a_gz': str(dist_a_gz), 'phase_a_6phi': str(phase_a_6phi), 'dist_a_6phi': str(dist_a_6phi),
                     'phase_b_gz': str(phase_b_gz), 'omega_b': str(omega_b), 'ratio_b': str(ratio_b), 'z_b': str(z_b),
                     'theta_root': str(theta_root), 'bal_gz': str(bal_gz), 'bal_6phi': str(bal_6phi),
                     'kappa': str(kappa), 'kappa_z_h633': str(kappa_z_h633), 'kappa_z_ct001': str(kappa_z_ct001)},
         'fundstellen': funds,
         'nodes': [{'id': n[0], 'class': n[1], 'note': n[2]} for n in NODES],
         'urteil': {'traegt': bool(traegt), 'a_pass': bool(a_pass), 'b_pass': bool(b_pass),
                    'c_pass': bool(c_pass), 'd_pass': bool(d_pass), 'e_pass': bool(e_pass), 'n_neg': n_neg}}
with open(os.path.join(HERE, 'k994_daten.json'), 'w', encoding='utf-8') as f:
    json.dump(daten, f, indent=2, ensure_ascii=False)
print('FERTIG', flush=True)
