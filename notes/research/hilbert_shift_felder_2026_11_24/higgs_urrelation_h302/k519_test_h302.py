#!/usr/bin/env python3
"""k519 (H302): Grund und Schleifenpruefung fuer m_H = sqrt(gamma_L) m_Z.
Vorab-Notiz: Vorab_H302_Higgs_Urrelation.md. Aufruf ohne Argumente; schreibt k519_out.txt neben das Skript."""
import io
import os

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
buf = io.StringIO()


def pr(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    buf.write(s + "\n")


mp.mp.dps = 30
gL = float(mp.findroot(lambda g: mp.nsum(lambda k: 2 ** (1 - g * mp.sqrt(k * (k + 2) / 3)), [1, mp.inf]) - 1, 1.86))
MZ, MW, MH, sH, MT, sT, AS, V = 91.1880, 80.3692, 125.20, 0.11, 172.57, 0.29, 0.1180, 246.2196
pr("k519 / H302: Urrelation lambda0 = (g0^2 + g'0^2)/8 und Schleifen")
pr("=" * 78)
pr("gamma_L = %.10f; sqrt(gamma_L) M_Z = %.4f GeV (Baumniveau, H301)" % (gL, np.sqrt(gL) * MZ))

# ------------------------------------------------------------ Teil A
pr("\nTeil A1: Quartik aus dem Quadrat der Eichladungen (exakt)")
g, gp = sp.symbols("g gprime", positive=True)
p1, p2, p3, p4 = sp.symbols("p1:5", real=True)
Phi = sp.Matrix([p1 + sp.I * p2, p3 + sp.I * p4])
sig = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])]
n2 = (Phi.H * Phi)[0]
VD = sp.Rational(1, 2) * sum((g * (Phi.H * (s / 2) * Phi)[0]) ** 2 for s in sig) + sp.Rational(1, 2) * (gp * n2 / 2) ** 2
pr("  V_D - (g^2 + g'^2)/8 |Phi|^4 =", sp.simplify(sp.expand(VD - (g ** 2 + gp ** 2) / 8 * n2 ** 2)))

pr("\nTeil A2: Kandidaten des Bestands")
A, B, eta_, mu = sp.symbols("A B eta mu", positive=True)
Vhc = eta_ * (B - mu ** 2 * A) ** 2
s_ = sp.symbols("s", positive=True)
pr("  (a) HC-Potential eta (B - mu^2 A)^2 laengs der flachen Richtung B = mu^2 A, A = s:", sp.simplify(Vhc.subs({B: mu ** 2 * s_, A: s_})),
   " -> Quartik 0, nicht (g^2+g'^2)/8")
# Lauf 1 zeigte hier "A0 = []" (A0 als positives Symbol, Loesung 0 ausgeschlossen) und die Grenzen von mu_0 in vertauschter Reihenfolge
# (k519_out_lauf1_anzeige.txt); nur die Anzeige ist berichtigt, keine Zahl hat sich geaendert.
q, n0, f = sp.symbols("q n0 f", positive=True)
A0 = sp.symbols("A0", real=True)
L0 = g ** 2 * q ** 2 * A0 ** 2 * f ** 2  # statisches Feld |Phi| = f, nur A0
pr("  (b) Modell K mit geeichter Phase, statisch: L = g^2 q^2 A0^2 f^2 -> A0 =", sp.solve(sp.diff(L0, A0), A0), ", V_eff = 0")
L1 = L0 - g * n0 * A0
a0 = sp.solve(sp.diff(L1, A0), A0)[0]
pr("      mit neutralisierender Ladung n0: A0 =", a0, ", V_eff = -L =", sp.simplify(-L1.subs(A0, a0)), " (~ 1/f^2, keine Quartik)")
lam0, K, P = sp.symbols("lambda0 K P", positive=True)
pr("  (c) Gewichts-Abbildung: lambda = P lambda0/K^2; aus lambda0 = 0 folgt lambda =", (P * lam0 / K ** 2).subs(lam0, 0))
pr("  (d) W2: mu und lambda sind Eingaben (keine Rechnung)")
pr("  H302a erfuellt: False")


# ------------------------------------------------------------ Teil B
def start(mh, mt=MT, als=AS):
    lam = 0.12604 + 0.00206 * (mh - 125.15) - 0.00004 * (mt - 173.34)
    yt = 0.93690 + 0.00556 * (mt - 173.34) - 0.00042 * (als - 0.1184) / 0.0007
    g2 = 0.64779 + 0.00004 * (mt - 173.34) + 0.00011 * (MW - 80.384) / 0.014
    gY = 0.35830 + 0.00011 * (mt - 173.34) - 0.00020 * (MW - 80.384) / 0.014
    g3 = 1.1666 + 0.00314 * (als - 0.1184) / 0.0007 - 0.00046 * (mt - 173.34)
    return np.array([gY, g2, g3, yt, lam])


def beta(t, y, two):
    gY, g2, g3, yt, lam = y
    k = 1 / (16 * np.pi ** 2)
    bl = 24 * lam ** 2 + 12 * lam * yt ** 2 - 6 * yt ** 4 - 3 * lam * (3 * g2 ** 2 + gY ** 2) + 0.375 * (2 * g2 ** 4 + (g2 ** 2 + gY ** 2) ** 2)
    if two:
        bl += k * (30 * yt ** 6 - 32 * g3 ** 2 * yt ** 4 - 3 * lam * yt ** 4 - 144 * lam ** 2 * yt ** 2 - 312 * lam ** 3 + 80 * lam * g3 ** 2 * yt ** 2)
    return [k * 41 / 6 * gY ** 3, -k * 19 / 6 * g2 ** 3, -k * 7 * g3 ** 3,
            k * yt * (4.5 * yt ** 2 - 8 * g3 ** 2 - 2.25 * g2 ** 2 - 17 / 12 * gY ** 2), k * bl]


