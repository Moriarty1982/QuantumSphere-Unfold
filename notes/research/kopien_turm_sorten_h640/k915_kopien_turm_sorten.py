"""k915, Hauptrechnung zu Test H640: Sorten von Kopien im Cayley-Dickson-Turm, direkt in A_7.

Aufruf: python3 k915_kopien_turm_sorten.py > k915_out.txt

Cayley-Dickson: (a,b)(c,d) = (a c - conj(d) b, d a + b conj(c)).
Exakte Arithmetik: Zahlen (p + q*sqrt 3)/N als Paare ganzer Zahlen. Lineare Abbildungen und
Vektoren in int64 bzw. Python-Ganzzahlen; float64 nur in Abschnitt G fuer ganzzahlige
128x128-Matrixprodukte (Schranke dort dokumentiert und geprueft).
Konventionen fuer sgn, chi, richtung wie in k913c (Test H638), hier neu als Felder umgesetzt.
"""
import os

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")

import itertools
import random
import resource
import time
from math import comb

import numpy as np

T0 = time.time()


def pr(s=""):
    print(s, flush=True)


def out(name, value):
    pr(f"{name} = {int(value)}")


# ================================================================ A. Vorzeichentabelle
def vorzeichen(n):
    """S[x, y] mit e_x e_y = S[x, y] e_(x XOR y) in A_n, durch wiederholte Verdopplung."""
    T = np.ones((1, 1), dtype=np.int64)
    for _ in range(n):
        h = T.shape[0]
        cs = -np.ones(h, dtype=np.int64)  # Vorzeichen der Konjugation auf e_t
        cs[0] = 1
        S = np.zeros((2 * h, 2 * h), dtype=np.int64)
        S[:h, :h] = T                              # (a,0)(c,0) = (a c, 0)
        S[:h, h:] = T.T                            # (a,0)(0,d) = (0, d a)
        S[h:, :h] = T * cs[None, :]                # (0,b)(c,0) = (0, b conj(c))
        S[h:, h:] = -(cs[None, :] * T.T)           # (0,b)(0,d) = (-conj(d) b, 0)
        T = S
    return T


# ================================================================ B. Generatoren
def generator_bilder(art, t, N):
    """Liste: Bild von e_x als {Index: (p, q)} mit Wert (p + q sqrt 3)/2."""
    half = 1 << (t - 1)
    bilder = []
    for x in range(N):
        oben = bool(x & half)
        if art == "eps":
            bilder.append({x: (-2 if oben else 2, 0)})
            continue
        lo = x & (half - 1)
        if lo == 0:
            bilder.append({x: (2, 0)})
        elif not oben:
            bilder.append({x: (-1, 0), x | half: (0, -1)})
        else:
            bilder.append({x & ~half: (0, 1), x: (-1, 0)})
    return bilder


def verletzungen(g, S, N):
    """Zahl der (x, y) mit g(e_x) g(e_y) != g(e_x e_y); beide Seiten zum Nenner 4."""
    Sl = S.tolist()
    fehl = 0
    for x in range(N):
        for y in range(N):
            links = {}
            for i, (p, q) in g[x].items():
                for j, (r, s) in g[y].items():
                    k = i ^ j
                    v = Sl[i][j]
                    a, b = links.get(k, (0, 0))
                    links[k] = (a + v * (p * r + 3 * q * s), b + v * (p * s + q * r))
            v = Sl[x][y]
            rechts = {k: (2 * v * p, 2 * v * q) for k, (p, q) in g[x ^ y].items()}
            links = {k: w for k, w in links.items() if w != (0, 0)}
            if links != rechts:
                fehl += 1
    return fehl


def matrix(g, N):
    G0 = np.zeros((N, N), dtype=np.int64)
    G1 = np.zeros((N, N), dtype=np.int64)
    for x, bild in enumerate(g):
        for k, (p, q) in bild.items():
            G0[k, x] = p
            G1[k, x] = q
    return G0, G1


