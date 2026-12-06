"""k726 (H495): Abstand der Lepton-Phase zu 2/9. K0-K3 gemaess Vorab_H495.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k726_abstand_zwei_neuntel_h495.py > k726_out.txt
K0/K1 (C1-C3): mpmath, 40 Stellen. K2/K3 (C4, C5): numpy/scipy mit den Definitionen des Bestands (k658-Definitionen, k525_modell.py), geladen wie in k659 (relative Pfade).
Konventionen: Brannen-Form sqrt(m_j) = A (1 + sqrt2 rho cos(delta + 2 pi j/3)); in k359 steht rr = rho/sqrt2 (lam = 1 + 2 rr cos(...)).
"""
import contextlib, io, math, os, sys
import numpy as np
from mpmath import mp, mpf, sqrt, cos, pi, findroot, log, quad, zeta, nstr
from scipy.optimize import least_squares, brentq

mp.dps = 40
# ------------------------------------------------------------------------------------------------ Daten (wie k359)
ME, MMU, MTAU, DTAU = mpf('0.51099895000'), mpf('105.6583755'), mpf('1776.93'), mpf('0.09')
RATIO, DRATIO = mpf('206.7682827'), mpf('0.0000046')      # m_mu/m_e (CODATA 2022), Unsicherheit wie k359
A0 = 1 / mpf('137.035999177')
MZ = mpf('91188.0')                                          # MeV (k525: 91.1880 GeV)
R2 = sqrt(mpf(2)); D29 = mpf(2) / 9
s = lambda x, n=10: nstr(x, n)


def lam(rho, d):
    """Wurzeln (e, mu, tau) der Brannen-Form 1 + sqrt2 rho cos(d + 2 pi k/3), k = 1, 2, 0 (wie k359 mit rr = rho/sqrt2)."""
    return [1 + R2 * rho * cos(d + 2 * pi * k / 3) for k in (1, 2, 0)]


def ratio_pred(rho, d):
    l = lam(rho, d); return (l[1] / l[0]) ** 2


def mtau_pred(rho, d, mmu):
    l = lam(rho, d); return mmu * (l[2] / l[1]) ** 2


def delta_star(ratio):
    return findroot(lambda d: ratio_pred(1, d) - ratio, (mpf('0.2'), mpf('0.25')), solver='illinois', tol=mpf(10)**-35, maxsteps=200)


def rho_at(ratio, d=D29):
    return findroot(lambda r: ratio_pred(r, d) - ratio, (mpf('0.9'), mpf('1.1')), solver='illinois', tol=mpf(10)**-35, maxsteps=200)


def Kof(rho): return (1 + rho ** 2) / 3          # K = (1 + rho^2)/3 in der Konvention sqrt(m) ~ 1 + sqrt2 rho cos


def fit3(me, mm, mt):
    sq = [sqrt(me), sqrt(mm), sqrt(mt)]
    f = lambda r, d: (lam(r, d)[0] / lam(r, d)[1] - sq[0] / sq[1], lam(r, d)[2] / lam(r, d)[1] - sq[2] / sq[1])
    return findroot(f, (mpf(1), mpf('0.2222')))


def Kmass(m1, m2, m3): return (m1 + m2 + m3) / (sqrt(m1) + sqrt(m2) + sqrt(m3)) ** 2


print("=" * 118); print("H495 (k726)  Abstand der Lepton-Phase zu 2/9, K0-K3 gemaess Vorab_H495.md (ohne Urteil)"); print("=" * 118)
# ================================================================================================ K0
print("\nK0  Kontrolle (mpmath, 40 Stellen)")
print(f"  m_mu/m_e aus den Polmassen ME, MMU = {s(MMU/ME,12)};  CODATA-Verhaeltnis RATIO = {s(RATIO,12)} +- {s(DRATIO,3)} (Differenz {s(MMU/ME-RATIO,3)}, {s((MMU/ME-RATIO)/DRATIO,3)} sigma)")
ds = delta_star(RATIO)
dd = abs(delta_star(RATIO + DRATIO) - ds)
print(f"  (i)  rho = 1: delta* = {s(ds,13)} +- {s(dd,2)}; delta* - 2/9 = {s(ds-D29,4)} ({s((ds-D29)/dd,4)} sigma);  Soll 0.2222220471")
rb = ratio_pred(1, D29)
print(f"  (iii) rho = 1, delta = 2/9: m_mu/m_e = {s(rb,12)} (Soll 206.770316); Abstand {s((rb-RATIO)/DRATIO,5)} sigma (Soll 442); relativ {s((rb-RATIO)/RATIO,4)}")
DSOLL = (rb - RATIO) / RATIO
print(f"  Delta_soll = relative Aenderung von m_mu/m_e, die rho = 1 und delta = 2/9 zugleich liefert: {s(DSOLL,6)}")
l = lam(1, D29); mt_pred = MMU * (l[2] / l[1]) ** 2
print(f"  m_tau/m_mu bei (rho, delta) = (1, 2/9): {s(l[2]**2/l[1]**2,12)}; gemessen MTAU/MMU = {s(MTAU/MMU,12)} +- {s(DTAU/MMU,3)};  Abweichung relativ {s((l[2]**2/l[1]**2)/(MTAU/MMU)-1,4)}; "
      f"m_tau = {s(mt_pred,10)} MeV ({s((mt_pred-MTAU)/DTAU,4)} sigma)")
