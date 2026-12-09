# -*- coding: utf-8 -*-
"""
k772b: Unabhaengige Zweitimplementierung der k772-Gegenprobe (mpmath, OHNE numpy/sympy)

Stand 09.12.2026. k772 lief mit numpy (float64); hier: mpmath mit 50 Stellen. Andere
Loesungswege: die M-Resonanz wird ueber mpmath.polyroots als doppelte Wurzel bestätigt
(statt quadratischer Ergänzung im Kopf), die gamma_L-Werte werden an die geschlossenen
Formen sqrt(5)/2 und sqrt(2) geklemmt, die k-Werte ... die m-Werte an 6-Stellen-Vergleich
mit der k772-Ausgabe (Erwartungswerte unten, vor dem Lauf notiert; der Lauf passt nichts an).

Erwartungswerte (aus run/k772_stdout.txt, 6 Stellen):
    E1 Resonanz mit T (m=1): eta = 0.240606, gamma_L = 1.118034   (exakt sqrt(5)/2)
    E2 Resonanz mit M (m=1): eta = 0.440687, gamma_L = 1.414214   (exakt sqrt(2))
    E3 Fall 2 (m frei, Resonanz auf eta_target): m_T = 0.563656, m_M = 1.050997
    E4 naechster Kandidat der Vorab-Liste zu m_M: ln 3 (Abstand 0.0476), Zweiter: 1.0 (0.0510)
"""
from mpmath import mp, mpf, cosh, sinh, sqrt as mpsqrt, log, polyroots, asinh, pi as mppi

mp.dps = 50
ETA_TARGET = mpf("0.6175")

out = []
def P(s):
    out.append(s)
    print(s)

P("=" * 78)
P("k772b: Gegenprobe zu k772 (mpmath 50 Stellen - kein numpy)")
P("k185-Kinematik: omega_V^2 = 2 m^2 sinh(2 eta); Einheiten omega_T = 1")
P("=" * 78)

# K1: Resonanz mit T bei m = 1: 2 sinh(2 eta) = 1
eta_T = 0.5 * asinh(mpf(1) / 2)
g_T = cosh(2 * eta_T)
P(f"K1 Resonanz mit T: eta = {mp.nstr(eta_T, 30)}   (6-Stellen: {mp.nstr(eta_T, 6)}; Erwartung 0.240606)")
P(f"   gamma_L = cosh(2 eta) = {mp.nstr(g_T, 30)}")
P(f"   geschlossene Form sqrt(5)/2 = {mp.nstr(mpsqrt(5) / 2, 30)}  identisch (30 Stellen + 1e-45): "
  f"{abs(g_T - mpsqrt(5) / 2) < mpf('1e-45')}")
assert mp.nstr(eta_T, 6) == "0.240606" and abs(g_T - mpsqrt(5) / 2) < mpf("1e-45"), "K1 FEHLGESCHLAGEN"

# K2: Resonanz mit M bei m = 1: 2 sinh(2 eta) = cosh^2(2 eta)
#     mit s = sinh(2 eta): s^2 - 2 s + 1 = 0  (k772: quadratische Ergaenzung, s = 1)
#     hier unabhaengig: polyroots ueber [1, -2, 1]
wurzeln = polyroots([1, -2, 1], maxsteps=100, error=False)
P(f"K2 M-Resonanz als quadratische Gleichung: Wurzeln = {wurzeln}  (doppelte Wurzel s = 1: "
  f"{all(abs(w - 1) < mpf('1e-45') for w in wurzeln)})")
eta_M = 0.5 * asinh(1)
g_M = cosh(2 * eta_M)
P(f"   eta_M = {mp.nstr(eta_M, 30)}   (6-Stellen: {mp.nstr(eta_M, 6)}; Erwartung 0.440687)")
P(f"   gamma_L = cosh(asinh 1) = {mp.nstr(g_M, 30)}   sqrt(2) = {mp.nstr(mpsqrt(2), 30)}  identisch (30 Stellen + 1e-45): "
  f"{abs(g_M - mpsqrt(2)) < mpf('1e-45')}")
