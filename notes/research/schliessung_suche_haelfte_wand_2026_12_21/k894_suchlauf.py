"""k894: Suchlauf nach einer Schließung "Hälfte an der Wand" (Erkundung, siehe Festschreibung_k894_Suchlauf.md).
Aufruf aus dem Projektstamm: python -B notes/research/schliessung_suche_haelfte_wand_2026_12_21/k894_suchlauf.py [MAXLEN]
Wörter: Matrixprodukt von links nach rechts, der rechte Buchstabe wirkt zuerst auf (f, l)."""
import sys, io, os, contextlib, itertools, collections, math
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
C = s.diag(*([1] * 8 + [-1] * 8)); L = B * C; Z = K * K.T; Q = I - Z
G = -L / 2 - L * (Z - Q); Dt_ = D + Z
Ap, Am = [K.T * L * (left(1) + j * left(2)) * G / s.sqrt(2) for j in (1, -1)]
SYM = collections.OrderedDict([
    ("B", B), ("C", C), ("D", Dt_), ("T", T / s.sqrt(15)),
    ("P", P), ("P'", I - P), ("Z", Z), ("Q", Q), ("C+", (I + C) / 2), ("C-", (I - C) / 2),
    ("D+", (I + Dt_) / 2), ("D-", (I - Dt_) / 2),
    ("N+", Ap.T * Ap), ("N-", Am.T * Am), ("X+-", Ap.T * Am), ("X-+", Am.T * Ap)])
ORTH, PROJ, WALL = ["B", "C", "D", "T"], ["P", "P'", "Z", "Q", "C+", "C-", "D+", "D-"], ["N+", "N-", "X+-", "X-+"]
n = lambda m: np.array(s.Matrix(m).evalf(30).tolist(), dtype=float)
NUM = {k: n(v) for k, v in SYM.items()}
Ln = n(L)
def pair(a=2, b=9):
    f = np.zeros(16); f[a] = f[b] = 1 / math.sqrt(2)
    return np.stack([f, Ln @ f], axis=1)          # 16 x 2, Spalten f, l
ANGLES = collections.OrderedDict([("60/120 (Ziel S)", 60.0), ("30/150", 30.0), ("45/135", 45.0), ("36/144", 36.0),
    ("72/108", 72.0), ("15/165", 15.0), ("75/105", 75.0), ("arccos 1/3", math.degrees(math.acos(1 / 3))),
    ("arccos 1/4", math.degrees(math.acos(1 / 4))), ("360/7", 360.0 / 7)])
RVALS = collections.OrderedDict([("1/2 (Ziel W)", .5), ("1/5", .2), ("1/4", .25), ("1/3", 1 / 3), ("2/5", .4), ("3/5", .6),
    ("2/3", 2 / 3), ("3/4", .75), ("1/sqrt2", 1 / math.sqrt(2)), ("sqrt3/2", math.sqrt(3) / 2), ("(sqrt5-1)/4", (math.sqrt(5) - 1) / 4)])

def alternatives(gens, E, maxlen):
    """Wörter bis maxlen, nach Bild (W f, W l) bis auf Faktor entdoppelt. Rückgabe: Wortliste, Bilder (N x 16 x 2, normiert)."""
    seen, words, imgs = {}, [], []
    level = [((), E)]
    for length in range(0, maxlen + 1):
        if length:
            level = [(w + (g,), gens[g] @ m) for w, m in level for g in gens]   # neuer Buchstabe links: wirkt zuletzt
        for w, m in level:
            nf, nl = m[:, 0] @ m[:, 0], m[:, 1] @ m[:, 1]
            if nf * nl + (m[:, 0] @ m[:, 1]) ** 2 < 1e-18:
                continue
            v = m / np.linalg.norm(m)
            i0 = np.flatnonzero(np.abs(v.ravel()) > 1e-9)[0]
            if v.ravel()[i0] < 0: v = -v
            key = tuple(np.round(v.ravel(), 8) + 0.0)
            if key not in seen:
                seen[key] = len(words); words.append(w); imgs.append(v)
    return words, np.array(imgs)

def rot(deg):
    t = math.radians(deg); return np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])

def s_hits(imgs, deg, want_list=False):
    """geordnete Paare (i, j), i != j, mit img_j = +-img_i R(deg)."""
    V = imgs.reshape(len(imgs), -1)
    VR = (imgs @ rot(deg)).reshape(len(imgs), -1)
    cnt, lst = 0, []
    for a in range(0, len(V), 2000):
        g = np.abs(VR[a:a + 2000] @ V.T)
        ii, jj = np.nonzero(g > 1 - 1e-11)
        for i, j in zip(ii + a, jj):
            if i != j and min(np.abs(VR[i] - V[j]).max(), np.abs(VR[i] + V[j]).max()) < 1e-9:
                cnt += 1
                if want_list: lst.append((i, j))
    return (cnt, lst) if want_list else cnt

