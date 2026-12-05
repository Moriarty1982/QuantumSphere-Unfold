"""k705 (Test H475): Waehlt eine Symmetrie- oder Grundzustandsregel des Bestands genau die Kern-Moden?
Vorab: Vorab_H475.md (Commit edcb8d3). Wandprodukt wie k704 (alle Waende -1). Aufruf aus diesem Ordner:
python3 k705_nur_kern_h475.py > k705_out.txt"""
import itertools
import numpy as np
import sympy as sp

TOL = 1e-9


def conj(x):
    y = -x.copy(); y[0] = x[0]; return y


def mul(x, y, gs):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    g = gs[-1]; inner = gs[:-1]
    return np.concatenate([mul(a, c, inner) + g * mul(conj(d), b, inner), mul(d, a, inner) + mul(b, conj(c), inner)])


def nullspace(M):
    if M.shape[0] == 0:
        return np.eye(M.shape[1])
    u, s, vt = np.linalg.svd(M)
    r = int((s > TOL * max(1, s.max() if len(s) else 1)).sum())
    return vt[r:].T


def algebra(n):
    gs = [-1] * int(np.log2(n)); E = np.eye(n)
    T = np.array([[mul(E[i], E[j], gs) for j in range(n)] for i in range(n)])  # T[i,j] = e_i e_j
    e = n // 2
    L = np.array([T[e, j] for j in range(n)]).T; R = np.array([T[j, e] for j in range(n)]).T
    # Ableitungen: D(e_i e_j) = D(e_i) e_j + e_i D(e_j)
    rows = []
    for i in range(n):
        for j in range(n):
            for out in range(n):
                row = np.zeros((n, n))
                # D[a,b] = Komponente a von D(e_b); lhs: sum_c T[i,j,c] D[out,c]
                for c in range(n):
                    row[out, c] += T[i, j, c]
                # rhs: D(e_i) e_j = sum_a D[a,i] T[a,j,out];  e_i D(e_j) = sum_a D[a,j] T[i,a,out]
                for a in range(n):
                    row[a, i] -= T[a, j, out]
                    row[a, j] -= T[i, a, out]
                rows.append(row.ravel())
    Ns = nullspace(np.array(rows))
    Der = [Ns[:, t].reshape(n, n) for t in range(Ns.shape[1])]
    # Stabilisator des Kerns: D e = 0 (D 1 = 0 gilt fuer jede Ableitung)
    if Der:
        A = np.array([[D[a, e] for D in Der] for a in range(n)])
        cs = nullspace(A)
        Stab = [sum(cs[t, s] * Der[t] for t in range(len(Der))) for s in range(cs.shape[1])]
    else:
        Stab = []
    return L, R, Der, Stab


def poly_space(n, k):
    xs = sp.symbols(f'x0:{n}', real=True)
    mons = sorted(sp.itermonomials(xs, k, k), key=sp.default_sort_key) if k > 0 else [sp.Integer(1)]
    return xs, mons


def op_matrix(xs, mons_in, mons_out, fun):
    idx = {m: i for i, m in enumerate(mons_out)}
    M = np.zeros((len(mons_out), len(mons_in)))
    for j, m in enumerate(mons_in):
        ex = sp.expand(fun(m))
        if ex == 0:
            continue
        p = sp.Poly(ex, *xs)
        for monom, c in p.terms():
            if c == 0:
                continue
            t = sp.Mul(*[v**e for v, e in zip(xs, monom)])
            M[idx[t], j] = float(c)
    return M


