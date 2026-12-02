#!/usr/bin/env python3
"""k588 / H360: Casimir-Flaeche als invarianter Betrag von g_j = 1/2 + (j+1/2) J. Teile A-D wie in der Vorab-Notiz.
Aufruf: python3 k588_test_h360.py > k588_out.txt
"""
import numpy as np
import sympy as sp
import mpmath as mp

mp.mp.dps = 30
print("k588 / H360: Casimir-Flaeche als invarianter Betrag von g")
print("=" * 70)

print("\nTeil A (nicht blind, exakt)")
j, k, p = sp.symbols('j k p', positive=True)
print("A1: (j+1/2)^2 - (1/2)^2 - j(j+1) =", sp.simplify((j + sp.Rational(1, 2))**2 - sp.Rational(1, 4) - j * (j + 1)))
eta = sp.atanh(1 / (2 * j + 1))
N = sp.sqrt(j * (j + 1))
print("A2: Rest 1-Anteil  N sinh(eta) - 1/2    =", sp.simplify((N * sp.sinh(eta)).rewrite(sp.exp) - sp.Rational(1, 2)))
print("A2: Rest J-Anteil  N cosh(eta) - (j+1/2) =", sp.simplify((N * sp.cosh(eta)).rewrite(sp.exp) - (j + sp.Rational(1, 2))))
print("A2: eta_k - (1/2) ln((k+2)/k) bei j = k/2:", sp.simplify(sp.atanh(1 / (k + 1)).rewrite(sp.log) - sp.log((k + 2) / k) / 2))
print("A3: j = 1/2: Betrag =", sp.sqrt(sp.Rational(1, 2) * sp.Rational(3, 2)), ", eta =", sp.simplify(sp.atanh(sp.Rational(1, 2)).rewrite(sp.log)), "= (1/2) ln 3")
print("A3: tanh eta_k = 1/(k+1) = 1/Dimension der Spin-Darstellung; k = 1..6:", [str(sp.Rational(1, kk + 1)) for kk in range(1, 7)])
J = np.diag([1.0, -1.0])
worst = 0.0
for kk in range(1, 9):
    jj = kk / 2
    g = 0.5 * np.eye(2) + (jj + 0.5) * J
    for pp in (-1.3, -0.5493, 0.2, 0.9):
        B = np.diag([np.exp(pp), np.exp(-pp)])  # exp(p J)
        gb = B @ g
        one, jpart = (gb[0, 0] + gb[1, 1]) / 2, (gb[0, 0] - gb[1, 1]) / 2
        worst = max(worst, abs(jpart**2 - one**2 - jj * (jj + 1)))
print("A4: Matrixprobe J = diag(1,-1): Betrag^2 = J-Anteil^2 - 1-Anteil^2 unter exp(pJ) invariant = j(j+1); groesster Rest %.1e" % worst)

def beta_von(area, label):
    f = lambda g: mp.fsum(2 * mp.power(2, -g * area(kk)) for kk in range(1, 2000)) - 1
    lo, hi = mp.mpf('0.05'), mp.mpf(40)
    if f(hi) > 0:
        print("   %-46s keine Loesung: Summe bleibt > 1 (Flaechen fallen gegen 0, Summe divergiert)" % label)
        return None, None
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(mid) > 0:
            lo = mid
        else:
            hi = mid
    g = (lo + hi) / 2
    if g <= 1:
        print("   %-46s gamma = %s  (gamma <= 1: kein beta)" % (label, mp.nstr(g, 10)))
        return g, None
    b = mp.sqrt((g - 1) / (g + 1))
    fen = mp.mpf('0.549074') <= b <= mp.mpf('0.549784')
    print("   %-46s gamma = %s  beta = %s  %s" % (label, mp.nstr(g, 10), mp.nstr(b, 10), "IM Fenster" if fen else "ausserhalb"))
    return g, b

