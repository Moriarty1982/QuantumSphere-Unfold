"""k553 (Test H326): Sind die Struktur aus H125 (Familien-su(2), Blockvorzeichen) und die Zeit-Einheit R(e8) aus H325 dieselbe Aussage?
Vorab: Vorab_H326_S1_Zeiteinheit.md (Commit 4708265b). Sedenionen wie k552; Vergleichstafel aus dem Familien-Modul von H125.
Aufruf aus diesem Ordner: python k553_test_h326.py > k553_out.txt
"""
import importlib.util
import itertools
import math
import os

import numpy as np
from scipy.linalg import expm, polar

HERE = os.path.dirname(os.path.abspath(__file__))
N = 16


def conj(x):
    y = -x.copy(); y[0] = x[0]; return y


def mul_rek(x, y):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])


E = np.eye(N); I16 = np.eye(N)
TT = np.array([[mul_rek(E[i], E[j]) for j in range(N)] for i in range(N)])   # TT[i, j] = e_i e_j
Lm = [TT[a].T.copy() for a in range(N)]                                       # L_a e_k = e_a e_k
Rm = [TT[:, a].T.copy() for a in range(N)]                                    # R_a e_k = e_k e_a
G = -0.5 * Lm[8] - Rm[8]
C = np.diag([1.0] * 8 + [-1.0] * 8)
HN = [0, 7, 8, 15]; COL = [i for i in range(N) if i not in HN]
KERN = [0, 8]; DIRS = [i for i in range(N) if i not in KERN]
BLOCKS = (("Leptonblock H_n", HN), ("farbiger Block", COL))


def blk(M, idx):
    return M[np.ix_(idx, idx)]


def nrm(M):
    return float(np.linalg.norm(M))


def S(t):
    return expm(t * G)


# ------------------------------------------------------------------------------------------- Teil A
print("=== Teil A: gemeinsamer Raum ===")
spec = importlib.util.spec_from_file_location("sr", os.path.join(HERE, "..", "..", "op3_sedenion_reference_2026_11_13.py"))
sr = importlib.util.module_from_spec(spec); spec.loader.exec_module(sr)
T2 = np.array([[sr.smul(sr.su(i), sr.su(j)) for j in range(N)] for i in range(N)])
print(f"Tafel k552 (mul_rek) gegen Tafel des Familien-Moduls (H125): groesste Abweichung {np.max(np.abs(TT - T2)):.1e}")
print(f"e7 e8 = {'+' if TT[7, 8][15] > 0 else '-'}e15; Leptonblock {HN}, farbig {COL}; Kern {KERN}, Richtungen: 14")
off = max(nrm(M[np.ix_(HN, COL)]) + nrm(M[np.ix_(COL, HN)]) for a in (7, 8, 15) for M in (Lm[a], Rm[a]))
print(f"L und R von e7, e8, e15 lassen beide Bloecke fest (Kopplung {off:.1e}); G blockdiagonal: {nrm(G[np.ix_(HN, COL)]):.1e}")
print(f"R^2 = -1 und L^2 = -1 fuer e7, e8, e15: {all(nrm(M @ M + I16) < 1e-12 for a in (7, 8, 15) for M in (Lm[a], Rm[a]))}")

