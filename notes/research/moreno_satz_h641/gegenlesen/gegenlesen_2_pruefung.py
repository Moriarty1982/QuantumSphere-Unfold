"""Gegenlesen 2 (Angriff) zu beweis_v5_r158.tex. Eigene Implementierung, exakt in int64,
wo nicht 'float' dabeisteht. Aufruf: python3 gegenlesen_2_pruefung.py > gegenlesen_2_out.txt"""
import itertools, sys
import numpy as np
rng = np.random.default_rng(20261223)
P = 2147483629  # Primzahl fuer Raenge: Rang mod P <= Rang ueber Q
bad = 0
def chk(name, ok, extra=""):
    global bad
    bad += (not ok)
    print(("PASS " if ok else "FAIL ") + name + (" | " + extra if extra else "")); sys.stdout.flush()

# --- Verdopplung, Vektoren in der letzten Achse ---
def conj(x):
    y = -x; y[..., 0] = x[..., 0]; return y
def mul(x, y):
    n = x.shape[-1]
    if n == 1: return x * y
    h = n // 2
    a, b, c, d = x[..., :h], x[..., h:], y[..., :h], y[..., h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))], -1)
def ip(x, y): return (x * y).sum(-1)
def ass(x, y, z): return mul(mul(x, y), z) - mul(x, mul(y, z))
def eq(x, y): return bool(np.array_equal(x, y))
def real(r, N):
    o = np.zeros(np.shape(r) + (N,), np.int64); o[..., 0] = r; return o
