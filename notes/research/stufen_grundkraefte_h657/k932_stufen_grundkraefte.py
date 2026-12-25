#!/usr/bin/env python3
"""k932 (H657): vier Stufen R, C, H, O gegen die vier Grundkraefte (Teile A-D der Vorab-Notiz).

Aufruf: python k932_stufen_grundkraefte.py > k932_out.txt
"""
import itertools
import math

import numpy as np


# ---------- Cayley-Dickson
def cd_mult(n):
    """Multiplikationstensor M[i, j, k]: e_i e_j = sum_k M[i,j,k] e_k fuer A_n (dim 2^n)."""
    if n == 0:
        return np.ones((1, 1, 1))
    Mh = cd_mult(n - 1)
    h = Mh.shape[0]
    conj = np.array([1.0] + [-1.0] * (h - 1))
    M = np.zeros((2 * h, 2 * h, 2 * h))
    # (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c))
    for i in range(h):
        for j in range(h):
            M[i, j, :h] += Mh[i, j]                       # a c
            M[h + i, h + j, :h] += -conj[j] * Mh[j, i]    # - conj(d) b   (b=e_i, d=e_j)
            M[i, h + j, h:] += Mh[j, i]                   # d a           (a=e_i, d=e_j)
            M[h + i, j, h:] += conj[j] * Mh[i, j]         # b conj(c)     (b=e_i, c=e_j)
    return M


def mul(M, x, y):
    return np.einsum("i,j,ijk->k", x, y, M)


def rank(A, tol=1e-9):
    return 0 if A.size == 0 else int(np.linalg.matrix_rank(A, tol=tol))


def der_space(M):
    """Basis von Der(A) als Liste von d x d Matrizen (D e_j = sum_k D[k, j] e_k)."""
    d = M.shape[0]
    rows = []
    for i in range(d):
        for j in range(d):
            for k in range(d):
                r = np.zeros((d, d))
                # D(e_i e_j)_k - (D e_i e_j)_k - (e_i D e_j)_k = 0
                for m in range(d):
                    r[k, m] += M[i, j, m]          # sum_m M_ijm D[k, m]
                    r[m, i] -= M[m, j, k]          # sum_m D[m, i] M_mjk
                    r[m, j] -= M[i, m, k]          # sum_m D[m, j] M_imk
                rows.append(r.ravel())
    A = np.array(rows)
    _, s, vt = np.linalg.svd(A)
    nul = vt[int((s > 1e-9).sum()):]
    return [v.reshape(d, d) for v in nul]


def lie_closure(gens):
    basis = []

    def add(X):
        nonlocal basis
        cand = basis + [X]
        if rank(np.array([c.ravel() for c in cand])) > len(basis):
            basis = cand
            return True
        return False

    for g in gens:
        add(g)
    changed = True
    while changed:
        changed = False
        for a, b in itertools.combinations(list(basis), 2):
            if add(a @ b - b @ a):
                changed = True
    return basis


def killing_signature(basis):
    n = len(basis)
    if n == 0:
        return (0, 0, 0)
    B = np.array([b.ravel() for b in basis]).T
    f = np.zeros((n, n, n))
    for a in range(n):
        for b in range(n):
            c = basis[a] @ basis[b] - basis[b] @ basis[a]
            f[a, b] = np.linalg.lstsq(B, c.ravel(), rcond=None)[0]
    ad = [f[a].T for a in range(n)]
    K = np.array([[np.trace(ad[a] @ ad[b]) for b in range(n)] for a in range(n)])
    ev = np.linalg.eigvalsh((K + K.T) / 2)
    return (int((ev > 1e-9).sum()), int((ev < -1e-9).sum()), int((abs(ev) <= 1e-9).sum()))


out = []
P = out.append
P("# k932 (H657): vier Stufen R, C, H, O gegen vier Grundkraefte")
NAMES = ["R", "C", "H", "O"]
ALG = [cd_mult(n) for n in range(4)]
rng = np.random.default_rng(932)

# ---------- Kontrollen
for nm, M in zip(NAMES, ALG):
    d = M.shape[0]
    mx_n = mx_a = mx_alt = 0.0
    for _ in range(50):
        x, y, z = rng.normal(size=(3, d))
        mx_n = max(mx_n, abs(np.linalg.norm(mul(M, x, y)) - np.linalg.norm(x) * np.linalg.norm(y)))
        mx_a = max(mx_a, np.linalg.norm(mul(M, mul(M, x, y), z) - mul(M, x, mul(M, y, z))))
        mx_alt = max(mx_alt, np.linalg.norm(mul(M, mul(M, x, x), y) - mul(M, x, mul(M, x, y))))
    P(f"kontrolle_norm_rest_{nm} = {mx_n:.2e}")
    P(f"kontrolle_assoziativ_{nm} = {int(mx_a < 1e-10)}")
    P(f"kontrolle_alternativ_{nm} = {int(mx_alt < 1e-10)}")

# ---------- Teil A
tab = {}
for nm, M in zip(NAMES, ALG):
    d = M.shape[0]
    r1 = d - 1
    ders = der_space(M)
    r2 = len(ders)
    if d == 1:
        r3 = -1
    else:
        A = np.array([D[:, 1] for D in ders]) if ders else np.zeros((0, d))
        r3 = len(ders) - rank(A)
    r4 = d * (d - 1) // 2
    Ls = [M[i].T for i in range(1, d)]  # (L_i)_{k j} = M[i, j, k]
    r5 = len(lie_closure(Ls))
    tab[nm] = (r1, r2, r3, r4, r5)
    for k, v in zip(("R1_einheiten", "R2_der", "R3_stab_e1", "R4_so", "R5_linksmult"), tab[nm]):
        P(f"a_{k}_{nm} = {v}")