print("  m_tau bei festem m_e, m_mu (Messung), drei Lesarten:")
rr1 = delta_star(MMU / ME); lm = lam(1, rr1); m1 = MMU * (lm[2] / lm[1]) ** 2
rr2 = rho_at(MMU / ME); lm = lam(rr2, D29); m2 = MMU * (lm[2] / lm[1]) ** 2
print(f"    K = 2/3 (delta* aus MMU/ME = {s(rr1,12)}):                   m_tau = {s(m1,10)} MeV, {s((m1-MTAU)/DTAU,4)} sigma")
print(f"    delta = 2/9 (rho = {s(rr2,13)}, K - 2/3 = {s(Kof(rr2)-mpf(2)/3,4)}):  m_tau = {s(m2,10)} MeV, {s((m2-MTAU)/DTAU,4)} sigma")
print(f"    beide (1, 2/9), Skala aus m_mu:                              m_tau = {s(mt_pred,10)} MeV, {s((mt_pred-MTAU)/DTAU,4)} sigma  (aber m_mu/m_e dann {s(rb,10)})")
print("  Freier Fit der Brannen-Form (ohne P) an drei Massen, m_tau = 1776.93 +- 0.09:")
FIT0 = {}
for nm, mt in (("m_tau-0.09", MTAU - DTAU), ("m_tau", MTAU), ("m_tau+0.09", MTAU + DTAU)):
    r, d = fit3(ME, MMU, mt); FIT0[nm] = (r, d)
    print(f"    {nm:11s}: rho = {s(r,12)} (rho-1 = {s(r-1,4)}), K - 2/3 = {s(Kof(r)-mpf(2)/3,4)}, delta = {s(d,12)} (delta - 2/9 = {s(d-D29,4)})")
RHO0, DEL0 = FIT0["m_tau"]
print(f"  => rho0 = {s(RHO0,10)} +- {s(abs(FIT0['m_tau-0.09'][0]-FIT0['m_tau+0.09'][0])/2,3)},  delta0 = {s(DEL0,10)} +- {s(abs(FIT0['m_tau-0.09'][1]-FIT0['m_tau+0.09'][1])/2,3)} (aus m_tau-Unsicherheit)")

# ================================================================================================ K1  C1-C3
print("\n" + "=" * 118 + "\nK1  C1 (m(m) eine Schleife), C2 (zwei Schleifen), C3 (gemeinsame Skala)\n" + "=" * 118)
POLE = {"e": ME, "mu": MMU, "tau": MTAU}
BQ = 2 / (3 * pi)                                              # 1/alpha(mu) = 1/alpha0 - BQ * sum_f ln(mu/m_f)


def inv_alpha(mu, flav=("e", "mu", "tau")):
    return 1 / A0 - BQ * sum(log(mu / POLE[f]) for f in flav if mu > POLE[f])


def alpha_ms(mu): return 1 / inv_alpha(mu)


def dalpha_eff(Q, m):          # exakte Ein-Schleifen-Vakuumpolarisation (raumartig), Beitrag eines Leptons
    return (2 * A0 / pi) * quad(lambda x: x * (1 - x) * log(1 + Q * Q * x * (1 - x) / (m * m)), [0, 1])


# hadronisch (grob): raumartiges Delta alpha_had(-Q^2) aus Gerardin/Meyer-artiger Gitter-Tabelle (arXiv:1910.09525, Tab. 3; 3 Flavours, nur zusammenhaengend, vorlaeufig)
DAH_TAB = {0.1: 0.000841, 0.4: 0.002310, 1.0: 0.003718, 2.0: 0.004876, 3.0: 0.005558, 4.0: 0.006041, 5.0: 0.006415}
def dalpha_had(m_MeV):
    q2 = (m_MeV / 1000.0) ** 2
    ks = sorted(DAH_TAB)
    if q2 <= ks[0]: return DAH_TAB[ks[0]] * q2 / ks[0]       # LINEARE EXTRAPOLATION (Untergrenze), eigene Naeherung, nicht aus der Quelle
    for a, b in zip(ks[:-1], ks[1:]):
        if a <= q2 <= b: return DAH_TAB[a] + (DAH_TAB[b] - DAH_TAB[a]) * (q2 - a) / (b - a)