def analyse(n, kmax):
    L, R, Der, Stab = algebra(n)
    G = -0.5 * L - R; Cm = np.diag([1.0] * (n // 2) + [-1.0] * (n // 2))
    JB = L @ Cm; JL = np.linalg.inv(L) @ R
    e = n // 2
    print(f"\n=== n = {n}: dim Der = {len(Der)}, dim Stabilisator des Kerns = {len(Stab)};  J_L auf Kern/Richtungen: "
          f"{sorted(set(np.round(np.diag(JL), 9)))};  [J_L,G] = {np.abs(JL@G-G@JL).max():.0e}, J_B G J_B^-1 + G = {np.abs(JB@G@np.linalg.inv(JB)+G).max():.0e}, C G C + G = {np.abs(Cm@G@Cm+G).max():.0e}")
    res = {}
    for k in range(1, kmax + 1):
        xs, mons = poly_space(n, k)
        X = sp.Matrix(xs)
        _, mons2 = poly_space(n, k - 2) if k >= 2 else (None, [])
        lap = lambda f: sum(sp.diff(f, v, 2) for v in xs)
        Hb = nullspace(op_matrix(xs, mons, mons2, lap)) if k >= 2 else np.eye(len(mons))
        def lin(A):
            Ai = sp.Matrix(np.round(A, 12)).applyfunc(sp.nsimplify)
            sub = dict(zip(xs, list(Ai * X)))
            return op_matrix(xs, mons, mons, lambda f: f.subs(sub, simultaneous=True))
        def lie(D):
            Ds = sp.Matrix(np.round(D, 12)).applyfunc(sp.nsimplify)
            v = Ds * X
            return op_matrix(xs, mons, mons, lambda f: sum(sp.diff(f, xs[a]) * v[a] for a in range(n)))
        I = np.eye(len(mons))
        cond = {
            "c2 J_L=+1": lin(JL) - I,
            "c3 J_B=+1": lin(JB) - I,
            "c3' J_B=-1": lin(JB) + I,
            "c7 C=+1": lin(Cm) - I,
            "c4 Stab": np.vstack([lie(D) for D in Stab]) if Stab else np.zeros((0, len(mons))),
        }
        LG = lie(G)
        cond["c1 |q|=3k/2"] = LG @ LG + (1.5 * k) ** 2 * I
        # Kern-Raum: Polynome nur in x0, x_e
        kern_idx = [i for i, m in enumerate(mons) if m.free_symbols <= {xs[0], xs[e]}]
        Kproj = np.zeros((len(mons) - len(kern_idx), len(mons)))
        for r_, i in enumerate([i for i in range(len(mons)) if i not in kern_idx]):
            Kproj[r_, i] = 1
        cond["Kern"] = Kproj
        def dim_with(names):
            M = np.vstack([cond[c] @ Hb for c in names]) if names else np.zeros((0, Hb.shape[1]))
            Ns = nullspace(M); V = Hb @ Ns
            return V
        Vk = dim_with(["Kern"])
        out = {}
        names = ["c2 J_L=+1", "c3 J_B=+1", "c3' J_B=-1", "c7 C=+1", "c4 Stab"]
        for r in range(0, len(names) + 1):
            for sub in itertools.combinations(names, r):
                if "c3 J_B=+1" in sub and "c3' J_B=-1" in sub:
                    continue
                V = dim_with(list(sub))
                d = V.shape[1]
                # ist V = Kern-Raum (bzw. enthaelt ihn)?
                if d:
                    both = np.hstack([V, Vk]); same = (np.linalg.matrix_rank(both, tol=1e-7) == d == Vk.shape[1])
                else:
                    same = False
                out[sub] = (d, same)
        V1 = dim_with(["c1 |q|=3k/2"]); same1 = np.linalg.matrix_rank(np.hstack([V1, Vk]), tol=1e-7) == V1.shape[1] == Vk.shape[1]
        # Ladungsspektrum von L_G auf H_k (fuer c9)
        ev = np.linalg.eigvals(np.linalg.pinv(Hb) @ LG @ Hb)
        qs = sorted(set(np.round(np.abs(ev.imag), 6)))
        mult = {q: int(np.sum(np.abs(np.abs(ev.imag) - q) < 1e-6)) for q in qs}
        res[k] = (Hb.shape[1], Vk.shape[1], out, V1.shape[1], same1, mult)
    return res


print("=" * 110); print("H475 (k705)  Waehlt eine Symmetrie- oder Grundzustandsregel genau die Kern-Moden?"); print("=" * 110)
for n, kmax in ((4, 4), (8, 3)):
    res = analyse(n, kmax)
    names_all = sorted({s for k in res for s in res[k][2]}, key=lambda t: (len(t), t))
    print(f"  dim H_k: {[res[k][0] for k in res]};  Kern-Raum: {[res[k][1] for k in res]};  c1 (|q| maximal): {[res[k][3] for k in res]} = Kern: {[res[k][4] for k in res]}")
    hits = []
    print(f"  {'Bedingungen':52s} | dim je k = 1..{kmax} | gleich Kern-Raum")
    for s in names_all:
        dims = [res[k][2][s][0] for k in res]; same = [res[k][2][s][1] for k in res]
        print(f"  {', '.join(s) if s else '(keine)':52s} | {dims} | {same}")
        if all(same):
            hits.append(s)
    print(f"  Teilmengen, die fuer alle k genau den Kern geben (K1): {hits if hits else 'keine'}")
    print("  Ladungen (|q|: Vielfachheit in H_k, komplexe Moden doppelt gezaehlt):")
    for k in res:
        print(f"    k={k}: {res[k][5]}")
    # c9: je Ladung q kleinster Grad
    kmin = {}
    for k in res:
        for q, m in res[k][5].items():
            if q not in kmin:
                kmin[q] = (k, m)
    print("  c9 (je Ladung kleinster Grad, mit Vielfachheit): " + ", ".join(f"q={q}: k={kk} ({m})" for q, (kk, m) in sorted(kmin.items())))
    extra = {q: v for q, v in kmin.items() if q > 0 and abs(q - 1.5 * v[0]) > 1e-6}
    print(f"  c9 waehlt ausser den Kern-Moden (q = 3k/2) auch: {extra if extra else 'nichts'}  -> K2 {'erfuellt' if not extra else 'nicht erfuellt'}")
print("\nEnde k705.")
