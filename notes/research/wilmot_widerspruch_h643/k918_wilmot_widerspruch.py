#!/usr/bin/env python3
"""k918 (H643): Wilmots Erzeuger für "Aut(S)" gegen die Sedenionen-Multiplikation prüfen.

Vorab-Notiz: Vorab_H643_Wilmot_Widerspruch.md (Kriterien a, b, c1-c3, d, e).
Exakt: ganze Zahlen und Brüche (sympy), psi in Q(sqrt 3). Keine Gleitkomma-Schwellen.
Aufruf: python k918_wilmot_widerspruch.py [ausgabe.json]
"""
import itertools
import json
import sys
import time

import sympy as sp

T0 = time.time()
PASS = FAIL = 0
WERTE = {}


def check(name, ok, info=""):
    global PASS, FAIL
    if ok:
        PASS += 1
    else:
        FAIL += 1
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {info}")


def wert(name, v):
    WERTE[name] = v
    print(f"WERT {name} = {v}")


# ---------------------------------------------------------------- Wilmots Theta, Gleichung (9)
THETA_TXT = ("+123 +145 -167 +189 -1AB -1CD +1EF +246 +257 +28A +29B -2CE -2DF +347 -356 +38B -39A -3CF +3DE "
             "+48C +49D +4AE +4BF +58D -59C +5AF -5BE +68E -69F -6AC +6BD +78F +79E -7AD -7BC")
N = 15


def hx(ch):
    return int(ch, 16)


def parity(perm):
    """Signum einer Permutation von (0, 1, 2)."""
    inv = sum(1 for x in range(3) for y in range(x + 1, 3) if perm[x] > perm[y])
    return -1 if inv % 2 else 1


TH = {}  # (i,j,k) -> Vorzeichen, total antisymmetrisch, Indizes 1..15
for term in THETA_TXT.split():
    s = 1 if term[0] == "+" else -1
    idx = [hx(c) for c in term[1:]]
    for perm in itertools.permutations(range(3)):
        par = parity(perm)
        TH[tuple(idx[p] for p in perm)] = s * par
check("Theta hat 35 Terme", len(TH) == 35 * 6)
check("Theta: jedes Indexpaar liegt in genau einem Tripel",
      all(sum(1 for k in range(1, 16) if (i, j, k) in TH) == 1 for i in range(1, 16) for j in range(1, 16) if i != j))


def th(i, j, k):
    return TH.get((i, j, k), 0)


# Produkt in W auf Basis 0..15 (0 = Eins): liefert (Vorzeichen, Index)
def mulW(i, j):
    if i == 0:
        return (1, j)
    if j == 0:
        return (1, i)
    if i == j:
        return (-1, 0)
    for k in range(1, 16):
        s = th(i, j, k)
        if s:
            return (s, k)
    raise ValueError


# ---------------------------------------------------------------- unsere Sedenionen A_4 (Verdopplung)
def cd_conj(x):
    return [x[0]] + [-c for c in x[1:]]


def cd_mul(x, y):
    n = len(x)
    if n == 1:
        return [x[0] * y[0]]
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    # (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c))
    p1 = cd_mul(a, c)
    p2 = cd_mul(cd_conj(d), b)
    p3 = cd_mul(d, a)
    p4 = cd_mul(b, cd_conj(c))
    return [u - v for u, v in zip(p1, p2)] + [u + v for u, v in zip(p3, p4)]


def unit(i):
    v = [0] * 16
    v[i] = 1
    return v


MULA = {}
for i in range(16):
    for j in range(16):
        r = cd_mul(unit(i), unit(j))
        nz = [(c, k) for k, c in enumerate(r) if c]
        assert len(nz) == 1
        MULA[(i, j)] = nz[0]

# ---------------------------------------------------------------- Kriterium a: W isomorph A_4
# phi: e_i (W) -> sig[i] * e_{img[i]} (A_4); Erzeuger e1, e2, e4, e8.