# --- Zwei-Schleifen-Beziehung (hep-ph/9803493, Farbzerlegung; QED: C_F = 1, C_A = 0, T = 1), M = m (1 + c1 a + c2 a^2), a = alpha/(4 pi), L = ln(mu^2/M^2)
z2, z3 = zeta(2), zeta(3)
I31 = mpf(3) / 2 * z3 - 6 * z2 * log(2)
def c1_qed(L): return 4 + 3 * L
def c2_qed(L, nl):
    return (mpf(121) / 8 + 30 * z2 + 8 * I31 + mpf(27) / 2 * L + mpf(9) / 2 * L ** 2) + (-12 + 24 * z2) \
        - nl * (mpf(71) / 6 + 8 * z2 + mpf(26) / 3 * L + 2 * L ** 2)
def c2_qcd(L, nl, CF=mpf(4) / 3, CA=3, T=mpf(1) / 2):
    return CF ** 2 * (mpf(121) / 8 + 30 * z2 + 8 * I31 + mpf(27) / 2 * L + mpf(9) / 2 * L ** 2) \
        + CF * CA * (mpf(1111) / 24 - 8 * z2 - 4 * I31 + mpf(185) / 6 * L + mpf(11) / 2 * L ** 2) \
        - CF * T * nl * (mpf(71) / 6 + 8 * z2 + mpf(26) / 3 * L + 2 * L ** 2) + CF * T * (-12 + 24 * z2)
print("C2-Vorpruefung der Formel (Quelle arXiv:hep-ph/9803493 laut WebFetch-Zusammenfassung, NICHT im Original gegengelesen): QCD-Gegenprobe gegen die bekannte Zahl")
print("  M/m(m) = 1 + (4/3) a_s/pi + (a_s/pi)^2 (13.4434 - 1.0414 n_l) [Gray-Broadhurst-Grafe-Schilcher; Zahlen aus dem Gedaechtnis des Rechners, nicht aus einer abgerufenen Quelle]")
print("  (Erster Lauf: Zerlegung mit n_l = Zahl LEICHTER Flavours ergab K um genau 1.0414 zu gross, also c2 mit n = n_leicht + 1 (n = alle Flavours inkl. des schweren): hier beide Lesarten)")
for nl in (0, 3, 5):
    K_ = c2_qcd(0, nl) / 16 - mpf(3) / 2 * (mpf(4) / 3) ** 2          # L = ln(m^2/M^2) = -2 C_F a_s/pi gibt Zusatz  3 L C_F a/(4pi) -> -3/2 C_F^2 in (a_s/pi)^2
    K2_ = c2_qcd(0, nl + 1) / 16 - mpf(3) / 2 * (mpf(4) / 3) ** 2
    print(f"   n_leicht = {nl}: Zerlegung mit n = n_leicht: K = {s(K_,8)};  mit n = n_leicht + 1: K = {s(K2_,8)};  13.4434 - 1.0414 n_leicht = {s(mpf('13.4434')-mpf('1.0414')*nl,8)}")
print(f"  QED-Grenzwert: c1 = 4 + 3L, c2(L=0, n=0) = {s(c2_qed(0,0),8)} (WebFetch-Zusammenfassung: 51.647), n-Koeffizient bei L = 0: -(71/6 + 8 zeta2) = {s(-(mpf(71)/6+8*z2),8)}")


def mbar_of(Mf, flav_name, nl, loops, scheme="ms", had=False):
    """m(m) aus der Polmasse (Fixpunkt, mu = m).  loops = 1: M/m = 1 + alpha/pi ;  loops = 2: M/m = 1 + c1 a + c2 a^2 (a = alpha/4pi) mit L = ln(m^2/M^2).
    alpha: 'ms' = MS-bar-Ein-Schleifen-Lauf mit Schwellen bei den Polmassen; 'eff' = raumartige Vakuumpolarisation bei Q = m (exakte Ein-Schleifen-Funktion)."""
    m = Mf
    for _ in range(60):
        flav = ("e", "mu", "tau")
        if scheme == "ms": al = alpha_ms(m)
        else: al = 1 / (1 / A0 - 0) / (1 - sum(dalpha_eff(m, POLE[f]) for f in flav))
        if had: al = al / (1 - dalpha_had(float(m)))
        if loops == 1: m_new = Mf * (1 - al / pi)       # wie im Auftrag: m(m) = M (1 - alpha/pi)
        else:
            L = log(m * m / (Mf * Mf)); a4 = al / (4 * pi)
            m_new = Mf / (1 + c1_qed(L) * a4 + c2_qed(L, nl) * a4 ** 2)
        if abs(m_new - m) < mpf(10) ** -35 * Mf: m = m_new; break
        m = m_new
    return m, al


