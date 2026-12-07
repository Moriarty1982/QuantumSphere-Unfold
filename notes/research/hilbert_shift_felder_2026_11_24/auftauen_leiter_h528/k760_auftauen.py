"""k760 (H528): Auftauen der S2-Leiter seit dem Urknall.  Vorab: Vorab_H528.md.
Aufruf: python3 k760_auftauen.py > k760_out.txt
Einheiten: Flaeche in 8*pi*gamma*l_P^2, Stufen a_j = sqrt(j(j+1)), Gewicht 2 je Spin (S2)."""
import math
import mpmath as mp
import numpy as np

mp.mp.dps = 30
a = lambda j: mp.sqrt(mp.mpf(j) * (j + 1))
AH = a(mp.mpf(1) / 2)                                   # sqrt(3)/2
Zsum = lambda x, jmax=None, tau=None: mp.fsum(2 * mp.e ** (-x * a(mp.mpf(k) / 2)) * (mp.e ** (-(a(mp.mpf(k) / 2) - AH) / tau) if tau else 1)
                                             for k in range(1, int(2 * jmax) + 1 if jmax else 2000))
xM = mp.findroot(lambda x: Zsum(x) - 1, 1.49)
xT = mp.log(2) / AH                                     # 2 ln2/sqrt3
GL = xM / xT; BS = mp.sqrt((GL - 1) / (GL + 1))
gM = xM / (2 * mp.pi)
print(f"x_M = 2 pi gamma_M = {mp.nstr(xM, 15)}  gamma_M = {mp.nstr(gM, 12)}  x_T = {mp.nstr(xT, 15)}  gamma_L = {mp.nstr(GL, 13)}  beta = {mp.nstr(BS, 12)}")

beta = lambda R: mp.sqrt((R - 1) / (R + 1)) if R > 1 else mp.mpf(0)
s2w = lambda R: 1 / (1 + R ** 2)                        # cot theta_W = gamma_L
MZ = 91.1880
mW = lambda R: MZ * float(R) / math.sqrt(1 + float(R) ** 2)

# Zeitbild: Hubble-Horizont im Strahlungszeitalter, R_H = 2ct, A = 16 pi (ct)^2  =>  A~ = A/(8 pi gamma l_P^2) = 2 (t/t_P)^2/gamma
tP = 5.391247e-44; g = float(gM)
At = lambda t: 2 * (t / tP) ** 2 / g
tA = lambda A: tP * math.sqrt(g * A / 2)

print("\n== D1 Chern-Simons-Abschnitt: k = A/(4 pi gamma l_P^2) = 2 A~, j_max = A~ (Leiter H321 mit Zeitachse) ==")
print(f"{'j_max':>6s} {'R=gamma(j)/gamma_T':>20s} {'1-R/gamma_L':>12s} {'beta':>12s} {'sin2 thW':>10s} {'m_W':>9s} {'Omega_m':>9s} {'t/t_P':>8s}")
D1 = {}
for jm in [0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 7, 10, 11, 12, 15, 20, 25]:
    R = mp.mpf(1) if jm == 0.5 else mp.findroot(lambda x: Zsum(x, jm) - 1, 1.4) / xT
    D1[jm] = R
    print(f"{jm:6.1f} {mp.nstr(R, 14):>20s} {mp.nstr(1 - R / GL, 4):>12s} {mp.nstr(beta(R), 9):>12s} {float(s2w(R)):10.5f} {mW(R):9.4f} {float(beta(R) ** 2):9.5f} {tA(jm) / tP:8.3f}")
for eps in (1e-2, 7e-8, 1e-16):
    jm = next(j for j in [x / 2 for x in range(1, 200)] if 1 - (mp.findroot(lambda x: Zsum(x, j) - 1, 1.4) / xT if j > 0.5 else 1) / GL < eps)
    print(f"  D1: 1 - R/gamma_L < {eps:g} ab j_max = {jm}, t = {tA(jm) / tP:.3f} t_P = {tA(jm):.3e} s")

print("\n== D2 endliche Flaeche: N(A) = 1 + sum_j 2 N(A - a_j); eingefroren N_T(A) = 2^(floor(A/a_1/2)+1) - 1 ==")
s = float(xM); sT = float(xT)
dZ = mp.fsum(2 * a(mp.mpf(k) / 2) * mp.e ** (-xM * a(mp.mpf(k) / 2)) for k in range(1, 2000))
C = 1 / (xM * dZ); lnC = float(mp.log(C))
print(f"Asymptotik N ~ C e^(sA): C = 1/(s * sum 2 a_j e^(-s a_j)) = {mp.nstr(C, 10)}, ln C = {lnC:.8f}")