def komp(A, B):
    """A nach B, beide als (G0, G1, Nenner) mit ganzen Eintraegen."""
    return (A[0] @ B[0] + 3 * (A[1] @ B[1]), A[0] @ B[1] + A[1] @ B[0], A[2] * B[2])


def gleich(A, B):
    return bool(np.array_equal(A[0] * B[2], B[0] * A[2]) and np.array_equal(A[1] * B[2], B[1] * A[2]))


# ================================================================ C. Kopien
def alle_tupel(R):
    """Tupel in {0,1,2,3}^R (0, 1, omega, omega_bar) ohne Null; Zeile i hat den Basis-4-Code i+1, sigma_0 zuerst."""
    code = np.arange(1, 4 ** R, dtype=np.int64)
    return np.stack([(code >> (2 * (R - 1 - s))) & 3 for s in range(R)], axis=1)


def code_von(T):
    R = T.shape[1]
    w = np.array([4 ** (R - 1 - s) for s in range(R)], dtype=np.int64)
    return T @ w


def idempotente(n, T):
    """(P, Q) mit m*u_a = P[:,a] + Q[:,a] sqrt 3, m = 2R = 2^(n-3)."""
    m = 1 << (n - 3)
    sig = list(itertools.product([1, -1], repeat=n - 4))
    zwei_re = np.array([0, 2, -1, -1], dtype=np.int64)     # 2 Re z
    zwei_im = np.array([0, 0, 1, -1], dtype=np.int64)      # 2 Im z / sqrt 3
    P = np.zeros((T.shape[0], m), dtype=np.int64)
    Q = np.zeros((T.shape[0], m), dtype=np.int64)
    for a in range(m):
        k = bin(a).count("1") % 4
        for idx, sigma in enumerate(sig):
            s = 1
            for j in range(1, n - 3):
                if (a >> j) & 1:
                    s *= sigma[j - 1]
            z = T[:, idx]
            # Re(conj(s i^k) z): k=0: Re; 1: Im; 2: -Re; 3: -Im
            if k == 0:
                P[:, a] += s * zwei_re[z]
            elif k == 1:
                Q[:, a] += s * zwei_im[z]
            elif k == 2:
                P[:, a] -= s * zwei_re[z]
            else:
                Q[:, a] -= s * zwei_im[z]
    return P, Q


def abschluss_verletzt(n, S, P, Q):
    """(e1 x u)(e2 x u) = (e1 e2) x u, Produkt in A_n; Nenner m^2 auf beiden Seiten."""
    m = 1 << (n - 3)
    N = 1 << n
    K = P.shape[0]
    lp = np.zeros((K, N), dtype=np.int64)
    lq = np.zeros((K, N), dtype=np.int64)
    for a in range(m):
        for b in range(m):
            i, j = 8 * a + 1, 8 * b + 2
            v = S[i, j]
            lp[:, i ^ j] += v * (P[:, a] * P[:, b] + 3 * Q[:, a] * Q[:, b])
            lq[:, i ^ j] += v * (P[:, a] * Q[:, b] + Q[:, a] * P[:, b])
    s12 = S[1, 2]
    k3 = 1 ^ 2
    rp = np.zeros((K, N), dtype=np.int64)
    rq = np.zeros((K, N), dtype=np.int64)
    for c in range(m):
        rp[:, 8 * c + k3] = s12 * m * P[:, c]
        rq[:, 8 * c + k3] = s12 * m * Q[:, c]
    bad = np.any(lp != rp, axis=1) | np.any(lq != rq, axis=1)
    return int(bad.sum())


# ================================================================ D. Wirkung
def bild(G, i, P, Q, N):
    """2m * g(e_i x u) als zwei Felder (K x N)."""
    m = P.shape[1]
    cols = [8 * a + i for a in range(m)]
    G0, G1 = G[0][:, cols], G[1][:, cols]
    Bp = P @ G0.T + 3 * (Q @ G1.T)
    Bq = Q @ G0.T + P @ G1.T
    return Bp, Bq


