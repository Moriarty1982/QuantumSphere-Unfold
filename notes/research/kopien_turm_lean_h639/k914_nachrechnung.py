"""k914 (Test H639, Kriterium d): eigene Nachrechnung der Lean-Definitionen aus
formal/QSFormal/Kopienturm.lean und Kopienturm/Grund.lean, exakt ueber Q(sqrt3), nur Standardbibliothek.
Aufruf: python3 k914_nachrechnung.py   (schreibt k914_out.txt in den Skriptordner)
Vektoren der Stufe n sind Listen der Laenge 2^n in der Reihenfolge von `toList` (zweite Haelfte: Index 2^(n-1)+c)."""
import csv, itertools, math, random, sys, time
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = open(HERE / "k914_out.txt", "w", encoding="utf-8")
T0 = time.time()
PASS = FAIL = 0

def pr(s):
    print(s, flush=True); OUT.write(s + "\n"); OUT.flush()
def kv(name, value): pr(f"{name} = {value}")
def check(name, value, expected):
    """Gibt `name = value` aus und zaehlt PASS/FAIL gegen den erwarteten Wert."""
    global PASS, FAIL
    kv(name, value)
    if value == expected: PASS += 1
    else: FAIL += 1; pr(f"# FAIL {name}: erwartet {expected}")

# ------------------------------------------------------------- Q(sqrt3): a + b sqrt3, a, b ganz oder Fraction
class Q:
    __slots__ = ("a", "b")
    def __init__(s, a=0, b=0): s.a, s.b = a, b
    def __add__(s, o): return Q(s.a + o.a, s.b + o.b)
    def __sub__(s, o): return Q(s.a - o.a, s.b - o.b)
    def __neg__(s): return Q(-s.a, -s.b)
    def __mul__(s, o):
        a, b, c, d = s.a, s.b, o.a, o.b
        if not b and not d: return Q(a * c, 0)
        return Q(a * c + 3 * b * d, a * d + b * c)
    def __eq__(s, o): return s.a == o.a and s.b == o.b
    def __hash__(s): return hash((s.a, s.b))
    def __bool__(s): return bool(s.a) or bool(s.b)

ZERO, ONE = Q(0), Q(1)
def vadd(x, y): return [p + q for p, q in zip(x, y)]
def vsub(x, y): return [p - q for p, q in zip(x, y)]
def vneg(x): return [-p for p in x]
def vsmul(c, x): return [c * p for p in x]
def dot(x, y): return sum((p * q for p, q in zip(x, y)), ZERO)
def basis(n, i): return [ONE if c == i else ZERO for c in range(2 ** n)]

# ------------------------------------------------------------- die Definitionen
def conj(x):
    if len(x) == 1: return x
    h = len(x) // 2
    return conj(x[:h]) + vneg(x[h:])

def mul(x, y):
    """(a,b)(c,d) = (a c - conj(d) b, d a + b conj(c))"""
    if len(x) == 1: return [x[0] * y[0]]
    h = len(x) // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return vsub(mul(a, c), mul(conj(d), b)) + vadd(mul(d, a), mul(b, conj(c)))

def tensor(x, u):
    """x (Oktonion) tensor u: Block a ist u_a * x."""
    return [ua * xc for ua in u for xc in x]

def dirMul(x, y):
    if len(x) == 1: return [x[0] * y[0]]
    h = len(x) // 2
    x1, x2, y1, y2 = x[:h], x[h:], y[:h], y[h:]
    return (vsub(dirMul(x1, y1), dirMul(y2, x2))
            + vsub(vneg(dirMul(y2, x1)), dirMul(x2, y1)))

def kern(x, y):
    if len(x) == 1: return [x[0] * y[0]]
    h = len(x) // 2
    x1, x2, y1, y2 = x[:h], x[h:], y[:h], y[h:]
    return vadd(kern(x1, y1), kern(y2, x2)) + vsub(kern(y2, x1), kern(x2, y1))

# komplexe Zahlen als Paare (re, im)
def cadd(z, w): return (z[0] + w[0], z[1] + w[1])
def csub(z, w): return (z[0] - w[0], z[1] - w[1])
def cmul(z, w): return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])
def cquer(z): return (z[0], -z[1])
def malI(z): return (-z[1], z[0])
def malNegI(z): return (z[1], -z[0])

def chi(v):
    """Stufe j+1 (2R Koordinaten) -> R komplexe Komponenten."""
    if len(v) == 2: return [(v[0], v[1])]
    h = len(v) // 2
    p, q = chi(v[:h]), [malI(z) for z in chi(v[h:])]
    return [cadd(a, b) for a, b in zip(p, q)] + [csub(a, b) for a, b in zip(p, q)]

HALF = Q(Fraction(1, 2))
def chiInv(z, h=HALF):
    if len(z) == 1: return [z[0][0], z[0][1]]
    n = len(z) // 2
    z1, z2 = z[:n], z[n:]
    s = [cadd(a, b) for a, b in zip(z1, z2)]
    d = [malNegI(csub(a, b)) for a, b in zip(z1, z2)]
    return (chiInv([(h * r, h * i) for r, i in s], h) + chiInv([(h * r, h * i) for r, i in d], h))

