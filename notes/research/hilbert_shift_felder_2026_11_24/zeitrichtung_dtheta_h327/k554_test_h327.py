"""k554 (Test H327): Gibt die Feldgleichung D_theta selbst eine Zeitrichtung laengs G vor?
Vorab: Vorab_H327_Zeitrichtung_Feldgleichung.md (Commit 74be49b8; vor dem Umsetzen auf main 7f00514a, gleicher Inhalt).
D_theta f = d0 f + sum_i L(u_i(theta)) d_i f + L(e8) d8 f, u_i(theta) = cos(theta) e_i + sin(theta) e_(i+8) (wie k542).
Aufruf aus diesem Ordner: python k554_test_h327.py > k554_out.txt
"""
import itertools
import math

import numpy as np
from scipy.linalg import expm

rng = np.random.default_rng(554)
N = 16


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
LB = [np.array([mul(E[i], E[k]) for k in range(N)]).T for i in range(N)]
RB = [np.array([mul(E[k], E[i]) for k in range(N)]).T for i in range(N)]
L8, R8 = LB[8], RB[8]
G = -0.5 * L8 - R8
T8 = -L8 @ R8
C = np.diag([1.0] * 8 + [-1.0] * 8)
K0 = np.diag([1.0] + [-1.0] * 15)
KERN = [0, 8]; DIRS = [i for i in range(N) if i not in KERN]


def nrm(M):
    return float(np.linalg.norm(M))


def Lu(i, th):
    return math.cos(th) * LB[i] + math.sin(th) * LB[i + 8]


def S(t):
    return expm(t * G)


def units(th):
    return [Lu(i, th) for i in range(1, 8)] + [L8]


# ------------------------------------------------------------------------------------------- Teil A
print("=== Teil A: Kovarianz, S(theta) L(e_i) S(-theta) gegen L(u_i(kappa theta)) ===")
print(f"[G, L(e8)] = {nrm(G @ L8 - L8 @ G):.1e}; [L(e8), R(e8)] = {nrm(L8 @ R8 - R8 @ L8):.1e}")
kap = []; worst = 0.0; worst8 = 0.0
for th in (0.2, 0.5, 1.1, -0.7):
    St = S(th); Sm = S(-th)
    worst8 = max(worst8, nrm(St @ L8 @ Sm - L8))
    for i in range(1, 8):
        A = St @ LB[i] @ Sm
        c1 = np.sum(A * LB[i]) / np.sum(LB[i] * LB[i]); c2 = np.sum(A * LB[i + 8]) / np.sum(LB[i + 8] * LB[i + 8])
        worst = max(worst, nrm(A - c1 * LB[i] - c2 * LB[i + 8])); kap.append(math.atan2(c2, c1) / th)
print(f"S L(e_i) S^-1 = cos(k theta) L(e_i) + sin(k theta) L(e_(i+8)), i = 1..7, vier Winkel: Rest {worst:.1e}; kappa zwischen {min(kap):+.9f} und {max(kap):+.9f}")
print(f"S L(e8) S^-1 = L(e8): Rest {worst8:.1e}")
KAPPA = float(np.mean(kap))
comG = max(nrm((G @ LB[i] - LB[i] @ G) - KAPPA * LB[i + 8]) for i in range(1, 8))
print(f"infinitesimal: [G, L(e_i)] = kappa L(e_(i+8)) mit kappa = {KAPPA:+.6f}: Rest {comG:.1e}")
print(f"also D_(kappa theta) = S(theta) D_0 S(-theta): G erzeugt die Familie D_theta (K1), mit Schrittweite kappa = {KAPPA:+.3f}")

# ------------------------------------------------------------------------------------------- Teil B
print("\n=== Teil B: Fluss von G als Entwicklung in x0 ===")
A8 = L8 @ G
print(f"L(e8) G = 1/2 + T8 (Rest {nrm(A8 - (0.5 * I16 + T8)):.1e}); auf dem Kern {sorted(set(np.round(np.diag(A8)[KERN], 12)))}, auf den Richtungen {sorted(set(np.round(np.diag(A8)[DIRS], 12)))}")


