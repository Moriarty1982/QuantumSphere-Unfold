"""k559c: Nachtrag zu k559 (Erkundung H332), NACH der Hauptrechnung. (1) Folgen die elf Treffer aus T_Up = 3/5 und T_Down = 4/5?
(2) Abstand der gemessenen K von 8/9 und 3/4 in Standardabweichungen. (3) Wie oft liegen bei erfundenen Paaren beide T so nah an einem
Kandidaten der Liste? Aufruf aus diesem Ordner: python k559c_nachtrag.py > k559c_out.txt
"""
import itertools
import math

import numpy as np

rng = np.random.default_rng(5593)
BETA = 0.5494056
UP = np.array([7.04e-6, 3.56e-3, 0.967]); UPS = np.array([0.15e-6, 0.06e-3, 0.004])
DN = np.array([1.54e-5, 3.06e-4, 1.630e-2]); DNS = np.array([0.02e-5, 0.04e-4, 0.009e-2])


def Kof(m):
    w = np.sqrt(m); return float(np.sum(m) / np.sum(w) ** 2)


def Tof(K):
    return 2.0 / (6.0 * (K - 1.0 / 3.0))


print("=== (1) Was aus T_Up = 3/5 und T_Down = 4/5 folgt (exakte Brueche eingesetzt) ===")
Tu, Td = 0.6, 0.8
Ku, Kd = 1 / 3 + 1 / (3 * Tu), 1 / 3 + 1 / (3 * Td)
ru, rd = math.sqrt(Tu / 2), math.sqrt(Td / 2)
rows = [("K_Up, K_Down", f"{Ku:.5f} = 8/9, {Kd:.5f} = 3/4"), ("K_Up * K_Down", f"{Ku * Kd:.5f} (Kandidat 2/3 = 0.66667)"),
        ("(K-1/3)_Up/(K-1/3)_Down", f"{(Ku - 1 / 3) / (Kd - 1 / 3):.5f} (4/3)"), ("(K-2/3)_Up + (K-2/3)_Down", f"{Ku + Kd - 4 / 3:.5f} (beta^2 = {BETA ** 2:.5f})"),
        ("T_Up/T_Down", f"{Tu / Td:.5f} (3/4)"), ("T_Up + T_Down", f"{Tu + Td:.5f} (sqrt2 = {math.sqrt(2):.5f})"), ("r_Up/r_Down", f"{ru / rd:.5f} (sqrt3/2 = {math.sqrt(3) / 2:.5f})"),
        ("r_Up", f"{ru:.5f} (beta = {BETA:.5f}, 1/2 ln 3 = {0.5 * math.log(3):.5f})"), ("T_Up^2 + T_Down^2", f"{Tu ** 2 + Td ** 2:.5f} (3-4-5; nicht in der Liste)")]
for a, b in rows:
    print(f"  {a:28s}: {b}")
print("  Alle elf Treffer der Lesart ++ folgen aus diesen zwei Zahlen; vier davon (2/3, 4/3, 3/4, sqrt3/2) exakt, die uebrigen, weil")
print("  7/5 nahe sqrt2, sqrt(3/10) nahe beta und 11/36 nahe beta^2 liegt. Unabhaengig sind hoechstens zwei Aussagen: K_Up = 8/9, K_Down = 3/4.")

print("\n=== (2) Abstand der Messwerte bei M_Z ===")
for nm, m, s, Kc in (("Up", UP, UPS, 8 / 9), ("Down", DN, DNS, 3 / 4)):
    Ks = np.array([Kof(np.abs(m + s * rng.normal(size=3))) for _ in range(40000)])
    K0 = Kof(m)
    print(f"  {nm}: K = {K0:.5f} +- {Ks.std():.5f}; Kandidat {Kc:.5f}; Abstand {(K0 - Kc) / Ks.std():+.2f} Standardabweichungen; T = {Tof(K0):.5f}")
print("  (Fehler nur aus den in k401 gefuehrten Massenfehlern; die Unsicherheit der Umrechnung auf M_Z ist darin nicht eigens gefuehrt)")

print("\n=== (3) Zufallsquote fuer 'beide T nahe an einem Kandidaten' ===")
KAND = []
for p, q in itertools.product(range(1, 7), repeat=2):
    if not any(abs(p / q - x) < 1e-12 for x in KAND):
        KAND.append(p / q)
KAND += [BETA, BETA ** 2, 2 * BETA ** 2, 1 - BETA ** 2, 0.5 * math.log(3), math.pi / 12, math.pi / 6, 2 / 9, 1 / 9, 4 / 9, 1 / math.sqrt(2), math.sqrt(2), math.sqrt(3) / 2, math.sqrt(3)]
KAND = np.array(KAND)


def nah(T, tol):
    return bool(np.any(np.abs(T - KAND) <= tol * KAND))


def erfunden(m):
    l1 = math.log10(m[1] / m[0]) + rng.uniform(-1, 1); l2 = math.log10(m[2] / m[1]) + rng.uniform(-1, 1)
    return np.array([1.0, 10 ** l1, 10 ** (l1 + l2)])


tol = 0.0053
n = 40000; einz_u = einz_d = beide = 0
for _ in range(n):
    a = nah(Tof(Kof(erfunden(UP))), tol); b = nah(Tof(Kof(erfunden(DN))), tol)
    einz_u += a; einz_d += b; beide += (a and b)
print(f"  Toleranz {100 * tol:.2f} % (groesste echte Abweichung: 4/5 bei Down). Erfundene Sektoren: T_Up nah {einz_u / n:.3f}, T_Down nah {einz_d / n:.3f}, beide {beide / n:.4f}")
print("  Das ist die Quote fuer EINE Groesse (T). Die Erkundung hat sechs Groessen und vier Verknuepfungen angesehen; die Quote dafuer steht in k559 Teil C (0.084).")
