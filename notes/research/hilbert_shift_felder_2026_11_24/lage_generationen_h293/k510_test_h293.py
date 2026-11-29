# k510 (H293): Lage der Generationen. Kantenstroeme als Kommutatoren der Generationsfelder; Gerade gegen Nicht-Gerade.
# Aufruf: python3 k510_test_h293.py > k510_out.txt   (Vorab-Notiz: Vorab_H293_Lage_Generationen.md)
import os, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))

def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):                                       # Wandprodukt (Cayley-Dickson), rekursiv
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
def basis(i): v = np.zeros(16); v[i] = 1.0; return v
TT = np.array([[mul_rek(basis(i), basis(j)) for j in range(16)] for i in range(16)])   # Strukturtensor, nur zur Beschleunigung
def mul(x, y): return np.tensordot(x, TT, 1).T @ y   # Summe x_i y_j TT[i, j, k]
def mulop(x, y): return mul(y, x)                       # Gegenalgebra
_rng = np.random.default_rng(510)
for _ in range(20):
    _x, _y = _rng.normal(size=16), _rng.normal(size=16); assert np.allclose(mul(_x, _y), mul_rek(_x, _y))   # schnelles Produkt = rekursives Produkt
E8 = basis(8)
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
def Gmat(m, swap=False):
    f = (lambda x: -0.5 * m(x, E8) - m(E8, x)) if swap else (lambda x: -0.5 * m(E8, x) - m(x, E8))
    return np.array([f(basis(i)) for i in range(16)]).T
Gm = Gmat(mul)
def jab(a, b): M = np.zeros((3, 3), complex); M[a, b] = 1j; M[b, a] = -1j; return M
EDGES = [(0, 1), (1, 2), (0, 2)]; J = [jab(*e) for e in EDGES]
CF = {}
for x in range(3):
    for y in range(3):
        if x == y: continue
        Cm = J[x] @ J[y] - J[y] @ J[x]
        coef = [np.real(np.trace((1j * J[g]).conj().T @ Cm)) / 2.0 for g in range(3)]
        assert np.allclose(sum(c * 1j * J[g] for g, c in enumerate(coef)), Cm)
        CF[(x, y)] = coef

def resid(delta, trip, sigma, m=mul, G=Gm, orient=1):
    """Pruefgleichung [sY_e, sY_f] = lam c s (2G) Y_g mit Y_ab = 1/2 [U_a, U_b], U_k = u(orient 2 pi k/3 - delta, n_k)."""
    U = [u(orient * 2 * np.pi * k / 3 - delta, trip[k]) for k in range(3)]
    Y = [0.5 * (m(U[a], U[b]) - m(U[b], U[a])) for (a, b) in EDGES]
    Ls, Rs = [], []
    for (x, y), coef in CF.items():
        Ls.append(m(Y[x], Y[y]) - m(Y[y], Y[x]))
        Rs.append(sigma * sum(c * 2 * (G @ Y[g]) for g, c in enumerate(coef)))
    Ls, Rs = np.array(Ls), np.array(Rs)
    if np.sum(Ls ** 2) < 1e-20 or np.sum(Rs ** 2) < 1e-20: return 1.0, 0.0
    lam = np.sum(Ls * Rs) / np.sum(Rs * Rs)
    return float(np.sqrt(np.sum((Ls - lam * Rs) ** 2) / np.sum(Ls ** 2))), float(lam)
def loes(delta, trip, **kw):
    out = []
    for sg in (1, -1):
        r, lam = resid(delta, trip, sg, **kw)
        if r < 1e-9 and lam > 0: out.append(sg)
    return out

print("=" * 100); print("H293 (k510)  Lage der Generationen: Kantenstroeme Y_ab = 1/2 [U_a, U_b]; Gerade (G) gegen Nicht-Gerade (N)"); print("=" * 100)
e = [basis(i) for i in range(16)]
def idx(v): k = int(np.argmax(np.abs(v))); return k, int(np.sign(v[k]))
LINES = sorted({tuple(sorted((a, b, idx(mul(e[a], e[b]))[0]))) for a in range(1, 8) for b in range(1, 8) if a != b})
NONCOL = [t for t in itertools.combinations(range(1, 8), 3) if t not in LINES]
print(f"\nVorpruefung: {len(LINES)} Geraden {LINES}; {len(NONCOL)} Basis-Tripel, die keine Gerade sind")
k12, s12 = idx(mul(e[1], e[2])); print(f"  e1 e2 = {'+' if s12 > 0 else '-'}e{k12}")
tG = {"(G) n2 = +n0 n1": (e[1], e[2], s12 * e[k12]), "(G) n2 = -n0 n1": (e[1], e[2], -s12 * e[k12])}
tN = {"(N) e1, e2, e4": (e[1], e[2], e[4])}
ALL = {**tN, **tG}
# Stromrichtungen und Moufang-Probe
for name, trip in ALL.items():
    U = [u(2 * np.pi * k / 3 - 0.3, trip[k]) for k in range(3)]
    desc = []
    for (a, b) in EDGES:
        Y = 0.5 * (mul(U[a], U[b]) - mul(U[b], U[a])); c = 3 - a - b
        k, s = idx(mul(trip[a], trip[b]))
        desc.append(f"Y{a}{b}: Richtung {'+' if s > 0 else '-'}e{k}, Rest gegen u(2 pi {c}/3 + 2 delta, n_a n_b) = {np.abs(Y - u(2*np.pi*c/3 + 0.6, mul(trip[a], trip[b]))).max():.0e}")
    mf = mul(mul(trip[1], trip[2]), mul(trip[0], trip[2])); k, s = idx(mf); k2, s2 = idx(mul(trip[0], trip[1]))
    print(f"  {name}: " + "; ".join(desc) + f";  (n1 n2)(n0 n2) = {'+' if s * s2 > 0 else '-'} n0 n1")

