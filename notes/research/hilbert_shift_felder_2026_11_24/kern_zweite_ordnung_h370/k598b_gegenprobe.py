"""H370 / k598b. Unabhaengige Gegenprobe in Python (NumPy, ganzzahlige Matrizen; Nullraum per SVD mit Toleranz)
mit der Sedenion-Tabelle des Repos (qam/recipes/hs_tower.py).

Flacher Dirac-Operator D = sum_mu Gamma_mu d/dy_mu auf C^16 (x) P_n (R^4, Tripel T plus Tiefe e8),
Gamma_mu = L(e_u), u in (t1, t2, t3, 8). Faserweise Ordnung: kron(Gamma, Polynommatrix).
Fuer alle 35 Tripel, n = 0..3: wachsende Loesungen S_n = ker D, Raenge von C S_n, C xslash S_n, A S_n, A xslash S_n,
Harmonizitaet beider Aeste, Kelvin-Pruefung bei t = (1,2,3), n = 1.
"""
import sys
from itertools import combinations
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from qam.recipes.hs_tower import basis_table  # noqa: E402

N = 16
index, sign = basis_table(4)


def left(u):
    m = np.zeros((N, N), dtype=np.int64)
    for col in range(N):
        m[index[u][col], col] = sign[u][col]
    return m


L = {i: left(i) for i in range(N)}
C = np.diag([int(i in (0, 8)) for i in range(N)])
A = np.eye(N, dtype=np.int64) - C


def mons(n):
    return [m for m in np.ndindex(*(n + 1,) * 4) if sum(m) == n][::-1]


def opmat(n, m, f):
    src, dst = mons(n), {e: i for i, e in enumerate(mons(m))}
    out = np.zeros((len(dst), len(src)), dtype=np.int64)
    for j, e in enumerate(src):
        for e2, c in f(e).items():
            out[dst[e2], j] += c
    return out


def dmat(n, v):  # d/dy_v : P_n -> P_{n-1}
    def f(e):
        if e[v] == 0:
            return {}
        e2 = list(e); e2[v] -= 1
        return {tuple(e2): e[v]}
    return opmat(n, n - 1, f)


def mmat(n, v):  # y_v * : P_n -> P_{n+1}
    def f(e):
        e2 = list(e); e2[v] += 1
        return {tuple(e2): 1}
    return opmat(n, n + 1, f)


def lap(n):  # P_n -> P_{n-2}
    return sum(dmat(n - 1, v) @ dmat(n, v) for v in range(4))


def gam(t):
    return [L[u] for u in (*t, 8)]


def dirac(t, n):
    if n == 0:
        return np.zeros((0, N), dtype=np.int64)
    g = gam(t)
    return sum(np.kron(g[v], dmat(n, v)) for v in range(4))


def xslash(t, n):
    g = gam(t)
    return sum(np.kron(g[v], mmat(n, v)) for v in range(4))


def nullspace(M, ncols):
    if M.shape[0] == 0:
        return np.eye(ncols)
    u, s, vt = np.linalg.svd(M.astype(float))
    tol = 1e-9
    r = int((s > tol).sum())
    # Luecke der Singulaerwerte zur Dokumentation
    gap = (s[r - 1], s[r] if r < len(s) else 0.0) if r > 0 else (0.0, 0.0)
    return vt[r:].T, gap


def rk(M):
    if M.size == 0:
        return 0
    return int(np.linalg.matrix_rank(M.astype(float), tol=1e-8))


print("Nullraum: numerisch per SVD (Toleranz 1e-9); Raenge per matrix_rank (Toleranz 1e-8)")
results = {n: set() for n in range(4)}
harm_ok = {n: True for n in range(4)}
minsv = 1e9
maxnull = 0.0
for t in combinations(range(1, 8), 3):
    for n in range(4):
        dim = len(mons(n))
        M = dirac(t, n)
        if n == 0:
            S = np.eye(N)
        else:
            S, gap = nullspace(M, N * dim)
            minsv = min(minsv, gap[0])
            maxnull = max(maxnull, gap[1])
            assert np.abs(M @ S).max() < 1e-9
        Xs = xslash(t, n)
        dec = Xs @ S
        cI, aI = np.kron(C, np.eye(dim)), np.kron(A, np.eye(dim))
        dim1 = len(mons(n + 1))
        cI1, aI1 = np.kron(C, np.eye(dim1)), np.kron(A, np.eye(dim1))
        tup = (S.shape[1], rk(cI @ S), rk(cI1 @ dec), rk(aI @ S), rk(aI1 @ dec))
        results[n].add(tup)
        # Harmonizitaet aller Komponenten (Grad >= 2)
        if n >= 2:
            lp = np.kron(np.eye(N), lap(n))
            harm_ok[n] &= bool(np.abs(lp @ S).max() < 1e-8)
        lp1 = np.kron(np.eye(N), lap(n + 1))
        if n + 1 >= 2:
            harm_ok[n] &= bool(np.abs(lp1 @ dec).max() < 1e-8)
        # D auf wachsendem Zweig auch Kern der Komponenten (C, A zerlegen Faser diagonal)
