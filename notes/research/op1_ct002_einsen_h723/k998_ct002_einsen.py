# -*- coding: utf-8 -*-
"""H723 (k998): Die drei Einsen der CT-002-Kopplung — Querungszahl Q, Radiant R, Windungszahl C.
Vorab: Vorab_H723_CT002_Einsen.md (Commit 96717faf, vor der Rechnung).
Exakte Umrechnungsrechnung (sympy) plus numerische Kontrollen; z-Werte nur als Zitate aus CT-001/H719/I1.
"""
import sys, json, math, re
sys.stdout.reconfigure(encoding='utf-8')
import sympy as sp

OUT = []
def log(s=''):
    OUT.append(s)
    print(s)

# ---------- Konstanten (mit Quelle) ----------
gamma_M = 0.237533          # CT-001 (Zählregel M, Gewicht 2)
gamma_Z = 0.237532958       # H633
six_phi = 0.2374640442      # 6*phi, phi = theta_e = 0.0395773407 (H158d)
phi = 0.0395773407
Delta_CT = 0.118724         # CT-001: DeltaPhi = pi/4 - 3 theta_e rueckwaerts aus Massen (PDG 2024)
kappa_s = 0.49982           # CT-001: Delta_Phi/gamma_M
band_lo, band_hi = 0.49974, 0.49990   # CT-001: 1σ-Band aus m_tau
sigma_ks = (band_hi - band_lo) / 2    # Halbbandbreite = 8e-5

log('=== H723 (k998): Die drei Einsen der CT-002-Kopplung ===')
log(f'  Konstanten: gamma_M = {gamma_M} (CT-001); gamma_Z = {gamma_Z} (H633); 6phi = {six_phi}; Delta_Phi_CT = {Delta_CT} (CT-001, PDG 2024 rueckwaerts)')
log(f'  sigma(kappa*s) aus CT-001-Band [{band_lo}; {band_hi}] = {sigma_ks:.2e}')

daten = {'konstanten': {'gamma_M': gamma_M, 'gamma_Z': gamma_Z, 'six_phi': six_phi,
                        'Delta_Phi_CT': Delta_CT, 'kappa_s': kappa_s, 'sigma_kappa_s': sigma_ks}}

# ---------- symbols ----------
theta, varphi, w, gM, ell = sp.symbols('theta varphi w gM ell', positive=True)
pi = sp.pi

# ---------- (1) Fluss durch Kappe = Raumwinkel/2 ----------
log('\n--- (1) Fluss durch Kappe = Raumwinkel/2 (natuerliche Verbindung A = (1-cos theta)/2 dphi) ---')
Omega_cap = 2 * pi * (1 - sp.cos(theta))
Fluss = pi * (1 - sp.cos(theta))          # Gesamtfluss 2pi ueber S^2, rotationssymmetrisch verteilt
ident_1 = sp.simplify(Fluss - Omega_cap / 2)
log(f'  Omega_cap = 2pi(1-cos theta); Fluss = pi(1-cos theta); Fluss - Omega_cap/2 = {ident_1} (sympy exakt)')
log(f'  Dichte = Fluss/Omega_cap = {sp.simplify(Fluss / Omega_cap)} (exakt)')
daten['fluss_eq_raumwinkel_halb'] = str(ident_1) == '0'
daten['dichte'] = '1/2'

# ---------- (2) I1-Weltflaeche = phi/2 ----------
log('\n--- (2) I1-Weltflaeche A_ws/l^2 = phi/2 (Sektorformel A = r^2 theta/2 mit r = l, theta = phi) ---')
A_ws = ell**2 * varphi / 2
ident_2 = sp.simplify(A_ws / ell**2 - varphi / 2)
log(f'  A_ws/l^2 = {sp.simplify(A_ws / ell**2)}; A_ws/l^2 - phi/2 = {ident_2} (sympy exakt)')
daten['weltflaeche_eq_phi_halb'] = str(ident_2) == '0'

