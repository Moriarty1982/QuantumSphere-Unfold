"""H721 (k996): Kappelgroesse Omega — Zaehlwert gamma_M oder Kanalwert 6phi?
Entartung phi(Omega, lam) = (pi/2 - Om)(2pi - lam*Om/2)/(4pi - Om) (Bestand area_between.py, 15.11.).
Vorab-Notiz: Vorab_H721_Kappelgroesse.md (Commit efab255d). Kriterien dort, unveraendert.
Ausgabe: k996_out.txt (Kurzzusammenfassung), k996_daten.json (alle Werte).
"""
import json
from mpmath import mp, mpf, pi as mpi, findroot

mp.dps = 50

# --- Konstanten (Vorwissen, Quellen in der Vorab-Notiz) ---
PHI = mpf('0.0395773407')            # gemessener Winkel theta_e (H158d)
GZ = mpf('0.2375329580')             # Zaehlwert gamma_Z (H633)
GM = mpf('0.237533')                 # gamma_M nach CT-001 (Zählregel Materie-Frame, 6 Dezimalen)
SIXPHI = 6 * PHI                     # Kanalwert 6phi = 0,2374640442 (H716)
PHI_E = mpi / 4 - 3 * PHI            # gemessener Fluss = 0,6666661413 (H158d)
SIGMA_DELTA = mpf('7.8e-7')          # H158d
SIGMA_PHI = 3 * SIGMA_DELTA          # sigma des Flusses
KAPPA = SIXPHI / GZ                  # Kanalverhaeltnis = 0,9997098769
LAMBDA_NATIV2 = 1 - GM / (4 * mpi)   # Kernanteil am Gesamtfluss (area_between.py)
TWO_THIRDS = mpf(2) / 3

out = []
def say(s):
    print(s)
    out.append(s)

def phi(Om, lam):
    """Entartungsformel (Bestand area_between.py 15.11., unveraendert)."""
    return (mpi / 2 - Om) * (2 * mpi - lam * Om / 2) / (4 * mpi - Om)

def dphi_dOm(Om, lam):
    h = mpf('1e-20')
    return (phi(Om + h, lam) - phi(Om - h, lam)) / (2 * h)

def dphi_dlam(Om, lam):
    h = mpf('1e-20')
    return (phi(Om, lam + h) - phi(Om, lam - h)) / (2 * h)

def solve_Om(lam, ziel):
    """Omega aus phi(Om, lam) = ziel, Bisektion auf (0.001, 2.0)."""
    lo, hi = mpf('0.001'), mpf('2.0')
    flo = phi(lo, lam) - ziel
    for _ in range(200):
        mid = (lo + hi) / 2
        fm = phi(mid, lam) - ziel
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
    return (lo + hi) / 2

def solve_lam(Om, ziel):
    """lambda aus phi(Om, lam) = ziel (linear in lam, analytisch umgestellt)."""
    # phi = (pi/2 - Om)(2pi - lam*Om/2)/(4pi - Om)  =>  lam = 2*(2pi - ziel*(4pi-Om)/(pi/2-Om))/Om
    return 2 * (2 * mpi - ziel * (4 * mpi - Om) / (mpi / 2 - Om)) / Om

say('=== H721 (k996): Kappelgroesse Omega — Entartung Omega <-> lambda ===')
say(f'  gamma_M (CT-001) = {mp.nstr(GM, 12)}; gamma_Z (H633) = {mp.nstr(GZ, 12)}; |diff| = {mp.nstr(abs(GM - GZ), 3)}')
say(f'  6phi = {mp.nstr(SIXPHI, 12)}; kappa = 6phi/gamma_Z = {mp.nstr(KAPPA, 12)}')
say(f'  Phi_e (H158d) = {mp.nstr(PHI_E, 12)}; sigma_Phi = {mp.nstr(SIGMA_PHI, 3)}')
say(f'  lambda_nativ2 = 1 - gamma_M/(4pi) = {mp.nstr(LAMBDA_NATIV2, 12)}')

# --- Kontrolle (i): fuenf Tabellen-Stuetzpunkte vom 15.11. (phi = 2/3) ---
say('--- Kontrolle (i): Tabellen-Stuetzpunkte 15.11. (phi = 2/3), Schranke 1e-4 (Tabellenrundung 4 Dezimalen) ---')
tabelle = [(mpf('1.0'), mpf('0.9997')), (mpf('0.75'), mpf('1.0274')), (mpf('0.5'), mpf('1.0563')),
           (mpf('0.25'), mpf('1.0866')), (mpf('0.0'), mpf('1.1184'))]
