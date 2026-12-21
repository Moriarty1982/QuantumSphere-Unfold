"""k895 Stufe B und Nachtrag: Suche mit Spektralprojektoren als neuen Buchstaben (siehe Festschreibung_k895_Suchlauf.md).
Aufruf aus dem Projektstamm: python -B notes/research/schliessung_suche_mehr_bausteine_2026_12_21/k895b_suche.py [MAXLEN]
Stufe B nach Festschreibung nutzt nur Buchstaben zu m = 3. Die Läufe mit anderen m und mit Kombinationen sind
Kontrolle 2 bzw. (Kombinationen) ein Nachtrag nach Blick auf Stufe A."""
import sys, io, os, contextlib, collections, json, math, re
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
MAXLEN = int(sys.argv[1]) if len(sys.argv) > 1 else 3
CAP = 24
C = s.diag(*([1] * 8 + [-1] * 8)); L = B * C; Z = K * K.T; Q = I - Z
G = -L / 2 - L * (Z - Q); Dt_ = D + Z
Ap, Am = [K.T * L * (left(1) + j * left(2)) * G / s.sqrt(2) for j in (1, -1)]
SYM = collections.OrderedDict([
    ("B", B), ("C", C), ("D", Dt_), ("T", T / s.sqrt(15)),
    ("P", P), ("P'", I - P), ("Z", Z), ("Q", Q), ("C+", (I + C) / 2), ("C-", (I - C) / 2),
    ("D+", (I + Dt_) / 2), ("D-", (I - Dt_) / 2),
    ("N+", Ap.T * Ap), ("N-", Am.T * Am), ("X+-", Ap.T * Am), ("X-+", Am.T * Ap)])
WALL = ["N+", "N-", "X+-", "X-+"]
n = lambda m: np.array(s.Matrix(m).evalf(30).tolist(), dtype=float)
NUM = collections.OrderedDict((k, n(v)) for k, v in SYM.items())
Ln, Gn = n(L), n(G)
def pair(a=2, b=9):
    f = np.zeros(16); f[a] = f[b] = 1 / math.sqrt(2)
    return np.stack([f, Ln @ f], axis=1)
E0 = pair()
ANGLES = collections.OrderedDict([("60", 60.0), ("30", 30.0), ("45", 45.0), ("36", 36.0), ("72", 72.0), ("15", 15.0),
    ("75", 75.0), ("acos1/3", math.degrees(math.acos(1 / 3))), ("acos1/4", math.degrees(math.acos(1 / 4))), ("360/7", 360.0 / 7)])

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
        level = nxt      # gleiches Bild bis auf Faktor gibt gleiche Verlängerungen: nur ein Vertreter wird verlängert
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

def new_letters(cands, ms):
    """Spektralprojektoren Pi und Spiegelungen 2 Pi - 1 zu den Kandidaten mit m in ms, kürzeste Herkunft zuerst."""
    out, keys, total, per = collections.OrderedDict(), set(), 0, collections.defaultdict(list)
    x = s.symbols("x")
    for o in sorted((o for o in cands if o["m"] in ms), key=lambda o: (len(o["word"]), ms.index(o["m"]))):
        S = np.array(o["S"], dtype=float)
        ev, U = np.linalg.eigh(S)
        roots = [complex(r) for r in s.Poly(s.sympify(o["factor"]), x).nroots(n=30)]
        for r_i, r in enumerate(sorted(roots, key=lambda z: z.real)):
            sel = np.abs(ev - r.real) < 1e-7 * max(1, abs(r.real))
            if abs(r.imag) > 1e-9 or not sel.any(): continue
            Pi = U[:, sel] @ U[:, sel].T
            for tag, M in (("Π", Pi), ("σ", 2 * Pi - np.eye(16))):
                key = tuple(np.round(M.ravel(), 8) + 0.0)
                if key in keys: continue
                keys.add(key); total += 1
                per[o["m"]].append(("%s[%s|%s|m%d|%d]" % (tag, "·".join(o["word"]), o["kind"], o["m"], r_i), M))
    share = CAP // max(1, len(ms))          # bei mehreren m gleiche Anteile an den höchstens 24 Buchstaben
    for m in ms:
        for name, M in per[m][:share]: out[name] = M
    return out, total