def report(label, ms_, status):
    me_, mm_, mt_ = ms_
    r_new = mm_ / me_; Dme = r_new / (MMU / ME) - 1; Dtm = (mt_ / mm_) / (MTAU / MMU) - 1
    ds_ = delta_star(r_new); rho_d = rho_at(r_new)
    # voller Fit mit den drei neuen Massen
    rf, df = fit3(me_, mm_, mt_)
    # Rest: Vorhersage (1, 2/9) gegen neues Verhaeltnis
    rest = ratio_pred(1, D29) / r_new - 1
    sig_t = DTAU * mt_ / MTAU
    l = lam(1, D29); mtp = mm_ * (l[2] / l[1]) ** 2
    print(f"  {label:36s} | rel. Aend. m_mu/m_e = {s(Dme,5):>12s} | Verh. zu Delta_soll = {s(Dme/DSOLL,4):>9s} | m_tau/m_mu: {s(Dtm,5):>12s} | delta*-2/9 = {s(ds_-D29,5):>12s} | K(delta=2/9)-2/3 = {s(Kof(rho_d)-mpf(2)/3,5):>12s} | Rest (1,2/9)-Vorh. gg. neues Verh. = {s(rest,5):>12s} | {status}")
    print(f"      3-Massen-Fit: rho-1 = {s(rf-1,5)}, K-2/3 = {s(Kof(rf)-mpf(2)/3,5)}, delta-2/9 = {s(df-D29,5)};  m_tau(1,2/9; Skala m_mu) = {s(mtp,9)} MeV gegen m_tau' = {s(mt_,9)} ({s((mtp-mt_)/sig_t,3)} sigma mit sigma' = {s(sig_t,3)})")
    return Dme


print("\nPolmassen als Referenz (Delta = 0):"); report("Polmassen", (ME, MMU, MTAU), "Referenz")
print("\nC1  m_i(m_i) = M_i (1 - alpha(m_i)/pi);  Kopplung MS-bar-Lauf mit Leptonschleifen (e ab m_e, mu ab m_mu, tau ab m_tau; Schwellen = Polmassen), Hadronen weggelassen")
res = {}
for lab, sch, had in (("C1a  alpha_MS, nur Leptonen", "ms", False), ("C1b  alpha_eff(Q=m), nur Leptonen", "eff", False), ("C1h  alpha_MS + grobes Delta alpha_had", "ms", True)):
    mm_ = {}
    for f in ("e", "mu", "tau"):
        mm_[f], al = mbar_of(POLE[f], f, 0, 1, sch, had)
        print(f"     {lab[:4]} alpha({f}) = 1/{s(1/al,10)}, m_{f}(m_{f}) = {s(mm_[f],12)} MeV")
    res[lab] = report(lab, (mm_["e"], mm_["mu"], mm_["tau"]), "C1: Leptonschleifen" + (" + grobe Hadronen (Gitter, vorlaeufig; bei m_mu lineare Extrapolation = Untergrenze, bei m_e vernachlaessigt)" if had else "; Hadronen fehlen (Grenze)"))
print(f"  alpha_had-Eingaben (C1h): Delta alpha_had(m_mu) ~ {s(dalpha_had(float(MMU)),4)} (linear extrapoliert, eigene Naeherung), Delta alpha_had(m_tau) ~ {s(dalpha_had(float(MTAU)),4)} (Interpolation Q^2 = 3 und 4 GeV^2 aus Tab. 3)")
print("\nC2  Zwei-Schleifen-Term (QED, n = Zahl aller Leptonen bis einschliesslich des betrachteten: e 1, mu 2, tau 3 (siehe QCD-Gegenprobe); schwerere Leptonen und Hadronen entkoppelt/vernachlaessigt; Massenkorrekturen der leichten Linie O(m_l/M) ~ 1% des n_l-Terms vernachlaessigt).")
NL = {"e": 1, "mu": 2, "tau": 3}   # n = Zahl aller aktiven Leptonen inkl. des betrachteten (QCD-Gegenprobe oben)
for lab, sch in (("C2a  alpha_MS, 2 Schleifen", "ms"),):
    mm_ = {}
    for f in ("e", "mu", "tau"):
        mm_[f], al = mbar_of(POLE[f], f, NL[f], 2, sch)
        Lf = log(mm_[f] ** 2 / POLE[f] ** 2)
        print(f"     {lab[:4]} {f}: m(m) = {s(mm_[f],12)}; 1-Schleifen-Anteil alpha/pi = {s(al/pi,6)}, 2-Schleifen-Koeff. c2/16 (L = {s(Lf,4)}, n = {NL[f]}) = {s(c2_qed(Lf, NL[f])/16,6)} in (alpha/pi)^2")
    res[lab] = report(lab, (mm_["e"], mm_["mu"], mm_["tau"]), "C2: Formel aus Quelle (WebFetch-Auszug) + QCD-Gegenpruefung, siehe oben")