kont_i_ok = True
kont_i = []
for lam, erw in tabelle:
    Om = solve_Om(lam, TWO_THIRDS)
    ratio = Om / GM
    diff = abs(ratio - erw)
    ok = diff <= mpf('1e-4')
    kont_i_ok = kont_i_ok and ok
    kont_i.append({'lam': str(lam), 'Om_over_GM': mp.nstr(ratio, 10), 'tabelle': str(erw), 'diff': mp.nstr(diff, 3), 'ok': bool(ok)})
    say(f'  lam = {mp.nstr(lam, 4)}: Om/gm = {mp.nstr(ratio, 8)} (Tabelle {mp.nstr(erw, 6)}), diff = {mp.nstr(diff, 3)} {"OK" if ok else "FEHLER"}')
say(f'  Kontrolle (i): {"OK" if kont_i_ok else "FEHLER"}')

# --- Kontrolle (ii): phi(Om, 1) gegen pi/4 - Om/2 (H719-Form), Schranke 1e-12 ---
say('--- Kontrolle (ii): phi(Om,1) vs pi/4 - Om/2, Schranke 1e-12 ---')
maxdiff = mpf('0')
for i in range(101):
    Om = mpf(i) / 100 * mpf('1.5') + mpf('0.001')
    d = abs(phi(Om, 1) - (mpi / 4 - Om / 2))
    if d > maxdiff:
        maxdiff = d
kont_ii_ok = maxdiff <= mpf('1e-12')
say(f'  max |phi(Om,1) - (pi/4 - Om/2)| ueber 101 Stuetzstellen = {mp.nstr(maxdiff, 3)} {"OK" if kont_ii_ok else "FEHLER"}')

# --- Kontrolle (iii): phi(Om, 0) gegen phi_B, Schranke 1e-12 ---
say('--- Kontrolle (iii): phi(Om,0) vs phi_B = (pi/2 - Om)*2pi/(4pi - Om), Schranke 1e-12 ---')
maxdiff_b = mpf('0')
for i in range(101):
    Om = mpf(i) / 100 * mpf('1.5') + mpf('0.001')
    d = abs(phi(Om, 0) - (mpi / 2 - Om) * 2 * mpi / (4 * mpi - Om))
    if d > maxdiff_b:
        maxdiff_b = d
kont_iii_ok = maxdiff_b <= mpf('1e-12')
say(f'  max |phi(Om,0) - phi_B| = {mp.nstr(maxdiff_b, 3)} {"OK" if kont_iii_ok else "FEHLER"}')

# --- H721a: Kappe bei vollem Abfluss ---
say('--- H721a: Om(lam=1) aus phi(Om,1) = Phi_e ---')
Om_a = solve_Om(mpf('1'), PHI_E)
dOm = abs(dphi_dOm(Om_a, mpf('1')))
sig_Om = SIGMA_PHI / dOm
z_6phi = abs(Om_a - SIXPHI) / sig_Om
z_gm = abs(Om_a - GM) / sig_Om
z_gz = abs(Om_a - GZ) / sig_Om
h721a_traeg = (abs(Om_a - SIXPHI) <= 3 * sig_Om) and (abs(Om_a - GM) > 3 * sig_Om)
say(f'  Om(lam=1) = {mp.nstr(Om_a, 12)} sr; sigma_Om = {mp.nstr(sig_Om, 3)}')
say(f'  |Om - 6phi| = {mp.nstr(abs(Om_a - SIXPHI), 3)} (z = {mp.nstr(z_6phi, 4)}); |Om - gamma_M| = {mp.nstr(abs(Om_a - GM), 3)} (z = {mp.nstr(z_gm, 4)}); |Om - gamma_Z| z = {mp.nstr(z_gz, 4)}')
say(f'  H721a: {"trägt" if h721a_traeg else "widerlegt"} (Kriterium: |Om-6phi| <= 3 sigma_Om UND |Om-gamma_M| > 3 sigma_Om)')

# --- H721b: Entartung brechen — lam(Om = gamma_M) gegen native Kandidaten ---
say('--- H721b: lam(Om = gamma_M) aus phi(gamma_M, lam) = Phi_e ---')
lam_b = solve_lam(GM, PHI_E)
dlam = abs(dphi_dlam(GM, lam_b))
sig_lam = SIGMA_PHI / dlam
z_kappa = abs(lam_b - KAPPA) / sig_lam
z_nativ2 = abs(lam_b - LAMBDA_NATIV2) / sig_lam
h721b_traeg = (abs(lam_b - KAPPA) <= 3 * sig_lam) or (abs(lam_b - LAMBDA_NATIV2) <= 3 * sig_lam)
say(f'  lam(Om=gamma_M) = {mp.nstr(lam_b, 12)}; sigma_lam = {mp.nstr(sig_lam, 3)}')
say(f'  |lam - kappa| = {mp.nstr(abs(lam_b - KAPPA), 3)} (z = {mp.nstr(z_kappa, 4)}); |lam - (1 - gm/4pi)| = {mp.nstr(abs(lam_b - LAMBDA_NATIV2), 3)} (z = {mp.nstr(z_nativ2, 4)})')
say(f'  H721b: {"trägt" if h721b_traeg else "widerlegt"} (Kriterium: eines der nativen lam innerhalb 3 sigma_lam)')