# ------------------------------------------------------------------------------------------- Teil B
print("\n=== Teil B: Blockvorzeichen von H125 aus 'L gegen R' ===")
Tm = {a: -Lm[a] @ Rm[a] for a in range(1, N)}
ok = all(nrm(Tm[a] - np.diag([1.0 if i in (0, a) else -1.0 for i in range(N)])) < 1e-12 for a in range(1, N))
print(f"T_a = -L_a R_a ist +1 auf span(1, e_a) und -1 sonst, fuer alle a = 1..15: {ok}  (also L_a = T_a R_a; H266 ist der Fall a = 8)")
Sig = 0.5 * (Rm[7] @ Rm[8] - Rm[8] @ Rm[7]) @ Rm[15]          # [R7, R8] = -2 Sigma R15
SigL = -0.5 * (Lm[7] @ Lm[8] - Lm[8] @ Lm[7]) @ Lm[15]        # [L7, L8] = +2 Sigma_L L15
dS = np.diag(Sig)
print(f"Sigma aus [R7, R8] = -2 Sigma R15: diagonal (Rest {nrm(Sig - np.diag(dS)):.1e}); Leptonblock {sorted(set(np.round(dS[HN], 12)))}, farbig {sorted(set(np.round(dS[COL], 12)))}")
print(f"Sigma = T7 T8 T15: Rest {nrm(Sig - Tm[7] @ Tm[8] @ Tm[15]):.1e}")
print(f"Linkswirkung: [L7, L8] = +2 Sigma_L L15 mit Sigma_L = Sigma: Rest {nrm(SigL - Sig):.1e}  (L traegt auf jedem Block das umgekehrte Vorzeichen von R; k361)")
trip = []
for a in range(1, N):
    for b in range(a + 1, N):
        v = TT[a, b]; c = int(np.argmax(np.abs(v))); s = float(v[c])
        if c > b:
            trip.append((a, b, c, s))
good = diagbad = 0
for a, b, c, s in trip:
    Sg = 0.5 * s * (Rm[a] @ Rm[b] - Rm[b] @ Rm[a]) @ Rm[c]
    if nrm(Sg - np.diag(np.diag(Sg))) > 1e-12 or nrm(np.abs(np.diag(Sg)) - 1) > 1e-12:
        diagbad += 1
    elif nrm(Sg - Tm[a] @ Tm[b] @ Tm[c]) < 1e-12:
        good += 1
print(f"ohne Kriterium: alle Tripel a < b < c mit e_a e_b = +-e_c: {len(trip)}; Sigma_abc = T_a T_b T_c in {good}; Sigma_abc kein Vorzeichenoperator in {diagbad}")

# ------------------------------------------------------------------------------------------- Teil C
print("\n=== Teil C: Seite der Familie und Zeit-Einheit des Blocks ===")
for name, idx in BLOCKS:
    Gb = blk(G, idx)
    Uo, Hb = polar(Gb); Ib = -Uo
    print(f"{name}: Polarfaktor von G: |I - R8| = {nrm(Ib - blk(Rm[8], idx)):.1e}, |I - L8| = {nrm(Ib - blk(Lm[8], idx)):.1e}, |I + L8| = {nrm(Ib + blk(Lm[8], idx)):.1e}; "
          f"Spektrum H {sorted(set(np.round(np.linalg.eigvalsh(Hb), 12)))}")
    for sides in itertools.product("LR", repeat=3):
        X = [blk((Lm if sd == "L" else Rm)[a], idx) for sd, a in zip(sides, (7, 8, 15))]
        lam = []; res = 0.0
        for (p, q, r) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
            Cm = X[p] @ X[q] - X[q] @ X[p]
            l = np.sum(Cm * X[r]) / np.sum(X[r] * X[r]); lam.append(l); res = max(res, nrm(Cm - l * X[r]))
        closes = res < 1e-10 and min(abs(l) for l in lam) > 1e-10 and max(lam) - min(lam) < 1e-10
        isI = "X8 = +I" if nrm(X[1] - Ib) < 1e-10 else ("X8 = -I" if nrm(X[1] + Ib) < 1e-10 else "X8 nicht +-I")
        print(f"  ({', '.join(sides)}): [X7,X8], [X8,X15], [X15,X7] -> lambda {np.round(lam, 6)}, Rest {res:.1e}: {'schliesst' if closes else 'schliesst nicht'}; {isI}")

# ------------------------------------------------------------------------------------------- Teil D
print("\n=== Teil D: Orientierung der Familie relativ zum Fluss S(theta) = exp(theta G) ===")


