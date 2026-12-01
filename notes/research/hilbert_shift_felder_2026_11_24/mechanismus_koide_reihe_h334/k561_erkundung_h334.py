"""k561 (Erkundung H334, kein Test): Mechanismus fuer die Reihe K = 2/3, 3/4, 8/9 (geladene Leptonen, Down, Up)?
Plan: Plan_H334_Mechanismus_Koide_Reihe.md (Commit 84e26a25). Exakte Brueche; Sedenionen wie k552.
Aufruf aus diesem Ordner: python k561_erkundung_h334.py > k561_out.txt
"""
import itertools
import math
from fractions import Fraction as Fr

import numpy as np

N = 16
BETA = 0.5494056
K_REIHE = (Fr(2, 3), Fr(3, 4), Fr(8, 9))            # geladene Leptonen, Down, Up
SEK = ("Leptonen", "Down", "Up")

FORMEN = {
    "K": lambda K: K,
    "1 - K": lambda K: 1 - K,
    "1/K - 1": lambda K: 1 / K - 1,
    "K - 1/3": lambda K: K - Fr(1, 3),
    "K - 2/3": lambda K: K - Fr(2, 3),
    "T = 1/(3K - 1)": lambda K: 1 / (3 * K - 1),
    "rho^2 = tan^2(theta) = 3K - 1": lambda K: 3 * K - 1,
    "cos^2(theta) = 1/(3K)": lambda K: 1 / (3 * K),
    "cos(2 theta) = 2/(3K) - 1": lambda K: 2 / (3 * K) - 1,
    "n = K/(1 - K)": lambda K: K / (1 - K),
}

# ------------------------------------------------------------------------------------------- Teil A
print("=== Teil A: die Reihe in kompakten Formen (exakt) ===")
for nm, f in FORMEN.items():
    print(f"  {nm:32s}: " + ", ".join(f"{s} {f(K)}" for s, K in zip(SEK, K_REIHE)))

# ------------------------------------------------------------------------------------------- Teil B
print("\n=== Teil B: Ladung, G und H im Bestand ===")


def conj(x):
    y = -x.copy(); y[0] = x[0]; return y


def mul(x, y):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])


E = np.eye(N); I16 = np.eye(N)
L8 = np.array([mul(E[8], E[k]) for k in range(N)]).T
R8 = np.array([mul(E[k], E[8]) for k in range(N)]).T
G = -0.5 * L8 - R8
H = R8 @ G
Q = 0.5 * I16 - (1j / 6) * L8 - (1j / 3) * R8
KERN = [0, 8]; DIRS = [i for i in range(N) if i not in KERN]
print(f"Q = 1/2 - (i/6) L(e8) - (i/3) R(e8) = 1/2 + (i/3) G: Rest {np.linalg.norm(Q - (0.5 * I16 + (1j / 3) * G)):.1e}")
for nm, idx in (("Kern", KERN), ("Richtungen", DIRS)):
    ev = np.round(np.linalg.eigvals(Q[np.ix_(idx, idx)]).real, 9)
    hw = sorted(set(np.round(np.linalg.eigvalsh(H[np.ix_(idx, idx)]), 9)))
    print(f"  {nm}: Ladungen {sorted(set(ev))} (je {len(idx) // 2}-fach), Gewicht H = {hw}")
Pp = 0.5 * (I16 - 1j * R8)
for nm, sgn in (("I = +i (positive Frequenz)", 1), ("I = -i", -1)):
    P = 0.5 * (I16 - sgn * 1j * R8)
    qk = np.real((P @ E[0]).conj() @ Q @ (P @ E[0]) / ((P @ E[0]).conj() @ (P @ E[0])))
    qd = np.real((P @ E[1]).conj() @ Q @ (P @ E[1]) / ((P @ E[1]).conj() @ (P @ E[1])))
    print(f"  {nm}: Q = 1/2 {'+' if sgn > 0 else '-'} H/3: Kern {qk:.4f}, Richtungen {qd:.4f}")
print(f"  Spur von H: Kern {np.trace(H[np.ix_(KERN, KERN)]):.0f}, Richtungen {np.trace(H[np.ix_(DIRS, DIRS)]):.0f}, ganz S {np.trace(H):.0f}")
print("  also: geladene Leptonen (H = 3/2, s = +, Q = 1), Neutrinos (3/2, -, 0), Up (1/2, +, 2/3), Down (1/2, -, 1/3)")

KENN = {
    "|Q|": (Fr(1), Fr(1, 3), Fr(2, 3)),
    "Q^2": (Fr(1), Fr(1, 9), Fr(4, 9)),
    "1/|Q|": (Fr(1), Fr(3), Fr(3, 2)),
    "t = 3 (|Q| mod 1)": (Fr(0), Fr(1), Fr(2)),
    "t^2": (Fr(0), Fr(1), Fr(4)),
    "H": (Fr(3, 2), Fr(1, 2), Fr(1, 2)),
    "s": (Fr(1), Fr(-1), Fr(1)),
    "N_c": (Fr(1), Fr(3), Fr(3)),
    "N_c |Q|": (Fr(1), Fr(1), Fr(2)),
    "w (Drehsinn der Familie, H326)": (Fr(-2), Fr(1), Fr(1)),
}
print("Kenngroessen je Sektor (Leptonen, Down, Up):")
for nm, v in KENN.items():
    print(f"  {nm:32s}: {', '.join(str(x) for x in v)}{'' if len(set(v)) == 3 else '   (nicht drei verschiedene Werte; trennt die Sektoren nicht)'}")