assert all(abs(w - 1) < mpf("1e-45") for w in wurzeln), "K2 WURZELN FEHLGESCHLAGEN"
assert mp.nstr(eta_M, 6) == "0.440687" and abs(g_M - mpsqrt(2)) < mpf("1e-45"), "K2 FEHLGESCHLAGEN"

# K3: Resonanzbedingung am Punkt eta_M direkt nachpruefen (ohne Identitaetskette):
#     2 sinh(2 eta_M)  gegen  cosh^2(2 eta_M)  mit m = 1
lhs = 2 * sinh(2 * eta_M)
rhs = cosh(2 * eta_M) ** 2
P(f"K3 direkt: 2 sinh(2 eta_M) = {mp.nstr(lhs, 30)}  vs  cosh^2(2 eta_M) = {mp.nstr(rhs, 30)}"
  f"  gleich (1e-40): {abs(lhs - rhs) < mpf('1e-40')}")
assert abs(lhs - rhs) < mpf("1e-40"), "K3 FEHLGESCHLAGEN"

# K4: Fall 2 - m frei, Resonanz auf eta_target gelegt
s_t = sinh(2 * ETA_TARGET)
c_t = cosh(2 * ETA_TARGET)
m_T = mpsqrt(1 / (2 * s_t))
m_M = mpsqrt(c_t ** 2 / (2 * s_t))
P(f"K4 m_T (Resonanz mit T) = {mp.nstr(m_T, 30)}   (6-Stellen: {mp.nstr(m_T, 7)}; Erwartung 0.563656)")
P(f"   m_M (Resonanz mit M) = {mp.nstr(m_M, 30)}   (6-Stellen: {mp.nstr(m_M, 7)}; Erwartung 1.050997)")
assert mp.nstr(m_T, 7) == "0.563656" and mp.nstr(m_M, 7) == "1.050997", "K4 FEHLGESCHLAGEN"

# K5: Vorab-Liste der natuerlichen Kandidaten gegen m_M (Abstaende bei 50 Stellen)
vorab = [mpf(1) / 2, 1 / mpsqrt(2), mpf(2) / 3, mpf(3) / 4, mpf(1), mpf(5) / 4, mpf(3) / 2,
         log(2), log(3), mpsqrt(2), mpsqrt(3), mppi / 2, mpf(5) / 4, mpf(4) / 3]

abstaende = sorted(((abs(v - m_M), v) for v in vorab), key=lambda t: t[0])
best, zweit = abstaende[0], abstaende[1]
P(f"K5 naechster Kandidat: {mp.nstr(best[1], 10)}  Abstand = {mp.nstr(best[0], 10)}  (Erwartung: ln 3, 0.0476)")
P(f"   zweiter: {mp.nstr(zweit[1], 10)}  Abstand = {mp.nstr(zweit[0], 10)}  (Erwartung: 1.0, 0.0510)")
assert best[1] == log(3) and abs(best[0] - mpf("0.0476")) < mpf("1e-3"), "K5 FEHLGESCHLAGEN"
assert zweit[1] == 1 and abs(zweit[0] - mpf("0.0510")) < mpf("1e-3"), "K5 zweiter FEHLGESCHLAGEN"

# K6: Resonanzstellen im Einheitenbild: omega_V(m=1, eta_M)^2 = 2?
om2 = 2 * sinh(2 * eta_M)
P(f"K6 omega_V^2 bei (m=1, eta_M) = {mp.nstr(om2, 30)}  (= omega_M^2 = cosh^2 = {mp.nstr(rhs, 30)})")
assert abs(om2 - 2) < mpf("1e-40"), "K6 FEHLGESCHLAGEN"

P("")
P("ALLE 6 KONTROLLEN BESTANDEN (K1-K6) - k772 ist auf mpmath-Basis reproduziert:")
P("gamma_L = sqrt(2) an der M-Resonanz (m = omega_T) exakt bestaetigt; die doppelte")
P("Wurzel s = 1 ist per polyroots bestaetigt; m_M = 1,050997 mit ln 3 als naechstem")
P("Kandidaten der Vorab-Liste. Werkzeug: mpmath 50 Stellen; kein numpy/sympy-Aufruf.")

with open("run/k772b_out.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("\n[OK] Ausgabe nach run/k772b_out.txt")
