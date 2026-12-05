"""k712 (Test H481): Seitentausch kappa und Frame-Tausch J_B zugleich fest -> Kern-Moden?
Vorab: Vorab_H481.md. Aufruf aus diesem Ordner: python3 k712_seitentausch_frametausch_h481.py > k712_out.txt
Kein Urteil, nur Zahlen und 'erfuellt/nicht erfuellt' der formalen Schranken. Cayley-Dickson/G/C/J_B/kappa wie k710."""
import time
import itertools
from math import factorial
import numpy as np
import mpmath as mp

T0 = time.time()
np.set_printoptions(precision=6, suppress=True, linewidth=160)
mp.mp.dps = 30
FENSTER = (0.549074, 0.549784)
TOL = 1e-8


# ------------------------------------------------------------------ Cayley-Dickson (wie k710)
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


# ------------------------------------------------------------------ Polynome: Exponenten-Tupel
def monos(n, deg):
    out = []
    def rec(i, left, cur):
        if i == n - 1:
            out.append(tuple(cur + [left])); return
        for a in range(left, -1, -1):
            rec(i + 1, left - a, cur + [a])
    rec(0, deg, [])
    return out


def pmul(p, q):
    r = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = tuple(a + b for a, b in zip(m1, m2))
            r[m] = r.get(m, 0) + c1 * c2
    return r


def lie_matrix(M, n, Ms, Ms_idx):
    """f -> sum_a d_a f (M x)_a, Monombasis (Koeffizienten), Grad bleibt."""
    N = len(Ms); D = np.zeros((N, N))
    for j, m in enumerate(Ms):
        for a in range(n):
            if m[a] == 0:
                continue
            for b in range(n):
                if M[a, b] == 0:
                    continue
                mm = list(m); mm[a] -= 1; mm[b] += 1
                D[Ms_idx[tuple(mm)], j] += m[a] * M[a, b]
    return D


def comp_matrix(A, n, Ms, Ms_idx):
    """f -> f(A x)."""
    N = len(Ms); P = np.zeros((N, N))
    lin = []
    for i in range(n):
        lin.append({tuple(1 if q == j else 0 for q in range(n)): A[i, j] for j in range(n) if A[i, j] != 0})
    one = {tuple([0] * n): 1.0}
    for j, m in enumerate(Ms):
        p = one
        for i in range(n):
            for _ in range(m[i]):
                p = pmul(p, lin[i])
        for mon, c in p.items():
            if c != 0:
                P[Ms_idx[mon], j] += c
    return P


def deriv_matrix(a, n, Ms, Ms1_idx):
    D = np.zeros((len(Ms1_idx), len(Ms)))
    for j, m in enumerate(Ms):
        if m[a]:
            mm = list(m); mm[a] -= 1
            D[Ms1_idx[tuple(mm)], j] = m[a]
    return D


def null_space(M, tol=TOL):
    if M.shape[0] == 0:
        return np.eye(M.shape[1], dtype=complex)
    u, s, vh = np.linalg.svd(M)
    r = int((s > tol).sum())
    return vh[r:].conj().T


def rank(M, tol=1e-7):
    if M.size == 0:
        return 0
    return int((np.linalg.svd(M, compute_uv=False) > tol).sum())


def orth(M, tol=1e-7):
    if M.shape[1] == 0:
        return M
    u, s, vh = np.linalg.svd(M, full_matrices=False)
    return u[:, s > tol]


def cluster_vals(vals, tol=1e-6):
    groups = []
    for v in vals:
        for g in groups:
            if abs(g[0] - v) < tol:
                g.append(v); break
        else:
            groups.append([v])
    return groups


def q_label(q):
    return f"{q:+.5f}"


def in_span(V, W, tol=1e-8):
    """liegen alle Spalten von W im Spann von V (V orthonormal)?"""
    if W.shape[1] == 0:
        return True
    R = W - V @ (V.conj().T @ W)
    return float(np.abs(R).max()) < tol


def rank_tol_check(V, W):
    return in_span(V, W)


def gram_dim(*vs):
    return rank(np.hstack(vs))