# Zerlegung der Aenderung in Anteile (nur mu/e)
am, ae = alpha_ms(MMU), alpha_ms(ME)
print(f"  Zerlegung bei O(alpha^2), m_mu/m_e: Lauf-Anteil -(alpha(m_mu)-alpha0)/pi = {s(-(am-ae)/pi,5)}; n_l-Anteil der Zwei-Schleifen-Beziehung ~ +(alpha/pi)^2 (71/6+8 zeta2)/16 = {s((A0/pi)**2*(mpf(71)/6+8*z2)/16,5)}")

print("\nC3  gemeinsame Skala: m_i(mu) = m_i(m_i) exp(-(3/(2 pi)) int_{ln m_i}^{ln mu} alpha dln mu'), gamma_m = 3 alpha/(2 pi), alpha mit Lepton-Lauf (analytisch, Schwellen bei Polmassen), Hadronen weggelassen")
LM = {f: log(POLE[f]) for f in POLE}
def int_alpha(t1, t2):
    """int_{t1}^{t2} alpha(t) dt, 1/alpha(t) = 1/A0 - BQ sum_f max(0, t - ln m_f): stueckweise linear -> logarithmisch."""
    sgn = 1
    if t2 < t1: t1, t2, sgn = t2, t1, -1
    br = sorted(set([t1, t2] + [v for v in LM.values() if t1 < v < t2]))
    tot = mpf(0)
    for a, b in zip(br[:-1], br[1:]):
        mid = (a + b) / 2; n = sum(1 for v in LM.values() if v < mid)
        ga = 1 / A0 - BQ * sum(max(0, a - v) for v in LM.values()); gb = 1 / A0 - BQ * sum(max(0, b - v) for v in LM.values())
        tot += (b - a) / ga if n == 0 else log(gb / ga) / (-BQ * n)
    return sgn * tot
def run_mass(m0, fm, mu, mode):
    """m(mu) aus m(fm) (fm = Lepton-eigene Skala)."""
    t0, t1 = log(fm), log(mu)
    if mode == "RG":   return m0 * mp.exp(-3 / (2 * pi) * int_alpha(t0, t1))
    if mode == "fix0": return m0 * (1 - 3 * A0 / (2 * pi) * (t1 - t0))               # eine Ordnung, alpha = alpha0 fest
    if mode == "fixmu": return m0 * (1 - 3 * alpha_ms(mu) / (2 * pi) * (t1 - t0))    # eine Ordnung, alpha(mu) (wie in der Literatur-Formel)
C3 = {}
base_c1 = {f: mbar_of(POLE[f], f, 0, 1, "ms")[0] for f in POLE}
base_c2 = {f: mbar_of(POLE[f], f, NL[f], 2, "ms")[0] for f in POLE}
for bname, base in (("Start: Polmassen (m(M) = M)", dict(POLE)), ("Start: C1 m_i(m_i)", base_c1), ("Start: C2 m_i(m_i)", base_c2)):
    for mode in ("RG", "fix0", "fixmu"):
        for mu_name, mu in (("m_e", ME), ("m_mu", MMU), ("m_tau", MTAU), ("M_Z", MZ)):
            ms_ = tuple(run_mass(base[f], POLE[f], mu, mode) for f in ("e", "mu", "tau"))
            report(f"C3 {bname[7:20]:13s} {mode:5s} mu = {mu_name}", ms_, f"C3, {bname}")
print("  Anmerkung: bei Lauf mit demselben gamma_m(alpha) fuer alle Leptonen ist jedes Massenverhaeltnis von mu unabhaengig (RG-Modus; die Zeilen zu verschiedenen mu sind gleich bis auf Rundung). Nur die 'fix'-Modi haengen von mu ab.")

print("\nC3-Literatur: Xing, Zhang, Zhou, arXiv:0712.1419 (Tab. III/IV laut WebFetch-Auszug, im Original nicht gegengelesen), laufende Massen bei M_Z (Lauf: SM, QED + QCD + EW, eine Schleife in Gl. 19 fuer Leptonen):")
XZ = {"M_Z": (mpf('0.486570161'), mpf('102.7181359'), mpf('1746.24')), "1 TeV": (mpf('0.495901601'), mpf('104.6880645'), mpf('1779.74')),
      "m_t(m_t)": (mpf('0.485289396'), mpf('102.4673155'), mpf('1742.15'))}
