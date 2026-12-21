"""H620 (k893): Hälfte der Paarüberlappung am Wandkontakt gegen den Kopienschritt U = exp(2 pi G/3) (H571).
Aufruf aus dem Projektstamm: python -B notes/research/haelfte_kopienschritt_h620/k893_test_h620.py
Matrizen aus notes/research/i9_sonden_hc (H512-Basis). Teil a exakt (sympy), Teile b, c als Wortsuche (numpy, Toleranz 1e-9)."""
import sys, io, contextlib, itertools, collections
from pathlib import Path
import numpy as np
import sympy as s

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "notes/research/i9_sonden_hc"))
import os
os.chdir(ROOT)
with contextlib.redirect_stdout(io.StringIO()):
    from hc_halo import I, K, T, D, B, P
    from i9_halo_frame import left
C = s.diag(*([1] * 8 + [-1] * 8))
L = B * C
Z = K * K.T
Q = I - Z
G = -L / 2 - L * (Z - Q)
U = -Z + (I + s.sqrt(3) * L) * Q / 2
f = (I[:, 2] + I[:, 9]) / s.sqrt(2)
l = L * f
V = s.sqrt(2) * (P * f).row_join((I - P) * f)
W = L * V
E4 = V.row_join(W)
Ap, Am = [K.T * L * (left(1) + j * left(2)) * G / s.sqrt(2) for j in (1, -1)]
That = T / s.sqrt(15)
PASS = FAIL = 0
def check(name, ok):
    global PASS, FAIL
    PASS += bool(ok); FAIL += (not ok)
    print(("PASS " if ok else "FAIL ") + name)

print("== Teil a (exakt, nicht blind) ==")
check("U^3 = -1, U orthogonal, U = exp(2 pi G/3) (G^2-Form)", U**3 == -I and U.T * U == I and s.simplify(U - (-Z + (s.cos(s.pi/3) * I + s.sin(s.pi/3) * L) * Q)) == s.zeros(16))
check("U f = f/2 + sqrt(3) l/2, U l = l/2 - sqrt(3) f/2", U * f == f / 2 + s.sqrt(3) * l / 2 and U * l == l / 2 - s.sqrt(3) * f / 2)
check("D f = f, D l = -l (psi ist D-neutral)", D * f == f and D * l == -l)
def r_exact(Om):
    return s.simplify((f.T * Om * f)[0] * (l.T * Om * l)[0] + (f.T * Om * l)[0] * (l.T * Om * f)[0])
# Sym^2(span(f,l)) in der Basis s0 = f.l (psi), s1 = (ff-ll)/sqrt2, s2 = (ff+ll)/sqrt2; U auf (f,l) als 2x2
u2 = s.Matrix([[s.Rational(1, 2), -s.sqrt(3) / 2], [s.sqrt(3) / 2, s.Rational(1, 2)]])  # Spalten: Bild von f, l
k2 = s.kronecker_product(u2, u2)
e = s.eye(2)
ff, fl, lf, ll = [s.kronecker_product(e[:, i], e[:, j]) for i in (0, 1) for j in (0, 1)]
basis = s.Matrix.hstack((fl + lf) / s.sqrt(2), (ff - ll) / s.sqrt(2), (ff + ll) / s.sqrt(2))
M = s.simplify(basis.T * k2 * basis)
print("U(x)U auf Sym^2 in Basis (psi, (ff-ll)/sqrt2, (ff+ll)/sqrt2):", M.tolist())
c, sn = s.cos(2 * s.pi / 3), s.sin(2 * s.pi / 3)
check("U(x)U = Drehung um 2 pi/3 in der Ebene, Eins auf (ff+ll)/sqrt2", M[2, 2] == 1 and M[:2, :2] in (s.Matrix([[c, -sn], [sn, c]]), s.Matrix([[c, sn], [-sn, c]])) and M[2, :2] == s.zeros(1, 2))
rU, rUi = r_exact(U), r_exact(U.T)
print("r(U) =", rU, " r(U^-1) =", rUi)
check("r(U) = r(U^-1) = -1/2", rU == -s.S.Half and rUi == -s.S.Half)
psi = basis[:, 0]
ps = [psi, k2 * psi, k2 * k2 * psi]
gram = s.simplify(s.Matrix(3, 3, lambda i, j: (ps[i].T * ps[j])[0]))
print("Gram(psi_0, psi_1, psi_2) =", gram.tolist(), "Rang", gram.rank())
check("Summe psi_0 + psi_1 + psi_2 = 0, Gram Rang 2, Nebendiagonale -1/2", s.simplify(ps[0] + ps[1] + ps[2]) == s.zeros(4, 1) and gram.rank() == 2 and all(gram[i, j] == -s.S.Half for i in range(3) for j in range(3) if i != j))

print("== Teil b (blind): Wortsuche ==")
n = lambda m: np.array(m.evalf(30).tolist(), dtype=float)
gens = {"B": n(B), "C": n(C), "D": n(D + Z),  # D~ = D + Z, Nachtrag der Vorab-Notiz
        "T": n(That), "U": n(U), "u": n(U.T)}
fn, ln_ = n(f)[:, 0], n(l)[:, 0]
E4n, Apn, Amn = n(E4), n(Ap), n(Am)
for name, g in gens.items():
    assert np.allclose(g.T @ g, np.eye(16), atol=1e-13), name
