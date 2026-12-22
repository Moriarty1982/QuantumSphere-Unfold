"""k912 (Test H637): HC-Klassen und Kopien. Vorab-Notiz: Vorab_H637_HC_Klassen_Kopien.md (nicht geaendert).
Aufruf: python3 k912_test_h637.py > k912_out.txt
Produkt wie k321: (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)).
Dieses Skript schreibt ausserdem k912_kopien_n6.csv und k912_bilddaten.json in den Skriptordner."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import csv, itertools, json, math, re, sys, time
from functools import lru_cache
from multiprocessing import Pool
from pathlib import Path
import numpy as np
import sympy as sp
from scipy.linalg import expm
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "hilbert_shift_felder_2026_11_24" / "generationszahl_h138"
T0 = time.time()

# ------------------------------------------------------------------ Produkt
def conj(x):
    y = -x.copy(); y[0] = x[0]; return y

def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])

@lru_cache(maxsize=None)
def bsign(i, j, N):
    """e_i e_j = bsign * e_{i^j}; dieselbe Rekursion auf Basiselementen."""
    if N == 1: return 1
    h = N // 2
    cj = lambda k: 1 if k == 0 else -1
    if i < h and j < h: return bsign(i, j, h)
    if i < h: return bsign(j - h, i, h)                     # d a
    if j < h: return cj(j) * bsign(i - h, j, h)             # b conj(c)
    return -cj(j - h) * bsign(j - h, i - h, h)              # -conj(d) b

@lru_cache(maxsize=None)
def table(N):
    C = np.zeros((N, N, N))
    for i in range(N):
        for j in range(N): C[i, j, i ^ j] = bsign(i, j, N)
    return C

E12 = bsign(1, 2, 8)

@lru_cache(maxsize=None)
def Mtab(n):
    """M_n(f_j,f_k)_l = Koeffizient von e_{8j+1} e_{8k+2} auf e_{8l+3}, geteilt durch das Vorzeichen von e1 e2."""
    N = 2 ** n; m = N // 8
    M = np.zeros((m, m, m), dtype=np.int64)
    for j in range(m):
        for k in range(m):
            for l in range(m):
                i1, i2 = 8 * j + 1, 8 * k + 2
                if (i1 ^ i2) == 8 * l + 3: M[j, k, l] = bsign(i1, i2, N) * E12
    return M

def Mv(n, v, w):
    return np.einsum('j,k,jkl->l', v, w, Mtab(n))

def emb(N, a, v):
    x = np.zeros(N)
    for k in range(N // 8): x[8 * k + 1:8 * k + 8] = v[k] * a
    return x

def basis(n, v):
    N = 2 ** n
    E = np.eye(N)
    return np.array([E[0]] + [emb(N, np.eye(7)[i], v) for i in range(7)])

@lru_cache(maxsize=None)
def Qt(n):
    N = 2 ** n; m = N // 8; C = table(N)
    idx = np.array([[8 * k + 1 + i for k in range(m)] for i in range(7)])
    Q = np.zeros((7, 7, m, m, N))
    for i in range(7):
        for j in range(7):
            Q[i, j] = C[np.ix_(idx[i], idx[j])]
    return Q

def defect_vec(v, n):
    N = 2 ** n
    v = v / np.linalg.norm(v)
    B = basis(n, v); P = B.T @ B
    Z = np.einsum('ijklx,k,l->ijx', Qt(n), v, v).reshape(49, N)
    return (Z - Z @ P).ravel()

def defect(n, v): return float(np.linalg.norm(defect_vec(v, n)))

def alt_norm(n, v, rng, K=50):
    """Alternator und Normdefekt wie k321 (50 Zufallspaare), Produkt ueber die Tabelle."""
    C = table(2 ** n)
    B = basis(n, v)
    XY = rng.normal(size=(K, 2, 8))
    X = XY[:, 0] @ B; Y = XY[:, 1] @ B
    def pm(a, b): return np.einsum('pj,pjk->pk', b, np.tensordot(a, C, axes=(1, 0)), optimize=True)
    XX = pm(X, X); XYp = pm(X, Y)
    alt = np.abs(pm(XX, Y) - pm(X, XYp)).max()
    nm = np.abs(np.linalg.norm(XYp, axis=1) - np.linalg.norm(X, axis=1) * np.linalg.norm(Y, axis=1)).max()
    return float(alt), float(nm)

def pc(j): return bin(j).count("1")

def alpha_matrix(n):
    """A[sigma, j] mit alpha_sigma(v) = sum_j A v_j (b_1 = niedrigstes Bit)."""
    k = n - 3
    sigs = list(itertools.product([1, -1], repeat=k - 1))
    A = np.zeros((len(sigs), 2 ** k), dtype=complex)
    for s, sig in enumerate(sigs):
        for j in range(2 ** k):
            val = 1j ** (j & 1)
            for a in range(2, k + 1):
                if (j >> (a - 1)) & 1: val *= sig[a - 2] * 1j
            A[s, j] = val
    return A

W = np.exp(2j * np.pi / 3)
PHN = ["0", "1", "w", "wb"]
PHV = [0, 1, W, np.conj(W)]

def predicted(n):
    """alle Tupel alpha in {0,1,w,wb}^R ohne Null; v normiert. Rueckgabe: Codes (K x R), v (K x m), r."""
    R = 2 ** (n - 4); m = 2 * R
    A = alpha_matrix(n)
    codes = np.array(list(itertools.product(range(4), repeat=R)))[1:]
    alpha = np.array(PHV, dtype=complex)[codes]
    # v reell mit A v = alpha: reelles lineares System (2R x 2R)
    Ar = np.vstack([A.real, A.imag])
    U = np.linalg.solve(Ar, np.hstack([alpha.real, alpha.imag]).T).T
    V = U / np.linalg.norm(U, axis=1)[:, None]
    r = (codes != 0).sum(1)
    return codes, V, r

def dist_to_set(v, V):
    d = np.minimum(np.linalg.norm(V - v, axis=1), np.linalg.norm(V + v, axis=1))
    k = int(np.argmin(d)); return float(d[k]), k

def sgn(x, tol=1e-9): return 0 if abs(x) < tol else (1 if x > 0 else -1)

def head(t): print("\n" + "=" * 100 + "\n" + t + "\n" + "=" * 100, flush=True)
def kv(k, v): print(f"{k} = {v}", flush=True)

def intervals(grid, mask):
    out = []; start = None
    for g, ok in zip(grid, mask):
        if ok and start is None: start = g
        if ok: last = g
        if not ok and start is not None:
            out.append((round(float(start), 2), round(float(last), 2))); start = None
    if start is not None: out.append((round(float(start), 2), round(float(last), 2)))
    return out

# ------------------------------------------------------------------ Suche (Teil I)
def _search_chunk(args):
    seedseq, starts = args
    rng = np.random.default_rng(seedseq)
    sols, nonconv = [], 0
    for _ in range(starts):
        v0 = rng.normal(size=8)
        res = least_squares(defect_vec, v0, args=(6,), xtol=1e-15, ftol=1e-15, gtol=1e-15)
        v = res.x / np.linalg.norm(res.x)
        if defect(6, v) < 1e-10:
            if not any(min(np.linalg.norm(v - w), np.linalg.norm(v + w)) < 1e-6 for w in sols): sols.append(v)
        else:
            nonconv += 1
    return sols, nonconv, starts

# ------------------------------------------------------------------ Hauptlauf
def main():
    crit = []   # (Kriterium, Messwert, Schwelle, erfuellt)
    bild = {}
    print("k912 (Test H637). Python", sys.version.split()[0], "numpy", np.__version__, "sympy", sp.__version__)
    head("Kontrolle: Basis-Vorzeichenrekursion gegen das Vektorprodukt wie k321")
    for n in (3, 4, 5, 6):
        N = 2 ** n; E = np.eye(N); err = 0.0
        for i in range(N):
            for j in range(N): err = max(err, np.abs(mul(E[i], E[j]) - table(N)[i, j]).max())
        kv(f"KONTROLLE_TAFEL_n{n}", err)
    kv("VORZEICHEN_e1e2_auf_e3", E12)

    # ---------------- Teil A
    head("Teil A (S1, S2, b1), n = 4")
    M4 = Mtab(4)
    for j in range(2):
        for k in range(2): print(f"  M4(f{j}, f{k}) = {M4[j, k].tolist()}")
    exp = {(0, 0): [1, 0], (0, 1): [0, -1], (1, 0): [0, -1], (1, 1): [-1, 0]}
    okM = all(M4[j, k].tolist() == exp[(j, k)] for j, k in exp)
    kv("M4_GLEICH_CONJ_ZW", okM)
    grid180 = np.arange(0, 18001) / 100.0
    D = np.array([defect(4, np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])) for t in grid180])
    zeros = [float(t) for t, d in zip(grid180, D) if d < 1e-10]
    kv("ABSCHLUSS_NULLSTELLEN_grad_0_bis_180", zeros)
    kv("ABSCHLUSS_kleinster_Defekt_ausserhalb_Nullstellen", float(D[D >= 1e-10].min()))
    print("  (180 Grad ist dieselbe Gerade wie 0 Grad)")
    rng = np.random.default_rng(6371)
    err = 0.0
    for _ in range(2000):
        v, w = rng.normal(size=2), rng.normal(size=2); v /= np.linalg.norm(v); w /= np.linalg.norm(w)
        s = lambda u: complex(u[0], u[1]) ** 2
        err = max(err, abs(s(Mv(4, v, w)) - np.conj(s(v) * s(w))))
    kv("S_PRODUKTREGEL_max_Abweichung_2000", err)
    x, y = sp.symbols('x y', real=True)
    fx = sp.solve(sp.Eq(2 * x ** 2 - 1, x), x)
    kv("FIXPUNKTE_x_2x2m1", fx)
    fs = sp.solve([x ** 2 - y ** 2 - x, -2 * x * y - y], [x, y], dict=True)
    kv("FIXPUNKTE_s_conj_s2", [(d[x], d[y]) for d in fs])
    for i, v_ in enumerate(sorted(fx)): kv(f"FIX_X_{i}", f"{float(v_):.15f}")
    kv("FIX_S_ANZAHL", len(fs))
    for i, (a_, b_) in enumerate(sorted((float(d[x]), float(d[y])) for d in fs)):
        kv(f"FIX_S_{i}_RE", f"{a_:.15f}"); kv(f"FIX_S_{i}_IM", f"{b_:.15f}")
    t1, t2 = sp.symbols('t1 t2', real=True)
    z = t1 + sp.I * t2
    s_ = sp.expand(z ** 2)
    diff = sp.expand(sp.conjugate(s_) ** 2 - s_)
    kv("SYMB_conj(s)^2-s", diff)
    th = sp.symbols('theta')
    sols_exact = [sp.pi * k / 3 for k in range(3)]
    kv("SYMB_Re_und_Im_bei_0_60_120", [sp.simplify(diff.subs({t1: sp.cos(a), t2: sp.sin(a)})) for a in sols_exact])
    # x = Re s: Geraden mit cos 2 theta in {1, -1/2}
    lines_x = sorted({float(t) for t in grid180[:-1] if abs(2 * math.cos(math.radians(2 * t)) ** 2 - 1 - math.cos(math.radians(2 * t))) < 1e-9})
    kv("GERADEN_aus_x_allein_grad", lines_x)
    zs = [t for t in zeros if t < 180]
    exact_equiv = zs == [0.0, 60.0, 120.0] and err < 1e-12 and okM
    kv("GERADEN_Abschluss_mod180", zs)
    crit.append(("b1", f"Abschluss-Nullstellen {zs}; Geraden aus 2x^2-1=x: {lines_x}; s-Regel max Abw. {err:.1e}",
                 "Abschluss <=> conj(s)^2=s exakt; x-Gleichung gibt dieselben drei Geraden", exact_equiv and lines_x == zs))
    print("  Hinweis: x = Re s allein unterscheidet theta und -theta (180-theta) nicht; Vergleich der Geradenmengen oben.")

    # ---------------- Teil B
    head("Teil B (S3, a): drei Kopien in S")
    kop = []
    for th_ in (0.0, 60.0, 120.0):
        s = np.exp(2j * np.radians(th_))
        kop.append(dict(theta=th_, Re_s=float(s.real), Im_s=float(s.imag), K_Re=sgn(s.real), K_Im=sgn(s.imag)))
        print(f"  theta={th_:6.1f}  s={s.real:+.12f}{s.imag:+.12f}i  K-Re={sgn(s.real):+d}  K-Im={sgn(s.imag):+d}")
    for i, k in enumerate(kop):
        kv(f"RE_S_{i}", f"{k['Re_s']:.15f}"); kv(f"IM_S_{i}", f"{k['Im_s']:.15f}")
    kre = [k["K_Re"] for k in kop]; kim = [k["K_Im"] for k in kop]
    aRe = sorted(kre) == [-1, 0, 1]; aIm = sorted(kim) == [-1, 0, 1]
    kv("K_Re", kre); kv("K_Im", kim); kv("a_Re", aRe); kv("a_Im", aIm)
    crit.append(("a-Re", str(kre), "jede Klasse -1,0,+1 genau einmal", aRe))
    crit.append(("a-Im", str(kim), "jede Klasse -1,0,+1 genau einmal", aIm))
    crit.append(("a", f"a-Re={aRe}, a-Im={aIm}", "a-Re oder a-Im", aRe or aIm))
    grid_ref = np.arange(0, 18000) / 100.0
    S3 = np.array([np.exp(2j * np.radians(t)) for t in (0, 60, 120)])
    good = [float(t) for t in grid_ref
            if sorted(sgn((np.exp(-2j * np.radians(t)) * s).real) for s in S3) == [-1, 0, 1]]
    kv("BEZUGSACHSEN_je_einmal_grad", good)
    def exact_signs(tr):
        out = []
        for k in range(3):
            c = sp.cos(sp.Rational(2, 180) * sp.pi * (60 * k - tr))
            c = sp.nsimplify(c) if c == 0 else c
            out.append(0 if c.equals(0) else (1 if c.evalf(40) > 0 else -1))
        return sorted(out)
    cand = [15, 45, 75, 105, 135, 165]
    ex_ok = all(exact_signs(sp.Integer(a)) == [-1, 0, 1] for a in cand)
    # Nullstellen der drei Kosinus exakt und Mitten der Zwischenintervalle
    mids = [exact_signs(sp.Integer(a)) == [-1, 0, 1] for a in (0, 30, 60, 90, 120, 150)]
    zr = set()
    u = sp.symbols('u', real=True)
    for k in range(3):
        for sol in sp.solveset(sp.cos(sp.pi * (60 * k - u) / 90), u, sp.Interval.Ropen(0, 180)):
            zr.add(sol)
    kv("SYMB_Nullstellen_der_drei_Kosinus_grad", sorted(zr))
    kv("SYMB_je_einmal_an_15_45_75_105_135_165", ex_ok)
    kv("SYMB_je_einmal_an_Zwischenpunkten_0_30_60_90_120_150", mids)
    print("  Zwischen zwei Nullstellen sind alle drei Vorzeichen ungleich 0, also nie alle drei Klassen.")
    kv("HC_ACHSE_45_dabei", 45.0 in good); kv("BLOCKACHSE_0_dabei", 0.0 in good)
    for i, a in enumerate(good): kv(f"BEZUG_{i}", f"{a:.6f}")
    bild["kopien"] = kop
    bild["gegen_kopien"] = []
    for th_ in (30.0, 90.0, 150.0):
        s = np.exp(2j * np.radians(th_))
        bild["gegen_kopien"].append(dict(theta=th_, Re_s=float(s.real), Im_s=float(s.imag), K_Re=sgn(s.real), K_Im=sgn(s.imag)))
    bild["bezugsachsen_je_einmal_grad"] = good

    # ---------------- Teil C
    head("Teil C (S4, b2): HC-Buchstaben")
    N = 16; E = np.eye(N)
    mt = lambda a, b: np.einsum('i,j,ijk->k', a, b, table(N))
    L8 = np.array([mt(E[8], E[k]) for k in range(N)]).T
    R8 = np.array([mt(E[k], E[8]) for k in range(N)]).T
    C16 = np.diag([1.0] * 8 + [-1.0] * 8)
    JB = L8 @ C16; JL = np.linalg.inv(L8) @ R8; X = R8 @ C16; G = -0.5 * L8 - R8
    letters = {"L8": L8, "R8": R8, "C16": C16, "J_B": JB, "X": X, "J_L": JL}
    def restrict(M, i):
        idx = [i, i + 8]
        rest = [a for a in range(16) if a not in idx]
        assert np.abs(M[np.ix_(rest, idx)]).max() < 1e-12, "Ebene nicht invariant"
        return M[np.ix_(idx, idx)]
    maps = {"z": lambda z: z, "-z": lambda z: -z, "iz": lambda z: 1j * z, "-iz": lambda z: -1j * z,
            "zbar": lambda z: np.conj(z), "-zbar": lambda z: -np.conj(z), "i zbar": lambda z: 1j * np.conj(z),
            "-i zbar": lambda z: -1j * np.conj(z)}
    def name_of(A):
        for nm_, f in maps.items():
            if all(np.abs(A @ np.array([z.real, z.imag]) - np.array([f(z).real, f(z).imag])).max() < 1e-12
                   for z in (1 + 0j, 0 + 1j)): return nm_
        return "?"
    act = {}
    for nm_, M in letters.items():
        rs = [restrict(M, i) for i in range(1, 8)]
        same = all(np.array_equal(np.round(r), np.round(rs[0])) for r in rs)
        act[nm_] = rs[0]
        print(f"  {nm_:4s} auf span(e_i, e_i+8), i=1..7: fuer alle i gleich: {same}; Matrix {np.round(rs[0]).astype(int).tolist()}; z -> {name_of(rs[0])}")
    theta_of = lambda v: float(np.degrees(np.arctan2(v[1], v[0])) % 180)
    bild["hc_buchstaben"] = {}
    for nm_, A in act.items():
        imgs = {}
        for t in (0, 30, 60, 90, 120, 150):
            v = A @ np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
            imgs[str(t)] = round(theta_of(v), 4) % 180
        bild["hc_buchstaben"][nm_] = dict(z_abbildung=name_of(A), bild_der_geraden_grad=imgs)
        print(f"  {nm_:4s} Geradenbilder: {imgs}")
    bild["J_B_eigengeraden"] = []
    for nm_ in ("J_B", "X"):
        A = act[nm_]
        for t in (45, 135, 0, 90):
            v = np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
            w_ = A @ v
            lam = float(v @ w_)
            if np.abs(w_ - lam * v).max() < 1e-12:
                kv(f"EIGENGERADE_{nm_}_{t}grad_Eigenwert", round(lam, 12))
                if nm_ == "J_B": bild["J_B_eigengeraden"].append(dict(theta=t, eigenwert=round(lam)))
        ev, evec = np.linalg.eig(A)
        print(f"  {nm_}: numpy Eigenwerte {np.round(ev.real, 12).tolist()}, Winkel {[round(theta_of(evec[:, k].real), 4) for k in range(2)]}")
    # Gruppe
    key = lambda M: tuple(np.round(M).astype(int).ravel().tolist())
    gens = [np.round(M).astype(np.int64) for M in letters.values()]
    for M in letters.values(): assert np.abs(M - np.round(M)).max() < 1e-12
    group = {key(np.eye(16)): np.eye(16, dtype=np.int64)}
    front = list(group.values())
    while front:
        new = []
        for a in front:
            for g in gens:
                b = g @ a; k = key(b)
                if k not in group: group[k] = b; new.append(b)
        front = new
    G_ = list(group.values())
    kv("GRUPPE_ORDNUNG_auf_S", len(G_))
    imgs2 = {key(restrict(g, 1)): restrict(g, 1) for g in G_}
    kv("GRUPPE_ORDNUNG_Bild_Richtungsebene_Vektoren", len(imgs2))
    lineimg = {}
    for a in imgs2.values():
        k = min(tuple(a.ravel().tolist()), tuple((-a).ravel().tolist()))
        lineimg[k] = a
    kv("GRUPPE_ORDNUNG_auf_Geraden", len(lineimg))
    def order(M):
        P = M.copy(); o = 1
        while not np.array_equal(P, np.eye(len(M), dtype=np.int64)):
            P = P @ M; o += 1
        return o
    from collections import Counter
    kv("ELEMENTORDNUNGEN_auf_S", dict(sorted(Counter(order(g) for g in G_).items())))
    kv("ELEMENTORDNUNGEN_Richtungsebene", dict(sorted(Counter(order(a) for a in imgs2.values()).items())))
    kv("ELEMENTORDNUNGEN_Geraden", dict(sorted(Counter((1 if np.array_equal(np.abs(a), np.eye(2)) and a[0, 0] == a[1, 1] else
                                                      (2 if np.array_equal(np.abs(a @ a), np.eye(2)) and (a @ a)[0, 0] == (a @ a)[1, 1] else order(a)))
                                                     for a in lineimg.values()).items())))
    COP = [0, 60, 120]; ANTI = [30, 90, 150]
    def image_lines(a):
        out = []
        for t in COP:
            v = a @ np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
            out.append(round(theta_of(v), 4) % 180)
        return out
    def perm_of(a):
        im = image_lines(a)
        if all(min(abs(i - c) for c in COP) < 1e-3 or abs(i - 180) < 1e-3 for i in im):
            return tuple(int(round(i / 60)) % 3 for i in im)
        return None
    cyc = [(1, 2, 0), (2, 0, 1)]
    n_cyc = n_anti = n_keep = 0; perms = Counter()
    print("  Bild der Kopien-Geraden (0,60,120) je Bild-Element auf der Richtungsebene:")
    for a in imgs2.values():
        im = image_lines(a); p = perm_of(a)
        print(f"    {np.round(a).astype(int).tolist()} z->{name_of(a):8s} Bilder {im}  auf sich: {p is not None}  Permutation {p}")
    for g in G_:
        a = restrict(g, 1); p = perm_of(a)
        if p is not None: n_keep += 1; perms[p] += 1; n_cyc += p in cyc
        if all(min(abs(i - c) for c in ANTI) < 1e-3 for i in image_lines(a)): n_anti += 1
    kv("ELEMENTE_auf_S_Kopienmenge_erhaltend", n_keep)
    kv("ELEMENTE_auf_S_Permutationen", {str(k): v for k, v in perms.items()})
    kv("ELEMENTE_auf_S_zyklisch", n_cyc)
    kv("ELEMENTE_auf_S_auf_Gegenkopien", n_anti)
    crit.append(("b2", f"Elemente mit zyklischer Vertauschung: {n_cyc} von {len(G_)}", ">= 1", n_cyc > 0))
    print("  Uhr (Vergleich, kein HC-Buchstabe): G = -L8/2 - R8")
    for label, t in (("2pi/3", 2 * np.pi / 3), ("2pi", 2 * np.pi)):
        U = expm(t * G)
        for plane, idx in (("Richtungsebene i=1", [1, 9]), ("Kern span(e0,e8)", [0, 8])):
            A = U[np.ix_(idx, idx)]
            ang = math.degrees(math.atan2(A[1, 0], A[0, 0]))
            print(f"    t={label}: {plane}: Matrix {np.round(A, 9).tolist()}, Drehwinkel {ang:+.6f} Grad")
    Ut = expm(2 * np.pi / 3 * G)
    A = Ut[np.ix_([1, 9], [1, 9])]
    kv("UHR_Permutation_t_2pi_3", perm_of(A))
    print("  Nichtselektiver HC-Schritt rho -> (rho + J_B rho J_B)/2 auf der Richtungsebene")
    J = act["J_B"]; sz = np.diag([1.0, -1.0]); sx = np.array([[0.0, 1], [1, 0]])
    v45 = np.array([1, 1]) / math.sqrt(2); v135 = np.array([-1, 1]) / math.sqrt(2)
    worst_re = worst_im = worst_p = 0.0
    for t in list(np.arange(0, 180, 0.5)):
        v = np.array([np.cos(np.radians(t)), np.sin(np.radians(t))]); r0 = np.outer(v, v)
        r1 = 0.5 * (r0 + J @ r0 @ J.T)
        p45, p135 = v45 @ r0 @ v45, v135 @ r0 @ v135
        worst_re = max(worst_re, abs(np.trace(r1 @ sz))); worst_im = max(worst_im, abs(np.trace(r1 @ sx) - np.trace(r0 @ sx)))
        worst_p = max(worst_p, abs((p45 - p135) - np.trace(r0 @ sx)))
        if t in (0, 60, 120):
            print(f"    theta={t:5.1f}: vor (Re s, Im s)=({np.trace(r0 @ sz):+.9f}, {np.trace(r0 @ sx):+.9f}); nach ({np.trace(r1 @ sz):+.9f}, {np.trace(r1 @ sx):+.9f}); p45={p45:.9f}, p135={p135:.9f}, p45-p135={p45 - p135:+.9f}")
    kv("HC_Schritt_Raster_0.5grad_max_Re_nach", worst_re)
    kv("HC_Schritt_Raster_max_Aenderung_Im", worst_im)
    kv("HC_Schritt_max_(p45-p135)-Im_s", worst_p)
    print("    Benennung: p45 = J_B-Eigenrichtung 45 Grad (Eigenwert -1), p135 = 135 Grad (Eigenwert +1); Im s = p45 - p135.")

    # ---------------- Teil D
    head("Teil D (b3): Klassenpaar unter s -> conj(s)^2")
    g = np.arange(0, 18000) / 100.0
    pairs = []
    for t in g:
        s = np.exp(2j * np.radians(t)); s2 = np.conj(s) ** 2
        pairs.append((sgn(s.real) == sgn(s2.real), sgn(s.imag) == sgn(s2.imag)))
    pairs = np.array(pairs)
    bild["teil_D"] = {}
    for nm_, mask in (("Paar", pairs[:, 0] & pairs[:, 1]), ("K_Re_allein", pairs[:, 0]), ("K_Im_allein", pairs[:, 1])):
        iv = intervals(g, mask)
        print(f"  {nm_}: Anteil {mask.mean():.6f} ({int(mask.sum())} von {len(g)} Rasterpunkten)")
        print(f"    Intervalle (Grad, Rasterpunkte von..bis): {iv}")
        kv(f"ANTEIL_{nm_}", f"{mask.mean():.10f}")
        bild["teil_D"][nm_] = dict(anteil=float(mask.mean()), intervalle_grad=iv)
    sel = [float(t) for t, m_ in zip(g, pairs[:, 0] & pairs[:, 1]) if m_]
    b3 = sel == [0.0, 60.0, 120.0]
    crit.append(("b3", f"Anteil gleichbleibender Richtungen {len(sel) / len(g):.6f}", "Menge = genau die drei Kopien-Geraden", b3))

    # ---------------- Teil E
    head("Teil E (S5): Produkte zweier Kopien")
    vs3 = [np.array([np.cos(np.radians(60 * j)), np.sin(np.radians(60 * j))]) for j in range(3)]
    rng = np.random.default_rng(6372)
    def rand_pq():
        p = rng.normal(size=7); p /= np.linalg.norm(p)
        q = rng.normal(size=7); q -= (q @ p) * p; q /= np.linalg.norm(q)
        return p, q
    pqs = [(np.eye(7)[0], np.eye(7)[1])] + [rand_pq() for _ in range(20)]
    all_ok = True
    for j in range(3):
        for k in range(3):
            ls = Counter(); resmax = 0.0
            for p, q in pqs:
                prod = mul(emb(16, p, vs3[j]), emb(16, q, vs3[k]))
                best = []
                for l in range(3):
                    Bm = np.array([emb(16, np.eye(7)[i], vs3[l]) for i in range(7)])
                    best.append(np.linalg.norm(prod - Bm.T @ (Bm @ prod)))
                l = int(np.argmin(best)); ls[l] += 1; resmax = max(resmax, best[l])
            exp_l = (-(j + k)) % 3
            all_ok &= (dict(ls) == {exp_l: len(pqs)} and resmax < 1e-10)
            print(f"  (j,k)=({j},{k}): l = {dict(ls)} (erwartet {exp_l}), groesster Rest {resmax:.1e}")
    kv("S5_alle_wie_erwartet", all_ok)

    # ---------------- Teil F
    head("Teil F (S6, c1): Strukturformel")
    c1 = True
    for n in range(4, 9):
        N = 2 ** n; m = N // 8; bad = 0
        for j in range(m):
            for k in range(m):
                i1, i2 = 8 * j + 1, 8 * k + 2
                if not ((i1 ^ i2) == 8 * (j ^ k) + 3 and bsign(i1, i2, N) == (-1) ** pc(j | k)): bad += 1
        kv(f"F_ABWEICHUNGEN_n{n}", bad); kv(f"F_PAARE_n{n}", m * m)
        c1 &= bad == 0
    crit.append(("c1", "Abweichungen n=4..8 siehe F_ABWEICHUNGEN", "0 (exakt)", c1))
    for n in (4, 5, 6):
        N = 2 ** n; m = N // 8; worst = 0.0
        for _ in range(20):
            p, q = rand_pq()
            pq = mul(np.r_[0, p], np.r_[0, q])[1:]
            for j in range(m):
                for k in range(m):
                    fj, fk = np.eye(m)[j], np.eye(m)[k]
                    lhs = np.einsum('i,j,ijk->k', emb(N, p, fj), emb(N, q, fk), table(N))
                    worst = max(worst, np.abs(lhs - emb(N, pq, Mtab(n)[j, k])).max())
        kv(f"F_(p x f_j)(q x f_k)_max_Abw_n{n}", worst)
    rng = np.random.default_rng(6373)
    for n in range(4, 9):
        A = alpha_matrix(n); m = 2 ** (n - 3); worst = 0.0
        for _ in range(200):
            v, w_ = rng.normal(size=m), rng.normal(size=m); v /= np.linalg.norm(v); w_ /= np.linalg.norm(w_)
            worst = max(worst, np.abs(A @ Mv(n, v, w_) - np.conj((A @ v) * (A @ w_))).max())
        kv(f"F_KOMPONENTEN_max_Abw_n{n}", worst)

    # ---------------- Teil G
    head("Teil G (c2): vorhergesagte Geraden")
    pred = {}
    c2 = True
    bild["turm"] = {}
    for n in (4, 5, 6, 7):
        R = 2 ** (n - 4); m = 2 * R
        codes, V, r = predicted(n); pred[n] = (codes, V, r)
        K = len(V)
        cnt = dict(sorted(Counter(int(a) for a in r).items()))
        kv(f"N_{n}", K); kv(f"OKT_{n}", int((r == R).sum()))
        for a, b in cnt.items():
            kv(f"N_{n}_r{a}", b); kv(f"LAMBDA_{n}_r{a}", f"{math.sqrt(R / a):.15f}")
        bild["turm"][str(n)] = dict(N=K, je_r={str(a): b for a, b in cnt.items()})
        # exakt in Q(sqrt3): u = (A + B sqrt3)/(2R), M(u,u) = u und |u|^2 = r/R
        if n <= 6:
            Am = alpha_matrix(n)
            Ar = np.rint(np.vstack([Am.real, Am.imag])).astype(np.int64)
            assert np.array_equal(Ar @ Ar.T, R * np.eye(2 * R, dtype=np.int64))
            tre = np.array([0, 2, -1, -1]); tim = np.array([0, 0, 1, -1])   # 2*alpha = tre + i tim sqrt3
            Aint = (Ar.T @ np.hstack([tre[codes], np.zeros_like(codes)]).T).T
            Bint = (Ar.T @ np.hstack([np.zeros_like(codes), tim[codes]]).T).T
            # Ar^-1 = Ar^T / R, daher u = (Aint + Bint sqrt3)/(2R)
            M = Mtab(n)
            MM = lambda a, b: np.einsum('pj,pk,jkl->pl', a, b, M)
            e1 = MM(Aint, Aint) + 3 * MM(Bint, Bint) - 2 * R * Aint
            e2 = MM(Aint, Bint) + MM(Bint, Aint) - 2 * R * Bint
            sq_a = (Aint ** 2 + 3 * Bint ** 2).sum(1); sq_b = (2 * Aint * Bint).sum(1)
            ex1 = int(np.count_nonzero(e1)) + int(np.count_nonzero(e2))
            ex2 = int(np.count_nonzero(sq_a - 4 * R * r)) + int(np.count_nonzero(sq_b))
            kv(f"G_EXAKT_n{n}_Reste_M(u,u)-u", ex1)
            kv(f"G_EXAKT_n{n}_Reste_|u|^2-r/R", ex2)
            Vex = (Aint + Bint * math.sqrt(3)) / (2 * R)
            Vex /= np.linalg.norm(Vex, axis=1)[:, None]
            kv(f"G_EXAKT_n{n}_max_Abw_zu_Gleitkomma_v", float(np.abs(Vex - V).max()))
            c2 &= ex1 == 0 and ex2 == 0
        lam = np.sqrt(R / r)
        res = np.abs(np.einsum('pj,pk,jkl->pl', V, V, Mtab(n), optimize=True) - lam[:, None] * V).max()
        kv(f"G_max_|M(v,v)-lambda v|_n{n}_alle_{K}", float(res)); c2 &= res < 1e-10
        # Verschiedenheit
        md = 9.0
        for s0 in range(0, K, 2000):
            P = np.abs(V[s0:s0 + 2000] @ V.T)
            P[np.arange(P.shape[0]), np.arange(s0, s0 + P.shape[0])] = -1
            md = min(md, float(np.sqrt(max(0.0, 2 - 2 * P.max()))))
        kv(f"G_kleinster_Abstand_zweier_Geraden_n{n}", md); c2 &= md > 1e-6
        # voller Defekt
        rng = np.random.default_rng(637)
        idx = range(K) if n <= 6 else np.sort(rng.choice(K, 500, replace=False))
        dmax = max(defect(n, V[i]) for i in idx)
        kv(f"G_voller_Abschlussdefekt_max_n{n}_({len(list(idx))}_Geraden)", dmax); c2 &= dmax < 1e-10
        # Alternator / Norm
        rng = np.random.default_rng(6374)
        if n <= 6: sample = list(range(K))
        else:
            sample = []
            for a in sorted(cnt):
                ids = np.where(r == a)[0]
                sample += list(ids if len(ids) <= 200 else np.sort(rng.choice(ids, 200, replace=False)))
        an = [alt_norm(n, V[i], rng) for i in sample]
        okt = np.array([a < 1e-9 and b < 1e-9 for a, b in an])
        want = np.array([r[i] == R for i in sample])
        mism = int((okt != want).sum())
        print(f"  n={n}: Alternator/Normdefekt an {len(sample)} Geraden: oktonionisch {int(okt.sum())}, mit r=R {int(want.sum())}, Widersprueche {mism}")
        for a in sorted(cnt):
            sel_ = [k_ for k_, i in enumerate(sample) if r[i] == a]
            print(f"    r={a}: {len(sel_)} geprueft, Alternator min/max {min(an[k_][0] for k_ in sel_):.2e}/{max(an[k_][0] for k_ in sel_):.2e}, Norm min/max {min(an[k_][1] for k_ in sel_):.2e}/{max(an[k_][1] for k_ in sel_):.2e}")
        kv(f"G_OKT_Widersprueche_n{n}", mism); c2 &= mism == 0
        if n == 6:
            for a_ in (1, 2, 3, 4):
                k_ = int(np.where(r == a_)[0][0]); av = an[sample.index(k_)][0]
                kv(f"ALT_NULL_n6_r{a_}", int(av < 1e-9))
        print(f"  [Zeit {time.time() - T0:.0f} s]", flush=True)
    crit.append(("c2", "Werte in Teil G", "Defekt<1e-10, lambda^2=R/r, oktonionisch genau r=R", bool(c2)))

    # ---------------- Teil H
    head("Teil H (c3, blind): alte Richtungen aus k321_out.txt und k321_out_n6.txt")
    pat = r"v = \[([^\]]*)\].*?Alternator ([0-9.e+-]+), Norm ([0-9.e+-]+)"
    def parse(txt):
        out = []
        for m_ in re.finditer(pat, txt, re.S):
            v = np.array([float(a) for a in m_.group(1).replace('\n', ' ').split(',')])
            out.append((v / np.linalg.norm(v), float(m_.group(2)), float(m_.group(3))))
        return out
    t45 = (OLD / "k321_out.txt").read_text()
    sec = {}
    for n in (4, 5):
        a = t45.index(f"=== n = {n} ")
        b = t45.index("o_%d " % n, a)
        sec[n] = parse(t45[a:b])
    sec[6] = parse((OLD / "k321_out_n6.txt").read_text())
    c3 = True; old_idx = {}
    for n in (4, 5, 6):
        codes, V, r = pred[n]; R = 2 ** (n - 4)
        res = [dist_to_set(v, V) for v, _, _ in sec[n]]
        dmax = max(d for d, _ in res); inside = sum(d < 1e-5 for d, _ in res)
        uniq = {k for d, k in res if d < 1e-5}
        old_idx[n] = uniq
        kv(f"H_ALT_n{n}_gelesen", len(sec[n])); kv(f"H_ALT_n{n}_Abstand_kleiner_1e-5", inside)
        kv(f"H_ALT_n{n}_groesster_Abstand", dmax); kv(f"H_ALT_n{n}_verschiedene_Geraden", len(uniq))
        rc = Counter(int(r[k]) for _, k in res)
        kv(f"H_ALT_n{n}_je_r", dict(sorted(rc.items())))
        okold = [a < 1e-9 for _, a, _ in sec[n]]
        okboth = [a < 1e-9 and b < 1e-9 for _, a, b in sec[n]]
        mism = sum(o != (r[k] == R) for o, (_, k) in zip(okold, res))
        kv(f"H_ALT_n{n}_Marke_oktonionisch_(Alternator<1e-9)", sum(okold))
        kv(f"H_ALT_n{n}_Marke_Alternator_und_Norm<1e-9", sum(okboth))
        kv(f"H_ALT_n{n}_davon_r=R", sum(1 for o, (_, k) in zip(okold, res) if o and r[k] == R))
        kv(f"H_ALT_n{n}_Widersprueche_Marke_gegen_r=R", int(mism))
        missing = Counter(int(r[k]) for k in range(len(V)) if k not in uniq)
        kv(f"H_ALT_n{n}_damals_fehlend_je_r", dict(sorted(missing.items())))
        c3 &= inside == len(sec[n]) and mism == 0
    s3 = vs3
    for n, deg in ((6, 3), (5, 2)):
        codes, V, r = pred[n]
        for order_ in ("kron(a,b,..)", "kron(..,b,a)"):
            prods = []
            for tup in itertools.product(range(3), repeat=deg):
                seq = [s3[t] for t in tup]
                if order_ == "kron(..,b,a)": seq = seq[::-1]
                v = seq[0]
                for u in seq[1:]: v = np.kron(v, u)
                prods.append(v)
            res = [dist_to_set(v, V) for v in prods]
            dist = len({k for _, k in res})
            print(f"  n={n}: {len(prods)} Produkte, {order_}: groesster Abstand {max(d for d, _ in res):.2e}, verschiedene Geraden {dist}, je r {dict(Counter(int(r[k]) for _, k in res))}, davon damals gefunden {sum(1 for _, k in res if k in old_idx[n])}")
            c3 &= max(d for d, _ in res) < 1e-5
    crit.append(("c3", f"n=4/5/6 in der Menge: {[sum(dist_to_set(v, pred[n][1])[0] < 1e-5 for v, _, _ in sec[n]) for n in (4,5,6)]} von {[len(sec[n]) for n in (4,5,6)]}",
                 "alle Abstand<1e-5; die 79 oktonionischen haben r=4", bool(c3)))

    # ---------------- Teil I
    head("Teil I (c4, blind): neue Suche n = 6, 3000 Starts")
    Qt(6); table(64)
    t = time.time(); _search_chunk((np.random.SeedSequence(99999), 20)); per = (time.time() - t) / 20
    ncpu = os.cpu_count() or 1
    kv("I_Laufzeit_je_Start_s_(20_Probestarts,_eigene_Saat_99999,_nicht_gezaehlt)", f"{per:.3f}")
    kv("I_Prozesse", ncpu); kv("I_Schaetzung_Minuten", f"{per * 3000 / ncpu / 60:.1f}")
    codes, V, r = pred[6]
    new_idx = set(); c4 = None
    if per * 3000 / ncpu / 60 > 40:
        print("  ABBRUCH: absehbar laenger als 40 Minuten.")
    else:
        nchunk = 30
        seeds = np.random.SeedSequence(637).spawn(nchunk)
        print(f"  Saat: np.random.SeedSequence(637).spawn({nchunk}), je Block {3000 // nchunk} Starts; verteilt auf {ncpu} Prozesse.")
        t = time.time(); sols = []; nonconv = 0; total = 0
        with Pool(ncpu) as pool:
            for bi, (s_, nc, st) in enumerate(pool.imap(_search_chunk, [(s, 3000 // nchunk) for s in seeds])):
                nonconv += nc; total += st
                for v in s_:
                    if not any(min(np.linalg.norm(v - w), np.linalg.norm(v + w)) < 1e-6 for w in sols): sols.append(v)
                print(f"    Block {bi + 1:2d}/{nchunk}: Starts {total}, verschiedene Geraden {len(sols)}, ohne Konvergenz {nonconv}", flush=True)
        kv("I_Laufzeit_s", f"{time.time() - t:.0f}")
        res = [dist_to_set(v, V) for v in sols]
        outside = sum(d > 1e-6 for d, _ in res)
        new_idx = {k for d, k in res if d <= 1e-6}
        kv("I_STARTS", total); kv("I_GEFUNDEN", len(sols)); kv("I_AUSSERHALB", outside)
        kv("I_groesster_Abstand", max(d for d, _ in res))
        kv("I_je_r_gefunden", dict(sorted(Counter(int(r[k]) for k in new_idx).items())))
        kv("I_ohne_Konvergenz", nonconv)
        c4 = outside == 0 and total == 3000
        crit.append(("c4", f"gefunden {len(sols)}, ausserhalb {outside}, Starts {total}", "keine ausserhalb der 255", c4))
    crit.append(("c", f"c1={c1}, c2={bool(c2)}, c3={bool(c3)}, c4={c4}", "c1 bis c4", bool(c1 and c2 and c3 and c4)))

    # CSV
    lam6 = np.sqrt(4 / r)
    with open(HERE / "k912_kopien_n6.csv", "w", newline="") as f:
        w_ = csv.writer(f, lineterminator="\n")
        w_.writerow(["index", "r", "lambda"] + [f"alpha_{''.join('+' if s > 0 else '-' for s in sig)}" for sig in itertools.product([1, -1], repeat=2)]
                    + [f"v{j}" for j in range(8)] + ["gefunden_H138", "gefunden_k912"])
        for k in range(len(V)):
            w_.writerow([k, int(r[k]), f"{lam6[k]:.6f}"] + [PHN[c] for c in codes[k]] + [f"{a:.6f}" for a in np.round(V[k], 6) + 0.0]
                        + ["ja" if k in old_idx[6] else "nein", "ja" if k in new_idx else "nein"])
    bild["n6_je_r"] = {str(a): dict(vorhergesagt=int((r == a).sum()), damals_H138=sum(1 for k in old_idx[6] if r[k] == a),
                                    neue_suche=sum(1 for k in new_idx if r[k] == a)) for a in (1, 2, 3, 4)}

    # ---------------- Teil J
    head("Teil J (e, S7, Zusaetze, kein Kriterium)")
    print("  (1) Klassen-Muster s_sigma = (alpha_sigma/lambda)^2")
    for n in (4, 5, 6):
        codes_, V_, r_ = pred[n]; A = alpha_matrix(n); R = 2 ** (n - 4)
        S = ((V_ @ A.T) / np.sqrt(R / r_)[:, None]) ** 2
        pr = {tuple(sgn(a.real) for a in row) for row in S}
        pi = {tuple(sgn(a.imag) for a in row) for row in S}
        pb = {(tuple(sgn(a.real) for a in row), tuple(sgn(a.imag) for a in row)) for row in S}
        kv(f"J_MUSTER_n{n}_Geraden", len(V_)); kv(f"J_MUSTER_n{n}_K_Re", len(pr)); kv(f"J_MUSTER_n{n}_K_Im", len(pi)); kv(f"J_MUSTER_n{n}_beide", len(pb))
    print("  (2) H -> O: Q_v = span(1) + Im H x v")
    C8 = table(8)
    def qdef(t):
        c, s = math.cos(math.radians(t)), math.sin(math.radians(t))
        B = np.zeros((4, 8)); B[0, 0] = 1
        for i in (1, 2, 3): B[i, i] = c; B[i, i + 4] = s
        Z = np.einsum('ai,bj,ijk->abk', B, B, C8).reshape(16, 8)
        return np.linalg.norm(Z - Z @ B.T @ B)
    qz = [float(t) for t in grid180 if qdef(t) < 1e-10]
    kv("J_HO_abgeschlossen_bei_grad", qz)
    print("  (3) Kern span(e_8j)")
    rng = np.random.default_rng(6375)
    for n in (5, 6, 7):
        N = 2 ** n; idx = list(range(0, N, 8)); d = len(idx); C = table(N)
        closed = all(((a ^ b) % 8 == 0) for a in idx for b in idx)
        CK = C[np.ix_(idx, idx, idx)]
        pm = lambda a, b: np.einsum('i,j,ijk->k', a, b, CK)
        alt = nm = ass = 0.0
        for _ in range(200):
            a, b, c_ = rng.normal(size=d), rng.normal(size=d), rng.normal(size=d)
            alt = max(alt, np.abs(pm(pm(a, a), b) - pm(a, pm(a, b))).max())
            nm = max(nm, abs(np.linalg.norm(pm(a, b)) - np.linalg.norm(a) * np.linalg.norm(b)))
            ass = max(ass, np.abs(pm(pm(a, b), c_) - pm(a, pm(b, c_))).max())
        print(f"    n={n}: Dimension {d}, abgeschlossen {closed}, Alternator {alt:.2e}, Normdefekt {nm:.2e}, Assoziator {ass:.2e}")
    print("  (4) n = 6: senkrechte Mengen und Winkel")
    codes, V, r = pred[6]
    Gm = np.abs(V @ V.T)
    def cliques(nodes):
        adj = {a: {b for b in nodes if b != a and Gm[a, b] < 1e-9} for a in nodes}
        best = [];
        def bk(Rr, P, Xx):
            if not P and not Xx:
                best.append(sorted(Rr)); return
            piv = max(P | Xx, key=lambda u: len(adj[u] & P))
            for u in list(P - adj[piv]):
                bk(Rr | {u}, P & adj[u], Xx & adj[u]); P = P - {u}; Xx = Xx | {u}
        bk(set(), set(nodes), set())
        mx = max(len(c) for c in best)
        return mx, [c for c in best if len(c) == mx]
    mx, cl = cliques(list(range(255)))
    kv("J_o6_groesste_senkrechte_Menge", mx); kv("J_Zahl_solcher_Mengen", len(cl))
    kv("J_oktonionische_Mitglieder_je_Menge", sorted({sum(int(r[k] == 4) for k in c) for c in cl}))
    types = Counter()
    for c in cl:
        sup = Counter(tuple(int(a != 0) for a in codes[k]) for k in c)
        types[tuple(sorted((sum(s), m_) for s, m_ in sup.items()))] += 1
    kv("J_Traeger_Typen_((Traegergroesse,Anzahl)):Zahl_der_Mengen", {str(k): v for k, v in types.items()})
    print("    Beispielmenge:", [(int(k), "".join(PHN[c] + " " for c in codes[k]).strip()) for k in cl[0]])
    mx81, cl81 = cliques([k for k in range(255) if r[k] == 4])
    kv("J_senkrechte_Menge_unter_81", mx81)
    okperp = int(sum(1 for i in range(255) for j in range(i + 1, 255) if r[i] == 4 and r[j] == 4 and Gm[i, j] < 1e-9))
    kv("J_senkrechte_Paare_oktonionisch", okperp)
    iu = np.triu_indices(255, 1)
    ang = sorted(set(float(a) for a in np.round(np.degrees(np.arccos(np.clip(Gm[iu], 0, 1))), 4)))
    last = [ln for ln in (OLD / "k321_out_n6.txt").read_text().splitlines() if "auftretende Winkel" in ln][-1]
    old_ang = [float(a) for a in re.findall(r"np\.float64\(([0-9.]+)\)", last)]
    kv("J_Winkel_neu", ang); kv("J_Winkel_Zahl", len(ang)); kv("J_Winkel_alt_Zahl", len(old_ang))
    kv("J_Winkel_fehlen", [a for a in old_ang if not any(abs(a - b) < 2e-4 for b in ang)])
    kv("J_Winkel_kommen_dazu", [a for a in ang if not any(abs(a - b) < 2e-4 for b in old_ang)])
    crit.append(("d", "Bestandsfrage, nicht durch diese Rechnung geprueft (Stand Vorab-Notiz: keine Stelle)", "Bestandsstelle vorhanden", "nicht gerechnet"))
    with open(HERE / "k912_bilddaten.json", "w") as f: json.dump(bild, f, indent=1)

    head("Tabelle: Kriterium | Messwert | Schwelle | erfuellt (nach Wortlaut der Vorab-Notiz, ohne Urteil)")
    for k, m_, s_, ok in crit:
        print(f"{k:5s} | {m_} | {s_} | {'ja' if ok is True else ('nein' if ok is False or (not isinstance(ok, str) and not ok) else ok)}")
    print(f"\n[Gesamtlaufzeit {time.time() - T0:.0f} s]")

if __name__ == "__main__":
    main()
