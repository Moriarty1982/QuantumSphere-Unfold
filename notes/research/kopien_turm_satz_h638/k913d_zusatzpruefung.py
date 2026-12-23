"""k913d, Zusatzprüfung zu H638 (nachträglich, ohne Vorab-Notiz, kein Kriterium des Urteils): exakte Nachrechnung
der Hilfsschritte des ausgeschriebenen Beweises in der Runde v5-r155, die von c1 bis c6 (k913) nicht erfasst sind.
Nur Python, keine Wolfram-Gegenprobe."""
import itertools
import pathlib
import random
import sys
from fractions import Fraction as F

OUT = pathlib.Path(__file__).parent / "k913d_out.txt"
_fh = OUT.open("w", encoding="utf-8")


def say(s=""):
    print(s, flush=True)
    _fh.write(s + "\n")
    _fh.flush()


RESULTS = []


class Check:
    def __init__(self, name):
        self.name, self.n, self.bad, self.first = name, 0, 0, []

    def __call__(self, ok, info=None):
        self.n += 1
        if not ok:
            self.bad += 1
            if len(self.first) < 5:
                self.first.append(info)

    def done(self):
        ok = self.bad == 0 and self.n > 0
        RESULTS.append(ok)
        say(f"{'PASS' if ok else 'FAIL'}  {self.name}: {self.n} Fälle, {self.bad} Abweichungen")
        for i in self.first:
            say(f"      Abweichung: {i}")


RNG = random.Random(638)


def wt(a):
    return bin(a).count("1")


# ---------------- Turm (dünn: dict {Index: Koeffizient}) ----------------
_BASIS = {}


def bmul(x, y, k):
    """e_x * e_y in A_k, nach Definition (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)). Rückgabe (vz, index)."""
    if k == 0:
        return (1, 0)
    key = (x, y, k)
    r = _BASIS.get(key)
    if r is None:
        h = 1 << (k - 1)
        cs = lambda i: 1 if i == 0 else -1  # conj(e_i) = +-e_i
        a_hi, b_hi = x >= h, y >= h
        xx, yy = x % h, y % h
        if not a_hi and not b_hi:            # (a,0)(c,0) = (ac, 0)
            r = bmul(xx, yy, k - 1)
        elif not a_hi and b_hi:              # (a,0)(0,d) = (0, d a)
            s, i = bmul(yy, xx, k - 1)
            r = (s, i + h)
        elif a_hi and not b_hi:              # (0,b)(c,0) = (0, b conj(c))
            s, i = bmul(xx, yy, k - 1)
            r = (s * cs(yy), i + h)
        else:                                # (0,b)(0,d) = (-conj(d) b, 0)
            s, i = bmul(yy, xx, k - 1)
            r = (-s * cs(yy), i)
        _BASIS[key] = r
    return r


def mul(x, y, k):
    out = {}
    for i, a in x.items():
        for j, b in y.items():
            s, t = bmul(i, j, k)
            out[t] = out.get(t, 0) + s * a * b
    return {t: v for t, v in out.items() if v != 0}


def conj(x):
    return {i: (v if i == 0 else -v) for i, v in x.items()}


def clean(x):
    return {i: v for i, v in x.items() if v != 0}


def add(x, y, s=1):
    out = dict(x)
    for i, v in y.items():
        out[i] = out.get(i, 0) + s * v
    return clean(out)


def rvec(dim, lo=-5, hi=5):
    return clean({i: RNG.randint(lo, hi) for i in range(dim)})


# D1
def d1():
    c1 = Check("D1a conj(xy) = conj(y) conj(x), k=1..6")
    c2 = Check("D1b x conj(x) = conj(x) x = |x|^2, k=1..6")
    for k in range(1, 7):
        for _ in range(40):
            x, y = rvec(1 << k), rvec(1 << k)
            c1(conj(mul(x, y, k)) == mul(conj(y), conj(x), k), (k, x, y))
            n2 = clean({0: sum(v * v for v in x.values())})
            c2(mul(x, conj(x), k) == n2 and mul(conj(x), x, k) == n2, (k, x))
    c1.done(); c2.done()
    c3 = Check("D1c e_x e_y = +-e_{x XOR y}, k=1..7")
    for k in range(1, 8):
        for x in range(1 << k):
            for y in range(1 << k):
                p = mul({x: 1}, {y: 1}, k)
                c3(len(p) == 1 and list(p) == [x ^ y] and p[x ^ y] in (1, -1), (k, x, y, p))
    c3.done()