def zerlegung(V, LK):
    """Zerlegung von (L_K-invariantem) Raum V (orthonormale Spalten) nach q_K."""
    if V.shape[1] == 0:
        return [], 0.0
    LKF = V.conj().T @ LK @ V
    inv = float(np.abs(LK @ V - V @ LKF).max())
    ev = np.linalg.eigvalsh(-1j * LKF)
    gr = cluster_vals(sorted(ev), 1e-6)
    return [(round(float(np.mean(g)), 5) + 0.0, len(g)) for g in gr], inv


def run(n, k):
    t1 = time.time()
    Ms = monos(n, k); N = len(Ms); idx = {m: i for i, m in enumerate(Ms)}
    Ms2 = monos(n, k - 2) if k >= 2 else []; idx2 = {m: i for i, m in enumerate(Ms2)}
    Ms1 = monos(n, k - 1); idx1 = {m: i for i, m in enumerate(Ms1)}
    L, R = LRe(n); G = -0.5 * L - R
    C = np.diag([1.0] * (n // 2) + [-1.0] * (n // 2)); JB = L @ C
    kap = np.diag([1.0] + [-1.0] * (n - 1))
    ki = [0, n // 2]; di = [q for q in range(n) if q not in ki]
    GK = np.zeros_like(G); GK[np.ix_(ki, ki)] = G[np.ix_(ki, ki)]
    GD = G - GK
    offb = max(np.abs(G[np.ix_(ki, di)]).max(), np.abs(G[np.ix_(di, ki)]).max())
    # Skalierung Fischer: y_m = x^m / sqrt(m!)  => y-Koordinaten = sqrt(m!) * c_m
    sc = np.array([np.sqrt(np.prod([factorial(a) for a in m])) for m in Ms], float)
    S = np.diag(sc); Si = np.diag(1 / sc)
    toY = lambda Mc: S @ Mc @ Si
    # Laplace -> harmonische Basis
    if k >= 2:
        Lap = np.zeros((len(Ms2), N))
        for j, m in enumerate(Ms):
            for a in range(n):
                if m[a] >= 2:
                    mm = list(m); mm[a] -= 2
                    Lap[idx2[tuple(mm)], j] += m[a] * (m[a] - 1)
        Hc = null_space(Lap, 1e-9).real
    else:
        Hc = np.eye(N)
    Hy = np.linalg.qr(S @ Hc)[0]
    h = Hy.shape[1]
    soll = int(round(float(mp.binomial(k + n - 1, n - 1) - (mp.binomial(k + n - 3, n - 1) if k >= 2 else 0))))
    ops = {}
    reste = {}
    for nm, Mc in (("LG", lie_matrix(G, n, Ms, idx)), ("LK", lie_matrix(GK, n, Ms, idx)), ("LD", lie_matrix(GD, n, Ms, idx)),
                   ("kap", comp_matrix(kap, n, Ms, idx)), ("JB", comp_matrix(np.linalg.inv(JB), n, Ms, idx))):
        My = toY(Mc); Mh = Hy.T @ My @ Hy
        reste[nm] = float(np.abs(My @ Hy - Hy @ Mh).max()); ops[nm] = Mh
    LG, LK, LD, Kh, Jh = ops["LG"], ops["LK"], ops["LD"], ops["kap"], ops["JB"]
    print("\n" + "-" * 110)
    print(f"n = {n}, k = {k}: Monome {N}, dim H_k = {h} (Soll {soll}); Rest |G Kern-Richtung| = {offb:.1e}; |G_K+G_D-G| = {np.abs(GK + GD - G).max():.1e}")
    print(f"  Invarianz-Reste (M Hb - Hb Mh): " + ", ".join(f"{a} {b:.1e}" for a, b in reste.items()) + f"; Orthogonalitaet kappa_* {np.abs(Kh.T@Kh-np.eye(h)).max():.1e}, J_B* {np.abs(Jh.T@Jh-np.eye(h)).max():.1e}")
    # ---- K1
    comm = lambda A, B: float(np.abs(A @ B - B @ A).max())
    Ki = np.linalg.inv(Kh); Ji = np.linalg.inv(Jh)
    print(f"  K1: [L_K,L_D] Rest {comm(LK, LD):.1e}; L_G - (L_K + L_D) Rest {np.abs(LG - LK - LD).max():.1e}")
    print(f"      kappa_* L_K kappa_*^-1 + L_K: {np.abs(Kh@LK@Ki + LK).max():.1e} (=-L_K);  kappa_* L_D kappa_*^-1 - L_D: {np.abs(Kh@LD@Ki - LD).max():.1e} (=+L_D)")
    print(f"      J_B* L_K J_B*^-1 + L_K: {np.abs(Jh@LK@Ji + LK).max():.1e} (=-L_K);  J_B* L_D J_B*^-1 + L_D: {np.abs(Jh@LD@Ji + LD).max():.1e} (=-L_D)")
    # gemeinsames Spektrum
    wgt = (np.sqrt(5) - 1) / 2 * 0.731
    ev, U = np.linalg.eigh(-1j * (LK + wgt * LD))
    pairs = {}
    for i in range(h):
        u = U[:, i]
        qK = float(np.real(np.vdot(u, -1j * LK @ u))); qD = float(np.real(np.vdot(u, -1j * LD @ u)))
        rr = max(np.linalg.norm(LK @ u - 1j * qK * u), np.linalg.norm(LD @ u - 1j * qD * u))
        key = (round(qK, 4) + 0.0, round(qD, 4) + 0.0)
        pairs.setdefault(key, [0, 0.0]); pairs[key][0] += 1; pairs[key][1] = max(pairs[key][1], rr)
    print(f"      gemeinsames Spektrum (q_K, q_D): Vielfachheit [max Rest]: " + "; ".join(f"({a:+.4f},{b:+.4f}) x{m} [{r:.0e}]" for (a, b), (m, r) in sorted(pairs.items())))
    # F_k direkt
    evG, UG = np.linalg.eigh(-1j * LG)
    grs = []
    used = np.zeros(h, bool)
    order = np.argsort(evG)
    cur = [order[0]]
    for i in order[1:]:
        if abs(evG[i] - evG[cur[-1]]) < 1e-6:
            cur.append(i)
        else:
            grs.append(cur); cur = [i]
    grs.append(cur)
    treffer = []
    detail = []
    for g in grs:
        q = float(np.mean(evG[g])); B = UG[:, g]
        KB = Kh @ B; JBq = Jh @ B
        Mq = np.linalg.pinv(JBq) @ KB
        lam, V = np.linalg.eig(Mq)
        for lc in cluster_vals(list(lam), 1e-6):
            l0 = np.mean(lc)
            A = KB - l0 * JBq
            # Singulaerwerte pruefen
            sv = np.linalg.svd(A, compute_uv=False)
            nv = null_space(A, 1e-6)
            if nv.shape[1] == 0:
                continue
            # Verfeinerung: Rest pro Nullvektor
            res = np.abs(A @ nv).max()
            if res < 1e-8:
                treffer.append(B @ nv)
                detail.append((q, nv.shape[1], l0))
    Fd = orth(np.hstack(treffer)) if treffer else np.zeros((h, 0), complex)
    # ker L_D
    kerD = null_space(LD.astype(complex), 1e-8)
    inF = in_span(Fd, kerD); inK = in_span(kerD, Fd)
    print(f"  F_k direkt (Spann aller Loesungen kappa_* f = lam J_B* f in L_G-Eigenraeumen): dim {Fd.shape[1]}; ker L_D: dim {kerD.shape[1]}; ker L_D in F_k: {inF}; F_k in ker L_D: {inK}  -> F_k = ker L_D: {inF and inK}")
    print(f"      Treffer je L_G-Eigenraum (q, Dim, lambda): " + "; ".join(f"({q:+.4f}, {d}, {l.real:+.4f}{l.imag:+.4f}i)" for q, d, l in detail))
    # ---- K2
    F = Fd
    D = F.shape[1]
    zer, invres = zerlegung(F, LK)
    # Kernmoden
    def vecc(pw):   # (x0 + s i x_{n/2})^k
        p = {tuple([0] * n): 1.0 + 0j}
        lin = {tuple(1 if q == 0 else 0 for q in range(n)): 1.0 + 0j, tuple(1 if q == n // 2 else 0 for q in range(n)): pw * 1j}
        for _ in range(k):
            p = pmul(p, lin)
        v = np.zeros(N, complex)
        for mon, c in p.items():
            v[idx[mon]] = c
        return v
    KMy = [Hy.T @ (S @ vecc(s)) for s in (+1, -1)]
    KMr = [float(np.abs(Hy @ v - S @ vecc(s)).max()) for v, s in zip(KMy, (+1, -1))]
    KM = np.array(KMy).T
    qK_kern = [float(np.real(np.vdot(KM[:, i], -1j * LK @ KM[:, i]) / np.vdot(KM[:, i], KM[:, i]))) for i in range(2)]
    contain = in_span(F, KM)
    gleich = (D == 2) and contain
    print(f"  K2: D_k = dim F_k = {D}; Zerlegung nach q_K (q_K, Vielfachheit): {zer}; L_K-Invarianz-Rest {invres:.1e}")
    print(f"      Kern-Moden harmonisch (Rest {KMr[0]:.1e}, {KMr[1]:.1e}); q_K(w0^k) = {qK_kern[0]:+.5f}, q_K(conj w0^k) = {qK_kern[1]:+.5f}; q_D = "
          f"{float(np.real(np.vdot(KM[:,0], -1j*LD@KM[:,0]))):+.1e}; F_k enthaelt beide: {contain}; F_k = Kern-Paar (D_k=2 und enthalten): {gleich}")
    # ---- K3: Zentralisator
    nd = len(di)
    prs = [(a, b) for a in range(nd) for b in range(a + 1, nd)]
    def emb(vec):
        A = np.zeros((n, n))
        for t, (a, b) in enumerate(prs):
            A[di[a], di[b]] = vec[t]; A[di[b], di[a]] = -vec[t]
        return A
    rows = []
    for t in range(len(prs)):
        e = np.zeros(len(prs)); e[t] = 1; A = emb(e)
        rows.append(np.concatenate([(A @ G - G @ A).ravel(), (A @ kap - kap @ A).ravel(), (A @ JB - JB @ A).ravel()]))
    Mz = np.array(rows).T
    Z = null_space(Mz, 1e-9).real if len(prs) else np.zeros((0, 0))
    dz = Z.shape[1]
    As = [emb(Z[:, i]) for i in range(dz)]
    # Typ: abelsch? abgeleitete Algebra
    if dz:
        brs = []
        for i in range(dz):
            for j in range(i + 1, dz):
                brs.append((As[i] @ As[j] - As[j] @ As[i]).ravel())
        dder = rank(np.array(brs), 1e-9) if brs else 0
    else:
        dder = 0
    print(f"  K3: dim z = {dz} (Unbekannte {len(prs)}); abgeleitete Algebra [z,z]: dim {dder} ({'abelsch' if dder == 0 else 'nicht abelsch'}); G_D in z-Spann: "
          f"{(rank(np.array([a.ravel() for a in As] + [GD.ravel()]), 1e-9) == dz) if dz else False}")
    if dz:
        Dz = [Hy.T @ toY(lie_matrix(A, n, Ms, idx)) @ Hy for A in As]
        stack = np.vstack([d @ F for d in Dz])
        nvz = null_space(stack, 1e-8)
        Sk = F @ nvz
    else:
        Sk = F
    Sk = orth(Sk)
    zerS, invS = zerlegung(Sk, LK)
    S_dim = Sk.shape[1]
    gleichS = (S_dim == 2) and in_span(Sk, KM)
    print(f"      S_k = dim{{f in F_k: z annulliert f}} = {S_dim}; Zerlegung nach q_K: {zerS}; L_K-Invarianz-Rest {invS:.1e}; S_k = Kern-Paar: {gleichS}")
    # ---- K5
    LKF = F.conj().T @ LK @ F
    evK, UK = np.linalg.eigh(-1j * LKF)
    sel = np.abs(np.abs(evK) - 1.5 * k) < 1e-5
    d_i = int(sel.sum())
    # (ii) Moden ohne Richtungsabhaengigkeit, (iii) holo/antiholo (c-Basis)
    Fc = Si @ Hy @ F    # c-Koeffizienten
    Dm = [deriv_matrix(a, n, Ms, idx1) for a in range(n)]
    st = np.vstack([Dm[a] @ Fc for a in di])
    nv2 = null_space(st, 1e-8); d_ii = nv2.shape[1]
    dbar = 0.5 * (Dm[0] + 1j * Dm[n // 2]); dw = 0.5 * (Dm[0] - 1j * Dm[n // 2])
    nvh = null_space(dbar @ Fc, 1e-8); nva = null_space(dw @ Fc, 1e-8)
    sp_h = orth(F @ nvh) if nvh.shape[1] else np.zeros((h, 0)); sp_a = orth(F @ nva) if nva.shape[1] else np.zeros((h, 0))
    d_iii = rank(np.hstack([sp_h, sp_a])) if (sp_h.shape[1] + sp_a.shape[1]) else 0
    print(f"  K5: in F_k: (i) |q_K| = 3k/2: {d_i}; (ii) ohne Richtungsabhaengigkeit: {d_ii}; (iii) holomorph {nvh.shape[1]} + antiholomorph {nva.shape[1]}, Summe der Raeume Dim {d_iii}; "
          f"alle drei = 2: {d_i == 2 and d_ii == 2 and d_iii == 2}")
    # Raeume (i),(ii),(iii) gleich dem Kern-Paar?
    ok_ii = d_ii == 2 and in_span(orth(F @ nv2), KM) if d_ii else False
    print(f"      (i) Raum enthaelt Kern-Paar: {in_span(UK[:, sel], F.conj().T @ KM) if d_i else False}; (ii) Raum = Kern-Paar: {ok_ii}")
    print(f"  (Laufzeit n={n}, k={k}: {time.time()-t1:.1f} s)")
    return dict(n=n, k=k, D=D, zer=zer, dz=dz, S=S_dim, zerS=zerS, gleich=gleich, gleichS=gleichS, d_i=d_i, d_ii=d_ii, d_iii=d_iii, eqKer=(inF and inK), N1=None)


print("=" * 110)
print("H481 (k712)  Seitentausch kappa und Frame-Tausch J_B: F_k, Kern-Moden, Zentralisator, Zaehlung")
print("=" * 110)
results = {}
for n_, ks in ((4, range(1, 7)), (8, range(1, 4)), (16, range(1, 3))):
    for k_ in ks:
        results[(n_, k_)] = run(n_, k_)

print("\n" + "=" * 110 + "\nTabelle K2/K3/K5\n" + "=" * 110)
print(f"{'n':>3s} {'k':>2s} | {'D_k':>4s} {'q_K-Zerlegung F_k':50s} | gl.Kern | {'dim z':>5s} {'S_k':>4s} {'q_K S_k':30s} gl.Kern | K5 i/ii/iii | F=kerLD")
for (n_, k_), r in results.items():
    print(f"{n_:3d} {k_:2d} | {r['D']:4d} {str(r['zer']):50s} | {str(r['gleich']):7s} | {r['dz']:5d} {r['S']:4d} {str(r['zerS']):30s} {str(r['gleichS']):5s} | {r['d_i']}/{r['d_ii']}/{r['d_iii']} | {r['eqKer']}")
for n_ in (4, 8, 16):
    ks = [k_ for (nn, k_) in results if nn == n_]
    print(f"n={n_}: D_k = {[results[(n_, k_)]['D'] for k_ in ks]}; S_k = {[results[(n_, k_)]['S'] for k_ in ks]}; dim z = {[results[(n_, k_)]['dz'] for k_ in ks]}; K2 (D_k=2 und gleich Kern fuer alle k): "
          f"{'erfuellt' if all(results[(n_, k_)]['gleich'] for k_ in ks) else 'nicht erfuellt'}; K3 (S_k=2 alle k): {'erfuellt' if all(results[(n_, k_)]['S'] == 2 and results[(n_, k_)]['gleichS'] for k_ in ks) else 'nicht erfuellt'}")
fK = all(results[(4, k_)]['D'] == k_ + 1 for k_ in range(1, 7))
print(f"Formel n=4: D_k = k + 1 an k = 1..6: {fK}")
for n_ in (8, 16):
    ks = [k_ for (nn, k_) in results if nn == n_]
    print(f"n={n_}: D_k = {[results[(n_, k_)]['D'] for k_ in ks]} (keine geschlossene Formel aus {len(ks)} Werten geprueft)")

# =========================================================================== K4
print("\n" + "=" * 110 + "\nK4: Zaehlung  sum_k N(k) x^(sqrt(k(k+2))/sqrt3) = 1, Fenster\n" + "=" * 110)
KMAX = 2000


def zaehl(Nf, label, tvariant=False):
    f = lambda kk: mp.sqrt(kk * (kk + 2)) / mp.sqrt(3)
    def S(x):
        return mp.fsum(Nf(kk) * x ** f(kk) for kk in range(1, KMAX + 1)) - 1
    # Bisektion in mp
    lo, hi = mp.mpf('1e-9'), mp.mpf('0.999')
    for _ in range(200):
        mid = (lo + hi) / 2
        if S(mid) > 0:
            hi = mid
        else:
            lo = mid
    x = (lo + hi) / 2
    if tvariant:
        n1 = Nf(1)
        if n1 <= 1:
            return label, x, None, None, "n/a (N(1)<=1)"
        xT = mp.mpf(1) / n1
        gam = mp.log(x) / mp.log(xT)
    else:
        gam = -mp.log(x, 2)
    be = mp.sqrt((gam - 1) / (gam + 1)) if gam >= 1 else None
    return label, x, gam, be, None


rowsK4 = []
cands = [("N = 2 (Kontrolle)", lambda kk: 2), ("N = k + 1", lambda kk: kk + 1)]
if fK:
    cands.append(("N = D_k (n=4, D_k = k+1 an k<=6 geprueft; fuer k>6 fortgesetzt)", lambda kk: kk + 1))
r4 = results
Sk4 = [r4[(4, k_)]['S'] for k_ in range(1, 7)]
print(f"S_k (n=4, k=1..6) = {Sk4}")
formS = None
if all(s == Sk4[0] for s in Sk4):
    formS = Sk4[0]
elif all(Sk4[i] == Sk4[0] + i for i in range(6)):
    formS = "lin"
if formS is not None:
    c = formS
    cands.append((f"N = S_k (n=4: {'konstant ' + str(c) if formS != 'lin' else 'S_1 + k - 1'}, an k=1..6 geprueft)", (lambda kk, c=c: c) if formS != 'lin' else (lambda kk: Sk4[0] + kk - 1)))
else:
    print("  N = S_k: keine einfache Formel in k erkennbar -> weggelassen.")
print("  n=8 und n=16: D_k, S_k nur fuer k<=3 bzw. k<=2 berechnet, keine geprueft Formel -> K4 fuer n=8, 16 weggelassen.")
print(f"  {'Zaehlung':75s} | {'x':>14s} {'gamma_L':>12s} {'beta':>12s} | Fenster")
anyhit = False
for tv in (False, True):
    for lab, Nf in cands:
        label, x, gam, be, note = zaehl(Nf, lab, tv)
        tag = lab + (" [T mit N(1)]" if tv else "")
        if note:
            print(f"  {tag:75s} | {note}"); continue
        ins = be is not None and FENSTER[0] <= float(be) <= FENSTER[1]
        if lab.startswith("N = 2") and not tv:
            ctrl = abs(float(be) - 0.5494056) < 1e-6
        if ins and not lab.startswith("N = 2"):
            anyhit = True
        print(f"  {tag:75s} | {float(x):14.10f} {float(gam):12.7f} {float(be) if be is not None else float('nan'):12.7f} | {'ja' if ins else 'nein'}")
print(f"  Kontrolle N=2: |beta - 0.5494056| < 1e-6: {ctrl}")
print(f"  K4 formal (eine Zaehlung ausser N=2 im Fenster): {'erfuellt' if anyhit else 'nicht erfuellt'}")
print(f"\nLaufzeit {time.time() - T0:.1f} s\nEnde k712.")
