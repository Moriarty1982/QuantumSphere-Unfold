"""H367 / k595b. Unabhaengige Gegenprobe in Python (SymPy, exakt) mit der Sedenion-Tabelle des Repos.

Quantisiert die drei Querimpulse eines Tripels des H270-Symbols auf S^3: p_a -> 2 J_R,a.
Prueft exakt: H^2-Minimalpolynom, BB^dag = k(k+2) C, C H^2 C = (k(k+2)+p8^2) C,
und zerlegt A H^2 A auf den Richtungen (nachtraeglich).
"""
import sys
from itertools import combinations
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from qam.recipes.hs_tower import basis_table  # noqa: E402

N = 16
index, sign = basis_table(4)


def left(unit):
    m = sp.zeros(N)
    for col in range(N):
        m[index[unit][col], col] = sign[unit][col]
    return m


L = {i: left(i) for i in range(N)}
one = sp.eye(N)
C = sp.diag(*[int(i in (0, 8)) for i in range(N)])
A = one - C


def spin(k):
    j = sp.Rational(k, 2)
    ms = [j - s for s in range(k + 1)]
    jp = sp.zeros(k + 1)
    for c in range(1, k + 1):
        jp[c - 1, c] = sp.sqrt(j * (j + 1) - ms[c] * (ms[c] + 1))
    jm = jp.H
    return [(jp + jm) / 2, (jp - jm) / (2 * sp.I), sp.diag(*ms)]


def kron(a, b):
    return sp.kronecker_product(a, b)


def ham(t, k, p8, js):
    h = sp.zeros(N * (k + 1))
    for r in range(3):
        h += kron(sp.I * L[t[r]], 2 * js[r])
    return h + p8 * kron(sp.I * L[8], sp.eye(k + 1))


def is_zero(m):
    return all(sp.simplify(x) == 0 for x in m)


lines = [t for t in combinations(range(1, 8), 3) if index[t[0]][t[1]] == t[2]]
print("Fano-Geraden in der Repo-Konvention:", lines)
for mu in range(1, 9):
    for nu in range(1, 9):
        assert L[mu] * L[nu] + L[nu] * L[mu] == -2 * (mu == nu) * one
print("Clifford {L_mu, L_nu} = -2 delta fuer mu, nu = 1..8: exakt.")

p8 = sp.symbols("p8", real=True)
checked = 0
for t in combinations(range(1, 8), 3):
    for tt in (t, (t[1], t[0], t[2])):
        for k in (1, 2):
            js = spin(k)
            h = ham(tt, k, p8, js)
            h2 = (h * h).applyfunc(sp.expand)
            Ik = sp.eye(N * (k + 1))
            Ck, Ak = kron(C, sp.eye(k + 1)), kron(A, sp.eye(k + 1))
            assert is_zero((h2 - (k**2 + p8**2) * Ik) * (h2 - ((k + 2) ** 2 + p8**2) * Ik))
            assert is_zero(Ck * h * Ak * h * Ck - k * (k + 2) * Ck)
            assert is_zero(Ck * h2 * Ck - (k * (k + 2) + p8**2) * Ck)
            checked += 1
print(f"{checked} Faelle (35 Tripel x 2 Orientierungen x k=1,2, p8 symbolisch): Minimalpolynom,"
      " BB^dag = k(k+2) C und C H^2 C = (k(k+2)+p8^2) C exakt.")

# Hoehere Grade auf einer Geraden und einer Nicht-Geraden, p8 symbolisch
for t in (lines[0], (1, 2, 4) if (1, 2, 4) not in lines else (1, 2, 5)):
    for k in range(3, 7):
        js = spin(k)
        h = ham(t, k, p8, js)
        Ck, Ak = kron(C, sp.eye(k + 1)), kron(A, sp.eye(k + 1))
        assert is_zero(Ck * h * Ak * h * Ck - k * (k + 2) * Ck)
    print(f"Tripel {t}: BB^dag = k(k+2) C exakt fuer k = 3..6.")

# Nachtraeglich: Zerlegung von A H^2 A bei p8 = 0
print("Nachtraeglich, p8 = 0, Tripel", lines[0])
for k in (1, 2, 3):
    js = spin(k)
    h = ham(lines[0], k, 0, js)
    Ak = kron(A, sp.eye(k + 1))
    Ck = kron(C, sp.eye(k + 1))
    aha = (Ak * h * Ak).applyfunc(sp.expand)
    bdb = (Ak * h * Ck * h * Ak).applyfunc(sp.expand)
    full = (Ak * h * h * Ak).applyfunc(sp.expand)
    ev = lambda m: {sp.nsimplify(key): val for key, val in m.eigenvals().items()}
    print(f"  k={k}: (AHA)^2 Eigenwerte {ev((aha*aha).applyfunc(sp.expand))}; B^dag B {ev(bdb)}; "
          f"A H^2 A {ev(full)}; Pruefwert k(k+2)+4 = {k*(k+2)+4}")
