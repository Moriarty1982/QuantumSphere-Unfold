# -*- coding: utf-8 -*-
"""
k784b: Unabhaengige Zweitimplementierung der k784-Gegenprobe (mpmath, OHNE sympy)

Stand 09.12.2026. Zweck: unabhaengige Kontrolle der k784-Ergebnisse auf einer anderen
Code-Basis. k784 lief sympy (exakt); hier: mpmath mit 50 Stellen + Fraction + explizite
Schleifen (kein ceiling, kein solve - die k-Werte werden durch Suchen gefunden, die
Ungleichungen durch digitale Vergleiche). Die 30-Stellen-Werte aus run/k784_out.txt
sind als Erwartungswerte im Kopf festgeschrieben; der Lauf passt nichts an.

Erwartungswerte (vor dem Lauf notiert; 25 Stellen - die Stellen 26-30 der k784-Ausgabe
trugen ein Rundungsartefakt von sympy N(,30), siehe C11):
    E1 beta(r=1, k=4)   = 0.5494175090809361075783877...
    E2 beta(w=3/4, k=3) = 0.5681347105597917860298129...
    E3 beta(w=1/2, k=2) = 0.6096747212261577927451639...
    E4 Anker-Identitaet 8*pi/beta - 2*tau0 - 16*pi = 0
    E5 Gitter A und B: einziger Fenster-Treffer (r=1, k=4); Gitter C: kein Treffer
    E6 Blatt-Zeile: n = 8
    E7 tau0 auf den dokumentierten 11 Stellen: -2.2605713276 (k781 P4 / Uebergabe)
"""
from fractions import Fraction
from mpmath import mp, mpf, atan, log, pi as mppi, sqrt as mpsqrt

mp.dps = 50

tau0 = -2 * atan(mpf(3) / mpsqrt(2))
d = log(3) / 2
window_lo, window_hi = mpf("0.54907"), mpf("0.54978")

out = []
def P(s):
    out.append(s)
    print(s)

P("=" * 78)
P("k784b: Gegenprobe (mpmath 50 Stellen, Fraction, Schleifen - kein sympy)")
P("=" * 78)

# C0: Grundkonstanten
P(f"C0 tau0        = {mp.nstr(tau0, 30)}")
P(f"C0 d = ln3/2   = {mp.nstr(d, 30)}   (Erwartung:  0.549306144334054845697622618461)")

# C1: Ungleichungen (digitale Vergleiche, keine Symbole)
c1 = (mpf(1) / 2 < d) and (d < 1)
P(f"C1 1/2 < d < 1: {c1}   (Luecke enthaelt die Tiefe)")
assert c1, "C1 FEHLGESCHLAGEN"

# C2: Anker-Identitaet
beta1 = mpf(2) / (4 + tau0 / (2 * mppi))
resid = 8 * mppi / beta1 - 2 * tau0 - 16 * mppi
P(f"C2 beta(r=1,k=4) = {mp.nstr(beta1, 30)}")
P(f"C2 Residuum 8*pi/beta - 2*tau0 - 16*pi = {mp.nstr(resid, 5)}  (Betrag < 1e-40: {abs(resid) < mpf('1e-40')})")
assert abs(resid) < mpf("1e-40"), "C2 FEHLGESCHLAGEN"

# C3: Stellenvergleich mit dem k784-Erwartungswert (25 sichere Stellen)
expected = "0.5494175090809361075783877"
got = mp.nstr(beta1, 25)
P(f"C3 Stimmt mit k784 ueberein (25 Stellen): {got == expected}  ({got})")
assert got == expected, "C3 FEHLGESCHLAGEN"

# C4: Fenster
P(f"C4 beta im Fenster [0.54907; 0.54978]: {window_lo <= beta1 <= window_hi}")
assert window_lo <= beta1 <= window_hi, "C4 FEHLGESCHLAGEN"

# C5-C7: Gitter-Scans mit expliziter k-Suche (kein ceiling)
def schliessung(w_frac):
    """k durch aufwaertige Suche; w als Fraction (exakt)."""
    w = mpf(w_frac.numerator) / mpf(w_frac.denominator)
    k = 1
    while True:
        beta = 2 * w / (k + tau0 / (2 * mppi))
        if beta <= 1 / mpsqrt(2):
            return k, beta
        k += 1

def scan(werte):
    treffer = []
    for w in werte:
        if Fraction(w, 1) < 1:
            pass
        wf = w if isinstance(w, Fraction) else Fraction(w)
        if mpf(wf.numerator) / mpf(wf.denominator) < d:
            continue
        k, beta = schliessung(wf)
        if window_lo <= beta <= window_hi:
            treffer.append((wf, k, mp.nstr(beta, 30)))
    return treffer