# D2
def d2():
    def g(c, x):  # g_c (x) 1 auf Indizes 8a+i
        return {t: (-v if wt(c & (t % 8)) % 2 else v) for t, v in x.items()}
    c1 = Check("D2a g_c multiplikativ auf O (c=0..7)")
    for c in range(8):
        for i in range(8):
            for j in range(8):
                c1(g(c, mul({i: 1}, {j: 1}, 3)) == mul(g(c, {i: 1}), g(c, {j: 1}), 3), (c, i, j))
    c1.done()
    c2 = Check("D2b (1/8) Sum_c g_c ist Projektion auf e_0")
    for i in range(8):
        s = {}
        for c in range(8):
            s = add(s, g(c, {i: F(1, 8)}))
        c2(s == ({0: F(1)} if i == 0 else {}), (i, s))
    c2.done()
    for n in (4, 5, 6):
        ch = Check(f"D2c G_c = g_c (x) 1 multiplikativ auf A_{n}")
        for c in range(8):
            for x in range(1 << n):
                for y in range(1 << n):
                    ch(g(c, mul({x: 1}, {y: 1}, n)) == mul(g(c, {x: 1}), g(c, {y: 1}), n), (c, x, y))
        ch.done()


# D3
def d3():
    ch = Check("D3 iota: A_{n-3} -> A_n, e_a -> e_{8a} multiplikativ und unital, n=4..8")
    iota = lambda x: {8 * a: v for a, v in x.items()}
    for n in range(4, 9):
        m = 1 << (n - 3)
        ch(iota({0: 1}) == {0: 1}, (n, "eins"))
        for a in range(m):
            for b in range(m):
                ch(iota(mul({a: 1}, {b: 1}, n - 3)) == mul({8 * a: 1}, {8 * b: 1}, n), (n, a, b))
    ch.done()


# Oktonionen-Hilfen
def dot(p, q):
    return sum(v * q.get(i, 0) for i, v in p.items())


def scale(x, s):
    return clean({i: s * v for i, v in x.items()})


def cross(p, q):
    return scale(add(mul(p, q, 3), mul(q, p, 3), -1), F(1, 2))


def rim():
    return clean({i: RNG.randint(-5, 5) for i in range(1, 8)})


def d4():
    names = ["pq = -<p,q> + pxq", "pxq imaginär", "<p,pxq> = 0", "px(pxq) = <p,q>p - |p|^2 q",
             "<pxq,r> = <p,qxr>", "|pxq|^2 = |p|^2|q|^2 - <p,q>^2"]
    cs = [Check(f"D4.{i+1} {s}") for i, s in enumerate(names)]
    for _ in range(200):
        p, q, r = rim(), rim(), rim()
        c = cross(p, q)
        cs[0](mul(p, q, 3) == add({0: -dot(p, q)} if dot(p, q) else {}, c), (p, q))
        cs[1](c.get(0, 0) == 0, (p, q))
        cs[2](dot(p, c) == 0, (p, q))
        cs[3](cross(p, c) == add(scale(p, dot(p, q)), scale(q, dot(p, p)), -1), (p, q))
        cs[4](dot(c, r) == dot(p, cross(q, r)), (p, q, r))
        cs[5](dot(c, c) == dot(p, p) * dot(q, q) - dot(p, q) ** 2, (p, q))
    for c in cs:
        c.done()


# Rekursionen (dichte Listen)
def lin(u, v, s=1):
    return [a + s * b for a, b in zip(u, v)]


def Mr(v, w):
    if len(v) == 1:
        return [v[0] * w[0]]
    h = len(v) // 2
    a, b, c, d = v[:h], v[h:], w[:h], w[h:]
    first = lin(Mr(a, c), Mr(d, b), -1)
    second = [-x - y for x, y in zip(Mr(d, a), Mr(b, c))]
    return first + second