def wirkung(n, gens, P, Q):
    """Fuer jeden Generator: Feld perm (Bildindex, -1 falls keine Kopie)."""
    N = 1 << n
    m = 1 << (n - 3)
    K = P.shape[0]
    PQ = np.ascontiguousarray(np.concatenate([P, Q], axis=1))
    index = {PQ[c].tobytes(): c for c in range(K)}
    perms = []
    for name, G in gens:
        Bp, Bq = bild(G, 1, P, Q, N)
        cols = [8 * a + 1 for a in range(m)]
        rest = np.ones(N, dtype=bool)
        rest[cols] = False
        ok = ~(np.any(Bp[:, rest] != 0, axis=1) | np.any(Bq[:, rest] != 0, axis=1))
        V = np.concatenate([Bp[:, cols], Bq[:, cols]], axis=1)
        ok &= ~np.any(V % 2 != 0, axis=1)  # u' muss wieder Nenner m haben
        V = np.ascontiguousarray(V // 2)
        perm = np.full(K, -1, dtype=np.int64)
        for c in range(K):
            if ok[c]:
                perm[c] = index.get(V[c].tobytes(), -1)
        perms.append(perm)
    return perms


def regel_teil2(n, name, T):
    """Bildtupel nach den Regeln aus Teil 2."""
    art, t = name.split("_")
    t = int(t)
    sig = list(itertools.product([1, -1], repeat=n - 4))
    pos = {s: i for i, s in enumerate(sig)}
    def phase_plus(Z, e):
        return np.where(Z != 0, (Z - 1 + e) % 3 + 1, 0)

    def konj(Z):
        return np.where(Z != 0, (-(Z - 1)) % 3 + 1, 0)

    if art == "psi":
        if t == 4:
            return phase_plus(T, 2)
        b = t - 3
        e = np.array([(-s[b - 2]) % 3 for s in sig], dtype=np.int64)
        return phase_plus(T, e[None, :])
    if t == 4:
        idx = [pos[tuple(-v for v in s)] for s in sig]
        return konj(T[:, idx])
    b = t - 3
    idx = []
    for s in sig:
        s2 = list(s)
        s2[b - 2] = -s2[b - 2]
        idx.append(pos[tuple(s2)])
    return T[:, idx]


# ================================================================ E, F
def bahnen(perms, K):
    eltern = list(range(K))

    def find(x):
        while eltern[x] != x:
            eltern[x] = eltern[eltern[x]]
            x = eltern[x]
        return x

    for perm in perms:
        for x, y in enumerate(perm.tolist()):
            if y < 0:
                continue
            a, b = find(x), find(y)
            if a != b:
                eltern[max(a, b)] = min(a, b)
    orb = {}
    for x in range(K):
        orb.setdefault(find(x), []).append(x)
    return list(orb.values())


def gruppenordnung(perms, K, grenze=5000):
    if any((p < 0).any() for p in perms):
        return -1
    gens = [p.astype(np.uint16) for p in perms]
    ident = np.arange(K, dtype=np.uint16)
    gesehen = {ident.tobytes()}
    front = [ident]
    while front:
        x = front.pop()
        for g in gens:
            y = g[x]
            key = y.tobytes()
            if key not in gesehen:
                gesehen.add(key)
                if len(gesehen) >= grenze:
                    return grenze
                front.append(y)
    return len(gesehen)


def stufe(n):
    """Abschnitte B bis F fuer Stufe n; gibt ein Woerterbuch mit allen Rohwerten zurueck."""
    N = 1 << n
    R = 1 << (n - 4)
    S = vorzeichen(n)
    res = {"S": S}
    namen = [f"eps_{t}" for t in range(4, n + 1)] + [f"psi_{t}" for t in range(4, n + 1)]
    gbild = {nm: generator_bilder(nm.split("_")[0], int(nm.split("_")[1]), N) for nm in namen}
    res["verl_je"] = {nm: verletzungen(gbild[nm], S, N) for nm in namen}
    res["verl"] = sum(res["verl_je"].values())
    mats = {nm: matrix(gbild[nm], N) for nm in namen}
    A = {nm: (mats[nm][0], mats[nm][1], 2) for nm in namen}
    eins = (np.eye(N, dtype=np.int64), np.zeros((N, N), dtype=np.int64), 1)
    ordn = 0
    for t in range(4, n + 1):
        e, p = A[f"eps_{t}"], A[f"psi_{t}"]
        e_ok = gleich(komp(e, e), eins) and not gleich(e, eins)
        p2 = komp(p, p)
        p_ok = gleich(komp(p2, p), eins) and not gleich(p, eins)
        rel = gleich(komp(komp(e, p), e), p2)  # p^2 = p^-1, falls p^3 = 1
        ordn += int(e_ok and rel) + int(p_ok and rel)
    res["ordn"] = ordn
    vert = 0
    for a, b in itertools.combinations(namen, 2):
        if a.split("_")[1] != b.split("_")[1]:
            vert += int(not gleich(komp(A[a], A[b]), komp(A[b], A[a])))
    res["vert"] = vert
    T = alle_tupel(R)
    P, Q = idempotente(n, T)
    res.update(T=T, P=P, Q=Q, namen=namen, mats=mats)
    res["abschluss"] = abschluss_verletzt(n, S, P, Q)
    res["verschieden"] = len(np.unique(np.concatenate([P, Q], axis=1), axis=0))
    gens = [(nm, mats[nm]) for nm in namen]
    perms = wirkung(n, gens, P, Q)
    res["perms"] = perms
    res["keine_kopie"] = sum(int((p < 0).sum()) for p in perms)
    codes = code_von(T)
    assert np.array_equal(codes, np.arange(1, 4 ** R))
    abw = 0
    for nm, perm in zip(namen, perms):
        erwartet = code_von(regel_teil2(n, nm, T)) - 1
        abw += int((perm != erwartet).sum())
    res["abw_teil2"] = abw
    K = T.shape[0]
    orb = bahnen(perms, K)
    res["orbits"] = orb
    r_von = (T != 0).sum(axis=1)
    res["r_von"] = r_von
    res["gemischt"] = sum(1 for o in orb if len({int(r_von[c]) for c in o}) != 1)
    je_r = {r: sorted(len(o) for o in orb if int(r_von[o[0]]) == r) for r in range(1, R + 1)}
    res["je_r"] = je_r
    res["ordnung"] = gruppenordnung(perms, K)
    return res


# ================================================================ G. Alternative Elemente
def links_basis(n, S, i):
    """M[a] = Matrix der Linksmultiplikation mit e_(8a+i)."""
    N = 1 << n
    m = 1 << (n - 3)
    M = np.zeros((m, N, N), dtype=np.int64)
    for a in range(m):
        x = 8 * a + i
        for y in range(N):
            M[a, x ^ y, y] = S[x, y]
    return M


def L_matrizen(M, P, Q):
    """Ganzzahlige P_L, Q_L (float64, exakt) mit m*L_x = P_L + Q_L sqrt 3."""
    k, N = P.shape[0], M.shape[1]
    Mf = M.reshape(M.shape[0], -1)
    PL = (P @ Mf).reshape(k, N, N).astype(np.float64)
    QL = (Q @ Mf).reshape(k, N, N).astype(np.float64)
    return PL, QL


def exakt_ganz(X):
    assert np.array_equal(X, np.rint(X)) and np.abs(X).max() < 2.0 ** 40
    return X


def alternative(n, S, P, Q, block=512):
    M = links_basis(n, S, 1)
    N = 1 << n
    I = np.eye(N)
    res = np.zeros(P.shape[0], dtype=bool)
    emax = 0
    for s in range(0, P.shape[0], block):
        p, q = P[s:s + block], Q[s:s + block]
        A, B = L_matrizen(M, p, q)
        emax = max(emax, int(np.abs(A).max()), int(np.abs(B).max()))
        lp = exakt_ganz(A @ A + 3.0 * (B @ B))
        lq = exakt_ganz(A @ B + B @ A)
        rp = -((p * p + 3 * q * q).sum(axis=1)).astype(np.float64)[:, None, None] * I
        rq = -(2 * (p * q).sum(axis=1)).astype(np.float64)[:, None, None] * I
        res[s:s + block] = np.all(lp == rp, axis=(1, 2)) & np.all(lq == rq, axis=(1, 2))
    return res, emax


def polarisiert(n, S, P, Q):
    Ms = [links_basis(n, S, i) for i in range(1, 8)]
    N = 1 << n
    I = np.eye(N)
    L = [L_matrizen(M, P, Q) for M in Ms]
    rp = -((P * P + 3 * Q * Q).sum(axis=1)).astype(np.float64)[:, None, None] * I
    rq = -(2 * (P * Q).sum(axis=1)).astype(np.float64)[:, None, None] * I
    fehl = 0
    for i in range(7):
        A, B = L[i]
        ok = np.all(exakt_ganz(A @ A + 3.0 * (B @ B)) == rp, axis=(1, 2)) & np.all(exakt_ganz(A @ B + B @ A) == rq, axis=(1, 2))
        fehl += int((~ok).sum())
    for i, j in itertools.combinations(range(7), 2):
        A, B = L[i]
        C, D = L[j]
        lp = exakt_ganz(A @ C + C @ A + 3.0 * (B @ D + D @ B))
        lq = exakt_ganz(A @ D + B @ C + C @ B + D @ A)
        ok = np.all(lp == 0, axis=(1, 2)) & np.all(lq == 0, axis=(1, 2))
        fehl += int((~ok).sum())
    return fehl


def alternativ_reines_python(n, S, p, q):
    """(x x) y == x (x y) fuer x = e1 x u und alle Basisvektoren y; nur Python-Ganzzahlen, Nenner m^2."""
    Sl = S.tolist()
    N = 1 << n
    x = {8 * a + 1: (int(p[a]), int(q[a])) for a in range(len(p)) if p[a] != 0 or q[a] != 0}

    def mul(u, v):
        res = {}
        for i, (a, b) in u.items():
            for j, (c, d) in v.items():
                k = i ^ j
                s = Sl[i][j]
                e, f = res.get(k, (0, 0))
                res[k] = (e + s * (a * c + 3 * b * d), f + s * (a * d + b * c))
        return {k: w for k, w in res.items() if w != (0, 0)}

    xx = mul(x, x)
    return all(mul(xx, {y: (1, 0)}) == mul(x, mul(x, {y: (1, 0)})) for y in range(N))


# ================================================================ I. Zaehlformel
def N_nu(nu, v):
    return sum(1 for s in itertools.product([1, -1], repeat=nu) if (sum(s) - v) % 3 == 0)


def pmul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                c[i + j] += x * y
    return c


def ppow(a, e):
    r = [1]
    for _ in range(e):
        r = pmul(r, a)
    return r


def padd(a, b, f=1):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + f * (b[i] if i < len(b) else 0) for i in range(n)]


