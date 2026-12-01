#!/usr/bin/env python3
"""k539 / H315: Hat der Katalogtreffer (1/gamma_L - 1/2)(p1 - 1/2) aus H314 Gewicht?
Aufruf: python3 k539_test_h315.py > k539_out.txt   (keine Eingabedateien)
Teile A bis C wie in Vorab_H315_Katalogtreffer.md."""
from itertools import combinations
from mpmath import mp, mpf, sqrt, log, tan, tanh, findroot, diff

mp.dps = 35
P0 = log(3) / 2
KM = 300  # Summen bis k = 300; der Rest liegt unter 1e-70
H = mpf(1) / 2


def glatt(k):
    return mpf(k + 1) / 2


def cas(k):
    return sqrt(mpf(k) * (k + 2) / 3)


def a_lam(k, lam):
    return sqrt(((k + 1) ** 2 - lam) / (4 - lam))


def a_nu(k, nu):
    return (1 - nu) * glatt(k) + nu * cas(k)


def gamma_von(flaeche):
    a = [flaeche(k) for k in range(1, KM + 1)]
    return findroot(lambda g: sum(mpf(2) ** (1 - g * x) for x in a) - 1, mpf('1.9'))


def beta_B(g):
    return sqrt((g - 1) / (g + 1))


def wand(r, s=P0):
    if r == 0:
        return s
    q = sqrt(abs(r))
    return tan(q * s) / q if r > 0 else tanh(q * s) / q


def r_fuer(beta, start=mpf('0.01')):
    return findroot(lambda r: wand(r) - beta, start)


def r_c(flaeche):
    g = gamma_von(flaeche)
    return r_fuer(beta_B(g)), (1 / g - H) * (mpf(2) ** (1 - g) - H), g


def f(x, n=10):
    return mp.nstr(x, n)


print("k539 / H315: Gewicht des Katalogtreffers c = (1/gamma - 1/2)(2^(1-gamma) - 1/2)")
print("=" * 78)
rZ, cZ, gL = r_c(cas)
bS = beta_B(gL)
p1 = mpf(2) ** (1 - gL)
print("Casimir-Punkt: gamma_L = %s, r_Z = %s, c = %s, c/r_Z = %s" % (f(gL, 12), f(rZ, 12), f(cZ, 12), f(cZ / rZ, 12)))

print("\nTeil A: drei Wege durch die Casimir-Flaeche (Kriterium K1: |c/r - 1| <= 0.02 an allen sechs Punkten)")
ok = []


def zeile(name, fl):
    r, c, g = r_c(fl)
    d = c / r - 1
    gut = abs(d) <= mpf('0.02')
    ok.append(gut)
    print("  %-22s gamma = %s  r = %s  c = %s  c/r - 1 = %s  %s" % (name, f(g, 10), f(r, 8), f(c, 8), mp.nstr(d, 4),
                                                                 "erfuellt" if gut else "nicht erfuellt"))


for lam in ('0.99', '1.01'):
    zeile("Weg 1, lambda = " + lam, lambda k, l=mpf(lam): a_lam(k, l))
for nu in ('0.99', '1.01'):
    zeile("Weg 2, nu = " + nu, lambda k, n=mpf(nu): a_nu(k, n))
for K in (10, 20):
    zeile("Weg 3, K = %d" % K, lambda k, K=K: cas(k) if k <= K else glatt(k))
k1 = all(ok)
print("  K1: %s (%d von 6 Punkten)" % ("erfuellt" if k1 else "nicht erfuellt", sum(ok)))