def build_iso(g1, g2, g4, g8):
    img = {0: (1, 0), 1: g1, 2: g2, 4: g4, 8: g8}

    def pa(x, y):
        s, k = MULA[(x[1], y[1])]
        return (s * x[0] * y[0], k)

    def need(k, i, j):  # e_k = +- e_i e_j in W
        s, kk = mulW(i, j)
        assert kk == k
        r = pa(img[i], img[j])
        img[k] = (s * r[0], r[1])

    need(3, 1, 2)
    need(5, 1, 4)
    need(6, 2, 4)
    need(7, 3, 4)
    for i in range(1, 8):
        need(8 + i, i, 8)
    if len({v[1] for v in img.values()}) != 16:
        return None
    for i in range(16):
        for j in range(16):
            s, k = mulW(i, j)
            lhs = (s * img[k][0], img[k][1])
            if lhs != pa(img[i], img[j]):
                return None
    return img


iso = build_iso((1, 1), (1, 2), (1, 4), (1, 8))
versuche = 1
if iso is None:
    units = [(s, k) for k in range(1, 16) for s in (1, -1)]
    for g1, g2, g4, g8 in itertools.product(units, repeat=4):
        if len({g1[1], g2[1], g4[1], g8[1]}) < 4:
            continue
        versuche += 1
        iso = build_iso(g1, g2, g4, g8)
        if iso:
            break
check("a: vorzeichenbehaftete Permutation W -> A_4 gefunden, alle 256 Produkte geprüft", iso is not None,
      f"(Versuche: {versuche})")
if iso:
    print("   Abbildung e_i(W) -> Vorzeichen * e_k(A_4):",
          " ".join(f"{i:X}->{'+' if iso[i][0] > 0 else '-'}{iso[i][1]}" for i in range(1, 16)))
    wert("a_iso_natuerlich", int(versuche == 1))

# ---------------------------------------------------------------- so(15) und Wirkung auf Theta
PAIRS = [(i, j) for i in range(1, 16) for j in range(i + 1, 16)]  # 105
PIDX = {p: n for n, p in enumerate(PAIRS)}
TRIP = [(i, j, k) for i in range(1, 16) for j in range(i + 1, 16) for k in range(j + 1, 16)]  # 455


def R(i, j):
    """Erzeuger der Drehung in der Ebene (i,j): e_i -> e_j, e_j -> -e_i. Als Dict {(zeile,spalte): wert}."""
    return {(j, i): 1, (i, j): -1}


def xvec(X):
    """Koordinaten einer antisymmetrischen Matrix (Dict) in der Basis R(i,j), i<j."""
    v = [0] * 105
    for (r, c), val in X.items():
        if r > c:
            v[PIDX[(c, r)]] += val
    return v


def act(X):
    """X.Theta als Vektor über den 455 Tripeln i<j<k, mit X e_c = sum_r X[r,c] e_r:
    (X.Theta)(i,j,k) = Theta(X e_i, e_j, e_k) + Theta(e_i, X e_j, e_k) + Theta(e_i, e_j, X e_k)."""
    cols = {}
    for (r, c), val in X.items():
        cols.setdefault(c, []).append((r, val))
    out = []
    for (i, j, k) in TRIP:
        tot = 0
        for r, val in cols.get(i, ()):
            tot += val * th(r, j, k)
        for r, val in cols.get(j, ()):
            tot += val * th(i, r, k)
        for r, val in cols.get(k, ()):
            tot += val * th(i, j, r)
        out.append(tot)
    return out


# lineare Abbildung so(15) -> Lambda^3: Matrix 455 x 105
M = sp.zeros(455, 105)
for n, (i, j) in enumerate(PAIRS):
    col = act(R(i, j))
    for m, v in enumerate(col):
        if v:
            M[m, n] = v
rk = M.rank()
der_dim = 105 - rk
wert("b_dim_Der", der_dim)
check("b: dim {X in so(15): X.Theta = 0} = 14", der_dim == 14)
DER = M.nullspace()  # Basis von Der(W) in den Koordinaten R(i,j)
DERM = sp.Matrix.hstack(*DER)

