"""k710 (Test H480): Lesen die zwei Zaehlungen von OP1 die Innen- und die Aussenseite eines Horizonts?
Vorab: Vorab_H480.md. Aufruf aus diesem Ordner: python3 k710_horizont_seiten_h480.py > k710_out.txt
Kein Urteil, nur Zahlen und 'erfuellt/nicht erfuellt' der formalen Schranken. Bausteine aus k701, k704, k709."""
import time
import numpy as np
import sympy as sp
import mpmath as mp


def brentq(f, a, b, xtol=1e-15, rtol=1e-14, maxit=200):
    """Bisektion mit Vorzeichenpruefung (scipy ist nicht installiert)."""
    fa, fb = f(a), f(b)
    if fa == 0:
        return a
    if fb == 0:
        return b
    if fa * fb > 0:
        raise ValueError("kein Vorzeichenwechsel")
    for _ in range(maxit):
        c = 0.5 * (a + b); fc = f(c)
        if fc == 0 or (b - a) < xtol + rtol * abs(c):
            return c
        if fa * fc < 0:
            b, fb = c, fc
        else:
            a, fa = c, fc
    return 0.5 * (a + b)

mp.mp.dps = 30
FENSTER = (0.549074, 0.549784)
FMID = 0.5 * (FENSTER[0] + FENSTER[1])
T0 = time.time()
np.set_printoptions(precision=6, suppress=True, linewidth=160)


def imfen(b):
    return FENSTER[0] <= b <= FENSTER[1]


# ------------------------------------------------------------------ Cayley-Dickson (wie k704/k709)
def conj(x):
    y = -x.copy(); y[0] = x[0]; return y


def mul(x, y, gs):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    g = gs[-1]; inner = gs[:-1]
    return np.concatenate([mul(a, c, inner) + g * mul(conj(d), b, inner), mul(d, a, inner) + mul(b, conj(c), inner)])


