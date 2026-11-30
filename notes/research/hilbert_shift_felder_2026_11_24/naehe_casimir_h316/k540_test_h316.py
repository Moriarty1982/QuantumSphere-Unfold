#!/usr/bin/env python3
"""k540 / H316: Hat die Naehe von Zaehlpostulat und (1/2) ln 3 einen Grund?
Aufruf: python3 k540_test_h316.py > k540_out.txt   (keine Eingabedateien)
Teile A bis D wie in Vorab_H316_Naehe_Casimir.md."""
from fractions import Fraction
from math import gcd
from mpmath import mp, mpf, sqrt, log, tan, tanh, atan, atanh, findroot

mp.dps = 35
KM = 400  # Summen bis k = 400
SCHW = mpf('3.5e-4')


def glatt(k):
    return mpf(k + 1) / 2


def cas(k):
    return sqrt(mpf(k) * (k + 2) / 3)


def gamma_von(flaeche, g, S, start):
    a = [flaeche(k) for k in S]
    return findroot(lambda x: sum(g ** (1 - x * y) for y in a) - 1, start)


def seiten(g, S):
    g = mpf(g)
    gs = gamma_von(glatt, g, S, mpf('1.6'))
    gc = gamma_von(cas, g, S, gs)
    bB = sqrt((gc - 1) / (gc + 1))
    tiefe = atanh(1 / gs)
    return gs, gc, bB, tiefe, bB - tiefe


def f(x, n=10):
    return mp.nstr(x, n)


ALLE = range(1, KM + 1)
print("k540 / H316: Naehe von Zaehlpostulat und (1/2) ln 3 unter Variation der Zaehlregel")
print("=" * 78)
gs, gc, bB, t, D0 = seiten(2, ALLE)
print("Bestand (g = 2, alle Spins): gamma_s = %s, gamma_C = %s, beta_B = %s, Tiefe = %s, D = %s" % (f(gs), f(gc, 12), f(bB, 12), f(t, 12), mp.nstr(D0, 6)))

ok = []


def zeile(name, g, S):
    gs, gc, bB, t, D = seiten(g, S)
    gut = abs(D) <= SCHW
    ok.append(gut)
    print("  %-26s gamma_s = %s  gamma_C = %s  beta_B = %s  artanh(1/gamma_s) = %s  D = %s  %s" % (
        name, f(gs, 8), f(gc, 8), f(bB, 8), f(t, 8), mp.nstr(D, 4), "erfuellt" if gut else "nicht erfuellt"))


print("\nTeil A: Gewicht je Spin g (alle Spins); Kriterium |D| <= 3.5e-4")
for g in ('1.5', '3', '4'):
    zeile("g = " + g, g, ALLE)
print("  Gitter D(g):")
for g in ('1.2', '1.5', '1.8', '1.9', '1.95', '2', '2.05', '2.1', '2.2', '2.5', '3', '4', '5', '6'):
    print("    g = %-5s D = %s" % (g, mp.nstr(seiten(g, ALLE)[4], 5)))
g0 = findroot(lambda g: seiten(g, ALLE)[4], (mpf('1.95'), mpf('2.05')), solver='secant')
h = mpf('1e-5')
st = (seiten(2 + h, ALLE)[4] - seiten(2 - h, ALLE)[4]) / (2 * h)
print("  Nullstelle von D nahe 2: g_0 = %s (Abstand von 2: %s); Steigung dD/dg bei 2 = %s" % (f(g0, 10), mp.nstr(g0 - 2, 4), f(st, 6)))
glo = findroot(lambda g: seiten(g, ALLE)[4] - SCHW, (mpf('1.99'), mpf('2.0')), solver='secant')
ghi = findroot(lambda g: seiten(g, ALLE)[4] + SCHW, (mpf('2.0'), mpf('2.02')), solver='secant')
print("  |D| <= 3.5e-4 nur fuer g zwischen %s und %s" % (f(min(glo, ghi), 8), f(max(glo, ghi), 8)))

print("\nTeil B: Spin-Inhalt (g = 2)")
zeile("nur ungerade k", 2, range(1, KM + 1, 2))
zeile("nur gerade k", 2, range(2, KM + 1, 2))
zeile("k >= 2", 2, range(2, KM + 1))
k1 = all(ok)
print("  K1: %s (%d von 6 Punkten)" % ("erfuellt" if k1 else "nicht erfuellt", sum(ok)))

print("\nTeil C: Zufallsquote fuer geschlossene Zahlen (Katalog f(p/q), q <= 12, acht Formen)")
formen = [("x", lambda x: x), ("sqrt", sqrt), ("tanh", tanh), ("artanh", atanh), ("tan", tan), ("arctan", atan),
          ("ln(1+x)", lambda x: log(1 + x)), ("-ln(x)/2", lambda x: -log(x) / 2)]
werte = []
for q in range(2, 13):
    for p in range(1, q):
        if gcd(p, q) == 1:
            for n, fn in formen:
                werte.append((fn(mpf(p) / q), "%s(%d/%d)" % (n, p, q)))
werte.sort()
versch = []
for v, n in werte:
    if not versch or abs(v - versch[-1][0]) > mpf('1e-25'):
        versch.append((v, n))
drin = [(v, n) for v, n in versch if mpf('0.5') <= v <= mpf('0.6')]
print("  Katalog: %d Werte, %d verschiedene, davon %d in [0.5; 0.6]" % (len(werte), len(versch), len(drin)))
TOL = mpf('1e-4')
tre = 0
for i in range(2000):
    z = mpf('0.5') + mpf('0.1') * i / 1999
    if any(abs(v - z) <= TOL for v, n in drin):
        tre += 1
p = mpf(tre) / 2000
print("  Ziele mit Katalogwert im Abstand <= 1e-4: %d von 2000, Quote p = %s" % (tre, f(p, 4)))
print("  Katalogwerte im Abstand <= 1e-4 von beta_sym = %s:" % f(bB, 10))
for v, n in drin:
    if abs(v - bB) <= TOL:
        print("    %-18s = %s  Abstand %s" % (n, f(v, 12), mp.nstr(v - bB, 4)))
print("  die drei naechsten ueberhaupt:")
for v, n in sorted(drin, key=lambda t: abs(t[0] - bB))[:3]:
    print("    %-18s = %s  Abstand %s" % (n, f(v, 12), mp.nstr(v - bB, 4)))
k2 = p <= mpf('0.01')
print("  K2 (p <= 0.01): %s" % ("erfuellt" if k2 else "nicht erfuellt"))

print("\nTeil D: Genauigkeit (nur Bericht)")
p0 = log(3) / 2
gst = (1 + p0 ** 2) / (1 - p0 ** 2)
print("  D bei g = 2: %s" % mp.nstr(D0, 30))
print("  gamma* (gaebe exakt (1/2) ln 3) = %s, gamma_L = %s, Differenz = %s" % (f(gst, 12), f(gc, 12), mp.nstr(gc - gst, 6)))
print("  Summe der Zaehlregel bei gamma*: %s (Soll 1)" % f(sum(mpf(2) ** (1 - gst * cas(k)) for k in ALLE), 12))

print("\nZusammenfassung: K1 %s, K2 %s" % ("erfuellt" if k1 else "nicht erfuellt", "erfuellt" if k2 else "nicht erfuellt"))