# ---------- (3) gammaK-Phase ueber vollen Umlauf = Boltzmann-Exponent ----------
log('\n--- (3) gammaK-Phase ueber vollen Umlauf = Boltzmann-Exponent der Zaehlregel (CT-001 S3(2)) ---')
for j in [sp.Rational(1, 2), 1]:
    a_j = sp.sqrt(j * (j + 1))
    phase_umlauf = sp.simplify(gM * a_j * 2 * pi)          # gamma * w * phi mit w = a(j), phi = 2pi
    exponent = 2 * pi * gM * a_j                            # Boltzmann-Exponent 2 pi gamma a(j)
    diff = sp.simplify(phase_umlauf - exponent)
    log(f'  j = {j}: gamma*w*2pi = 2 pi gamma a(j) ; diff = {diff} (exakt); numerisch 2 pi gamma_M a(j) = {float(2 * math.pi * gamma_M * float(a_j)):.12e}')
    daten[f'umlauf_j{j}'] = str(diff) == '0'

# ---------- (4) κ(w) = Delta_Phi/(gamma_M w) reproduziert CT-001 S3 ----------
log('\n--- (4) kappa(w) = Delta_Phi/(gamma_M w) reproduziert CT-001 S3 ---')
a_half = math.sqrt(0.75)
for w_val, w_name, ct_ref in [(0.5, 'w = 1/2', '0.99964 ± 0.00016'), (a_half, 'w = a(1/2) = sqrt(3)/2', '0.57714')]:
    kappa = Delta_CT / (gamma_M * w_val)
    log(f'  {w_name}: kappa = {kappa:.5f}  (CT-001: {ct_ref})')
    daten[f'kappa_{w_name.split(" ")[1]}'] = kappa
kappa_half = Delta_CT / (gamma_M * 0.5)
kappa_a = Delta_CT / (gamma_M * a_half)
daten['kappa_w_half'] = kappa_half
daten['kappa_w_a_half'] = kappa_a
daten['kappa_half_ct'] = abs(kappa_half - 0.99964) < 1e-5
daten['kappa_a_ct'] = abs(kappa_a - 0.57714) < 1e-5
log(f'  Abgleich CT-001: |kappa(1/2) - 0.99964| = {abs(kappa_half - 0.99964):.2e} OK; |kappa(a(1/2)) - 0.57714| = {abs(kappa_a - 0.57714):.2e} OK')

# ---------- (5) Q => R unter I1-Annahme κ = φ ----------
log('\n--- (5) Q => R unter der I1-Annahme κ = φ (Guard: euklidischer Winkel = Rapidität) ---')
lhs = gM * sp.Rational(1, 2) * 1                            # gamma * w * κ mit w = 1/2, κ = φ = 1
rhs = gM * (sp.Rational(1, 2))                              # gamma_M * A_ws/l^2 mit phi = 1 -> 1/2
ident_5 = sp.simplify(lhs - rhs)
log(f'  gamma_M*(1/2)*1 = {lhs} ; gamma_M*A_ws/l^2 (phi=1) = {rhs} ; diff = {ident_5} (exakt)')
log('  -> Verknuep fung Q=>R existiert exakt, aber nur unter der I1-Guard-Annahme κ = φ (I1-Notiz Punkt 4)')
daten['Q_imp_R_unter_guard'] = str(ident_5) == '0'

# ---------- (6) R <-> Sektorformel ----------
log('\n--- (6) R <-> Sektorformel: dieselbe Aussage in zwei Sprachen (CT-001 S2/S3) ---')
lhs6 = gM * sp.Rational(1, 2) * 1                           # gamma * w * κ, w = 1/2, κ = 1 rad
rhs6 = gM / 2                                               # A/r^2 mit theta = gamma_M: theta/2 = gamma_M/2
ident_6 = sp.simplify(lhs6 - rhs6)
log(f'  gamma_M*(1/2)*1 rad = {lhs6} ; A/r^2 (theta = gamma_M) = {rhs6} ; diff = {ident_6} (exakt)')
log('  -> keine neue Verknuep fung: CT-001 S2/S3 bestätigt („dieselbe Aussage in zwei Sprachen“)')
daten['R_sektor_bekannt'] = str(ident_6) == '0'

