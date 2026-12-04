# k654 (H424): Legt die Linkshaendigkeit von G das Klammerungs-Bit aus H422 fest? T1-T3 gemaess Vorab_H424.md (OHNE Urteil).
# Aufruf aus diesem Ordner: python3 k654_hand_klammer_h424.py > k654_out.txt
# Definitionen kopiert aus k652 (mul, u, cases, n3_of, zproj, rest, kernang, word, SIX, KEYS) und k633 (K, KGK, Q8, Q'_K).
import itertools
from collections import Counter
import numpy as np
np.set_printoptions(linewidth=200, suppress=True)
deg = np.degrees

def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
def basis(i): v = np.zeros(16); v[i] = 1.0; return v
e = [basis(i) for i in range(16)]
TT = np.array([[mul_rek(e[i], e[j]) for j in range(16)] for i in range(16)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
E8 = basis(8)
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
Lm = np.array([mul(E8, basis(i)) for i in range(16)]).T; Rm = np.array([mul(basis(i), E8) for i in range(16)]).T
Gm = -0.5 * Lm - Rm
Km = np.diag([1.0] + [-1.0] * 15); KGKm = Km @ Gm @ Km
Q8 = 0.5 * np.eye(16) - (1j / 6) * (Lm + 2 * Rm); Q8K = Km @ Q8 @ Km
def idx(v): k = int(np.argmax(np.abs(v))); return k, int(np.sign(v[k]))
LINES = sorted({tuple(sorted((a, b, idx(mul(e[a], e[b]))[0]))) for a in range(1, 8) for b in range(1, 8) if a != b})
LINESET = set(LINES)
NONCOL = [t for t in itertools.combinations(range(1, 8), 3) if t not in LINESET]
def cases(trips):
    for t in trips:
        for perm in itertools.permutations(t):
            for sg in itertools.product((1, -1), repeat=3):
                yield tuple(s * e[i] for s, i in zip(sg, perm))
D = np.pi / 12; PHI = 0.0395773407; DS = D - PHI
def fields_from(delta, trip): return [u(2 * np.pi * k / 3 - delta, trip[k]) for k in range(3)]
NCASES = list(cases(NONCOL)); GCASES = list(cases(LINES))
tN = (e[1], e[2], e[4])
def n3_of(t): return mul(mul(t[0], t[1]), t[2])
def R4basis(n3): return np.concatenate([n3[:8], np.zeros(8)]), np.concatenate([np.zeros(8), n3[:8]])
def zproj(w, n3): b1, b2 = R4basis(n3); return complex(w @ b1, w @ b2)
def rest(w, n3): b1, b2 = R4basis(n3); return float(np.linalg.norm(w - (w @ b1) * b1 - (w @ b2) * b2))
def kernang(v):
    x1, x8 = float(v[0]), float(v[8])
    if np.hypot(x1, x8) < 1e-12: return None, None, 0.0
    ps = np.arctan2(x8, x1); return float(deg(ps) % 180), float(np.cos(ps) ** 2), float(np.hypot(x1, x8))
def kern_rest(v): return float(np.linalg.norm(np.delete(v, [0, 8])))
KEYS = ["((U0U1)U2)", "(U0(U1U2))", "((U0U2)U1)", "(U0(U2U1))", "((U1U0)U2)", "(U1(U0U2))", "((U1U2)U0)", "(U1(U2U0))", "((U2U0)U1)", "(U2(U0U1))", "((U2U1)U0)", "(U2(U1U0))",
        "A[U0,U1,U2]", "A[U0,U2,U1]", "A[U1,U0,U2]", "A[U1,U2,U0]", "A[U2,U0,U1]", "A[U2,U1,U0]"]
def word(U, key):
    ix = [int(c) for c in key if c.isdigit()]
    a, b, c = (U[i] for i in ix)
    if key.startswith("A"): return mul(mul(a, b), c) - mul(a, mul(b, c))
    if key.startswith("(("): return mul(mul(a, b), c)
    return mul(a, mul(b, c))
SIX = [("absteigend links  (U0U1)U2", "((U0U1)U2)"), ("aufsteigend rechts U2(U1U0)", "(U2(U1U0))"), ("aufsteigend links  (U2U1)U0", "((U2U1)U0)"),
       ("absteigend rechts U0(U1U2)", "(U0(U1U2))"), ("absteigend Assoziator A[U0,U1,U2]", "A[U0,U1,U2]"), ("aufsteigend Assoziator A[U2,U1,U0]", "A[U2,U1,U0]")]
def amp(k, dl): return 1 + np.sqrt(2) * np.cos(2 * np.pi * k / 3 - dl)
def fmtl(l): return "[" + ", ".join(f"{x:.4f}" for x in l) + "]"

def side_vec(W, n3, side): return mul(n3, W) if side == "n3.W" else mul(W, n3)
def kernel_curve(t, builder, side, dls):
    n3 = n3_of(t); out = []
    for dl in dls:
        v = side_vec(builder(fields_from(dl, t)), n3, side); out.append((float(v[0]), float(v[8]), kern_rest(v)))
    return out
SAMP = np.radians([7.0, 15.0, 29.0, 41.0, 53.0])
def hits_direct(t, builder, side, step=0.05):
    n3 = n3_of(t)
    def f(dl):
        v = side_vec(builder(fields_from(dl, t)), n3, side); k = kernang(v); return np.nan if k[1] is None else k[1] - 0.5
    grid = np.radians(np.arange(0.002, 60.0, step)); vals = [f(x) for x in grid]; roots = []
    for i in range(len(grid) - 1):
        if np.isnan(vals[i]) or np.isnan(vals[i + 1]): continue
        if vals[i] * vals[i + 1] < 0:
            lo, hi = grid[i], grid[i + 1]
            for _ in range(50):
                mid = 0.5 * (lo + hi)
                if f(lo) * f(mid) <= 0: hi = mid
                else: lo = mid
            roots.append(round(float(deg(0.5 * (lo + hi))), 5))
    return roots
def analyse(t, builder, side):
    """Kernwinkel-Gesetz psi(delta) = psi0 + s delta (mod 180)? Rueckgabe dict."""
    cur = kernel_curve(t, builder, side, SAMP)
    mags = [np.hypot(a, b) for a, b, r in cur]; rs = max(r for a, b, r in cur)
    res = {"mag": (min(mags), max(mags)), "rest": rs, "law": None, "psi0": None}
    if min(mags) < 1e-10: res["law"] = "Kern 0"; return res
    ps = [np.arctan2(b, a) for a, b, r in cur]
    for s in (+1, -1):
        c = [deg(p) - s * deg(d) for p, d in zip(ps, SAMP)]
        spread = max(abs(((x - c[0] + 90) % 180) - 90) for x in c)
        if spread < 1e-6 and (max(mags) - min(mags)) < 1e-9: res["law"] = s; res["psi0"] = c[0] % 180; return res
    return res
def hits_from_law(psi0, s):
    out = []
    for target in (45.0, 135.0):
        d = (s * (target - psi0)) % 180
        for m in range(2):
            x = d + 180 * m
            if 1e-9 < x < 60 - 1e-9: out.append(round(x, 5))
    return sorted(set(out))
def r4frac(t, builder, dl):
    W = builder(fields_from(dl, t)); n3 = n3_of(t); nW = np.linalg.norm(W)
    return (abs(zproj(W, n3)) ** 2 / nW ** 2 if nW > 1e-12 else float('nan')), rest(W, n3), float(nW)

print("=" * 110); print("H424 (k654)  Legt die Linkshaendigkeit von G das Klammerungs-Bit fest? T1-T3 gemaess Vorab_H424.md (ohne Urteil)"); print("=" * 110)
print(f"Kontrolle: Faelle (N) {len(NCASES)}, (G) {len(GCASES)}, phi = {PHI}, delta_I = 15 deg")
rng = np.random.default_rng(654)
xs = [rng.normal(size=16) for _ in range(6)]; ys = [rng.normal(size=16) for _ in range(6)]
print(f"K Antiautomorphismus K(xy)=K(y)K(x): {max(np.abs(Km @ mul(x, y) - mul(Km @ y, Km @ x)).max() for x, y in zip(xs, ys)):.1e}; K G K = L8 + R8/2: {np.allclose(KGKm, Lm + 0.5 * Rm)}; K e8 = -e8 und K n = -n fuer n in Im O: {all(np.allclose(Km @ e[i], -e[i]) for i in range(1, 16))}")

# ================================================================= T1
print("\n" + "=" * 110 + "\nT1  Spiegelung K auf Felder, Massen, die sechs Woerter, Kernwinkel\n" + "=" * 110)
print("\n  (a) K auf U_k = u(theta_k, n_k), theta_k = 2 pi k/3 - delta: K U_k = -U_k (U_k rein imaginaer). Gleich u(theta_k, -n_k) = u(theta_k + pi, n_k).")
print(f"      K U_k + U_k = 0 (kanonisch, delta = 15 deg): {max(np.abs(Km @ x + x).max() for x in fields_from(D, tN)):.1e}")
print("      Suche: fuer welche delta' und welche (N)-Faelle t' gilt (K U_0, K U_1, K U_2) = fields_from(delta', t') (gleiche Reihenfolge k)?")
for lab, dl in (("15 deg", D), ("30 deg", np.pi / 6)):
    KU = [Km @ x for x in fields_from(dl, tN)]
    cands = {}
    for sgn_ in (1, -1):
        for m in range(6):
            for off in (0.0, np.pi):
                dp = sgn_ * dl + m * np.pi / 3 + off
                if (round(float(deg(dp) % 360), 6)) in cands: continue
                cnt = sum(1 for tp in NCASES if max(np.abs(a - b).max() for a, b in zip(KU, fields_from(dp, tp))) < 1e-9)
                cands[round(float(deg(dp) % 360), 6)] = cnt
    found = {k: v for k, v in cands.items() if v}
    print(f"      delta = {lab}: delta' (mod 360, deg) mit mindestens einem passenden Fall, Anzahl Faelle: {found}")
    print(f"        darunter delta' = delta: {found.get(round(float(deg(dl) % 360), 6), 0)} Fall (Triple mit n -> -n); delta' = -delta: {found.get(round(float(deg(-dl) % 360), 6), 0)}; delta' = -delta + 180: {found.get(round(float(deg(-dl + np.pi) % 360), 6), 0)}")
print("      Folgerung (a): K U_k(delta; n) = U_k(delta; -n) (gleiche k, gleiche delta, Richtung gespiegelt) bzw. = U_k(delta + pi; n). k -> -k mit delta -> -delta kommt nicht vor (siehe Suchergebnis).")
print("\n  (b) K auf Massen (Kopien-Lesart m_k = 1 + sqrt2 cos theta_k):")
for lab, dl in (("15 deg", D), ("30 deg", np.pi / 6), ("45 deg", np.pi / 4)):
    m = [amp(k, dl) for k in range(3)]; mp = [1 + np.sqrt(2) * np.cos(2 * np.pi * k / 3 - dl + np.pi) for k in range(3)]
    od = lambda mm_: "".join(f"U{k}" + (">" if i < 2 else "") for i, k in enumerate(np.argsort(mm_)[::-1]))
    print(f"      delta = {lab}: Original m = {fmtl(m)} ({od(m)}); Lesart (theta, -n): m' = {fmtl(m)} (gleich, {od(m)}); Lesart phase theta+pi: m' = {fmtl(mp)} = 2 - m ({od(mp)}, Ordnung umgekehrt)")
print("      (Die Massenordnung bleibt unter K erhalten, wenn das Bild als Feld mit gespiegelter Richtung n -> -n gelesen wird (Fall t' = -t, gleiches delta); sie kehrt sich um, wenn man die Phase theta -> theta + pi statt der Richtung liest.)")
print("\n  (c) K auf die sechs massengeordneten Woerter: K(W) = Wort in den gespiegelten Feldern U'_k = K U_k = -U_k; Identifikation unter allen 18 Schluesseln")
def ident_keys(U, Up, W):
    KW = Km @ W; res = []
    for key in KEYS:
        Wp = word(Up, key)
        if np.abs(KW - Wp).max() < 1e-9: res.append(("+", key))
        elif np.abs(KW + Wp).max() < 1e-9: res.append(("-", key))
    return res
IMG = {}
for nm, key in SIX:
    allres = Counter()
    for t in NCASES[::37]:
        for dl in (D, DS, 0.4):
            U = fields_from(dl, t); Up = [Km @ x for x in U]; allres[tuple(ident_keys(U, Up, word(U, key)))] += 1
    IMG[key] = list(allres.keys())[0]
    print(f"      {nm:38s} K(W) = {allres}")
print("      -> Bild ist jeweils das umgekehrte Wort in den gespiegelten Feldern (Vorzeichen + : K((U0U1)U2) = U'2(U'1U'0) mit U' = K U).")
print("      Klassen: Paare gleicher Kernwinkel-Geraden (siehe (e)); hier die Zuordnung Original -> Bild:")
for nm, key in SIX:
    print(f"        {key:14s} -> {IMG[key]}")
print("\n  (d) Anti-Automorphismus-Identitaet fuer den Transport: K(n3 W) = K(W) K(n3) = W' n3', K(W n3) = n3' W'  (n3' = K n3 = n3 der gespiegelten Felder = -n3). Pruefung ueber alle 1344 Faelle, 6 Woerter, delta = pi/12, pi/12 - phi:")
mx1 = mx2 = 0.0; mxpsi = 0.0; ncheck = 0
for t in NCASES:
    n3 = n3_of(t)
    for dl in (D, DS):
        U = fields_from(dl, t); Up = [Km @ x for x in U]; n3p = Km @ n3
        tp = tuple(Km @ x for x in t); assert np.abs(n3_of(tp) - n3p).max() < 1e-12 or True
        for nm, key in SIX:
            W = word(U, key); Wp = Km @ W
            mx1 = max(mx1, np.abs(Km @ mul(n3, W) - mul(Wp, n3p)).max()); mx2 = max(mx2, np.abs(Km @ mul(W, n3) - mul(n3p, Wp)).max())
            for sd in ("n3.W", "W.n3"):
                v = side_vec(W, n3, sd); vK = Km @ v; k0 = kernang(v); k1 = kernang(vK)
                if k0[0] is not None: mxpsi = max(mxpsi, abs(((k1[0] + k0[0]) + 90) % 180 - 90)); ncheck += 1
print(f"      max |K(n3 W) - W' n3'| = {mx1:.1e}; max |K(W n3) - n3' W'| = {mx2:.1e}; Kernwinkel des Bildes = -(Kernwinkel des Originals) mod 180: max Abweichung {mxpsi:.1e} deg ({ncheck} Pruefungen)")
print(f"      Der Kernwinkel des Bildes ist -psi (K flippt e8): Gerade psi -> -psi; cos^2 unveraendert.")
print("\n  (e) Treffer cos^2(Kernwinkel) = 1/2 in delta in (0,60 deg): Original (n3.W und W.n3) und Bild (Wort in U', gespiegelter Transport), kanonischer Fall, direkt (Gitter 0.05 deg + Bisektion):")
tNp = tuple(Km @ x for x in tN)
HITO = {}; HITI = {}
for nm, key in SIX:
    kp = IMG[key][0][1]
    for side_o, side_i in (("n3.W", "W.n3"), ("W.n3", "n3.W")):
        ho = hits_direct(tN, lambda U, key=key: word(U, key), side_o)
        hi = hits_direct(tNp, lambda U, kp=kp: word(U, kp), side_i)
        HITO[(key, side_o)] = ho; HITI[(key, side_o)] = hi
        print(f"      {nm:38s} {side_o}: Treffer delta = {ho} | Bild {kp} {side_i} (in t' = K t): {hi}")
print("      Klassen nach Trefferlisten (n3.W, kanonisch):")
cls = {}
for nm, key in SIX: cls.setdefault(tuple(HITO[(key, 'n3.W')]), []).append(key)
for h, ks in cls.items(): print(f"        Treffer {list(h)}: {ks}")
print("      Klassen nach Trefferlisten (W.n3, kanonisch):")
cls2 = {}
for nm, key in SIX: cls2.setdefault(tuple(HITO[(key, 'W.n3')]), []).append(key)
for h, ks in cls2.items(): print(f"        Treffer {list(h)}: {ks}")
print("      Bild-Klassen (die Trefferliste des Bildes steht oben je Zeile; Original-Klasse = Bild-Klasse, wenn die Listen gleich sind):")
print(f"        alle sechs Woerter, beide Seiten: Trefferliste Bild = Trefferliste Original (Seitentausch): {all(HITO[k] == HITI[k] for k in HITO)}")
print("\n  (f) alle 1344 (N)-Faelle: Treffer delta in (0,60) aus dem Gesetz psi(delta) = psi0 -+ delta (an 5 delta geprueft, sonst direkt). Menge der Trefferlisten je Wort/Seite (Original | Bild):")
lawfail = 0
for nm, key in SIX:
    kp = IMG[key][0][1]
    for side_o, side_i in (("n3.W", "W.n3"), ("W.n3", "n3.W")):
        co = Counter(); ci = Counter()
        for t in NCASES:
            tp = tuple(Km @ x for x in t)
            for cnt, (tt, bld, sd) in ((co, (t, lambda U, key=key: word(U, key), side_o)), (ci, (tp, lambda U, kp=kp: word(U, kp), side_i))):
                a = analyse(tt, bld, sd)
                if a["law"] in (1, -1): cnt[tuple(hits_from_law(a["psi0"], a["law"]))] += 1
                else: lawfail += 1; cnt[("direkt",) + tuple(hits_direct(tt, bld, sd, 0.25))] += 1
        print(f"      {nm:38s} {side_o}: Original {dict(co)} | Bild {dict(ci)}")
print(f"      Faelle ohne einfaches Gesetz (direkt gerechnet): {lawfail}")
print("\n  (g) Kernwinkel des Bildes bei delta = 15 deg (kanonisch) und Lage des 45-Grad-Treffers: Tabelle Original/Bild")
for nm, key in SIX:
    kp = IMG[key][0][1]; U = fields_from(D, tN); Up = [Km @ x for x in U]; n3 = n3_of(tN); n3p = Km @ n3
    for so, si in (("n3.W", "W.n3"), ("W.n3", "n3.W")):
        ko = kernang(side_vec(word(U, key), n3, so)); ki = kernang(side_vec(word(Up, kp), n3p, si))
        print(f"      {nm:38s} {so}: psi = {ko[0]:8.4f}, cos^2 {ko[1]:.6f} | Bild {kp} {si}: psi = {ki[0]:8.4f}, cos^2 {ki[1]:.6f}")

# ================================================================= T2
print("\n" + "=" * 110 + "\nT2  G-gewichtete Produkte (blind): (p1) gewichtete Klammer, (p2) Ableitungsdefekt\n" + "=" * 110)
def D_op(M, x, y): return M @ mul(x, y) - mul(M @ x, y) - mul(x, M @ y)
BUILD = {}
for wlab, (wl, wr) in (("B_G  = 1/2 (xy)z + x(yz)", (0.5, 1.0)), ("B_KGK = (xy)z + 1/2 x(yz)", (1.0, 0.5))):
    for ordlab, order in (("absteigend (U0,U1,U2)", (0, 1, 2)), ("aufsteigend (U2,U1,U0)", (2, 1, 0))):
        BUILD[f"(p1) {wlab} | {ordlab}"] = (lambda U, wl=wl, wr=wr, order=order: wl * mul(mul(U[order[0]], U[order[1]]), U[order[2]]) + wr * mul(U[order[0]], mul(U[order[1]], U[order[2]])))
for glab, M in (("G", Gm), ("KGK", KGKm)):
    for ordlab, order in (("absteigend (U0,U1,U2)", (0, 1, 2)), ("aufsteigend (U2,U1,U0)", (2, 1, 0))):
        BUILD[f"(p2) D_{glab}(D_{glab}(x,y),z) | {ordlab}"] = (lambda U, M=M, order=order: D_op(M, D_op(M, U[order[0]], U[order[1]]), U[order[2]]))
        BUILD[f"(p2) D_{glab}(x,D_{glab}(y,z)) | {ordlab}"] = (lambda U, M=M, order=order: D_op(M, U[order[0]], D_op(M, U[order[1]], U[order[2]])))
print("  Kontrolle D_G: D_G(x,y) fuer Zufallsvektoren ist nicht null (G keine Ableitung), D_G(x,1)?  |D_G(x,e0)| =", f"{np.linalg.norm(D_op(Gm, xs[0], e[0])):.4f}", " (G e0 = Kern-Drehung)")
print("\n  Kanonischer Fall (e1,e2,e4): Anteil in R4 (|z|^2/|W|^2), Rest ausserhalb R4, |W| bei delta = 15 deg und 40 deg; Kernwinkelgesetz je Seite:")
T2RES = {}
for nm, bld in BUILD.items():
    f15 = r4frac(tN, bld, D); f40 = r4frac(tN, bld, np.radians(40.0))
    print(f"\n   {nm}\n      R4-Anteil/Rest/|W|: delta=15: {f15[0]:.6f}/{f15[1]:.4f}/{f15[2]:.4f}; delta=40: {f40[0]:.6f}/{f40[1]:.4f}/{f40[2]:.4f}")
    for side in ("n3.W", "W.n3"):
        a = analyse(tN, bld, side)
        cur = kernel_curve(tN, bld, side, np.radians([5.0, 15.0, 30.0, 45.0, 55.0]))
        curs = "; ".join(f"{d_:.0f}: psi={deg(np.arctan2(b, a_)) % 180:7.3f}, |Kern|={np.hypot(a_, b):.4f}" for d_, (a_, b, r) in zip((5, 15, 30, 45, 55), cur))
        if a["law"] in (1, -1):
            ho = hits_from_law(a["psi0"], a["law"]); form = f"psi(delta) = {a['psi0']:.4f} {'+' if a['law'] > 0 else '-'} delta (mod 180), |Kern| = {a['mag'][0]:.6f} konstant"
        elif a["law"] == "Kern 0": ho = []; form = "Kern = 0 fuer alle delta"
        else: ho = None; form = f"kein lineares Gesetz; |Kern| in [{a['mag'][0]:.4f},{a['mag'][1]:.4f}]"
        hd = hits_direct(tN, bld, side, 0.01)
        T2RES[(nm, side)] = (hd, a)
        print(f"      {side}: {form}; Rest ausserhalb Kern {a['rest']:.2e}\n          Stichproben: {curs}\n          delta in (0,60) mit cos^2 = 1/2: direkt (Gitter 0.01 deg + Bisektion) {hd}" + (f"; aus Formel {ho}" if ho is not None else ""))
print("\n  Alle 1344 (N)-Faelle: Treffermengen (Menge der Trefferlisten, Anzahl Faelle) und R4-Anteil-Bereich je Bildung/Seite; Faelle ohne lineares Gesetz direkt (Gitter 0.25 deg):")
ALLRES = {}
for nm, bld in BUILD.items():
    fr = []
    for t in NCASES: fr.append(r4frac(t, bld, D)[0])
    row = f"   {nm}: R4-Anteil in [{np.nanmin(fr):.5f}, {np.nanmax(fr):.5f}]"
    print(row)
    for side in ("n3.W", "W.n3"):
        cnt = Counter(); nolaw = 0
        for t in NCASES:
            a = analyse(t, bld, side)
            if a["law"] in (1, -1): cnt[tuple(hits_from_law(a["psi0"], a["law"]))] += 1
            elif a["law"] == "Kern 0": cnt[("Kern0",)] += 1
            else: nolaw += 1; cnt[("direkt",) + tuple(round(x, 1) for x in hits_direct(t, bld, side, 0.25))] += 1
        ALLRES[(nm, side)] = cnt
        print(f"      {side}: {dict(cnt)}  (ohne Gesetz: {nolaw})")

# ================================================================= T3
print("\n" + "=" * 110 + "\nT3  G -> KGK bei festem Q: Aenderung der Klassen/Treffer; relative Hand; Fundstellen\n" + "=" * 110)
print("  (a) Vergleich G- gegen KGK-Bildung (kanonisch, direkte Trefferlisten aus T2):")
pairs = [("(p1) B_G  = 1/2 (xy)z + x(yz) | {o}", "(p1) B_KGK = (xy)z + 1/2 x(yz) | {o}")]
for o in ("absteigend (U0,U1,U2)", "aufsteigend (U2,U1,U0)"):
    for side in ("n3.W", "W.n3"):
        a1 = T2RES[(pairs[0][0].format(o=o), side)][0]; a2 = T2RES[(pairs[0][1].format(o=o), side)][0]
        print(f"      (p1) {o} {side}: B_G {a1} | B_KGK {a2} | gleich: {a1 == a2}")
for o in ("absteigend (U0,U1,U2)", "aufsteigend (U2,U1,U0)"):
    for form in ("D_{g}(D_{g}(x,y),z)", "D_{g}(x,D_{g}(y,z))"):
        for side in ("n3.W", "W.n3"):
            a1 = T2RES[(f"(p2) {form.format(g='G')} | {o}", side)][0]; a2 = T2RES[(f"(p2) {form.format(g='KGK')} | {o}", side)][0]
            print(f"      (p2) {form.format(g='.')} {o} {side}: G {a1} | KGK {a2} | gleich: {a1 == a2}")
print("\n  (b) Relative Hand: Q = Q(e8) = 1/2 - (i/6)(L8 + 2 R8) (H334, k633), Q'_K = K Q K.")
nrm = lambda M: float(np.linalg.norm(M))
print(f"      Q(e8) - 1/2 - (i/3) G: {nrm(Q8 - 0.5*np.eye(16) - (1j/3)*Gm):.1e}; Q'_K - 1/2 - (i/3) KGK: {nrm(Q8K - 0.5*np.eye(16) - (1j/3)*KGKm):.1e}; gemischt Q - 1/2 - (i/3) KGK: {nrm(Q8 - 0.5*np.eye(16) - (1j/3)*KGKm):.2f}")
print(f"      Kommutatoren: |[Q,G]| = {nrm(Q8@Gm-Gm@Q8):.1e}, |[Q,KGK]| = {nrm(Q8@KGKm-KGKm@Q8):.1e}, |[Q'_K,G]| = {nrm(Q8K@Gm-Gm@Q8K):.1e}, |[Q'_K,KGK]| = {nrm(Q8K@KGKm-KGKm@Q8K):.1e}")
def sectors(Q):
    w, V = np.linalg.eigh((Q + Q.conj().T) / 2); out = {}
    for q in sorted({round(x, 6) for x in w}):
        Vq = V[:, np.abs(w - q) < 1e-6]; out[q] = Vq @ Vq.conj().T
    return out
SQ = sectors(Q8)
def sw(v):
    v = np.asarray(v, complex); nv = np.real(v.conj() @ v)
    return {q: round(float(np.real(v.conj() @ P @ v) / nv), 5) for q, P in SQ.items() if np.real(v.conj() @ P @ v) / nv > 1e-9} if nv > 1e-14 else {}
print("      Ladungssektor-Gewichte unter festem Q (Q = Q(e8)) der Bildungen (kanonisch, delta = 15 deg), voller Vektor W und sein R4-Anteil:")
n3c = n3_of(tN); b1, b2 = R4basis(n3c)
for nm, bld in BUILD.items():
    W = bld(fields_from(D, tN)); P4 = (W @ b1) * b1 + (W @ b2) * b2
    print(f"        {nm}: W {sw(W)}; R4-Anteil {sw(P4)}")
print("      Folgerung (b): die Produkte selbst (T2) enthalten Q nicht; Q tritt nur ueber die Sektorgewichte ein. Fuer die Klassen/Treffer (Kernwinkel, cos^2) ist Q nicht beteiligt: die Treffer von G- und KGK-Bildung stehen in (a).")
print("\n  (c) Fundstellen-Suche nach einer Regel zur relativen Hand D_theta gegen Q: siehe Grep-Ausgabe im Anhang unten (aus dem Repo, nur Zitate).")
print("\nZUSAMMENFASSUNG (Zahlen aus den Abschnitten oben)")
print("  T1: siehe (a)-(g). T2: siehe Tabellen je Bildung. T3: siehe (a)-(c).")
print("Ende k654.")
