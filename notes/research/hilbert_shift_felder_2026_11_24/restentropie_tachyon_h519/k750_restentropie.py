#!/usr/bin/env python3
"""k750: H519 Restentropie der S2-Leiter und Tachyon-Sektor; Teil B zwei Horizonte.
Aufruf: python3 k750_restentropie.py > k750_out.txt"""
import numpy as np
from mpmath import mp, mpf, sqrt, exp, log, findroot, nsum, inf, pi, tanh, cosh, atanh

mp.dps = 30
a = lambda j: sqrt(j * (j + 1))

def Z(x, jmin=1, nmax=None):
    # n = 2j
    if nmax is None:
        nmax = 600  # Rest < 1e-100 fuer x > 0.8
    return sum(2 * exp(-x * a(mpf(n) / 2)) for n in range(jmin, nmax + 1))

def moments(x, nmax=400):
    ns = range(1, nmax + 1)
    w = [2 * exp(-x * a(mpf(n) / 2)) for n in ns]
    z = sum(w)
    p = [wi / z for wi in w]
    am = sum(pi_ * a(mpf(n) / 2) for pi_, n in zip(p, ns))
    H = -sum(pi_ * log(pi_) for pi_ in p if pi_ > 0)
    s = log(z) + x * am
    return z, p, am, H, s

W = mpf('8.5e-4')
def hit(v, t):
    return abs(v / t - 1) <= W

print("== Grundzahlen")
xM = findroot(lambda x: Z(x) - 1, mpf('1.5'))
xT = log(2) / a(mpf(1) / 2)
gM, gT = xM / (2 * pi), xT / (2 * pi)
gL = gM / gT
beta = sqrt((gL - 1) / (gL + 1))
print("x_M =", xM, " gamma_M =", gM)
print("x_T =", xT, " gamma_T =", gT)
print("gamma_L =", gL, " beta_sym =", beta)

print("\n== K1 Identitaet: sigma(x) = s/<a> fuer x -> unendlich")
for x in [xM, 3, 6, 12, 24, 48]:
    z, p, am, H, s = moments(mpf(x))
    print(f"x = {float(x):8.4f}  Z = {float(z):.6e}  s = {float(s):.10f}  <a> = {float(am):.10f}  sigma = {float(s/am):.12f}  sigma/x_T = {float(s/am/xT):.12f}")
z, p, am, H, s = moments(xM)
print("am Zaehlpunkt: sigma(x_M)/x_M - 1 =", s / am / xM - 1)
print("gamma_L = sigma(x_M)/sigma(inf) =", (s / am) / xT)
# H oben ist die Entropie der Stufenverteilung p_j (Stufe traegt 2 Zustaende): s = H_stufen + ln 2
Hst = -sum(pj * log(pj) for pj in p)
print("  s =", s, "  H_Stufen + ln 2 =", Hst + log(2), "  Differenz =", s - Hst - log(2))

print("\n== K2a Register-Temperatur (Gewichte der Achse b_S, H297)")
pp = 1 / (1 + beta**2)
frames = {"R": (mpf(1), mpf(0)), "M": (pp, 1 - pp), "P": (mpf(1) / 2, mpf(1) / 2), "T": (1 - pp, pp)}
for k, (u, v) in frames.items():
    if v == 0:
        print(f"{k}: Gewichte 1 : 0, Delta/Theta = +unendlich (Theta = 0+)")
    else:
        print(f"{k}: Gewichte {float(u):.6f} : {float(v):.6f}, Delta/Theta = ln(p+/p-) = {float(log(u/v)):+.6f}")
print("  Theta = 0 (eingefroren) liegt bei R; T hat Delta/Theta = -(M), also negative Temperatur (Besetzungsumkehr).")

print("\n== K2b Buendel-Modell (op1_entropy_count) fuer M und T")
for name in ["M", "T"]:
    u, v = frames[name]
    for j2 in [1, 2, 4, 10, 20]:
        w = [u**k * v**(j2 - k) for k in range(j2 + 1)]
        n = sum(w); w = [wi / n for wi in w]
        Hs = -sum(wi * log(wi) for wi in w)
        print(f"{name} j = {j2/2:4.1f}: exp(H) = {float(exp(Hs)):.6f}  Beteiligung = {float(1/sum(wi**2 for wi in w)):.6f}  groesstes Gewicht bei m = {'+j' if w[-1] > w[0] else '-j'}")
print("  Grenzwert Beteiligung (1+x)/(1-x), x = beta^2:", (1 + beta**2) / (1 - beta**2), " = gamma_L")

print("\n== K2d Temperatur-Umkehr auf der Leiter mit Abschnitt j <= 3")
for x in [mpf('-0.001'), mpf(-1), mpf(-5)]:
    print(f"x = {float(x):+.3f}: Z_(j<=3) = {float(Z(x, 1, 6)):.6f}")
print("  Z_(j<=3)(0) = 12 > 1 und Z waechst fuer x < 0: keine Zaehlung mit Z = 1; fuer x -> -unendlich bleibt j = 3, nicht j = 1/2.")
print("  nur oberste Stufe j = 3 mit Gewicht 2: gamma =", log(2) / (2 * pi * a(mpf(3))), " gamma_M/gamma =", gM / (log(2) / (2 * pi * a(mpf(3)))))

print("\n== K3a Leiter ohne Grundstufe")
xe = findroot(lambda x: Z(x, 2) - 1, mpf('1.1'))
ge = xe / (2 * pi)
print("gamma_exc =", ge, " gamma_M - gamma_T =", gM - gT, " Verhaeltnis =", ge / (gM - gT), " Treffer:", hit(ge, gM - gT))
print("gamma_exc/gamma_T =", ge / gT, " Treffer gegen gamma_T:", hit(ge, gT), " gamma_M/gamma_exc =", gM / ge)