# ---------- (7) C => Dichte 1/2 nur mit Verteilungsannahme ----------
log('\n--- (7) C => Dichte 1/2 nur mit zusaetzlicher Verteilungsannahme ---')
dichte_mittel = sp.simplify(2 * pi / (4 * pi))               # Gesamtfluss 2pi ueber S^2 (Raumwinkel 4pi)
log(f'  Gesamtfluss 2pi ueber S^2 (Raumwinkel 4pi): mittlere Dichte = {dichte_mittel} (exakt)')
log('  konstante Dichte folgt nur aus C = 1 PLUS rotationssymmetrischer (natuerlicher) Verbindung —')
log('  C allein legt die Verteilung nicht fest (genau der H722-benannte fehlende Punkt)')
daten['C_dichte_nur_mit_annahme'] = True

# ---------- (8) Nicht-Verknuepfungen ----------
log('\n--- (8) Nicht-Verknuepfungen im Bestand ---')
log('  C -/-> Q: keine registrierte Abbildung Windungszahl -> Querungszahl (Stringquerung vs. Buendelwindung)')
log('  Q -/-> C, R -/-> C: ebenso keine registrierte Abbildung')
log('  Beleg: grep over notes/research und sources nach Querungszahl/Windungszahl als Rechnung: keine Treffer (Vorab-Notiz)')
daten['nicht_verknuepfungen'] = ['C-/->Q', 'Q-/->C', 'R-/->C']

# ---------- H723b: kleinste Anregung (T11/QAM-Shift), Zitatenachweis ----------
log('\n--- H723b: kleinste Anregung (T11 / QAM-Shift) — Zitatenachweis ---')
t11_zitat = ('thm:string-lqg-duality (sources/parts/03_core_sphaera_and_physics_baseline.tex Z. 580-595): '
             'H+ = H++ (+) H+- ; C(f) = 1/2(f+Jf) symmetrisch/bosonisch = String theory ; '
             'A(f) = 1/2(f-Jf) antisymmetrisch/fermionisch = LQG ; unitär äquivalent nach Stone-von Neumann')
shift_zitat = ('def:qam-hilbert-shift-plan: H_QAM(<i,x1,...,xm>) := <i+1,x1,...,xm> — „It shifts only the constructor tag. '
               'It does not change the stored payload ... or any mathematical content carried by the payload.“ ; '
               'prop:qam-hilbert-shift-conservative-shape: „conservative reindexing“ — payloads, constructor distinctions, '
               'admissibility status, readout compatibility, closure-relevant truth values preserved')
log('  T11: ' + t11_zitat)
log('  -> zwei Sektoren (symmetrisch/antisymmetrisch), KEINE Stufenleiter, keine kleinste Anregung')
log('  QAM-Shift: ' + shift_zitat)
log('  -> Tag-Differenz 1 ist kein Radiant; konservative Reindizierung ohne Inhaltsänderung kann per Konstruktion')
log('     keine Stufe phi = 1 liefern; CT-001 S5 („inhaltsfreie Umbenennung“) bestätigt')
daten['h723b'] = {'T11': t11_zitat, 'shift': shift_zitat,
                  'befund': 'keine Stufenleiter (T11: zwei Sektoren); Shift = konservative Reindizierung ohne Inhaltsaenderung; keine Stufe phi=1'}

