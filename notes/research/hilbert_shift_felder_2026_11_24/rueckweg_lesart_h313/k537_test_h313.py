"""k537 (Test H313): Liefert der Rueckweg des Bestands (Rueckweg : Hinweg = x) eine eigene Zahl fuer beta?
Vorab: Vorab_H313_Rueckweg_Lesart.md. Aufruf: python3 k537_test_h313.py > k537_out.txt
"""
import numpy as np
from mpmath import mp, mpf, tan, tanh, atan, atanh, sqrt, log, findroot

mp.dps = 30
P0 = log(3) / 2
BETA = mpf("0.5494056410"); GAMMA = mpf("1.8646997646")
WIN = (mpf("0.549074"), mpf("0.549784"))
BEST = {"p0": P0, "eta_b = -ln beta": -log(BETA), "arctan beta": atan(BETA), "artanh beta": atanh(BETA)}


def fluss(r, s):
    """t(s) fuer t' = 1 + r t^2, t(0) = 0"""
    if r == 0:
        return s
    if r > 0:
        q = sqrt(r); return tan(q * s) / q
    q = sqrt(-r); return tanh(q * s) / q


def tiefe(r, t):
    """Tiefe, bei der t erreicht wird (None, wenn nicht erreichbar)"""
    if r == 0:
        return t
    if r > 0:
        q = sqrt(r); return atan(q * t) / q
    q = sqrt(-r)
    if q * t >= 1:
        return None
    return atanh(q * t) / q


f = lambda v: "   --   " if v is None else f"{float(v):.6f}"
print("=" * 110)
print("H313 (k537)  Rueckweg des Bestands als eigene Lesart: t' = 1 + (B/A) t^2 von R aus, Tiefe p0 = ln(3)/2")
print("=" * 110)
print(f"p0 = {float(P0):.6f}; Fenster [{float(WIN[0])}; {float(WIN[1])}]; beta_sym = {float(BETA):.7f}; 1/gamma_L = {float(1/GAMMA):.6f}; 1/sqrt3 = {float(1/sqrt(3)):.6f}")

print("\nTeil A: die acht Zahlen")
print("  Kandidat | Fassung | B/A | beta | im Fenster | Abstand zu beta_sym | zu p0 | zu 1/gamma_L | zu 1/sqrt3")
kand = [("K1", -1, 2), ("K2", +1, 2), ("K3", -1, 1), ("K4", +1, 1)]
erg = {}
for nm, sg, pw in kand:
    # (a) selbstkonsistent: beta = fluss(sg * beta^pw, p0)
    ba = findroot(lambda b: fluss(sg * b ** pw, P0) - b, mpf("0.55"))
    ra = sg * ba ** pw
    # (b) Fixpunkt der Schleifen: x = 1/3
    rb = sg * (mpf(1) / 3) ** (mpf(pw) / 2)
    bb = fluss(rb, P0)
    for fas, r, b in (("a selbstkonsistent", ra, ba), ("b x = 1/3", rb, bb)):
        erg[(nm, fas[0])] = (r, b)
        inn = WIN[0] <= b <= WIN[1]
        print(f"  {nm} | {fas:18s} | {float(r):+.6f} | {float(b):.6f} | {'ja' if inn else 'nein'} | {float(b-BETA):+.6f} | {float(b-P0):+.6f} | {float(b-1/GAMMA):+.6f} | {float(b-1/sqrt(3)):+.6f}")
print("  bekannt (H276): B/A = -1 gibt", f(fluss(-1, P0)), "; 0 gibt", f(fluss(0, P0)), "; +1 gibt", f(fluss(1, P0)))