print("\n== K3b Anteile am Zaehlpunkt gegen Zielliste")
vals = {"ln2/s": log(2) / s, "H_Stufen/s": Hst / s, "p_1/2": p[0], "Flaechenanteil Grundstufe": p[0] * a(mpf(1) / 2) / am}
targets = {"1/gamma_L": 1 / gL, "1-1/gamma_L": 1 - 1 / gL, "beta": beta, "beta^2": beta**2, "1/(1+beta^2)": 1 / (1 + beta**2), "beta^2/(1+beta^2)": beta**2 / (1 + beta**2)}
for k, v in targets.items():
    print(f"  Ziel {k} = {float(v):.7f}")
for k, v in vals.items():
    best = min(targets, key=lambda t: abs(v / targets[t] - 1))
    hs = [t for t in targets if hit(v, targets[t])]
    print(f"{k} = {float(v):.7f}  naechstes Ziel {best} (rel. Abstand {float(v/targets[best]-1):+.2e})  Treffer: {hs}")
print("  <a> =", am, " s =", s)

print("\n== K3c Tachyon-Abbildung der Flaeche a -> i a: Z(eps + i y)")
ys = np.linspace(0.01, 4 * np.pi - 0.01, 2513)
for eps in [1e-2, 3e-3, 1e-3]:
    n = np.arange(1, int(100 / eps) + 1, dtype=float)  # Rest < e^-50
    aj = 0.5 * np.sqrt(n * (n + 2))
    best = (9, 0, 0)
    for y in ys:
        zz = 2 * np.sum(np.exp(-(eps + 1j * y) * aj))
        d = abs(zz - 1)
        if d < best[0]:
            best = (d, y, zz)
    print(f"eps = {eps:.0e}: kleinster |Z - 1| = {best[0]:.6f} bei y = {best[1]:.5f}, Z = {best[2]:.5f}; y/x_M = {best[1]/float(xM):.5f}, y/x_T = {best[1]/float(xT):.5f}")
print("  Ziele: gamma_L, 1/gamma_L, 1 =", float(gL), float(1 / gL), 1.0)

print("\n== KB2 Zaehlung mit Spin-Abschnitt j <= j_max")
for nmax in range(1, 21):
    x = findroot(lambda x: Z(x, 1, nmax) - 1, mpf('1.2'))
    g = x / (2 * pi)
    print(f"j_max = {nmax/2:4.1f}: gamma = {float(g):.9f}  gamma_M/gamma = {float(gM/g):.7f}  gamma/gamma_T = {float(g/gT):.7f}  Treffer (gamma_M/gamma im Fenster von gamma_L): {bool(hit(gM/g, gL))}")
print("  Hinweis: gamma/gamma_T -> gamma_L fuer j_max -> unendlich ist die Konvergenz gegen DL selbst, kein Kriterium.")

print("\n== KB3 Schwarzschild-de Sitter (Lambda = 3, f = 1 - 2M/r - r^2)")
MN = 1 / (3 * sqrt(3))
def horizons(M):
    c = np.roots([1, 0, -1, 2 * float(M)])
    r = sorted(float(v.real) for v in c if abs(v.imag) < 1e-12 and v.real > 0)
    return mpf(r[0]), mpf(r[1])
def refine(M, r0):
    return findroot(lambda r: r**3 - r + 2 * M, r0)
def ratios(mu):
    M = mu * MN
    rb, rc = horizons(M); rb, rc = refine(M, rb), refine(M, rc)
    Tb = abs(2 * M / rb**2 - 2 * rb); Tc = abs(2 * M / rc**2 - 2 * rc)
    return (rc / rb)**2, Tb / Tc
for mu in [mpf('0.1'), mpf('0.5'), mpf('0.9'), mpf('0.99')]:
    A, T = ratios(mu)
    print(f"mu = {float(mu):.2f}: A_c/A_b = {float(A):.6f}  T_b/T_c = {float(T):.6f}")
muA = findroot(lambda m: ratios(m)[0] - gL, (mpf('0.8'), mpf('0.99')), solver='anderson')
muT = findroot(lambda m: ratios(m)[1] - gL, (mpf('0.8'), mpf('0.99')), solver='anderson')
print("A_c/A_b = gamma_L bei mu =", muA, "  (dort T_b/T_c =", ratios(muA)[1], ")")
print("T_b/T_c = gamma_L bei mu =", muT, "  (dort A_c/A_b =", ratios(muT)[0], ")")
print("  rueckwaerts bestimmt; der Bestand nennt keine Masse am de-Sitter-Augenblick.")

print("\n== KB4 de-Sitter-Augenblick H = 2/3 gegen Zaehlgroessen")
Hd = mpf(2) / 3
A = {"H": Hd, "1/H": 1 / Hd, "H^2": Hd**2, "pi/H^2": pi / Hd**2}
B = {"gamma_L": gL, "x_M": xM, "x_T": xT, "gamma_M": gM, "gamma_T": gT, "beta": beta}
B.update({"1/" + k: 1 / v for k, v in list(B.items())})
nh = 0
for ka, va in A.items():
    best = min(B, key=lambda t: abs(va / B[t] - 1))
    hs = [t for t in B if hit(va, B[t])]
    nh += len(hs)
    print(f"{ka} = {float(va):.6f}: naechstes {best} = {float(B[best]):.6f} (rel. {float(va/B[best]-1):+.2e})  Treffer: {hs}")
print("Treffer gesamt:", nh, "von 48")