def pure(x): x = x.copy(); x[..., 0] = 0; return x
def inD(x): x = pure(x); x[..., x.shape[-1] // 2] = 0; return x
def U(N): v = np.zeros(N, np.int64); v[N // 2] = 1; return v

def nasty(k, cap=200):
    """boesartige Vektoren: 0, reell, Basis, u, 1+u, e_i+-e_j (Nullteiler), Rest zufaellig duenn"""
    N = 2 ** k; E = np.eye(N, dtype=np.int64)
    L = [0 * E[0], E[0], -3 * E[0], E[0] + U(N), U(N), 2 * U(N) - E[N - 1]] + list(E)
    if N >= 16:
        L += [E[1] + E[10], E[5] + E[14], E[4] - E[15], E[3] + E[10], E[6] - E[15]]
    for _ in range(12):
        i, j = rng.integers(0, N, 2); L.append(E[i] + E[j]); L.append(E[i] - E[j])
    L = np.array(L)
    if len(L) > cap: L = np.concatenate([L[:12], L[rng.choice(np.arange(12, len(L)), cap - 12, False)]])
    return L
def triples(k, m=1500):
    N = 2 ** k; A = nasty(k)
    r = [rng.integers(-3, 4, (m, N)) for _ in range(3)]
    s = [A[rng.integers(0, len(A), 3 * m)] for _ in range(3)]
    t = [np.concatenate([a, b]) for a, b in zip(r, s)]
    if k >= 4:   # echte Nullteilerpaare (xy=0, xz=0), auch in die obere Haelfte verschoben
        for q in range(600):
            i, j, s_, l1, l2, t_ = z4[rng.integers(len(z4))]; off = 16 * rng.integers(0, N // 16)
            for r_ in t: r_[-1 - q] = 0
            t[0][-1 - q][[i, j]] = [1, s_]; t[1 + q % 2][-1 - q][[off + l1, off + l2]] = [1, t_]
            t[2 - q % 2][-1 - q] = rng.integers(-2, 3, N)
    # gleiche/abhaengige Eintraege
    t[1][:50] = t[0][:50]; t[2][50:100] = -2 * t[0][50:100]; t[1][100:150] = conj(t[0][100:150])
    return t

print("== 1 Kontrollen der Implementierung")
E3, E4 = np.eye(8, dtype=np.int64), np.eye(16, dtype=np.int64)
x = rng.integers(-3, 4, (3000, 8)); y = x[::-1]; chk("A3 Kompositionsalgebra |xy|=|x||y|", eq(ip(mul(x, y), mul(x, y)), ip(x, x) * ip(y, y)))
z4 = [(i, j, s, k_, l, t) for i in range(1, 16) for j in range(i + 1, 16) for k_ in range(1, 16) for l in range(k_ + 1, 16)
      for s in (1, -1) for t in (1, -1) if not mul(E4[i] + s * E4[j], E4[k_] + t * E4[l]).any()]
print("  geordnete Nullteilerpaare e_i+-e_j in A4:", len(z4), "Beispiel", z4[0])
chk("A4 hat Nullteiler dieser Form (168 Paare x 2 Ordnungen)", len(z4) == 336, str(len(z4)))
for k in range(0, 7):
    N = 2 ** k; E = np.eye(N, dtype=np.int64)
    T = mul(E[:, None, :], E[None, :, :]); i, j = np.indices((N, N))
    chk(f"L155.3 k={k}: e_xe_y=+-e_(x^y)", eq(abs(T), np.eye(N, dtype=np.int64)[i ^ j]))

print("== 2 Lemmata 4-8, k=0..6, je 6000 Tripel (1500 zufaellig, 4500 boesartig)")
for k in range(0, 7):
    N = 2 ** k; x, y, z = triples(k); a, b = pure(x), pure(y)
    chk(f"L4a k={k}", eq(ip(mul(x, y), z), ip(y, mul(conj(x), z))) and eq(ip(mul(x, y), z), ip(x, mul(z, conj(y)))))
    chk(f"L4b k={k}", eq(ip(mul(a, y), z), -ip(y, mul(a, z))) and eq(ip(mul(y, a), z), -ip(y, mul(z, a)))
        and eq(ip(mul(a, y), mul(a, y)), -ip(y, mul(a, mul(a, y)))))
    pq, qp = mul(a, b), mul(b, a)
    chk(f"L4c k={k}", eq(mul(a, a), real(-ip(a, a), N)) and eq(pq + qp, real(-2 * ip(a, b), N)) and eq(pq[..., 0], -ip(a, b)))
    chk(f"L5a k={k}", eq(mul(mul(x, y), x), mul(x, mul(y, x))))
    chk(f"L5b k={k}", eq(ass(x, y, z), -ass(z, y, x)))
    chk(f"L5c k={k}", eq(mul(b, mul(b, z)), mul(mul(z, b), b)))
    # (*) : a rein, b,d beliebig; dazu die vier Faelle
    d = z
    for nm, B_, D_ in (("voll", y, d), ("re/re", y - pure(y), d - pure(d)), ("re/im", y - pure(y), pure(d)),
                       ("im/re", pure(y), d - pure(d)), ("im/im", pure(y), pure(d))):
        l = mul(mul(conj(D_), B_), a) + mul(conj(B_), mul(D_, a)); r = mul(a, mul(conj(B_), D_)) + mul(mul(a, conj(D_)), B_)
        if not eq(l, r): chk(f"(*) {nm} k={k}", False)
    chk(f"(*) alle vier Faelle + voll k={k}", True)
    E = np.eye(N, dtype=np.int64)
    if k < 6 or True:
        s = sum(ip(mul(x[-400:], E[i]), mul(x[-400:], E[i])) for i in range(N)); chk(f"L6 k={k}", eq(s, N * ip(x[-400:], x[-400:])))
    # L8 mit X in A_{k+1}
    c, dd = z, x[::-1].copy()
    X = np.concatenate([a, b], -1); Y = np.concatenate([c, dd], -1)
    A = lambda v: mul(a, mul(a, v)) + mul(b, mul(b, v)); S = lambda v: ass(a, v, b)
    chk(f"L8 k={k}", eq(mul(X, mul(X, Y)), np.concatenate([A(c) + S(conj(dd)), A(dd) - S(conj(c))], -1))
        and eq(mul(mul(X, X), Y), -(ip(X, X))[:, None] * Y))
    if k == 0: continue
    u = U(N); w, v = inD(x), inD(y); h = N // 2; z1, z2 = z[..., :h], z[..., h:]
    zu, uz = mul(z, u), mul(u, z)
    chk(f"L7a k={k}", eq(zu, np.concatenate([-z2, z1], -1)) and eq(uz, np.concatenate([-conj(z2), conj(z1)], -1))
        and eq(mul(zu, u), -z) and eq(ip(zu, zu), ip(z, z)) and eq(mul(u, uz), -z))
    com = (zu == uz).all(-1); inC = ~(inD(z).any(-1))
    chk(f"L7b k={k}", eq(com, inC), f"{int(com.sum())} kommutieren")
    chk(f"L7c k={k}", eq(mul(zu, w), -mul(mul(z, w), u)))
    chk(f"L7d k={k}", eq(mul(w, uz), -mul(u, mul(w, z))))
    wu = mul(w, u)
    chk(f"L7e k={k}", eq(wu, -mul(u, w)) and eq(wu, inD(wu)) and eq(mul(w, mul(v, u)), mul(u, mul(w, v))))
    # Notwendigkeit der Voraussetzungen
    def viol(l, r): return int((l != r).any(-1).sum())
    print(f"  ohne Voraussetzung k={k} (Zahl der Verletzungen): L7c w bel. {viol(mul(zu,x),-mul(mul(z,x),u))},"
          f" L7d w bel. {viol(mul(x,uz),-mul(u,mul(x,z)))}, L7e w rein statt D {viol(mul(a,mul(v,u)),mul(u,mul(a,v)))},"
          f" L7e w' rein {viol(mul(w,mul(b,u)),mul(u,mul(w,b)))}, L5c b bel. {viol(mul(y,mul(y,z)),mul(mul(z,y),y))},"
          f" L4c p bel. {viol(mul(x,x),real(-ip(x,x),N))}")

print("== 3 Zwischengleichungen des Beweises von (B), |a|^2 mitskaliert")
for k in range(2, 7):
    N = 2 ** k; u = U(N); x, y, z = triples(k); a, b1 = inD(x), inD(y); n2 = ip(a, a)[:, None]
    au = mul(a, u)
    chk(f"k={k} a(au)=-|a|^2u, (a,u,u)=0", eq(mul(a, au), -n2 * u) and not ass(a, u + 0 * a, u).any())
    chk(f"k={k} (a,u,b')=u(ab')-(ab')u", eq(ass(a, u + 0 * a, b1), mul(u, mul(a, b1)) - mul(mul(a, b1), u)))
    H = [real(np.ones(len(a), np.int64), N), a, au, u + 0 * a]
    chk(f"k={k} H orthogonal, |au|=|a|", all(not ip(H[i], H[j]).any() for i in range(4) for j in range(i)) and eq(ip(au, au), ip(a, a)))
    X = inD(z); X = n2 * X - ip(X, a)[:, None] * a - ip(X, au)[:, None] * au
    ax = mul(a, X)
    chk(f"k={k} x in H^perp: ax in D, xa=-ax", eq(ax, inD(ax)) and eq(mul(X, a), -ax), f"{int(X.any(-1).sum())} Faelle x!=0")
    chk(f"k={k} (a,x,u)=-2u(ax)", eq(ass(a, X, u), -2 * mul(u, ax)))
    chk(f"k={k} (ax)a~=-u(a(ax)), a(xa~)=u(a(ax))", eq(mul(ax, au), -mul(u, mul(a, ax))) and eq(mul(a, mul(X, au)), mul(u, mul(a, ax))))
    chk(f"k={k} (a,x,a~)=-2u(a(ax))", eq(ass(a, X, au), -2 * mul(u, mul(a, ax))))
    s, q = rng.integers(-3, 4, (2, len(a), 1)); bb = -s * au + q * u
    chk(f"k={k} (a,x,b)=2u(s a(ax)-q ax)", eq(ass(a, X, bb), 2 * mul(u, s * mul(a, ax) - q * ax)))
    chk(f"k={k} <a(ax),ax>=0", not ip(mul(a, ax), ax).any())
    print(f"  k={k}: x nur in D statt H^perp verletzt (a,x,u)=-2u(ax) in {int((ass(a,inD(z),u)!=-2*mul(u,mul(a,inD(z)))).any(-1).sum())} Faellen;"
          f" ax=0 mit a,x!=0 in {int(((~ax.any(-1))&X.any(-1)&a.any(-1)).sum())} Faellen (Nullteiler)")

def rankp(M):
    M = [[int(v) % P for v in r] for r in M]; rk = 0; M = np.array(M, dtype=object)
    for c in range(M.shape[1]):
        nz = [r for r in range(rk, len(M)) if M[r, c]]
        if not nz: continue
        M[[rk, nz[0]]] = M[[nz[0], rk]]; M[rk] = M[rk] * pow(int(M[rk, c]), -1, P) % P
        for r in range(rk + 1, len(M)):
            if M[r, c]: M[r] = (M[r] - M[r, c] * M[rk]) % P
        rk += 1
    return rk
def famil(n, extra):
    """reine a: alle Basis-, alle e_i+-e_j (n<=4; sonst Stichprobe), Quaternionen-Tripel, zufaellig"""
    N = 2 ** n; E = np.eye(N, dtype=np.int64)
    two = [E[i] + s * E[j] for i in range(1, N) for j in range(i + 1, N) for s in (1, -1)]
    if len(two) > 210: two = [two[i] for i in rng.choice(len(two), 120, False)]
    L = list(E[1:]) + two
    for _ in range(15):
        i, j = rng.choice(np.arange(1, N), 2, False); L.append(E[i] + 2 * E[j] - 3 * E[i ^ j])
    L += [pure(rng.integers(-3, 4, N)) for _ in range(extra)]
    L += [2 * U(N) + E[1] - E[N - 1]]
    return [l for l in L if l.any()]
print("== 4a (B) fuer festes a gegen ALLE b: Kern von b -> S_{a,b} exakt")
for n, ex in ((2, 20), (3, 40), (4, 40), (5, 8)):
    N = 2 ** n; E = np.eye(N, dtype=np.int64); F = famil(n, ex); res = {}
    for a in F:
        T = ass(a, E[:, None, :], E[None, :, :])      # [x,b,out]
        M = T.transpose(1, 0, 2).reshape(N, -1); G = M @ M.T   # Gram, Rang ueber Q = Rang M
        res.setdefault(N - rankp(G), 0); res[N - rankp(G)] += 1
    print(f"  n={n}: {len(F)} a; Kerndimension:Anzahl {res}")
    if n >= 3: chk(f"n={n}: Kern immer span(1,a), also kein Gegenbeispiel zu (B) mit diesen a", set(res) == {2})
    if n == 2: chk("n=2: Kern ganz A2 (S=0), n>=3 noetig, Verfahren findet Gegenbeispiele", set(res) == {4})
print("== 4b Aus ab' in span(1,u), (a,a,b)=0, b perp 1,a folgt b in span(a~,u): Loesungsraum exakt 2-dimensional")
for n in (3, 4, 5):
    N = 2 ** n; E = np.eye(N, dtype=np.int64); u = U(N); res = {}
    F = [f for f in (inD(f) for f in famil(n, 25)) if f.any()]
    for a in F:
        R1 = inD(mul(a, inD(E))); R2 = ass(a, a + 0 * E, E); R3 = np.stack([E[:, 0], E @ a], 1)
        M = np.concatenate([R1, R2, R3], 1); G = M @ M.T; dim = N - rankp(G)
        au = mul(a, u); isin = not (au @ M).any() and not (u @ M).any()
        res[(dim, isin)] = res.get((dim, isin), 0) + 1
    chk(f"n={n}: {len(F)} a", set(res) == {(2, True)}, str(res))

print("== 4c float: min ueber b perp 1,a von ||S_{a,b}||_F^2 (|a|=|b|=1), minimiert ueber a")
from scipy.optimize import minimize
for n, starts in ((3, 10), (4, 40), (5, 12)):
    N = 2 ** n; E = np.eye(N); T = mul(E[:, None, :], E[None, :, :])   # e_i e_j
    C1 = np.einsum('ixm,mbo->ixbo', T, T) - np.einsum('xbm,imo->ixbo', T, T)
    C1 = C1.reshape(N, -1)
    def f(v):
        v = v.copy(); v[0] = 0; v /= np.linalg.norm(v)
        M = (v @ C1).reshape(N, N, N).transpose(1, 0, 2).reshape(N, -1); G = M @ M.T
        w, V = np.linalg.eigh(G); lam = w[2]; b = V[:, 2]
        # Gradient: d/da b^T G b
        r = b @ M; K = (C1.reshape(N, N, N, N).transpose(0, 2, 1, 3).reshape(N, N, -1)); g = 2 * (np.einsum('ibz,b->iz', K, b) @ r)
        g = g - (g @ v) * v; g[0] = 0
        return lam, g
    vals = []; 
    for t in range(starts):
        v0 = rng.normal(size=N) if t % 2 else (E[1 + t % (N - 1)] + rng.normal(size=N) * .05 + E[(3 * t + 2) % N])
        v0[0] = 0; v0 /= np.linalg.norm(v0)
        v = v0; lam, g = f(v); st = .02
        for it in range(150 if n < 5 else 60):
            w = v - st * g; w[0] = 0; w /= np.linalg.norm(w); l2, g2 = f(w)
            if l2 < lam: v, lam, g, st = w, l2, g2, st * 1.5
            else: st *= .5
            if st < 1e-9: break
        vals.append(lam)
    print(f"  n={n}: Startwerte {starts}, kleinster gefundener Wert {min(vals):.6f}, groesster {max(vals):.6f}")
    chk(f"n={n}: Minimum deutlich > 0", min(vals) > 1e-3)

print("== 4d Aus dem Beweis folgende Schranke: fuer b=-s a~+q u ist ||S||_F^2 >= 4 q^2 (2^n-4) + 4 s^2 sum|a(ax)|^2")
for n in (3, 4, 5):
    N = 2 ** n; E = np.eye(N, dtype=np.int64); u = U(N); ok = True; mins = 9e9
    for a in [f for f in (inD(f) for f in famil(n, 30)) if f.any()]:
        au = mul(a, u); aa = int(a @ a); Aa = mul(a, mul(a, E)); s2 = int((Aa * Aa).sum()) - 4 * aa ** 2
        for s in range(-3, 4):
            for q in range(-3, 4):
                if (s, q) == (0, 0): continue
                S = ass(a, E, -s * au + q * u); fr = int((S * S).sum()); ok &= fr == 4 * (q * q * aa * (N - 4) + s * s * s2)
                mins = min(mins, fr / (aa * (s * s * aa + q * q)))
    chk(f"n={n}: Gleichheit exakt fuer alle a, s, q", ok, f"kleinster normierter Wert {mins:.4f}")

print("== 5 (A): (a,b) alternativ <=> a,b alternativ und abhaengig (direkt in A_{n+1})")
def isalt(X):   # Stapel [m,N]; direkt (XX)y = X(Xy)
    N = X.shape[-1]; E = np.eye(N, dtype=np.int64); Y = X[:, None, :]; Z = E[None]
    XX = mul(X, X)[:, None, :]
    return ~(mul(XX, Z) != mul(Y, mul(Y, Z))).any((-1, -2))
def dep(a, b): return ip(a, a) * ip(b, b) == ip(a, b) ** 2
for n in (2, 3, 4, 5):
    N = 2 ** n; E = np.eye(N, dtype=np.int64)
    fam = [0 * E[0]] + list(E[1:]) + [E[i] + s * E[j] for i in range(1, N) for j in range(i + 1, N) for s in (1, -1)]
    fam = np.array(fam); alt = isalt(fam)
    if len(fam) ** 2 <= 60000: I, J = [v.ravel() for v in np.indices((len(fam),) * 2)]
    else: I, J = rng.integers(0, len(fam), (2, 12000))
    a, b = fam[I], fam[J]
    # abhaengige Paare und Zufallspaare gezielt dazu
    r = pure(rng.integers(-2, 3, (300, N))); lam = rng.integers(-3, 4, (300, 1)); al = fam[alt]
    k1 = al[rng.integers(0, len(al), 600)]; mu = rng.integers(-3, 4, (600, 2))
    a = np.concatenate([a, r, mu[:, :1] * k1, r]); b = np.concatenate([b, lam * r, mu[:, 1:] * k1, pure(rng.integers(-2, 3, (300, N)))])
    lhs = np.concatenate([isalt(np.concatenate([a[i:i + 500], b[i:i + 500]], -1)) for i in range(0, len(a), 500)])
    d = dep(a, b); rhs = d & np.concatenate([isalt(a[i:i + 500]) for i in range(0, len(a), 500)]) & np.concatenate([isalt(b[i:i + 500]) for i in range(0, len(a), 500)])
    msg = f"{len(a)} Paare, {int(lhs.sum())} alternativ, abh. aber nicht alternativ {int((d&~lhs).sum())}, Abweichungen {int((lhs!=rhs).sum())}"
    if n == 2: print("  n=2 (Kontrolle, Satz gilt dort nicht):", msg)
    else: chk(f"n={n}", eq(lhs, rhs), msg)

print("== 6 Folgerung 9: p(x)v, v = Koeffizienten; Kopien aus lauter alternativen Elementen")
for n in (4, 5, 6):
    k = n - 3; m = 2 ** k; R = 2 ** (k - 1); sg = list(itertools.product((1, -1), repeat=k - 1))
    # chi_sigma(i^a) = prod_{j in a} c_j, c_1=i, c_j=sigma_j i
    C = np.array([[np.prod([(1 if j == 0 else s[j - 1]) * 1j for j in range(k) if a >> j & 1] or [1]) for a in range(m)] for s in sg])
    Re = np.concatenate([C.real, C.imag]); w3 = np.exp(2j * np.pi / 3); vals = [0, 1, w3, w3 ** 2]; cnt = tot = 0; full = 0
    for t in itertools.product(range(4), repeat=R):
        if not any(t): continue
        tot += 1; c = np.array([vals[i] for i in t]); v = np.linalg.solve(Re, np.concatenate([c.real, c.imag]))
        ok = True
        for i in range(1, 8):
            X = np.zeros(8 * m); X[8 * np.arange(m) + i] = v; E = np.eye(8 * m)
            if abs(mul(X[None], mul(X[None], E)) + (X @ X) * E).max() > 1e-9: ok = False; break
        cnt += ok; full += ok and all(t)
    chk(f"n={n}: {tot} Kopien, {cnt} aus lauter alternativen Elementen (float), alle mit vollem Traeger", cnt == 3 ** k == full, f"3^(n-3)={3**k}")
print("== Summe FAIL:", bad)