print("\nT1 (nicht blind): delta in [0, 360) Grad, Schritt 0,25, bei denen die Pruefgleichung loesbar ist (Rest < 1e-9, lambda > 0)")
grid = np.arange(0, 360, 0.25)
for name, trip in ALL.items():
    sols = [(float(d), sg, round(resid(np.radians(d), trip, sg)[1], 6)) for d in grid for sg in loes(np.radians(d), trip)]
    print(f"  {name}: {len(sols)} Loesungen (delta, sigma, lambda):")
    print("     " + " ".join(f"({d:g},{sg:+d},{lam:g})" for d, sg, lam in sols))
    print(f"     Rest bei delta = 0: sigma +1 {resid(0, trip, 1)[0]:.3f}, sigma -1 {resid(0, trip, -1)[0]:.3f};  bei 30 Grad: {resid(np.pi/6, trip, 1)[0]:.3f}, {resid(np.pi/6, trip, -1)[0]:.3f}")

print("\nT2 (Vorzeichen, Erwartung notiert: (N) +1, (G) -1): sigma bei delta = +pi/12")
D = np.pi / 12; sig = {}
for name, trip in ALL.items():
    rr = {sg: resid(D, trip, sg) for sg in (1, -1)}; sig[name] = loes(D, trip)
    print(f"  {name}: sigma +1: Rest {rr[1][0]:.1e}, lambda {rr[1][1]:+.4f};  sigma -1: Rest {rr[-1][0]:.1e}, lambda {rr[-1][1]:+.4f}  -> loesend {sig[name]};  bei delta = -pi/12: {loes(-D, trip)}")

print("\nT3 (blind): alle Basis-Tripel, 6 Reihenfolgen, 8 Vorzeichenmuster; sigma bei delta = +pi/12")
def sweep(trips):
    cnt = {}; per = {}
    for t in trips:
        for perm in itertools.permutations(t):
            for sg in itertools.product((1, -1), repeat=3):
                trip = tuple(s * e[i] for s, i in zip(sg, perm))
                key = tuple(loes(D, trip)); cnt[key] = cnt.get(key, 0) + 1
                per.setdefault(t, {}).setdefault(key, 0); per[t][key] += 1
    return cnt, per
cN, pN = sweep(NONCOL); cG, pG = sweep(LINES)
print(f"  (N) {sum(cN.values())} Faelle: Verteilung der loesenden sigma {dict((str(list(k)), v) for k, v in cN.items())}")
print(f"  (G) {sum(cG.values())} Faelle: Verteilung der loesenden sigma {dict((str(list(k)), v) for k, v in cG.items())}")
def split(per, trips):
    return {str(t): {str(list(k)): v for k, v in per[t].items()} for t in trips}
mixedN = [t for t in NONCOL if len(pN[t]) > 1]; mixedG = [t for t in LINES if len(pG[t]) > 1]
print(f"  (N) Tripel mit gemischtem Vorzeichen: {len(mixedN)} von {len(NONCOL)};  (G): {len(mixedG)} von {len(LINES)}")
# woran haengt das Vorzeichen? Reihenfolge (gerade/ungerade Permutation), Vorzeichenmuster (Produkt)
def parity(p): return (-1) ** sum(1 for i in range(3) for j in range(i) if p[j] > p[i])
for lab, trips in (("(N)", NONCOL), ("(G)", LINES)):
    tab = {}
    for t in trips:
        for perm in itertools.permutations(t):
            for sg in itertools.product((1, -1), repeat=3):
                trip = tuple(s * e[i] for s, i in zip(sg, perm))
                k, s = idx(mul(mul(trip[0], trip[1]), trip[2]))
                hand = s if k == 0 else 0            # (n0 n1) n2 = -+1 auf Geraden; 0 sonst
                key = (parity(perm) * (1 if list(perm) == sorted(perm) or True else 1), int(np.prod(sg)), hand, tuple(loes(D, trip)))
                tab[key] = tab.get(key, 0) + 1
    print(f"  {lab} (Paritaet der Reihenfolge, Produkt der Vorzeichen, (n0 n1) n2, loesende sigma): Anzahl")
    for key in sorted(tab, key=str): print(f"       {key}: {tab[key]}")