for nm, ms_ in XZ.items():
    r_new = ms_[1] / ms_[0]; rf, df = fit3(*ms_); ds_ = delta_star(r_new)
    print(f"  {nm:9s}: m_mu/m_e = {s(r_new,10)} (rel. Aend. {s(r_new/(MMU/ME)-1,5)}), delta* - 2/9 = {s(ds_-D29,5)}, K = {s(Kmass(*ms_),10)} (K - 2/3 = {s(Kmass(*ms_)-mpf(2)/3,5)}); Fit: rho-1 = {s(rf-1,5)}, delta-2/9 = {s(df-D29,5)}")
print("  H154 (Vorab): Laufen an gemeinsame Skala aendert K um 1,2e-3.")

# ================================================================================================ K2 / K3
print("\n" + "=" * 118 + "\nK2/K3  Volles Modell C(rho, delta_e) + P (Definitionen wie k659: k658-Kopf, k525_modell.py)\n" + "=" * 118)
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
p658 = os.path.join(base, "zweig_b2_masse_h428", "k658_zweig_masse_h428.py")
s658 = open(p658).read(); s658 = s658[:s658.index('print("=" * 110); print("H428')]
ns = {"__name__": "k658defs", "__file__": p658}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(s658, "k658_defs", "exec"), ns)
km = ns["km"]; Pmat = ns["Pmat"]; MASSES = ns["MASSES"]; X = ns["X"]
deg = np.degrees; rad = np.radians
print(f"  P: kap = lam * 6 sqrt(2/3) sin(phi/2), lam = {km.P0['lam']:.6f}, phi = x = {X:.10f}, Lage a = -a0 + (-1) x/2 mit a0 = {km.P0['a0']}; s = +-1 (Bit SA); START_D = {deg(km.START_D):.6f} Grad")
print(f"  MASSES = {MASSES}")
ME_, MMU_, MTAU_ = [float(x) for x in MASSES]
sq = np.sqrt(np.array(MASSES)); TGT = sq / sq[2]
D29f = 2.0 / 9.0
CLASSES = {"2/9": 0.0, "2/9+120": 2 * math.pi / 3, "2/9+240": 4 * math.pi / 3}
Cmat = km.Cmat
PZ = np.zeros((3, 3), complex)


def evs(rho, d, P): return np.sort(abs(np.linalg.eigvalsh(Cmat(rho, d) + P)))


def pred(rho, d, P):
    ev = evs(rho, d, P); r = (ev[1] / ev[0]) ** 2; mt = MMU_ * (ev[2] / ev[1]) ** 2
    return r, mt


def sig_line(rho, d, P):
    r, mt = pred(rho, d, P)
    return (f"m_mu/m_e = {r:.7f} ({(r - float(RATIO)) / float(DRATIO):+.1f} sigma, rel. {(r / float(RATIO) - 1):+.3e}); m_tau = {mt:.5f} MeV "
            f"({(mt - MTAU_) / 0.09:+.2f} sigma, rel. {(mt / MTAU_ - 1):+.3e}); m_tau/m_mu = {mt / MMU_:.6f} (gem. {MTAU_ / MMU_:.6f}, rel. {(mt / MMU_) / (MTAU_ / MMU_) - 1:+.3e})")


def fit_both(P, rho0, d0, mt=MTAU_):
    t = np.sqrt(np.array([ME_, MMU_, mt])); t = t / t[2]
    f = lambda q: np.sort(abs(np.linalg.eigvalsh(Cmat(q[0], q[1]) + P)))
    res = lambda q: (f(q)[:2] / f(q)[2] - t[:2]) / t[:2]
    r = least_squares(res, [rho0, d0], xtol=1e-15, ftol=1e-15, gtol=1e-15)
    if np.max(abs(r.fun)) > 1e-11: return None
    return r.x


def fit_delta(P, rho, d0):      # rho fest, delta frei, m_mu/m_e
    t = math.sqrt(ME_ / MMU_)
    g = lambda d: (lambda ev: ev[0] / ev[1] - t)(evs(rho, d, P)) / t
    lo = d0 - 0.05; hi = d0 + 0.05
    xs = np.linspace(lo, hi, 2001); vs = [g(x) for x in xs]
    for a_, b_, va, vb in zip(xs[:-1], xs[1:], vs[:-1], vs[1:]):
        if va * vb < 0: return brentq(g, a_, b_, xtol=1e-16, rtol=1e-15)
    return None