def run(mu_, mh, mt=MT, two=False):
    y0 = start(mh, mt)
    if abs(mu_ - mt) < 1e-12:
        return y0
    sol = solve_ivp(beta, [0, np.log(mu_ / mt)], y0, args=(two,), rtol=1e-11, atol=1e-13)
    return sol.y[:, -1]


def resid(mu_, mh, gam=gL, mt=MT, two=False):
    gY, g2, g3, yt, lam = run(mu_, mh, mt, two)
    return lam - gam * (g2 ** 2 + gY ** 2) / 8


pr("\nTeil B: Schleifen (MS-bar, Startwerte bei mu = M_t nach Buttazzo et al.)")
y0 = start(MH)
pr("  Startwerte bei M_t = %.2f: g_Y %.5f, g_2 %.5f, g_3 %.5f, y_t %.5f, lambda %.5f" % (MT, *y0))
# Kontrolle: hin und zurueck
yz = run(MZ, MH)
back = solve_ivp(beta, [np.log(MZ / MT), 0], yz, args=(False,), rtol=1e-11, atol=1e-13).y[:, -1]
pr("  Kontrolle hin und zurueck (M_t -> M_Z -> M_t): groesste Abweichung %.2e" % np.max(np.abs(back - y0)))
pr("  Kopplungen bei M_Z (eine Schleife): g_Y %.5f, g_2 %.5f, y_t %.5f, lambda %.5f" % (yz[0], yz[1], yz[3], yz[4]))
for two in (False, True):
    mu0 = brentq(lambda m: resid(m, MH, two=two), 60, 400)
    pr("  B1 (%s): Relation exakt bei mu_0 = %.2f GeV" % ("mit fuehrenden Zwei-Schleifen-Termen" if two else "eine Schleife", mu0))
mu0 = brentq(lambda m: resid(m, MH), 60, 400)
for dm, lab in ((sT, "M_t + 0,29"), (-sT, "M_t - 0,29")):
    pr("      %s: mu_0 = %.2f GeV" % (lab, brentq(lambda m: resid(m, MH, mt=MT + dm), 60, 400)))
pr("      mit dem Fehler des Startwerts von lambda (+-0,0003): mu_0 in [%.1f; %.1f] GeV" % (
    brentq(lambda m: resid(m, MH) - 0.0003, 60, 400), brentq(lambda m: resid(m, MH) + 0.0003, 60, 400)))
pr("  B2: vorhergesagte Polmasse M_h, wenn die Relation am Massstab mu* gilt")
scales = {"M_Z": MZ, "M_W": MW, "M_h": MH, "M_t": MT, "v": V}
preds = {}
for nme, sc in scales.items():
    p1_ = brentq(lambda mh: resid(sc, mh), 90, 160)
    p2_ = brentq(lambda mh: resid(sc, mh, two=True), 90, 160)
    preds[nme] = p1_
    gY, g2, g3, yt, lam = run(sc, MH)
    pr("    mu* = %-4s (%7.3f GeV): M_h = %.2f GeV (%+.2f GeV; mit Zwei-Schleifen-Termen %.2f); noetiges lambda0/(g0^2+g'0^2) = %.5f statt 0,125" % (
        nme, sc, p1_, p1_ - MH, p2_, lam / gL / (g2 ** 2 + gY ** 2)))
okb = abs(preds["M_Z"] - MH) <= 0.6
pr("  H302b (Hauptmassstab M_Z, Fenster +-0,6 GeV): Abweichung %+.2f GeV -> %s" % (preds["M_Z"] - MH, "erfuellt" if okb else "nicht erfuellt"))
pr("  Spanne der Vorhersage ueber die Liste: %.2f bis %.2f GeV" % (min(preds.values()), max(preds.values())))

pr("\nTeil B3 (blind): Zufallskontrolle")
rng = np.random.default_rng(302)
bs = rng.uniform(0.30, 0.80, 20000)
gs = (1 + bs ** 2) / (1 - bs ** 2)
# resid ist monoton in gamma; Grenzen einmal bestimmen
def gam_exact(mu_):
    gY, g2, g3, yt, lam = run(mu_, MH)
    return 8 * lam / (g2 ** 2 + gY ** 2)
gW, gV, gZ, gT = gam_exact(MW), gam_exact(V), gam_exact(MZ), gam_exact(MT)
lo, hi = min(gW, gV), max(gW, gV)
pr("  gamma', fuer das die Relation exakt gilt: bei M_W %.4f, M_Z %.4f, M_t %.4f, v %.4f (gamma_L = %.4f)" % (gW, gZ, gT, gV, gL))
frac = np.mean((gs >= lo) & (gs <= hi))
pr("  Anteil der beta' in [0,30; 0,80] mit mu_0 in [M_W; v]: %.4f" % frac)
bl_, bh_ = np.sqrt((lo - 1) / (lo + 1)), np.sqrt((hi - 1) / (hi + 1))
pr("  entspricht beta' in [%.4f; %.4f]; Fenster der W-Masse fuer beta_sym: [0,549074; 0,549784]" % (bl_, bh_))

pr("\nUrteil nach Vorab-Regel")
pr("  H302a (Grund im Bestand): nicht erfuellt")
pr("  H302b (Schleifen am Hauptmassstab): %s" % ("erfuellt" if okb else "nicht erfuellt"))
open(os.path.join(HERE, "k519_out.txt"), "w").write(buf.getvalue())