def formel(k):
    d = k - 1
    R = 2 ** d

    def U(dd, x):
        return sum(comb(dd, nu) * 2 ** nu * sum(x ** (2 ** (dd - nu) * N_nu(nu, v)) for v in range(3))
                   for nu in range(dd + 1))

    def Up(dd, x):
        acc = [0]
        for nu in range(dd + 1):
            for v in range(3):
                acc = padd(acc, ppow(x, 2 ** (dd - nu) * N_nu(nu, v)), comb(dd, nu) * 2 ** nu)
        return acc

    def E(b_kappa):
        z = 2 ** (d - b_kappa) * N_nu(b_kappa, 0)
        assert z % 2 == 0
        return z // 2

    T1 = U(d, 4)
    T2 = 3 ** k * 2 ** R
    Sp = sum(comb(d, b) * 3 ** b * U(d - b, 4 ** (2 ** (b - 1))) for b in range(1, d + 1))
    Sm = sum(comb(d, b) * 3 ** (d + 1 - b) * sum(comb(b, kap) * 2 ** kap * 4 ** E(kap) for kap in range(b + 1))
             for b in range(1, d + 1))
    summe = T1 + T2 + Sp + Sm
    assert summe % 6 ** k == 0
    sorten = summe // 6 ** k - 1

    poly = Up(d, [1, 3])
    poly = padd(poly, ppow([1, 1], R), 3 ** k)
    for b in range(1, d + 1):
        poly = padd(poly, Up(d - b, ppow([1, 0, 3], 2 ** (b - 1))), comb(d, b) * 3 ** b)
        for kap in range(b + 1):
            poly = padd(poly, ppow([1, 0, 3], E(kap)), comb(d, b) * 3 ** (d + 1 - b) * comb(b, kap) * 2 ** kap)
    assert len(poly) <= R + 1 or not any(poly[R + 1:])
    poly = poly + [0] * (R + 1 - len(poly))
    assert all(c % 6 ** k == 0 for c in poly)
    je_r = [c // 6 ** k for c in poly[:R + 1]]
    assert je_r[0] == 1 and sum(je_r) == sorten + 1
    return T1, T2, Sp, Sm, summe, sorten, je_r


# ================================================================ Ansage
ANSAGE_JE_R = {1: 1, 2: 7, 3: 7, 4: 20, 5: 14, 6: 32, 7: 14, 8: 16}
ANSAGE_LAENGEN = {
    1: {24: 1}, 2: {36: 7}, 3: {216: 7}, 4: {54: 6, 108: 6, 162: 1, 648: 7}, 5: {648: 7, 1296: 7},
    6: {324: 7, 648: 22, 1296: 3}, 7: {648: 1, 1296: 13}, 8: {81: 1, 162: 4, 324: 6, 648: 4, 1296: 1}}


def main():
    pr("# k915, Hauptrechnung zu H640 (Python, exakt), Stufe n = 7")
    n = 7
    N = 1 << n
    S = vorzeichen(n)

    pr("# --- A. Vorzeichentabelle")
    eins_ok = bool(np.all(S[0, :] == 1) and np.all(S[:, 0] == 1))
    quad_ok = bool(all(S[x, x] == -1 for x in range(1, N)))
    out("a_e0_ist_eins", eins_ok)
    out("a_quadrate_minus_eins", quad_ok)

    res = stufe(n)
    T, P, Q, perms, namen = res["T"], res["P"], res["Q"], res["perms"], res["namen"]
    K = T.shape[0]

    pr("# --- B. Generatoren eps_4..eps_7, psi_4..psi_7")
    for nm in namen:
        pr(f"# verletzte Basisprodukte {nm}: {res['verl_je'][nm]} von {N * N}")
    out("b1_verletzungen_summe", res["verl"])
    out("b1_ordnungen_ok", res["ordn"])
    out("b1_vertauschen_verletzt", res["vert"])

    pr("# --- C. Kopien")
    out("kopien_n7", K)
    out("kopien_abschluss_verletzt", res["abschluss"])
    out("kopien_verschiedene_u", res["verschieden"])

    pr("# --- D. Wirkung in der Algebra")
    out("b1_bilder_keine_kopie", res["keine_kopie"])
    out("b5_abweichungen_teil2", res["abw_teil2"])
    stich = sorted(random.Random(640).sample(range(K), 200))
    abw = 0
    for nm, perm in zip(namen, perms):
        G = res["mats"][nm]
        ziel = perm[stich]
        for i in range(1, 8):
            Bp, Bq = bild(G, i, P[stich], Q[stich], N)
            Ep = np.zeros_like(Bp)
            Eq = np.zeros_like(Bq)
            for a in range(P.shape[1]):
                Ep[:, 8 * a + i] = 2 * P[ziel, a]
                Eq[:, 8 * a + i] = 2 * Q[ziel, a]
            bad = np.any(Bp != Ep, axis=1) | np.any(Bq != Eq, axis=1) | (ziel < 0)
            abw += int(bad.sum())
    pr("# Stichprobe: 200 Kopien (Saat 640), i = 1..7, alle 8 Generatoren; gezaehlt werden (g, Kopie, i)")
    out("d_stichprobe_abweichungen", abw)

    pr("# --- E. Bahnen")
    orb, r_von, je_r = res["orbits"], res["r_von"], res["je_r"]
    out("b2_bahnen_n7", len(orb))
    out("b2_bahnen_mischen_r", res["gemischt"])
    for r in range(1, 9):
        out(f"b3_bahnen_n7_r{r}", len(je_r[r]))
    for r in range(1, 9):
        for L in sorted(set(je_r[r]) | set(ANSAGE_LAENGEN[r])):
            out(f"b4_n7_r{r}_len{L}", je_r[r].count(L))
    for r in range(1, 9):
        out(f"b4_n7_verschiedene_laengen_r{r}", len(set(je_r[r])))

    std = int(np.where(np.all(T == 1, axis=1))[0][0])
    bahn_std = set(next(o for o in orb if std in o))
    out("b6_bahn_standard", len(bahn_std))
    sig = list(itertools.product([1, -1], repeat=3))
    affin = set()
    for a in itertools.product(range(3), repeat=4):
        tup = [1 + (a[0] + a[1] * s[0] + a[2] * s[1] + a[3] * s[2]) % 3 for s in sig]
        affin.add(int(code_von(np.array([tup], dtype=np.int64))[0]) - 1)
    pr(f"# Zahl der Tupel mit vollem Traeger und affiner Phase: {len(affin)}")
    out("b6_affin_gleich_bahn", affin == bahn_std)

    pr("# --- F. Gruppe auf den Kopien")
    out("b5_gruppenordnung_n7", res["ordnung"])

    pr("# --- G. Alternative Elemente")
    alt, emax = alternative(n, S, P, Q)
    pr(f"# float64-Schranke: groesster Eintrag |P|,|Q| = {emax} <= 16; Eintraege von P^2 + 3 Q^2 und PQ + QP")
    pr(f"# hoechstens 4*128*{emax}^2 = {4 * 128 * emax * emax}, weit unter 2^53; Ganzzahligkeit je Block geprueft")
    r8_nicht_affin = next(c for c in range(K) if r_von[c] == 8 and c not in affin)
    r_klein = next(c for c in range(K) if r_von[c] == 4)
    for label, c in (("Standard-Kopie", std), ("r = 8 ohne affine Phase", r8_nicht_affin), ("r = 4", r_klein)):
        rein = alternativ_reines_python(n, S, P[c], Q[c])
        pr(f"# Gegenpruefung reines Python, {label}, Tupel {T[c].tolist()}: alternativ = {rein}; "
           f"Matrixrechnung: {bool(alt[c])}; gleich: {rein == bool(alt[c])}")
    menge = set(np.nonzero(alt)[0].tolist())
    out("b6_alternative_kopien", len(menge))
    out("b6_alternative_gleich_bahn", menge == bahn_std)
    out("b6_alternative_bahnen", sum(1 for o in orb if menge & set(o)))
    liste = sorted(menge)
    pol = polarisiert(n, S, P[liste], Q[liste])
    out("b6_polarisiert_verletzt", pol)

    pr("# --- H. Stufen 4, 5, 6 (nicht blind)")
    low = {}
    verl456 = 0
    for nn in (4, 5, 6):
        x = stufe(nn)
        low[nn] = x
        out(f"bahnen_n{nn}", len(x["orbits"]))
        out(f"gruppenordnung_n{nn}", x["ordnung"])
        verl456 += x["verl"] + x["keine_kopie"]
        for r, ls in x["je_r"].items():
            pr(f"# n = {nn}, r = {r}: Bahnlaengen {ls}")
        pr(f"# n = {nn}: Ordnungen ok {x['ordn']}, Vertauschen verletzt {x['vert']}, Abschluss verletzt "
           f"{x['abschluss']}, verschiedene u {x['verschieden']}, Abweichungen Teil 2 {x['abw_teil2']}, "
           f"Bahnen mit gemischtem r {x['gemischt']}")
    out("verletzungen_n456", verl456)

    pr("# --- I. Zaehlformel aus Teil 4")
    fo = {}
    for k in range(1, 6):
        T1v, T2v, Sp, Sm, summe, sorten, jr = formel(k)
        fo[k] = (T1v, T2v, Sp, Sm, summe, sorten, jr)
        out(f"formel_T1_k{k}", T1v)
        out(f"formel_T2_k{k}", T2v)
        out(f"formel_Splus_k{k}", Sp)
        out(f"formel_Sminus_k{k}", Sm)
        out(f"fixpunktsumme_k{k}", summe)
        out(f"formel_sorten_k{k}", sorten)
        for r in range(1, 2 ** (k - 1) + 1):
            out(f"formel_sorten_k{k}_r{r}", jr[r])
    out("stufe8_sorten", fo[5][5])
    out("stufe8_oktonionisch", fo[5][6][16])

    pr("# --- J. Vergleich mit der Ansage der Vorab-Notiz")
    fails = 0

    def urteil(name, ok, text):
        nonlocal fails
        fails += 0 if ok else 1
        pr(f"# {name}: {'PASS' if ok else 'FAIL'} ({text})")

    urteil("b1", res["verl"] == 0 and res["ordn"] == 8 and res["keine_kopie"] == 0,
           "0 Verletzungen, 8 Ordnungen, jedes Bild eine Kopie")
    urteil("b2", len(orb) == 111, "111 Bahnen")
    urteil("b3", all(len(je_r[r]) == ANSAGE_JE_R[r] for r in ANSAGE_JE_R) and res["gemischt"] == 0,
           "Bahnen je r: 1, 7, 7, 20, 14, 32, 14, 16")
    urteil("b4", all({L: je_r[r].count(L) for L in set(je_r[r])} == ANSAGE_LAENGEN[r] for r in range(1, 9)),
           "Bahnlaengen je r wie in der Tabelle")
    urteil("b5", res["ordnung"] == 1296 and res["abw_teil2"] == 0, "Ordnung 1296, Wirkung wie Teil 2")
    urteil("b6", len(bahn_std) == 81 and affin == bahn_std and len(menge) == 81 and menge == bahn_std,
           "Standard-Bahn 81 = affine Phasen = alternative Kopien")
    urteil("Zusatz Kontrollen n7", eins_ok and quad_ok and res["vert"] == 0 and K == 65535 and res["abschluss"] == 0
           and res["verschieden"] == 65535 and abw == 0 and pol == 0,
           "A, Vertauschen, Kopienzahl, Abschluss, Stichprobe, polarisiert")
    urteil("Zusatz Stufen 4-6", [len(low[x]["orbits"]) for x in (4, 5, 6)] == [1, 2, 7]
           and [low[x]["ordnung"] for x in (4, 5, 6)] == [6, 36, 216] and verl456 == 0,
           "Bahnen 1, 2, 7; Ordnungen 6, 36, 216")
    urteil("Zusatz Formel Anzahlen", [fo[k][5] for k in range(1, 6)] == [1, 2, 7, 111, 561431]
           and fo[5][6][16] == 6194 and [fo[k][6][-1] for k in (1, 2, 3, 4)] == [1, 1, 2, 16],
           "1, 2, 7, 111, 561431; oktonionisch 1, 1, 2, 16, 6194")
    urteil("Zusatz Formel Zwischenwerte", list(fo[4][:5]) == [73224, 20736, 20088, 31104, 145152]
           and list(fo[5][:5]) == [4297969674, 15925248, 17088246, 34712064, 4365695232]
           and [fo[k][4] for k in (1, 2)] == [12, 108] and fo[3][4] == 1728,
           "T1, T2, S+, S- fuer k = 4, 5; Fixpunktsummen")
    urteil("Zusatz Formel nach r gegen direkte Rechnung",
           fo[4][6][1:] == [len(je_r[r]) for r in range(1, 9)]
           and all(fo[x - 3][6][1:] == [len(low[x]["je_r"][r]) for r in sorted(low[x]["je_r"])] for x in (4, 5, 6)),
           "Koeffizienten = Bahnen je r, n = 4 bis 7")
    out("k915_fail_gesamt", fails)
    pr(f"# Laufzeit s: {round(time.time() - T0, 1)}")
    pr(f"# Spitzenspeicher MB: {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024}")


if __name__ == "__main__":
    main()
