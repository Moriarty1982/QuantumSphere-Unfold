"""k913c (Nachtrag zu Test H638, NACHTRAEGLICH, ohne Vorab-Notiz, kein Kriterium des Urteils).

Frage: Fuer welche Kopien O_v besteht O_v aus alternativen Elementen der ganzen Algebra A_n,
also (x x) y = x (x y) fuer ALLE y in A_n (Begriff aus Moreno 2004, arXiv:math/0404395, Theorem 3.3)?
Das ist staerker als die innere Alternativitaet von O_v (Teil 5 des Satzes) und bleibt unter
Automorphismen von A_n erhalten. Die Standard-Oktonionen bestehen aus alternativen Elementen.

Zweiter Teil: Bahnen der Kopien unter den Automorphismen eps_t, psi_t (t = 4..n) aus Brown 1967
(Pacific J. Math. 20, S. 417; Theorem 1: Aut(A_t) = Aut(A_{t-1}) x S_3 fuer t = 4, 5, 6). Die Gruppe G_2
laesst jede Kopie O_v fest, also sind die Bahnen unter der ganzen Automorphismengruppe (n = 4, 5, 6) die
Bahnen unter den eps_t, psi_t.

Aufruf: python3 k913c_alternative_elemente.py   (schreibt k913c_out.txt in den Skriptordner)
Cayley-Dickson: (a,b)(c,d) = (a c - conj(d) b, d a + b conj(c)). Eigene Umsetzung, exakt in Q(sqrt 3).
"""
import itertools
import time
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
LINES = []


def pr(s=""):
    print(s, flush=True)
    LINES.append(s)


# ---------------------------------------------------------------- Zahlen p + q*sqrt(3)
class Q3:
    __slots__ = ("p", "q")

    def __init__(self, p=0, q=0):
        self.p = Fraction(p)
        self.q = Fraction(q)

    def __add__(self, o):
        return Q3(self.p + o.p, self.q + o.q)

    def __sub__(self, o):
        return Q3(self.p - o.p, self.q - o.q)

    def __neg__(self):
        return Q3(-self.p, -self.q)

    def __mul__(self, o):
        return Q3(self.p * o.p + 3 * self.q * o.q, self.p * o.q + self.q * o.p)

    def scale(self, s):
        return Q3(self.p * s, self.q * s)

    def is_zero(self):
        return self.p == 0 and self.q == 0

    def __eq__(self, o):
        return self.p == o.p and self.q == o.q

    def __hash__(self):
        return hash((self.p, self.q))


ZERO = Q3(0, 0)


# ---------------------------------------------------------------- Vorzeichentafel der Basis
@lru_cache(maxsize=None)
def sgn(x, y, n):
    """e_x e_y = sgn(x, y, n) e_(x XOR y) in A_n (Dimension 2^n)."""
    if n == 0:
        return 1
    h = 1 << (n - 1)
    a, xb = (x, 0) if x < h else (x - h, 1)
    c, yb = (y, 0) if y < h else (y - h, 1)
    cs = lambda t: 1 if t == 0 else -1  # Vorzeichen der Konjugation auf e_t
    if xb == 0 and yb == 0:      # (a,0)(c,0) = (a c, 0)
        return sgn(a, c, n - 1)
    if xb == 0 and yb == 1:      # (a,0)(0,d) = (0, d a)
        return sgn(c, a, n - 1)
    if xb == 1 and yb == 0:      # (0,b)(c,0) = (0, b conj(c))
        return cs(c) * sgn(a, c, n - 1)
    return -cs(c) * sgn(c, a, n - 1)  # (0,b)(0,d) = (-conj(d) b, 0)


def mul(x, y, n):
    """Produkt duenn besetzter Vektoren {Index: Q3} in A_n."""
    out = {}
    for i, a in x.items():
        for j, b in y.items():
            k = i ^ j
            t = a * b
            if sgn(i, j, n) < 0:
                t = -t
            out[k] = out[k] + t if k in out else t
    return {k: v for k, v in out.items() if not v.is_zero()}


def gleich(x, y):
    ks = set(x) | set(y)
    return all((x.get(k, ZERO) - y.get(k, ZERO)).is_zero() for k in ks)


# ---------------------------------------------------------------- Charaktere und Richtungen
def pc(a):
    return bin(a).count("1")


# t in {0, 1, omega, omega_bar} als (Re, Im) in Q(sqrt 3)
TVAL = {0: (Q3(0), Q3(0)), 1: (Q3(1), Q3(0)),
        2: (Q3(Fraction(-1, 2)), Q3(0, Fraction(1, 2))),
        3: (Q3(Fraction(-1, 2)), Q3(0, Fraction(-1, 2)))}


def chi_koeff(n, sigma, a):
    """chi_sigma(f_a) = i^pc(a) * Produkt der sigma_j ueber die gesetzten Bits j >= 1 von a; Rueckgabe (k, s) mit chi = s * i^k."""
    s = 1
    for j in range(1, n - 3):
        if (a >> j) & 1:
            s *= sigma[j - 1]
    return pc(a) % 4, s