LABELS = {nm: v for nm, v in KENN.items() if len(set(v)) == 3}

# ------------------------------------------------------------------------------------------- Teil C
print("\n=== Teil C: exakte Geraden ueber einer Kenngroesse, mit Kontrolle ===")


def geraden(Ks):
    out = []
    for fn, f in FORMEN.items():
        y = [f(K) for K in Ks]
        for ln, x in LABELS.items():
            if (y[1] - y[0]) * (x[2] - x[0]) == (y[2] - y[0]) * (x[1] - x[0]):
                out.append((fn, ln, y, x))
    return out


echt = geraden(K_REIHE)
print(f"Pruefungen: {len(FORMEN)} Formen x {len(LABELS)} Kenngroessen = {len(FORMEN) * len(LABELS)}; exakte Geraden fuer die echte Reihe: {len(echt)}")
for fn, ln, y, x in echt:
    m = (y[1] - y[0]) / (x[1] - x[0]); b = y[0] - m * x[0]
    print(f"  {fn}  =  {b} + ({m}) * [{ln}]    Werte {', '.join(str(v) for v in y)} ueber {', '.join(str(v) for v in x)}")
frs = sorted({Fr(p, q) for q in range(2, 13) for p in range(1, q) if Fr(2, 3) < Fr(p, q) < 1})
paare = [(a, b) for a in frs for b in frs if a < b]
cnt = np.array([len(geraden((Fr(2, 3), a, b))) for a, b in paare])
print(f"Kontrolle: {len(frs)} Brueche mit Nenner <= 12 zwischen 2/3 und 1, {len(paare)} Paare (K_Down < K_Up)")
print(f"  Paare mit mindestens einer Geraden: {int(np.sum(cnt >= 1))} ({100 * np.mean(cnt >= 1):.1f} %); mit mindestens {len(echt)}: {int(np.sum(cnt >= len(echt)))} ({100 * np.mean(cnt >= len(echt)):.1f} %)")
print("  Paare mit Geraden: " + "; ".join(f"({a}, {b}): {c}" for (a, b), c in zip(paare, cnt) if c >= 1))
ueber_t = [(a, b) for a, b in paare if any(g[1].startswith("t = ") and g[0].startswith("T") for g in geraden((Fr(2, 3), a, b)))]
print(f"  Paare, bei denen gerade T eine Gerade ueber t ist: {[(str(a), str(b)) for a, b in ueber_t]}")

# ------------------------------------------------------------------------------------------- Teil D
print("\n=== Teil D: die gefundenen Regeln gegen den Bestand ===")
for fn, ln, y, x in echt:
    m = (y[1] - y[0]) / (x[1] - x[0]); b = y[0] - m * x[0]
    print(f"Regel: {fn} = {b} + ({m}) * [{ln}]")
    if ln.startswith("t = "):
        print(f"   Neutrinos (|Q| = 0, t = 0): {fn.split(' ')[0]} = {b}; fuer T = 1 ist K = 2/3, wie im Bestand gesetzt (keine Pruefung, K der Neutrinos ist nicht gemessen)")
print("Zahlen, die in den Regeln stehen, und wo sie im Bestand vorkommen (Zaehlung, keine Herleitung):")
for d, nm in ((1, "R"), (2, "C"), (4, "H"), (8, "O")):
    print(f"   hermitesche 3x3-Formen ueber {nm}: {3 + 3 * d} Dimensionen, davon mit Dreiersymmetrie {1 + d}, brechend {2 + 2 * d}")
print("   Spur von H: 3 (Kern), 7 (Richtungen), 10 (ganz S); Gewichte 3/2 und 1/2; Bloecke: Kern 2, Leptonblock 4, farbige Bilder 3 x 4")
print("   Die 5 kommt vor als Zahl der Formen mit Dreiersymmetrie ueber H (1 + 4). Die Regel T = 1 - t/5 hiesse dann '5 - t von 5';")
print("   eine Rechnung im Bestand, die t Einheiten aus diesen 5 herausnimmt, gibt es nicht.")
print("   Die Form cos^2(theta) = (5 - t)/(10 - t) hat 5 und 10; 10 ist auch die Spur von H und die Zahl der brechenden Formen ueber H.")

# ------------------------------------------------------------------------------------------- Teil E
print("\n=== Teil E: Lage auf der Hoehenlinie (Bericht) ===")
for s, K in zip(SEK, K_REIHE):
    r2 = 3 * K - 1; th = math.degrees(math.atan(math.sqrt(float(r2))))
    print(f"  {s:9s}: tan^2(theta) = {r2}, theta = {th:.3f} Grad; unter J (tan -> 1/tan): tan^2 = {1 / r2} = T")
print(f"  Lichtpunkt (J-fest): tan^2 = 1; Materie-Frame: beta_sym^2 = {BETA ** 2:.5f}; 2 beta_sym^2 = {2 * BETA ** 2:.5f} (T_Up = 3/5 = 0.6; in H329 gesehen)")
print("  k376 hatte bei M_Z 48.1 Grad (Down) und 52.2 Grad (Up) gemessen; die Vermutung setzt 48.190 und 52.239.")