def fit_rho(P, d, rho0=1.0):    # delta fest, rho frei
    t = math.sqrt(ME_ / MMU_)
    g = lambda r: (lambda ev: ev[0] / ev[1] - t)(evs(r, d, P)) / t
    xs = np.linspace(rho0 - 0.05, rho0 + 0.05, 2001); vs = [g(x) for x in xs]
    for a_, b_, va, vb in zip(xs[:-1], xs[1:], vs[:-1], vs[1:]):
        if va * vb < 0: return brentq(g, a_, b_, xtol=1e-16, rtol=1e-15)
    return None


print("\nK2 / C4  vier Varianten (a)-(d); mit P (s = +1 und s = -1) und ohne P. Klassen delta = 2/9 + {0, 120, 240} Grad; zur Kontrolle auch delta -> -delta.")
for s_ in (+1, -1):
    P, a = Pmat(s_)
    print(f"\n  ---- mit P, s = {s_:+d} (|P|_max = {np.abs(P).max():.6f}) ----")
    for cn, off in CLASSES.items():
        for sgn in (+1, -1):
            dt = sgn * D29f + off if sgn == 1 else -(D29f + off)
            lab = f"delta_t = {'+' if sgn > 0 else '-'}({cn}) = {deg(dt) % 360:9.4f} Grad"
            print(f"  [{lab}]")
            print(f"    (a) rho = 1, delta_t fest: {sig_line(1.0, dt, P)}")
            db = fit_delta(P, 1.0, dt)
            if db is not None:
                r_, mt_ = pred(1.0, db, P)
                print(f"    (b) rho = 1, delta frei (an m_mu/m_e): delta = {deg(db) % 360:.6f} Grad, delta - delta_t = {db - dt:+.4e} rad; m_tau = {mt_:.5f} MeV ({(mt_ - MTAU_) / 0.09:+.2f} sigma)")
            else: print("    (b) keine Loesung im Fenster +-0.05 rad")
            rc = fit_rho(P, dt)
            if rc is not None:
                r_, mt_ = pred(rc, dt, P)
                print(f"    (c) delta_t fest, rho frei (an m_mu/m_e): rho = {rc:.8f} (rho - 1 = {rc - 1:+.4e}); m_tau = {mt_:.5f} MeV ({(mt_ - MTAU_) / 0.09:+.2f} sigma)")
            else: print("    (c) keine Loesung im Fenster")
            fd = fit_both(P, 1.0, dt)
            if fd is not None:
                dd_ = (fd[1] - dt + math.pi) % (2 * math.pi) - math.pi
                print(f"    (d) beide frei (Fit an drei Massen): rho = {fd[0]:.8f} (rho - 1 = {fd[0] - 1:+.4e}), delta = {deg(fd[1]) % 360:.6f} Grad, delta - delta_t = {dd_:+.4e} rad  (= {deg(dd_):+.5f} Grad)")
            else: print("    (d) Fit scheitert")
            if sgn == -1 and cn != "2/9": pass
print("\n  ---- ohne P (C allein; Spektrum in delta periodisch 2 pi/3, also nur eine Klasse; delta -> -delta gleich) ----")
for nm, dt in (("delta_t = 2/9", D29f),):
    print(f"  (a) rho = 1, delta = 2/9: {sig_line(1.0, dt, PZ)}")
    db = fit_delta(PZ, 1.0, dt); r_, mt_ = pred(1.0, db, PZ)
    print(f"  (b) rho = 1, delta frei: delta = {db:.12f} (delta - 2/9 = {db - dt:+.4e}); m_tau = {mt_:.5f} MeV ({(mt_ - MTAU_) / 0.09:+.2f} sigma)")
    rc = fit_rho(PZ, dt); r_, mt_ = pred(rc, dt, PZ)
    print(f"  (c) delta = 2/9, rho frei: rho = {rc:.12f} (rho - 1 = {rc - 1:+.4e}, K - 2/3 = {(1 + rc ** 2) / 3 - 2 / 3:+.4e}); m_tau = {mt_:.5f} MeV ({(mt_ - MTAU_) / 0.09:+.2f} sigma)")
    fd = fit_both(PZ, 1.0, dt)
    print(f"  (d) beide frei: rho = {fd[0]:.12f} (rho - 1 = {fd[0] - 1:+.4e}), delta = {fd[1]:.12f} (delta - 2/9 = {fd[1] - dt:+.4e} rad)   [mpmath-Kontrolle K0: rho0 = {float(RHO0):.12f}, delta0 = {float(DEL0):.12f}]")