def LRe(n):
    gs = [-1] * int(np.log2(n)); E = np.eye(n); e = E[n // 2]
    L = np.array([mul(e, E[j], gs) for j in range(n)]).T
    R = np.array([mul(E[j], e, gs) for j in range(n)]).T
    return L, R


# ------------------------------------------------------------------ Zaehlregel
def S_mp(x, f, a1):
    s = mp.mpf(0); k = 1
    while True:
        t = 2 * x ** (f(k) / a1)
        s += t
        if t < mp.mpf(10) ** (-34) and k > 5:
            break
        k += 1
        if k > 200000:
            break
    return s - 1


def beta_mp(f, a1):
    """f(k) mpf-Funktion, a1 = f_T(1). Rueckgabe x, gamma_L, beta (beta None falls gamma<1)."""
    fl = lambda k: float(f(k))
    ks = np.arange(1, 6001)
    fv = np.array([float(f(int(k))) for k in ks]) / float(a1)
    Sf = lambda x: 2 * np.exp(fv * np.log(x)).sum() - 1
    x0 = brentq(Sf, 1e-12, 0.97)
    x = mp.findroot(lambda xx: S_mp(xx, f, a1), mp.mpf(x0))
    gam = -mp.log(x, 2)
    be = mp.sqrt((gam - 1) / (gam + 1)) if gam >= 1 else None
    return x, gam, be


def beta_fast(fv, a1):
    """float64: fv ndarray von f(k), k=1..K. Rueckgabe (gamma, beta oder nan)."""
    v = fv / a1
    Sf = lambda x: 2 * np.exp(v * np.log(x)).sum() - 1
    x = brentq(Sf, 1e-12, 0.97, xtol=1e-15, rtol=1e-14)
    gam = -np.log2(x)
    be = np.sqrt((gam - 1) / (gam + 1)) if gam >= 1 else np.nan
    return gam, be


def fmt(b):
    return "n/a (gamma_L<1, kein beta)" if b is None else f"{float(b):.7f}"


print("=" * 110)
print("H480 (k710)  Horizont-Seiten: Innen/Aussen, Inversion, einseitige Zaehlungen, Algebra-Inversion")
print("=" * 110)
print(f"m_W-Fenster beta in [{FENSTER[0]}, {FENSTER[1]}]; Mitte {FMID:.6f}")

# =========================================================================== K1
print("\n" + "=" * 110 + "\nK1: Inversion mit Gewichtsfaktor r^(-s) gegen Flaeche (sympy exakt)\n" + "=" * 110)
k, w, s = sp.symbols('k w s', real=True)
a1 = k + w; a2 = -(k + 2 - w)
img1 = -a1 - s; img2 = -a2 - s
print(f"  Paar vom Gewicht w: a1 = {a1}, a2 = {a2}")
print(f"  Inversion f -> r^(-s) f(x/r^2), r^a -> r^(-s) r^(-a): a -> -a - s")
print(f"  Bild: {sp.expand(img1)} und {sp.expand(img2)}")
wp = sp.symbols('wp')
sol = sp.solve(sp.Eq(img2, k + wp), wp)[0]
print(f"  Innerer Exponent des Bildes {sp.expand(img2)} = k + w'  =>  w' = {sol}")
print(f"  Kontrolle aeusserer Exponent: {sp.expand(img1)} = -(k + 2 - w'): Rest {sp.simplify(img1 + (k + 2 - sol))}")
F2 = lambda ww: (k + 1) ** 2 - (1 - ww) ** 2
print(f"  Flaeche^2 vorher  = {sp.expand(F2(w))}  (Versatz (1-w)^2)")
print(f"  Flaeche^2 nachher = {sp.expand(F2(sol))}  (Versatz (1-w')^2 = {sp.expand((1 - sol) ** 2)})")
print(f"  Differenz der Versaetze (1-w')^2 - (1-w)^2 = {sp.expand((1 - sol) ** 2 - (1 - w) ** 2)}")
print("  Allgemein:")
print(f"   Casimir (Versatz 1: w in {{0,2}}) -> glatt (Versatz 0: w' = 1): s = 1 - w, also w=0: s = {1-0}, w=2: s = {1-2}  (s = +-1)")
print(f"   Loese (1-w')^2 = 0 nach s bei Casimir-w: {[sp.solve(sp.Eq(sol, 1), s)] if False else [sp.solve(sp.Eq(2 - ww - s, 1), s) for ww in (0, 2)]}")
print(f"   Umgekehrt glatt (w=1) -> Casimir: (1-w')^2 = s^2 = 1: s in {sp.solve(sp.Eq(s**2, 1), s)}")
print(f"   Fixpunkt-Bedingung w' = w: s = {sp.solve(sp.Eq(2 - w - s, w), s)} (Flaeche fest bei s = 2(1-w)); Flaechenfestigkeit |1-w'| = |1-w|: s in {sp.solve(sp.Eq((w + s - 1) ** 2, (1 - w) ** 2), s)}")
print("\n  Tabelle: s | w | w' | (1-w)^2 -> (1-w')^2 | Casimir->glatt?")
casglatt_bestand = []
for sv in (0, 2, 3, 1, -1):
    for wv in (sp.Integer(0), sp.Integer(1), sp.Rational(3, 2), sp.Integer(2)):
        wpv = 2 - wv - sv
        a, b = (1 - wv) ** 2, (1 - wpv) ** 2
        cg = (a == 1 and b == 0)
        if cg and sv in (0, 2, 3):
            casglatt_bestand.append((sv, wv))
        print(f"   s={str(sv):>2s} | w={str(wv):>3s} | w'={str(wpv):>4s} | {str(a):>5s} -> {str(b):>5s} | {'JA' if cg else 'nein'}")
print("  Hinweis: Positivitaet des inneren Exponenten k+w' = k + 2 - w - s verlangt k > s + w - 2 (bei s=3, w=0 erst k > 1).")
print(f"  K1 formal (Casimir->glatt mit s in {{0,2,3}} und Gewicht w in {{0,2}}): Treffer = {casglatt_bestand if casglatt_bestand else 'keine'} -> "
      f"{'erfuellt' if casglatt_bestand else 'nicht erfuellt'}")

# =========================================================================== K2
print("\n" + "=" * 110 + "\nK2a: 49er-Gitter (f_M, f_T)\n" + "=" * 110)
H = mp.mpf(1) / 2
fl = {
    "L0": lambda kk: mp.mpf(kk),
    "L1/2": lambda kk: kk + H,
    "L1": lambda kk: kk + 1,
    "L3/2": lambda kk: kk + mp.mpf(3) / 2,
    "L2": lambda kk: kk + 2,
    "G0": lambda kk: mp.sqrt(kk * (kk + 2)),
    "G3/2": lambda kk: mp.sqrt((kk + H) * (kk + mp.mpf(3) / 2)),
}
names = list(fl)
print("  f_T(1): " + ", ".join(f"{nm}={float(fl[nm](1)):.7f}" for nm in names))
print(f"  {'f_M':6s} {'f_T':6s} | {'x':>12s} {'gamma_L':>12s} {'beta':>26s} | Fenster")
grid = {}
hits = []
for fM in names:
    for fT in names:
        x, gam, be = beta_mp(fl[fM], fl[fT](1))
        grid[(fM, fT)] = (x, gam, be)
        ins = be is not None and imfen(float(be))
        if ins:
            hits.append((fM, fT))
        print(f"  {fM:6s} {fT:6s} | {float(x):12.9f} {float(gam):12.7f} {fmt(be):>26s} | {'ja' if ins else 'nein'}")
print(f"  Anzahl Paare im Fenster: {len(hits)} von 49; Paare: {hits if hits else 'keine'}")
print(f"  Anzahl Paare mit gamma_L < 1 (kein beta): {sum(1 for v in grid.values() if v[2] is None)}")
bs = sorted((float(v[2]), kk) for kk, v in grid.items() if v[2] is not None)
near = sorted(bs, key=lambda t: abs(t[0] - FMID))[:5]
print("  die 5 Paare mit beta am naechsten der Fenstermitte (nur Bericht): " + "; ".join(f"{kk[0]}/{kk[1]}: {b:.7f}" for b, kk in near))

print("\n" + "=" * 110 + "\nK2b: die sechs zweiseitigen Zuordnungen (gleiches Gewicht w)\n" + "=" * 110)
k2b = {}
k2b_hit = False
for wv in (mp.mpf(0), mp.mpf(1), mp.mpf(3) / 2, mp.mpf(2)):
    for lab, fM, aT in (("M innen / T aussen", lambda kk, wv=wv: kk + wv, 3 - wv),
                        ("M aussen / T innen", lambda kk, wv=wv: kk + 2 - wv, 1 + wv)):
        x, gam, be = beta_mp(fM, aT)
        ins = be is not None and imfen(float(be))
        if wv != 1 and ins:
            k2b_hit = True
        k2b[(float(wv), lab)] = (float(x), float(gam), None if be is None else float(be))
        print(f"  w = {float(wv):4.2f} {lab}: f_M = k+{float(wv) if 'innen /' in lab else 2-float(wv)}, f_T(1) = {float(aT):.4f}; x = {float(x):.9f}, gamma_L = {float(gam):.7f}, beta = {fmt(be)}, Fenster: {'ja' if ins else 'nein'}"
              + ("   (Kontrolle w = 1: glatt/glatt)" if wv == 1 else ""))
print(f"  K2b formal: eine der sechs (w in {{0, 3/2, 2}}) im Fenster: {'erfuellt' if k2b_hit else 'nicht erfuellt'}")

print("\n" + "=" * 110 + "\nK2c: stetig w in [0, 2], Schritt 0.001\n" + "=" * 110)
KK = np.arange(1, 6001, dtype=float)


def betaA(wv):   # M innen k+w, T aussen 3-w
    return beta_fast(KK + wv, 3.0 - wv)


def betaB(wv):   # M aussen k+2-w, T innen 1+w
    return beta_fast(KK + 2.0 - wv, 1.0 + wv)


WS = np.round(np.arange(0, 2000 + 1) * 0.001, 3)
res = {}
for nm_, fn in (("A (M innen k+w, T aussen 3-w)", betaA), ("B (M aussen k+2-w, T innen 1+w)", betaB)):
    G_ = np.array([fn(v)[0] for v in WS]); B_ = np.array([fn(v)[1] for v in WS])
    res[nm_] = (G_, B_, fn)
    print(f"\n  Kurve {nm_}:")
    ok = ~np.isnan(B_)
    print(f"   gamma_L < 1 (kein beta) fuer {int((~ok).sum())} von {len(WS)} Punkten" + (f" (w in [{WS[~ok].min():.3f}, {WS[~ok].max():.3f}])" if (~ok).any() else ""))
    print(f"   beta: min {np.nanmin(B_):.7f} bei w={WS[np.nanargmin(B_)]:.3f}, max {np.nanmax(B_):.7f} bei w={WS[np.nanargmax(B_)]:.3f}")
    for wv in (0, 0.5, 1.0, 1.5, 2.0):
        i_ = int(round(wv * 1000)); print(f"   w = {wv:3.1f}: gamma_L = {G_[i_]:.7f}, beta = {B_[i_]:.7f}")
    # Nullstellen: beta - Grenze
    ws_all = []
    for lab, lvl in (("untere Fenstergrenze", FENSTER[0]), ("Fenstermitte", FMID), ("obere Fenstergrenze", FENSTER[1])):
        D = B_ - lvl
        roots = []
        for i_ in range(len(WS) - 1):
            if np.isnan(D[i_]) or np.isnan(D[i_ + 1]):
                continue
            if D[i_] == 0 or D[i_] * D[i_ + 1] < 0:
                fz = lambda v, lvl=lvl: fn(v)[1] - lvl
                r = brentq(fz, WS[i_], WS[i_ + 1], xtol=1e-14, rtol=1e-14)
                roots.append(r)
        print(f"   Nullstellen beta(w) = {lab} ({lvl:.6f}): {[round(r, 9) for r in roots] if roots else 'keine'}")
        if lab == "Fenstermitte":
            ws_all = roots
    # Intervalle im Fenster
    inw = (B_ >= FENSTER[0]) & (B_ <= FENSTER[1])
    print(f"   Gitterpunkte im Fenster: {int(inw.sum())}" + (f" bei w = {WS[inw][0]:.3f} .. {WS[inw][-1]:.3f}" if inw.any() else ""))
    for r in ws_all:
        # mp-Kontrolle von beta bei w*
        wm = mp.mpf(r)
        if nm_.startswith("A"):
            _, _, bm = beta_mp(lambda kk, wm=wm: kk + wm, 3 - wm)
        else:
            _, _, bm = beta_mp(lambda kk, wm=wm: kk + 2 - wm, 1 + wm)
        dist = {wb: abs(r - wb) for wb in (0, 1, 1.5, 2)}
        print(f"   w* = {r:.9f}: beta(mp-Kontrolle) = {fmt(bm)}; Abstand zu w=0: {dist[0]:.6f}, w=1: {dist[1]:.6f}, w=3/2: {dist[1.5]:.6f}, w=2: {dist[2]:.6f}; "
              f"|w*-w|<1e-3 fuer ein Bestandsgewicht: {'JA' if min(dist.values()) < 1e-3 else 'nein'}")
        res[nm_ + "_w*"] = res.get(nm_ + "_w*", []) + [r]
anyhit = any(min(abs(r - wb) for wb in (0, 1, 1.5, 2)) < 1e-3 for key, v in res.items() if key.endswith("_w*") for r in v)
print(f"\n  K2c formal: ein w* innerhalb 1e-3 eines Bestandsgewichts: {'erfuellt' if anyhit else 'nicht erfuellt'}")

# =========================================================================== K3
print("\n" + "=" * 110 + "\nK3a: Pullback mit Kelvin-Faktor (sympy)\n" + "=" * 110)
for n, kmax in ((4, 4), (8, 3)):
    xs = sp.symbols(f'x0:{n}', real=True)
    r2 = sum(v ** 2 for v in xs)
    w0 = xs[0] + sp.I * xs[n // 2]
    w0b = xs[0] - sp.I * xs[n // 2]
    kap = [1] + [-1] * (n - 1)
    sub = {xs[i]: kap[i] * xs[i] / r2 for i in range(n)}
    # Algebra-Inversion x^-1 = conj(x)/|x|^2 = kappa x/|x|^2  (Pruefung numerisch mit mul)
    gs = [-1] * int(np.log2(n))
    rng = np.random.default_rng(480 + n)
    xr = rng.normal(size=n)
    inv = conj(xr) / (xr @ xr)
    one = np.zeros(n); one[0] = 1
    print(f"  n={n}: x * x^-1 = 1? Rest {np.abs(mul(xr, inv, gs) - one).max():.1e}; x^-1 == kappa x/|x|^2? Rest {np.abs(inv - np.array(kap) * xr / (xr @ xr)).max():.1e}")
    lap = lambda u: sum(sp.diff(u, v, 2) for v in xs)
    Rs = sp.Symbol('R', positive=True)        # r^2 als freies Symbol: Identitaet gilt fuer jedes R, also auch fuer R = r^2
    subR = {xs[i]: kap[i] * xs[i] / Rs for i in range(n)}
    prng = np.random.default_rng(4801)
    pts = [dict(zip(xs, [sp.Rational(int(a), 7) for a in prng.integers(-9, 10, size=n)])) for _ in range(4)]
    for kk in range(1, kmax + 1):
        lhs = (w0 ** kk).subs(subR, simultaneous=True) / Rs
        rhs = w0b ** kk / Rs ** (kk + 1)
        rest = sp.expand(lhs - rhs)
        rhs_r = w0b ** kk / r2 ** (kk + 1)
        rhs_n = w0b ** kk / r2 ** (kk + sp.Rational(n - 2, 2))
        if n == 4:
            l1 = sp.cancel(sp.together(lap(rhs_r)))
            l1s = "0" if l1 == 0 else "ungleich 0"
        else:
            vals = [sp.nsimplify(lap(rhs_r).subs(pt)) for pt in pts]
            l1s = "0 an 4 exakten Punkten" if all(v == 0 for v in vals) else "ungleich 0 (exakte Werte an 4 Punkten: " + ", ".join(str(sp.N(v, 6)) for v in vals) + ")"
        out = f"   n={n} k={kk}: r^-2 w0^k(x^-1) - conj(w0)^k / r^(2k+2) = {rest} (R = r^2 als freies Symbol); Laplace in R^{n} von conj(w0)^k/r^(2k+2): {l1s}"
        if n != 4:
            vals2 = [sp.nsimplify(lap(rhs_n).subs(pt)) for pt in pts]
            out += f";  zum Vergleich Faktor r^(2-n): Laplace von conj(w0)^k / r^(2k+n-2) = {'0 an 4 exakten Punkten' if all(v == 0 for v in vals2) else 'ungleich 0'}"
        print(out)
    L, R = LRe(n); C = np.diag([1.0] * (n // 2) + [-1.0] * (n // 2)); kapm = np.diag(kap).astype(float)
    ki = [0, n // 2]
    print(f"   n={n}: kappa|_Kern = {kapm[np.ix_(ki, ki)].tolist()}, C|_Kern = {C[np.ix_(ki, ki)].tolist()}, Rest = {np.abs(kapm[np.ix_(ki, ki)] - C[np.ix_(ki, ki)]).max():.1e};"
          f" auf den Richtungen: kappa = -1, C = {sorted(set(np.diag(C)[[q for q in range(n) if q not in ki]].tolist()))}")

print("\n" + "=" * 110 + "\nK3b: kappa G kappa^-1 blockweise\n" + "=" * 110)
for n in (4, 8, 16):
    L, R = LRe(n); G = -0.5 * L - R
    C = np.diag([1.0] * (n // 2) + [-1.0] * (n // 2)); JB = L @ C
    kapm = np.diag([1.0] + [-1.0] * (n - 1))
    ki = [0, n // 2]; di = [q for q in range(n) if q not in ki]
    blk = lambda M, a, b: M[np.ix_(a, b)]
    print(f"\n  n = {n}: |G Kern-Richtung-Block| = {np.linalg.norm(blk(G, ki, di)):.3e} / {np.linalg.norm(blk(G, di, ki)):.3e}; |G_Kern| = {np.linalg.norm(blk(G, ki, ki)):.4f}; |G_Richt| = {np.linalg.norm(blk(G, di, di)):.4f}")
    print(f"    G Kernblock = {blk(G, ki, ki).tolist()}")
    print(f"    Spektrum G (Imaginaerteile, 8 Stellen): {np.round(np.sort(np.linalg.eigvals(G).imag), 5)[:20]}")
    for nm_, X in (("kappa", kapm), ("C", C), ("J_B", JB)):
        Xi = np.linalg.inv(X)
        Gc = X @ G @ Xi
        out = f"    {nm_:5s}: |X G X^-1 + G| = {np.abs(Gc + G).max():.1e}, |X G X^-1 - G| = {np.abs(Gc - G).max():.1e};"
        for bn, a, b in (("Kern", ki, ki), ("Richtungen", di, di), ("Kern-Richt", ki, di), ("Richt-Kern", di, ki)):
            out += f"  [{bn}] vs -G: {np.linalg.norm(blk(Gc, a, b) + blk(G, a, b)):.1e}, vs +G: {np.linalg.norm(blk(Gc, a, b) - blk(G, a, b)):.1e};"
        print(out)
    kLk = kapm @ L @ np.linalg.inv(kapm)
    print(f"    kappa L(e) kappa^-1: vs -R(e): {np.abs(kLk + R).max():.1e}; vs +R(e): {np.abs(kLk - R).max():.1e}; vs -L(e): {np.abs(kLk + L).max():.1e}; vs +L(e): {np.abs(kLk - L).max():.1e}")
    kRk = kapm @ R @ np.linalg.inv(kapm)
    print(f"    kappa R(e) kappa^-1: vs -L(e): {np.abs(kRk + L).max():.1e}; vs +L(e): {np.abs(kRk - L).max():.1e}")
    Gt = -0.5 * R - L  # Hand getauscht
    print(f"    kappa G kappa^-1 vs G_getauscht = -(1/2)R - L: {np.abs(kapm @ G @ kapm - Gt).max():.1e} ; vs -G_getauscht: {np.abs(kapm @ G @ kapm + Gt).max():.1e}")

# ----------------------------------------------------------------------- K3c
print("\n" + "=" * 110 + "\nK3c: Modenraeume U_k, V_k, W_k\n" + "=" * 110)
from itertools import combinations_with_replacement


def monos(n, deg):
    out = []
    def rec(i, left, cur):
        if i == n - 1:
            out.append(tuple(cur + [left])); return
        for a in range(left, -1, -1):
            rec(i + 1, left - a, cur + [a])
    rec(0, deg, [])
    return out


def cluster(vals, tol=1e-5):
    groups = []
    for v in vals:
        for g in groups:
            if abs(g[0] - v) < tol:
                g.append(v); break
        else:
            groups.append([v])
    return [(np.mean(g), len(g)) for g in groups]


def nullspace(M, tol=1e-9):
    if M.size == 0:
        return np.zeros((M.shape[1], 0))
    U_, s_, Vh = np.linalg.svd(M)
    r = int((s_ > tol).sum())
    return Vh[r:].conj().T


def run_k3c(n, k_):
    xs = sp.symbols(f'x0:{n}', real=True)
    Ms = monos(n, k_); N = len(Ms); idx = {m: i for i, m in enumerate(Ms)}
    Ms2 = monos(n, k_ - 2) if k_ >= 2 else []; idx2 = {m: i for i, m in enumerate(Ms2)}
    L, R = LRe(n); G = -0.5 * L - R
    C = np.diag([1.0] * (n // 2) + [-1.0] * (n // 2)); JB = L @ C
    kapm = np.diag([1.0] + [-1.0] * (n - 1))
    toS = lambda A: sp.Matrix(A).applyfunc(sp.nsimplify)

    def comp(A):
        """Matrix der Abbildung f -> f o A (f(A x)) im Monombasis (Koeffizienten)."""
        As = toS(A); lin = [sum(As[i, j] * xs[j] for j in range(n)) for i in range(n)]
        M = np.zeros((N, N))
        for j_, m in enumerate(Ms):
            e = sp.Integer(1)
            for i in range(n):
                if m[i]:
                    e *= lin[i] ** m[i]
            p = sp.Poly(sp.expand(e), *xs)
            for mon, c in p.terms():
                if c != 0:
                    M[idx[mon], j_] = float(c)
        return M

    Gs = toS(G); Gx = Gs * sp.Matrix(xs)
    LG = np.zeros((N, N))
    for j_, m in enumerate(Ms):
        e = sp.Integer(1)
        for i in range(n):
            e *= xs[i] ** m[i]
        f = sum(sp.diff(e, xs[a]) * Gx[a] for a in range(n))
        p = sp.Poly(sp.expand(f), *xs)
        for mon, c in p.terms():
            if c != 0:
                LG[idx[mon], j_] = float(c)
    Lap = np.zeros((max(len(Ms2), 1), N))
    if k_ >= 2:
        for j_, m in enumerate(Ms):
            e = sp.Integer(1)
            for i in range(n):
                e *= xs[i] ** m[i]
            p = sp.Poly(sp.expand(sum(sp.diff(e, v, 2) for v in xs)), *xs)
            for mon, c in p.terms():
                if c != 0:
                    Lap[idx2[mon], j_] = float(c)
        Hb = nullspace(Lap)
    else:
        Hb = np.eye(N)
    h = Hb.shape[1]
    Kc = comp(kapm); Jc = comp(np.linalg.inv(JB))     # kappa_*: f o kappa ; J_B*: f o J_B^-1
    def restr(M):
        Mh = np.linalg.lstsq(Hb, M @ Hb, rcond=None)[0]
        return Mh, np.abs(M @ Hb - Hb @ Mh).max()
    Kh, rK = restr(Kc); Jh, rJ = restr(Jc); Lh, rL = restr(LG)
    print(f"\n  --- n = {n}, k = {k_}: dim Monome {N}, dim harmonisch {h} (Soll {int(sp.binomial(k_+n-1,n-1)-(sp.binomial(k_+n-3,n-1) if k_>=2 else 0))}); Invarianz-Reste kappa {rK:.1e}, J_B {rJ:.1e}, L_G {rL:.1e}")
    # Kern-Moden
    w0 = xs[0] + sp.I * xs[n // 2]; w0b = xs[0] - sp.I * xs[n // 2]
    def vec(f):
        p = sp.Poly(sp.expand(f), *xs); v = np.zeros(N, complex)
        for mon, c in p.terms():
            if c != 0:
                v[idx[mon]] = complex(c)
        return v
    km = [vec(w0 ** k_), vec(w0b ** k_)]
    kmh = [np.linalg.lstsq(Hb, v, rcond=None)[0] for v in km]
    print(f"   Kern-Moden harmonisch? Rest {[float(np.abs(Hb @ c - v).max()) for c, v in zip(kmh, km)]}")
    KM = np.array(kmh).T  # h x 2
    # Ladungen
    ev = np.linalg.eigvals(Lh)
    print(f"   Spektrum L_G (Ladung q = Eigenwert/i, mit Vielfachheit): {[(round(float(c.imag), 6), m) for c, m in sorted(cluster(ev), key=lambda t: t[0].imag)]}; max|Re| {np.abs(ev.real).max():.1e}")
    print(f"   Ladungen der Kern-Moden: " + ", ".join(f"{(np.vdot(c, Lh @ c) / np.vdot(c, c)).imag:+.6f} (Rest {np.linalg.norm(Lh @ c - (np.vdot(c, Lh @ c) / np.vdot(c, c)) * c):.1e})" for c in kmh))
    # U_k
    T = np.linalg.solve(Jh, Kh)    # (J_B*)^-1 kappa_*
    ewT = np.linalg.eigvals(T)
    cl = cluster(ewT, 1e-5)
    print(f"   U_k: Spektrum von (J_B*)^-1 kappa_* ({len(cl)} verschiedene Eigenwerte): " + "; ".join(f"{lam:.5f} x{mult}" for lam, mult in sorted(cl, key=lambda t: (t[0].real, t[0].imag))))
    tot = 0
    for lam, mult in sorted(cl, key=lambda t: (t[0].real, t[0].imag)):
        V = nullspace(T - lam * np.eye(h), 1e-6)
        d = V.shape[1]; tot += d
        # genauer lambda: Rayleigh der ersten Basisvektoren
        if d:
            lam2 = np.vdot(V[:, 0], T @ V[:, 0])
        rk_with = np.linalg.matrix_rank(np.hstack([V, KM]), tol=1e-6)
        contain0 = np.linalg.matrix_rank(np.hstack([V, KM[:, :1]]), tol=1e-6) == d   # w0^k in Eigenraum
        contain1 = np.linalg.matrix_rank(np.hstack([V, KM[:, 1:]]), tol=1e-6) == d
        inside = (rk_with == 2) and d <= 2 and np.linalg.matrix_rank(KM, tol=1e-6) == 2     # Eigenraum liegt in span{Kern}
        in_span = np.linalg.matrix_rank(np.hstack([V, KM]), tol=1e-6) == np.linalg.matrix_rank(KM, tol=1e-6)
        print(f"      lambda = {lam2.real:+.6f}{lam2.imag:+.6f}i: Dimension {d}; enthaelt w0^k: {contain0}; enthaelt conj(w0)^k: {contain1}; Eigenraum liegt in span{{w0^k, conj w0^k}}: {in_span}")
    print(f"      Summe der Eigenraum-Dimensionen {tot} von {h} (diagonalisierbar: {tot == h})")
    for nm_, c in zip(("w0^k", "conj(w0)^k"), kmh):
        Tc = T @ c; lamc = np.vdot(c, Tc) / np.vdot(c, c)
        print(f"      {nm_}: Eigenvektor von T? Rest {np.linalg.norm(Tc - lamc * c):.1e}, lambda = {lamc.real:+.6f}{lamc.imag:+.6f}i")
    # V_k, W_k
    for nm_, M in (("V_k = Kern(L_G kappa + kappa L_G)", Lh @ Kh + Kh @ Lh), ("W_k = Kern(L_G kappa - kappa L_G)", Lh @ Kh - Kh @ Lh)):
        V = nullspace(M, 1e-8); d = V.shape[1]
        if d == 0:
            print(f"   {nm_}: Dimension 0"); continue
        rkK = np.linalg.matrix_rank(KM, tol=1e-6)
        kern_in = np.linalg.matrix_rank(np.hstack([V, KM]), tol=1e-6) == d
        eq = (d == 2 and kern_in)
        # Invarianz unter L_G
        inv = np.linalg.matrix_rank(np.hstack([V, Lh @ V]), tol=1e-6) == d
        extra = ""
        if inv:
            Vr = np.linalg.lstsq(V, Lh @ V, rcond=None)[0]
            extra = " Ladungen im Raum: " + str([(round(float(c.imag), 6), m) for c, m in sorted(cluster(np.linalg.eigvals(Vr)), key=lambda t: t[0].imag)])
        else:
            qs_ = []
            ew, ev_ = np.linalg.eig(Lh)
            for lam, mult in sorted(cluster(ew), key=lambda t: t[0].imag):
                P = nullspace(Lh - lam * np.eye(h), 1e-6)
                Pm = P @ P.conj().T
                rkp = np.linalg.matrix_rank(Pm @ V, tol=1e-6)
                qs_.append((round(float(lam.imag), 6), rkp))
            extra = f" (nicht L_G-invariant) Rang der Projektionen auf Ladungs-Eigenraeume q: {[t for t in qs_ if t[1]]}"
        print(f"   {nm_}: Dimension {d}; enthaelt span{{w0^k, conj w0^k}}: {kern_in}; ist gleich dem Kern-Paar (Dim 2): {eq}; L_G-invariant: {inv};{extra}")
    # Ladung-Umkehr direkt: Eigenmoden f (q) mit kappa_* f in Eigenraum -q
    ew, EVl = np.linalg.eig(Lh)
    cnt = {}
    for lam, mult in sorted(cluster(ew), key=lambda t: t[0].imag):
        P = nullspace(Lh - lam * np.eye(h), 1e-6)
        if P.shape[1] == 0:
            continue
        Pm = nullspace(Lh + lam * np.eye(h), 1e-6)  # Eigenraum -q
        KP = Kh @ P
        # Anteil von KP im Eigenraum -q: Dimension der Teilmenge von P mit K f in E_{-q}
        if Pm.shape[1] == 0:
            cnt[round(float(lam.imag), 6)] = 0; continue
        A = KP - Pm @ np.linalg.lstsq(Pm, KP, rcond=None)[0]
        cnt[round(float(lam.imag), 6)] = P.shape[1] - np.linalg.matrix_rank(A, tol=1e-8)
    print(f"   Moden f im Ladungs-Eigenraum q mit kappa_* f im Ladungs-Eigenraum -q (Dimension je q): {cnt}")


for n_, ks in ((4, (1, 2, 3, 4)), (8, (1, 2))):
    for k_ in ks:
        run_k3c(n_, k_)

# =========================================================================== K4
print("\n" + "=" * 110 + "\nK4: Wand-Algebra (+1, -1): Konjugation und Seiten\n" + "=" * 110)
GS = [+1, -1]
m = lambda x, y: mul(x, y, GS)
Eb = np.eye(4)
one_, j_, i_ = Eb[0], Eb[1], Eb[2]
k_ = m(j_, i_)
ep, em = (one_ + j_) / 2, (one_ - j_) / 2
npl, nmi = m(m(em, i_), ep), m(m(ep, i_), em)
B4 = np.array([ep, em, npl, nmi]).T
names4 = ["e+", "e-", "n+", "n-"]


def ko(v):
    c = np.linalg.solve(B4, v)
    return " + ".join(f"({c[q]:+.4g}) {names4[q]}" for q in range(4) if abs(c[q]) > 1e-12) or "0"


print(f"  i^2 = {m(i_, i_)}, j^2 = {m(j_, j_)}, k = j i = {k_}, k^2 = {m(k_, k_)}")
print(f"  e+ = {ep}, e- = {em}, n+ = e- i e+ = {npl}, n- = e+ i e- = {nmi}")
for nm_, v in (("e+", ep), ("e-", em), ("n+", npl), ("n-", nmi)):
    print(f"  conj({nm_}) = {conj(v)} = {ko(conj(v))}")
rng = np.random.default_rng(4800)
mx = 0
for _ in range(1000):
    x, y = rng.normal(size=4), rng.normal(size=4)
    mx = max(mx, np.abs(conj(m(x, y)) - m(conj(y), conj(x))).max())
print(f"  conj(xy) = conj(y) conj(x): max Rest ueber 1000 Zufallspaare {mx:.1e}")
mx = 0
for _ in range(1000):
    x, y = rng.normal(size=4), rng.normal(size=4)
    mx = max(mx, np.abs(conj(m(x, y)) - m(conj(x), conj(y))).max())
print(f"  (zur Kontrolle) conj(xy) = conj(x) conj(y)? max Rest {mx:.2e}  (nein erwartet)")
print("  Produkte links (n * e) und rechts (e * n):")
for nn, nv in (("n+", npl), ("n-", nmi)):
    for en, ev_ in (("e+", ep), ("e-", em)):
        a_, b_ = m(nv, ev_), m(ev_, nv)
        print(f"    {nn} {en} = {ko(a_)};   {en} {nn} = {ko(b_)}")
print("  Konjugierte Aussagen (conj(n e) = conj(e) conj(n)):")
for nn, nv in (("n+", npl), ("n-", nmi)):
    for en, ev_ in (("e+", ep), ("e-", em)):
        a_ = m(nv, ev_); b_ = m(conj(ev_), conj(nv))
        print(f"    conj({nn} {en}) = {ko(conj(a_))};  conj({en}) conj({nn}) = {ko(b_)};  Rest {np.abs(conj(a_) - b_).max():.1e}")
print("  Zusammenfassung (Linkswirkung L_n e = n*e, Rechtswirkung e*n):")
for nn, nv in (("n+", npl), ("n-", nmi)):
    zl = [en for en, ev_ in (("e+", ep), ("e-", em)) if np.abs(m(nv, ev_)).max() < 1e-12]
    zr = [en for en, ev_ in (("e+", ep), ("e-", em)) if np.abs(m(ev_, nv)).max() < 1e-12]
    print(f"    {nn}: L_{nn} annulliert {zl}; R_{nn} annulliert {zr}")
print("  Konjugation tauscht e+ <-> e-: conj(e+) = e-: " + str(np.abs(conj(ep) - em).max() < 1e-12) + ", conj(e-) = e+: " + str(np.abs(conj(em) - ep).max() < 1e-12)
      + ";  conj(n+) = -n+: " + str(np.abs(conj(npl) + npl).max() < 1e-12) + ", conj(n-) = -n-: " + str(np.abs(conj(nmi) + nmi).max() < 1e-12))
# Einbahn-Erzeuger: u = A n+ + B n- hat u^2 = -A B (k709); Einbahn (u^2 = 0) nur fuer A B = 0
Aa, Bb = 1.3, -0.7
u = Aa * npl + Bb * nmi
print(f"  u = A n+ + B n- (A={Aa}, B={Bb}): conj(u) = {ko(conj(u))}; u^2 = {m(u, u)[0]:+.4f} (= -AB = {-Aa*Bb:+.4f}); conj(u)^2 = {m(conj(u), conj(u))[0]:+.4f}")
einb_ok = True
for nm_, uu in (("n+", 1.7 * npl), ("n-", -0.4 * nmi)):
    cu = conj(uu)
    print(f"  Einbahn {nm_} (u^2 = {m(uu, uu)[0]:+.1e}): conj(u) = {ko(cu)}; conj(u)^2 = {m(cu, cu)[0]:+.1e}; liegt auf derselben Geraden {nm_}: {np.linalg.matrix_rank(np.array([cu, uu]), tol=1e-12) == 1}")
    einb_ok = einb_ok and np.abs(m(cu, cu)).max() < 1e-12 and np.linalg.matrix_rank(np.array([cu, uu]), tol=1e-12) == 1
print("  D1: 1 -> 1, e8 -> j. Kern-Strahl v(kappa_w) = cos 1 + sin j; Konjugation: Winkel -> -Winkel")
for kd in (45, 135, 30, 0, 90):
    kr = np.radians(kd)
    v = np.cos(kr) * one_ + np.sin(kr) * j_
    cv = conj(v)
    ang = np.degrees(np.arctan2(cv[1], cv[0]))
    print(f"    kappa_w = {kd:3d} Grad: v = {np.round(v, 6)}, conj(v) = {np.round(cv, 6)}, Winkel conj = {ang:+.4f} Grad, als Gerade mod 180: {ang % 180:.4f}")
v45 = ep * np.sqrt(2); v135 = np.cos(np.radians(135)) * one_ + np.sin(np.radians(135)) * j_
print(f"    v(45) = sqrt2 e+ : Rest {np.abs((np.cos(np.pi/4)*one_+np.sin(np.pi/4)*j_) - np.sqrt(2)*ep).max():.1e}; v(135) = -sqrt2 e-: Rest {np.abs(v135 + np.sqrt(2)*em).max():.1e}")
print(f"    conj(v(45)) = v(-45) = -v(135) -> gleiche Gerade wie v(135): {np.abs(conj(np.cos(np.pi/4)*one_+np.sin(np.pi/4)*j_) + v135).max() < 1e-12};  45 Grad <-> 135 Grad als Strahl/Gerade: JA/NEIN = {np.abs(conj(np.cos(np.pi/4)*one_+np.sin(np.pi/4)*j_) + v135).max() < 1e-12}")
print(f"  K4 formal: conj tauscht e+ <-> e-: {np.abs(conj(ep) - em).max() < 1e-12 and np.abs(conj(em) - ep).max() < 1e-12}; Einbahnen -> Einbahnen (conj(n+-) ~ n+-, u^2=0 erhalten): {einb_ok} "
      f"-> {'erfuellt' if (np.abs(conj(ep) - em).max() < 1e-12 and einb_ok) else 'nicht erfuellt'}")

# =========================================================================== K5
print("\n" + "=" * 110 + "\nK5: Kontrollzahlen\n" + "=" * 110)
x, gam, be = beta_mp(fl["G0"], fl["G0"](1))
print(f"  (G0, G0): x = {float(x):.10f}, gamma_L = {float(gam):.9f}, beta = {float(be):.9f}; |beta - 0.5494056| = {abs(float(be) - 0.5494056):.2e}; "
      f"auf 7 Stellen gleich: {abs(float(be) - 0.5494056) < 1e-6}")
x, gam, be = beta_mp(fl["L1"], fl["L1"](1))
print(f"  (L1, L1): x = {float(x):.10f}, gamma_L = {float(gam):.9f}, beta = {float(be):.9f}; 1/sqrt(3) = {1/np.sqrt(3):.9f}; |Delta| = {abs(float(be) - 1/np.sqrt(3)):.2e}")
print(f"  K5 formal (|Delta| < 1e-6 beide): {'erfuellt' if abs(float(beta_mp(fl['G0'], fl['G0'](1))[2]) - 0.5494056) < 1e-6 and abs(float(be) - 1/np.sqrt(3)) < 1e-6 else 'nicht erfuellt'}")
print(f"\nLaufzeit {time.time() - T0:.1f} s\nEnde k710.")