def r_num(Om):
    return (fn @ Om @ fn) * (ln_ @ Om @ ln_) + (fn @ Om @ ln_) * (ln_ @ Om @ fn)
TOL = 1e-9
MAXLEN = 5
target_gram = (Amn @ E4n).T @ (Amn @ E4n)
words = {"": np.eye(16)}
level = {"": np.eye(16)}
stats = collections.Counter()
half_e0, half_ne = [], []
absr_ne = collections.Counter()
absr_e0 = collections.Counter()
c1_ne, c1_e0 = [], []
for length in range(1, MAXLEN + 1):
    new = {}
    for w, m in level.items():
        for name, g in gens.items():
            new[w + name] = m @ g
    level = new
    for w, m in level.items():
        e_sum = w.count("U") - w.count("u")
        cls = "e0" if e_sum % 3 == 0 else "ne"
        r = r_num(m)
        stats[(length, cls)] += 1
        key = round(abs(r), 9)
        (absr_e0 if cls == "e0" else absr_ne)[key] += 1
        if abs(abs(r) - 0.5) < TOL:
            (half_e0 if cls == "e0" else half_ne).append((w, r))
        g2 = (Apn @ m @ E4n).T @ (Apn @ m @ E4n)
        if np.abs(g2 - target_gram).max() < TOL:
            (c1_e0 if cls == "e0" else c1_ne).append(w)
tot_e0 = sum(v for (ln2, c_), v in stats.items() if c_ == "e0")
tot_ne = sum(v for (ln2, c_), v in stats.items() if c_ == "ne")
print("Wörter Länge 1..%d: e = 0 mod 3: %d, e != 0 mod 3: %d" % (MAXLEN, tot_e0, tot_ne))
ufree = [x for x in half_e0 if "U" not in x[0] and "u" not in x[0]]
print("Treffer |r| = 1/2 mit e = 0 mod 3:", len(half_e0), "(davon U-frei: %d)" % len(ufree))
print("  kürzeste:", sorted(half_e0, key=lambda x: (len(x[0]), x[0]))[:8])
print("Treffer |r| = 1/2 mit e != 0 mod 3:", len(half_ne), "von", tot_ne, "Anteil %.6f" % (len(half_ne) / tot_ne))
print("  kürzeste:", sorted(half_ne, key=lambda x: (len(x[0]), x[0]))[:8])
def show(cnt, total, label):
    print("Verteilung |r| (%s), häufigste 12 Werte:" % label)
    for val, k_ in sorted(cnt.items(), key=lambda kv: -kv[1])[:12]:
        print("   |r| = %.9f : %d (%.4f)" % (val, k_, k_ / total))
    print("   verschiedene Werte:", len(cnt))
show(absr_ne, tot_ne, "e != 0 mod 3")
show(absr_e0, tot_e0, "e = 0 mod 3")
b_ok = len(half_e0) == 0
check("H620b: kein Wort mit e = 0 (mod 3) hat |r| = 1/2", b_ok)

print("== Teil c1 (blind): Wandrichtungen A- = k A+ Omega auf E4 ==")
print("Gram (A- E4)^T (A- E4) =", np.round(target_gram, 12).tolist())
print("Gram (A+ E4)^T (A+ E4) =", np.round((Apn @ E4n).T @ (Apn @ E4n), 12).tolist())
print("Wörter mit gleicher Gram-Matrix: e != 0 mod 3: %d, e = 0 mod 3: %d" % (len(c1_ne), len(c1_e0)))
print("  kürzeste e != 0:", sorted(c1_ne, key=lambda x: (len(x), x))[:8])
print("  kürzeste e = 0 :", sorted(c1_e0, key=lambda x: (len(x), x))[:8])
c1_ok = len(c1_ne) > 0 and len(c1_e0) == 0
check("H620c1: Wandtausch nur durch Wörter mit e != 0 (mod 3)", c1_ok)

print("== Kontrolle: 2000 Haar-Matrizen O(16), Saat 620 ==")
rng = np.random.default_rng(620)
hits = 0
vals = []
for _ in range(2000):
    q, rr = np.linalg.qr(rng.standard_normal((16, 16)))
    q = q * np.sign(np.diag(rr))
    v = abs(r_num(q)); vals.append(v)
    hits += abs(v - 0.5) < 1e-3
print("Anteil mit ||r| - 1/2| < 1e-3: %d von 2000; max |r| = %.4f, Median |r| = %.4f" % (hits, max(vals), float(np.median(vals))))

print("== Exakte Stichprobe (sympy) ==")
sg = {"B": B, "C": C, "D": D + Z, "T": That, "U": U, "u": U.T}
def word(w):
    m = I
    for ch in w:
        m = m * sg[ch]
    return m
sample = ["U", "u", "UU", "B", "C", "D", "T", "BU", "TU", "UT", "UTU"]
sample += [w for w, _ in sorted(half_e0, key=lambda x: (len(x[0]), x[0]))[:4]]
sample += [w for w, _ in sorted(half_ne, key=lambda x: (len(x[0]), x[0]))[:4]]
seen = []
for w in sample:
    if w in seen: continue
    seen.append(w)
    print("r(%s) = %s" % (w, s.nsimplify(r_exact(word(w)))))
print("PASS %d, FAIL %d" % (PASS, FAIL))
