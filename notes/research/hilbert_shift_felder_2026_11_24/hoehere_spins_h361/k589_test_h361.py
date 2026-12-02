#!/usr/bin/env python3
"""k589 / H361: Traegt der Bestand die hoeheren Spins der Zaehlregel? Teile A-D wie in der Vorab-Notiz.
Wandprodukt wie k452/k505: (a,b)(c,d) = (ac + g conj(d) b, d a + b conj(c)). Aufruf: python3 k589_test_h361.py > k589_out.txt
"""
import itertools
import numpy as np
import mpmath as mp
from scipy.linalg import null_space
from scipy.optimize import least_squares

np.set_printoptions(linewidth=200, suppress=True)
rng = np.random.default_rng(361)


def conj(x):
    y = -x.copy(); y[0] = x[0]
    return y


def mul(x, y, gs):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    g = gs[-1]; inner = gs[:-1]
    return np.concatenate([mul(a, c, inner) + g * mul(conj(d), b, inner), mul(d, a, inner) + mul(b, conj(c), inner)])


def LR(gs):
    dim = 2 ** len(gs)
    E = np.eye(dim)
    T = np.zeros((dim, dim, dim))
    for i in range(dim):
        for j in range(dim):
            T[i, j] = mul(E[i], E[j], gs)
    L = [np.einsum("i,ijk->kj", E[a], T) for a in range(dim)]
    R = [np.einsum("i,jik->kj", E[a], T) for a in range(dim)]
    return L, R, T


def comm(A, B):
    return A @ B - B @ A


def spins_aus_casimir(H, A, B, c):
    """Erzeuger mit [H,A]=B, [B,H]=A, [A,B]=c H. c>0: so(3), Casimir -(H^2 + (A^2+B^2)/c) = j(j+1)."""
    C = -(H @ H + (A @ A + B @ B) / c)
    ev = np.linalg.eigvals(C).real
    out = {}
    for v in ev:
        j = (-1 + np.sqrt(max(1 + 4 * v, 0))) / 2
        key = round(j * 2) / 2 if abs(j * 2 - round(j * 2)) < 1e-6 else round(j, 4)
        out[key] = out.get(key, 0) + 1
    return {k: v for k, v in sorted(out.items())}


def suche_so3(H, V, versuche=40, sig=-1.0):
    """Sucht A in span(V) mit [H,[H,A]] = sig*A (sig = -1: H erzeugt eine Drehung; +1: einen Schub) und
    [A,[H,A]] = s H mit festem s = +1 oder -1 (nichttriviale Loesung). Gibt (Rest, c, A, B, dimW) zurueck.
    Berichtigung nach Lauf 1: dort war c frei und die Norm von A nur schwach gebunden; der Minimierer lief in die
    triviale Loesung [A,[H,A]] = 0 (siehe k589_out_lauf1.txt)."""
    M = np.array([(comm(H, comm(H, v)) - sig * v).ravel() for v in V]).T
    ns = null_space(M, rcond=1e-10)
    if ns.shape[1] == 0:
        return None, None, None, None, 0
    W = [sum(ns[i, k] * V[i] for i in range(len(V))) for k in range(ns.shape[1])]
    best = (np.inf, None, None, None)
    for s in (1.0, -1.0):
        def res(p, s=s):
            A = sum(pi * w for pi, w in zip(p, W))
            return (comm(A, comm(H, A)) - s * H).ravel()
        for _ in range(versuche):
            sol = least_squares(res, rng.normal(size=len(W)), xtol=1e-14, ftol=1e-14, gtol=1e-14)
            A = sum(pi * w for pi, w in zip(sol.x, W))
            B = comm(H, A)
            r = np.abs(comm(A, B) - s * H).max()
            if r < best[0]:
                best = (r, s, A, B)
            if r < 1e-10:
                break
    return best[0], best[1], best[2], best[3], len(W)


print("k589 / H361: hoehere Spins im Turm und in den Kopien")
print("=" * 78)

# ---------------- Teil A ----------------
print("\nTeil A (blind): so(3) durch G in span{L(x), R(x)}")
erg_A = []
for nw in (3, 4):
    muster = list(itertools.product([-1, 1], repeat=nw))
    for gs in muster:
        L, R, T = LR(list(gs)); dim = 2 ** nw; h = dim // 2
        e2 = L[h][0, h] if False else (L[h] @ L[h])[0, 0]
        G = -0.5 * L[h] - R[h]
        V = L + R
        r, c, A, B, dW = suche_so3(G, V, versuche=6 if nw == 4 else 12, sig=float(np.sign(e2)))
        if r is None or not np.isfinite(r):
            erg_A.append((gs, e2, dW, None, None, None)); continue
        sp = spins_aus_casimir(G, A, B, c) if (r < 1e-7 and c > 0 and e2 < 0) else None
        erg_A.append((gs, e2, dW, r, c, sp))