def Kr(v, w):
    if len(v) == 1:
        return [v[0] * w[0]]
    h = len(v) // 2
    a, b, c, d = v[:h], v[h:], w[:h], w[h:]
    first = lin(Kr(a, c), Kr(d, b))
    second = lin(Kr(d, a), Kr(b, c), -1)
    return first + second


def tensor(x, v):
    return clean({8 * a + i: xi * va for i, xi in x.items() for a, va in enumerate(v)})


def d5():
    for n in (4, 5, 6):
        m = 1 << (n - 3)
        c1 = Check(f"D5a (p(x)v)(q(x)w) = -<p,q> 1(x)K + (pxq)(x)M, n={n}")
        c2 = Check(f"D5b M symmetrisch, n={n}")
        c3 = Check(f"D5c K(v,v) = |v|^2 f_0, n={n}")
        for _ in range(60):
            p, q = rim(), rim()
            v = [RNG.randint(-4, 4) for _ in range(m)]
            w = [RNG.randint(-4, 4) for _ in range(m)]
            lhs = mul(tensor(p, v), tensor(q, w), n)
            K, M = Kr(v, w), Mr(v, w)
            rhs = add(scale(tensor({0: 1}, K), -dot(p, q)), tensor(cross(p, q), M))
            c1(lhs == rhs, (p, q, v, w))
            c2(M == Mr(w, v), (v, w))
            c3(Kr(v, v) == [sum(a * a for a in v)] + [0] * (m - 1), v)
        c1.done(); c2.done(); c3.done()
    for n in range(4, 8):
        m = 1 << (n - 3)
        ch = Check(f"D5d M_n(f_a,f_b) = (-1)^wt(a OR b) f_(a XOR b), n={n}")
        for a in range(m):
            for b in range(m):
                fa = [int(i == a) for i in range(m)]
                fb = [int(i == b) for i in range(m)]
                exp = [0] * m
                exp[a ^ b] = (-1) ** wt(a | b)
                ch(Mr(fa, fb) == exp, (a, b, Mr(fa, fb)))
        ch.done()


def d6():
    lams = [F(1), F(-1), F(2), F(1, 2), F(-3, 2), F(5, 3)]

    def star(x, y, lam):
        a, p = x
        b, q = y
        return (a * b - dot(p, q), add(add(scale(q, a), scale(p, b)), scale(cross(p, q), lam)))

    for lam in lams:
        c1 = Check(f"D6(i) Assoziatorformel, lambda={lam}")
        c2 = Check(f"D6(ii) (a,p)->(a,-p) multiplikativ A_lambda->A_-lambda, lambda={lam}")
        c3 = Check(f"D6(iii) * = Oktonionenprodukt, lambda={lam}") if lam == 1 else None
        c4 = Check(f"D6(iv) Alternativität, lambda={lam}") if abs(lam) == 1 else None
        for _ in range(60):
            p, q = rim(), rim()
            a, b = RNG.randint(-5, 5), RNG.randint(-5, 5)
            x, y = (0, p), (0, q)
            xx = star(x, x, lam)
            l, r = star(xx, y, lam), star(x, star(x, y, lam), lam)
            diff = (l[0] - r[0], add(l[1], r[1], -1))
            exp = scale(add(scale(q, dot(p, p)), scale(p, dot(p, q)), -1), lam * lam - 1)
            c1(diff == (0, exp), (p, q, diff))
            X, Y = (a, p), (b, q)
            phi = lambda z: (z[0], scale(z[1], -1))
            c2(phi(star(X, Y, lam)) == star(phi(X), phi(Y), -lam), (X, Y))
            if c3:
                s = star(X, Y, lam)
                lhs = add({0: s[0]} if s[0] else {}, s[1])
                xa = add({0: a} if a else {}, p)
                yb = add({0: b} if b else {}, q)
                c3(lhs == mul(xa, yb, 3), (X, Y))
            if c4:
                A = star(star(X, X, lam), Y, lam) == star(X, star(X, Y, lam), lam)
                B = star(star(Y, X, lam), X, lam) == star(Y, star(X, X, lam), lam)
                c4(A and B, (X, Y))
        c1.done(); c2.done()
        if c3:
            c3.done()
        if c4:
            c4.done()
        else:
            ch = Check(f"D6(iv) Verletzung mit p=e1, q=e2, lambda={lam}")
            x, y = (0, {1: 1}), (0, {2: 1})
            ch(star(star(x, x, lam), y, lam) != star(x, star(x, y, lam), lam), lam)
            ch.done()


