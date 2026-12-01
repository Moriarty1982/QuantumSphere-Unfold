"""k528 (H304): Exponent der Frame-Planck-Länge aus der Zähl-Lesart (r63).

Zählt Zustände eines Horizonts mit Flächenspektrum x = sum_i sqrt(j_i(j_i+1)) (x = A/(8 pi gamma l_P^2)):
  T (Dual-Frame): nur j = 1/2, Gewicht 2;  M (Materie-Frame): alle j, Gewicht 2.
N_X(x) = Zahl der geordneten Folgen mit Summe <= x (Rekursion N(x) = 1 + sum_j g N(x - a_j)).
Lesart L1 (Entropie-Zelle): l_T^2/l_M^2 = ln N_M / ln N_T bei gleichem x.
Lesart L2 (Flächenlücke, eigenes gamma je Frame): l_T^2/l_M^2 = gamma_T/gamma_M.
Aufruf: python3 k528_zaehlung_planck.py [schrittweite]
"""
import sys, math
import numpy as np
from scipy.optimize import brentq

h = float(sys.argv[1]) if len(sys.argv) > 1 else 1e-3
XMAX = 150.0

def gamma0(spins, g=2.0):
    f = lambda gm: sum(g * math.exp(-2 * math.pi * gm * math.sqrt(j * (j + 1))) for j in spins) - 1
    return brentq(f, 0.05, 1.0, xtol=1e-15)

spins_all = [k / 2 for k in range(1, 4000)]
g_min = gamma0([0.5])
g_bi = gamma0(spins_all)
gL = g_bi / g_min
beta = math.sqrt((gL - 1) / (gL + 1))
print(f"gamma_min = {g_min:.10f} (ln2/(pi sqrt3) = {math.log(2)/(math.pi*math.sqrt(3)):.10f})")
print(f"gamma_BI  = {g_bi:.10f}, gamma_L = {gL:.8f}, beta_sym = {beta:.8f}")

# Zählung M auf Gitter (Logarithmen, damit nichts überläuft)
n = int(round(XMAX / h)) + 1
x = np.arange(n) * h
a = []
k = 1
while True:
    j = k / 2
    aj = math.sqrt(j * (j + 1))
    if aj > XMAX:
        break
    a.append(aj)
    k += 1
steps = np.array([int(round(v / h)) for v in a])
# Rundungsfehler der Flächenwerte auf dem Gitter
print(f"Gitter h = {h}: {len(a)} Spins, größter Rundungsfehler der Flächenwerte {max(abs(steps*h - np.array(a))):.2e}")
# N skaliert: N(x) = exp(c x) * M(x), c ~ 2 pi gamma_BI, damit Werte O(1) bleiben
c = 2 * math.pi * g_bi
Mv = np.zeros(n)
damp = np.exp(-c * steps * h)
for i in range(n):
    s = math.exp(-c * x[i])  # Beitrag der leeren Folge
    idx = i - steps
    ok = idx >= 0
    if ok.any():
        s += 2.0 * np.dot(Mv[idx[ok]], damp[ok])
    Mv[i] = s
lnNM = np.log(Mv) + c * x
# T exakt: N_T(x) = sum_{m=0}^{floor(x/a_half)} 2^m = 2^(m+1) - 1
ah = math.sqrt(0.75)
mT = np.floor(x / ah + 1e-12)
lnNT = np.log(2.0 ** (mT + 1) - 1)

# Steigungen über [50, 150] (lineare Regression)
sel = x >= 50
sM = np.polyfit(x[sel], lnNM[sel], 1)[0]
sT_exact = math.log(2) / ah
print(f"Steigung ln N_M: {sM:.8f}, erwartet 2 pi gamma_BI = {2*math.pi*g_bi:.8f}, rel. Abw. {sM/(2*math.pi*g_bi)-1:.2e}")
print(f"Steigung ln N_T (exakt): {sT_exact:.8f} = 2 pi gamma_min = {2*math.pi*g_min:.8f}")
ratio = sM / sT_exact
print(f"Verhältnis der Steigungen = {ratio:.8f} gegen gamma_L {gL:.8f}: rel. Abw. {ratio/gL-1:.2e}")
print(f"=> Exponent aus der Steigung: |e| = {0.5*math.log(ratio)/math.log(gL):.6f}")

print("\nLokaler Exponent bei endlicher Fläche, Lesart L1: l_T/l_M = gamma_L^e, e = 1/2 ln(lnN_M/lnN_T)/ln gamma_L")
print("  (Fläche in Einheiten A/(4 l_P^2) = 2 pi gamma_BI x)")
for X in [5, 10, 20, 34, 50, 75, 100, 150]:
    i = int(round(X / h))
    if i >= n:
        continue
    e = 0.5 * math.log(lnNM[i] / lnNT[i]) / math.log(gL)
    print(f"  x = {X:6.1f}  A/4lP^2 = {2*math.pi*g_bi*X:7.1f}  lnN_M = {lnNM[i]:9.3f}  lnN_T = {lnNT[i]:9.3f}  e = {e:+.4f}")
# Mittel über Treppen von T glätten: ln N_T durch die Gerade + ln 2 ersetzen nicht nötig; zusätzlich gemittelt
print("\nLesart L1 gemittelt über eine T-Stufe (x in [X, X + a_1/2]):")
for X in [34, 50, 100, 140]:
    i0, i1 = int(round(X / h)), int(round((X + ah) / h))
    if i1 >= n:
        continue
    e = 0.5 * np.log(lnNM[i0:i1] / lnNT[i0:i1]).mean() / math.log(gL)
    print(f"  x ab {X:5.1f}: e = {e:+.4f}")

print("\nLesart L2 (eigenes gamma je Frame, Flächenlücke): l_T/l_M = sqrt(gamma_min/gamma_BI) = gamma_L^(-1/2) =", f"{math.sqrt(g_min/g_bi):.6f}")
print("Lesart L1 (Entropie-Zelle, gemeinsames gamma):      l_T/l_M = gamma_L^(+1/2) =", f"{math.sqrt(gL):.6f}")
lP = 1.616255e-35
print(f"\nZahlen: l_P(M) = {lP:.4e} m; L1: l_T = {lP*math.sqrt(gL):.4e} m; L2: l_T = {lP/math.sqrt(gL):.4e} m; thm:planck-photon: {lP*gL**-1.5:.4e} m")
print("Ende k528.")
