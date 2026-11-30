#!/usr/bin/env python3
"""k538 / H314: Laesst sich das Zaehlpostulat als Wand mit kleiner Gegenwelle lesen?
Aufruf: python3 k538_test_h314.py > k538_out.txt   (keine Eingabedateien)
Teile A bis E wie in Vorab_H314_Zaehlpostulat_Gegenwelle.md."""
from itertools import combinations
from mpmath import mp, mpf, sqrt, log, tan, tanh, atanh, findroot, nsum, inf, diff

mp.dps = 40
P0 = log(3) / 2
FEN = (mpf('0.549074'), mpf('0.549784'))


def a_fam(k, lam):
    return sqrt(((k + 1) ** 2 - lam) / (4 - lam))


def gamma_von(flaeche, start=mpf('1.9')):
    f = lambda g: nsum(lambda k: mpf(2) ** (1 - g * flaeche(k)), [1, inf]) - 1
    return findroot(f, start)


def beta_B(g):
    return sqrt((g - 1) / (g + 1))


def wand(r, s):
    """Zahl der Wand: A = 1, B/A = r = -u^2, Tiefe s."""
    if r == 0:
        return s
    q = sqrt(abs(r))
    return tan(q * s) / q if r > 0 else tanh(q * s) / q


def r_fuer(beta, s=P0, start=mpf('0.01')):
    return findroot(lambda r: wand(r, s) - beta, start)


def f(x, n=10):
    return mp.nstr(x, n)


print("k538 / H314: Zaehlpostulat als Wand mit kleiner Gegenwelle")
print("=" * 78)
gL = gamma_von(lambda k: a_fam(k, 1))
bS = beta_B(gL)
rZ = r_fuer(bS)
print("Grundzahlen: gamma_L = %s, 1/gamma_L = %s, beta_sym = %s" % (f(gL, 12), f(1 / gL, 12), f(bS, 12)))
print("             p0 = (1/2) ln 3 = %s, r_Z = %s" % (f(P0, 12), f(rZ, 12)))
rlo, rhi = r_fuer(FEN[0], start=mpf('-0.004')), r_fuer(FEN[1], start=mpf('0.008'))
print("             Fenster in r (Tiefe p0): [%s ; %s]" % (f(rlo, 6), f(rhi, 6)))

print("\nTeil A: der Abzug lambda als Parameter (0 glatt, 1 Casimir)")
print("  lambda   gamma        b = 1/gamma  beta_B       r(lambda) bei Tiefe p0")
for lam in ['0', '0.25', '0.5', '0.75', '0.9', '1', '1.1', '1.5', '2']:
    lam = mpf(lam)
    g = gamma_von(lambda k: a_fam(k, lam))
    bb = beta_B(g)
    r = r_fuer(bb, start=mpf('0.1'))
    print("  %-7s  %s  %s  %s  %s" % (f(lam, 4), f(g, 10), f(1 / g, 10), f(bb, 10), f(r, 8)))
bB_lam = lambda lam: beta_B(gamma_von(lambda k: a_fam(k, lam)))
lam0 = findroot(lambda l: bB_lam(l) - P0, mpf('1'))
lamlo = findroot(lambda l: bB_lam(l) - FEN[0], mpf('1'))
lamhi = findroot(lambda l: bB_lam(l) - FEN[1], mpf('1'))
print("  lambda_0 mit beta_B = p0: %s" % f(lam0, 10))
print("  Fenster der W-Masse in lambda: [%s ; %s] (Reihenfolge: beta faellt mit lambda)" % (f(lamhi, 8), f(lamlo, 8)))
mp.dps = 25
dr = diff(lambda l: r_fuer(bB_lam(l)), mpf(1), h=mpf('1e-6'))
dbeta = diff(bB_lam, mpf(1), h=mpf('1e-6'))
mp.dps = 40
print("  Steigung bei lambda = 1: d beta_B/d lambda = %s, d r/d lambda = %s" % (f(dbeta, 8), f(dr, 8)))
print("  lineare Fortsetzung: r = 0 bei lambda = %s" % f(1 - rZ / dr, 8))
r0 = r_fuer(1 / sqrt(mpf(3)), start=mpf('0.3'))
print("  r(lambda = 0) = %s (glatte Regel 1/sqrt 3 = %s) -> K3 %s" % (f(r0, 8), f(1 / sqrt(mpf(3)), 8),
      "erfuellt" if abs(r0) < mpf('1e-3') else "nicht erfuellt"))

print("\nTeil B: Katalog fuer r_Z (114 Werte)")
p1 = mpf(2) ** (1 - gL)
dA = nsum(lambda k: mpf(2) ** (-k) * (a_fam(k, 1) - a_fam(k, 0)), [1, inf])
m2g = nsum(lambda k: mpf(2) ** (-k) / (k + 1) ** 2, [1, inf])
m2c = nsum(lambda k: mpf(2) ** (1 - gL * a_fam(k, 1)) / (k + 1) ** 2, [1, inf])
x = bS ** 2
Q = [("1/4", mpf(1) / 4), ("1/gL-1/2", 1 / gL - mpf(1) / 2), ("2-gL", 2 - gL), ("p1-1/2", p1 - mpf(1) / 2),
     ("<da>", dA), ("<1/(k+1)^2>_glatt", m2g), ("<1/(k+1)^2>_Cas", m2c), ("x", x), ("beta_sym", bS),
     ("1/gL", 1 / gL), ("p1", p1), ("p0", P0)]