# ---------------------------------------------------------------------------------------------- K3
print("\n" + "=" * 118 + "\nK3 / C5  Stoerung t P: Fit (rho(t), delta(t)) an gemessene Verhaeltnisse, Kurve je Klasse (Fortsetzung von t = 0)\n" + "=" * 118)
TS = [0.0, 1e-6, 1e-5, 1e-4, 3e-4, 1e-3, 2e-3, 3e-3, 5e-3, 1e-2, 3e-2, 0.1, 0.25, 0.5, 0.75, 1.0]
CURVE = {}
for s_ in (+1, -1):
    P1, a = Pmat(s_)
    for cn, off in CLASSES.items():
        dt = D29f + off
        prev = np.array([1.0, dt]); rows = []
        # feine Gitterfortsetzung
        grid = sorted(set(TS + list(np.linspace(0, 1, 401))))
        sol = {}
        for t in grid:
            q = fit_both(t * P1, prev[0], prev[1])
            if q is None:
                q = fit_both(t * P1, 1.0, prev[1])
            if q is None: sol[t] = None; continue
            sol[t] = q; prev = q
        CURVE[(s_, cn)] = (sol, P1)
        print(f"\n  s = {s_:+d}, Klasse delta = {cn} (Start t = 0: rho0 = {sol[0.0][0]:.12f}, delta0 - delta_t = {sol[0.0][1] - dt:+.4e} rad)")
        print("     t          rho(t) - 1       delta(t) - delta_t [rad]     [Grad]")
        for t in TS:
            q = sol[t]
            if q is None: print(f"     {t:<9g}  Fit scheitert"); continue
            print(f"     {t:<9g} {q[0] - 1:+.6e}   {q[1] - dt:+.6e}   {deg(q[1] - dt):+.6f}")
        # t*: delta(t) = delta_t ;  t**: rho(t) = 1  (Wurzelsuche zwischen Gitterpunkten, jeweils Fit mit Nachbar als Start)
        def crossing(fun):
            ts = [t for t in grid if sol[t] is not None]
            vals = [fun(sol[t]) for t in ts]
            outs = []
            for i in range(len(ts) - 1):
                if vals[i] == 0.0: outs.append(ts[i])
                elif vals[i] * vals[i + 1] < 0:
                    qa = sol[ts[i]]
                    def g(t):
                        q = fit_both(t * P1, qa[0], qa[1]); return fun(q)
                    outs.append(brentq(g, ts[i], ts[i + 1], xtol=1e-15, rtol=1e-14))
            return outs, vals[0]
        tst, v0 = crossing(lambda q: q[1] - dt)
        tss, w0 = crossing(lambda q: q[0] - 1.0)
        print(f"     t* (delta(t*) = delta_t): {['%.6e' % x for x in tst] if tst else 'kein Vorzeichenwechsel auf [0,1]'}   (g(0) = delta0 - delta_t = {v0:+.4e})")
        for x in tst:
            q = fit_both(x * P1, 1.0, dt); print(f"        bei t* = {x:.6e}: rho - 1 = {q[0] - 1:+.4e},  delta - delta_t = {q[1] - dt:+.2e}")
        print(f"     t** (rho(t**) = 1): {['%.6e' % x for x in tss] if tss else 'kein Vorzeichenwechsel auf [0,1]'}   (rho0 - 1 = {w0:+.4e})")
        for x in tss:
            q = fit_both(x * P1, 1.0, dt); print(f"        bei t** = {x:.6e}: delta - delta_t = {q[1] - dt:+.4e} rad, rho - 1 = {q[0] - 1:+.2e}")
        # Unsicherheit aus m_tau: dieselben Wurzeln fuer m_tau -+ 0.09 (Nebenrechnung)
        for mtv in (MTAU_ - 0.09, MTAU_ + 0.09):
            qq = fit_both(0.0 * P1, 1.0, dt, mtv);
            ts2 = None
            lst = []
            for fun_name, fun in (("delta", lambda q: q[1] - dt), ("rho", lambda q: q[0] - 1.0)):
                tprev = 0.0; qprev = qq; vprev = fun(qprev); root = None
                for t in [x for x in grid if x > 0]:
                    q = fit_both(t * P1, qprev[0], qprev[1], mtv)
                    if q is None: break
                    v = fun(q)
                    if v * vprev < 0:
                        qa = qprev
                        g = lambda tt: fun(fit_both(tt * P1, qa[0], qa[1], mtv))
                        root = brentq(g, tprev, t, xtol=1e-15, rtol=1e-14); break
                    tprev, qprev, vprev = t, q, v
                lst.append(f"{fun_name}: {('t = %.4e' % root) if root is not None else 'kein Wechsel'}, Wert bei t = 0: {fun(qq):+.3e}")
            print(f"     m_tau = {mtv:.2f}: " + "; ".join(lst))
print("\nEnde k726.")