def bargmann(Gs):
    Ps = []
    for g in Gs:
        w, V = np.linalg.eigh(0.5j * g)
        Vp = V[:, w > 0]; Ps.append(Vp @ Vp.conj().T)
    r = int(round(np.trace(Ps[0]).real))
    return np.trace(Ps[0] @ Ps[1] @ Ps[2]) / r


sense = {}
for name, idx in BLOCKS:
    R7, R8b, R15 = (blk(Rm[a], idx) for a in (7, 8, 15))
    rows = []
    for zw, sg in (("Zweig +theta", 1), ("Spiegelzweig -theta", -1)):
        worst = 0.0; om = []
        for th in (0.1, 0.25, 0.4):
            Sb = blk(S(sg * th), idx); A = Sb @ R7 @ Sb.T
            c7 = np.sum(A * R7) / np.sum(R7 * R7); c15 = np.sum(A * R15) / np.sum(R15 * R15)
            worst = max(worst, nrm(A - c7 * R7 - c15 * R15)); om.append(math.atan2(c15, c7) / th)
        rows.append((zw, om, worst))
        if sg == 1:
            sense[name] = om[0]
    B = bargmann([R7, R8b, R15])
    for zw, om, worst in rows:
        print(f"{name}, {zw}: S R7 S^-1 = cos(w theta) R7 + sin(w theta) R15 mit w = {np.round(om, 9)} (Rest {worst:.1e})")
    print(f"  Bargmann-Invariante (wie k252): B = {B.real:+.4f}{B.imag:+.4f}i")
print(f"Drehsinn 7 -> 15 laengs des Flusses: Leptonen {sense['Leptonblock H_n']:+.6f}, farbig {sense['farbiger Block']:+.6f}; Verhaeltnis {sense['Leptonblock H_n'] / sense['farbiger Block']:+.6f}")
print(f"Spiegel: C R_a C = +-R_a? {[('+' if nrm(C @ Rm[a] @ C - Rm[a]) < 1e-12 else ('-' if nrm(C @ Rm[a] @ C + Rm[a]) < 1e-12 else '?')) for a in (7, 8, 15)]} fuer a = 7, 8, 15; C G C = -G: {nrm(C @ G @ C + G):.1e}")

# ------------------------------------------------------------------------------------------- Teil E
print("\n=== Teil E: Bruecke zwischen Richtungsphase (H325) und Familien-Orientierung (H125) ===")


def u(ph, i):
    return math.cos(ph) * E[i] + math.sin(ph) * E[i + 8]


th = math.pi / 6
for i in range(1, 8):
    x0 = u(2 * math.pi / 3, i); x1 = S(th) @ x0
    d = math.atan2(x1 @ (Rm[8] @ x0), x1 @ x0)
    where = "Leptonblock" if i in HN else "farbig"
    print(f"  Richtungsfeld u(phi, e{i}) (Partner e{i + 8}; {where}): Phase bezueglich I = R8 nach theta = 30 Grad: {math.degrees(d):+.4f} Grad")
print("Familien-Erzeuger gegen die Zeit-Einheit I = R8 (auf den Bloecken):")
for name, idx in BLOCKS:
    R7, Ib, R15 = (blk(Rm[a], idx) for a in (7, 8, 15))
    k1 = np.sum((Ib @ R7) * R15) / np.sum(R15 * R15); r1 = nrm(Ib @ R7 - k1 * R15)
    Cm = R7 @ R15 - R15 @ R7; mu = np.sum(Cm * Ib) / np.sum(Ib * Ib); r2 = nrm(Cm - mu * Ib)
    anti = nrm(Ib @ R7 + R7 @ Ib)
    print(f"  {name}: I R7 = {k1:+.0f} R15 (Rest {r1:.1e}); [R7, R15] = {mu:+.0f} I (Rest {r2:.1e}); I antivertauscht mit R7: {anti:.1e}")
print("Frequenz der Familie laengs des Flusses (Teil D) gegen Frequenz der Richtungsfelder:")
for name, idx in BLOCKS:
    print(f"  {name}: Familie {sense[name]:+.3f}, Richtungsfelder -0.500")
