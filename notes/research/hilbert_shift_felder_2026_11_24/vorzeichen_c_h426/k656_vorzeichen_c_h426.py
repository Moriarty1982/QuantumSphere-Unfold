# k656 (H426): Vorzeichen von c. T1-T3 gemaess Vorab_H426.md (OHNE Urteil).
# Aufruf aus diesem Ordner: python3 k656_vorzeichen_c_h426.py > k656_out.txt
# Definitionen (Zeilen 4 bis 110) unveraendert aus k655_zeitordnung_h425.py uebernommen (mul, u, Gm, fields_from, NCASES, n3_of, kernang, ...).
import itertools
from collections import Counter
import numpy as np
np.set_printoptions(linewidth=200, suppress=True)
deg = np.degrees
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


def amp_order_signed(dl): return tuple(int(k) for k in np.argsort([amp(k, dl) for k in range(3)])[::-1])
def chain_order(dl, sc):
    """Start bei der schwersten Generation, dann Umlaufsinn der Zeit (T1 H425: c>0 U0->U1->U2, c<0 U0->U2->U1)."""
    h = amp_order_signed(dl)[0]
    step = 1 if sc > 0 else -1
    return tuple((h + step * j) % 3 for j in range(3))
def wordstr(o): return f"((U{o[0]}U{o[1]})U{o[2]})"
def W_of(t, dl, sc):
    o = chain_order(dl, sc); U = fields_from(dl, t)
    return mul(mul(U[o[0]], U[o[1]]), U[o[2]]), o
def psi_cos2(t, dl, sc):
    W, o = W_of(t, dl, sc); v = mul(n3_of(t), W); return kernang(v), kern_rest(v)
def window_grid(lo, hi, step):
    return np.radians(np.arange(lo + step / 2, hi, step))
def roots_direct(t, sc, lo, hi, step):
    n3 = n3_of(t)
    def f(dl):
        k = kernang(mul(n3, W_of(t, dl, sc)[0])); return np.nan if k[1] is None else k[1] - 0.5
    grid = window_grid(lo, hi, step); vals = [f(x) for x in grid]; roots = []
    for i in range(len(grid) - 1):
        if np.isnan(vals[i]) or np.isnan(vals[i + 1]): continue
        if vals[i] * vals[i + 1] < 0:
            a, b = grid[i], grid[i + 1]
            for _ in range(50):
                m = 0.5 * (a + b)
                if f(a) * f(m) <= 0: b = m
                else: a = m
            roots.append(round(float(deg(0.5 * (a + b))), 5))
    return roots
def law_fit(t, sc, lo, hi):
    """psi(delta) = psi0 + s delta (mod 180) auf Stuetzstellen im Fenster, nur wenn die Ordnung im ganzen Fenster gleich ist."""
    sm = np.radians(np.linspace(lo, hi, 7)[1:-1])
    ords = {chain_order(x, sc) for x in np.radians(np.arange(lo + 0.25, hi, 0.5))}
    if len(ords) != 1: return None, ords
    cur = [kernang(mul(n3_of(t), W_of(t, x, sc)[0])) for x in sm]
    if min(c[2] for c in cur) < 1e-10 or max(c[2] for c in cur) - min(c[2] for c in cur) > 1e-9: return ("Kern0/Betrag nicht const", None), ords
    ps = [np.radians(c[0]) for c in cur]
    for s in (+1, -1):
        c = [deg(p) - s * deg(d) for p, d in zip(ps, sm)]
        if max(abs(((x - c[0] + 90) % 180) - 90) for x in c) < 1e-6: return (s, c[0] % 180), ords
    return ("kein lineares Gesetz", None), ords
def hits_law(psi0, s, lo, hi):
    out = []
    for target in (45.0, 135.0):
        d = (s * (target - psi0)) % 180
        for m in range(-2, 3):
            x = d + 180 * m
            if lo + 1e-9 < x < hi - 1e-9: out.append(round(x, 5))
    return sorted(set(out))

WIN = {"(0,60)": (0.0, 60.0), "(-60,0)": (-60.0, 0.0)}
print("=" * 110); print("H426 (k656)  Vorzeichen von c. T1-T3 gemaess Vorab_H426.md (ohne Urteil)"); print("=" * 110)
print(f"Kontrolle: Faelle (N) {len(NCASES)}; delta_I = sign(c) delta_R; Kette: schwerste Generation zuerst, Umlaufsinn c>0: U0->U1->U2, c<0: U0->U2->U1 (zyklisch ab Start), Linksklammerung.")
print("\nMassenordnung (schwer->leicht), m_k ~ 1 + sqrt2 cos(2 pi k/3 - delta):")
for x in (-59, -55, -45, -30, -15, -5, 5, 15, 30, 45, 55, 59):
    print(f"   delta_R={x:+3d} deg: Ordnung {amp_order_signed(np.radians(x))}, m = {fmtl([amp(k, np.radians(x)) for k in range(3)])}")
