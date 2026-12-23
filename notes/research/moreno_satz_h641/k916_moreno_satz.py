"""k916, Hauptrechnung zu Test H641 (Morenos Satz ueber alternative Elemente, Cayley-Dickson-Turm).

Aufruf: python3 k916_moreno_satz.py          (schreibt k916_out.txt und k916_vektoren.json neben das Skript)

Verdopplung: (a,b)(c,d) = (a c - conj(d) b, d a + b conj(c)), conj(a,b) = (conj a, -b).
Die Basisprodukte e_i e_j werden mit der rekursiven Multiplikation auf Python-Ganzzahlen erzeugt; damit
wird eine Strukturtafel gebaut, mit der die exakten Teile in int64 rechnen (keine Gleitkommazahlen).
Die Tafel wird gegen die rekursive Multiplikation auf Zufallsvektoren geprueft, die Groesse der Zwischenwerte
gegen die int64-Grenze. Gleitkomma nur in Teil A2.
"""
import os

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")

import collections
import json
import pathlib
import random
import time
from functools import lru_cache

import numpy as np
from scipy.optimize import minimize

ORDNER = pathlib.Path(__file__).resolve().parent
AUSGABE = open(ORDNER / "k916_out.txt", "w", encoding="utf-8")
T0 = time.time()
ZAEHL = {"PASS": 0, "FAIL": 0}
N_PROBEN = 200
rng = random.Random(641)


def pr(s=""):
    print(s, flush=True)
    AUSGABE.write(s + "\n")
    AUSGABE.flush()


def probe(name, stichproben, abweichungen, zusatz=""):
    ok = abweichungen == 0 and stichproben >= 1
    ZAEHL["PASS" if ok else "FAIL"] += 1
    pr(f"{name}: Stichproben = {stichproben}, Abweichungen = {abweichungen}, {'PASS' if ok else 'FAIL'}{zusatz}")


def wert(name, v):
    pr(f"{name} = {v}")


# ------------------------------------------------------------------ rekursive Multiplikation (Python-Ganzzahlen)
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
def tafel(k):
    """T[i, j, m] = Koeffizient von e_m in e_i e_j in A_k."""
    N = 1 << k
    T = np.zeros((N, N, N), dtype=np.int64)
    basis = [[int(i == j) for j in range(N)] for i in range(N)]
    for i in range(N):
        for j in range(N):
            T[i, j] = mal_rek(basis[i], basis[j])
    return T


GRENZE = [0]


def stufe(x):
    return len(x).bit_length() - 1


def L(x):
    """Matrix von y -> x y."""
    return np.tensordot(x, tafel(stufe(x)), axes=(0, 0)).T


def R(x):
    """Matrix von y -> y x."""
    return np.tensordot(tafel(stufe(x)), x, axes=(1, 0)).T


def mal(x, y):
    r = L(x) @ y
    GRENZE[0] = max(GRENZE[0], int(np.abs(r).max()))
    return r


def cj(x):
    r = -x
    r[0] = x[0]
    return r


def sp(x, y):
    return int(x @ y)


def assoz(x, y, z):
    return mal(mal(x, y), z) - mal(x, mal(y, z))


def zv(N):
    return np.array([rng.randint(-5, 5) for _ in range(N)], dtype=np.int64)


def rein(N):
    v = zv(N)
    v[0] = 0
    return v