# ---------------------------------------------------------------- Wilmots Tabellen (Anhang), wie gedruckt (Variante 1)
T7 = """23 -45 AB -CD|-13 -46 -9B -CE|12 -47 9A -CF|-15 26 -9D AE|14 27 9C AF|-17 24 -9F AC|-16 -25 -9E -AD|
45 67 CD EF|46 -57 CE -DF|47 56 CF DE|-26 37 -AE BF|27 36 AF BE|17 35 9F BD|25 -34 AD -BC"""
T12 = T7 + """|23 67 AB EF|-13 -57 -9B -DF|12 56 9A DE|-15 37 -9D BF|24 35 AC BD|-16 -34 -9E -BC|-14 36 -9C BE"""
T13 = """12 47 -8B -DE|14 -27 8D -BE|17 24 8E BD|12 -56 -8B CF|-15 -26 8C BF|16 -25 -8F BC|13 -46 8A -DF|
14 36 8D AF|16 -34 -8F AD|13 -57 8A -CE|-15 -37 8C AE|17 -35 8E -AC|23 45 -89 -EF|24 -35 8E -9F|
25 34 -8F -9E|23 -67 -89 CD|-26 -37 -8C -9D|27 -36 8D -9C|45 -67 -89 AB|46 57 -8A -9B|47 -56 -8B 9A"""


def parse(tab):
    rows = []
    for row in tab.replace("\n", "").split("|"):
        terms = []
        for t in row.split():
            s = -1 if t[0] == "-" else 1
            t = t.lstrip("+-")
            terms.append((s, hx(t[0]), hx(t[1])))
        rows.append(terms)
    return rows


R7, R12, R13 = parse(T7), parse(T12), parse(T13)
check("Tabellen: 14 / 21 / 21 Zeilen", (len(R7), len(R12), len(R13)) == (14, 21, 21))
check("Tabellen: jede Zeile hat vier disjunkte Indexpaare",
      all(len(r) == 4 and len({x for t in r for x in t[1:]}) == 8 for r in R12 + R13))
check("Tabelle 12, Zeilen 1-14 = Tabelle 7", R12[:14] == R7)


def variant(row, v):
    """Variante 1: wie gedruckt; 2: (+,+,-,-) auf die vier Summanden."""
    f = {1: (1, 1, 1, 1), 2: (1, 1, -1, -1)}[v]
    return [(s * f[n], i, j) for n, (s, i, j) in enumerate(row)]


def xmat(row):
    X = {}
    for s, i, j in row:
        for key, val in R(i, j).items():
            X[key] = X.get(key, 0) + s * val
    return X


def is_der(row):
    return not any(act(xmat(row)))


NAMES12 = "ABCDEFGHIJKLMNOPQRSTU"
NAMES13 = "abcdefghijklmnopqrstu"
K84 = {}
for v in (1, 2):
    for n, row in enumerate(R12):
        K84[f"{NAMES12[n]}({v})"] = variant(row, v)
    for n, row in enumerate(R13):
        K84[f"{NAMES13[n]}({v})"] = variant(row, v)

der_names = [nm for nm, row in K84.items() if is_der(row)]
wert("c1_anzahl_derivationen_in_K84", len(der_names))
print("   Derivationen in K84:", " ".join(der_names))
check("c1: genau die 21 Elemente der Tabelle 12 in Variante 1 erfüllen X.Theta = 0",
      sorted(der_names) == sorted(f"{c}(1)" for c in NAMES12))


def span_dim(rows):
    return sp.Matrix([xvec(xmat(r)) for r in rows]).rank()


def cap_der(rows):
    S = sp.Matrix([xvec(xmat(r)) for r in rows]).T
    return S.rank() + 14 - sp.Matrix.hstack(S, DERM).rank()