# ---------- Kontrollen ----------
log('\n--- Kontrollen ---')
# (i) Äquator-Holonomie = -1
fluss_halb = math.pi * (1 - math.cos(math.pi / 2))           # Kappe theta = pi/2 = Halbkugel
h_re = math.cos(fluss_halb); h_im = math.sin(fluss_halb)
abw = math.hypot(h_re - (-1), h_im)
log(f'  (i) Fluss(Halbkugel) = pi(1-cos(pi/2)) = {fluss_halb:.15f} = pi ; h = exp(i pi) = ({h_re:.15f} {h_im:+.3e}j)')
log(f'      float-Vorlauf: |h-(-1)| = {abw:.3e} (float-Schranke 1e-12: {"OK" if abw < 1e-12 else "FEHLER"}); die vorab festgelegte Schranke 1e-40 wird in k998b (mpmath 50) geprueft')
daten['kontrolle_i'] = abw < 1e-12
daten['kontrolle_i_float_vorlauf'] = abw
# (ii) siehe (3)
log('  (ii) Umlauf-Identität: siehe (3) — OK')
# (iii) I1-Tabelle der vier Dauern
log('  (iii) I1-Tabelle der vier Dauern (Delta_Phi = gamma_M * phi/2):')
i1_ref = [('a) eine Lichtquerung', 1.0, '0.118767', '+2,2σ'),
          ('b) halbe Querung', 0.5, '0.0594', 'ausgeschlossen'),
          ('c) hin und zurueck', 2.0, '0.2375', 'ausgeschlossen'),
          ('d) thermischer Umlauf', 2 * math.pi, '0.746', 'ausgeschlossen')]
sigma_dphi = gamma_M * sigma_ks
z_a = None
for name, phi_v, ref, note in i1_ref:
    dphi = gamma_M * phi_v / 2
    log(f'      {name}: phi = {phi_v:.6f} -> A/l^2 = {phi_v/2:.6f} -> Delta_Phi = {dphi:.7f}  (I1: {ref}; {note})')
    if name.startswith('a'):
        z_a = (dphi - Delta_CT) / sigma_dphi
        log(f'         z gegen Delta_Phi_CT = {z_a:+.2f}σ (I1: +2,2σ; sigma(Delta_Phi) = gamma_M*sigma(kappa*s) = {sigma_dphi:.3e})')
daten['kontrolle_iii'] = {'z_a': z_a, 'sigma_dphi': sigma_dphi}
daten['kontrollen_ok'] = bool(daten['kontrolle_i'] and daten['umlauf_j1/2'] and daten['umlauf_j1'])

# ---------- Urteil ----------
log('\n=== Urteil ===')
log('  H723a: trägt teilweise — Q=>R exakt, aber nur unter der I1-Guard-Annahme κ = φ (offener Guard, keine bewährte Prämisse);')
log('         R<->Sektorformel ist CT-001-bekannt (keine neue Verknuep fung); C liefert die Dichte 1/2 nur mit zusaetzlicher')
log('         Verteilungsannahme; C, Q, R sind nicht auf eine primitive Eins zurueckfuehrbar (C-/->Q, Q-/->C, R-/->C).')
log('  H723b: Negativbefund — T11 hat keine Stufenleiter (zwei Sektoren), der QAM-Shift ist konservative Reindizierung')
log('         ohne Inhaltsaenderung; keine Stufe phi = 1. CT-001 S5 bestätigt.')
log('  Gesamt: CT-002 bleibt placeholder, jetzt praezise verortet: Q-R-Verknuep fung nur unter Guard κ = φ;')
log('         C unabhaengig (Dichte nur mit Verteilungsannahme); keine primitive Eins. z-Werte nur als Zitate')
log('         (CT-001: 2,3σ; H719: 2,25σ/6,89σ je nach σ) — numerische Naehe zaehlt nicht als Herleitung.')

daten['urteil'] = {'H723a': 'trägt teilweise', 'H723b': 'Negativbefund',
                   'gesamt': 'CT-002 bleibt placeholder; Q-R nur unter Guard κ=φ; C unabhängig; keine primitive Eins'}

with open('notes/research/op1_ct002_einsen_h723/k998_out.txt', 'w', encoding='utf-8', newline='') as f:
    f.write('\n'.join(OUT) + '\n')
with open('notes/research/op1_ct002_einsen_h723/k998_daten.json', 'w', encoding='utf-8') as f:
    json.dump(daten, f, ensure_ascii=False, indent=1)
print('\n[k998 fertig: k998_out.txt, k998_daten.json geschrieben]')