def richtung(n, tup):
    """u = chi^{-1}(tup): u_a = (1/R) Summe_sigma Re(conj(chi_sigma(f_a)) t_sigma)."""
    m = 1 << (n - 3)
    R = m // 2
    sig = list(itertools.product([1, -1], repeat=n - 4))
    u = []
    for a in range(m):
        acc = Q3(0)
        for idx, sigma in enumerate(sig):
            k, s = chi_koeff(n, sigma, a)
            re, im = TVAL[tup[idx]]
            # Re(conj(s i^k) (re + i im)): k=0: re; k=1: im; k=2: -re; k=3: -im
            val = (re, im, -re, -im)[k]
            acc = acc + (val if s > 0 else -val)
        u.append(acc.scale(Fraction(1, R)))
    return u


def tensor(n, i, u):
    """e_i tensor u als duenn besetzter Vektor in A_n (Index 8a + i)."""
    return {8 * a + i: c for a, c in enumerate(u) if not c.is_zero()}


# ---------------------------------------------------------------- Automorphismen nach Brown 1967
C_ROT = Q3(Fraction(-1, 2), 0)          # cos(2 pi / 3)
S_ROT = Q3(0, Fraction(1, 2))           # sin(2 pi / 3) = sqrt(3)/2


def _add(out, k, v):
    out[k] = out[k] + v if k in out else v


def eps(x, t):
    """eps_t: a + b u_t -> a - b u_t, auf hoeheren Stufen komponentenweise."""
    return {k: (-v if (k >> (t - 1)) & 1 else v) for k, v in x.items()}


def psi(x, t):
    """psi_t: Realteile von a, b fest; (Im a, Im b) -> (c Im a + s Im b, -s Im a + c Im b); komponentenweise gehoben."""
    half = 1 << (t - 1)
    out = {}
    for k, v in x.items():
        lo = k & (half - 1)
        if lo == 0:
            _add(out, k, v)
        elif (k >> (t - 1)) & 1 == 0:
            _add(out, k, C_ROT * v)
            _add(out, k | half, -(S_ROT * v))
        else:
            _add(out, k & ~half, S_ROT * v)
            _add(out, k, C_ROT * v)
    return {k: v for k, v in out.items() if not v.is_zero()}


def bahnen(n):
    """Bahnen der 4^R - 1 Geraden unter eps_t, psi_t (t = 4..n); Rueckgabe: Liste von Bahnen (Listen von Tupeln)."""
    N = 1 << n
    R = 1 << (n - 4)
    m = 1 << (n - 3)
    gens = [(f"eps_{t}", (lambda x, t=t: eps(x, t))) for t in range(4, n + 1)]
    gens += [(f"psi_{t}", (lambda x, t=t: psi(x, t))) for t in range(4, n + 1)]
    basis = [{k: Q3(1)} for k in range(N)]
    # 1. Automorphismus-Pruefung auf allen Basisprodukten, Ordnung
    for name, g in gens:
        bilder = [g(b) for b in basis]
        fehl = 0
        for i in range(N):
            for j in range(N):
                if not gleich(g(mul(basis[i], basis[j], n)), mul(bilder[i], bilder[j], n)):
                    fehl += 1
        pr(f"k913c_n{n}_{name}_basisprodukte_verletzt = {fehl}")
        o = 2 if name.startswith("eps") else 3
        fehl_o = 0
        for b in basis:
            y = b
            for _ in range(o):
                y = g(y)
            if not gleich(y, b):
                fehl_o += 1
        pr(f"k913c_n{n}_{name}_ordnung_{o}_verletzt = {fehl_o}")
    # 2. Wirkung auf die Geraden
    tups = [t for t in itertools.product(range(4), repeat=R) if any(t)]
    vec = {}
    for tup in tups:
        u = richtung(n, tup)
        vec[tuple((c.p, c.q) for c in u)] = tup
    perms = []
    for name, g in gens:
        perm = {}
        ausserhalb = 0
        for key, tup in vec.items():
            u = [Q3(*pq) for pq in key]
            y = g(tensor(n, 1, u))
            if any((k & 7) != 1 for k in y):
                ausserhalb += 1
                continue
            u2 = [y.get(8 * a + 1, ZERO) for a in range(m)]
            key2 = tuple((c.p, c.q) for c in u2)
            if key2 not in vec:
                ausserhalb += 1
                continue
            perm[tup] = vec[key2]
        pr(f"k913c_n{n}_{name}_bild_keine_kopie = {ausserhalb}")
        perms.append(perm)
    # 3. Bahnen
    rest = set(tups)
    orbits = []
    while rest:
        start = rest.pop()
        orb = {start}
        front = [start]
        while front:
            x = front.pop()
            for perm in perms:
                y = perm[x]
                if y not in orb:
                    orb.add(y)
                    front.append(y)
        rest -= orb
        orbits.append(sorted(orb))
    # 4. Ordnung der erzeugten Permutationsgruppe auf den Geraden
    idx = {t: i for i, t in enumerate(tups)}
    gp = [tuple(idx[perm[t]] for t in tups) for perm in perms]
    ident = tuple(range(len(tups)))
    seen = {ident}
    front = [ident]
    while front:
        x = front.pop()
        for g in gp:
            y = tuple(g[i] for i in x)
            if y not in seen:
                seen.add(y)
                front.append(y)
    pr(f"k913c_n{n}_gruppe_auf_geraden_ordnung = {len(seen)}")
    pr(f"k913c_n{n}_sechs_hoch_n_minus_3 = {6 ** (n - 3)}")
    return orbits


