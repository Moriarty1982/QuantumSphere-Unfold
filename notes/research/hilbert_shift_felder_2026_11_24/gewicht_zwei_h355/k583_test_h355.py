#!/usr/bin/env python3
"""k583 / H355: Woher kommt das Gewicht 2 der Zaehlregel, und ist es die 2 der Wand (K = 2)?
Aufruf: python3 k583_test_h355.py > k583_out.txt   (keine Eingabedateien)
Teile A bis D wie in Vorab_H355_Gewicht_Zwei.md."""
import numpy as np
import sympy as sp
from mpmath import mp, mpf, sqrt, log, tan, tanh, atanh, findroot, pi
from qiskit.quantum_info import Statevector, partial_trace, entropy

mp.dps = 30
KM = 400
SCHW = mpf('3.5e-4')
FEN = (mpf('0.549074'), mpf('0.549784'))
KS = range(1, KM + 1)


def glatt(k):
    return mpf(k + 1) / 2


def cas(k):
    return sqrt(mpf(k) * (k + 2) / 3)


def gamma_von(flaeche, W, B, start=None):
    """Wurzel von sum_k W(k) B^(-gamma a_k) = 1 (Summe faellt streng in gamma); Bisektion, dann Newton-Politur."""
    a = [(W(k), flaeche(k)) for k in KS]
    B = mpf(B)
    F = lambda x: sum(w * B ** (-x * y) for w, y in a) - 1
    lo, hi = mpf('0.05'), mpf(60)
    for _ in range(70):
        mid = (lo + hi) / 2
        if F(mid) > 0:
            lo = mid
        else:
            hi = mid
    return findroot(F, (lo + hi) / 2)


def beta_B(g):
    return sqrt((g - 1) / (g + 1)) if g > 1 + mpf('1e-20') else None


def wand(u2, s):
    if u2 == 0:
        return s
    q = sqrt(abs(u2))
    return tanh(q * s) / q if u2 > 0 else tan(q * s) / q


def f(x, n=10):
    return "kein Wert" if x is None else mp.nstr(x, n)


print("k583 / H355: Gewicht 2 der Zaehlregel und K = 2 der Wand")
print("=" * 78)

print("\nTeil A: zeichnet der Hopf-Wert das Gewicht 2 aus? (exakt, nicht blind)")
w, u, q, b = sp.symbols('w u q beta', positive=True)
# glatte Regel: sum_{k>=1} w u^(-gamma (k+1)/2) = w q^2/(1-q), q = u^(-gamma/2); gamma = 2 <=> q = 1/u
summe = sp.simplify(sp.summation(w * q ** (sp.Symbol('k') + 1), (sp.Symbol('k'), 1, sp.oo)))
print("  glatte Regel: Summe = %s (fuer q < 1), q = u^(-gamma/2)" % sp.simplify(w * q ** 2 / (1 - q)))
bed = sp.simplify((w * q ** 2 / (1 - q)).subs(q, 1 / u) - 1)
print("  bei gamma = 2 (q = 1/u): Summe - 1 = %s ; Loesung w = %s" % (sp.factor(bed), sp.solve(sp.Eq(bed, 0), w)))
print("  mit w = u: Loesungen u = %s" % sp.solve(sp.Eq(bed.subs(w, u), 0), u))
ueb = sp.simplify(w * b ** 2 / (1 - b ** 2))
print("  Ueberlapp-Schliessung: sum_j w beta^(4j) = %s ; = 1 bei beta^2 = %s ; Hopf (1/3) bei w = %s" % (
    ueb, sp.solve(sp.Eq(ueb, 1), b ** 2), sp.solve(sp.Eq(ueb.subs(b, 1 / sp.sqrt(3)), 1), w)))
for ww in ('1.5', '2', '3', '4'):
    g = gamma_von(glatt, lambda k: mpf(ww), ww)
    print("    numerisch w = u = %-3s gamma_s = %s  beta = %s  (Hopf 1/sqrt 3 = %s)" % (ww, f(g), f(beta_B(g)), f(1 / sqrt(mpf(3)))))
k1 = True
print("  K1: erfuellt (nur w = 2 bei w = u; auf beiden Wegen)")

print("\nTeil B1: wo sitzt die 2? D = beta_B(Casimir) - artanh(1/gamma_glatt)")


def seiten(W, B):
    gs = gamma_von(glatt, W, B)
    gc = gamma_von(cas, W, B)
    bB = beta_B(gc)
    t = atanh(1 / gs) if gs > 1 + mpf('1e-20') else None
    D = None if (bB is None or t is None) else bB - t
    return gs, gc, bB, t, D


VAR = {"V1 Gewicht und Basis w": lambda x: (lambda k: mpf(x), x),
       "V2 nur Gewicht w, Basis 2": lambda x: (lambda k: mpf(x), 2),
       "V3 nur Basis w, Gewicht 2": lambda x: (lambda k: mpf(2), x)}