# lineare Algebra über Q
def rank(vecs, dim):
    rows = [[F(v.get(i, 0)) for i in range(dim)] for v in vecs]
    r = 0
    for c in range(dim):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(r + 1, len(rows)):
            if rows[i][c] != 0:
                f = rows[i][c] / rows[r][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        r += 1
    return r


def d7():
    pairs = [(F(1), F(0)), (F(0), F(1)), (F(3, 5), F(4, 5)), (F(5, 13), F(12, 13)),
             (F(-3, 5), F(4, 5)), (F(8, 17), F(15, 17))]
    c1 = Check("D7a e1 q in span{e3,e5}")
    c2 = Check("D7b Q unter Produkt abgeschlossen (16 Produkte), dim 4")
    c3 = Check("D7c Q unter Konjugation abgeschlossen")
    c4 = Check("D7d QxQ: dim 8, enthält 1, 64 Produkte in A_4 liegen darin")
    c5 = Check("D7e in A_7: 64 Produkte im Bild")
    c6 = Check("D7f Bild liegt im Kern (Indizes Vielfache von 8)")
    images = []
    for c, s in pairs:
        q = clean({2: c, 4: s})
        e1q = mul({1: 1}, q, 3)
        c1(set(e1q) <= {3, 5} and e1q, (c, s, e1q))
        Q = [{0: F(1)}, {1: F(1)}, q, e1q]
        rq = rank(Q, 8)
        for a in Q:
            for b in Q:
                p = mul(a, b, 3)
                c2(rq == 4 and rank(Q + [p], 8) == rq, (c, s, a, b, p))
        for a in Q:
            c3(rank(Q + [conj(a)], 8) == rq, (c, s, a))
        QQ = [dict(b) for b in Q] + [{i + 8: v for i, v in b.items()} for b in Q]
        r8 = rank(QQ, 16)
        c4(r8 == 8 and rank(QQ + [{0: 1}], 16) == 8, (c, s, r8))
        for a in QQ:
            for b in QQ:
                p = mul(a, b, 4)
                c4(rank(QQ + [p], 16) == 8, (c, s, a, b, p))
        img = [{8 * i: v for i, v in b.items()} for b in QQ]
        ri = rank(img, 128)
        for a in img:
            c6(all(i % 8 == 0 for i in a), (c, s, a))
            for b in img:
                p = mul(a, b, 7)
                c5(ri == 8 and rank(img + [p], 128) == 8, (c, s, a, b, p))
                c6(all(i % 8 == 0 for i in p), (c, s, p))
        images.append(img)
    for ch in (c1, c2, c3, c4, c5, c6):
        ch.done()
    ch = Check("D7g sechs Bilder paarweise verschieden (Rang der Vereinigung > 8)")
    for (i, a), (j, b) in itertools.combinations(enumerate(images), 2):
        r = rank(a + b, 128)
        ch(r > 8, (pairs[i], pairs[j], r))
    ch.done()


# ---------------- Q(sqrt3) als Paar (p, q) ----------------
Z = (F(0), F(0))


def sadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def ssub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def smul(x, y):
    return (x[0] * y[0] + 3 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def sinv(x):
    n = x[0] * x[0] - 3 * x[1] * x[1]
    return (x[0] / n, -x[1] / n)


# komplexe Zahlen über Q(sqrt3): (re, im)
def cadd(x, y):
    return (sadd(x[0], y[0]), sadd(x[1], y[1]))


def cmul(x, y):
    return (ssub(smul(x[0], y[0]), smul(x[1], y[1])), sadd(smul(x[0], y[1]), smul(x[1], y[0])))


def cconj(x):
    return (x[0], (-x[1][0], -x[1][1]))


def det(M):
    n = len(M)
    M = [row[:] for row in M]
    d = (F(1), F(0))
    for c in range(n):
        piv = next((i for i in range(c, n) if M[i][c] != Z), None)
        if piv is None:
            return Z
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            d = (-d[0], -d[1])
        d = smul(d, M[c][c])
        inv = sinv(M[c][c])
        for i in range(c + 1, n):
            if M[i][c] != Z:
                f = smul(M[i][c], inv)
                M[i] = [ssub(a, smul(f, b)) if b != Z else a for a, b in zip(M[i], M[c])]
    return d


def d8():
    zero = (Z, Z)
    one = ((F(1), F(0)), Z)
    w = ((F(-1, 2), F(0)), (F(0), F(1, 2)))
    vals = [zero, one, w, cconj(w)]
    ipow = [one, (Z, (F(1), F(0))), ((F(-1), F(0)), Z), (Z, (F(-1), F(0)))]
    for n in (4, 5, 6):
        k = n - 3
        m = 1 << k
        R = 1 << (n - 4)
        sigmas = list(itertools.product((1, -1), repeat=k - 1))
        assert len(sigmas) == R
        chi = []
        for sg in sigmas:
            row = []
            for a in range(m):
                sign = 1
                for j in range(2, k + 1):
                    if (a >> (j - 1)) & 1:
                        sign *= sg[j - 2]
                z = ipow[wt(a) % 4]
                row.append(cmul(((F(sign), F(0)), Z), z))
            chi.append(row)
        # Strukturkonstanten: M_n(f_a, f_b) über die Rekursion
        basis = [[int(i == a) for i in range(m)] for a in range(m)]
        S = [[Mr(basis[a], basis[b]) for b in range(m)] for a in range(m)]
        # nur rationale Zahlen im Paarformat
        cM = Check(f"D8a M(u,u) = u, n={n}")
        cX = Check(f"D8b chi_sigma(u) = z_sigma, n={n}")
        cN = Check(f"D8c |u|^2 = r/R, n={n}")
        cD = Check(f"D8d det(2 L_u - 1) = (-3)^r, n={n}")
        hist = {}
        count = 0
        for zt in itertools.product(range(4), repeat=R):
            z = [vals[i] for i in zt]
            r = sum(1 for i in zt if i != 0)
            count += 1
            u = []
            for a in range(m):
                s = Z
                for sidx in range(R):
                    s = sadd(s, cmul(cconj(chi[sidx][a]), z[sidx])[0])
                u.append((s[0] / R, s[1] / R))
            nz = [a for a in range(m) if u[a] != Z]
            # L_u: Spalte b = M(u, f_b)
            L = [[Z] * m for _ in range(m)]
            for b in range(m):
                for a in nz:
                    for c, sv in enumerate(S[a][b]):
                        if sv:
                            L[c][b] = sadd(L[c][b], (sv * u[a][0], sv * u[a][1]))
            uu = [Z] * m
            for c in range(m):
                for b in nz:
                    if L[c][b] != Z:
                        uu[c] = sadd(uu[c], smul(L[c][b], u[b]))
            cM(uu == u, (zt, u, uu))
            okx = True
            for sidx in range(R):
                t = zero
                for a in nz:
                    t = cadd(t, cmul(chi[sidx][a], (u[a], Z)))
                okx = okx and t == z[sidx]
            cX(okx, (zt, u))
            n2 = Z
            for a in nz:
                n2 = sadd(n2, smul(u[a], u[a]))
            cN(n2 == (F(r, R), F(0)), (zt, n2))
            A = [[sadd((2 * L[i][j][0], 2 * L[i][j][1]), (F(-1 if i == j else 0), F(0))) for j in range(m)]
                 for i in range(m)]
            d = det(A)
            key = f"{d[0]}" if d[1] == 0 else f"{d[0]}+{d[1]}*sqrt3"
            hist[key] = hist.get(key, 0) + 1
            cD(d == (F((-3) ** r), F(0)), (zt, r, d))
        say(f"      n={n}: {count} Tupel (4^R = {4**R}); Determinantenwerte (Wert: Häufigkeit): "
            + ", ".join(f"{k_}: {v}" for k_, v in sorted(hist.items(), key=lambda t: abs(F(t[0].split('+')[0])))))
        cM.done(); cX.done(); cN.done(); cD.done()


for fn in (d1, d2, d3, d4, d5, d6, d7, d8):
    fn()
say(f"GESAMT: {sum(RESULTS)} PASS, {len(RESULTS) - sum(RESULTS)} FAIL")
_fh.close()
sys.exit(0 if all(RESULTS) else 1)