for wn, (lo, hi) in WIN.items():
    hs = {amp_order_signed(x)[0] for x in np.radians(np.arange(lo + 0.05, hi, 0.1))}
    print(f"   Fenster {wn}: schwerste Generation in {sorted(hs)}")

# ====================================================== T1
print("\n" + "=" * 110 + "\nT1  Vier Welten (sign(c), Fenster von delta_R), alle 1344 (N)-Faelle\n" + "=" * 110)
RES = {}
for sc in (+1, -1):
    for wn, (lo, hi) in WIN.items():
        print(f"\n--- Welt sign(c) = {sc:+d}, delta_R in {wn} deg ---")
        o = {chain_order(x, sc) for x in np.radians(np.arange(lo + 0.05, hi, 0.1))}
        print(f"  Ordnung ueber Fenster (Raster 0.1): {sorted(o)} -> Woerter {[wordstr(x) for x in sorted(o)]}")
        cnt = Counter(); lawinfo = {}
        for t in NCASES:
            law, ords = law_fit(t, sc, lo, hi)
            if law is None: cnt[("Ordnung wechselt",)] += 1; continue
            if law[1] is None: cnt[(law[0],)] += 1; continue
            s, p0 = law; cnt[(s, tuple(hits_law(p0, s, lo, hi)))] += 1
        print(f"  (Steigung s, Treffer delta_R mit cos^2=1/2 im Fenster) -> Anzahl Faelle: {dict(cnt)}")
        RES[(sc, wn)] = dict(cnt)
        # kanonischer Fall
        t = tN
        law, _ = law_fit(t, sc, lo, hi)
        if law is not None and law[1] is not None:
            print(f"  kanonisch (e1,e2,e4): psi(delta_R) = {law[1]:.4f} {'+' if law[0]>0 else '-'} delta_R (mod 180)")
        hd = roots_direct(t, sc, lo, hi, 0.01)
        print(f"  kanonisch direkt (Raster 0.01 + Bisektion): delta_R mit cos^2 = 1/2: {hd}")
        # Gitter 1 Grad, alle Faelle: Anzahl Wurzeln (Kontrolle gegen Gesetz)
        rc = Counter()
        for t_ in NCASES: rc[tuple(roots_direct(t_, sc, lo, hi, 1.0))] += 1
        print(f"  alle 1344 direkt (Raster 1 deg, Bisektion): Trefferlisten -> Anzahl: {dict(rc)}")
        for dd in (-45, -30, -15, 15, 30, 45):
            if lo < dd < hi:
                k_, rst = psi_cos2(tN, np.radians(dd), sc)
                print(f"    delta_R = {dd:+3d} deg: Wort {wordstr(chain_order(np.radians(dd), sc))}, psi = {k_[0]:.4f}, cos^2 = {k_[1]:.6f}, |Kern| = {k_[2]:.5f}, Rest ausserhalb Kern {rst:.1e}")
        # Raster-Fuell-Tabelle 1 Grad kanonisch: Minimum |cos^2-1/2|
        gr = np.arange(lo + 1, hi, 1.0); cs = [psi_cos2(tN, np.radians(x), sc)[0][1] for x in gr]
        j = int(np.argmin(np.abs(np.array(cs) - 0.5)))
        print(f"    Raster 1 deg kanonisch: min |cos^2-1/2| = {abs(cs[j]-0.5):.4f} bei delta_R = {gr[j]:+.0f}")

# ====================================================== T2
print("\n" + "=" * 110 + "\nT2  Lesart bezueglich I: delta_I = sign(c) delta_R\n" + "=" * 110)
print("  Tabelle (sign(c), delta_R-Fenster) -> sign(delta_I), Woerter, kanonische Treffer in delta_R und in delta_I = sign(c) delta_R, psi-Gesetz:")
TAB = {}
for sc in (+1, -1):
    for wn, (lo, hi) in WIN.items():
        sdI = int(np.sign(sc * (lo + hi)))
        o = sorted({chain_order(x, sc) for x in np.radians(np.arange(lo + 0.05, hi, 0.1))})
        law, _ = law_fit(tN, sc, lo, hi)
        hd = roots_direct(tN, sc, lo, hi, 0.01); hI = [round(sc * x, 5) for x in hd]
        TAB[(sc, wn)] = (sdI, hI, law, o)
        print(f"   c={sc:+d} {wn:8s}: sign(delta_I)={sdI:+d}, Wort {[wordstr(x) for x in o]}, Treffer delta_R {hd}, delta_I {hI}, Gesetz (s,psi0) {law}")
for sdI in (+1, -1):
    ws = [(k, v) for k, v in TAB.items() if v[0] == sdI]
    a, b = ws
    print(f"  sign(delta_I)={sdI:+d}: Welten {a[0]} und {b[0]}: Woerter gleich bis auf Umbenennung k->-k? {a[1][3]} vs {b[1][3]}; Treffer in delta_I: {a[1][1]} vs {b[1][1]}; Fallverteilung ueber 1344: {RES[a[0]]} vs {RES[b[0]]}")
