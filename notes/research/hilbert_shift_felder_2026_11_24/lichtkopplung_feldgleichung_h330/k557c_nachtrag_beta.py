"""k557c: Nachtrag zu k557 (Test H330), NACH der Hauptrechnung. In Teil E lag der Kandidat beta im Band eines angepassten g
(V2, theta = pi/3, g > 0, Down). Hier: was g = beta genau gibt, wie empfindlich das ist, und eine Abschaetzung der Zufallsquote.
Aufruf aus diesem Ordner: python k557c_nachtrag_beta.py > k557c_out.txt
"""
import math

import numpy as np
from scipy.linalg import expm

N = 16
BETA = 0.5494056


def conj(x):
    y = -x.copy(); y[0] = x[0]; return y


def mul(x, y):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])


E = np.eye(N)
Lm = [np.array([mul(E[i], E[k]) for k in range(N)]).T for i in range(N)]
Rm = [np.array([mul(E[k], E[i]) for k in range(N)]).T for i in range(N)]
G = -0.5 * Lm[8] - Rm[8]
n = (1, 2, 4)


def wurzeln(g, th=math.pi / 3):
    a = []
    for k in range(3):
        ph = 2 * math.pi * k / 3
        F0 = E[0] + math.cos(ph) * E[n[k]] + math.sin(ph) * E[n[k] + 8]
        a.append((expm(th * (G + g * Lm[n[k]])) @ F0)[[0, n[k]]].sum())
    return np.array(a)


def kenn(a):
    w = np.sort(np.abs(a)); m = w ** 2
    return float(np.sum(m) / np.sum(w) ** 2), m[1] / m[0], m[2] / m[1]


print("=== Nachtrag: V2 (Psi = L(n_k)), theta = pi/3, g = beta = 0.5494056 ===")
a = wurzeln(BETA); K, r1, r2 = kenn(a)
print(f"Wurzeln a_k (mit Vorzeichen): {np.round(a, 6)}; K = {K:.4f}; m2/m1 = {r1:.2f}; m3/m2 = {r2:.2f}")
print("Down PDG: K = 0.7313, m2/m1 = 19.9, m3/m2 = 44.7;  Down MZ: K = 0.7478, m2/m1 = 19.9, m3/m2 = 53.3")
print(f"Faktoren gegen Down PDG: m2/m1 {r1 / 19.89:.2f}, m3/m2 {r2 / 44.74:.2f};  gegen Down MZ: m2/m1 {r1 / 19.87:.2f}, m3/m2 {r2 / 53.27:.2f}")
print("Empfindlichkeit um g = beta:")
for g in (0.50, 0.52, 0.54, BETA, 0.56, 0.58, 0.60):
    a = wurzeln(g); K, r1, r2 = kenn(a)
    print(f"  g = {g:.4f}: kleinste Wurzel {np.sort(np.abs(a))[0]:.5f}, K = {K:.4f}, m2/m1 = {r1:.4g}, m3/m2 = {r2:.4g}")
print("Die kleinste Wurzel geht in diesem Bereich durch null (m2/m1 laeuft durch unendlich); ein Treffer bei m2/m1 liegt immer in der Naehe.")
# Zufallsquote: Baender der angepassten |g| (Teil E) im Bereich 0.2 bis 0.6 und Kandidaten in diesem Bereich
baender = [(0.3561, 0.3864), (0.2371, 0.2619), (0.4719, 0.4779), (0.5308, 0.5510)]
kand = [1 / 3, 0.5, BETA]
breite = sum(hi - lo for lo, hi in baender)
print(f"Zufallsquote (grob): vier Baender im Bereich 0.2 bis 0.6 mit Gesamtbreite {breite:.3f}; drei Kandidaten der Liste in diesem Bereich; "
      f"erwartete Zahl zufaelliger Lagen im Band etwa {len(kand) * breite / 0.4:.2f}")
print("Up: in keiner Fassung wird K(Up) erreicht (groesster Wert 0.8097 gegen 0.8487 und 0.8876); g = beta sagt ueber Up nichts.")