def main():
    t0 = time.time()
    pr("k913c (Nachtrag zu H638, nachtraeglich, ohne Vorab-Notiz)")
    pr("Frage: besteht O_v aus alternativen Elementen von A_n, (x x) y = x (x y) fuer alle y in A_n?")
    for n in (4, 5, 6):
        N = 1 << n
        R = 1 << (n - 4)
        basis = [{k: Q3(1)} for k in range(N)]
        je_r = {}
        regel_stat = {}
        innen_ok = 0
        for tup in itertools.product(range(4), repeat=R):
            r = sum(1 for t in tup if t != 0)
            if r == 0:
                continue
            u = richtung(n, tup)
            # Kontrolle: M(u,u) = u ueber das wirkliche Produkt: (e1 x u)(e2 x u) = e3 x u
            x1, x2, x3 = tensor(n, 1, u), tensor(n, 2, u), tensor(n, 3, u)
            assert gleich(mul(x1, x2, n), x3), (n, tup)
            innen_ok += 1
            # alternatives Element: alle 7 Einheiten e_i x u, alle Basisvektoren y
            alt = True
            for i in range(1, 8):
                x = tensor(n, i, u)
                xx = mul(x, x, n)
                for y in basis:
                    if not gleich(mul(xx, y, n), mul(x, mul(x, y, n), n)):
                        alt = False
                        break
                if not alt:
                    break
            a, b = je_r.get(r, (0, 0))
            je_r[r] = (a + 1, b + (1 if alt else 0))
            # Phasenregel (Handrechnung aus Moreno, Theorem 3.3), nur n = 6, r = R:
            # Komponenten in der Reihenfolge (++, +-, -+, --), t = omega^k; Regel k(++) + k(--) = k(+-) + k(-+) mod 3
            if n == 6 and r == R:
                k = [t - 1 for t in tup]
                regel = (k[0] + k[3] - k[1] - k[2]) % 3 == 0
                regel_stat[(regel, alt)] = regel_stat.get((regel, alt), 0) + 1
        pr("")
        pr(f"k913c_geraden_n{n} = {innen_ok}")
        ges = 0
        for r in sorted(je_r):
            a, b = je_r[r]
            ges += b
            pr(f"k913c_n{n}_r{r}_geraden = {a}")
            pr(f"k913c_n{n}_r{r}_aus_alternativen_elementen = {b}")
        pr(f"k913c_n{n}_aus_alternativen_elementen_gesamt = {ges}")
        pr(f"k913c_n{n}_drei_hoch_n_minus_3 = {3 ** (n - 3)}")
        pr(f"k913c_n{n}_oktonionisch_drei_hoch_R = {3 ** R}")
        if n == 6:
            pr(f"k913c_n6_phasenregel_erfuellt_und_alternativ = {regel_stat.get((True, True), 0)}")
            pr(f"k913c_n6_phasenregel_erfuellt_nicht_alternativ = {regel_stat.get((True, False), 0)}")
            pr(f"k913c_n6_phasenregel_verletzt_und_alternativ = {regel_stat.get((False, True), 0)}")
            pr(f"k913c_n6_phasenregel_verletzt_nicht_alternativ = {regel_stat.get((False, False), 0)}")
    pr("")
    pr("Zweiter Teil: Bahnen unter eps_t, psi_t (Brown 1967)")
    for n in (4, 5, 6):
        R = 1 << (n - 4)
        pr("")
        orbits = bahnen(n)
        beschr = []
        for orb in orbits:
            rs = sorted({sum(1 for t in tup if t != 0) for tup in orb})
            beschr.append((rs[0] if len(rs) == 1 else -1, len(orb), len(rs)))
        beschr.sort()
        pr(f"k913c_n{n}_bahnen_anzahl = {len(orbits)}")
        pr(f"k913c_n{n}_bahnen_r_und_laenge = {[(r, l) for r, l, _ in beschr]}")
        pr(f"k913c_n{n}_bahnen_mit_gemischtem_r = {sum(1 for _, _, k in beschr if k != 1)}")
        pr(f"k913c_n{n}_bahnen_oktonionisch = {sorted(l for r, l, _ in beschr if r == R)}")
    pr("")
    pr(f"k913c_laufzeit_s = {round(time.time() - t0, 1)}")
    (HERE / "k913c_out.txt").write_text("\n".join(LINES) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
