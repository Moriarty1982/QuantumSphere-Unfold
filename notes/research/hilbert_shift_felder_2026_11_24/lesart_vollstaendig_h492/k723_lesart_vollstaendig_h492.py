"""k723: Test H492 (Vorab_H492.md). Rechnet K0 bis K5 fuer E1 bis E5. mpmath, 40 Stellen.
Aufruf: python k723_lesart_vollstaendig_h492.py   (Ausgabe k723_out.txt im Skriptordner)
"""
import os
from mpmath import mp, mpf, sqrt, log, exp, pi, cos, atanh, cosh, findroot, nstr, tanh

mp.dps = 40
OUT = []


def P(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def f(x, n=12):
    return nstr(x, n) if x is not None else "n/a"


ME, SME = mpf("0.51099895"), mpf("0.00000000015")
MMU, SMMU = mpf("105.6583755"), mpf("0.0000023")
MTAU_OBS, SIG_OBS = mpf("1776.93"), mpf("0.09")
KMAX = 1500
TOL = mpf("1e-9")
BETA_A = log(3) / 2
WIN = (mpf("0.549074"), mpf("0.549784"))
LN2, LN3 = log(2), log(3)
SQ3 = sqrt(3)


# ---------- Spektren ----------
def a_cas(k):
    j = mpf(k) / 2
    return sqrt(j * (j + 1))


def a_lin(k):
    return mpf(k) / 2


def b1_rest(g, spec):
    return sum(2 * exp(-2 * pi * g * spec(k)) for k in range(1, KMAX + 1)) - 1


def b2_rest(gT, spec):
    return 2 * exp(-2 * pi * gT * spec(1)) - 1


def beta_b4(gL):
    return sqrt((gL - 1) / (gL + 1))


# ---------- Registerstand ----------
def c_k(k):
    return sqrt(mpf(k) * (k + 2) / 3)


gL_R = findroot(lambda g: sum(2 ** (1 - g * c_k(k)) for k in range(1, KMAX + 1)) - 1, mpf("1.86"))
gT_R = LN2 / (pi * SQ3)
gM_R = gL_R * gT_R
beta_R = beta_b4(gL_R)


# ---------- B5 ----------
def ratios(r2, th):
    s = [1 + 2 * sqrt(r2) * cos(th + 2 * pi * i / 3) for i in range(3)]
    m = sorted([x ** 2 for x in s])
    return [x / m[1] for x in m]


def r2_solve(me, mmu, th):
    fn = lambda r: ratios(r, th)[0] - me / mmu
    # Suche Vorzeichenwechsel im Bereich 0.30..0.80, nimm den nahe 0.5
    grid = [mpf("0.30") + mpf("0.005") * i for i in range(101)]
    vals = [fn(x) for x in grid]
    roots = []
    for i in range(100):
        if vals[i] * vals[i + 1] < 0:
            roots.append(findroot(fn, (grid[i], grid[i + 1]), solver="illinois", tol=mpf("1e-35"), maxsteps=200))
    if not roots:
        return None, 0
    roots.sort(key=lambda x: abs(x - mpf("0.5")))
    return roots[0], len(roots)


def mtau_pred(me, mmu, th):
    r2, n = r2_solve(me, mmu, th)
    if r2 is None:
        return None, None, 0
    return ratios(r2, th)[2] * mmu, r2, n


def th_of(gM):
    return (pi / 4 - gM / 2) / 3


def mtau_of_gamma(gM):
    return mtau_pred(ME, MMU, th_of(gM))[0]


def mtau_full(gM):
    th = th_of(gM)
    mt, r2, n = mtau_pred(ME, MMU, th)
    if mt is None:
        return None, None, None
    d1 = abs(mtau_pred(ME + SME, MMU, th)[0] - mt)
    d2 = abs(mtau_pred(ME, MMU + SMMU, th)[0] - mt)
    sp = sqrt(d1 ** 2 + d2 ** 2)
    return mt, sp, r2


P("=== k723 H492, mpmath dps=40, Summen bis k =", KMAX, "===")
P()
P("--- K0 Kontrolle (Registerstand R) ---")
P("gamma_L   =", f(gL_R, 20), " soll 1.8646997646")
P("gamma_T   =", f(gT_R, 20))
P("gamma_M   =", f(gM_R, 20), " soll 0.2375330")
P("beta_R    =", f(beta_R, 20), " soll 0.5494056410")
P("beta_A    =", f(BETA_A, 20), "  Fenster", f(WIN[0]), f(WIN[1]))
P("B1 Casimir Rest (R) =", nstr(b1_rest(gM_R, a_cas), 5))
P("B2 Casimir Rest (R) =", nstr(b2_rest(gT_R, a_cas), 5))
rate_sum = 2 * sum(mpf(3) ** (-k) for k in range(1, KMAX + 1)) - 1
P("2*Sum 3^-k - 1 (bis KMAX) =", nstr(rate_sum, 5), "(exakt 0: Summe = 1/2)")
mtR, spR, r2R = mtau_full(gM_R)
P("m_tau(R) =", f(mtR, 12), "+-", f(spR, 3), " MeV; rho^2 =", f(r2R, 10))
k0 = (abs(gL_R - mpf("1.8646997646")) < mpf("1e-9") and abs(beta_R - mpf("0.5494056410")) < mpf("1e-9")
      and abs(gM_R - mpf("0.2375330")) < mpf("1e-7") and abs(mtR - mpf("1777.134")) < mpf("0.001")
      and abs(rate_sum) < mpf("1e-30"))
P("K0 bestanden:", k0)
if not k0:
    P("K0 FEHLGESCHLAGEN: Lauf ungueltig")
P()

# ---------- Ergaenzungen ----------
E = {}
# E1: linear, gamma_M = ln3/pi, gamma_T = ln2/pi
gT1, gM1 = LN2 / pi, LN3 / pi
E["E1"] = dict(spec=a_lin, name="lin", gT=gT1, gM=gM1, gL=gM1 / gT1, defs=[], a_half=mpf(1) / 2)
# E2: keine Flaeche
E["E2"] = dict(spec=None, name="keine Flaeche", gT=None, gM=None, gL=LN3 / LN2, defs=["B3 (gamma_L als Ratenverhaeltnis eta/eta_T per Definition)"], a_half=None)
# E3: Casimir, gamma_M aus erster Stufe
gT3 = LN2 / (pi * SQ3)
gM3 = LN3 / (pi * SQ3)
E["E3"] = dict(spec=a_cas, name="Casimir", gT=gT3, gM=gM3, gL=gM3 / gT3, defs=["B3 (gamma_L = gamma_M/gamma_T)"], a_half=SQ3 / 2)
# E4: B4 + gamma_T behalten
gL4 = cosh(2 * atanh(BETA_A))
E["E4"] = dict(spec=a_cas, name="Casimir", gT=gT_R, gM=gL4 * gT_R, gL=gL4, defs=["B3 und B4 definieren gamma_M"], a_half=SQ3 / 2)
# E5: tanh eta = 1/2
gL5 = mpf(5) / 3
E["E5"] = dict(spec=a_cas, name="Casimir", gT=gT_R, gM=gL5 * gT_R, gL=gL5, defs=["B3 und B4 (beta=1/2) definieren gamma_M"], a_half=SQ3 / 2)

P("--- K1/K2: Beziehungen je Ergaenzung ---")
rows = {}
for key, e in E.items():
    P(f"[{key}] Spektrum der Ergaenzung: {e['name']}; per Definition: {e['defs']}")
    gT, gM, gL = e["gT"], e["gM"], e["gL"]
    viol = []
    violC = []
    if gM is None:
        r1 = rate_sum
        P("  B1 Raten-Summe 2*Sum 3^-k - 1 =", nstr(r1, 5), " (gamma_M absolut nicht definiert; keine Fluecheneinheit)")
        r2 = 2 * exp(-2 * (LN2 / 2)) - 1
        P("  B2 Rate eta_T=1/2 ln2: 2 exp(-2 eta_T) - 1 =", nstr(r2, 5))
        r3 = None
        P("  B3: gamma_L = eta/eta_T = log2 3 per Definition (gamma_M/gamma_T nicht definiert)")
        bet = beta_b4(gL)
        r1c = r1c_lin = r2c = None
    else:
        r1 = b1_rest(gM, e["spec"])
        r1c = b1_rest(gM, a_cas)
        r1l = b1_rest(gM, a_lin)
        r2 = b2_rest(gT, e["spec"])
        r2c = b2_rest(gT, a_cas)
        r2l = b2_rest(gT, a_lin)
        r3 = gM / gT - gL
        P("  B1 Rest eigenes Spektrum =", nstr(r1, 8))
        P("  B1 Rest Casimir          =", nstr(r1c, 8))
        P("  B1 Rest linear           =", nstr(r1l, 8))
        P("  B2 Rest eigenes Spektrum =", nstr(r2, 8), "; Casimir", nstr(r2c, 8), "; linear", nstr(r2l, 8))
        P("  B3 Rest gamma_M/gamma_T - gamma_L =", nstr(r3, 5))
        bet = beta_b4(gL)
    e.update(beta=bet)
    in_win = WIN[0] <= bet <= WIN[1]
    r4 = bet - BETA_A
    # umgekehrt: gamma_L aus beta_A
    gL_back = cosh(2 * atanh(BETA_A))
    P("  B4: beta(gamma_L) =", f(bet, 15), " Rest gegen beta_A =", nstr(r4, 8), " im Fenster:", in_win)
    P("  B4 umgekehrt: gamma_L(beta_A) =", f(gL_back, 15), " gamma_L der Ergaenzung =", f(gL, 15), " Differenz", nstr(gL - gL_back, 6))
    # Verletzungen (eigenes Spektrum)
    if abs(r1) >= TOL:
        viol.append("B1")
    if abs(r2) >= TOL:
        viol.append("B2")
    if r3 is not None and abs(r3) >= TOL:
        viol.append("B3")
    if abs(r4) >= TOL or not in_win:
        viol.append("B4")
    # Verletzungen mit Casimir-B1/B2 (Registerform)
    if gM is not None:
        if abs(r1c) >= TOL:
            violC.append("B1")
        if abs(r2c) >= TOL:
            violC.append("B2")
        if r3 is not None and abs(r3) >= TOL:
            violC.append("B3")
        if abs(r4) >= TOL or not in_win:
            violC.append("B4")
    else:
        violC = list(viol)
    e["viol"], e["violC"] = viol, violC
    P(f"  ZEILE {key}: verletzt (eigenes Spektrum) = {viol} (n={len(viol)}); mit Casimir fuer B1/B2 = {violC} (n={len(violC)})")
    if e["defs"]:
        P("  Hinweis per Definition:", e["defs"], "-> unabhaengig zu pruefen bleiben die uebrigen")
    P()

P("--- B5: m_tau je Ergaenzung (z gegen 1776.93 +- 0.09; Unsicherheit wie k224: sp aus m_e, m_mu) ---")
for key, e in E.items():
    if e["gM"] is None:
        e.update(mt=None, z=None, zobs=None)
        P(f"[{key}] gamma_M nicht definiert: B5 nicht auswertbar")
        continue
    mt, sp, r2 = mtau_full(e["gM"])
    if mt is None:
        e.update(mt=None, z=None, zobs=None)
        P(f"[{key}] gamma_M = {f(e['gM'], 15)}: keine Loesung rho^2 im Bereich 0.30..0.80 (theta = {f(th_of(e['gM']), 10)})")
        continue
    z = (mt - MTAU_OBS) / sqrt(SIG_OBS ** 2 + sp ** 2)
    zobs = (mt - MTAU_OBS) / SIG_OBS
    e.update(mt=mt, z=z, zobs=zobs, sp=sp)
    P(f"[{key}] gamma_M = {f(e['gM'], 15)}, theta = {f(th_of(e['gM']), 10)}, rho^2 = {f(r2, 10)}, m_tau = {f(mt, 12)} +- {f(sp, 3)} MeV, z = {f(z, 5)} (nur sigma_obs: {f(zobs, 5)})")
P()

P("--- K3: eine Zahl fuer zwei Rollen ---")
l23 = log(3) / log(2)
cA = cosh(2 * atanh(BETA_A))
P("log2 3                       =", f(l23, 20))
P("cosh(2 artanh beta_A)        =", f(cA, 20), " Abstand zu log2 3:", nstr(cA - l23, 8))
P("5/3 (tanh eta = 1/2)         =", f(mpf(5) / 3, 20), " Abstand zu log2 3:", nstr(mpf(5) / 3 - l23, 8))
P("beta = eta = beta_A          =", f(BETA_A, 15), "; beta(B4, gamma_L=log2 3) =", f(beta_b4(l23), 15), "; Abstand", nstr(beta_b4(l23) - BETA_A, 8))
P("beta = tanh eta = 1/2        =", f(mpf(1) / 2, 15), "; beta(B4, gamma_L=5/3) =", f(beta_b4(mpf(5) / 3), 15))
P("gamma_L(R)                   =", f(gL_R, 15), "; gamma_L(R) - log2 3 =", nstr(gL_R - l23, 8), "; gamma_L(R) - 5/3 =", nstr(gL_R - mpf(5) / 3, 8))
P()

P("--- K4 (rueckwaerts, keine Herleitung): gamma_M fuer m_tau-Ziele ---")
def solve_gamma(target, g0=mpf("0.2375"), g1=mpf("0.2380")):
    return findroot(lambda g: mtau_of_gamma(g) - target, (g0, g1), solver="secant", tol=mpf("1e-30"), maxsteps=100)

res = {}
for lab, tgt in (("m_tau=1776.93 (Mitte)", mpf("1776.93")), ("m_tau=1776.75 (-2 sigma)", mpf("1776.75")), ("m_tau=1777.11 (+2 sigma)", mpf("1777.11"))):
    g = solve_gamma(tgt)
    res[lab] = g
    P(f"{lab}: gamma_M = {f(g, 15)}   (Register gamma_M = {f(gM_R, 10)}, Differenz {nstr(g - gM_R, 6)})")
glo = min(res["m_tau=1776.75 (-2 sigma)"], res["m_tau=1777.11 (+2 sigma)"])
ghi = max(res["m_tau=1776.75 (-2 sigma)"], res["m_tau=1777.11 (+2 sigma)"])
P(f"gamma_M-Intervall 2 sigma (nur sigma_obs = 0.09): [{f(glo, 12)}; {f(ghi, 12)}]")
P("Ergaenzungen im Intervall (fuenf verglichen, ein Treffer unter fuenf ist kein Beleg):")
for key, e in E.items():
    g = e["gM"]
    if g is None:
        P(f"  {key}: gamma_M undefiniert")
    else:
        P(f"  {key}: gamma_M = {f(g, 12)} -> {'IM Intervall' if glo <= g <= ghi else 'ausserhalb'}")
g_h491 = LN3 / pi * 0 + gL4 * gT_R
P("Kontrolle H491: E4 gamma_M =", f(g_h491, 10), "soll 0.237476; m_tau E4 =", f(E["E4"]["mt"], 10), "soll 1776.997")
P()

P("--- K5: Flaechenstufen ---")
for key, e in E.items():
    if e["gM"] is None:
        P(f"[{key}] keine Flaeche: Delta A_T und M-Quant nicht definiert (Raten: eta_T = 1/2 ln2, eta = 1/2 ln3; in Einheiten 8 eta_T = 4 ln2, 8 eta = 4 ln3 nur bei Setzung Rate<->Flaeche = 8 pro Rate, zusaetzliche Setzung)")
        e.update(dAT=None, MQ=None)
        continue
    dAT = 8 * pi * e["gT"] * e["a_half"]
    MQ = 8 * pi * e["gM"] * e["a_half"]
    e.update(dAT=dAT, MQ=MQ)
    P(f"[{key}] Delta A_T = 8 pi gamma_T a(1/2) = {f(dAT, 15)} (4 ln2 = {f(4 * LN2, 15)}, Diff {nstr(dAT - 4 * LN2, 5)}); kleinstes M-Quant = {f(MQ, 15)} (4 ln3 = {f(4 * LN3, 15)}, Diff {nstr(MQ - 4 * LN3, 5)}; Verhaeltnis zu 4 ln2: {f(MQ / (4 * LN2), 12)})")
P("[R] Delta A_T =", f(8 * pi * gT_R * SQ3 / 2, 15), "; M-Quant =", f(8 * pi * gM_R * SQ3 / 2, 15), "(Register: nicht 4 ln3)")
P()

P("=== Schlusstabelle E1-E5 (R als Referenz) ===")
hdr = "Zeile | gamma_T | gamma_M | gamma_L | beta(B4) | Verl.(eig.) | Verl.(Cas.) | m_tau/MeV | z | dA_T | M-Quant"
P(hdr)
P("R  |", f(gT_R, 10), "|", f(gM_R, 10), "|", f(gL_R, 10), "|", f(beta_R, 10), "| 0 | 0 |", f(mtR, 10), "|", f((mtR - MTAU_OBS) / sqrt(SIG_OBS ** 2 + spR ** 2), 4), "|", f(8 * pi * gT_R * SQ3 / 2, 10), "|", f(8 * pi * gM_R * SQ3 / 2, 10))
for key, e in E.items():
    P(key, "|", f(e["gT"], 10), "|", f(e["gM"], 10), "|", f(e["gL"], 10), "|", f(e["beta"], 10), "|", len(e["viol"]), e["viol"], "|", len(e["violC"]), e["violC"], "|", f(e.get("mt"), 10), "|", f(e.get("z"), 4), "|", f(e.get("dAT"), 10), "|", f(e.get("MQ"), 10))

here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "k723_out.txt"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(OUT) + "\n")
