"""H721 (k996b): Gegenprobe zur Kappelgroessen-Rechnung k996.
Unabhaengige Methoden: findroot statt Bisektion, analytische Ableitungen statt numerischer,
umgekehrte Traversale (Gitter von gross nach klein), analytische Zielwerte wo moeglich.
Vergleich gegen k996_daten.json (vergleich996.json)."""
import json
from mpmath import mp, mpf, pi as mpi, findroot

mp.dps = 50

PHI = mpf('0.0395773407')
GZ = mpf('0.2375329580')
GM = mpf('0.237533')
SIXPHI = 6 * PHI
PHI_E = mpi / 4 - 3 * PHI
SIGMA_PHI = 3 * mpf('7.8e-7')
KAPPA = SIXPHI / GZ
LAMBDA_NATIV2 = 1 - GM / (4 * mpi)
TWO_THIRDS = mpf(2) / 3

def phi(Om, lam):
    return (mpi / 2 - Om) * (2 * mpi - lam * Om / 2) / (4 * mpi - Om)

out = []
def say(s):
    print(s)
    out.append(s)

vergleich = {}

# --- Umgekehrte Traversale: Tabellen-Stuetzpunkte mit findroot (statt Bisektion) ---
say('--- Gegenprobe Kontrolle (i): findroot, Traversale lam = 0 -> 1 (umgekehrt) ---')
ok_i = True
for lam, erw in [(mpf('0.0'), mpf('1.1184')), (mpf('0.25'), mpf('1.0866')), (mpf('0.5'), mpf('1.0563')),
                 (mpf('0.75'), mpf('1.0274')), (mpf('1.0'), mpf('0.9997'))]:
    Om = findroot(lambda o: phi(o, lam) - TWO_THIRDS, GM)
    diff = abs(Om / GM - erw)
    ok = diff <= mpf('1e-4')
    ok_i = ok_i and ok
    say(f'  lam = {mp.nstr(lam, 4)}: Om/gm = {mp.nstr(Om / GM, 8)}, diff = {mp.nstr(diff, 3)} {"OK" if ok else "FEHLER"}')
vergleich['kont_i_findroot_ok'] = bool(ok_i)

# --- Kontrolle (ii) analytisch: phi(Om,1) = pi/4 - Om/2 ist algebraische Identität ---
# (pi/2-Om)(2pi-Om/2) = pi^2 - (9/4)pi*Om + Om^2/2 = (pi/4 - Om/2)(4pi - Om)  -> exakt.
say('--- Gegenprobe Kontrolle (ii): algebraische Identität (Kreuzmultiplizieren) ---')
Om_test = mpf('0.31337')
lhs = (mpi / 2 - Om_test) * (2 * mpi - Om_test / 2)
rhs = (mpi / 4 - Om_test / 2) * (4 * mpi - Om_test)
say(f'  |lhs - rhs| bei Om = 0,31337: {mp.nstr(abs(lhs - rhs), 3)} (erwartet 0 exakt)')
vergleich['kont_ii_algebra_ok'] = bool(abs(lhs - rhs) <= mpf('1e-40'))

# --- H721a analytisch: Om(lam=1) = 2*(pi/4 - Phi_e) = pi/2 - 2*Phi_e = 6*PHI exakt ---
say('--- Gegenprobe H721a: analytische Loesung vs findroot ---')
Om_analytisch = 2 * (mpi / 4 - PHI_E)
Om_findroot = findroot(lambda o: phi(o, 1) - PHI_E, SIXPHI)
say(f'  analytisch Om = {mp.nstr(Om_analytisch, 15)}; findroot Om = {mp.nstr(Om_findroot, 15)}')
say(f'  |analytisch - findroot| = {mp.nstr(abs(Om_analytisch - Om_findroot), 3)}; |analytisch - 6phi| = {mp.nstr(abs(Om_analytisch - SIXPHI), 3)}')
vergleich['h721a_analytisch_eq_findroot'] = bool(abs(Om_analytisch - Om_findroot) <= mpf('1e-40'))
vergleich['h721a_analytisch_eq_6phi'] = bool(abs(Om_analytisch - SIXPHI) <= mpf('1e-40'))
# sigma_Om analytisch: dphi/dOm = -1/2 (exakt, da phi(Om,1) = pi/4 - Om/2)
sig_Om_analytisch = SIGMA_PHI / mpf('0.5')
say(f'  sigma_Om analytisch = 2*sigma_Phi = {mp.nstr(sig_Om_analytisch, 3)} (k996 numerisch: 4.68e-6)')
vergleich['sigma_Om'] = str(sig_Om_analytisch)

