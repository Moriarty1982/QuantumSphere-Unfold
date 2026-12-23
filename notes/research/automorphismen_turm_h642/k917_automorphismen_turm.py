"""k917, Hauptrechnung zu Test H642 (volle Automorphismengruppe im Cayley-Dickson-Turm).

Aufruf: python3 k917_automorphismen_turm.py > k917_out.txt     (schreibt ausserdem k917_vektoren.json neben das Skript)

Verdopplung: (a,b)(c,d) = (a c - conj(d) b, d a + b conj(c)), conj(a,b) = (conj a, -b); e_i e_j = s[i,j] e_(i xor j).
A_n hat die Dimension 2^n. Alle Pruefungen exakt (ganze Zahlen; Q(sqrt 3) als (R + sqrt3 S)/d mit ganzen R, S).
Gleitkomma nur im ausdruecklich so bezeichneten Zusatzvergleich bei A1.
"""
import os

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")

import collections
import json
import math
import pathlib
import random
import sys
import time
from fractions import Fraction
from functools import lru_cache

import numpy as np

ORDNER = pathlib.Path(__file__).resolve().parent
T0 = time.time()
ZAEHL = {"PASS": 0, "FAIL": 0}
N_PROBEN = 200
rng = random.Random(642)
VEK = {"b1": {}, "b4": []}


def pr(s=""):
    print(s, flush=True)


def probe(name, stichproben, abweichungen, zusatz=""):
    ok = abweichungen == 0 and stichproben >= 1
    ZAEHL["PASS" if ok else "FAIL"] += 1
    pr(f"{name}: Stichproben = {stichproben}, Abweichungen = {abweichungen}, {'PASS' if ok else 'FAIL'}{zusatz}")


def wert(name, v):
    pr(f"{name} = {v}")


# ------------------------------------------------------------------ Verdopplung
def konj(x):
    return [x[0]] + [-v for v in x[1:]]


def mal_rek(x, y):
    if len(x) == 1:
        return [x[0] * y[0]]
    h = len(x) // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    links = [p - q for p, q in zip(mal_rek(a, c), mal_rek(konj(d), b))]
    rechts = [p + q for p, q in zip(mal_rek(d, a), mal_rek(b, konj(c)))]
    return links + rechts


@lru_cache(maxsize=None)
def vz(n):
    """s[i,j] mit e_i e_j = s[i,j] e_(i^j)."""
    N = 1 << n
    s = np.zeros((N, N), dtype=np.int64)
    basis = [[int(i == j) for j in range(N)] for i in range(N)]
    for i in range(N):
        for j in range(N):
            v = mal_rek(basis[i], basis[j])
            assert sum(map(abs, v)) == 1
            s[i, j] = v[i ^ j]
    return s


@lru_cache(maxsize=None)
def xor_tafel(N):
    i = np.arange(N)
    return i[:, None] ^ i[None, :]


@lru_cache(maxsize=None)
def tafel(n):
    """T[a,b,m] = Koeffizient von e_m in e_a e_b."""
    N = 1 << n
    T = np.zeros((N, N, N), dtype=np.int64)
    i = np.arange(N)
    T[i[:, None], i[None, :], xor_tafel(N)] = vz(n)
    return T


def stufe(N):
    return N.bit_length() - 1


def L(x):
    """Matrix y -> x y."""
    N = len(x)
    X = xor_tafel(N)  # X[m,j] = m^j
    return x[X] * vz(stufe(N))[X, np.arange(N)[None, :]]


def mal(x, y):
    return L(x) @ y


def alternator(x):
    """Matrix y -> (xx)y - x(xy)."""
    Lx = L(x)
    return L(Lx @ x) - Lx @ Lx


def ist_alternativ(x):
    return not np.any(alternator(x))


def e(N, i):
    v = np.zeros(N, dtype=np.int64)
    v[i] = 1
    return v


def sp(x, y):
    return int(x @ y)


def qs(M):
    return int((M * M).sum())


def zv(N, lo=-5, hi=5):
    return np.array([rng.randint(lo, hi) for _ in range(N)], dtype=np.int64)


def rein(N):
    v = zv(N)
    v[0] = 0
    return v


def nz():
    while True:
        r = rng.randint(-5, 5)
        if r:
            return r


def unabh(a, b):
    """linear unabhaengig (Gram-Determinante mit Python-Ganzzahlen)."""
    return sp(a, a) * sp(b, b) - sp(a, b) ** 2 != 0