d12 = span_dim([K84[f"{c}(1)"] for c in NAMES12])
wert("c1_dim_span_T12_var1", d12)
check("c1: die 21 Elemente spannen g2 (Dimension 14) auf", d12 == 14)
dK = span_dim(list(K84.values()))
capK = cap_der(list(K84.values()))
wert("c2_dim_span_K84", dK)
wert("c2_dim_K84_cap_Der", capK)
check("c2: dim(span(K84) ∩ Der) = 14", capK == 14)

# Wilmots Basis B49 unter Annahme N (Namen in Tabellenreihenfolge)
U1 = [f"{c}(1)" for c in "ABCDEFGHIJKLMN"]
W35 = ([f"{c}(2)" for c in "ABCDHKM"] + [f"{c}(1)" for c in "abcdefgjmopqrstu"]
       + [f"{c}(2)" for c in "abcefghiklmn"])
check("Phi^W hat 35 Namen", len(W35) == 35 and len(set(W35)) == 35)
B49 = U1 + W35
dB = span_dim([K84[n] for n in B49])
capB = cap_der([K84[n] for n in B49])
nW = sum(1 for n in W35 if is_der(K84[n]))
wert("c3_dim_span_B49", dB)
wert("c3_derivationen_in_PhiW", nW)
wert("c3_dim_B49_cap_Der", capB)
check("c3: dim span(B49) = 49", dB == 49)
check("c3: kein Element von Phi^W ist Derivation", nW == 0)
check("c3: dim(span(B49) ∩ Der) = 14", capB == 14)

# ---------------------------------------------------------------- Kriterium d: Browns psi mit reellem sqrt(3)
s3 = sp.sqrt(3)


def psi_matrix(sign):
    G = sp.eye(16)
    for i in range(1, 8):
        sg, f = mulW(i, 8)  # f_i = e_i e_8 = sg * e_f
        c, s = sp.Rational(-1, 2), sign * s3 / 2
        # Ebene (e_i, F) mit F = sg*e_f: e_i -> c e_i + s F, F -> -s e_i + c F
        G[i, i] = c
        G[f, i] = s * sg
        G[i, f] = -s * sg
        G[f, f] = c
    return G


def pull_theta(G):
    """Theta'(i,j,k) = Theta(G e_i, G e_j, G e_k) für i<j<k."""
    cols = {i: [(r, G[r, i]) for r in range(1, 16) if G[r, i] != 0] for i in range(1, 16)}
    out = {}
    for (i, j, k) in TRIP:
        tot = 0
        for a, va in cols[i]:
            for b, vb in cols[j]:
                for c, vc in cols[k]:
                    t = th(a, b, c)
                    if t:
                        tot += t * va * vb * vc
        tot = sp.nsimplify(sp.expand(tot)) if tot != 0 else 0
        if tot != 0:
            out[(i, j, k)] = tot
    return out


TH0 = {t: th(*t) for t in TRIP if th(*t)}
for sign, nm in ((1, "psi_plus"), (-1, "psi_minus")):
    ok = pull_theta(psi_matrix(sign)) == TH0
    wert(f"d_{nm}_erhaelt_Theta", int(ok))
    check(f"d: {nm} (Drehung um {'+' if sign > 0 else '-'}120° in den Ebenen (e_i, e_i e_8), reelles sqrt 3) lässt Theta fest", ok)

# ---------------------------------------------------------------- Kriterium e: die Vierfach-90°-Drehungen


def rot90(row, direction):
    """g = exp(direction * (pi/2) * X) als 16x16-Matrix (vorzeichenbehaftete Permutation)."""
    G = sp.eye(16)
    for s, i, j in row:
        d = s * direction  # e_i -> d e_j, e_j -> -d e_i
        G[i, i] = 0
        G[j, j] = 0
        G[j, i] = d
        G[i, j] = -d
    return G


def classify(G):
    t = pull_theta(G)
    if t == TH0:
        return "e1"
    if set(t) == set(TH0):
        return "e2"
    return "e3"


klass = {}
for nm, row in K84.items():
    klass[nm] = (classify(rot90(row, 1)), classify(rot90(row, -1)))
