"""k751: H520, Verhaeltnis zweier Barbero-Immirzi-Werte als Lorentz-Faktor (Vorab_H520.md, Commit 1cc2bdec).

Teil a: Signatur der Matrix exp|x_i - x_j| (x = ln gamma) fuer den Katalog aus H518 samt ABCK.
Teil b: paarvertraegliche Gesetze auf einer Linie (Doppler, Ruhesystem) fuer DL/ABCK.
Teil c: Boost der Punktierung in der SL(2,C)-Hauptreihe (k, rho) wie k236; Zaehlung c1 und Mittelwert c2.
"""
import numpy as np
from mpmath import mp, mpf, exp, sqrt, findroot, log, pi, nsum, inf
from scipy.linalg import expm
from scipy.optimize import brentq

mp.dps = 30
BETA = 0.5494056
ETA = float(np.arctanh(BETA))
WIN = 3.5e-4


def gamma_rule(area, weight, spins="all"):
    def Z(g):
        if spins == "half":
            return weight(mpf(1) / 2) * exp(-2 * pi * g * area(mpf(1) / 2)) - 1
        return nsum(lambda n: weight(n / 2) * exp(-2 * pi * g * area(n / 2)), [1, inf]) - 1
    return findroot(Z, (mpf("0.05"), mpf("0.6")), solver="anderson")


cas = lambda j: sqrt(j * (j + 1))
lin = lambda j: j + mpf(1) / 2
cat = {
    "ABCK": gamma_rule(cas, lambda j: 2, "half"),
    "E1": gamma_rule(lin, lambda j: 1),
    "S1": gamma_rule(cas, lambda j: 1),
    "E2": gamma_rule(lin, lambda j: 2),
    "S2=DL": gamma_rule(cas, lambda j: 2),
    "E3": gamma_rule(lin, lambda j: 2 * j + 1),
    "S3": gamma_rule(cas, lambda j: 2 * j + 1),
}
print("== Kontrolle")
gA, gD = cat["ABCK"], cat["S2=DL"]
print("gamma_ABCK =", mp.nstr(gA, 12), " ln2/(pi sqrt3) =", mp.nstr(log(2) / (pi * sqrt(3)), 12))
print("gamma_DL   =", mp.nstr(gD, 12), " gamma_L =", mp.nstr(gD / gA, 12), " cosh(2 eta_sym) =", f"{np.cosh(2*ETA):.9f}")

print("\n== Teil a: Signatur von M_ij = exp|x_i - x_j| = max(g_i/g_j, g_j/g_i)")
names = sorted(cat, key=lambda k: cat[k])
g = np.array([float(cat[k]) for k in names])
print("Reihenfolge:", ", ".join(f"{k} {v:.6f}" for k, v in zip(names, g)))
for n in range(2, len(g) + 1):
    M = np.maximum.outer(g[:n], g[:n]) / np.minimum.outer(g[:n], g[:n])
    ev = np.linalg.eigvalsh(M)
    a = g[1:n] / g[:n - 1]
    pred = (-1) ** (n - 1) * np.prod(a ** 2 - 1)
    print(f"n={n}: Signatur (+{(ev > 0).sum()}, -{(ev < 0).sum()}), det = {np.linalg.det(M):+.6e}, Formel = {pred:+.6e},"
          f" kleinster |EW| = {abs(ev).min():.3e}")
print("drei Frames auf einer Linie: cosh(a+b) - cosh a cosh b = sinh a sinh b; Beispiel a=b=eta_sym:",
      f"{np.sinh(ETA)**2:.6f} (> 0)")
print("drei Frames, mittlerer sieht die anderen unter Winkel w: g13 = g12 g23 (1 - v12 v23 cos w); = g12 g23 nur bei w = 90 Grad")

print("\n== Teil b: paarvertraegliche Gesetze auf einer Linie, Paar DL/ABCK, Fenster |beta - 0,5494056| <= 3,5e-4")
gL = float(gD / gA)
rows = [
    ("b1 Doppler kappa=1, Abstand eta (R-M)", np.tanh(np.log(gL))),
    ("b1 Doppler kappa=1, Abstand 2 eta (M-Mbar)", np.tanh(np.log(gL) / 2)),
    ("b1 Doppler kappa=2, Abstand eta", np.tanh(np.log(gL) / 2)),
    ("b1 Doppler kappa=2, Abstand 2 eta", np.tanh(np.log(gL) / 4)),
    ("b2 Ruhesystem, T bei eta + i pi/2 (coth eta)", 1 / gL),
    ("(V2 aus H518) cosh eta", np.sqrt(1 - 1 / gL ** 2)),
    ("(V1, Setzung) cosh 2 eta", np.tanh(np.arccosh(gL) / 2)),
]
for name, b in rows:
    print(f"{name:48s} beta = {b:.7f}  Abstand {b - BETA:+.2e}  {'IM FENSTER' if abs(b - BETA) <= WIN else 'ausserhalb'}")