print("\nTeil B (blind ausser B3): Wege von der glatten zur M-Flaeche, Flaeche auf c_1 = 1 normiert")
p0 = mp.log(3) / 2
beta_von(lambda kk: mp.mpf(2 * kk + 1) / 3, "B1 feste Wandtiefe p0: (2k+1)/3")
beta_von(lambda kk: mp.mpf(kk), "B2 Summe ueber Qubits: k")
gL, bL = beta_von(lambda kk: mp.sqrt(mp.mpf(kk) * (kk + 2) / 3), "B3 invarianter Betrag (Casimir; nicht blind)")
beta_von(lambda kk: mp.sqrt(mp.mpf(2 * kk + 1) / 3), "B4 Spinor-Haelfte je Qubit: sqrt((2k+1)/3)")
beta_von(lambda kk: (mp.mpf(kk + 1) / 2) / mp.cosh(kk * p0) * mp.cosh(p0), "B5 Rapiditaet additiv: a_k/cosh(k p0), normiert")
beta_von(lambda kk: mp.mpf(kk + 1) / 2, "Vergleich: glatt (k+1)/2")

print("\nTeil C (Kontrolle): Rapiditaet von M aus den eta_k?")
eps = mp.atanh(bL)
KM = 600
pk = [2 * mp.power(2, -gL * mp.sqrt(mp.mpf(kk) * (kk + 2) / 3)) for kk in range(1, KM + 1)]
et = [mp.log(mp.mpf(kk + 2) / kk) / 2 for kk in range(1, KM + 1)]
A = [mp.mpf(kk + 1) / 2 for kk in range(1, KM + 1)]
F = [mp.sqrt(mp.mpf(kk) * (kk + 2)) / 2 for kk in range(1, KM + 1)]
m = lambda xs: mp.fsum(a * b for a, b in zip(pk, xs))
agg = [("(i) <eta>  (nicht blind)", m(et)),
       ("(ii) artanh<tanh eta>  (nicht blind)", mp.atanh(m([mp.tanh(e) for e in et]))),
       ("(iii) arcosh(<A>/<F>)", mp.acosh(m(A) / m(F))),
       ("(iv) arcosh(<A/F>)", mp.acosh(m([a / f for a, f in zip(A, F)]))),
       ("(v) sum p_k k eta_k", m([(i + 1) * e for i, e in enumerate(et)])),
       ("(vi) eta_1 + <eta>", et[0] + m(et))]
ziele = [("eps = artanh beta_sym", eps), ("p0 = (1/2) ln 3", p0), ("artanh(1/gamma_L)", mp.atanh(1 / gL))]
print("Ziele:", ", ".join("%s = %s" % (n, mp.nstr(v, 10)) for n, v in ziele))
treffer = False
for n, v in agg:
    rels = [(v - z) / z for _, z in ziele]
    hit = abs(rels[0]) <= mp.mpf('1e-3')
    treffer = treffer or (hit and "nicht blind" not in n)
    print("   %-38s %s   relativ zu eps %s, zu p0 %s, zu artanh(1/gamma_L) %s  %s" % (n, mp.nstr(v, 10), mp.nstr(rels[0], 3), mp.nstr(rels[1], 3), mp.nstr(rels[2], 3), "TREFFER" if hit else ""))
print("Kontrolle C getroffen (blinder Eintrag, relativ <= 1e-3 zu eps):", treffer)

print("\nTeil D (Einordnung)")
print("so(3)-Spin 1 braucht einen reell dreidimensionalen Traeger; der Kern span{1, e8} hat zwei reelle Dimensionen.")
print("C = (1+J)/2 aus H288 ist ein Projektor (Eigenwerte 0, 1), 2C = j(j+1) nur als Etikett j = 0, 1.")
print("Die hoeheren Spins der Zaehlregel stehen nicht im Spektrum von G (dort nur |G| = 1/2 und 3/2).")