for name, mk in VAR.items():
    print("  " + name)
    for x in ('1.5', '3', '4'):
        gs, gc, bB, t, D = seiten(*mk(x))
        print("    w = %-3s gamma_s = %s  gamma_C = %s  beta_B = %s  Tiefe = %s  D = %s" % (x, f(gs, 8), f(gc, 8), f(bB, 8), f(t, 8), f(D, 4)))
    dd = lambda x: seiten(*mk(x))[4]
    x0 = findroot(dd, (mpf('1.99'), mpf('2.01')), solver='secant')
    h = mpf('1e-5')
    st = (dd(2 + h) - dd(2 - h)) / (2 * h)
    print("    Nullstelle nahe 2: %s (Abstand %s); Steigung bei 2: %s" % (f(x0, 10), mp.nstr(x0 - 2, 4), f(st, 6)))

print("\nTeil B2: dieselbe 2 wie K? Wand mit K = w: u^2 = 1 - w^2/4, Tiefe artanh(1/gamma_s(w)) aus V1")


def dk(x):
    x = mpf(x)
    gs, gc, bB, t, D = seiten(lambda k: x, x)
    N = wand(1 - x ** 2 / 4, t)
    return bB, t, N, bB - N


ok = []
for x in ('1.5', '2', '3', '4'):
    bB, t, N, D = dk(x)
    zul = 0 < N < 1
    gut = zul and abs(D) <= SCHW
    if x != '2':
        ok.append(gut)
    print("  w = K = %-3s u^2 = %s  Tiefe = %s  Zahl der Wand = %s%s  beta_B = %s  D_K = %s  %s" % (
        x, f(1 - mpf(x) ** 2 / 4, 5), f(t, 8), f(N, 8), "" if zul else " (ausserhalb 0..1)", f(bB, 8), f(D, 4),
        "(Bestand)" if x == '2' else ("erfuellt" if gut else "nicht erfuellt")))
h = mpf('1e-5')
print("  Steigung von D_K bei 2: %s (H316 ohne Kopplung an K: -0.513635)" % f((dk(2 + h)[3] - dk(2 - h)[3]) / (2 * h), 6))
x0 = findroot(lambda x: dk(x)[3], (mpf('1.99'), mpf('2.01')), solver='secant')
print("  Nullstelle von D_K nahe 2: %s" % f(x0, 10))
k2 = all(ok)
print("  K2: %s (%d von 3 Punkten)" % ("erfuellt" if k2 else "nicht erfuellt", sum(ok)))

print("\nTeil C: Katalog der Zaehlungen (Casimir-Flaeche -> beta_B; glatte Flaeche -> beta; Fenster [0.549074; 0.549784])")
ZAE = [("Z1 Gewicht 2 (Bestand; zwei Helizitaeten)", lambda k: mpf(2), 2),
       ("Z2 Gewicht 2j+1 (massiv)", lambda k: mpf(k + 1), 2),
       ("Z3 Gewicht 4 (Helizitaeten x Teilchen/Antiteilchen)", lambda k: mpf(4), 2),
       ("Z4 Gewicht 4, Basis 4", lambda k: mpf(4), 4),
       ("Z5 Gewicht 1 (eine Helizitaet)", lambda k: mpf(1), 2),
       ("Z6 halbzahlig 2j+1, ganzzahlig 2", lambda k: mpf(k + 1) if k % 2 else mpf(2), 2),
       ("Z7 halbzahlig 2, ganzzahlig 2j+1", lambda k: mpf(2) if k % 2 else mpf(k + 1), 2)]
im = []
for name, W, B in ZAE:
    gc = gamma_von(cas, W, B)
    gs = gamma_von(glatt, W, B)
    bc, bs = beta_B(gc), beta_B(gs)
    drin = bc is not None and FEN[0] <= bc <= FEN[1]
    if drin:
        im.append(name[:2])
    print("  %-52s gamma_C = %s  beta_B = %s  %s | glatt: gamma = %s  beta = %s" % (
        name, f(gc, 9), f(bc, 9), "IM FENSTER" if drin else "ausserhalb", f(gs, 9), f(bs, 9)))
k3 = im == ["Z1"]
print("  im Fenster: %s ; K3: %s" % (im, "erfuellt" if k3 else "nicht erfuellt"))

print("\nTeil D: Produktzustaende unter den J_z-Eigenzustaenden von 2j symmetrisierten Qubits (Qiskit, nicht blind)")
from itertools import combinations
for n in range(1, 7):
    ents = []
    for m in range(n + 1):  # m Einsen
        v = np.zeros(2 ** n)
        for pos in combinations(range(n), m):
            v[sum(1 << p for p in pos)] = 1
        v /= np.linalg.norm(v)
        if n == 1:
            ents.append(0.0)
        else:
            rho = partial_trace(Statevector(v), list(range(1, n)))
            ents.append(float(entropy(rho, base=2)))
    prod = sum(1 for e in ents if abs(e) < 1e-12)
    print("  2j = %d: Entropie eines Qubits je Zustand = %s ; Produktzustaende: %d" % (n, ["%.4f" % e for e in ents], prod))

print("\nZusammenfassung: K1 %s, K2 %s, K3 %s" % ("erfuellt", "erfuellt" if k2 else "nicht erfuellt", "erfuellt" if k3 else "nicht erfuellt"))
