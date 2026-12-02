"""H369 / k597b. Unabhaengige Gegenprobe in Python (NumPy, ganzzahlig exakt; Spektren in Gleitkomma)
mit der Sedenion-Tabelle des Repos (qam/recipes/hs_tower.py).

Verallgemeinerung von k596b auf d flache Dimensionen: Gamma-Menge S = (t_1..t_{d-1}, 8), Polynome in d Variablen,
K = -sum_{mu<nu} Gamma_mu Gamma_nu L_munu, x-slash = sum Gamma_mu x_mu.
Je d = 2..8, einige Teilmengen t, n = 1, 2:
 1. {x, K} = c x (ganzzahlig exakt), erwartet c = d-1
 2. C K C = 0 auf Harmonischen; v_C aus C (K - c/2)^2 C = v_C C; erwartet n(n+d-2) + (d-1)^2/4
 3. Spektrum von A (K - c/2)^2 A auf Harmonischen (Werte*4 mit Vielfachheit)
 4. Flags: v_C = n(n+d-2)+9/4 ; n(n+d-2)+1/4 im Spektrum
 5. d=4, t=(1,2,3) bzw. Nicht-Gerade, n=2: allgemeines Gewicht W = a + b L8 + c2 R8 + e L8 R8, Loesung von {x, K - W} = 0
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


def right(u):  # R(e_u) x = x e_u
    m = np.zeros((N, N), dtype=np.int64)
    for col in range(N):
        m[index[col][u], col] = sign[col][u]
    return m


L = {i: left(i) for i in range(N)}
R8 = right(8)
C = np.diag([int(i in (0, 8)) for i in range(N)]).astype(np.int64)
A = np.eye(N, dtype=np.int64) - C


def mons(n, d):
    return [m for m in np.ndindex(*(n + 1,) * d) if sum(m) == n][::-1]


def opmat(n, m, d, f):
    src, dst = mons(n, d), {e: i for i, e in enumerate(mons(m, d))}
    out = np.zeros((len(dst), len(src)), dtype=np.int64)
    for j, e in enumerate(src):
        for e2, c in f(e).items():
            out[dst[e2], j] += c
    return out


def dd(e, v):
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
        for e2, c in comp(lambda x: mul(x, m), lambda x: dd(x, v))(e).items():
            out[e2] = out.get(e2, 0) + c
        for e2, c in comp(lambda x: mul(x, v), lambda x: dd(x, m))(e).items():
            out[e2] = out.get(e2, 0) - c
        return out
    return f


def harmonic_basis(n, d):
    dim = len(mons(n, d))
    if n < 2:
        return np.eye(dim)
    lapl = sum(opmat(n, n - 2, d, comp(lambda x, v=v: dd(x, v), lambda x, v=v: dd(x, v))) for v in range(d))
    _, s, vt = np.linalg.svd(lapl.astype(float))
    return vt[(s > 1e-9).sum():].T


_lcache = {}


def lmat(n, d, m, v):
    key = (n, d, m, v)
    if key not in _lcache:
        _lcache[key] = opmat(n, n, d, lop(m, v))
    return _lcache[key]


def K(t, n):
    d = len(t) + 1
    g = [L[u] for u in (*t, 8)]
    return -sum(np.kron(g[m] @ g[v], lmat(n, d, m, v)) for m in range(d) for v in range(m + 1, d))


def xs(t, n):
    d = len(t) + 1
    g = [L[u] for u in (*t, 8)]
    return sum(np.kron(g[m], opmat(n, n + 1, d, lambda e, m=m: mul(e, m))) for m in range(d))


def has_line(t):
    return any(index[a][b] == c for a, b, c in combinations(t, 3) if True) or any(
        index[a][b] == c or index[b][a] == c or index[a][c] == b or index[c][a] == b or index[b][c] == a or index[c][b] == a
        for a, b, c in combinations(t, 3))


def is_line3(t):
    a, b, c = t
    return index[a][b] == c or index[a][c] == b or index[b][c] == a


def pick_subsets(k):
    allc = list(combinations(range(1, 8), k))
    out = []
    if k == 3:
        out.append(next(t for t in allc if is_line3(t)))
        out.append(next(t for t in allc if not is_line3(t)))
        return out
    out = allc[:3]
    if k >= 3:
        wl = next((t for t in allc if any(is_line3(s) for s in combinations(t, 3))), None)
        if wl is not None and wl not in out:
            out.append(wl)
    return out


def fr(x):
    from fractions import Fraction
    return str(Fraction(float(x)).limit_denominator(64))


rows = []
for dflat in range(2, 9):
    for t in pick_subsets(dflat - 1):
        for n in (1, 2):
            d = dflat
            k, k1, x = K(t, n), K(t, n + 1), xs(t, n)
            # 1. {x,K} = c x exakt
            lhs = x @ k + k1 @ x
            nz = np.argwhere(x != 0)[0]
            c_val = lhs[tuple(nz)] / x[tuple(nz)]
            c_int = int(round(c_val))
            c_exact = bool(np.array_equal(lhs, c_int * x)) and c_val == c_int
            dim = len(mons(n, d))
            h = np.kron(np.eye(N), harmonic_basis(n, d))
            kh = h.T @ k @ h
            ch = h.T @ np.kron(C, np.eye(dim, dtype=np.int64)) @ h
            ah = h.T @ np.kron(A, np.eye(dim, dtype=np.int64)) @ h
            ckc0 = bool(np.abs(ch @ kh @ ch).max() < 1e-9)
            w = kh - (c_int / 2) * np.eye(len(kh))
            m = ch @ w @ w @ ch
            vC = np.trace(m) / np.trace(ch)
            prop = bool(np.allclose(m, vC * ch, atol=1e-9))
            exp = n * (n + d - 2) + (d - 1) ** 2 / 4
            ev = np.linalg.eigvals(ah @ w @ w @ ah).real
            vals, cnt = np.unique(np.round(ev * 4, 6), return_counts=True)
            spec = ", ".join(f"{v:g}/4:{c}" for v, c in zip(vals, cnt))
            fl_v = abs(vC - (n * (n + d - 2) + 9 / 4)) < 1e-9
            fl_s = bool(np.any(np.abs(ev - (n * (n + d - 2) + 0.25)) < 1e-7))
            rows.append((d, t, n, c_int, c_exact, ckc0, vC, prop, exp, fl_v, fl_s))
            print(f"d={d} t={t} Gerade_im_t={has_line(t) if len(t)>=3 else '-'} n={n} dimH={len(kh)}")
            print(f"   {{x,K}}=c x exakt: {c_exact} (c={c_int}); CKC=0: {ckc0}; v_C={vC:.9f} (prop: {prop}); erwartet {exp}")
            print(f"   Spektrum A(K-c/2)^2A (Wert*4 : Vielfachheit): {spec}")
            sys.stdout.flush()

print()
print("Zusammenfassung: d | t | n | c | v_C | erwartet | v_C=n(n+d-2)+9/4 | 1/4-verschobener Laplace in Richtungen")
for d, t, n, c, ce, ckc0, vC, prop, exp, fl_v, fl_s in rows:
    print(f"{d} | {t} | {n} | {c}{'' if ce else '(!)'} | {vC:.6f}{'' if prop else '(!prop)'} | {exp:.6f} | {fl_v} | {fl_s}")

print()
print("Teil 5: allgemeines Gewicht W = a + b L8 + c2 R8 + e L8R8, {x, K - W} = 0, d=4, n=2")
d, n = 4, 2
i0, i1 = np.eye(len(mons(n, d))), np.eye(len(mons(n + 1, d)))
basis = {"1": np.eye(N), "L8": L[8].astype(float), "R8": R8.astype(float), "L8R8": (L[8] @ R8).astype(float)}
nonline = next(t for t in combinations(range(1, 8), 3) if not is_line3(t))
for t in [(1, 2, 3), nonline]:
    k, k1, x = K(t, n).astype(float), K(t, n + 1).astype(float), xs(t, n).astype(float)
    rhs = (x @ k + k1 @ x).ravel()
    cols = [(x @ np.kron(B, i0) + np.kron(B, i1) @ x).ravel() for B in basis.values()]
    M = np.stack(cols, axis=1)
    sol, _, rank, sv = np.linalg.lstsq(M, rhs, rcond=None)
    res = float(np.abs(M @ sol - rhs).max())
    print(f"t={t} Gerade={is_line3(t)}: (a, b, c2, e) = {np.round(sol, 9)}  max-Rest = {res:.3e}  Rang = {rank}  Nullraumdim = {4 - rank}")
    print(f"   Singulaerwerte: {np.round(sv, 6)}")