print("\n== Teil c: Boost der Punktierung |k, +k> in der Hauptreihe (k, rho)")


def k3_block(k, rho, m, jmax):
    js = np.arange(k, jmax + 1e-9, 1.0)
    n = len(js)
    K = np.zeros((n, n), complex)
    for a, j in enumerate(js):
        K[a, a] = k * rho * m / (j * (j + 1))
        if a + 1 < n:
            jp = j + 1
            alpha = 1j / jp * np.sqrt((jp ** 2 - k ** 2) * (jp ** 2 + rho ** 2) / (4 * jp ** 2 - 1))
            K[a + 1, a] = -alpha * np.sqrt(jp ** 2 - m ** 2)
            K[a, a + 1] = np.conj(K[a + 1, a])
    return js, K


def pops(k, rho, eta, extra=60):
    js, K = k3_block(k, rho, k, k + extra)
    U = expm(-1j * eta * K)
    return js, abs(U[:, 0]) ** 2


def gamma_c1(k, eta, rhof, extra=60):
    def F(gm):
        js, P = pops(k, rhof(gm, k), eta, extra)
        return 2 * np.sum(P * np.exp(-2 * np.pi * gm * np.sqrt(js * (js + 1)))) - 1
    return brentq(F, 1e-4, 1.0, xtol=1e-13)


etas = [0.0, 0.2, 0.4, ETA, 1.0, 2 * ETA, 1.5]
worst = {}
for label, rhof in (("rho = gamma(k+1)", lambda gm, k: gm * (k + 1)), ("rho = gamma k", lambda gm, k: gm * k)):
    print(f"\n-- {label}")
    print(" k    eta     gamma_k(eta)  q1=g(0)/g(eta)   q2=<a>/a_k   cosh eta   cosh 2eta   e^eta    sumP-1    Abschn.")
    for k in (0.5, 1.0, 1.5):
        g0 = np.log(2) / (2 * np.pi * np.sqrt(k * (k + 1)))
        for eta in etas:
            gk = gamma_c1(k, eta, rhof)
            gk2 = gamma_c1(k, eta, rhof, 120)
            js, P = pops(k, rhof(g0, k), eta)
            q1 = g0 / gk
            q2 = np.sum(P * np.sqrt(js * (js + 1))) / np.sqrt(k * (k + 1))
            print(f"{k:3.1f}  {eta:6.4f}  {gk:.9f}   {q1:.7f}      {q2:.7f}   {np.cosh(eta):.6f}  {np.cosh(2*eta):.6f}  {np.exp(eta):.6f}"
                  f"  {P.sum()-1:+.1e}  {abs(gk-gk2):.1e}")
            if eta > 0:
                for qn, q in (("q1", q1), ("q2", q2), ("1/q1", 1 / q1), ("1/q2", 1 / q2)):
                    for fn, f in (("cosh eta", np.cosh(eta)), ("cosh 2eta", np.cosh(2 * eta))):
                        key = (label, qn, fn, k)
                        worst[key] = max(worst.get(key, 0), abs(q / f - 1))
print("\n-- K3: groesste relative Abweichung ueber das eta-Gitter (Schranke 1e-3)")
hit = {}
for (label, qn, fn, k), w in sorted(worst.items()):
    if qn in ("q1", "q2"):
        print(f"{label:18s} {qn:3s} gegen {fn:9s} k={k:3.1f}: {w:.4f}  {'ERFUELLT' if w <= 1e-3 else 'nicht erfuellt'}")
    hit[(label, qn, fn)] = hit.get((label, qn, fn), 0) + (w <= 1e-3)
print("Kehrwerte 1/q1, 1/q2: kleinste groesste Abweichung =",
      f"{min(w for (l, qn, fn, k), w in worst.items() if qn.startswith('1/')):.4f}")
best = max(hit.values())
print("K3:", "LORENTZ-GESETZ" if best == 3 else ("TEILWEISE" if best == 1 else "NICHT ERFUELLT"))