def uvec(ph, i):
    v = np.zeros(N); v[i] = math.cos(ph); v[i + 8] = math.sin(ph); return v


reell = E[0] + sum(uvec(0.0, i) for i in (1, 2, 4))        # C-festes ("reelles") Feld: Kern 1, Richtungsphase 0
worstB = 0.0
for th in (0.0, 0.3, math.pi / 6):
    for F0 in [reell] + [rng.normal(size=N) for _ in range(5)]:
        for c in (1.0, -1.0, 0.37):
            for _ in range(20):
                x0, x8 = rng.normal(size=2)
                F = expm(c * x8 * A8) @ F0
                f = S(c * x0) @ F
                d0 = c * (G @ f)                       # d/dx0
                d8 = S(c * x0) @ (c * (A8 @ F))        # d/dx8
                worstB = max(worstB, nrm(d0 + L8 @ d8) / max(1.0, nrm(f)))
print(f"f = S(c x0) exp(c x8 (1/2 + T8)) F0, homogen in x_i: Rest von D_theta f <= {worstB:.1e} (jedes theta, c = +1, -1, 0.37, reelles Feld und Zufallsfelder)")
print("  Tiefenraten (elliptische Lesart, x0 reell): Kern exp(+3c/2 x8), Richtungen exp(-c/2 x8)")
for c in (1.0, -1.0):
    kern_ab = (1.5 * c < 0); rich_ab = (-0.5 * c < 0)
    print(f"  c = {c:+.0f}: auf der Seite x8 > 0 klingt ab: Kern {'ja' if kern_ab else 'nein'}, Richtungen {'ja' if rich_ab else 'nein'}  -> beide: {'ja' if kern_ab and rich_ab else 'nein'}")
print("Minkowski-Zeit (x0 = i t, d0 = -i d_t): f = S(c t) exp(-i c x8 (1/2 + T8)) F0")
worstM = 0.0
for F0 in [reell.astype(complex)] + [rng.normal(size=N) + 1j * rng.normal(size=N) for _ in range(5)]:
    for c in (1.0, -1.0):
        for _ in range(20):
            t, x8 = rng.normal(size=2)
            F = expm(-1j * c * x8 * A8) @ F0
            f = S(c * t) @ F
            dt = c * (G @ f); d8 = S(c * t) @ (-1j * c * (A8 @ F))
            worstM = max(worstM, nrm(-1j * dt + L8 @ d8) / max(1.0, nrm(f)))
print(f"  Rest von D_theta f <= {worstM:.1e}")
Iop = R8
for lab, sgn in (("I F0 = +i F0 (positive Frequenz fuer c > 0)", +1), ("I F0 = -i F0", -1)):
    P = 0.5 * (I16 - sgn * 1j * Iop)                      # Projektor auf I = sgn*i
    out = []
    for name, idx, h in (("Kern", KERN, 1.5), ("Richtungen", DIRS, 0.5)):
        v = np.zeros(N, complex); v[idx[0]] = 1.0; v = P @ v
        # Zeit: S(ct) v = exp(-c t I H) v = exp(-i sgn c h t) v ; Tiefe: exp(-i c x8 a) v mit a = Eigenwert von 1/2 + T8
        a = 1.5 if name == "Kern" else -0.5
        om = sgn * h; k8 = -a                             # Phase exp(-i c (om t - k8 x8))  [fuer c = 1]
        vph = om / k8
        chk = nrm(S(0.3) @ v - np.exp(-1j * sgn * h * 0.3) * v) + nrm(expm(-1j * 0.3 * A8) @ v - np.exp(-1j * a * 0.3) * v)
        out.append(f"{name}: Phase exp(-i c ({om:+.1f} t - ({k8:+.1f}) x8)), Laufrichtung in x8: {'+' if vph > 0 else '-'} (|v| = {abs(vph):.0f}; Kontrolle {chk:.1e})")
    print(f"  {lab}: " + "; ".join(out))