for n, v in Q:
    print("  %-20s = %s" % (n, f(v, 12)))
kat = []
for n, v in Q:
    for e in (1, 2, 3, 4):
        kat.append(("%s^%d" % (n, e) if e > 1 else n, v ** e))
for (n1, v1), (n2, v2) in combinations(Q, 2):
    kat.append(("%s * %s" % (n1, n2), v1 * v2))
print("  Anzahl Werte: %d" % len(kat))
TOL = mpf('1e-6')


def treffer(ziel_r):
    zb = wand(ziel_r, P0)
    out = []
    for n, v in kat:
        if abs(wand(v, P0) - zb) <= TOL:
            out.append((n, v))
    return out


naechste = sorted(kat, key=lambda t: abs(t[1] - rZ))[:6]
print("  die sechs naechsten Werte zu r_Z = %s:" % f(rZ, 8))
for n, v in naechste:
    print("    %-34s r = %s  r/r_Z = %s  beta = %s  Delta beta = %s" % (n, f(v, 8), f(v / rZ, 6), f(wand(v, P0), 10),
                                                                 mp.nstr(wand(v, P0) - bS, 3)))
tr = treffer(rZ)
print("  Treffer mit |Delta beta| <= 1e-6: %d %s" % (len(tr), [t[0] for t in tr]))
imf = [(n, v) for n, v in kat if rlo <= v <= rhi]
print("  Werte im Fenster der W-Masse (r in [%s ; %s]): %d" % (f(rlo, 4), f(rhi, 4), len(imf)))
for n, v in imf:
    print("    %-34s r = %s  beta = %s" % (n, f(v, 8), f(wand(v, P0), 10)))

print("\nTeil D: Kontrolle der Trefferdichte (16 verschobene Ziele r_Z * 2^(m/4))")
ges = 0
for m in list(range(-8, 0)) + list(range(1, 9)):
    z = rZ * mpf(2) ** (mpf(m) / 4)
    t = treffer(z)
    ges += len(t)
    print("  m = %+d  Ziel r = %s  Treffer: %d %s" % (m, f(z, 6), len(t), [q[0] for q in t]))
print("  Treffer zusammen: %d" % ges)
k1 = len(tr) >= 1 and ges <= 1
print("  K1: %s" % ("erfuellt" if k1 else "nicht erfuellt"))

print("\nTeil C: Wand mit der Tiefe des Casimir-Pakets eta_b = artanh(1/gamma_L)")
eta = atanh(1 / gL)
print("  eta_b = %s (= -ln beta_sym = %s)" % (f(eta, 12), f(-log(bS), 12)))
k2 = False
for u2 in ['1', '0.75', '0.5', '0.25', '0', '-0.25', '-0.5', '-0.75', '-1']:
    u2 = mpf(u2)
    z = wand(-u2, eta)
    drin = FEN[0] <= z <= FEN[1]
    k2 = k2 or drin
    print("  u^2 = %-6s Zahl = %s  Abstand zu beta_sym = %s  %s" % (f(u2, 4), f(z, 10), mp.nstr(z - bS, 3),
                                                                  "IM FENSTER" if drin else ""))
u2x = -findroot(lambda r: wand(r, eta) - bS, mpf('-0.75'))
u2lo = -findroot(lambda r: wand(r, eta) - FEN[0], mpf('-0.75'))
u2hi = -findroot(lambda r: wand(r, eta) - FEN[1], mpf('-0.75'))
print("  genauer Wert: u^2 = %s gibt beta_sym; Fenster in u^2: [%s ; %s]" % (f(u2x, 10), f(u2hi, 8), f(u2lo, 8)))
print("  K2: %s" % ("erfuellt" if k2 else "nicht erfuellt"))

print("\nTeil E: Spin fuer Spin (Casimir bis k <= K, darueber glatt)")
vor = mpf(0)
for K in [1, 2, 3, 4, 5, 10, 20, None]:
    fl = (lambda k, K=K: a_fam(k, 1) if (K is None or k <= K) else a_fam(k, 0))
    g = gamma_von(fl)
    bb = beta_B(g)
    r = r_fuer(bb, start=mpf('0.1'))
    print("  K = %-4s gamma = %s  beta_B = %s  r = %s  Schritt in beta = %s" % ("inf" if K is None else K, f(g, 10),
          f(bb, 10), f(r, 8), mp.nstr(bb - (vor if vor else bb), 4)))
    vor = bb
print("\nZusammenfassung: K1 %s, K2 %s, K3 %s" % ("erfuellt" if k1 else "nicht erfuellt",
      "erfuellt" if k2 else "nicht erfuellt", "erfuellt" if abs(r0) < mpf('1e-3') else "nicht erfuellt"))
