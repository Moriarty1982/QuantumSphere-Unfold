"""k898: Test H621, Wandtiefe 1/2 ln 3 als Winkel (siehe Vorab_H621_Wandtiefe_als_Winkel.md).
Aufruf aus dem Projektstamm: python -B notes/research/wandtiefe_winkel_h621/k898_test_h621.py [MAXLEN]
Suchrahmen wie k894/k895; neue Buchstaben H = sqrt3 Z + Q, H' = Z + sqrt3 Q (Schub um die halbe Tiefe)."""
import sys, io, os, contextlib, collections, math
from pathlib import Path
import numpy as np
import sympy as s

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "notes/research/i9_sonden_hc"))
os.chdir(ROOT)
with contextlib.redirect_stdout(io.StringIO()):
    from hc_halo import I, K, T, D, B, P
    from i9_halo_frame import left
MAXLEN = int(sys.argv[1]) if len(sys.argv) > 1 else 3
C = s.diag(*([1] * 8 + [-1] * 8)); L = B * C; Z = K * K.T; Q = I - Z; J = Z - Q
G = -L / 2 - L * J; Dt_ = D + Z
Ap, Am = [K.T * L * (left(1) + j * left(2)) * G / s.sqrt(2) for j in (1, -1)]
SYM = collections.OrderedDict([
    ("B", B), ("C", C), ("D", Dt_), ("T", T / s.sqrt(15)),
    ("P", P), ("P'", I - P), ("Z", Z), ("Q", Q), ("C+", (I + C) / 2), ("C-", (I - C) / 2),
    ("D+", (I + Dt_) / 2), ("D-", (I - Dt_) / 2),
    ("N+", Ap.T * Ap), ("N-", Am.T * Am), ("X+-", Ap.T * Am), ("X-+", Am.T * Ap)])
WALL = ["N+", "N-", "X+-", "X-+"]
n = lambda m: np.array(s.Matrix(m).evalf(30).tolist(), dtype=float)
NUM = collections.OrderedDict((k, n(v)) for k, v in SYM.items())
Zn, Qn, Ln = NUM["Z"], NUM["Q"], n(L)
f = np.zeros(16); f[2] = f[9] = 1 / math.sqrt(2)
E0 = np.stack([f, Ln @ f], axis=1)
npass = nfail = 0
def check(name, ok):
    global npass, nfail
    npass += bool(ok); nfail += (not ok); print("  [%s] %s" % ("PASS" if ok else "FAIL", name))

def alternatives(gens, E, maxlen):
    seen, words, imgs = {}, [], []
    level = [((), E)]
    for length in range(0, maxlen + 1):
        if length:
            level = [(w + (g,), gens[g] @ m) for w, m in level for g in gens]
        nxt = []
        for w, m in level:
            nf, nl = m[:, 0] @ m[:, 0], m[:, 1] @ m[:, 1]
            if nf * nl + (m[:, 0] @ m[:, 1]) ** 2 < 1e-18: continue
            v = m / np.linalg.norm(m)
            i0 = np.flatnonzero(np.abs(v.ravel()) > 1e-9)[0]
            if v.ravel()[i0] < 0: v = -v
            key = tuple(np.round(v.ravel(), 8) + 0.0)
            if key not in seen:
                seen[key] = len(words); words.append(w); imgs.append(v); nxt.append((w, m))
        level = nxt
    return words, np.array(imgs)

def rot(deg):
    t = math.radians(deg); return np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])

def s_hits(imgs, deg):
    V = imgs.reshape(len(imgs), -1); VR = (imgs @ rot(deg)).reshape(len(imgs), -1); lst = []
    for a in range(0, len(V), 2000):
        g = np.abs(VR[a:a + 2000] @ V.T)
        ii, jj = np.nonzero(g > 1 - 1e-11)
        for i, j in zip(ii + a, jj):
            if i != j and min(np.abs(VR[i] - V[j]).max(), np.abs(VR[i] + V[j]).max()) < 1e-9: lst.append((i, j))
    return lst