print("\nT4 (blind): Zwischenlagen n2 = cos(chi) tau n0 n1 + sin(chi) e4; kleinster Rest ueber delta (Schritt 0,25 Grad) und sigma")
gridr = np.radians(grid)
for tau in (1, -1):
    row = []
    for chi in (0, 1, 5, 15, 30, 45, 60, 75, 85, 89, 90):
        n2 = np.cos(np.radians(chi)) * tau * s12 * e[k12] + np.sin(np.radians(chi)) * e[4]
        trip = (e[1], e[2], n2)
        best = min((resid(d, trip, sg)[0], float(np.degrees(d)), sg) for d in gridr for sg in (1, -1) if resid(d, trip, sg)[1] > 0)
        s15 = loes(D, trip)
        row.append(f"chi {chi}: Rest {best[0]:.2e} (delta {best[1]:g}, sigma {best[2]:+d}), bei 15 Grad loesend {s15}")
    print(f"  tau = {tau:+d}:"); [print("     " + r) for r in row]

print("\nT5 (blind): was dreht sigma um? Loesende sigma bei delta = +pi/12 (in Klammern bei -pi/12)")
Gop_keep = Gm; Gop_swap = Gmat(mulop, swap=False)     # in der Gegenalgebra: -1/2 L'(e8) - R'(e8) = -1/2 R(e8) - L(e8)
VAR = {"Grundfall": {}, "(a) Kopien im Gegensinn (Phasen -2 pi k/3)": {"orient": -1}, "(c) i := -2G": {"G": -Gm},
       "(d) Gegenalgebra, G unveraendert": {"m": mulop}, "(e) Gegenalgebra, L und R in G vertauscht": {"m": mulop, "G": Gop_swap}}
for vn, kw in VAR.items():
    print(f"  {vn}: " + "; ".join(f"{name}: {loes(D, trip, **kw)} ({loes(-D, trip, **kw)})" for name, trip in ALL.items()))
print("  (b) delta -> -delta: die Klammerwerte der Zeile Grundfall")
print(f"  Kontrolle: G der Gegenalgebra mit Vertauschung gegen G: Eigenwerte i/2-Sorte gleich? max |G_swap - G| = {np.abs(Gop_swap - Gm).max():.2f}; "
      f"G_swap^2 = G^2: {np.allclose(Gop_swap @ Gop_swap, Gm @ Gm)}")
# (a) im Detail: alle Faelle
for lab, trips in (("(N)", NONCOL), ("(G)", LINES)):
    for vn, kw in VAR.items():
        cnt = {}
        for t in trips:
            for perm in itertools.permutations(t):
                for sg in itertools.product((1, -1), repeat=3):
                    key = str(loes(D, tuple(s * e[i] for s, i in zip(sg, perm)), **kw)); cnt[key] = cnt.get(key, 0) + 1
        print(f"     {lab} alle Faelle, {vn}: {cnt}")

print("\nT6 (nicht blind): Gesamtmodell (k485) fuer s = +1 und s = -1")
K485 = os.path.join(HERE, "..", "bit_suche_h268", "k485_test_h268.py")
ns = {"__name__": "k485_import", "__file__": K485}
cwd = os.getcwd(); os.chdir(os.path.dirname(K485))
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(K485).read(), ns)
os.chdir(cwd)
for s in (1, -1):
    r = ns["case"](s, 1, "id", False); print(ns["line"](f"s = {s:+d} (s_b +1, pi = id, ohne K)", r) + f"  im Fenster: {r['ok']}")

print("\nT7 (blind): gemessene Phase delta_e = pi/12 - phi, phi = 0,0395773")
PHI = 0.0395773
for name, trip in ALL.items():
    rr = {sg: resid(D - PHI, trip, sg) for sg in (1, -1)}
    best = [sg for sg in (1, -1) if rr[sg][1] > 0][0]        # Rest ist fuer beide sigma gleich; es zaehlt lambda > 0
    print(f"  {name}: Rest sigma +1 {rr[1][0]:.6f} (lambda {rr[1][1]:+.5f}); sigma -1 {rr[-1][0]:.6f} (lambda {rr[-1][1]:+.5f}); sigma mit lambda > 0: {best:+d};  Vergleich sin(6 phi) = {np.sin(6*PHI):.6f}, sin(3 phi) = {np.sin(3*PHI):.6f}, tan(6 phi) = {np.tan(6*PHI):.6f}")
print("Ende k510.")