for grp, names in (("Tabelle12_var1", [f"{c}(1)" for c in NAMES12]), ("Tabelle12_var2", [f"{c}(2)" for c in NAMES12]),
                   ("Tabelle13_var1", [f"{c}(1)" for c in NAMES13]), ("Tabelle13_var2", [f"{c}(2)" for c in NAMES13]),
                   ("PhiU1", U1), ("PhiW", W35)):
    cnt = {}
    for n in names:
        cnt[klass[n]] = cnt.get(klass[n], 0) + 1
    for k3 in ("e1", "e2", "e3"):
        wert(f"e_{grp}_{k3}_beide_Richtungen", cnt.get((k3, k3), 0))
    gem = sum(v for k2, v in cnt.items() if k2[0] != k2[1])
    wert(f"e_{grp}_gemischt", gem)
print("   Einzelklassen (Drehung +90°, -90°):")
for nm in K84:
    print(f"     {nm}: {klass[nm][0]} {klass[nm][1]}  Derivation: {'ja' if nm in der_names else 'nein'}")
e_ok = all(klass[n][0] != "e1" or klass[n][1] != "e1" for n in W35)
check("e: für jedes Element von Phi^W ändert mindestens eine Drehrichtung die Tafel (e2 oder e3)", e_ok)
nW_e1 = sum(1 for n in W35 if "e1" in klass[n])
wert("e_PhiW_mit_einer_Richtung_e1", nW_e1)
# Fälle e1: g ist Automorphismus; Form prüfen (e8 -> +-e8, span(e1..e7) -> sich)
e1_names = [n for n in K84 if klass[n] == ("e1", "e1")]
form_ok = True
for n in e1_names:
    G = rot90(K84[n], 1)
    if abs(G[8, 8]) != 1 or any(G[r, c] != 0 for c in range(1, 8) for r in range(8, 16)):
        form_ok = False
wert("e_anzahl_e1_in_K84", len(e1_names))
check("e: alle Fälle e1 haben die Form (h ⊕ h) oder ε(h ⊕ h) (e8 fest bis auf Vorzeichen, e1..e7 in sich)", form_ok)

# ---------------------------------------------------------------- Zusatz (nicht in der Vorab-Notiz): Lie-Abschluss


def to_matrix(v):
    X = sp.zeros(15, 15)
    for n, (i, j) in enumerate(PAIRS):
        if v[n]:
            X[j - 1, i - 1] += v[n]
            X[i - 1, j - 1] -= v[n]
    return X


def from_matrix(X):
    return [X[j - 1, i - 1] for (i, j) in PAIRS]


def lie_closure(rows, cap=105):
    basis = sp.Matrix([xvec(xmat(r)) for r in rows])
    vecs = [list(basis.row(i)) for i in range(basis.rows)]
    # auf unabhängige reduzieren
    def indep(vs):
        Mx = sp.Matrix(vs)
        _, piv = Mx.T.rref()
        return [vs[p] for p in piv]
    vecs = indep(vecs)
    while True:
        mats = [to_matrix(v) for v in vecs]
        new = list(vecs)
        for a in range(len(mats)):
            for b in range(a + 1, len(mats)):
                C = mats[a] * mats[b] - mats[b] * mats[a]
                if any(C):
                    new.append(from_matrix(C))
        new = indep(new)
        if len(new) == len(vecs) or len(new) >= cap:
            return len(new)
        vecs = new


lcB = lie_closure([K84[n] for n in B49])
wert("zusatz_dim_Lie_Abschluss_B49", lcB)
lcU = lie_closure([K84[n] for n in U1])
wert("zusatz_dim_Lie_Abschluss_PhiU1", lcU)

print(f"\nPASS = {PASS}, FAIL = {FAIL}, Laufzeit {time.time() - T0:.1f} s")
if len(sys.argv) > 1:
    with open(sys.argv[1], "w", encoding="utf-8") as fh:
        json.dump(WERTE, fh, indent=1, sort_keys=True)