print("  Schnittpunkte von c und r und Steigungen am Casimir-Punkt:")
for name, fam in (("Weg 1 (lambda)", a_lam), ("Weg 2 (nu)", a_nu)):
    dif = lambda x: (lambda rc: rc[0] - rc[1])(r_c(lambda k: fam(k, x)))
    xc = findroot(dif, (mpf('0.999'), mpf('1.001')), solver='secant')
    x0 = findroot(lambda x: beta_B(gamma_von(lambda k: fam(k, x))) - P0, (mpf('1.001'), mpf('1.004')), solver='secant')
    mp.dps = 25
    dr = diff(lambda x: r_c(lambda k: fam(k, x))[0], mpf(1), h=mpf('1e-6'))
    dc = diff(lambda x: r_c(lambda k: fam(k, x))[1], mpf(1), h=mpf('1e-6'))
    mp.dps = 35
    print("    %-15s c = r bei %s (Abstand vom Casimir-Punkt %s); r = 0 bei %s; dr/dx = %s, dc/dx = %s, Verhaeltnis %s"
          % (name, f(xc, 10), mp.nstr(xc - 1, 4), f(x0, 10), f(dr, 6), f(dc, 6), f(dc / dr, 4)))
    xlo = findroot(lambda x: (lambda rc: rc[1] / rc[0] - mpf('0.98'))(r_c(lambda k: fam(k, x))), (mpf('0.9999'), mpf('1.0001')), solver='secant')
    xhi = findroot(lambda x: (lambda rc: rc[1] / rc[0] - mpf('1.02'))(r_c(lambda k: fam(k, x))), (mpf('0.9999'), mpf('1.0001')), solver='secant')
    print("    %-15s |c/r - 1| <= 0.02 nur fuer x zwischen %s und %s (Breite %s)" % ("", f(min(xlo, xhi), 9), f(max(xlo, xhi), 9),
                                                                              mp.nstr(abs(xhi - xlo), 3)))
print("    Weg 3 (Spins):  K, r, c/r - 1")
for K in (5, 10, 15, 20, 30, 50):
    r, c, g = r_c(lambda k, K=K: cas(k) if k <= K else glatt(k))
    print("      K = %-3d r = %s  c/r - 1 = %s" % (K, f(r, 8), mp.nstr(c / r - 1, 4)))

print("\nTeil B: Zufallsquote (Katalog und Schwelle aus H314, 2000 Ziele zwischen r_Z/4 und 4 r_Z)")
aC = [cas(k) for k in range(1, KM + 1)]
dA = sum(mpf(2) ** (-k) * (cas(k) - glatt(k)) for k in range(1, KM + 1))
m2g = sum(mpf(2) ** (-k) / mpf(k + 1) ** 2 for k in range(1, KM + 1))
m2c = sum(mpf(2) ** (1 - gL * aC[k - 1]) / mpf(k + 1) ** 2 for k in range(1, KM + 1))
Q = [mpf(1) / 4, 1 / gL - H, 2 - gL, p1 - H, dA, m2g, m2c, bS ** 2, bS, 1 / gL, p1, P0]
kat = [v ** e for v in Q for e in (1, 2, 3, 4)] + [v1 * v2 for v1, v2 in combinations(Q, 2)]
print("  Katalog: %d Werte" % len(kat))
mp.dps = 20
kb = sorted(wand(v) for v in kat if v < mpf('0.05'))
TOL = mpf('1e-6')
tre = 0
mehr = 0
for i in range(2000):
    z = rZ * mpf(4) ** (-1 + mpf(2 * i) / 1999)
    zb = wand(z)
    n = sum(1 for b in kb if abs(b - zb) <= TOL)
    tre += 1 if n >= 1 else 0
    mehr += 1 if n >= 2 else 0
mp.dps = 35
p = mpf(tre) / 2000
print("  Ziele mit mindestens einem Treffer: %d von 2000, Quote p = %s (mit zwei oder mehr: %d)" % (tre, f(p, 4), mehr))
nah = [v for v in kat if rZ / 4 <= v <= 4 * rZ]
print("  Katalogwerte im Zielbereich [%s ; %s]: %d" % (f(rZ / 4, 4), f(4 * rZ, 4), len(nah)))
k2 = p <= mpf('0.01')
print("  K2 (p <= 0.01): %s" % ("erfuellt" if k2 else "nicht erfuellt"))

print("\nTeil C: Genauigkeit (nur Bericht)")
print("  c/r_Z = %s" % mp.nstr(cZ / rZ, 30))
print("  verlangter zweiter Faktor r_Z/(1/gamma_L - 1/2) = %s  (p1 - 1/2 = %s)" % (f(rZ / (1 / gL - H), 12), f(p1 - H, 12)))
print("  verlangter erster Faktor  r_Z/(p1 - 1/2)        = %s  (1/gamma_L - 1/2 = %s)" % (f(rZ / (p1 - H), 12), f(1 / gL - H, 12)))
print("  beta mit c als Gegenwelle = %s, beta_sym = %s, Differenz = %s" % (f(wand(cZ), 12), f(bS, 12), mp.nstr(wand(cZ) - bS, 4)))

print("\nZusammenfassung: K1 %s, K2 %s" % ("erfuellt" if k1 else "nicht erfuellt", "erfuellt" if k2 else "nicht erfuellt"))