def run(label, c, show=0):
    gens = collections.OrderedDict(NUM)
    if c is not None:
        gens["H"] = c * Zn + Qn; gens["H'"] = Zn + c * Qn
    words, imgs = alternatives(gens, E0, MAXLEN)
    angles = collections.OrderedDict([("60", 60.0), ("30", 30.0), ("45", 45.0), ("15", 15.0), ("75", 75.0)])
    if c is not None: angles["atan c"] = math.degrees(math.atan(c))
    res = collections.OrderedDict((k, s_hits(imgs, d)) for k, d in angles.items())
    h60 = res["60"]
    hasH = lambda w: ("H" in w) or ("H'" in w)
    hasW = lambda w: any(g in WALL for g in w)
    wallH = [(i, j) for i, j in h60 if (hasW(words[i]) or hasW(words[j])) and (hasH(words[i]) or hasH(words[j]))]
    empt = [(i, j) for i, j in h60 if words[i] == () and hasH(words[j])]
    print("%-22s Altern. %6d | %s | 60 mit Wand und H: %d | 60 gegen leeres Wort: %d" % (
        label, len(words), "  ".join("%s: %d" % (k, len(v)) for k, v in res.items()), len(wallH), len(empt)))
    if show and h60:
        lst = sorted(h60, key=lambda ij: (len(words[ij[0]]) + len(words[ij[1]]), words[ij[0]], words[ij[1]]))
        for i, j in lst[:show]: print("      W1 = %s || W2 = %s" % ("·".join(words[i]) or "1", "·".join(words[j]) or "1"))
        print("      Buchstaben in 60-Treffern:", dict(collections.Counter(g for i, j in lst for g in set(words[i]) | set(words[j])).most_common(20)))
        print("      60-Treffer ohne Wand-Buchstaben: %d von %d" % (sum(1 for i, j in lst if not (hasW(words[i]) or hasW(words[j]))), len(lst)))
        for i, j in sorted(wallH, key=lambda ij: (len(words[ij[0]]) + len(words[ij[1]]), words[ij[0]], words[ij[1]]))[:show]:
            print("      Wand+H: W1 = %s || W2 = %s" % ("·".join(words[i]) or "1", "·".join(words[j]) or "1"))
    return len(words), len(h60), len(wallH), len(empt), len(res.get("atan c", []))

print("== k898 Test H621, MAXLEN = %d ==" % MAXLEN)
print("-- Teil a (nicht blind, exakt) --")
d = s.log(3) / 2; O = -L * J; Hs = s.sqrt(3) * Z + Q
check("a1 O = -L(Z-Q) orthogonal", (O * O.T - I).is_zero_matrix)
check("a1 G = O (3Z+Q)/2", (G - O * (3 * Z + Q) / 2).is_zero_matrix)
check("a1 |G| = (sqrt3/2) exp(dJ)", s.simplify((3 * Z + Q) / 2 - s.sqrt(3) / 2 * (s.cosh(d) * I + s.sinh(d) * J)).is_zero_matrix)
check("a1 H^2 = 2|G|, H = 3^(1/4) exp((d/2)J)", (Hs * Hs - (3 * Z + Q)).is_zero_matrix and
      s.simplify((Hs - 3 ** s.Rational(1, 4) * (s.cosh(d / 2) * I + s.sinh(d / 2) * J)).applyfunc(lambda x: s.nsimplify(s.N(x, 40), tolerance=1e-30))).is_zero_matrix)
check("a2 tanh d = 1/2, sech d = sqrt3/2, cos 60 = tanh d", s.simplify(s.tanh(d).rewrite(s.exp) - s.Rational(1, 2)) == 0 and
      s.simplify(s.sech(d).rewrite(s.exp) - s.sqrt(3) / 2) == 0 and s.cos(s.pi / 3) == s.Rational(1, 2))
v = s.zeros(16, 1); v[0] = v[2] = 1 / s.sqrt(2); hv = Hs * v; hv = hv / s.sqrt(hv.dot(hv))
check("a3 H auf (e0+e2)/sqrt2: Ueberlappungen sqrt3/2 (Kern) und 1/2 (Schale)", s.simplify(hv[0] - s.sqrt(3) / 2) == 0 and s.simplify(hv[2] - s.Rational(1, 2)) == 0)
print("     Wert a3: Kern %s, Schale %s" % (s.simplify(hv[0]), s.simplify(hv[2])))

print("-- Teil b (blind): Suche --")
r0 = run("Bestand allein", None)
rH = run("c = sqrt3 (H621)", math.sqrt(3), show=12)
ctrl = collections.OrderedDict((lab, run("Kontrolle c = %s" % lab, c, show=4)) for lab, c in (("sqrt2", math.sqrt(2)), ("2", 2.0), ("sqrt5", math.sqrt(5)), ("3", 3.0)))
c60 = sum(v[1] for v in ctrl.values())
print("Zusammenfassung: Alternativen (c=sqrt3) %d; 60-Treffer %d; mit Wand und H %d; gegen leeres Wort %d; 60-Treffer in Kontrollen zusammen %d" % (rH[0], rH[1], rH[2], rH[3], c60))
print("Positivkontrolle atan c: " + "; ".join("%s: %d" % (k, v[4]) for k, v in ctrl.items()) + "; sqrt3: %d" % rH[4])
check("b1 60-Treffer mit Wand und H vorhanden und keine Kontrolle mit 60", rH[2] > 0 and c60 == 0)
check("b2 U-freies Wort wirkt auf dem Paar als Drehung um 60/120", rH[3] > 0)
print("PASS %d, FAIL %d" % (npass, nfail))