def in_D(N):
    v = zv(N)
    v[0] = 0
    v[N // 2] = 0
    return v


def e(N, i):
    v = np.zeros(N, dtype=np.int64)
    v[i] = 1
    return v


def gramdet(a, b):
    return sp(a, a) * sp(b, b) - sp(a, b) ** 2


VEK = {"b2": {}, "b4": {}, "b5": {}, "A1": [], "A2": {}}

pr("# k916, Test H641, Saat 641, Eintraege in [-5, 5], Stufenbezeichnung A_k mit Dimension 2^k")

# ------------------------------------------------------------------ Vorpruefung: Tafel gegen Rekursion
pr("# --- 0. Tafel gegen rekursive Multiplikation")
for k in range(1, 7):
    ab = 0
    for _ in range(20):
        x, y = zv(1 << k), zv(1 << k)
        ab += mal(x, y).tolist() != mal_rek(x.tolist(), y.tolist())
    probe(f"v0_tafel_k{k}", 20, ab)

# ------------------------------------------------------------------ b1
pr("# --- b1: G1 und G2")
for k in range(1, 7):
    g1 = g2 = lin = 0
    for _ in range(N_PROBEN):
        x, y, z = zv(1 << k), zv(1 << k), zv(1 << k)
        links = sp(mal(x, y), z)
        g1 += not (links == sp(y, mal(cj(x), z)) == sp(x, mal(z, cj(y))))
        g2 += bool(np.any(mal(mal(x, y), x) - mal(x, mal(y, x))))
        lin += bool(np.any(assoz(x, y, z) + assoz(z, y, x)))
    probe(f"b1_G1_adjunktion_k{k}", N_PROBEN, g1)
    probe(f"b1_G2_flexibel_k{k}", N_PROBEN, g2)
    probe(f"b1_G2_linearisiert_k{k}", N_PROBEN, lin)

# ------------------------------------------------------------------ b2
pr("# --- b2: G3")
for n in range(3, 7):
    N = 1 << n
    ab = 0
    proben = [zv(N) for _ in range(N_PROBEN)]
    for i, a in enumerate(proben):
        s = sum(sp(v, v) for v in (mal(a, e(N, k)) for k in range(N)))
        ab += s != N * sp(a, a)
        if i < 3:
            wert(f"b2_G3_summe_n{n}_v{i}", s)
    VEK["b2"][str(n)] = [a.tolist() for a in proben[:3]]
    probe(f"b2_G3_spur_n{n}", N_PROBEN, ab)
    ab = 0
    for k in range(N):
        M = R(e(N, k))
        ab += not (np.array_equal(np.abs(M).sum(axis=0), np.ones(N, dtype=np.int64))
                   and np.array_equal(np.abs(M).sum(axis=1), np.ones(N, dtype=np.int64))
                   and set(np.unique(M).tolist()) <= {-1, 0, 1})
    probe(f"b2_Rek_permutiert_Basis_n{n}", N, ab, " (vollstaendig)")

# ------------------------------------------------------------------ b3
pr("# --- b3: Regeln U und Assoziator-Formeln")
for n in range(3, 7):
    N = 1 << n
    u = e(N, N // 2)
    namen = ["U1_(zu)w=-(zw)u", "U2_w(uz)=-u(wz)", "U3_z(wu)=u(zw)", "U4_(zu)u=-z", "U5_u(uz)=-z",
             "U6_Kommutator_aussen", "U6_Kommutator_span", "F0_atilde", "F1_(a,x,atilde)=-2u(a(ax))",
             "F2_(a,x,u)=-2u(ax)", "F3_(a,u,b)=u(ab)-(ab)u", "F4_a(au)=-|a|^2u"]
    ab = dict.fromkeys(namen, 0)
    x_null = 0
    for _ in range(N_PROBEN):
        z, w = zv(N), in_D(N)
        zD = in_D(N)
        ab[namen[0]] += bool(np.any(mal(mal(z, u), w) + mal(mal(z, w), u)))
        ab[namen[1]] += bool(np.any(mal(w, mal(u, z)) + mal(u, mal(w, z))))
        ab[namen[2]] += bool(np.any(mal(zD, mal(w, u)) - mal(u, mal(zD, w))))
        ab[namen[3]] += bool(np.any(mal(mal(z, u), u) + z))
        ab[namen[4]] += bool(np.any(mal(u, mal(u, z)) + z))
        aussen = z.copy()
        aussen[0] = 0
        aussen[N // 2] = 0
        if not np.any(aussen):
            aussen[1] = 1
            z = z + e(N, 1)
        komm = mal(z, u) - mal(u, z)
        # [z,u] = 2 (Anteil ausserhalb span{1,u}) u, und ungleich 0
        ab[namen[5]] += not (np.any(komm) and np.array_equal(komm, 2 * mal(aussen, u)))
        s = rng.randint(-5, 5) * e(N, 0) + rng.randint(-5, 5) * u
        ab[namen[6]] += bool(np.any(mal(s, u) - mal(u, s)))

        a, y, b = in_D(N), in_D(N), in_D(N)
        at = mal(a, u)
        na = sp(a, a)
        ab[namen[7]] += not (sp(at, at) == na and sp(a, at) == 0 and at[0] == 0 and at[N // 2] == 0)
        x = na * y - sp(y, a) * a - sp(y, at) * at
        x_null += not np.any(x)
        assert sp(x, a) == 0 and sp(x, at) == 0 and x[0] == 0 and x[N // 2] == 0
        ab[namen[8]] += bool(np.any(assoz(a, x, at) + 2 * mal(u, mal(a, mal(a, x)))))
        ab[namen[9]] += bool(np.any(assoz(a, x, u) + 2 * mal(u, mal(a, x))))
        ab[namen[10]] += bool(np.any(assoz(a, u, b) - (mal(u, mal(a, b)) - mal(mal(a, b), u))))
        ab[namen[11]] += bool(np.any(mal(a, mal(a, u)) + na * u))
    for name in namen:
        zusatz = f" (davon x = 0: {x_null})" if name.startswith(("F1", "F2")) else ""
        probe(f"b3_{name}_n{n}", N_PROBEN, ab[name], zusatz)

# ------------------------------------------------------------------ b4
pr("# --- b4: Formel fuer X = (a, b) in A_(n+1)")
b4_abw = 0
for n in range(3, 6):
    N = 1 << n
    ab1 = ab2 = 0
    for i in range(N_PROBEN):
        a, b, c, d = rein(N), rein(N), zv(N), zv(N)
        X, cd = np.concatenate([a, b]), np.concatenate([c, d])

        def A(v):
            return mal(a, mal(a, v)) + mal(b, mal(b, v))

        def S(v):
            return mal(mal(a, v), b) - mal(a, mal(v, b))

        links = mal(X, mal(X, cd))
        rechts = np.concatenate([A(c) + S(cj(d)), A(d) - S(cj(c))])
        ab1 += not np.array_equal(links, rechts)
        ab2 += not np.array_equal(mal(mal(X, X), cd), -(sp(a, a) + sp(b, b)) * cd)
        if i < 3:
            wert(f"b4_normquadrat_X(X(c,d))_n{n}_v{i}", sp(links, links))
            VEK["b4"].setdefault(str(n), []).append([v.tolist() for v in (a, b, c, d)])
    b4_abw += ab1 + ab2
    probe(f"b4_X(X(c,d))_n{n}", N_PROBEN, ab1)
    probe(f"b4_(XX)(c,d)_n{n}", N_PROBEN, ab2)
wert("b4_abweichungen_summe", b4_abw)


# ------------------------------------------------------------------ b5
def alternator(x):
    """Matrix y -> (xx)y - x(xy); Spalte k gehoert zu y = e_k."""
    Lx = L(x)
    M = L(Lx @ x) - Lx @ Lx
    GRENZE[0] = max(GRENZE[0], int(np.abs(M).max()))
    return M


def ist_alternativ(x):
    return not np.any(alternator(x))


def nz(lo=-5, hi=5):
    while True:
        r = rng.randint(lo, hi)
        if r:
            return r


def alt_element(n):
    """Reines Element von A_n nach der Bauvorschrift der Aufgabe (n = 3, 4, 5)."""
    if n == 3:
        return rein(8)
    c = rein(8) if n == 4 else alt_element(4)
    while True:
        r, s = rng.randint(-5, 5), rng.randint(-5, 5)
        if r or s:
            return np.concatenate([r * c, s * c])


def nicht_null(f):
    while True:
        v = f()
        if np.any(v):
            return v


def paar_bericht(fall, n, i, a, b, M):
    q = int((M * M).sum())
    wert(f"b5_{fall}_n{n}_p{i}", q)
    VEK["b5"].setdefault(f"{fall}_n{n}", []).append(
        {"a": a.tolist(), "b": b.tolist(), "erwartet_null": fall == "i", "q": q})


pr("# --- b5: Satz A direkt, X = (a, b) in A_(n+1), y ueber alle Basiselemente; q = Summe |(XX)y - X(Xy)|^2")
for n in range(3, 6):
    N = 1 << n
    null = np.zeros(N, dtype=np.int64)
    # (i) a alternativ, b = lambda a (auch lambda = 0; auch a = 0 mit b alternativ)
    vor = ab = 0
    anz = collections.Counter()
    for i in range(N_PROBEN):
        a = nicht_null(lambda: alt_element(n))
        vor += not ist_alternativ(a)
        art = i % 5
        if art in (0, 1, 2):
            a_, b_ = a, nz() * a
            anz["lambda_ungleich_0"] += 1
        elif art == 3:
            a_, b_ = a, 0 * a
            anz["lambda_0"] += 1
        else:
            a_, b_ = null, a
            anz["a_0"] += 1
        M = alternator(np.concatenate([a_, b_]))
        ab += bool(np.any(M))
        if i < 3:
            paar_bericht("i", n, i, a_, b_, M)
    probe(f"b5_vorpruefung_erzeugte_a_alternativ_n{n}", N_PROBEN, vor)
    probe(f"b5_i_alternator_null_n{n}", N_PROBEN, ab, f" (Faelle {dict(anz)})")
    # (ii) a, b rein und linear unabhaengig
    for fall, erz in (("ii", lambda: rein(N)), ("ii_beide_alternativ", lambda: alt_element(n))):
        ab = vor = 0
        for i in range(N_PROBEN):
            while True:
                a, b = erz(), erz()
                if gramdet(a, b) != 0:
                    break
            if fall != "ii":
                vor += not (ist_alternativ(a) and ist_alternativ(b))
            M = alternator(np.concatenate([a, b]))
            ab += not np.any(M)
            if i < 3 and fall == "ii":
                paar_bericht("ii", n, i, a, b, M)
        if fall != "ii":
            probe(f"b5_vorpruefung_{fall}_n{n}", N_PROBEN, vor)
        probe(f"b5_{fall}_alternator_ungleich_0_n{n}", N_PROBEN, ab)
    # (iii) a nicht alternativ, b = lambda a oder 0
    if n >= 4:
        ab = 0
        verworfen = 0
        anz = collections.Counter()
        for i in range(N_PROBEN):
            while True:
                a = rein(N)
                if not ist_alternativ(a):
                    break
                verworfen += 1
            if i % 3 == 2:
                b = 0 * a
                anz["b_0"] += 1
            else:
                b = nz() * a
                anz["lambda_ungleich_0"] += 1
            M = alternator(np.concatenate([a, b]))
            ab += not np.any(M)
            if i < 3:
                paar_bericht("iii", n, i, a, b, M)
        probe(f"b5_iii_alternator_ungleich_0_n{n}", N_PROBEN, ab,
              f" (Faelle {dict(anz)}, als alternativ verworfene a: {verworfen})")


# ------------------------------------------------------------------ c/A1
def s_matrix(a, b):
    """Matrix v -> (a v) b - a (v b); Spalte k = (a, e_k, b)."""
    La, Rb = L(a), R(b)
    return Rb @ La - La @ Rb


pr("# --- c/A1: n = 3")
ab = 0
for i in range(N_PROBEN):
    a, b = rein(8), rein(8)
    M = s_matrix(a, b)
    if i == 0:
        assert all(np.array_equal(M[:, k], assoz(a, e(8, k), b)) for k in range(8))
    q = int((M * M).sum())
    ab += q != 16 * gramdet(a, b)
    if i < 5:
        wert(f"A1_summe_p{i}", q)
        VEK["A1"].append({"a": a.tolist(), "b": b.tolist(), "q": q})
probe("c_A1_summe=16*gramdet", N_PROBEN, ab)
wert("exakt_groesster_betrag_zwischenwert", GRENZE[0])
probe("exakt_int64_weit_unter_grenze", 1, int(GRENZE[0] > 2 ** 40))

# ------------------------------------------------------------------ c/A2
pr("# --- c/A2: rho = Summe |(a,e_k,b)|^2 / (|a|^2|b|^2 - <a,b>^2), n = 4, 5 (Gleitkomma)")
STARTS = 200


def gitter(n):
    N = 1 << n
    T = tafel(n).astype(float)
    Ls = [T[i].T for i in range(N)]
    Rs = [T[:, j].T for j in range(N)]
    B = np.zeros((N - 1, N - 1, N * N))
    for i in range(1, N):
        for j in range(1, N):
            B[i - 1, j - 1] = (Rs[j] @ Ls[i] - Ls[i] @ Rs[j]).ravel()
    return B


def rho_grad(z, B, vz):
    m = B.shape[0]
    a, b = z[:m], z[m:]
    aB = np.tensordot(a, B, axes=(0, 0))
    Bb = np.tensordot(B, b, axes=(1, 0))
    M = b @ aB
    aa, bb, abp = a @ a, b @ b, a @ b
    G = aa * bb - abp * abp
    f = (M @ M) / G
    ga = (2 * (Bb @ M) - f * (2 * bb * a - 2 * abp * b)) / G
    gb = (2 * (aB @ M) - f * (2 * aa * b - 2 * abp * a)) / G
    return vz * f, vz * np.concatenate([ga, gb])


def orthonormal(a, b):
    a = a / np.linalg.norm(a)
    b = b - (a @ b) * a
    return a, b / np.linalg.norm(b)


gen = np.random.default_rng(641)
for n in (4, 5):
    N = 1 << n
    B = gitter(n)
    # Kontrolle der Gleitkomma-Fassung gegen die exakte
    ab = 0
    for _ in range(N_PROBEN):
        a, b = rein(N), rein(N)
        M = s_matrix(a, b)
        exakt = int((M * M).sum()) / gramdet(a, b)
        num = rho_grad(np.concatenate([a[1:], b[1:]]).astype(float), B, 1)[0]
        ab += abs(num - exakt) > 1e-9 * max(1.0, exakt)
    probe(f"c_A2_kontrolle_gleitkomma_gegen_exakt_n{n}", N_PROBEN, ab)
    for name, vz in (("min", 1), ("max", -1)):
        ergebnisse = []
        for s in range(STARTS):
            a, b = orthonormal(gen.standard_normal(N - 1), gen.standard_normal(N - 1))
            z = np.concatenate([a, b])
            for _ in range(3):  # Neustarts, dazwischen orthonormalisieren
                res = minimize(rho_grad, z, args=(B, vz), jac=True, method="BFGS",
                               options={"gtol": 1e-10, "maxiter": 2000})
                a, b = orthonormal(res.x[:N - 1], res.x[N - 1:])
                z = np.concatenate([a, b])
            f, g = rho_grad(z, B, 1)
            ergebnisse.append((vz * f, s, z, float(np.linalg.norm(g))))
        best = min(ergebnisse, key=lambda t: t[0])
        rho = vz * best[0]
        treffer = sum(abs(t[0] - best[0]) < 1e-6 for t in ergebnisse)
        a, b = best[2][:N - 1], best[2][N - 1:]
        av = [0.0] + [round(float(x), 12) for x in a]
        bv = [0.0] + [round(float(x), 12) for x in b]
        wert(f"A2_{name}_n{n}", f"{rho:.10f}")
        wert(f"A2_{name}_n{n}_treffer_auf_1e-6_von_{STARTS}", treffer)
        pr(f"A2_{name}_n{n}_gradientennorm_beste_stelle = {best[3]:.2e}")
        pr(f"A2_{name}_n{n}_werte_aller_starts (auf 4 Stellen: Anzahl) = "
           f"{dict(sorted(collections.Counter(round(float(vz * t[0]), 4) for t in ergebnisse).items()))}")
        pr(f"A2_{name}_n{n}_a = [{', '.join(f'{x:.12f}' for x in av)}]")
        pr(f"A2_{name}_n{n}_b = [{', '.join(f'{x:.12f}' for x in bv)}]")
        VEK["A2"][f"{name}_n{n}"] = {"a": av, "b": bv, "rho": rho}
    vert = collections.Counter()
    for i in range(1, N):
        for j in range(i + 1, N):
            M = s_matrix(e(N, i), e(N, j))
            vert[int((M * M).sum())] += 1
    pr(f"A2_basispaare_n{n} (rho: Anzahl) = {dict(sorted(vert.items()))}")
    mn = VEK["A2"][f"min_n{n}"]["rho"]
    probe(f"c_A2_minimum_ueber_1e-3_n{n}", STARTS, int(not mn > 1e-3), f" (Minimum {mn:.10f})")
    wert(f"A2_gegenbeispiel_unter_1e-8_n{n}", int(mn < 1e-8))

(ORDNER / "k916_vektoren.json").write_text(json.dumps(VEK, separators=(",", ":")) + "\n", encoding="utf-8")
pr(f"# Laufzeit {time.time() - T0:.0f} s")
pr(f"PASS = {ZAEHL['PASS']}, FAIL = {ZAEHL['FAIL']}")