def alt_element(n):
    """Reines alternatives Element != 0 von A_n: n = 3 beliebig; n >= 4 Basiselement oder [p';z'] + beta' u'."""
    N = 1 << n
    if n == 3:
        while True:
            v = rein(8)
            if np.any(v):
                return v
    if rng.random() < 0.2:
        return e(N, rng.randrange(1, N))
    p = alt_element(n - 1)
    while True:
        z0, z1, beta = rng.randint(-3, 3), rng.randint(-3, 3), rng.randint(-5, 5)
        x = np.concatenate([z0 * p, z1 * p])
        x[N // 2] += beta
        if np.any(x):
            return x


# ------------------------------------------------------------------ 0
def vorpruefung():
    pr("# --- 0. Vorzeichentafel gegen rekursive Multiplikation")
    for n in range(1, 7):
        ab = 0
        for _ in range(20):
            x, y = zv(1 << n), zv(1 << n)
            ab += mal(x, y).tolist() != mal_rek(x.tolist(), y.tolist())
        probe(f"v0_tafel_n{n}", 20, ab)


# ------------------------------------------------------------------ b1
def b1():
    pr("# --- b1: Alternator von (a, beta+b') = der von (a, b'); L_Y L_u + L_u L_Y = 0 (alle Basiselemente y)")
    for n in (3, 4, 5):
        N = 1 << n
        u = e(2 * N, N)
        ab_alt = ab_anti = nichtnull = 0
        Lu = L(u)
        for i in range(N_PROBEN):
            if i % 2 == 0:
                a, b = rein(N), rein(N)
            else:  # Faelle mit verschwindendem Alternator: a alternativ, b = lambda a
                a = alt_element(n)
                b = rng.randint(-5, 5) * a
            beta = rng.randint(-5, 5)
            Y = np.concatenate([a, b])
            X = Y + beta * u
            MX, MY = alternator(X), alternator(Y)
            ab_alt += not np.array_equal(MX, MY)
            LY = L(Y)
            ab_anti += bool(np.any(LY @ Lu + Lu @ LY))
            nichtnull += bool(np.any(MY))
            if i < 20:
                wert(f"b1_q_n{n}_v{i}", qs(MX))
                VEK["b1"].setdefault(str(n), []).append({"a": a.tolist(), "b": b.tolist(), "beta": beta})
        probe(f"b1_alternator_gleich_n{n}", N_PROBEN, ab_alt,
              f" (Alternator ungleich 0 in {nichtnull}, gleich 0 in {N_PROBEN - nichtnull} Stichproben)")
        probe(f"b1_antikommutator_n{n}", N_PROBEN, ab_anti)


# ------------------------------------------------------------------ b2
def b2():
    pr("# --- b2: x = [p;z] + beta u alternativ, x + beta'' u alternativ, x + y nicht alternativ (Lemma v5-r159.6)")
    for n in (3, 4, 5):
        N = 1 << n
        u = e(2 * N, N)
        ab_p = ab_x = ab_bu = ab_xy = ab_xy_gem = 0
        faelle = collections.Counter()
        for i in range(N_PROBEN):
            if i % 10 == 0:
                p = nz() * e(N, 1 + (i // 10) % 2)  # p Vielfaches von e1 bzw. e2: Wahl von q wird gebraucht
            else:
                p = alt_element(n)
            ab_p += not (p[0] == 0 and np.any(p) and ist_alternativ(p))
            z1 = 0 if i % 4 == 0 else rng.randint(-5, 5)
            z0 = nz() if z1 == 0 else rng.randint(-5, 5)
            beta = rng.randint(-5, 5)
            x = np.concatenate([z0 * p, z1 * p]) + beta * u
            ab_x += not ist_alternativ(x)
            ab_bu += not ist_alternativ(x + rng.randint(-7, 7) * u)
            q = next(e(N, k) for k in (1, 2) if unabh(p, e(N, k)))
            faelle["q=e1" if q[1] else "q=e2"] += 1
            null = np.zeros(N, dtype=np.int64)
            if z1 != 0:
                y = np.concatenate([q, null])
                faelle["z1!=0"] += 1
            else:
                y = np.concatenate([null, q])
                faelle["z1=0"] += 1
            ab_xy += not ist_alternativ(y)  # y selbst muss in A_(n+1) alternativ sein
            ab_xy_gem += ist_alternativ(x + y)
        probe(f"b2_vorpruefung_p_alternativ_n{n}", N_PROBEN, ab_p)
        probe(f"b2_x_alternativ_n{n}", N_PROBEN, ab_x)
        probe(f"b2_x+beta_u_alternativ_n{n}", N_PROBEN, ab_bu)
        probe(f"b2_y_alternativ_n{n}", N_PROBEN, ab_xy)
        probe(f"b2_x+y_nicht_alternativ_n{n}", N_PROBEN, ab_xy_gem, f" (Faelle {dict(sorted(faelle.items()))})")


# ------------------------------------------------------------------ b3
def b3():
    pr("# --- b3: Komponenten von [p1;z1] + [p2;z2] (Claim in Lemma v5-r159.8)")
    for n in (3, 4, 5):
        N = 1 << n
        ab_nr = ab_r = 0
        for i in range(N_PROBEN):
            while True:
                p1, p2 = rein(N), rein(N)
                if unabh(p1, p2):
                    break
            if i % 4 == 0:  # auch alternative p
                while True:
                    p1, p2 = alt_element(n), alt_element(n)
                    if unabh(p1, p2):
                        break
            while True:  # z1/z2 nicht reell
                z = [rng.randint(-5, 5) for _ in range(4)]
                if z[0] * z[3] - z[1] * z[2] != 0:
                    break
            a, b, c, d = z
            ab_nr += not unabh(a * p1 + c * p2, b * p1 + d * p2)
            # z1/z2 reell: z1 = r w, z2 = t w
            while True:
                w0, w1 = rng.randint(-5, 5), rng.randint(-5, 5)
                if w0 or w1:
                    break
            r, t = nz(), nz()
            ab_r += unabh(r * w0 * p1 + t * w0 * p2, r * w1 * p1 + t * w1 * p2)
        probe(f"b3_nichtreell_komponenten_unabhaengig_n{n}", N_PROBEN, ab_nr)
        probe(f"b3_reell_komponenten_abhaengig_n{n}", N_PROBEN, ab_r)


# ------------------------------------------------------------------ b4
def komm(p, q):
    """pq - qp = 2 (p wedge q)."""
    return mal(p, q) - mal(q, p)


def plus(X):
    v = np.zeros(8, dtype=np.int64)
    v[1:4] = X[1:4]
    return v


def minus(X):
    v = np.zeros(8, dtype=np.int64)
    v[4:8] = X[4:8]
    return v


def stern2(X, Y):
    """2 (X stern Y)."""
    return (komm(plus(X), plus(Y)) - komm(minus(X), minus(Y)) - komm(plus(X), minus(Y)) - komm(minus(X), plus(Y)))


def b4():
    pr("# --- b4: Lemma v5-r159.9 und verdrehtes Produkt in den Oktonionen")
    ab_c = ab_d = ab_st = nichtnull = 0
    for i in range(N_PROBEN):
        p, q, r, X = rein(8), rein(8), rein(8), rein(8)
        Y = minus(zv(8))
        links_c = mal(p, mal(q, r)) + mal(q, mal(p, r))
        pq_qp = mal(p, q) + mal(q, p)
        ab_c += not (np.array_equal(links_c, mal(pq_qp, r))
                     and np.array_equal(pq_qp, -2 * sp(p, q) * e(8, 0))
                     and np.array_equal(links_c, -2 * sp(p, q) * r))
        ppq = komm(p, komm(p, q))  # = 4 p wedge (p wedge q)
        ab_d += not np.array_equal(ppq, 4 * (-sp(p, p) * q + sp(p, q) * p))
        links = stern2(X, stern2(X, Y)) + 4 * sp(X, X) * Y - 4 * sp(X, Y) * X  # = 4 * linke Seite
        rechts = -2 * komm(plus(X), komm(minus(X), Y))                          # = 4 * rechte Seite
        ab_st += not np.array_equal(links, rechts)
        nichtnull += bool(np.any(links))
        if i < 20:
            wert(f"b4_c_v{i}", qs(links_c))
            wert(f"b4_d_v{i}", qs(ppq))
            wert(f"b4_e_v{i}", qs(links))
            VEK["b4"].append({k: v.tolist() for k, v in zip("pqrXY", (p, q, r, X, Y))})
    probe("b4c_p(qr)+q(pr)=(pq+qp)r", N_PROBEN, ab_c)
    probe("b4d_p^(p^q)", N_PROBEN, ab_d)
    ab = anz = 0
    for i in range(1, 8):
        for j in range(1, 8):
            if i == j:
                continue
            x, y = e(8, i), e(8, j)
            z = mal(x, y)
            for k in range(1, 8):
                if k in (i, j, i ^ j):
                    continue
                w = e(8, k)
                anz += 1
                ab += not np.array_equal(mal(mal(x, w), mal(y, w)), -z)
    probe("b4e_(xw)(yw)=-z_alle_Basistripel", anz, ab, " (vollstaendig)")
    Ep, Em = (1, 2, 3), (4, 5, 6, 7)
    for name, A, B, ziel in (("E+^E+_in_E+", Ep, Ep, Ep), ("E-^E-_in_E+", Em, Em, Ep), ("E+^E-_in_E-", Ep, Em, Em)):
        ab = anz = 0
        for i in A:
            for j in B:
                v = komm(e(8, i), e(8, j))
                anz += 1
                ab += any(v[k] for k in range(8) if k not in ziel)
        probe(f"b4_{name}", anz, ab, " (vollstaendig, Basis)")
    probe("b4_stern_identitaet", N_PROBEN, ab_st)
    wert("b4_stern_rechte_seite_ungleich_0_von_200", nichtnull)
    probe("b4_stern_mindestens_ein_Beispiel_ungleich_0", N_PROBEN, int(nichtnull == 0))


# ------------------------------------------------------------------ c/A1
def rang_q(zeilen, m):
    """Rang ueber Q (Fraction, zeilenweise Reduktion); gibt (Rang, reduzierte Zeilen {pivot: zeile})."""
    basis = {}
    for z in zeilen:
        v = {k: Fraction(c) for k, c in z}
        while v:
            piv = min(v)
            if piv not in basis:
                f = v[piv]
                basis[piv] = {k: c / f for k, c in v.items()}
                break
            f = v[piv]
            for k, c in basis[piv].items():
                v[k] = v.get(k, 0) - f * c
                if v[k] == 0:
                    del v[k]
        if len(basis) == m:
            break
    return len(basis), basis


def rang_mod(zeilen, p):
    basis = {}
    for z in zeilen:
        v = {k: c % p for k, c in z if c % p}
        while v:
            piv = min(v)
            if piv not in basis:
                inv = pow(v[piv], -1, p)
                basis[piv] = {k: c * inv % p for k, c in v.items()}
                break
            f = v[piv]
            for k, c in basis[piv].items():
                v[k] = (v.get(k, 0) - f * c) % p
                if v[k] == 0:
                    del v[k]
    return len(basis)


def nullraum(basis, m):
    frei = [k for k in range(m) if k not in basis]
    loesungen = []
    for f in frei:
        x = [Fraction(0)] * m
        x[f] = Fraction(1)
        for piv in sorted(basis, reverse=True):
            x[piv] = -sum((c * x[k] for k, c in basis[piv].items() if k != piv), Fraction(0))
        loesungen.append(x)
    return loesungen


def zeile(terme):
    v = collections.defaultdict(int)
    for k, c in terme:
        v[k] += int(c)
    z = tuple(sorted((k, c) for k, c in v.items() if c))
    if z and z[0][1] < 0:
        z = tuple((k, -c) for k, c in z)
    return z


def a1():
    pr("# --- c/A1: Dimension der Derivationen D(xy) = D(x)y + xD(y), exakt")
    pr("# Verfahren: D(e_c) = Summe D[m,c] e_m. Die Gleichung fuer (i, j, Koeffizient m) enthaelt nur D[m,c] mit")
    pr("# m^c = t = m^i^j; das System zerfaellt in 2^n Bloecke (je 2^n Unbekannte, alle 4^n Paare (i,j)).")
    pr("# Rang je Block ueber Q (Fraction) und modulo zweier Primzahlen; jede Nullraum-Loesung wird als D eingesetzt.")
    for n in (3, 4, 5, 6):
        t0 = time.time()
        N = 1 << n
        s = vz(n).tolist()
        dim = dim_p1 = dim_p2 = 0
        je_block = []
        ab = anz = 0
        for t in range(N):
            zeilen = set()
            for i in range(N):
                for j in range(N):
                    m = t ^ i ^ j
                    zeilen.add(zeile(((i ^ j, s[i][j]), (i, -s[m ^ j][j]), (j, -s[i][m ^ i]))))
            zeilen.discard(())
            zeilen = sorted(zeilen)
            r, basis = rang_q(zeilen, N)
            dim += N - r
            dim_p1 += N - rang_mod(zeilen, 2147483647)
            dim_p2 += N - rang_mod(zeilen, 1000003)
            je_block.append(N - r)
            for x in nullraum(basis, N):  # Einsetzen in die volle Leibniz-Regel auf allen Basispaaren
                nenner = math.lcm(*(c.denominator for c in x))
                D = np.zeros((N, N), dtype=np.int64)
                for c in range(N):
                    D[c ^ t, c] = int(x[c] * nenner)
                assert np.any(D)
                anz += 1
                for i in range(N):
                    Li = L(e(N, i))
                    links = D[:, i ^ np.arange(N)] * vz(n)[i][None, :]
                    rechts = np.stack([mal(D[:, i], e(N, j)) for j in range(N)], axis=1) + Li @ D
                    ab += not np.array_equal(links, rechts)
        wert(f"A1_dim_n{n}", dim)
        wert(f"A1_dim_mod_2147483647_n{n}", dim_p1)
        wert(f"A1_dim_mod_1000003_n{n}", dim_p2)
        pr(f"A1_dim_je_Block_n{n} (Block t: Dimension, nur ungleich 0) = { {t: d for t, d in enumerate(je_block) if d} }")
        probe(f"c_A1_loesungen_erfuellen_Leibniz_n{n}", anz, ab)
        probe(f"c_A1_dim=14_n{n}", 1, int(not (dim == dim_p1 == dim_p2 == 14)), f" ({time.time() - t0:.1f} s)")
        if n <= 4:  # Kontrolle ohne Blockzerlegung
            zeilen = set()
            for i in range(N):
                for j in range(N):
                    for m in range(N):
                        zeilen.add(zeile(((m * N + (i ^ j), s[i][j]), ((m ^ j) * N + i, -s[m ^ j][j]),
                                          ((m ^ i) * N + j, -s[i][m ^ i]))))
            zeilen.discard(())
            zeilen = sorted(zeilen)
            voll = N * N - rang_q(zeilen, N * N)[0]
            wert(f"A1_dim_ohne_Blockzerlegung_n{n}", voll)
            M = np.zeros((len(zeilen), N * N))
            for k, z in enumerate(zeilen):
                for c, v in z:
                    M[k, c] = v
            wert(f"A1_dim_Gleitkomma_Zusatzvergleich_n{n}", int(N * N - np.linalg.matrix_rank(M)))
            probe(f"c_A1_ohne_Blockzerlegung_gleich_n{n}", 1, int(voll != dim))


# ------------------------------------------------------------------ c/A2
def invarianten(n):
    """Anzahl verschwindender Basis-Assoziatoren mit e_x an erster bzw. mittlerer Stelle: bleibt bei
    vorzeichenbehafteten Automorphismen erhalten."""
    N = 1 << n
    s, X = vz(n), xor_tafel(N)
    inv = []
    for x in range(N):
        erst = int((s[x][:, None] * s[x ^ np.arange(N)] == s * s[x][X]).sum())
        mitte = int((s[:, x][:, None] * s[np.arange(N) ^ x] == s[x][None, :] * s[:, x ^ np.arange(N)]).sum())
        inv.append((erst, mitte))
    return inv


def suche(n, beschneiden=True, grenze_s=7200):
    """Alle Automorphismen e_x -> sig[x] e_pi[x] durch Rueckverfolgung ueber die Bilder von e_1, e_2, e_4, ..."""
    N = 1 << n
    s = vz(n)
    X = xor_tafel(N)
    inv = invarianten(n) if beschneiden else [0] * N
    loesungen = []
    knoten = [0]
    t0 = time.time()
    pi = np.zeros(N, dtype=np.int64)
    sig = np.ones(N, dtype=np.int64)

    def schritt(k):
        if time.time() - t0 > grenze_s:
            raise TimeoutError
        if k == n:
            loesungen.append((pi.copy(), sig.copy()))
            return
        h = 1 << k
        bild = set(pi[:h].tolist())
        for y in range(1, N):
            if y in bild or inv[y] != inv[h]:
                continue
            pi_h = pi[:h] ^ y
            if inv[h] != 0 and [inv[v] for v in pi_h.tolist()] != inv[h:2 * h]:
                continue
            for tau in (1, -1):
                knoten[0] += 1
                pi[h:2 * h] = pi_h
                # e_x e_h = s[x,h] e_(x+h)
                sig[h:2 * h] = s[:h, h] * sig[:h] * tau * s[pi[:h], y]
                m = 2 * h
                p, g = pi[:m], sig[:m]
                sub = X[:m, :m]
                if np.array_equal(s[:m, :m] * g[sub], g[:, None] * g[None, :] * s[p[:, None], p[None, :]]):
                    assert np.array_equal(p[sub], p[:, None] ^ p[None, :])
                    schritt(k + 1)

    schritt(0)
    return loesungen, knoten[0], time.time() - t0


def voll_multiplikativ(n, pi, sig):
    """phi(e_i e_j) = phi(e_i) phi(e_j) auf allen Basispaaren (fuer e_x -> sig e_pi: Index und Vorzeichen)."""
    s, X = vz(n), xor_tafel(1 << n)
    return (np.array_equal(pi[X], pi[:, None] ^ pi[None, :])
            and np.array_equal(s * sig[X], sig[:, None] * sig[None, :] * s[pi[:, None], pi[None, :]]))


def voll_dicht(n, pi, sig):
    """Dasselbe ueber die dichte Strukturtafel (unabhaengig von der Vorzeichentafel-Formel)."""
    N = 1 << n
    T = tafel(n)
    F = np.zeros((N, N), dtype=np.int64)
    F[pi, np.arange(N)] = sig
    P = np.tensordot(np.tensordot(F, T, axes=(0, 0)), F, axes=(1, 0))  # (i, m, j)
    LHS = vz(n)[:, None, :] * F[:, xor_tafel(N)].transpose(1, 0, 2)
    return np.array_equal(P, LHS)


LOESUNGEN = {}


def a2():
    pr("# --- c/A2: Automorphismen, die die Basis bis auf Vorzeichen permutieren (vollstaendige Rueckverfolgung)")
    pr("# Beschneidung: (a) Teilalgebra <e_1..e_2^k> konsistent; (b) Anzahl verschwindender Basis-Assoziatoren mit e_x")
    pr("# an erster/mittlerer Stelle muss erhalten bleiben. (b) wird fuer n = 3, 4, 5 durch Laeufe ohne (b) geprueft.")
    for n in (3, 4, 5, 6):
        erwartet = 1344 * 2 ** (n - 3)
        try:
            lo, knoten, dauer = suche(n)
        except TimeoutError:
            wert(f"A2_anzahl_n{n}", "nicht gerechnet (Zeitgrenze 7200 s)")
            continue
        LOESUNGEN[n] = lo
        N = 1 << n
        wert(f"A2_anzahl_n{n}", len(lo))
        verschieden = len({(tuple(p), tuple(g)) for p, g in lo})
        probe(f"c_A2_voll_multiplikativ_n{n}", len(lo),
              sum(not (p[0] == 0 and g[0] == 1 and len(set(p.tolist())) == N and voll_multiplikativ(n, p, g)) for p, g in lo)
              + (len(lo) - verschieden))
        stich = random.Random(642 + n).sample(range(len(lo)), min(200, len(lo)))
        probe(f"c_A2_dichte_Kontrolle_n{n}", len(stich), sum(not voll_dicht(n, *lo[k]) for k in stich))
        if n >= 4:
            u = N // 2
            pu = sum(1 for p, g in lo if p[u] == u and g[u] == 1)
            mu = sum(1 for p, g in lo if p[u] == u and g[u] == -1)
            wert(f"A2_u_auf_plus_u_n{n}", pu)
            wert(f"A2_u_auf_minus_u_n{n}", mu)
            wert(f"A2_u_auf_anderes_n{n}", len(lo) - pu - mu)
        probe(f"c_A2_anzahl={erwartet}_n{n}", 1, int(len(lo) != erwartet),
              f" (Knoten {knoten}, {dauer:.1f} s)")
    for n in (3, 4, 5):
        lo, knoten, dauer = suche(n, beschneiden=False)
        wert(f"A2_anzahl_ohne_Invarianten_n{n}", len(lo))
        probe(f"c_A2_ohne_Invarianten_gleich_n{n}", 1, int(len(lo) != len(LOESUNGEN[n])), f" (Knoten {knoten}, {dauer:.1f} s)")


# ------------------------------------------------------------------ b5 (Q(sqrt 3))
class M3:
    """Matrix (R + sqrt3 S)/d, gekuerzt."""

    def __init__(self, R, S=None, d=1):
        R = np.array(R, dtype=np.int64)
        S = np.zeros_like(R) if S is None else np.array(S, dtype=np.int64)
        g = math.gcd(d, int(np.gcd.reduce(np.abs(R).ravel())), int(np.gcd.reduce(np.abs(S).ravel())))
        self.R, self.S, self.d = R // g, S // g, d // g

    def __matmul__(a, b):
        R, S, d = a.R @ b.R + 3 * (a.S @ b.S), a.R @ b.S + a.S @ b.R, a.d * b.d
        assert max(np.abs(R).max(), np.abs(S).max(), d) < 2 ** 28
        return M3(R, S, d)

    def __eq__(a, b):
        return a.d == b.d and np.array_equal(a.R, b.R) and np.array_equal(a.S, b.S)


def eins(N):
    return M3(np.eye(N, dtype=np.int64))


def eps_mat(n):
    N = 1 << n
    return M3(np.diag([1] * (N // 2) + [-1] * (N // 2)))


def psi_mat(n):
    """psi(a,b) = (Re a - Im a/2 + sqrt3/2 Im b, Re b - sqrt3/2 Im a - Im b/2), als (R + sqrt3 S)/2."""
    N = 1 << n
    h = N // 2
    R, S = np.zeros((N, N), dtype=np.int64), np.zeros((N, N), dtype=np.int64)
    R[0, 0] = R[h, h] = 2
    for k in range(1, h):
        R[k, k] = -1       # erste Komponente aus a
        S[h + k, k] = -1   # zweite Komponente aus a
        S[k, h + k] = 1    # erste Komponente aus b
        R[h + k, h + k] = -1
    return M3(R, S, 2)


def heben(A, mal_=1):
    """A -> A (+) A (+) ... (mal_ Verdopplungen)."""
    for _ in range(mal_):
        Z = np.zeros_like(A.R)
        A = M3(np.block([[A.R, Z], [Z, A.R]]), np.block([[A.S, Z], [Z, A.S]]), A.d)
    return A


def produkte(n, A, B):
    """(i, m, j): Koeffizient von e_m in (Spalte i von A)(Spalte j von B)."""
    return np.tensordot(np.tensordot(A, tafel(n), axes=(0, 0)), B, axes=(1, 0))


def multiplikativ(n, F):
    N = 1 << n
    s = vz(n)[:, None, :]
    X = xor_tafel(N)
    lr = F.d * s * F.R[:, X].transpose(1, 0, 2)
    ls = F.d * s * F.S[:, X].transpose(1, 0, 2)
    pr_ = produkte(n, F.R, F.R)
    ps_ = produkte(n, F.R, F.S)
    if np.any(F.S):
        pr_ = pr_ + 3 * produkte(n, F.S, F.S)
        ps_ = ps_ + produkte(n, F.S, F.R)
    else:
        ps_ = 0 * pr_
    return np.array_equal(lr, pr_) and np.array_equal(ls, ps_)


# zeta_quer^k = (c0 + c1 u) als (r0, s0, r1, s1) / 2 mit c_i = (r_i + sqrt3 s_i)/2
ZQ = [(2, 0, 0, 0), (-1, 0, 0, -1), (-1, 0, 0, 1)]


def rueckgewinnen(n, phi):
    """Verfahren aus dem Beweis: e aus dem Bild von u, k aus der Phase von P0, dann g."""
    N = 1 << n
    bild_u_R, bild_u_S = phi.R[:, N], phi.S[:, N]
    if np.any(bild_u_S) or np.abs(bild_u_R).sum() != phi.d or abs(int(bild_u_R[N])) != phi.d:
        return None
    ee = 0 if bild_u_R[N] == phi.d else 1
    f0 = eps_mat(n + 1) @ phi if ee else phi

    def haelften(x):
        return f0.R[:N, x], f0.S[:N, x], f0.R[N:, x], f0.S[N:, x]

    ks = []
    v0r, v0s, v1r, v1s = haelften(1)
    for k, (r0, s0, r1, s1) in enumerate(ZQ):
        # v1 c0 - v0 c1 = 0
        rr = v1r * r0 + 3 * v1s * s0 - (v0r * r1 + 3 * v0s * s1)
        ss = v1r * s0 + v1s * r0 - (v0r * s1 + v0s * r1)
        if not np.any(rr) and not np.any(ss):
            ks.append(k)
    if len(ks) != 1:
        return None
    k = ks[0]
    r0, s0, r1, s1 = ZQ[k]
    GR, GS = np.zeros((N, N), dtype=np.int64), np.zeros((N, N), dtype=np.int64)
    nenner = 2 * f0.d
    GR[0, 0] = nenner
    for x in range(1, N):
        v0r, v0s, v1r, v1s = haelften(x)
        wr = r0 * v0r + 3 * s0 * v0s + r1 * v1r + 3 * s1 * v1s  # w = c0 v0 + c1 v1, Nenner 2 d
        ws = r0 * v0s + s0 * v0r + r1 * v1s + s1 * v1r
        # Probe v = c w (Nenner 4 d), also 4 v_Zaehler = (r + sqrt3 s)(wr + sqrt3 ws)
        for (r, s_, vr, vs) in ((r0, s0, v0r, v0s), (r1, s1, v1r, v1s)):
            if not (np.array_equal(r * wr + 3 * s_ * ws, 4 * vr) and np.array_equal(r * ws + s_ * wr, 4 * vs)):
                return None
        if wr[0] or ws[0]:
            return None
        GR[:, x], GS[:, x] = wr, ws
    return ee, k, M3(GR, GS, nenner)


def b5():
    pr("# --- b5: phi = eps^e psi^k (g+g); Verfahren aus Lemma v5-r159.6/.7 liefert e, k, g zurueck (Q(sqrt3), exakt)")
    for n in (3, 4, 5):
        N = 1 << n
        anz_proben = N_PROBEN
        ab_g = ab_mult = ab_r = ab_nach = 0
        mit_sigma = mit_wurzel = 0
        verteilung = collections.Counter()
        gens = []
        for t in range(4, n + 1):
            gens += [(f"eps{t}", heben(eps_mat(t), n - t)), (f"psi{t}", heben(psi_mat(t), n - t))]
        for i in range(anz_proben):
            p, sg = LOESUNGEN[n][rng.randrange(len(LOESUNGEN[n]))]
            R = np.zeros((N, N), dtype=np.int64)
            R[p, np.arange(N)] = sg
            g = M3(R)
            if gens and i % 4 != 0:
                for _ in range(rng.randint(1, 5)):
                    g = g @ gens[rng.randrange(len(gens))][1]
                mit_sigma += 1
                mit_wurzel += bool(np.any(g.S))
            ee, k = rng.randrange(2), rng.randrange(3)
            verteilung[(ee, k)] += 1
            phi = heben(g)
            for _ in range(k):
                phi = psi_mat(n + 1) @ phi
            if ee:
                phi = eps_mat(n + 1) @ phi
            ab_g += not multiplikativ(n, g)
            ab_mult += not multiplikativ(n + 1, phi)
            res = rueckgewinnen(n, phi)
            if res is None or not (res[0] == ee and res[1] == k and res[2] == g):
                ab_r += 1
                continue
            neu = heben(res[2])
            for _ in range(res[1]):
                neu = psi_mat(n + 1) @ neu
            if res[0]:
                neu = eps_mat(n + 1) @ neu
            ab_nach += not (neu == phi)
        pr(f"b5_n+1={n + 1}: mit Faktoren aus Sigma_n: {mit_sigma}, davon g mit sqrt3-Anteil: {mit_wurzel}; "
           f"Paare (e,k): {len(verteilung)} von 6")
        probe(f"b5_g_automorphismus_A{n}", anz_proben, ab_g)
        probe(f"b5_phi_multiplikativ_A{n + 1}", anz_proben, ab_mult, " (alle Basispaare)")
        probe(f"b5_e_k_g_zurueck_n+1={n + 1}", anz_proben, ab_r)
        probe(f"b5_eps^e_psi^k_(g+g)=phi_n+1={n + 1}", anz_proben - ab_r, ab_nach)
    # Gegenkontrolle: eine nicht multiplikative Abbildung wird als solche erkannt
    N = 16
    F = M3(np.eye(N, dtype=np.int64)[:, [0, 2, 1] + list(range(3, N))])
    probe("b5_gegenkontrolle_vertauschung_e1_e2_nicht_multiplikativ_A4", 1, int(multiplikativ(4, F)))


def main():
    pr("# k917, Test H642, Saat 642, Eintraege in [-5, 5] (wo nicht anders gesagt), A_n mit Dimension 2^n")
    vorpruefung()
    b1()
    b2()
    b3()
    b4()
    a1()
    a2()
    b5()
    (ORDNER / "k917_vektoren.json").write_text(json.dumps(VEK, separators=(",", ":")) + "\n", encoding="utf-8")
    pr(f"# Laufzeit {time.time() - T0:.0f} s")
    pr(f"PASS = {ZAEHL['PASS']}, FAIL = {ZAEHL['FAIL']}")


if __name__ == "__main__":
    main()