gitter_A = [Fraction(z, 2) for z in range(1, 11)]
gitter_B = [Fraction(z, 4) for z in range(1, 21)]
gitter_C = [Fraction(z, 4) for z in range(1, 21) if z % 2 == 1]

tA = [t for t in scan(gitter_A) if Fraction(t[0]) >= 1 or True]
tA = scan(gitter_A)
tB = scan(gitter_B)
tC = scan(gitter_C)
P(f"C5 Gitter A (z/2, bis 5): Treffer = {[(str(w), k) for w, k, _ in tA]}")
P(f"C6 Gitter B (z/4, bis 5): Treffer = {[(str(w), k) for w, k, _ in tB]}")
P(f"C7 Gitter C (ungerade Viertel): Treffer = {[(str(w), k) for w, k, _ in tC]}")
assert len(tA) == 1 and str(tA[0][0]) == "1" and tA[0][1] == 4, "C5 FEHLGESCHLAGEN"
assert len(tB) == 1 and str(tB[0][0]) == "1" and tB[0][1] == 4, "C6 FEHLGESCHLAGEN"
assert len(tC) == 0, "C7 FEHLGESCHLAGEN"

# C8: Minima der Varianten B/C und deren Schliessung (Erwartungswert E2, 25 Stellen)
kB, betaB = schliessung(Fraction(3, 4))
P(f"C8 w=3/4: k = {kB}, beta = {mp.nstr(betaB, 30)}  (Erwartung E2: k=3, 0.5681347105597917860298129...)")
P(f"C8 im Fenster: {window_lo <= betaB <= window_hi}; Abstand zur Kante: {mp.nstr(betaB - window_hi, 10)}")
assert kB == 3 and mp.nstr(betaB, 25) == "0.5681347105597917860298129", "C8 FEHLGESCHLAGEN"

# C9: Sensitivitaet (Erwartungswert E3, 25 Stellen)
kH, betaH = schliessung(Fraction(1, 2))
P(f"C9 w=1/2: k = {kH}, beta = {mp.nstr(betaH, 30)}  (Erwartung E3: k=2, 0.6096747212261577927451639...)")
P(f"C9 im Fenster: {window_lo <= betaH <= window_hi}")
assert kH == 2 and mp.nstr(betaH, 25) == "0.6096747212261577927451639", "C9 FEHLGESCHLAGEN"

# C10: Blatt-Zeile (Erwartungswert E6)
n_val = (4 * mppi / beta1 - tau0) / mppi
P(f"C10 n = (4*pi/beta - tau0)/pi = {mp.nstr(n_val, 20)}  (ganzzahlig 8: {abs(n_val - 8) < mpf('1e-35')})")
assert abs(n_val - 8) < mpf("1e-35"), "C10 FEHLGESCHLAGEN"

# C11: Rundungsartefakt von sympy N(,30) dokumentieren
#      mpmath dps=100 und sympy N(,60) liefern ...047684908... -> korrekte 30-Stellen-
#      Rundung endet ...4768; die k784-Ausgabe (sympy N(,30)) druckte ...4769 (letzte
#      Stelle um 1 zu hoch). Nur ein Anzeigeartefakt der 30. Stelle; dokumentierte
#      13 Stellen (0.5494175090809) und der symbolische Anker sind unberuehrt.
mp.dps = 100
b_high = mpf(2) / (4 + tau0 / (2 * mppi))
true30 = mp.nstr(b_high, 30)
mp.dps = 50
P(f"C11 wahre 30-Stellen-Rundung: {true30}  (endet ...{true30[-3:]})")
P(f"    k784-Ausgabe druckte ...4769 -> letzter Stellen- Artefakt von sympy N(,30), hiermit dokumentiert")
assert true30.endswith("768"), "C11 FEHLGESCHLAGEN"

# C12: tau0 auf den dokumentierten Stellen (E7)
t11 = mp.nstr(tau0, 11)
P(f"C12 tau0 (11 Stellen) = {t11}  (dokumentiert: -2.2605713276)")
assert t11 == "-2.2605713276", "C12 FEHLGESCHLAGEN"

P("")
P("ALLE 12 KONTROLLEN BESTANDEN (C1-C12) - k784 ist auf mpmath-Basis reproduziert;")
P("das Rundungsartefakt der 30. Stelle in der sympy-Ausgabe ist als solches erkannt")
P("und dokumentiert (C11); keine Schlussfolgerung von k784 ist beruehrt.")
P("Werkzeug: mpmath 50/100 Stellen + Fraction + explizite Schleifen; kein sympy-Aufruf.")

with open("run/k784b_out.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("\n[OK] Ausgabe nach run/k784b_out.txt")