def w_counts(imgs):
    F, Lm = imgs[:, :, 0], imgs[:, :, 1]
    nrm = np.einsum("ij,ij->i", F, F) * np.einsum("ij,ij->i", Lm, Lm) + np.einsum("ij,ij->i", F, Lm) ** 2
    out = collections.Counter(); dist = collections.Counter()
    for a in range(0, len(F), 1500):
        sl = slice(a, a + 1500)
        r = (F[sl] @ F.T) * (Lm[sl] @ Lm.T) + (F[sl] @ Lm.T) * (Lm[sl] @ F.T)
        r = np.abs(r) / np.sqrt(nrm[sl, None] * nrm[None, :])
        iu = np.arange(a, min(a + 1500, len(F)))[:, None] < np.arange(len(F))[None, :]
        for name, t in RVALS.items():
            out[name] += int((np.abs(r - t) < 1e-9)[iu].sum())
        vals, c = np.unique(np.round(r[iu], 9), return_counts=True)
        for v_, c_ in zip(vals, c): dist[v_] += int(c_)
    return out, dist

def wstr(w): return "·".join(w) if w else "1"

def run(label, gens, E, maxlen, full=False):
    words, imgs = alternatives(gens, E, maxlen)
    res = collections.OrderedDict((name, s_hits(imgs, deg)) for name, deg in ANGLES.items())
    print("%-34s Alternativen %5d | S: %s" % (label, len(words), "  ".join("%s: %d" % kv for kv in res.items())))
    if full:
        wc, dist = w_counts(imgs)
        npairs = len(words) * (len(words) - 1) // 2
        print("   Paare %d | W: %s" % (npairs, "  ".join("%s: %d" % kv for kv in wc.items())))
        print("   häufigste |r12|: " + ", ".join("%.6f (%d)" % kv for kv in sorted(dist.items(), key=lambda kv: -kv[1])[:14]))
    return words, imgs, res

print("== k894 Suchlauf, MAXLEN = %d, Buchstaben: %s ==" % (MAXLEN, " ".join(SYM)))
E0 = pair()
print("-- Bestandslauf --")
words, imgs, res = run("Bestand (16 Buchstaben)", NUM, E0, MAXLEN, full=True)

print("-- Kandidaten Ziel S (60/120), kürzeste zuerst --")
_, lst = s_hits(imgs, 60.0, want_list=True)
lst.sort(key=lambda ij: (len(words[ij[0]]) + len(words[ij[1]]), max(len(words[ij[0]]), len(words[ij[1]])), wstr(words[ij[0]]), wstr(words[ij[1]])))
for i, j in lst[:40]:
    print("   W1 = %-14s W2 = %-14s (W2 = +-W1 R(60) auf (f,l))" % (wstr(words[i]), wstr(words[j])))
print("   Treffer gesamt (geordnet):", len(lst))
if lst:
    lc = collections.Counter(g for i, j in lst for g in set(words[i]) | set(words[j]))
    print("   Buchstabe kommt in so vielen Treffern vor:", dict(lc.most_common()))
    tl = collections.Counter(len(words[i]) + len(words[j]) for i, j in lst)
    print("   Treffer nach Gesamtlänge:", dict(sorted(tl.items())))
    need = [g for g in SYM if all(g in words[i] or g in words[j] for i, j in lst)]
    print("   in jedem Treffer enthalten:", need)
print("-- Geschwister 30/150, kürzeste 10 --")
_, l30 = s_hits(imgs, 30.0, want_list=True)
l30.sort(key=lambda ij: (len(words[ij[0]]) + len(words[ij[1]]), wstr(words[ij[0]]), wstr(words[ij[1]])))
for i, j in l30[:10]:
    print("   W1 = %-14s W2 = %-14s" % (wstr(words[i]), wstr(words[j])))

print("-- Kontrolle 5: Abbau --")
sub = lambda names: collections.OrderedDict((k, NUM[k]) for k in names)
run("ohne T", sub([k for k in SYM if k != "T"]), E0, MAXLEN)
run("ohne Wand", sub(ORTH + PROJ), E0, MAXLEN)
run("ohne Projektoren", sub(ORTH + WALL), E0, MAXLEN)
run("nur orthogonal", sub(ORTH), E0, MAXLEN)
run("nur T + Projektoren", sub(["T"] + PROJ), E0, MAXLEN)
run("nur T + Wand", sub(["T"] + WALL), E0, MAXLEN)

print("-- Kontrolle 3: T durch Haar-Matrix ersetzt --")
for seed in range(894, 899):
    rng = np.random.default_rng(seed)
    q, rr = np.linalg.qr(rng.standard_normal((16, 16))); q = q * np.sign(np.diag(rr))
    g = dict(NUM); g["T"] = q
    run("Haar statt T, Saat %d" % seed, g, E0, MAXLEN)

print("-- Kontrolle 4: andere Paare f' = (e_a + e_b)/sqrt2 --")
tab = collections.Counter(); per = []
for a in range(1, 8):
    for b in range(9, 16):
        w_, im_ = alternatives(NUM, pair(a, b), MAXLEN)
        c60, c30, c45 = s_hits(im_, 60.0), s_hits(im_, 30.0), s_hits(im_, 45.0)
        per.append(((a, b), len(w_), c60, c30, c45))
for p_ in per: print("   (a,b) = %s  Alternativen %5d  60: %d  30: %d  45: %d" % p_)
print("   Paare mit 60-Treffern: %d von 49" % sum(1 for p_ in per if p_[2] > 0))