print("\nTeil B: Tiefe, bei der M, P und T erreicht werden (mit dem Rueckweg von M, x = beta_sym^2, und mit x = 1/3)")
print("  Kandidat | B/A | s_M | s_P | s_T | kleinster Abstand von s_M zu einer Bestandstiefe (welche)")
zweit = False
for xn, x in (("x = beta_sym^2", BETA ** 2), ("x = 1/3", mpf(1) / 3)):
    for nm, sg, pw in kand:
        r = sg * x ** (mpf(pw) / 2)
        sM, sP, sT = tiefe(r, BETA), tiefe(r, 1), tiefe(r, 1 / BETA)
        d, wn = min((abs(sM - v), k) for k, v in BEST.items())
        zweit |= d <= mpf("3e-4")
        print(f"  {nm} ({xn:14s}) | {float(r):+.6f} | {f(sM)} | {f(sP)} | {f(sT)} | {float(d):.6f} ({wn})")
print("  Bestandstiefen: " + ", ".join(f"{k} = {float(v):.6f}" for k, v in BEST.items()))
print(f"  Null-Lesart zum Vergleich: s_M = beta_sym = {float(BETA):.6f}, Abstand zu p0 {float(abs(BETA-P0)):.6f}")
print(f"  zweites Kriterium (|Delta s| <= 3e-4) erfuellt: {zweit}")

print("\nTeil C: K1 mit x = beta^2 ist der Rand 'der Fluss endet bei T'")
r = -BETA ** 2
print(f"  fester Punkt t* = 1/sqrt(x) = {float(1/sqrt(-r)):.6f} = 1/beta_sym = {float(1/BETA):.6f} (Lage von T)")
print(f"  t(s) = tanh(beta s)/beta; M bei s = artanh(beta^2)/beta = {f(tiefe(r, BETA))}; P bei artanh(beta)/beta = {f(tiefe(r, 1))}; T erst bei s -> unendlich")
print(f"  Verhaeltnis s_P/s_M = {float(tiefe(r, 1)/tiefe(r, BETA)):.6f}; in dieser Lesart ist die Rapiditaet von P gleich artanh(beta) = {float(atanh(BETA)):.6f} (Maske H45) und die von M gleich artanh(beta^2) = {float(atanh(BETA**2)):.6f}")
print(f"  selbstkonsistente Zahl K1(a): beta^2 = tanh(beta p0) -> beta = {float(erg[('K1','a')][1]):.6f}")

print("\nTeil D: Kontrolle der Trefferdichte (keine Kandidaten): B/A = +-x^n und +-(sqrt x)^n, n = 1..8")
tot = 0; hit = 0
for xn, x in (("x = beta_sym^2", BETA ** 2), ("x = 1/3", mpf(1) / 3)):
    for bn, base in (("x", x), ("sqrt x", sqrt(x))):
        for sg in (+1, -1):
            row = []
            for n in range(1, 9):
                r = sg * base ** n; b = fluss(r, P0); tot += 1
                inn = WIN[0] <= b <= WIN[1]; hit += inn
                row.append(f"{float(b):.6f}{'*' if inn else ' '}")
            print(f"  {xn:14s} {'+' if sg > 0 else '-'}{bn:6s}^n: " + " ".join(row))
print(f"  im Fenster (*): {hit} von {tot}")

print("\nTeil E (rueckwaerts): welches n braeuchte B/A = x^n?")
for xn, x in (("x = beta_sym^2", BETA ** 2), ("x = 1/3", mpf(1) / 3)):
    for nm, r in (("Fensterrand oben +0,0086", mpf("0.0086")), ("Zaehlpostulat +0,0018", mpf("0.0018")), ("Fensterrand unten |-0,0042|", mpf("0.0042"))):
        print(f"  {xn:14s}: {nm:28s} n = ln(r)/ln(x) = {float(log(r)/log(x)):.4f}")
rz = findroot(lambda r: fluss(r, P0) - BETA, mpf("0.002"))
print(f"  genauer Rueckweg des Zaehlpostulats bei Tiefe p0: B/A = {float(rz):.6f}; n = {float(log(rz)/log(BETA**2)):.4f} (x = beta^2), {float(log(rz)/log(mpf(1)/3)):.4f} (x = 1/3)")