def count2(Amax, h):
    """sauber: ln N ueber log-sum-exp"""
    n = int(round(Amax / h)) + 1
    shifts = [int(round(float(a(mp.mpf(k) / 2)) / h)) for k in range(1, 2 * int(Amax) + 4) if float(a(mp.mpf(k) / 2)) <= Amax + 1]
    lnN = np.zeros(n); m0 = min(shifts); i = 0
    while i < n:
        j = min(i + m0, n); idx = np.arange(i, j)
        terms = [np.zeros(j - i)]                       # ln 1
        for sh in shifts:
            src = idx - sh; t = np.full(j - i, -np.inf); ok = src >= 0
            t[ok] = math.log(2) + lnN[src[ok]]; terms.append(t)
        T = np.vstack(terms); M = T.max(axis=0)
        lnN[i:j] = M + np.log(np.exp(T - M).sum(axis=0)); i = j
    return lnN


def lnNT(A):
    n = math.floor(A / float(AH)); return (n + 1) * math.log(2) + math.log1p(-2.0 ** (-(n + 1)))


for h in (2e-3, 1e-3):
    lnN = count2(120.0, h)
    print(f"\n Raster h = {h:g}:")
    print(f"  {'A':>7s} {'ln N':>12s} {'ln N_T':>10s} {'R':>11s} {'1-R/gamma_L':>12s} {'beta':>10s} {'sigma/sigma_T(inf)':>18s} {'lnN-(sA+lnC)':>13s} {'t/t_P':>8s}")
    for A in (0.5, 0.9, 1.5, 2, 3, 5, 10, 20, 40, 80, 120):
        L = lnN[int(round(A / h))]; LT = lnNT(A)
        R = L / LT if LT > 0 else float('nan')
        print(f"  {A:7.1f} {L:12.6f} {LT:10.5f} {R:11.7f} {1 - R / float(GL):12.4e} {float(beta(mp.mpf(R))) if R == R else float('nan'):10.6f} {L / (sT * A) if A > 0 else 0:18.7f} {L - (s * A + lnC):13.3e} {tA(A) / tP:8.2f}")

print("\n Asymptotik: R/gamma_L = 1 + (ln C/s - theta a_1/2)/A, theta in (0,1] (Saegezahn der eingefrorenen Zaehlung)")
cmax = max(abs(lnC / s), abs(lnC / s - float(AH)))
print(f"  ln C/s = {lnC / s:.6f}; Huelle |1 - R/gamma_L| <= c/A mit c = {cmax:.6f}")
for eps in (1e-2, 7e-8, 1e-16):
    A = cmax / eps; print(f"  D2: Huelle < {eps:g} ab A~ = {A:.3e}, t = {tA(A) / tP:.3e} t_P = {tA(A):.3e} s")
for lab, t in (("Nukleosynthese t = 1 s", 1.0),):
    A = At(t); print(f"  {lab}: A~ = {A:.3e}, Rest D2 <= {cmax / A:.2e}, D1 Rest 0 (j_max = A~ riesig)")
lP = 1.616255e-35; EP = 1.220890e19
lH = EP / 6e13; Ainf = 4 * math.pi * lH ** 2 / (8 * math.pi * g)
print(f"  Inflation H_inf = 6e13 GeV: R_H = {lH:.3e} l_P, A~ = {Ainf:.3e}, Rest D2 <= {cmax / Ainf:.2e}")
H0 = 67.4e3 / 3.0857e22; lH0 = 2.99792458e8 / H0 / lP; A0 = 4 * math.pi * lH0 ** 2 / (8 * math.pi * g)
print(f"  heute (c/H0 = {lH0:.3e} l_P): A~ = {A0:.3e}, Rest D2 <= {cmax / A0:.2e}")
print(f"  Laufrate heute D2: d ln beta/d ln t ~ (d ln beta/d ln gamma_L) * 2 * Rest; d ln beta/d ln gamma_L = {float(GL / (GL ** 2 - 1)):.4f}; Rate ~ {2 * float(GL / (GL ** 2 - 1)) * cmax / A0:.1e} (H323-Grenze 6,7e-8)")

print("\n== D3 Kontrolle Temperatur: sum 2 e^(-x a_j) e^(-(a_j - a_1/2)/tau) = 1, R = x(tau)/x_T ==")
for tau in (0.05, 0.1, 0.2, 0.5, 1, 2, 5, 20, 100):
    x = mp.findroot(lambda x: Zsum(x, 300, tau) - 1, float(xT) * 1.2)
    R = x / xT; print(f"  tau = {tau:6g}: R = {mp.nstr(R, 10)}, beta = {mp.nstr(beta(R), 8)}")
print("  tau -> 0 (kalt): R -> 1 (eingefroren); tau -> inf (heiss): R -> gamma_L. Fallende Temperatur fuehrt von gamma_L nach 1: Gegenrichtung.")

print("\n== K4 Gesamtentropie des Hubble-Horizonts S = A/(4 l_P^2) ==")
for lab, t in (("t = t_P", tP), ("t = 1 s", 1.0)):
    print(f"  {lab}: S = {16 * math.pi * (t / tP) ** 2 / 4:.3e}")
print(f"  heute: S = {4 * math.pi * lH0 ** 2 / 4:.3e};  Zuwachs ~ 10^{math.log10(4 * math.pi * lH0 ** 2 / 4 / (4 * math.pi)):.0f} gegen gamma_L = {mp.nstr(GL, 6)} je Flaeche")