for gs, e2, dW, r, c, sp in erg_A:
    if len(gs) == 3 or gs in ((-1, -1, -1, -1), (-1, -1, -1, 1), (1, -1, -1, -1), (1, 1, 1, 1), (-1, 1, -1, 1)):
        print("  Muster %-18s e^2 = %+d  dim W = %2d  Rest = %s  c = %s  Spins = %s" % (
            str(gs), int(round(e2)), dW, "-" if r is None else "%.1e" % r, "-" if c is None else "%+.4f" % c, sp))
zus = {}
for gs, e2, dW, r, c, sp in erg_A:
    key = (len(gs), int(round(e2)), "geschlossen" if (r is not None and r < 1e-7) else "nicht geschlossen",
           None if c is None else ("c>0" if c > 0 else "c<0"), str(sp))
    zus[key] = zus.get(key, 0) + 1
print("  Zusammenfassung ueber alle %d Muster (Waende, e^2, Abschluss, Vorzeichen, Spins): Anzahl" % len(erg_A))
for kq, v in sorted(zus.items(), key=str):
    print("    ", kq, ":", v)

# ---------------- Teil B ----------------
print("\nTeil B: so(3) in den Derivationen")
def derivationen(T):
    dim = T.shape[0]
    rows = []
    # D(e_i e_j) = D(e_i) e_j + e_i D(e_j);  D als dim x dim, D e_i = sum_k D[k,i] e_k
    for i in range(dim):
        for j in range(dim):
            blk = np.zeros((dim, dim, dim))  # [m, k, l] Koeffizient von D[k,l] in Komponente m
            for m in range(dim):
                for k in range(dim):
                    # D(e_i e_j)_m = sum_l D[m,l] T[i,j,l]
                    pass
            M = np.zeros((dim, dim * dim))
            for m in range(dim):
                for l in range(dim):
                    M[m, m * dim + l] += T[i, j, l]
                for k in range(dim):
                    M[m, k * dim + i] -= T[k, j, m]
                    M[m, k * dim + j] -= T[i, k, m]
            rows.append(M)
    ns = null_space(np.vstack(rows), rcond=1e-9)
    return [ns[:, a].reshape(dim, dim) for a in range(ns.shape[1])]

L8, R8, T8 = LR([-1, -1, -1])
D8 = derivationen(T8)
print("  dim Der(O) =", len(D8))
# Cartan: zwei kommutierende Derivationen; H mit Eigenwerten (1,2,3) auf Im O
def cartan(Ds):
    X = sum(rng.normal() * d for d in Ds)
    M = np.array([comm(X, d).ravel() for d in Ds]).T
    ns = null_space(M, rcond=1e-8)
    return [sum(ns[i, k] * Ds[i] for i in range(len(Ds))) for k in range(ns.shape[1])]
Cs = cartan(D8)
print("  Rang (Dimension des Zentralisators eines allgemeinen Elements) =", len(Cs))
def gewichte(Hm):
    return np.sort(np.abs(np.linalg.eigvals(Hm).imag))
def ziel_H(Cs, ziel):
    f = lambda p: gewichte(p[0] * Cs[0] + p[1] * Cs[1]) - np.array(ziel)
    best = None
    for _ in range(200):
        s = least_squares(f, rng.normal(size=2) * 3)
        if best is None or s.cost < best.cost:
            best = s
        if best.cost < 1e-20:
            break
    return best.x[0] * Cs[0] + best.x[1] * Cs[1], best.cost
for name, ziel in (("Hauptklasse (Gewichte 0,0,1,1,2,2,3,3)", [0, 0, 1, 1, 2, 2, 3, 3]),
                   ("Klasse (3,3,1) (Gewichte 0,0,0,0,1,1,1,1)", [0, 0, 0, 0, 1, 1, 1, 1]),
                   ("Klasse (3,2,2) (Gewichte 0,0,1/2,1/2,1/2,1/2,1,1)", [0, 0, .5, .5, .5, .5, 1, 1]),
                   ("Klasse (2,2,1,1,1) (Gewichte 0,0,0,0,1/2,1/2,1/2,1/2)", [0, 0, 0, 0, .5, .5, .5, .5])):
    Hm, cost = ziel_H(Cs, ziel)
    if cost > 1e-12:
        print("  %-52s kein Cartan-Element mit diesen Gewichten (Rest %.1e)" % (name, cost)); continue
    r, c, A, B, dW = suche_so3(Hm, D8, versuche=60)
    sp = spins_aus_casimir(Hm, A, B, c) if (r is not None and r < 1e-7 and c > 0) else None
    print("  %-52s Rest = %s  c = %s  Spins auf O (reell 8) = %s" % (name, "-" if r is None else "%.1e" % r, "-" if c is None else "%+.4f" % c, sp))