ziel = (1, 3, 8)
a_erf = False
for idx, k in enumerate(("R1", "R2", "R3", "R4", "R5")):
    tr = tuple(tab[nm][idx] for nm in ("C", "H", "O"))
    ok = tr == ziel
    if k == "R1":
        ok = False  # bei O keine Gruppe; ausserdem 7 != 8
    a_erf |= ok
    P(f"a_{k}_auf_CHO = {tr}")
P(f"a_erfuellt = {int(a_erf)}")

# ---------- Teil B
bmax = max(v for v in tab["R"])
P(f"b_groesste_dimension_auf_R = {bmax}")
b_erf = bmax > 0
P(f"b_erfuellt = {int(b_erf)}")


# ---------- Teil C
def tensor_alg(MA, MB):
    a, b = MA.shape[0], MB.shape[0]
    M = np.einsum("ijk,lmn->iljmkn", MA, MB).reshape(a * b, a * b, a * b)
    return M


c_res = {}
for na, nb in (("R", "R"), ("R", "C"), ("R", "H"), ("C", "C"), ("C", "H")):
    MA, MB = ALG[NAMES.index(na)], ALG[NAMES.index(nb)]
    a, b = MA.shape[0], MB.shape[0]
    M = tensor_alg(MA, MB)
    # imaginaere Elemente bzgl. Konjugation des zweiten Faktors: e_i (x) e_j, j >= 1; als Linksmultiplikationen
    im = [M[i * b + j].T for i in range(a) for j in range(1, b)]
    comms = [x @ y - y @ x for x, y in itertools.combinations(im, 2)]
    comms = [c for c in comms if np.linalg.norm(c) > 1e-12]
    g = lie_closure(comms) if comms else []
    sig = killing_signature(g)
    c_res[(na, nb)] = (len(g), sig)
    P(f"c_{na}x{nb}_dim = {len(g)}")
    P(f"c_{na}x{nb}_killing_plus = {sig[0]}")
    P(f"c_{na}x{nb}_killing_minus = {sig[1]}")
is_lor = lambda r: r[0] == 6 and r[1][:2] == (3, 3)
c_erf = is_lor(c_res[("R", "R")]) or (is_lor(c_res[("R", "C")]) ) or is_lor(c_res[("R", "H")])
P(f"c_lorentz_in_CxH = {int(is_lor(c_res[('C', 'H')]))}")
P(f"c_erfuellt = {int(c_erf)}")

# ---------- Teil D
MZ = 91.1876
AL = dict(em=1 / 127.95, a2=0.0338, a3=0.118)
ALPHA_G = 5.9e-39
D = np.array([2.0, 4.0, 8.0])


def fit(al, k):
    logs = np.log(np.array(al)) - k * np.log(D)
    lc = logs.mean()
    return math.exp(lc), float(np.max(np.abs(logs - lc)))


best = None
for k in (1, 2, 3):
    c, res = fit([AL["em"], AL["a2"], AL["a3"]], k)
    P(f"d1_k{k}_c = {c:.6f}")
    P(f"d1_k{k}_rest_ln = {res:.4f}")
    if best is None or res < best[2]:
        best = (k, c, res)
P(f"d1_bestes_k = {best[0]}")
d2 = abs(math.log(best[1] / ALPHA_G))
P(f"d2_vorhersage_d1 = {best[1]:.6f}")
P(f"d2_abstand_zu_alpha_G_ln = {d2:.3f}")
P(f"d2_abstand_zehnerpotenzen = {d2 / math.log(10):.2f}")
d_erf = d2 <= math.log(2)
P(f"d_erfuellt = {int(d_erf)}")

# D3 Skalenprobe (Ein-Schleifen-Lauf)
inv_em, inv2, inv3 = 127.95, 1 / 0.0338, 1 / 0.118
invY = inv_em - inv2
bY, b2, b3 = 41 / 6, -19 / 6, -7.0
for mu, tag in ((10.0, "10GeV_ausserhalb_Gueltigkeit"), (MZ, "MZ"), (1e3, "1TeV"), (1e8, "1e8GeV"), (1e16, "1e16GeV")):
    t = math.log(mu / MZ) / (2 * math.pi)
    iY, i2, i3 = invY - bY * t, inv2 - b2 * t, inv3 - b3 * t
    al = [1 / (iY + i2), 1 / i2, 1 / i3]
    c, res = fit(al, 2)
    P(f"d3_{tag}: alpha_em = {al[0]:.6f}, alpha_2 = {al[1]:.6f}, alpha_s = {al[2]:.6f}, rest_k2_ln = {res:.4f}")

# D4 Zufallsschaetzung
N = 10**6
u = np.exp(rng.uniform(math.log(1e-3), 0.0, size=(N, 3)))


def best_res(arr):
    r = np.full(arr.shape[0], np.inf)
    for k in (1, 2, 3):
        logs = np.log(arr) - k * np.log(D)
        rr = np.max(np.abs(logs - logs.mean(axis=1, keepdims=True)), axis=1)
        r = np.minimum(r, rr)
    return r


p_fest = float((best_res(u) <= best[2]).mean())
p_sort = float((best_res(np.sort(u, axis=1)) <= best[2]).mean())
P(f"d4_ziehungen = {N}")
P(f"d4_anteil_feste_reihenfolge = {p_fest:.5f}")
P(f"d4_anteil_sortiert = {p_sort:.5f}")

# ---------- Urteil
bc = b_erf or c_erf
if bc and d_erf:
    u_ = "traegt"
elif bc or d_erf:
    u_ = "traegt teilweise"
else:
    u_ = "widerlegt"
P(f"urteil = {u_}")
print("\n".join(out))