pol = (I16 - 1j * L8) @ E[0]
print(f"  Polarisation aus H318, (1 - i L(e8)) 1 = 1 - i e8: I-Eigenwert {complex(np.round((pol.conj() @ (Iop @ pol)) / (pol.conj() @ pol), 12))} (also I = +i); (1 + i L(e8)) 1: I = -i")
print("  ein reelles Feld ist die Summe beider I-Anteile: je Anteil eine Laufrichtung, zusammen eine stehende Welle in der Tiefe")
print(f"Gleichwertig (mit Teil A): laeuft theta mit x0, theta = kappa c x0, dann erfuellt g = S(-c x0) f die Gleichung D_0 g + c G g = 0 (G als Zusatzterm)")
chk = 0.0
for _ in range(10):
    c = rng.normal(); x0 = rng.normal(); g = rng.normal(size=N); gi = [rng.normal(size=N) for _ in range(9)]     # g und seine 9 Ableitungen am Punkt
    St = S(c * x0); un = units(KAPPA * c * x0)
    lhs = (c * G @ St @ g + St @ gi[0]) + sum(un[j] @ (St @ gi[j + 1]) for j in range(8))
    un0 = units(0.0)
    rhs = St @ (gi[0] + sum(un0[j] @ gi[j + 1] for j in range(8)) + c * G @ g)
    chk = max(chk, nrm(lhs - rhs))
print(f"  D_(kappa c x0) (S(c x0) g) = S(c x0) (D_0 g + c G g): Rest {chk:.1e}")

# ------------------------------------------------------------------------------------------- Teil C
print("\n=== Teil C: Symmetrien der Feldgleichung und Richtung des Flusses ===")
ZS = (("1", I16), ("C", C), ("K0", K0), ("C K0", C @ K0))
TH = 0.4
sym = []
for zl, Z in ZS:
    for sg in itertools.product((1, -1), repeat=9):          # Vorzeichen fuer x0, x1..x7, x8
        s0, si, s8 = sg[0], sg[1:8], sg[8]
        for eps in (1, -1):
            if s0 != eps:
                continue
            if nrm(s8 * Z @ L8 @ Z - eps * L8) > 1e-12:
                continue
            for thp in (1, -1):
                if all(nrm(si[i - 1] * Z @ Lu(i, TH) @ Z - eps * Lu(i, thp * TH)) < 1e-12 for i in range(1, 8)):
                    ZG = Z @ G @ Z
                    g = 1 if nrm(ZG - G) < 1e-12 else (-1 if nrm(ZG + G) < 1e-12 else 0)
                    sym.append((zl, s0, si, s8, eps, thp, g))
print(f"geprueft: 4 Operatoren x 512 Koordinatenspiegelungen x 2 x 2; Symmetrien (D_theta -> eps D_theta'): {len(sym)}")
for zl, s0, si, s8, eps, thp, g in sym:
    cflip = s0 * g
    print(f"  Z = {zl:4s}; x0 {s0:+d}, x1..x7 {''.join('+' if s > 0 else '-' for s in si)}, x8 {s8:+d}; D -> {eps:+d} D; theta -> {thp:+d} theta; G -> {g:+d} G; "
          f"Fluss c -> {cflip:+d} c")
flips = [s for s in sym if s[1] * s[6] == -1]
print(f"Symmetrien mit c -> -c: {len(flips)} von {len(sym)}")
print("K0-Kontrolle: K0 L(a) K0 = R(conj a) (aus Links wird Rechts): Rest " + f"{max(nrm(K0 @ LB[i] @ K0 + RB[i]) for i in range(1, 16)):.1e}")

# ------------------------------------------------------------------------------------------- Teil D
print("\n=== Teil D: woran die Richtung haengt (Bericht) ===")
for zl, s0, si, s8, eps, thp, g in flips:
    what = []
    if s0 < 0: what.append("x0")
    if any(s < 0 for s in si): what.append("x1..x7 (" + str(sum(1 for s in si if s < 0)) + " von 7)")
    if s8 < 0: what.append("Tiefe x8")
    if thp < 0: what.append("theta")
    if zl != "1": what.append("Kopienhaelfte (" + zl + ")")
    print(f"  c -> -c zusammen mit Umkehr von: {', '.join(what)}")
