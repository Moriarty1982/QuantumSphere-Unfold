"""H368 / k596b. Unabhaengige Gegenprobe in Python (NumPy, ganzzahlig exakt; Spektren in Gleitkomma)
mit der Sedenion-Tabelle des Repos (qam/recipes/hs_tower.py).

Flache H270-Gleichung auf R^4 (Tripel T plus Tiefe e8), Zylinderform x D = -(E + K),
K = -sum_{mu<nu} Gamma_mu Gamma_nu L_munu. Prueft fuer alle 35 Tripel, n = 1..3:
K^2 - 2K = Casimir, {x, K} = 3 x (Gewicht 3/2), C K C = 0, C K A K C = n(n+2) C auf harmonischen Polynomen,
Spektrum von A (K - 3/2)^2 A, und ob ein Gewicht a + b(-G^2) mit G = -1/2 L(e8) - R(e8) die Rolle von 3/2 uebernehmen kann.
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


def right(u):  # R(e_u) x = x e_u: Spalte col ist e_col * e_u
    m = np.zeros((N, N), dtype=np.int64)
    for col in range(N):
        m[index[col][u], col] = sign[col][u]
    return m


L = {i: left(i) for i in range(N)}
C = np.diag([int(i in (0, 8)) for i in range(N)])
A = np.eye(N, dtype=np.int64) - C
G2 = -(-L[8] / 2 - right(8)) @ (-L[8] / 2 - right(8))  # -G^2


def mons(n):
    return [m for m in np.ndindex(*(n + 1,) * 4) if sum(m) == n][::-1]


def opmat(n, m, f):
    """Matrix einer linearen Abbildung P_n -> P_m, f bildet Exponententupel auf {Exponent: Koeffizient} ab."""
    src, dst = mons(n), {e: i for i, e in enumerate(mons(m))}
    out = np.zeros((len(dst), len(src)), dtype=np.int64)
    for j, e in enumerate(src):
        for e2, c in f(e).items():
            out[dst[e2], j] += c
    return out


def d(e, v):
    if e[v] == 0:
        return {}
    e2 = list(e); e2[v] -= 1
    return {tuple(e2): e[v]}


def mul(e, m):
    e2 = list(e); e2[m] += 1
    return {tuple(e2): 1}


def comp(f, g):
    def h(e):
        out = {}
        for e1, c1 in g(e).items():
            for e2, c2 in f(e1).items():
                out[e2] = out.get(e2, 0) + c1 * c2
        return out
    return h


def lop(m, v):
    def f(e):
        out = {}
        for e2, c in comp(lambda x: mul(x, m), lambda x: d(x, v))(e).items():
            out[e2] = out.get(e2, 0) + c
        for e2, c in comp(lambda x: mul(x, v), lambda x: d(x, m))(e).items():
            out[e2] = out.get(e2, 0) - c
        return out
    return f


def harmonic_basis(n):
    if n < 2:
        return np.eye(len(mons(n)))
    lapl = sum(opmat(n, n - 2, comp(lambda x, v=v: d(x, v), lambda x, v=v: d(x, v))) for v in range(4))
    _, s, vt = np.linalg.svd(lapl.astype(float))
    return vt[(s > 1e-9).sum():].T


def K(t, n):
    g = [L[u] for u in (*t, 8)]
    return -sum(np.kron(g[m] @ g[v], opmat(n, n, lop(m, v))) for m in range(4) for v in range(m + 1, 4))


def xs(t, n):
    g = [L[u] for u in (*t, 8)]
    return sum(np.kron(g[m], opmat(n, n + 1, lambda e, m=m: mul(e, m))) for m in range(4))


def line(t):
    return index[t[0]][t[1]] == t[2]


ok = {"K^2-2K=Cas": True, "{x,K}=3x": True, "CKC=0": True, "CKAKC=n(n+2)C (harm)": True}
spectra = set()
for t in combinations(range(1, 8), 3):
    for n in (1, 2, 3):
        k, k1, x = K(t, n), K(t, n + 1), xs(t, n)
        dim = len(mons(n))
        cas = -sum(np.kron(np.eye(N, dtype=np.int64), opmat(n, n, lop(m, v)) @ opmat(n, n, lop(m, v)))
                   for m in range(4) for v in range(m + 1, 4))
        cP, aP = np.kron(C, np.eye(dim, dtype=np.int64)), np.kron(A, np.eye(dim, dtype=np.int64))
        ok["K^2-2K=Cas"] &= np.array_equal(k @ k - 2 * k, cas)
        ok["{x,K}=3x"] &= np.array_equal(x @ k + k1 @ x, 3 * x)
        ok["CKC=0"] &= not (cP @ k @ cP).any()
        h = np.kron(np.eye(N), harmonic_basis(n))
        hp = np.linalg.pinv(h)
        kh = hp @ k @ h
        ch, ah = hp @ cP @ h, hp @ aP @ h
        ok["CKAKC=n(n+2)C (harm)"] &= np.allclose(ch @ kh @ ah @ kh @ ch, n * (n + 2) * ch, atol=1e-9)
        w = kh - 1.5 * np.eye(len(kh))
        ev = np.round(np.linalg.eigvals(ah @ w @ w @ ah).real * 4).astype(int)
        vals, cnt = np.unique(ev, return_counts=True)
        spectra.add((n, tuple(f"{v}/4:{c}" for v, c in zip(vals, cnt))))
print("Faelle 35 Tripel x n=1..3, Geraden:", sum(line(t) for t in combinations(range(1, 8), 3)))
for key, val in ok.items():
    print(f"  {key}: {val}")
print("Spektren A(K-3/2)^2 A (Wert*4 : Vielfachheit):")
for s in sorted(spectra):
    print("  n =", s[0], s[1])
# Gewicht aus G? {x, K - a - b(-G^2)} = 0 als lineares Gleichungssystem in (a, b)
t, n = (1, 2, 3), 2
k, k1, x = K(t, n), K(t, n + 1), xs(t, n)
i0, i1 = np.eye(len(mons(n))), np.eye(len(mons(n + 1)))
lhs = np.stack([(x @ np.eye(len(k)) + np.eye(len(k1)) @ x).ravel(),
                (x @ np.kron(G2, i0) + np.kron(G2, i1) @ x).ravel()], axis=1)
sol, res, rank, _ = np.linalg.lstsq(lhs, (x @ k + k1 @ x).ravel(), rcond=None)
print("Gewicht aus G: (a, b) =", np.round(sol, 12), " Rest =", float(np.abs(lhs @ sol - (x @ k + k1 @ x).ravel()).max()),
      " Rang =", rank)
print("-G^2 auf Kern / Richtungen:", sorted(set(np.diag(G2)[[0, 8]])), sorted(set(np.diag(G2)[[i for i in range(N) if i not in (0, 8)]])),
      " diagonal:", np.allclose(G2, np.diag(np.diag(G2))))
