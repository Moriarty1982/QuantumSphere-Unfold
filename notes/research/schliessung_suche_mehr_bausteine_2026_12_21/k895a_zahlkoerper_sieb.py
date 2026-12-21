"""k895 Stufe A: Zahlkörper-Sieb (siehe Festschreibung_k895_Suchlauf.md).
Aufruf aus dem Projektstamm: python -B notes/research/schliessung_suche_mehr_bausteine_2026_12_21/k895a_zahlkoerper_sieb.py
Kandidaten: X + X^T und (X - X^T)^2 für alle Wörter X der Länge 1, 2 über 18 Matrizen (16 Buchstaben aus k894 mit T
statt T/sqrt15, dazu G und L). (X - X^T)^2 ist symmetrisch mit Eigenwerten -mu^2; seine Spektralprojektoren sind die
reellen Ebenen-Eigenräume von X - X^T (Präzisierung zur Festschreibung: für die Projektoren zählt der Körper von mu^2)."""
import sys, io, os, contextlib, collections, json, math
from pathlib import Path
import numpy as np
import sympy as s

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "notes/research/i9_sonden_hc"))
os.chdir(ROOT)
with contextlib.redirect_stdout(io.StringIO()):
    from hc_halo import I, K, T, D, B, P
    from i9_halo_frame import left
C = s.diag(*([1] * 8 + [-1] * 8)); L = B * C; Z = K * K.T; Q = I - Z
G = -L / 2 - L * (Z - Q); Dt_ = D + Z
Ap, Am = [K.T * L * (left(1) + j * left(2)) * G / s.sqrt(2) for j in (1, -1)]
MS = [3, 2, 5, 6, 7, 15, 105]
x = s.symbols("x")

def letters(Tm):
    d = collections.OrderedDict([
        ("B", B), ("C", C), ("D", Dt_), ("T", Tm),
        ("P", P), ("P'", I - P), ("Z", Z), ("Q", Q), ("C+", (I + C) / 2), ("C-", (I - C) / 2),
        ("D+", (I + Dt_) / 2), ("D-", (I - Dt_) / 2),
        ("N+", Ap.T * Ap), ("N-", Am.T * Am), ("X+-", Ap.T * Am), ("X-+", Am.T * Ap), ("G", G), ("L", L)])
    out = collections.OrderedDict()
    for k, m in d.items():
        m = s.Matrix(m).applyfunc(s.nsimplify)
        assert all(e.is_Rational for e in m), k
        den = s.ilcm(*[e.q for e in m])
        out[k] = np.array((m * den).tolist(), dtype=object)      # ganzzahlig, exakt
    return out

def intmat(a):
    g = 0
    for e in a.ravel(): g = math.gcd(g, int(e))
    return a // g if g > 1 else a

def sieve(gens, label, dump=None):
    names = list(gens)
    words = [(a,) for a in names] + [(a, b) for a in names for b in names]
    seen, cands = set(), []
    for w in words:
        X = gens[w[0]] if len(w) == 1 else gens[w[0]].dot(gens[w[1]])
        A = X - X.T
        for kind, S in (("sym", X + X.T), ("anti2", A.dot(A))):
            if not any(S.ravel()): continue
            S = intmat(S)
            i0 = next(e for e in S.ravel() if e != 0)
            if i0 < 0: S = -S
            key = tuple(int(e) for e in S.ravel())
            if key in seen: continue
            seen.add(key); cands.append((w, kind, S))
    cnt = collections.Counter(); hits = collections.defaultdict(list); degs = collections.Counter()
    cache = {}
    for w, kind, S in cands:
        p = s.Matrix(S.tolist()).charpoly(x).as_expr()
        for q, _ in s.factor_list(p)[1]:
            dg = s.degree(q, x)
            degs[dg] += 1
            if dg < 2: continue
            if q not in cache:
                ms = []
                if dg == 2:
                    a, b, c = s.Poly(q, x).all_coeffs()
                    core = s.Integer(1)
                    for pr, e in s.factorint(b * b - 4 * a * c).items():
                        if pr == -1: core = -core
                        elif e % 2: core *= pr
                    ms = [int(core)]
                else:
                    ms = [m for m in MS if len(s.factor_list(q, extension=s.sqrt(m))[1]) > 1]
                cache[q] = ms
            for m in cache[q]:
                hits[m].append((w, kind, str(q)))
    per_m = {m: len({(h[0], h[1]) for h in hits[m]}) for m in sorted(hits)}
    print("%-28s Kandidaten %4d | Faktorgrade %s" % (label, len(cands), dict(sorted(degs.items()))))
    print("   Kandidaten mit Faktor über Q(sqrt m): " + "  ".join("m=%d: %d" % kv for kv in per_m.items()))
    if dump:
        out = []
        for m in MS:
            done = set()
            for w, kind, q in hits.get(m, []):
                if (w, kind) in done: continue
                done.add((w, kind))
                S = next(S_ for w_, k_, S_ in cands if w_ == w and k_ == kind)
                out.append({"m": m, "word": list(w), "kind": kind, "factor": q, "S": [[int(e) for e in r] for r in S]})
        json.dump(out, open(dump, "w"))
        for m in MS:
            ex = [(o["word"], o["kind"], o["factor"]) for o in out if o["m"] == m][:8]
            print("   m=%d Beispiele: %s" % (m, ex))
    return per_m

print("== k895 Stufe A: Zahlkörper-Sieb ==")
sieve(letters(T), "Bestand", dump=str(HERE / "k895a_kandidaten.json"))
print("-- Kontrolle: ganzzahlige Zufallsmatrix statt T --")
for seed in range(895, 900):
    rng = np.random.default_rng(seed)
    sieve(letters(s.Matrix(rng.integers(-2, 3, size=(16, 16)).tolist())), "Zufall statt T, Saat %d" % seed)