# cos^2 als Funktion von delta_I, direkter Vergleich beider Welten gleichen sign(delta_I), kanonisch und alle Faelle
print("\n  Vergleich der beiden Welten mit gleichem sign(delta_I), cos^2(|delta_I|) gleich? (max. Abweichung ueber alle 1344 Faelle, delta_I-Raster 1 deg; kernang-Winkel psi mod 180 verglichen bis auf Vorzeichen):")
for sdI in (+1, -1):
    ws = [k for k, v in TAB.items() if v[0] == sdI]
    (c1, w1), (c2, w2) = ws
    md_c = 0.0; md_p = 0.0; md_pm = 0.0
    for t in NCASES:
        for x in np.arange(1.0, 60.0, 4.0):
            d1 = np.radians(sdI * c1 * x * c1 if False else x * sdI * c1)   # delta_R so dass delta_I = sdI*x
            d2 = np.radians(x * sdI * c2)
            k1, _ = psi_cos2(t, d1, c1); k2, _ = psi_cos2(t, d2, c2)
            md_c = max(md_c, abs(k1[1] - k2[1]))
            md_p = max(md_p, abs(((k1[0] - k2[0] + 90) % 180) - 90)); md_pm = max(md_pm, abs(((k1[0] + k2[0] + 90) % 180) - 90))
    print(f"   sign(delta_I)={sdI:+d}, Welten {ws}: max |dcos^2| = {md_c:.3e}, max |psi1 - psi2| = {md_p:.3e} deg, max |psi1 + psi2| (mod 180) = {md_pm:.3e} deg")
# Symmetrie (c, delta) -> (-c, -delta), k -> -k
print("\n  Symmetrie (c, delta, t=(n0,n1,n2)) -> (-c, -delta, t'=(n0,n2,n1)) (k -> -k): cos^2, psi, |Kern|, Wort-Ordnung (ueber alle 1344 Faelle, delta_R = +-1..59 Schritt 2):")
mdc = 0.0; mdn = 0.0; mdp_same = 0.0; mdp_neg = 0.0; mdr = 0.0; ordok = True; nn = 0
mdc_plain = 0.0
for t in NCASES:
    tp = (t[0], t[2], t[1])
    for x in np.arange(-59.0, 60.0, 2.0):
        for sc in (+1, -1):
            d = np.radians(x)
            k1, r1 = psi_cos2(t, d, sc); k2, r2 = psi_cos2(tp, -d, -sc)
            o1 = chain_order(d, sc); o2 = chain_order(-d, -sc)
            # Umbenennung k->-k: o2 mit k->-k mod 3
            o2r = tuple((-k) % 3 for k in o2)
            if o1 != o2r: ordok = False
            mdc = max(mdc, abs(k1[1] - k2[1])); mdn = max(mdn, abs(k1[2] - k2[2])); mdr = max(mdr, abs(r1 - r2))
            mdp_same = max(mdp_same, abs(((k1[0] - k2[0] + 90) % 180) - 90)); mdp_neg = max(mdp_neg, abs(((k1[0] + k2[0] + 90) % 180) - 90))
            nn += 1
            k3, _ = psi_cos2(t, -d, -sc); mdc_plain = max(mdc_plain, abs(k1[1] - k3[1]))
print(f"   {nn} Vergleiche: Ordnung (nach Umbenennung k->-k) identisch: {ordok}; max |dcos^2| = {mdc:.3e}; max ||Kern| diff| = {mdn:.3e}; max Rest-Diff = {mdr:.3e}")
print(f"   max |psi1 - psi2| (mod 180) = {mdp_same:.3e} deg; max |psi1 + psi2| (mod 180) = {mdp_neg:.3e} deg")
print(f"   Gegenprobe ohne Umbenennung t' = t: max |dcos^2| zwischen (c,delta) und (-c,-delta) = {mdc_plain:.3e}")
# nur Dreh der Zeichen: (c,delta)->(-c,-delta) bei festem t, ohne k->-k Umbenennung: Wort-Vergleich canonical
print("  Kanonischer Fall, cos^2(delta_R) fuer (c,delta) und (-c,-delta) mit t'=(e1,e4,e2):")
tNp = (tN[0], tN[2], tN[1])
for x in (-45, -30, -15, 15, 30, 45):
    a, _ = psi_cos2(tN, np.radians(x), +1); b, _ = psi_cos2(tNp, np.radians(-x), -1); c3, _ = psi_cos2(tN, np.radians(-x), -1)
    print(f"    delta_R={x:+3d}, c=+1: cos^2 = {a[1]:.6f} psi = {a[0]:.4f};  (-c, -delta, t'): cos^2 = {b[1]:.6f} psi = {b[0]:.4f};  (-c, -delta, t) : cos^2 = {c3[1]:.6f} psi = {c3[0]:.4f}")
print("\nEnde k656 (T3 siehe Anhang grep).")
