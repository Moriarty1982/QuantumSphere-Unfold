"""k725: Test H494 (Vorab_H494.md). K0 bis K2 und K4 (Zahlenteil). mpmath, 40 Stellen.
Aufruf: python k725_h102_ohne_zaehlung_h494.py   (schreibt k725_out.txt in den Skriptordner)
Formel von H102 wie in notes/research/predictions/k224_test_h102.py: theta_e = (pi/4 - gamma/2)/3, rho^2 aus m_e/m_mu, daraus m_tau.
"""
import os
from mpmath import mp, mpf, sqrt, log, exp, pi, cos, atanh, cosh, asin, findroot, nstr, tanh

mp.dps = 40
OUT = []


def P(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def f(x, n=12):
    return nstr(x, n)


ME, SME = mpf("0.51099895"), mpf("0.00000000015")
MMU, SMMU = mpf("105.6583755"), mpf("0.0000023")
MTAU_OBS, SIG = mpf("1776.93"), mpf("0.09")
LN2, LN3, SQ3 = log(2), log(3), sqrt(3)
ETA = LN3 / 2
KQ = mpf(2) / 3
PHI_Z3 = mpf("0.0395773407")      # k525_modell.py (Z3, 10 Stellen)
PHI_Z3_REG = mpf("0.0395773")     # Register / Seed-Liste
SPHI_A = mpf("7.8e-7")            # H158d / r73 / k525_modell.py
SPHI_B = mpf("1.6e-6")            # v5-r03 (Fussnote zu H343)


def ratios(r2, th):
    s = [1 + 2 * sqrt(r2) * cos(th + 2 * pi * i / 3) for i in range(3)]
    m = sorted([x ** 2 for x in s])
    return [x / m[1] for x in m]


def r2_solve(me, mmu, th):
    fn = lambda r: ratios(r, th)[0] - me / mmu
    grid = [mpf("0.30") + mpf("0.005") * i for i in range(101)]
    vals = [fn(x) for x in grid]
    roots = []
    for i in range(100):
        if vals[i] * vals[i + 1] < 0:
            roots.append(findroot(fn, (grid[i], grid[i + 1]), solver="illinois", tol=mpf("1e-35"), maxsteps=200))
    roots.sort(key=lambda x: abs(x - mpf("0.5")))
    return roots[0], len(roots)


def th_of(g):
    return (pi / 4 - g / 2) / 3


def mtau_pred(me, mmu, th):
    r2, n = r2_solve(me, mmu, th)
    return ratios(r2, th)[2] * mmu, r2, n


def mtau_of_gamma(g):
    return mtau_pred(ME, MMU, th_of(g))[0]


def mtau_full(g):
    th = th_of(g)
    mt, r2, n = mtau_pred(ME, MMU, th)
    d1 = abs(mtau_pred(ME + SME, MMU, th)[0] - mt)
    d2 = abs(mtau_pred(ME, MMU + SMMU, th)[0] - mt)
    return mt, sqrt(d1 ** 2 + d2 ** 2), r2, n


def koide(m):
    return sum(m) / sum(sqrt(x) for x in m) ** 2


def bisect(fn, lo, hi, it=200):
    flo, fhi = fn(lo), fn(hi)
    assert flo * fhi < 0, "kein Vorzeichenwechsel"
    for _ in range(it):
        mid = (lo + hi) / 2
        fm = fn(mid)
        if flo * fm <= 0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
    return (lo + hi) / 2


# ---------- Registerwerte ----------
KMAX = 1500


def c_k(k):
    return sqrt(mpf(k) * (k + 2) / 3)


gL = findroot(lambda g: sum(2 ** (1 - g * c_k(k)) for k in range(1, KMAX + 1)) - 1, mpf("1.86"))
gT = LN2 / (pi * SQ3)
gM = gL * gT

P("=== k725 H494, mpmath dps=40; Formel wie k224 (H102); Summen bis k =", KMAX, "===")
P()
P("--- K0 Kontrolle ---")
P("gamma_L =", f(gL, 20), " gamma_T =", f(gT, 20), " gamma_M(G1) =", f(gM, 20))
mt1, sp1, r21, n1 = mtau_full(gM)
P("G1: theta_e =", f(th_of(gM), 12), " m_tau =", f(mt1, 12), "+-", f(sp1, 3), "MeV; rho^2 =", f(r21, 10), "; Anzahl Wurzeln fuer rho^2 im Bereich 0.30..0.80:", n1)
g_i = bisect(lambda g: mtau_of_gamma(g) - MTAU_OBS, mpf("0.20"), mpf("0.28"))
g_lo = bisect(lambda g: mtau_of_gamma(g) - (MTAU_OBS - SIG), mpf("0.20"), mpf("0.28"))
g_hi = bisect(lambda g: mtau_of_gamma(g) - (MTAU_OBS + SIG), mpf("0.20"), mpf("0.28"))
g_lo2 = bisect(lambda g: mtau_of_gamma(g) - (MTAU_OBS - 2 * SIG), mpf("0.20"), mpf("0.28"))
g_hi2 = bisect(lambda g: mtau_of_gamma(g) - (MTAU_OBS + 2 * SIG), mpf("0.20"), mpf("0.28"))
# Monotonie-Stichprobe im Suchintervall
samp = [mtau_of_gamma(mpf("0.20") + mpf("0.005") * i) for i in range(17)]
mono = all(samp[i] > samp[i + 1] for i in range(16)) or all(samp[i] < samp[i + 1] for i in range(16))
P("Monotonie m_tau(gamma) auf [0.20, 0.28] (17 Stuetzstellen):", mono, "-> keine Nebenloesung im Intervall")
P("Bestimmung (i): gamma(m_tau = 1776.93) =", f(g_i, 15), " soll 0.2374478 (H492)")
P("   +1 sigma (m_tau = 1776.84 -> gamma =", f(max(g_lo, g_hi), 12), "), -1 sigma (m_tau = 1777.02 ->", f(min(g_lo, g_hi), 12), ")")
sg_i = (max(g_lo, g_hi) - min(g_lo, g_hi)) / 2
P("   1sigma-Intervall gamma: [", f(min(g_lo, g_hi), 12), ";", f(max(g_lo, g_hi), 12), "], sigma_gamma =", f(sg_i, 6))
P("   2sigma-Intervall gamma: [", f(min(g_lo2, g_hi2), 12), ";", f(max(g_lo2, g_hi2), 12), "]")
LO1, HI1 = min(g_lo, g_hi), max(g_lo, g_hi)
LO2, HI2 = min(g_lo2, g_hi2), max(g_lo2, g_hi2)
k0 = (abs(th_of(gM) - mpf("0.2222106")) < mpf("1e-7") and abs(mt1 - mpf("1777.134")) < mpf("0.001")
      and abs(g_i - mpf("0.2374478")) < mpf("1e-7") and mono and n1 >= 1)
P("K0 bestanden:", k0, "(theta_e = 0.2222106 +-1e-7, m_tau = 1777.134 +-0.001, gamma_i = 0.2374478 +-1e-7)")
if not k0:
    P("K0 FEHLGESCHLAGEN: Lauf ungueltig")
P()

# ---------- Bestimmung (ii) und phi nachgerechnet ----------
P("--- Bestimmung (ii): phi (Z3) ---")
P("Bestand: phi = x = pi/12 - delta*, delta* aus den Polmassen unter J (K = 2/3, Brannen-Form sqrt(m_k) = mu(1 + sqrt2 cos(delta + 2 pi k/3))).")
P("Fundstellen: k525_modell.py:26 (phi = 0.0395773407, sigma 7.8e-7, 'aus m_e/m_mu unter J'), k525_modell.py:70 phi_from_masses (rho^2 = 1/2 fest),")
P("   r73 (v4100_r73_round.tex:38) delta* = 0.2222220 'under J from m_tau', sigma ~ 7.8e-7; H158d: delta_exp = 0.2222217 +- 7.8e-7; v5_r03_round.tex:139: 0.0395773 +- 0.0000016.")
P("Register/Seed-Liste: 0.0395773; k525: 0.0395773407. Referenz hier: 0.0395773407.")
P("pi/12 =", f(pi / 12, 15), "; delta*(Bestand) = pi/12 - phi =", f(pi / 12 - PHI_Z3, 12))
# (A) K = 2/3 exakt, rho^2 = 1/2, theta aus m_e/m_mu (k525 phi_from_masses); m_tau geht nicht ein
th_A = findroot(lambda t: ratios(mpf(1) / 2, t)[0] - ME / MMU, mpf("0.2222"))
phi_A = pi / 12 - th_A
P("(A) phi_A = pi/12 - theta (rho^2 = 1/2, aus m_e/m_mu; k525 phi_from_masses): theta =", f(th_A, 12), " phi_A =", f(phi_A, 12), " (m_tau geht nicht ein; sigma aus m_e, m_mu < 1e-9)")
# (B) K = 2/3 exakt, theta aus m_tau und m_e (Polmassen m_e/Summe der Wurzeln; wie H158d 'm_e/Summe der Wurzeln')
def theta_from_mtau(mt):
    fn = lambda t: ratios(mpf(1) / 2, t)[2] * MMU - mt
    return findroot(fn, mpf("0.2222"))
th_B = theta_from_mtau(MTAU_OBS)
th_Bp = theta_from_mtau(MTAU_OBS + SIG)
th_Bm = theta_from_mtau(MTAU_OBS - SIG)
phi_B = pi / 12 - th_B
sphi_B = abs(th_Bp - th_Bm) / 2
P("(B) phi_B aus m_tau,obs und m_mu bei rho^2 = 1/2: theta =", f(th_B, 12), " phi_B =", f(phi_B, 12), " +-", f(sphi_B, 3), "(m_tau +-0.09 fortgepflanzt)")
# (C) m_e/Summe der Wurzeln (H158d): sqrt(m_e)/Summe sqrt(m) = (1+ sqrt2 cos delta)^2 ... Wurzel-Form: s_k = 1 + sqrt2 cos(delta+2pi k/3), m_k ~ s_k^2; kleinster Wert m_e/Sum(sqrt m)
def delta_from_me_over_sum(mtau):
    S = sqrt(ME) + sqrt(MMU) + sqrt(mtau)
    # Brannen: sqrt(m_k) = (S/3) (1 + sqrt2 cos(delta + 2 pi k/3)); Elektron = kleinste Wurzel
    fn = lambda d: (S / 3) * (1 + sqrt(2) * cos(d + 2 * pi * 1 / 3)) - sqrt(ME)
    # k so waehlen, dass das Ergebnis delta ~ 0.2222 (Elektron: k=1 gibt cos(0.222+2pi/3) ~ -0.58 -> 1-0.82 = 0.18)
    return findroot(fn, mpf("0.2222"))
d_C = delta_from_me_over_sum(MTAU_OBS)
d_Cp = delta_from_me_over_sum(MTAU_OBS + SIG)
d_Cm = delta_from_me_over_sum(MTAU_OBS - SIG)
phi_C = pi / 12 - d_C
P("(C) delta aus sqrt(m_e)/Summe(sqrt m) mit m_tau,obs (H158d-Lesart, K = 2/3 angenommen): delta =", f(d_C, 12), " phi_C =", f(phi_C, 12), " +-", f(abs(d_Cp - d_Cm) / 2, 3), "(m_tau +-0.09)")
P("    Bestand H158d: delta_exp = 0.2222217 +- 7.8e-7")
# (D) Bestimmung in der H102-Parametrisierung (rho^2 frei): phi_H102 = pi/12 - theta_e(m_tau,obs)
th_D = th_of(g_i)
P("(D) H102-Parametrisierung (rho^2 aus m_e/m_mu, theta_e = (pi/4 - gamma/2)/3 aus m_tau,obs): theta_e =", f(th_D, 12), " phi_D = pi/12 - theta_e =", f(pi / 12 - th_D, 12), " +-", f(sg_i / 6, 3))
P("    Unterschied zur Bestandsdefinition: phi_D - Z3 =", nstr(pi / 12 - th_D - PHI_Z3, 5), " (", nstr((pi / 12 - th_D - PHI_Z3) / (sg_i / 6), 4), "sigma_i_phi ); phi_(A) - Z3 =", nstr(phi_A - PHI_Z3, 5))
P("Der Bestand definiert phi mit exaktem K = 2/3 (rho^2 = 1/2, a = sqrt2); H102 haelt rho^2 FREI (rho^2 = 0.5000140 bei G1) und fixiert nur theta_e.")
P("Bestimmung (ii) in der Vorab-Notiz: gamma_ii = 6 phi (theta_e = pi/12 - phi in der H102-Parametrisierung); Z3 selbst ist aber unter rho^2 = 1/2 bestimmt.")
g_ii = 6 * PHI_Z3
P("gamma_ii = 6*phi(Z3) =", f(g_ii, 12), "; sigma_gamma(ii) =", f(6 * SPHI_A, 4), "(sigma_phi 7.8e-7) bzw.", f(6 * SPHI_B, 4), "(1.6e-6)")
P("Abstand (ii) zu (i): gamma_ii - gamma_i =", nstr(g_ii - g_i, 5), " =", nstr((g_ii - g_i) / sg_i, 4), "sigma_i =", nstr((g_ii - g_i) / (6 * SPHI_A), 4), "sigma_ii(7.8e-7) =", nstr((g_ii - g_i) / (6 * SPHI_B), 4), "sigma_ii(1.6e-6)")
P("m_tau bei gamma_ii =", f(mtau_of_gamma(g_ii), 10), "MeV; z =", nstr((mtau_of_gamma(g_ii) - MTAU_OBS) / SIG, 4))
P()

# ---------- Kandidaten ----------
G = {}
G["G1"] = gM
G["G2"] = cosh(2 * atanh(ETA)) * LN2 / (pi * SQ3)
G["G3"] = pi / 2 - mpf(4) / 3
G["G4"] = 2 * asin(tanh(ETA)) / 6
P("--- K1: Kandidaten G1-G4 ---")
rows = {}
for k, g in G.items():
    th = th_of(g)
    mt, sp, r2, n = mtau_full(g)
    m3 = [ME, MMU, mt]
    z = (mt - MTAU_OBS) / sqrt(SIG ** 2 + sp ** 2)
    phi = pi / 12 - th
    d_i_sig = (g - g_i) / sg_i
    d_ii_a = (g - g_ii) / (6 * SPHI_A)
    d_ii_b = (g - g_ii) / (6 * SPHI_B)
    rows[k] = dict(g=g, th=th, phi=phi, r2=r2, K=koide(m3), mt=mt, sp=sp, z=z, di=d_i_sig, dii_a=d_ii_a, dii_b=d_ii_b)
    P(f"{k}: gamma = {f(g, 12)}; theta_e = {f(th, 10)}; phi = pi/12 - theta_e = {f(phi, 10)}; rho^2 = {f(r2, 10)}; K_Koide = {f(koide(m3), 12)} (K - 2/3 = {nstr(koide(m3) - mpf(2) / 3, 4)})")
    P(f"    m_tau = {f(mt, 10)} +- {f(sp, 3)} MeV; z = (m_tau - 1776.93)/{f(sqrt(SIG ** 2 + sp ** 2), 5)} = {nstr(z, 4)}; Abstand zu (i) = {nstr(d_i_sig, 4)} sigma_i (gamma-Skala); Abstand zu (ii) = {nstr(d_ii_a, 4)} sigma (sigma_phi 7.8e-7) / {nstr(d_ii_b, 4)} sigma (1.6e-6)")
P("Exaktes Koide (rho^2 = 1/2) aus m_e, m_mu: m_tau =", f(ratios(mpf(1) / 2, th_A)[2] * MMU, 10), "MeV (zur Einordnung)")
P("phi(G3)=pi/12-2/9 =", f(pi / 12 - mpf(2) / 9, 12), "; Z3 - phi(G3) =", nstr(PHI_Z3 - (pi / 12 - mpf(2) / 9), 4), "=", nstr((PHI_Z3 - (pi / 12 - mpf(2) / 9)) / SPHI_A, 3), "sigma_phi(7.8e-7) =", nstr((PHI_Z3 - (pi / 12 - mpf(2) / 9)) / SPHI_B, 3), "sigma_phi(1.6e-6)")
P("H166a (Bestand): sigma(delta*) aus m_e/m_mu allein bei exaktem K = 2/3 nur 4e-10; dann liegt phi(G3) um", nstr((PHI_Z3 - (pi / 12 - mpf(2) / 9)) / mpf("4e-10"), 4), "sigma daneben (H166a: 442 sigma auf m_mu/m_e). Dort ist K = 2/3 exakt gesetzt, G3 hat aber K = 2/3 - 1.4e-7.")
P("Registerzahl phi = 0.0395773 gegen phi(G3) = 0.0395771656: Rundung 0.0395773 liegt 1.3e-7 daneben")
P()

# ---------- K2 Scan ----------
P("--- K2: Scan (Zufallsmass), 264 Versuche ---")
Q = [(mpf(1), "1"), (mpf(1) / 2, "1/2"), (mpf(2), "2"), (mpf(1) / 3, "1/3"), (mpf(3), "3"), (mpf(1) / 4, "1/4"),
     (mpf(4), "4"), (mpf(1) / 6, "1/6"), (mpf(6), "6"), (mpf(2) / 3, "2/3"), (mpf(3) / 2, "3/2")]
X = [(ETA, "eta"), (tanh(ETA), "tanh eta"), (exp(-2 * ETA), "e^-2eta"), (asin(tanh(ETA)), "arcsin(tanh eta)"), (ETA ** 2, "eta^2"),
     (ETA / pi, "eta/pi"), (LN2, "ln2"), (LN2 / pi, "ln2/pi"), (LN3 / pi, "ln3/pi"), (LN3 / (pi * SQ3), "ln3/(pi sqrt3)"),
     (LN2 / (pi * SQ3), "ln2/(pi sqrt3)"), (KQ, "K")]
trials = []
for q, qn in Q:
    for x, xn in X:
        trials.append((q * x, f"{qn}*{xn}"))
        trials.append((pi / 2 - 2 * q * x, f"pi/2 - 2*{qn}*{xn}"))
P("Versuche:", len(trials))
pos = [(v, n) for v, n in trials if v > 0]
P("positive Werte:", len(pos), "; min =", f(min(v for v, _ in pos), 8), "; max =", f(max(v for v, _ in pos), 8))
vmin, vmax = min(v for v, _ in pos), max(v for v, _ in pos)
L = log(vmax / vmin)
def prob(lo, hi):
    return log(hi / lo) / L
p1, p2 = prob(LO1, HI1), prob(LO2, HI2)
P("Erwartung bei log-gleichverteilten Werten ueber [min,max]: p(1sigma) = ln(HI1/LO1)/ln(max/min) =", nstr(p1, 5), "; p(2sigma) =", nstr(p2, 5))
P("   erwartete Treffer: 1sigma", nstr(264 * p1, 4), " 2sigma", nstr(264 * p2, 4), " (264 Versuche); mit nur positiven Werten (%d):" % len(pos), nstr(len(pos) * p1, 4), nstr(len(pos) * p2, 4))
h1 = [(v, n) for v, n in trials if LO1 <= v <= HI1]
h2 = [(v, n) for v, n in trials if LO2 <= v <= HI2]
P("Treffer 1sigma:", len(h1), "; 2sigma:", len(h2))
for v, n in h2:
    inside1 = LO1 <= v <= HI1
    ids = [k for k, gg in G.items() if abs(gg - v) < mpf("1e-25")]
    P(f"   {n:40s} gamma = {f(v, 14)}  z_gamma = {nstr((v - g_i) / sg_i, 4)}  ({'1sigma' if inside1 else '2sigma'})  identisch mit: {','.join(ids) if ids else '-'}")
P("Scan-Eintraege identisch mit G1..G4 (|Differenz| < 1e-25):")
for k, gg in G.items():
    ids = [n for v, n in trials if abs(v - gg) < mpf("1e-25")]
    P(f"   {k}: {ids if ids else 'keine'}")
P("Mehrfachwerte im Scan (gleiche Zahl, verschiedene Schreibweise), Gruppen mit > 1 Eintrag unter den Treffern:")
seen = {}
for v, n in h2:
    seen.setdefault(nstr(v, 20), []).append(n)
for kk, vv in seen.items():
    if len(vv) > 1:
        P("   ", kk, vv)
n_g_in1 = sum(1 for k in ("G2", "G3", "G4") if LO1 <= G[k] <= HI1)
P("Kandidaten G2-G4 innerhalb 1sigma von (i):", n_g_in1, "; Scan-Treffer 1sigma:", len(h1), "; Kriterium 'widerlegt' wenn Treffer > 3 * Zahl der Kandidaten G2-G4 innerhalb 1sigma =", 3 * n_g_in1)
P()

# ---------- K4 ----------
P("--- K4: Trennung der Kandidaten ---")
for a, b in (("G1", "G2"), ("G1", "G3"), ("G2", "G3")):
    d = abs(rows[a]["mt"] - rows[b]["mt"])
    P(f"|m_tau({a}) - m_tau({b})| = {f(d, 8)} MeV; 3 sigma-Trennung braucht sigma_m <= d/3 = {f(d / 3, 5)} MeV (heute 0.09 MeV; Faktor {nstr(SIG / (d / 3), 4)} kleiner); 5 sigma: {f(d / 5, 5)} MeV")
for k in ("G1", "G2", "G3", "G4"):
    P(f"m_tau({k}) = {f(rows[k]['mt'], 8)} MeV; Abstand zu 1776.93: {nstr(rows[k]['mt'] - MTAU_OBS, 5)} MeV")
P()
P("Hinweis: Die Vorhersageunsicherheit aus m_e, m_mu ist unter 0.001 MeV und beeinflusst die Trennung nicht.")
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "k725_out.txt"), "w") as fh:
    fh.write("\n".join(OUT) + "\n")