# --- H721c: Gegenrichtung — lam(Om = 6phi) ---
say('--- H721c: lam(Om = 6phi) aus phi(6phi, lam) = Phi_e ---')
lam_c = solve_lam(SIXPHI, PHI_E)
dlam_c = abs(dphi_dlam(SIXPHI, lam_c))
sig_lam_c = SIGMA_PHI / dlam_c
z_eins = abs(lam_c - 1) / sig_lam_c
h721c_traeg = abs(lam_c - 1) <= 3 * sig_lam_c
say(f'  lam(Om=6phi) = {mp.nstr(lam_c, 12)}; sigma_lam = {mp.nstr(sig_lam_c, 3)}; |lam - 1| = {mp.nstr(abs(lam_c - 1), 3)} (z = {mp.nstr(z_eins, 4)})')
say(f'  H721c: {"trägt" if h721c_traeg else "widerlegt"} (Kriterium: lam = 1 innerhalb 3 sigma_lam)')

# --- Bericht: Omega_ext-Vergleich (CT-001, nur Bericht, kein Kriterium) ---
OM_EXT = mpf('0.237448')
say('--- Bericht (kein Kriterium): Omega_ext = 2*Delta_Phi = 0,237448 sr (CT-001) gegen die Kandidaten ---')
say(f'  |Omega_ext - 6phi| = {mp.nstr(abs(OM_EXT - SIXPHI), 3)}; |Omega_ext - gamma_M| = {mp.nstr(abs(OM_EXT - GM), 3)}; |Omega_ext - gamma_Z| = {mp.nstr(abs(OM_EXT - GZ), 3)}')

# --- Urteil ---
say('=== Urteil ===')
say(f'  H721a: {"trägt" if h721a_traeg else "widerlegt"}; H721b: {"trägt" if h721b_traeg else "widerlegt"}; H721c: {"trägt" if h721c_traeg else "widerlegt"}')
if h721a_traeg and h721b_traeg:
    urteil = 'Entartung in zwei unabhängige Bedingungen zerlegbar (Omega = gamma_M plus natives lambda)'
elif h721a_traeg and h721c_traeg and not h721b_traeg:
    urteil = 'Entartung ungebrochen: Daten wählen nicht zwischen Om = gamma_M (mit lam < 1) und Om = 6phi (mit lam = 1); Kappelgroesse bleibt Setzung (Sonden-Befund)'
else:
    urteil = 'gemischter Befund, siehe Einzelurteile'
say(f'  Gesamt: {urteil}')
say(f'  Kontrollen: (i) {"OK" if kont_i_ok else "FEHLER"}, (ii) {"OK" if kont_ii_ok else "FEHLER"}, (iii) {"OK" if kont_iii_ok else "FEHLER"}')

daten = {
    'konstanten': {'PHI': str(PHI), 'GZ': str(GZ), 'GM': str(GM), 'SIXPHI': str(SIXPHI),
                   'PHI_E': str(PHI_E), 'SIGMA_PHI': str(SIGMA_PHI), 'KAPPA': str(KAPPA),
                   'LAMBDA_NATIV2': str(LAMBDA_NATIV2)},
    'kontrollen': {'tabelle': kont_i, 'kont_i_ok': bool(kont_i_ok),
                   'maxdiff_form_a': str(maxdiff), 'kont_ii_ok': bool(kont_ii_ok),
                   'maxdiff_form_b': str(maxdiff_b), 'kont_iii_ok': bool(kont_iii_ok)},
    'h721a': {'Om_lam1': str(Om_a), 'sigma_Om': str(sig_Om), 'z_6phi': str(z_6phi),
              'z_gm': str(z_gm), 'z_gz': str(z_gz), 'traeg': bool(h721a_traeg)},
    'h721b': {'lam_Om_gm': str(lam_b), 'sigma_lam': str(sig_lam), 'z_kappa': str(z_kappa),
              'z_nativ2': str(z_nativ2), 'traeg': bool(h721b_traeg)},
    'h721c': {'lam_Om_6phi': str(lam_c), 'sigma_lam': str(sig_lam_c), 'z_eins': str(z_eins),
              'traeg': bool(h721c_traeg)},
    'urteil': urteil,
}
with open('k996_daten.json', 'w', encoding='utf-8') as f:
    json.dump(daten, f, indent=2, ensure_ascii=False)
with open('k996_out.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
print('--- Dateien k996_out.txt, k996_daten.json geschrieben')