def describe(name, M):
    comm = np.abs(M @ Gn - Gn @ M).max()
    R = np.linalg.lstsq(E0, M @ E0, rcond=None)[0]
    res = np.abs(E0 @ R - M @ E0).max()
    info = "vertauscht mit G: %s" % ("ja" if comm < 1e-9 else "nein")
    if res < 1e-9:
        sc = math.sqrt(abs(np.linalg.det(R))) if abs(np.linalg.det(R)) > 1e-12 else 0
        if sc and np.abs(R.T @ R - sc * sc * np.eye(2)).max() < 1e-9:
            ang = math.degrees(math.atan2(R[1, 0], R[0, 0])); info += ", auf (f,l): Drehung/Spiegelung %.4f°" % ang
        else: info += ", lässt Ebene (f,l) fest, keine Drehung"
    else: info += ", führt aus der Ebene (f,l)"
    return info

def run(label, gens, E=E0, maxlen=MAXLEN, show=0, newnames=()):
    words, imgs = alternatives(gens, E, maxlen)
    res = collections.OrderedDict((k, s_hits(imgs, d)) for k, d in ANGLES.items())
    print("%-40s Buchst. %2d Altern. %6d | %s" % (label, len(gens), len(words), "  ".join("%s: %d" % (k, len(v)) for k, v in res.items())))
    if show and res["60"]:
        lst = sorted(res["60"], key=lambda ij: (len(words[ij[0]]) + len(words[ij[1]]), words[ij[0]], words[ij[1]]))
        for i, j in lst[:show]:
            print("      W1 = %s || W2 = %s" % ("·".join(words[i]) or "1", "·".join(words[j]) or "1"))
        lc = collections.Counter(g for i, j in lst for g in set(words[i]) | set(words[j]))
        print("      Buchstaben in Treffern:", dict(lc.most_common(30)))
        if newnames:
            wall = sum(1 for i, j in lst if any(g in WALL for g in words[i] + words[j]))
            print("      Treffer mit Wand-Buchstaben: %d von %d" % (wall, len(lst)))
    return words, imgs, res

cands = json.load(open(HERE / "k895a_kandidaten.json"))
print("== k895 Stufe B, MAXLEN = %d ==" % MAXLEN)
print("Kandidaten je m aus Stufe A:", dict(collections.Counter(o["m"] for o in cands)))
L3, tot3 = new_letters(cands, [3])
print("-- Stufe B nach Festschreibung: neue Buchstaben zu m = 3: %d --" % tot3)
if not L3: print("   keine Buchstaben, die sqrt3 tragen: die festgeschriebene Suche ist leer (kein Kandidat).")
run("Bestand allein (wie k894)", NUM)

print("-- Kontrolle 2 / Nachtrag: Buchstaben zu anderen m und zu Kombinationen --")
sets = [[2], [6], [15], [105], [2, 6], [2, 15], [2, 105], [6, 15], [6, 105], [15, 105], [2, 6, 15]]
keep = {}
for ms in sets:
    NL, tot = new_letters(cands, ms)
    g = collections.OrderedDict(NUM); g.update(NL)
    w_, i_, r_ = run("m = %s (%d neu, %d gesucht)" % (ms, tot, len(NL)), g, show=12, newnames=list(NL))
    keep[tuple(ms)] = (NL, r_)
for ms in ([6], [2, 6]):
    NL = keep[tuple(ms)][0]
    if keep[tuple(ms)][1]["60"]:
        print("-- Buchstaben zu m = %s --" % ms)
        for k_, M in NL.items(): print("   %-34s Rang %2d  %s" % (k_, int(round(np.trace(M if k_[0] == "Π" else (M + np.eye(16)) / 2))), describe(k_, M)))
        print("-- Abbau und andere Paare für m = %s --" % ms)
        g = collections.OrderedDict(NUM); g.update(NL)
        run("ohne Wand", collections.OrderedDict((k, v) for k, v in g.items() if k not in WALL))
        run("ohne T", collections.OrderedDict((k, v) for k, v in g.items() if k != "T"))
        run("nur neue Buchstaben", NL)
        c = 0
        for a in range(1, 8):
            for b in range(9, 16):
                w_, im_ = alternatives(g, pair(a, b), min(MAXLEN, 2))
                c += bool(s_hits(im_, 60.0))
        print("   andere Paare (Länge <= 2) mit 60-Treffern: %d von 49" % c)
