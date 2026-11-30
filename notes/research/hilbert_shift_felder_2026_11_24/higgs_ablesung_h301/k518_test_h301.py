#!/usr/bin/env python3
"""k518 (H301): Higgs-Vakuum als Ablesung eines Fundamentalfelds aus dem Materie-Frame.

Vorab-Notiz: Vorab_H301_Higgs_Ablesung.md (vor diesem Skript committet).
Aufruf ohne Argumente; schreibt k518_out.txt neben das Skript. Laufzeit unter einer Minute.
Werkzeuge: sympy (exakt), mpmath (Zaehlgleichung, Minimierung), numpy (Zufallskontrolle).
"""
import io
import os
import sys

import mpmath as mp
import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
buf = io.StringIO()


def pr(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    buf.write(s + "\n")


mp.mp.dps = 30

# ---------------------------------------------------------------- Konstanten
gL = mp.findroot(lambda g: mp.nsum(lambda k: 2 ** (1 - g * mp.sqrt(k * (k + 2) / 3)), [1, mp.inf]) - 1, 1.86)
beta = mp.sqrt((gL - 1) / (gL + 1))
eta = mp.atanh(beta)
gam = mp.cosh(eta)
mZ, mW, sW = mp.mpf("91.1880"), mp.mpf("80.3692"), mp.mpf("0.0133")
mH, sH, vev = mp.mpf("125.20"), mp.mpf("0.11"), mp.mpf("246.2196")

pr("k518 / H301: Higgs-Vakuum als Ablesung eines Fundamentalfelds")
pr("=" * 78)
pr("Konstanten (Zaehlgleichung): gamma_L = %s, beta_sym = %s" % (mp.nstr(gL, 12), mp.nstr(beta, 12)))
pr("  eta = %s, gamma = cosh eta = %s, cosh 2 eta - gamma_L = %s" % (mp.nstr(eta, 10), mp.nstr(gam, 10), mp.nstr(mp.cosh(2 * eta) - gL, 3)))
pr("Messwerte: m_Z %s, m_W %s +- %s, m_H %s +- %s, v %s (GeV)" % (mZ, mW, sW, mH, sH, vev))
pr("  m_H/m_Z = %s, m_H/m_W = %s, m_H/v = %s, lambda = m_H^2/(2 v^2) = %s" % (
    mp.nstr(mH / mZ, 6), mp.nstr(mH / mW, 6), mp.nstr(mH / vev, 6), mp.nstr(mH ** 2 / (2 * vev ** 2), 6)))

# ---------------------------------------------------------------- Teil A
pr("\nTeil A: Was ein Boost an einem Vakuum aendert (exakt, sympy)")
b, w, rho, e = sp.symbols("beta w rho eta_", positive=True)
g2 = 1 / (1 - b ** 2)
# Boost laengs x eines Tensors T = diag(rho, p_x, ...): T'^00 = g^2 (rho + b^2 p_x), T'^0x = g^2 b (rho + p_x)
rho_p = g2 * (rho + b ** 2 * w * rho)
flow = g2 * b * (rho + w * rho)
A1_rho = sp.simplify(rho_p.subs(w, -1) - rho)
A1_flow = sp.simplify(flow.subs(w, -1))
pr("  A1  w = -1: rho' - rho = %s, Impulsdichte = %s  (Reste exakt 0: %s)" % (A1_rho, A1_flow, A1_rho == 0 and A1_flow == 0))
t_e = sp.tanh(e)
A2a = sp.simplify((rho_p / rho).subs({w: 1, b: t_e}).rewrite(sp.exp) - sp.cosh(2 * e).rewrite(sp.exp))
A2b = sp.simplify((flow / rho_p).subs({w: 1, b: t_e}).rewrite(sp.exp) - sp.tanh(2 * e).rewrite(sp.exp))
pr("  A2  w = +1: rho'/rho - cosh 2eta = %s, Stroemungsanteil - tanh 2eta = %s" % (A2a, A2b))
pr("      allgemein: rho'/rho = gamma^2 (1 + w beta^2), Stroemungsanteil = beta (1 + w)/(1 + w beta^2)")
pr("      bei beta_sym, w = +1: rho'/rho = %s (= gamma_L), Stroemungsanteil = %s" % (
    mp.nstr(gam ** 2 * (1 + beta ** 2), 10), mp.nstr(2 * beta / (1 + beta ** 2), 10)))
pr("      Stroemungsanteil = 0 genau fuer w = -1 (Zaehler beta (1 + w)).")

# ---------------------------------------------------------------- Teil B1
pr("\nTeil B1: Modell K, rotierendes Kondensat (exakt, sympy)")
om, m0, lam, v, E, k = sp.symbols("omega m0 lambda_0 v E k", positive=True)
a_, b_ = sp.symbols("a b_f", real=True)
at, bt = sp.symbols("adot bdot", real=True)
ax, bx = sp.symbols("agrad bgrad", real=True)
# Phi = e^{-i omega t} (v + a + i b)/sqrt2
kin = sp.Rational(1, 2) * ((at + om * b_) ** 2 + (bt - om * (v + a_)) ** 2)
grad = sp.Rational(1, 2) * (ax ** 2 + bx ** 2)
mod2 = ((v + a_) ** 2 + b_ ** 2) / 2
Lag = sp.expand(kin - grad - m0 ** 2 * mod2 - lam * mod2 ** 2)
# Hintergrund: linearer Term in a muss verschwinden
lin_a = sp.diff(Lag, a_).subs({a_: 0, b_: 0, at: 0, bt: 0, ax: 0, bx: 0})
v2sol = sp.solve(sp.Eq(lin_a, 0), v ** 2)
pr("  Hintergrundgleichung: v^2 =", v2sol, " also lambda_0 v^2 = omega^2 - m0^2;  effektiv -mu^2 = m0^2 - omega^2")
lv2 = om ** 2 - m0 ** 2
# quadratischer Teil -> Fluktuationsmatrix im Fourier-Raum (a, b ~ e^{-iEt + ikx})
P = sp.Poly(Lag, a_, b_, at, bt, ax, bx)
gens = P.gens


def coeff(*mons):
    expo = [0] * len(gens)
    for mname in mons:
        expo[gens.index(mname)] += 1
    return P.coeff_monomial(tuple(expo))


Maa = E ** 2 * 2 * coeff(at, at) - k ** 2 * (-2 * coeff(ax, ax)) + 2 * coeff(a_, a_)
Mbb = E ** 2 * 2 * coeff(bt, bt) - k ** 2 * (-2 * coeff(bx, bx)) + 2 * coeff(b_, b_)
# gemischte Terme: c1 * adot*b + c2 * bdot*a  -> im Fourier-Raum antihermitesch, Beitrag (c1 - c2) * i E
c1, c2 = coeff(at, b_), coeff(bt, a_)
Mab = sp.I * E * (c1 - c2)
Mat = sp.Matrix([[Maa, Mab], [-Mab, Mbb]]).subs(lam, lv2 / v ** 2)
Mat = sp.simplify(Mat)
pr("  Fluktuationsmatrix (a, b):", Mat.tolist())
det = sp.expand(Mat.det())
E2 = sp.symbols("E2")
sols = sp.solve(sp.Eq(det.subs(E, sp.sqrt(E2)), 0), E2)
A_ = 3 * om ** 2 - m0 ** 2
ref_p = k ** 2 + A_ + sp.sqrt(A_ ** 2 + 4 * om ** 2 * k ** 2)
ref_m = k ** 2 + A_ - sp.sqrt(A_ ** 2 + 4 * om ** 2 * k ** 2)
res_disp = sorted([sp.simplify(sp.expand((s - ref_p) * (s - ref_m))) for s in sols], key=str)
pr("  Dispersion E^2 = k^2 + (3w^2 - m0^2) +- sqrt((3w^2 - m0^2)^2 + 4 w^2 k^2): Reste", res_disp)
# Lauf 1 brach hier ab bzw. gab Abs(...) und nan aus, weil sympy das Vorzeichen von 3w^2 - m0^2 nicht kannte (k518_out_lauf1_abgebrochen.txt).
# Berichtigt: A = 3 omega^2 - m0^2 als positives Symbol; keine Zahl hing daran.
Apos = sp.symbols("A", positive=True)
ref_pA = k ** 2 + Apos + sp.sqrt(Apos ** 2 + 4 * om ** 2 * k ** 2)
ref_mA = k ** 2 + Apos - sp.sqrt(Apos ** 2 + 4 * om ** 2 * k ** 2)
gap2 = sp.simplify(ref_pA.subs(k, 0)).subs(Apos, A_)
ser_m = sp.series(ref_mA, k, 0, 6).removeO()
cs2 = sp.simplify(ser_m.coeff(k, 2).subs(Apos, A_))
k4 = sp.simplify(ser_m.coeff(k, 4))
pr("  Luecke m_gap^2 =", sp.factor(gap2), "; c_s^2 =", cs2, "; omega_-^2 = c_s^2 k^2 + (", k4, ") k^4 + ... mit A = 3w^2 - m0^2")
# Parametrisierung c_s = tanh eta  <=>  m0^2 = omega^2 (2 - cosh 2 eta)
t = sp.symbols("t", positive=True)  # t = tanh eta = c_s
C = (1 + t ** 2) / (1 - t ** 2)  # cosh 2 eta
xs = sp.symbols("x_s", positive=True)  # x_s = m0^2/omega^2
to_t = lambda ex: sp.simplify(sp.simplify(ex.subs(m0, om * sp.sqrt(xs))).subs(xs, 2 - C))
r1 = sp.simplify(to_t(cs2) - t ** 2)
r2 = sp.simplify(to_t(gap2) - 4 * om ** 2 / (1 - t ** 2))  # (2 w cosh eta)^2
r3 = sp.simplify(to_t(2 * lv2) - 4 * om ** 2 * t ** 2 / (1 - t ** 2))  # (2 w sinh eta)^2
pr("  mit m0^2/w^2 = 2 - cosh 2eta: c_s^2 - tanh^2 = %s; m_gap^2 - (2w cosh eta)^2 = %s; 2 lambda_0 v^2 - (2w sinh eta)^2 = %s" % (r1, r2, r3))
pr("  => (m_gap, sqrt(2 lambda_0) v) = 2 omega (cosh eta, sinh eta);  m_gap^2 - 2 lambda_0 v^2 = 4 omega^2 (fuer jedes eta)")
pr("  skalenfrei m0 = 0: c_s^2 =", cs2.subs(m0, 0), "(Hopf-Wert 1/sqrt3), cosh 2eta = 2")
mW_hopf = mZ * 2 / mp.sqrt(5)
pr("     mit cot theta_W = cosh 2eta = 2 waere m_W = %s GeV (gemessen %s): skalenfrei scheidet aus (z = %s)" % (
    mp.nstr(mW_hopf, 7), mW, mp.nstr((mW_hopf - mW) / sW, 4)))
pr("  Identifikation c_s = beta_sym (gesetzt): m0^2/omega^2 = 2 - gamma_L = %s" % mp.nstr(2 - gL, 10))
pr("     omega = m_gap/(2 cosh eta): mit m_gap = m_H waere omega = %s GeV, m0 = %s GeV" % (
    mp.nstr(mH / (2 * gam), 6), mp.nstr(mH / (2 * gam) * mp.sqrt(2 - gL), 6)))
pr("     sqrt(2 lambda_0) v = m_H beta = %s GeV, also lambda_0 = %s (Standardmodell-Lesart: %s)" % (
    mp.nstr(mH * beta, 6), mp.nstr((mH * beta / vev) ** 2 / 2, 6), mp.nstr((mH / vev) ** 2 / 2, 6)))

# ---------------------------------------------------------------- Teil B2
pr("\nTeil B2 (blind): Landau-Geschwindigkeit, Ablesung aus M, Liste N")


def w_minus(kk, tt):
    A = 2 / (1 - tt ** 2)  # (3 - m0^2/w^2) in Einheiten omega = 1
    return mp.sqrt(kk ** 2 + A - mp.sqrt(A ** 2 + 4 * kk ** 2))


def w_plus(kk, tt):
    A = 2 / (1 - tt ** 2)
    return mp.sqrt(kk ** 2 + A + mp.sqrt(A ** 2 + 4 * kk ** 2))


ks = [mp.mpf(10) ** x for x in mp.linspace(-4, 3, 141)]
ratios = [w_minus(kk, beta) / kk for kk in ks]
pr("  (i) omega_-(k)/k bei beta_sym: k->0: %s, Minimum auf dem Raster: %s (bei k = %s), k = 1000: %s" % (
    mp.nstr(ratios[0], 10), mp.nstr(min(ratios), 10), mp.nstr(ks[ratios.index(min(ratios))], 3), mp.nstr(ratios[-1], 10)))
pr("      Reihe: omega_-^2/k^2 = c_s^2 + (%s) k^2 + ...; Koeffizient positiv, omega_-/k waechst mit k" % k4)
pr("      => Landau-Geschwindigkeit v_L = c_s. Ein Beobachter mit beta_sym = c_s sitzt genau an der Schwelle.")


def Emin(tt, vel=None):
    vel = tt if vel is None else vel
    g = 1 / mp.sqrt(1 - vel ** 2)
    f = lambda kk: g * (w_plus(kk, tt) - vel * kk)
    # Minimum: d w_plus/dk = vel
    k0 = mp.findroot(lambda kk: mp.diff(lambda x: w_plus(x, tt), kk) - vel, 1.0)
    return f(k0), k0


Em, k0 = Emin(beta)
gap_num = 2 * gam
V9 = Em / gap_num
pr("  (ii) schwere Mode fuer den Beobachter mit beta_sym: E'_min = %s omega bei k = %s omega; m_gap = %s omega" % (
    mp.nstr(Em, 12), mp.nstr(k0, 8), mp.nstr(gap_num, 12)))
pr("       V9 = E'_min/m_gap = %s" % mp.nstr(V9, 12))
# geschlossene Form suchen: Vergleich ueber mehrere t
forms_num = {
    "beta": lambda x: x, "beta^2": lambda x: x ** 2, "1-beta^2": lambda x: 1 - x ** 2, "1/beta": lambda x: 1 / x,
    "gamma": lambda x: 1 / mp.sqrt(1 - x ** 2), "gamma^2": lambda x: 1 / (1 - x ** 2), "1/gamma": lambda x: mp.sqrt(1 - x ** 2),
    "gamma_L": lambda x: (1 + x ** 2) / (1 - x ** 2), "1/gamma_L": lambda x: (1 - x ** 2) / (1 + x ** 2),
    "tanh 2eta": lambda x: 2 * x / (1 + x ** 2), "e^eta": lambda x: mp.sqrt((1 + x) / (1 - x)),
    "e^-eta": lambda x: mp.sqrt((1 - x) / (1 + x)), "e^2eta": lambda x: (1 + x) / (1 - x), "e^-2eta": lambda x: (1 - x) / (1 + x),
    "sqrt(1-beta^2/2)": lambda x: mp.sqrt(1 - x ** 2 / 2), "sqrt(gamma_L)": lambda x: mp.sqrt((1 + x ** 2) / (1 - x ** 2)),
}
tests_t = [mp.mpf("0.2"), mp.mpf("0.35"), beta, mp.mpf("0.7")]
v9vals = [Emin(tt)[0] / (2 / mp.sqrt(1 - tt ** 2)) for tt in tests_t]
pr("       V9 fuer t = 0.2, 0.35, beta_sym, 0.7:", [mp.nstr(x, 10) for x in v9vals])
match9 = [n for n, f in forms_num.items() if all(abs(f(tt) - x) < mp.mpf(10) ** -12 for tt, x in zip(tests_t, v9vals))]
pr("       identisch mit einer Form der Liste:", match9 if match9 else "keine")

# Liste N, exakt in t = tanh eta (omega = 1, v^2/2 = 1 als Einheit der Energiedichte)
Kk, Mm, Qq = sp.Integer(1), 2 - C, (C - 1) / 2  # Kinetik, Massenterm, Quartik
rho_s = sp.simplify(Kk + Mm + Qq)
p_s = sp.simplify(Kk - Mm - Qq)
w_s = sp.simplify(p_s / rho_s)
gapsq = 4 / (1 - t ** 2)
mu2 = C - 1  # (omega^2 - m0^2)/omega^2 = lambda_0 v^2 / omega^2
listN = {
    "A1 Kinetik/rho": Kk / rho_s, "A2 Massenterm/rho": Mm / rho_s, "A3 Quartik/rho": Qq / rho_s, "A4 p/rho": w_s,
    "A6 Stroemungsanteil in M": t * (1 + w_s) / (1 + w_s * t ** 2), "A7 (rho-3p)/rho": 1 - 3 * w_s, "A8 p/(rho+p)": p_s / (rho_s + p_s),
    "A9 (w^2-m0^2)/w^2": mu2, "A10 m0^2/w^2": 2 - C, "A11 2 lambda_0 v^2/m_gap^2 [nicht blind]": 2 * mu2 / gapsq,
    "V1 m_gap/omega": sp.sqrt(gapsq), "V2 m_gap/sqrt(w^2-m0^2)": sp.sqrt(gapsq / mu2), "V3 m_gap/(sqrt(2 lambda_0) v) [nicht blind]": sp.sqrt(gapsq / (2 * mu2)),
    "V4 omega/sqrt(w^2-m0^2)": 1 / sp.sqrt(mu2), "V5 rho'/rho in M": (1 + w_s * t ** 2) / (1 - t ** 2), "V6 n'/n": 1 / sp.sqrt(1 - t ** 2),
    "V7 (rho+p)/(rho-p)": (rho_s + p_s) / (rho_s - p_s), "V8 rho/p": 1 / w_s, "V10 d omega_+^2/dk^2 (k=0) [nicht blind]": 1 + 2 / (1 + C),
    "V11 w^2/(w^2-m0^2)": 1 / mu2,
}
forms_sym = {
    "beta": t, "beta^2": t ** 2, "1-beta^2": 1 - t ** 2, "1/beta": 1 / t, "gamma": 1 / sp.sqrt(1 - t ** 2), "gamma^2": 1 / (1 - t ** 2),
    "1/gamma": sp.sqrt(1 - t ** 2), "gamma_L": C, "1/gamma_L": 1 / C, "tanh 2eta": 2 * t / (1 + t ** 2),
    "e^eta": sp.sqrt((1 + t) / (1 - t)), "e^-eta": sp.sqrt((1 - t) / (1 + t)), "e^2eta": (1 + t) / (1 - t), "e^-2eta": (1 - t) / (1 + t),
}
pr("  (iii) Liste N (c_s = tanh eta = beta; exakte Form, Wert bei beta_sym, identische Formen)")
hitsN = {}
tb = sp.Float(str(beta), 20)
for name, ex in listN.items():
    exs = sp.simplify(ex)
    val = sp.N(exs.subs(t, tb), 10)
    ident = []
    for fn, fx in forms_sym.items():
        d = sp.simplify(exs - fx)
        if d == 0 or all(abs(sp.N((exs - fx).subs(t, tv), 30)) < 1e-25 for tv in (sp.Rational(1, 5), sp.Rational(7, 20), sp.Rational(7, 10))):
            ident.append(fn)
    # weitere einfache Vielfache
    extra = []
    for fn, fx in forms_sym.items():
        for mult, mn in ((2, "2*"), (sp.sqrt(2), "sqrt2*"), (sp.Rational(1, 2), "1/2*")):
            if all(abs(sp.N((exs - mult * fx).subs(t, tv), 30)) < 1e-25 for tv in (sp.Rational(1, 5), sp.Rational(7, 20), sp.Rational(7, 10))):
                extra.append(mn + fn)
    hitsN[name] = ident
    pr("    %-44s = %-28s = %-12s %s%s" % (name, sp.sstr(sp.factor(exs)), sp.sstr(val), ("== " + ", ".join(ident)) if ident else "",
                                         ("  (" + ", ".join(extra) + ")") if extra else ""))
pr("    V9 E'_min/m_gap (numerisch)                  = %s   %s" % (mp.nstr(V9, 10), ("== " + ", ".join(match9)) if match9 else ""))
anteil_b2 = [n for n, i in hitsN.items() if n.startswith("A") and not n.startswith("A11") and "beta^2" in i]
verh_gL = [n for n, i in hitsN.items() if n.startswith("V") and "gamma_L" in i]
pr("  H301b: Anteile == beta^2 (ausser A11): %s;  Verhaeltnisse == gamma_L: %s" % (anteil_b2 or "keine", verh_gL or "keine"))
pr("  H301b erfuellt (Form):", bool(anteil_b2) and bool(verh_gL))

# ---------------------------------------------------------------- Teil B3
pr("\nTeil B3 (nicht blind, Folgerungen des Spielzeugmodells)")
pr("  kubischer Term des Potentials: lambda_0 v h^3; Standardmodell bei gleichem m_H, v: (m_H^2/2v) h^3")
pr("  kappa_lambda (naiv, statisch) = 2 lambda_0 v^2/m_gap^2 = beta^2 = %s" % mp.nstr(beta ** 2, 8))
pr("  schwere Mode: omega_+^2 = m_gap^2 + (2 - beta^2) k^2 + ...; Koeffizient %s statt 1 (Lorentz-Verletzung der Ordnung 1)" % mp.nstr(2 - beta ** 2, 8))
kk = mp.mpf(1000) / (mH / (2 * gam))  # k = 1 TeV in Einheiten omega
Eexact = w_plus(kk, beta) * (mH / (2 * gam))
pr("  Beispiel k = 1000 GeV (m_gap = m_H): E = %s GeV gegen sqrt(k^2 + m_H^2) = %s GeV (Unterschied %s GeV)" % (
    mp.nstr(Eexact, 8), mp.nstr(mp.sqrt(1000 ** 2 + mH ** 2), 8), mp.nstr(Eexact - mp.sqrt(1000 ** 2 + mH ** 2), 5)))

# ---------------------------------------------------------------- Zaehlung der Parameter (H301a)
pr("\nH301a: Zaehlung der Eingaben und Ausgaben (Rang der Jacobi-Matrix)")
x_, l_ = sp.symbols("x lambda_0", positive=True)  # x = m0^2/omega^2
outK = sp.Matrix([(1 - x_) / (3 - x_), (6 - 2 * x_) * l_ / (1 - x_)])  # c_s^2, m_gap^2/v^2
JK = outK.jacobian([x_, l_])
pr("  Modell K, dimensionslos: (m0^2/w^2, lambda_0) -> (c_s^2, m_gap^2/v^2): Rang", JK.rank(), "; det =", sp.factor(JK.det()))
pr("     c_s = beta legt m0^2/w^2 fest; m_gap/v = sqrt(2 lambda_0)/beta haengt weiter an lambda_0.")
g_, gp_, lam_, gl_ = sp.symbols("g gprime lambda gamma_L", positive=True)
outG = sp.Matrix([sp.sqrt(2 * lam_ * gl_) * 2 / sp.sqrt(g_ ** 2 + gp_ ** 2), g_ / sp.sqrt(g_ ** 2 + gp_ ** 2)])  # m_H/m_Z, m_W/m_Z
JG = outG.jacobian([lam_, g_, gp_])
pr("  Mechanismus G: (lambda, g, g') -> (m_H/m_Z, m_W/m_Z): Rang", JG.rank(), "; m_H/m_Z haengt an lambda, das sonst nirgends vorkommt.")
pr("  H301a erfuellt: False (kein Mechanismus legt ein Higgs-Verhaeltnis ohne Urrelation fest)")

# ---------------------------------------------------------------- Teil C, D
pr("\nTeil C/D: zwoelf Vorhersagen fuer m_H (Fenster +-1,0 %% um %s GeV: [%s; %s])" % (mH, mp.nstr(mH * mp.mpf("0.99"), 6), mp.nstr(mH * mp.mpf("1.01"), 6)))
bare = {"R1 m_Z": mZ, "R2 m_W": mW, "R3 sqrt2 m_W": mp.sqrt(2) * mW, "R4 2 m_W": 2 * mW}
mech = {"K-Ruhe (1/beta)": 1 / beta, "K-aus-M (V9/beta)": V9 / beta, "G (sqrt gamma_L)": mp.sqrt(gL)}
nhit = 0
for mn, f in mech.items():
    for bn, m0v in bare.items():
        pred = f * m0v
        rel = (pred / mH - 1) * 100
        hit = abs(rel) <= 1
        nhit += hit
        pr("  %-20s x %-14s: m_H = %9s GeV  (%+7.2f %%, z = %+8.1f)%s" % (mn, bn, mp.nstr(pred, 7), float(rel), float((pred - mH) / sH), "  TREFFER" if hit else ""))
pr("  Treffer im Fenster:", nhit)

# ---------------------------------------------------------------- Teil E
pr("\nTeil E: Zufallskontrolle")
rng = np.random.default_rng(301)
bs = rng.uniform(0.30, 0.80, 200000)
# V9 als Funktion von beta' auf einem Raster, dann Interpolation
grid = np.linspace(0.30, 0.80, 251)
mp.mp.dps = 20
v9grid = np.array([float(Emin(mp.mpf(float(x)))[0] / (2 / mp.sqrt(1 - mp.mpf(float(x)) ** 2))) for x in grid])
mp.mp.dps = 30
v9 = np.interp(bs, grid, v9grid)
gLs = (1 + bs ** 2) / (1 - bs ** 2)
facs = np.stack([1 / bs, v9 / bs, np.sqrt(gLs)])
bares = np.array([float(x) for x in bare.values()])
preds = facs[:, None, :] * bares[None, :, None]  # 3 x 4 x N
hits = np.abs(preds / float(mH) - 1) <= 0.01
any_hit = hits.reshape(12, -1).any(axis=0)
pr("  E1: Anteil der beta' in [0,30; 0,80] mit mindestens einem Treffer unter den zwoelf: %.4f" % any_hit.mean())
pr("      je Kandidat:", ["%.4f" % x for x in hits.reshape(12, -1).mean(axis=1)])


def forms16(x):
    et = np.arctanh(x)
    gl = (1 + x ** 2) / (1 - x ** 2)
    return np.stack([x, x ** 2, 1 - x ** 2, 1 / np.sqrt(1 - x ** 2), 1 / (1 - x ** 2), gl, np.sqrt(gl), 2 * x / (1 + x ** 2), et, np.exp(et),
                     np.exp(2 * et), 2 - x ** 2, 1 + x ** 2, gl - 1, np.sinh(et), np.sinh(2 * et)])


names16 = ["beta", "beta^2", "1-beta^2", "gamma", "gamma^2", "gamma_L", "sqrt gamma_L", "tanh 2eta", "eta", "e^eta", "e^2eta", "2-beta^2",
           "1+beta^2", "gamma_L-1", "sinh eta", "sinh 2eta"]


def count_hits(x):
    F = forms16(x)
    F2 = np.concatenate([F, 1 / F])  # 32 x N
    pr_ = F2[:, None, :] * bares[None, :, None]
    return (np.abs(pr_ / float(mH) - 1) <= 0.01)


H0 = count_hits(np.array([float(beta)]))[:, :, 0]
names32 = names16 + ["1/(" + n + ")" for n in names16]
obs = [(names32[i], list(bare.keys())[j], float(forms16(np.array([float(beta)]))[i % 16, 0] ** (1 if i < 16 else -1) * bares[j])) for i, j in zip(*np.nonzero(H0))]
pr("  E2: Katalog 16 Formen x {f, 1/f} x 4 Urrelationen = 128 Kandidaten; Treffer bei beta_sym: %d" % len(obs))
for o in obs:
    pr("      %s x %s = %.3f GeV (%+.2f %%)" % (o[0], o[1], o[2], (o[2] / float(mH) - 1) * 100))
Hn = count_hits(bs).reshape(128, -1).sum(axis=0)
pr("      ueber beta': mittlere Trefferzahl %.3f; P(Treffer >= %d) = %.4f; P(Treffer >= 1) = %.4f" % (
    Hn.mean(), len(obs), (Hn >= len(obs)).mean(), (Hn >= 1).mean()))

# E3
vals = set()
bases = {"e": mp.e, "pi": mp.pi, "2": mp.mpf(2), "3": mp.mpf(3), "ln2": mp.log(2)}
for bn_, bv in bases.items():
    for pw in (mp.mpf(1) / 2, 1, 2, 3):
        for sg in (1, -1):
            for cn, cv in (("1", 1), ("2", 2), ("3", 3), ("1/2", mp.mpf(1) / 2), ("1/3", mp.mpf(1) / 3)):
                val = cv * bv ** (sg * pw)
                if mp.mpf("0.10") <= val <= mp.mpf("0.20"):
                    vals.add((mp.nstr(val, 12), "%s*%s^(%s)" % (cn, bn_, mp.nstr(sg * pw, 3))))
target = 2 - gL
rel = abs(mp.e ** -2 / target - 1)
uniq = sorted({float(vv[0]) for vv in vals})
pr("  E3 (ohne Kriterium): 2 - gamma_L = %s, e^-2 = %s, relativer Abstand %s" % (mp.nstr(target, 10), mp.nstr(mp.e ** -2, 10), mp.nstr(rel, 3)))
pr("      Ausdruecke c*b^p der festen Liste in [0,10; 0,20]: %d verschiedene Werte" % len(uniq))
exp_hits = len(uniq) * 2 * float(rel) * float(target) / 0.10
pr("      erwartete Zufallstreffer bei dieser Genauigkeit: %.4f (Liste klein; Messfenster von beta_sym erlaubt nur +-1,2 %% in 2 - gamma_L)" % exp_hits)
lo, hi = mp.mpf("0.549074"), mp.mpf("0.549784")
pr("      Fenster der W-Masse fuer beta: 2 - gamma_L in [%s; %s]; Treffer der Liste in diesem Fenster: %d" % (
    mp.nstr(2 - (1 + hi ** 2) / (1 - hi ** 2), 6), mp.nstr(2 - (1 + lo ** 2) / (1 - lo ** 2), 6),
    sum(1 for u in uniq if float(2 - (1 + hi ** 2) / (1 - hi ** 2)) <= u <= float(2 - (1 + lo ** 2) / (1 - lo ** 2)))))
b_e2 = mp.sqrt((1 - mp.e ** -2) / (3 - mp.e ** -2))
pr("      beta zu gamma_L = 2 - e^-2: %s (Zaehlpostulat %s)" % (mp.nstr(b_e2, 10), mp.nstr(beta, 10)))

# ---------------------------------------------------------------- Urteil
pr("\nUrteil nach Vorab-Regel")
pr("  H301a (Higgs-Zahl ohne neue Eingabe): nicht erfuellt")
pr("  H301a' (Zahlentreffer mit Urrelation, Fenster und E1 < 0,05): Treffer %d, E1 = %.4f -> %s" % (
    nhit, any_hit.mean(), "erfuellt" if (nhit > 0 and any_hit.mean() < 0.05) else "nicht erfuellt"))
pr("  H301b (zweite Uebersetzung, Form): %s" % ("erfuellt" if (anteil_b2 and verh_gL) else "nicht erfuellt"))

with open(os.path.join(HERE, "k518_out.txt"), "w") as fh:
    fh.write(buf.getvalue())