# T4: 0 = null, 1 = eins, 2 = om, 3 = omq
def wert(t, mu=ONE):
    h, w = HALF, Q(0, 1)
    return [(ZERO, ZERO), (mu, ZERO), (-(h * mu), h * w * mu), (-(h * mu), -(h * w * mu))][t]

STERN = [[0, 0, 0, 0], [0, 1, 3, 2], [0, 3, 2, 1], [0, 2, 1, 3]]
def stern(s, t): return tuple(STERN[a][b] for a, b in zip(s, t))

def loesung(t): return chiInv([wert(c) for c in t])
def bits(k, a): return sum((a >> i) & 1 for i in range(k))
def alle(j): return list(itertools.product(range(4), repeat=2 ** j))
def anzahl(t): return sum(1 for c in t if c)

def fr(x):
    x = Fraction(x); return str(x)

# ------------------------------------------------------------- a, b, c, d(Norm, Gram), i
LOES = {}
def teil_abci():
    for j in range(4):
        R = 2 ** j
        tup = [t for t in alle(j) if any(t)]
        L = [loesung(t) for t in tup]
        LOES[j] = dict(zip(tup, L))
        check(f"a_loesungen_j{j}", len({tuple(u) for u in L}), 4 ** R - 1)
        okt = [u for t, u in zip(tup, L) if anzahl(t) == R]
        check(f"a_oktonionisch_j{j}", len({tuple(u) for u in okt}), 3 ** R)
        if j >= 2:
            split = [0] * (R + 1)
            for t in tup: split[anzahl(t)] += 1
            for r in range(1, R + 1):
                check(f"b_anzahl_j{j}_r{r}", split[r], math.comb(R, r) * 3 ** r)
        # c, d(Norm): auf 2R u (ganzzahlig) rechnen, M ist bilinear: M(U,U) = 2R U
        D = 2 * R
        bad_c = bad_norm = 0
        F1a = F1b = F2a = F2b = F3a = F3b = 0
        for t, u in zip(tup, L):
            U = []
            for x in u:
                a, b = x.a * D, x.b * D
                assert a.denominator == 1 and b.denominator == 1
                U.append(Q(int(a), int(b)))
            if dirMul(U, U) != [Q(D * x.a, D * x.b) for x in U]: bad_c += 1
            s = dot(U, U)
            if not (R * s.a == anzahl(t) * D * D and s.b == 0): bad_norm += 1
            S1 = sum((Q((i + 1) * x.a, (i + 1) * x.b) for i, x in enumerate(U)), ZERO)
            c3 = S1 * S1 * S1
            F3a += c3.a; F3b += c3.b
            for i, x in enumerate(U):
                F1a += (i + 1) * x.a; F1b += (i + 1) * x.b
                y = x * x
                F2a += (i + 1) ** 2 * y.a; F2b += (i + 1) ** 2 * y.b
        check(f"c_verletzt_j{j}", bad_c, 0)
        check(f"d_norm_abw_j{j}", bad_norm, 0)
        kv(f"F1_rat_j{j}", fr(Fraction(F1a, D))); kv(f"F1_w3_j{j}", fr(Fraction(F1b, D)))
        kv(f"F2_rat_j{j}", fr(Fraction(F2a, D * D))); kv(f"F2_w3_j{j}", fr(Fraction(F2b, D * D)))
        # Zusatz ueber den Auftrag hinaus (F1 verschwindet): F3 = Summe_u (Summe_i (i+1) u_i)^3
        kv(f"F3_rat_j{j}", fr(Fraction(F3a, D ** 3))); kv(f"F3_w3_j{j}", fr(Fraction(F3b, D ** 3)))
        pr(f"# Zeit bis j={j}: {time.time() - T0:.0f} s")

# ------------------------------------------------------------- d: Gram, Multiplikativitaet, Umkehrung
def rq(rng): return Q(Fraction(rng.randint(-9, 9), rng.randint(1, 6)), Fraction(rng.randint(-9, 9), rng.randint(1, 6)))
def rvec(rng, n): return [rq(rng) for _ in range(n)]

def teil_d():
    rng = random.Random(914)
    N = 60
    for j in range(4):
        R = 2 ** j
        bad = [0, 0, 0, 0]
        for _ in range(N):
            v, w = rvec(rng, 2 * R), rvec(rng, 2 * R)
            z = [(rq(rng), rq(rng)) for _ in range(R)]
            cv = chi(v)
            if sum((a * a + b * b for a, b in cv), ZERO) != Q(R) * dot(v, v): bad[0] += 1
            if chi(dirMul(v, w)) != [cquer(cmul(a, b)) for a, b in zip(cv, chi(w))]: bad[1] += 1
            if chiInv(cv) != v: bad[2] += 1
            if chi(chiInv(z)) != z: bad[3] += 1
        kv(f"d_zufallsvektoren_j{j}", N)
        check(f"d_gram_abw_j{j}", bad[0], 0)
        check(f"d_chi_dirMul_abw_j{j}", bad[1], 0)
        check(f"d_chiInv_chi_abw_j{j}", bad[2], 0)
        check(f"d_chi_chiInv_abw_j{j}", bad[3], 0)