L16, R16, T16 = LR([-1, -1, -1, -1])
D16 = derivationen(T16)
print("  dim Der(S) =", len(D16))
C16 = cartan(D16)
Hm = None
if len(C16) == 2:
    Hm, cost = ziel_H(C16, [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3])
    if cost < 1e-12:
        r, c, A, B, dW = suche_so3(Hm, D16, versuche=60)
        sp = spins_aus_casimir(Hm, A, B, c) if (r is not None and r < 1e-7 and c > 0) else None
        print("  Hauptklasse in Der(S): Rest = %s  Spins auf S (reell 16) = %s" % ("-" if r is None else "%.1e" % r, sp))
    else:
        print("  Hauptklasse in Der(S): kein passendes Cartan-Element (Rest %.1e)" % cost)

# ---------------- Teil C ----------------
print("\nTeil C (blind): Bit-Spin des Turms")
for n in (2, 3, 4, 5):
    Ln, Rn, Tn = LR([-1] * n); dim = 2 ** n
    gen = [Ln[2 ** i] for i in range(n)]
    anti = max(np.abs(gen[i] @ gen[j] + gen[j] @ gen[i]).max() for i in range(n) for j in range(i + 1, n))
    quad = max(np.abs(g @ g + np.eye(dim)).max() for g in gen)
    txt = "  n = %d: max|{L(l_i), L(l_j)}| = %.1e, max|L(l_i)^2 + 1| = %.1e" % (n, anti, quad)
    if n >= 3:
        T1, T2, T3 = 0.5 * gen[0] @ gen[1], 0.5 * gen[1] @ gen[2], 0.5 * gen[2] @ gen[0]
        rel = max(np.abs(comm(T1, T2) - s * T3).max() for s in (1, -1))
        rel = min(np.abs(comm(T1, T2) - T3).max(), np.abs(comm(T1, T2) + T3).max())
        Cq = -(T1 @ T1 + T2 @ T2 + T3 @ T3)
        txt += "; so(3) aus Bilinearen: Rest %.1e, Casimir-Eigenwerte %s" % (rel, sorted(set(np.round(np.linalg.eigvals(Cq).real, 6))))
    # Bit-Spin ohne Vorzeichen
    Jx = np.zeros((dim, dim))
    for i in range(n):
        for b in range(dim):
            Jx[b ^ (1 << i), b] += 0.5
    V1 = Ln + Rn
    def rest_proj(X, V):
        M = np.array([v.ravel() for v in V]).T
        co, *_ = np.linalg.lstsq(M, X.ravel(), rcond=None)
        return np.linalg.norm(M @ co - X.ravel()) / np.linalg.norm(X)
    r1 = rest_proj(Jx, V1)
    txt += "; J_x in span{L,R}: relativer Rest %.3f" % r1
    if n <= 4:
        V2 = V1 + [comm(a, b) for a in V1 for b in V1]
        Mv = np.array([v.ravel() for v in V2]).T
        rk = np.linalg.matrix_rank(Mv, tol=1e-9)
        txt += "; mit ersten Kommutatoren (Rang %d von %d): %.3f" % (rk, dim * dim, rest_proj(Jx, V2))
    print(txt)
print("  Hinweis: J_x ist symmetrisch; L(x), R(x) fuer imaginaere x und ihre Kommutatoren sind antisymmetrisch.")

# ---------------- Teil D ----------------
print("\nTeil D (blind): Zaehlregel mit endlichem Spin-Inhalt (Gewicht 2, Casimir-Flaeche)")
mp.mp.dps = 25
def beta_inhalt(ks, norm_k, label):
    c = lambda kk: mp.sqrt(mp.mpf(kk) * (kk + 2)) / mp.sqrt(mp.mpf(norm_k) * (norm_k + 2))
    f = lambda g: mp.fsum(2 * mp.power(2, -g * c(kk)) for kk in ks) - 1
    lo, hi = mp.mpf('0.001'), mp.mpf(60)
    if f(lo) < 0:
        print("  %-44s keine Loesung" % label); return
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    g = (lo + hi) / 2
    if g <= 1:
        print("  %-44s gamma = %s (<= 1, kein beta)" % (label, mp.nstr(g, 9))); return
    b = mp.sqrt((g - 1) / (g + 1))
    print("  %-44s gamma = %s  beta = %s  %s" % (label, mp.nstr(g, 9), mp.nstr(b, 9), "IM Fenster" if mp.mpf('0.549074') <= b <= mp.mpf('0.549784') else "ausserhalb"))
beta_inhalt([1, 3], 1, "D1 Spins {1/2, 3/2}")
beta_inhalt([1, 2], 1, "D2 Spins {1/2, 1}")
beta_inhalt([1, 2, 3, 4, 5, 6], 1, "D3 Spins 1/2 bis 3")
beta_inhalt([2, 4, 6], 2, "D4 ganze Spins 1, 2, 3 (c normiert auf j = 1)")
beta_inhalt([1], 1, "nur Spin 1/2")
beta_inhalt([6], 6, "nur Spin 3 (normiert auf sich)")
for K in (8, 10, 12, 14, 16, 20):
    beta_inhalt(range(1, K + 1), 1, "Vergleich: alle Spins bis k = %d" % K)
beta_inhalt(range(1, 3000), 1, "Register: alle Spins")