print(f"kleinster nicht verschwindender Singulaerwert (Gap oben) = {minsv:.3e}, groesster 'Null'-Singulaerwert = {maxnull:.3e}")
print("Raenge (Loesungen, Kern wachsend, Kern abfallend, Richtungen wachsend, Richtungen abfallend) je n ueber alle 35 Tripel:")
expected = {0: (16, 2, 8, 14, 16), 1: (48, 8, 18, 48, 48), 2: (96, 18, 32, 96, 96), 3: (160, 32, 50, 160, 160)}
for n in range(4):
    print(f"  n = {n}: Menge = {sorted(results[n])}  erwartet {expected[n]}  uebereinstimmend: {results[n] == {expected[n]}}"
          f"  | Kernraenge 2(m+1)^2: wachsend m=n: {2*(n+1)**2}, abfallend m=n+1: {2*(n+2)**2}")
print("Harmonische Komponenten (Laplace = 0, Grad >= 2, beide Aeste, alle Komponenten, 35 Tripel):")
for n in range(4):
    print(f"  n = {n}: wachsend (Grad {n}){' geprueft' if n >= 2 else ' nicht noetig (Grad<2)'}, abfallend (Grad {n+1}) geprueft: {harm_ok[n]}")

# Kelvin-Pruefung t=(1,2,3), n=1
t, n = (1, 2, 3), 1
rng = np.random.default_rng(12345)
S, _ = nullspace(dirac(t, n), N * len(mons(n)))
coef = rng.standard_normal(S.shape[1])
psi_c = S @ coef  # faserweise Koeffizienten in P_1
ms = mons(n)
g = gam(t)
G = [g[v].astype(float) for v in range(4)]


def poly_eval(c, deg, y):
    mm = mons(deg)
    vals = np.array([np.prod(np.power(y, np.array(e))) for e in mm])
    return c.reshape(N, len(mm)) @ vals


def psi(y):
    return poly_eval(psi_c, n, y)


def psit(y):
    xs_psi = sum(G[v] * y[v] for v in range(4)) @ psi(y)
    return xs_psi / (y @ y) ** ((2 * n + 4) / 2)


h = 1e-4
maxres = 0.0
maxpsi = 0.0
for _ in range(20):
    y = rng.uniform(0.5, 1.5, 4) * rng.choice([-1, 1], 4)
    Dpsi = np.zeros(N)
    for v in range(4):
        e = np.zeros(4); e[v] = h
        Dpsi += G[v] @ (psit(y + e) - psit(y - e)) / (2 * h)
    maxres = max(maxres, np.abs(Dpsi).max())
    maxpsi = max(maxpsi, np.abs(psit(y)).max())
print(f"Kelvin t=(1,2,3), n=1: max |D psi~| = {maxres:.3e}, max |psi~| = {maxpsi:.3e}, relativ = {maxres/maxpsi:.3e}")
ratios = []
for _ in range(20):
    y = rng.uniform(0.5, 1.5, 4) * rng.choice([-1, 1], 4)
    a, b = psit(2 * y), psit(y)
    for i in (0, 8):
        if abs(b[i]) > 1e-6:
            ratios.append(a[i] / b[i])
ratios = np.array(ratios)
print(f"Homogenitaet Kernkomponenten (Indizes 0, 8): f(2x)/f(x) in [{ratios.min():.6f}, {ratios.max():.6f}], Anzahl {len(ratios)}, "
      f"Soll 2^-(n+3) = {2.0**-(n+3):.6f}, max Abweichung = {np.abs(ratios - 2.0**-(n+3)).max():.2e}")
print("Gewicht aus Exponenten m und -m-2: 1; aus n und -n-3: 3/2")