# ------------------------------------------------------------- e, f
def teil_e():
    for k in range(7):
        m = 2 ** k
        E = [basis(k, a) for a in range(m)]
        neg = [vneg(x) for x in E]
        bad = sum(dirMul(E[a], E[b]) != (neg if bits(k, a | b) % 2 else E)[a ^ b]
                  for a in range(m) for b in range(m))
        check(f"e_vorzeichen_abw_k{k}", bad, 0)

def teil_f():
    rng = random.Random(914)
    for k in range(1, 5):
        m = 2 ** k
        anz = {1: 20, 2: 10, 3: 5, 4: 3}[k]
        bad = badk = 0
        for _ in range(anz):
            p, q = [ZERO] + rvec(rng, 7), [ZERO] + rvec(rng, 7)
            v, w = rvec(rng, m), rvec(rng, m)
            pq = mul(p, q)
            im = [ZERO] + pq[1:]
            re = [pq[0]] + [ZERO] * 7
            rhs = vadd(tensor(im, dirMul(v, w)), tensor(re, kern(v, w)))
            if mul(tensor(p, v), tensor(q, w)) != rhs: bad += 1
            if kern(v, v) != vsmul(dot(v, v), basis(k, 0)): badk += 1
        kv(f"f_faelle_k{k}", anz)
        check(f"f_struktur_abw_k{k}", bad, 0)
        check(f"f_kern_abw_k{k}", badk, 0)

# ------------------------------------------------------------- g: Vergleich mit k913 (n = 7)
def teil_g():
    # Aus k913_test_h638.py uebernommen (ohne numpy): sigmas, chi_tab, idem mit T_RE, T_IM.
    n, m, R = 7, 16, 8
    S = list(itertools.product([1, -1], repeat=n - 4))
    T_RE, T_IM = [0, 2, -1, -1], [0, 0, 1, -1]
    tab = []
    for sig in S:
        row = []
        for a in range(m):
            sign = 1
            for j in range(1, n - 3):
                if (a >> j) & 1: sign *= sig[j - 1]
            re, im = [(1, 0), (0, 1), (-1, 0), (0, -1)][bin(a).count("1") % 4]
            row.append((sign * re, sign * im))
        tab.append(row)
    def idem(code):
        u = []
        for a in range(m):
            P = sum(T_RE[c] * tab[s][a][0] for s, c in enumerate(code))
            Qq = sum(T_IM[c] * tab[s][a][1] for s, c in enumerate(code))
            u.append(Q(Fraction(P, 2 * R), Fraction(Qq, 2 * R)))
        return u
    meine = {tuple(u): t for t, u in LOES[3].items()}
    path = HERE.parent / "kopien_turm_satz_h638" / "k913_loesungen_n7.csv"
    with open(path, encoding="utf-8") as fh:
        rows = list(csv.reader(fh))[1:]
    ok = bad = bad_r = 0
    seen = set()
    for r, code in rows:
        code = [int(c) for c in code]
        u = tuple(idem(code))
        if int(r) == 0:
            # das Nulltupel: die Nullloesung steht nicht in der Liste `loesungen`
            check("g_null_in_csv", int(not any(u)), 1)
            check("g_null_gleich_loesung_nulltupel", int(list(u) == loesung((0,) * R)), 1)
            continue
        t = meine.get(u)
        if t is None: bad += 1
        else:
            ok += 1; seen.add(t)
            if anzahl(t) != int(r): bad_r += 1
    kv("g_csv_zeilen", len(rows))
    kv("g_gefunden", ok)
    check("g_nicht_gefunden", bad, 0)
    check("g_r_abweichend", bad_r, 0)
    kv("g_verschiedene_getroffen", len(seen))
    # 1955 Loesungen u != 0 in der Liste und die Nullloesung der CSV (= loesung(Nulltupel), nicht in der Liste)
    check("g_zugeordnet_mit_null", ok + 1, 1956)

# ------------------------------------------------------------- h
def teil_h():
    rng = random.Random(914)
    for j in range(4):
        tup = alle(j)
        null = [ZERO] * 2 ** (j + 1)
        L = lambda t: LOES[j].get(t, null)
        if j < 2: paare = [(s, t) for s in tup for t in tup]
        else: paare = [(rng.choice(tup), rng.choice(tup)) for _ in range(2000)]
        bad = sum(dirMul(L(s), L(t)) != L(stern(s, t)) for s, t in paare)
        kv(f"h_paare_j{j}", len(paare))
        check(f"h_produktregel_abw_j{j}", bad, 0)

if __name__ == "__main__":
    pr(f"# k914 (Test H639, Kriterium d). Python {sys.version.split()[0]}")
    check("a_null_ist_null", int(any(loesung((0,)))), 0)
    teil_abci(); teil_d(); teil_e(); teil_f(); teil_g(); teil_h()
    pr(f"# Laufzeit {time.time() - T0:.0f} s")
    pr(f"PASS {PASS}, FAIL {FAIL}")