# --- H721b: lam(Om=gamma_M) mit findroot in lam (statt analytischer Umstellung) ---
say('--- Gegenprobe H721b: findroot in lam ---')
lam_findroot = findroot(lambda l: phi(GM, l) - PHI_E, mpf('0.99'))
# analytische Ableitung dphi/dlam = (pi/2 - Om)*(-Om/2)/(4pi - Om)
dlam_analytisch = abs((mpi / 2 - GM) * (-GM / 2) / (4 * mpi - GM))
sig_lam_analytisch = SIGMA_PHI / dlam_analytisch
say(f'  lam(findroot) = {mp.nstr(lam_findroot, 12)}; sigma_lam analytisch = {mp.nstr(sig_lam_analytisch, 3)}')
say(f'  z gegen kappa = {mp.nstr(abs(lam_findroot - KAPPA) / sig_lam_analytisch, 4)}; z gegen 1-gm/4pi = {mp.nstr(abs(lam_findroot - LAMBDA_NATIV2) / sig_lam_analytisch, 4)}')
vergleich['h721b_lam_findroot'] = str(lam_findroot)
vergleich['h721b_z_kappa'] = str(abs(lam_findroot - KAPPA) / sig_lam_analytisch)
vergleich['h721b_z_nativ2'] = str(abs(lam_findroot - LAMBDA_NATIV2) / sig_lam_analytisch)
vergleich['h721b_widerlegt'] = bool(abs(lam_findroot - KAPPA) > 3 * sig_lam_analytisch and abs(lam_findroot - LAMBDA_NATIV2) > 3 * sig_lam_analytisch)

# --- H721c: lam(Om=6phi) mit findroot ---
say('--- Gegenprobe H721c: findroot in lam bei Om = 6phi ---')
lam_c_findroot = findroot(lambda l: phi(SIXPHI, l) - PHI_E, mpf('0.99'))
say(f'  lam(findroot) = {mp.nstr(lam_c_findroot, 12)}; |lam - 1| = {mp.nstr(abs(lam_c_findroot - 1), 3)}')
vergleich['h721c_lam_findroot'] = str(lam_c_findroot)
vergleich['h721c_traeg'] = bool(abs(lam_c_findroot - 1) <= 3 * sig_lam_analytisch)

# --- Abgleich mit k996 ---
k996 = json.load(open('k996_daten.json', encoding='utf-8'))
say('--- Abgleich k996 vs k996b ---')
checks = [
    ('Om(lam=1)', k996['h721a']['Om_lam1'], str(Om_findroot)),
    ('lam(Om=gm)', k996['h721b']['lam_Om_gm'], str(lam_findroot)),
    ('lam(Om=6phi)', k996['h721c']['lam_Om_6phi'], str(lam_c_findroot)),
]
alle_ok = True
for name, a, b in checks:
    d = abs(mpf(a) - mpf(b))
    ok = d <= mpf('1e-30')
    alle_ok = alle_ok and ok
    say(f'  {name}: |k996 - k996b| = {mp.nstr(d, 3)} {"OK" if ok else "FEHLER"}')
vergleich['abgleich_k996_ok'] = bool(alle_ok)
vergleich['alle_checks_ok'] = bool(ok_i and vergleich['kont_ii_algebra_ok'] and alle_ok
                                   and vergleich['h721a_analytisch_eq_findroot']
                                   and vergleich['h721a_analytisch_eq_6phi']
                                   and vergleich['h721b_widerlegt'] and vergleich['h721c_traeg'])
say(f'  ALLE CHECKS: {"OK" if vergleich["alle_checks_ok"] else "FEHLER"}')

with open('vergleich996.json', 'w', encoding='utf-8') as f:
    json.dump(vergleich, f, indent=2, ensure_ascii=False)
with open('k996b_out.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
print('--- Dateien k996b_out.txt, vergleich996.json geschrieben')
