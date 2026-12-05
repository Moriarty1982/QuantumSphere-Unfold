"""k713 (Test H482): Multiplett-Enden. Vorab: Vorab_H482.md. Aufruf aus diesem Ordner:
python3 k713_multiplett_enden_h482.py > k713_out.txt
Kein Urteil, nur Zahlen und 'erfuellt/nicht erfuellt' der formalen Schranken.
Wiederverwendet: Hilfsfunktionen und Cayley-Dickson aus k712 (Quelltext bis 'def run(' wird eingelesen)."""
import os, time, itertools, random
from math import factorial, comb
import numpy as np
import mpmath as mp
import sympy as sp

HIER = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HIER, "..", "seitentausch_frametausch_h481", "k712_seitentausch_frametausch_h481.py")).read()
exec(_src.split("def run(")[0], globals())
T0 = time.time()
FENSTER = (0.549074, 0.549784)
rng = np.random.default_rng(713)

# =============================================================== Darstellung (sympy)
a_, b_, c_ = sp.symbols('a b c')
x0, xe = sp.symbols('x0 xe')
I2 = sp.Matrix([[0, -1], [1, 0]]); J2 = sp.Matrix([[1, 0], [0, -1]]); K2m = sp.Matrix([[0, 1], [1, 0]])
II = sp.I


def rho(k, u):
    """k+1 x k+1, Monombasis x0^(k-i) xe^i; f -> -sum_a d_a f (u x)_a."""
    ux = u * sp.Matrix([x0, xe])
    M = sp.zeros(k + 1, k + 1)
    for i in range(k + 1):
        m = x0 ** (k - i) * xe ** i
        r = sp.expand(-(sp.diff(m, x0) * ux[0] + sp.diff(m, xe) * ux[1]))
        P = sp.Poly(r, x0, xe)
        for (e0, e1), co in P.terms():
            M[e1, i] += co
    return M


def vec2poly(k, v):
    return sum(v[i] * x0 ** (k - i) * xe ** i for i in range(k + 1))


def lin_pot(p, k):
    """Ist p = const * l^k (l Linearform)? Rueckgabe l (Koeffizienten (alpha, beta)) oder None."""
    p = sp.expand(p)
    if p == 0:
        return None
    for ext in (None, II):
        try:
            fl = sp.factor_list(p, x0, xe, extension=ext) if ext is not None else sp.factor_list(p, x0, xe)
        except Exception:
            continue
        fs = [(f, m) for f, m in fl[1] if sp.Poly(f, x0, xe).total_degree() > 0]
        if len(fs) == 1 and sp.Poly(fs[0][0], x0, xe).total_degree() == 1 and fs[0][1] == k:
            return sp.factor(fs[0][0], extension=II)
    return None


print("=" * 110)
print("H482 (k713)  Multiplett-Enden: ruhende Zustaende unter den Wand-Erzeugern")
print("=" * 110)
# Algebra-Pruefung
print("Algebra: u = a I + b J + c K ; u^2 =", sp.simplify((a_ * I2 + b_ * J2 + c_ * K2m) ** 2), "(Soll (-a^2+b^2+c^2) 1)")
Np = K2m + II * J2; Nm = K2m - II * J2
print("N+^2 =", sp.simplify(Np ** 2).tolist(), "; N-^2 =", sp.simplify(Nm ** 2).tolist())
cm = lambda A, B: A * B - B * A
for nmN, NN in (("N+", Np), ("N-", Nm)):
    cmt = sp.simplify(cm(I2, NN))
    fac = sp.simplify(cmt[0, 1] / NN[0, 1])
    print(f"[I,{nmN}] = {cmt.tolist()}; Faktor gegen {nmN}: {fac}; Rest [I,{nmN}] - ({fac}) {nmN}: {sp.simplify(cmt - fac * NN).tolist()}")
# Homomorphie
for k in (1, 2):
    for (u, v) in ((I2 + 2 * J2, 3 * K2m - J2), (2 * I2 - K2m, J2 + K2m + I2), (sp.Matrix(2, 2, [1, 2, 3, -1]), I2 * 3 + K2m)):
        # u, v muessen in sl2: Spur 0
        lhs = cm(rho(k, u), rho(k, v)); r1 = rho(k, cm(u, v))
        print(f"  Homomorphie k={k}: |[rho u, rho v] - rho([u,v])| = {sp.simplify(lhs - r1).norm() if hasattr(sp.simplify(lhs-r1),'norm') else 0} ; |[rho u, rho v] + rho([u,v])| = {sp.simplify(lhs + r1).norm()}")

# =============================================================== K1
print("\n" + "=" * 110 + "\nK1: Kern von rho_k(u), k = 1..8\n" + "=" * 110)
FAELLE = [("J+I", J2 + I2, "real, u^2=0"), ("J-I", J2 - I2, "real, u^2=0"), ("K+I", K2m + I2, "real, u^2=0"), ("K-I", K2m - I2, "real, u^2=0"),
          ("J", J2, "u^2=+1"), ("K", K2m, "u^2=+1"), ("I", I2, "u^2=-1"), ("N+ = K+iJ", Np, "komplex, u^2=0"), ("N- = K-iJ", Nm, "komplex, u^2=0")]
K1 = {}
KERN = {}
for nm, u, typ in FAELLE:
    print(f"\n  u = {nm} ({typ}); u = {u.tolist()}; u^2 = {sp.simplify(u**2).tolist()}")
    for k in range(1, 9):
        M = rho(k, u)
        ns = M.nullspace()
        polys = [sp.factor(vec2poly(k, v), extension=II) for v in ns]
        lf = [lin_pot(vec2poly(k, v), k) for v in ns]
        K1[(nm, k)] = (len(ns), polys, lf)
        KERN[(nm, k)] = [sp.expand(vec2poly(k, v)) for v in ns]
        print(f"    k={k}: dim ker = {len(ns)}; Basis: {polys}; k-te Potenz einer Linearform: {[bool(l is not None) for l in lf]}; Linearform: {[l for l in lf]}")

# Tabelle kompakt
print("\n  K1 Tabelle: dim ker (k = 1..8) und Linearform-Potenz (L=ja)")
for nm, u, typ in FAELLE:
    print(f"    {nm:12s} " + " ".join(f"{K1[(nm,k)][0]}{'L' if (K1[(nm,k)][2] and K1[(nm,k)][2][0] is not None) else '-'}" for k in range(1, 9)))
# Nilpotent: Nullvektor / Linearform
for nm, u, typ in FAELLE:
    if "u^2=0" in typ:
        ln = (sp.Matrix([[sp.Symbol('l0'), sp.Symbol('l1')]]) * u)
        sol = sp.solve([ln[0], ln[1]], sp.symbols('l0 l1'), dict=True)
        print(f"  {nm}: Linksnullvektor l^T u = 0 -> {sol} (l0*x0 + l1*xe)")

# =============================================================== K2
print("\n" + "=" * 110 + "\nK2(a): symbolisch k = 1..6, allgemeines u\n" + "=" * 110)
lam = sp.Symbol('lam'); s = sp.Symbol('s')
U = a_ * I2 + b_ * J2 + c_ * K2m
sub_s = {c_: sp.sqrt(s + a_**2 - b_**2)}
K2a_ok = True
for k in range(1, 7):
    M = rho(k, U)
    cp = sp.expand(M.charpoly(lam).as_expr())
    soll = sp.expand(sp.prod([(lam - (k - 2 * m) * sp.sqrt(s)) for m in range(k + 1)]))
    cp_s = sp.expand(sp.simplify(cp.subs(c_, sp.sqrt(s + a_**2 - b_**2))))
    diff = sp.simplify(sp.expand(cp_s - soll))
    ok = diff == 0
    K2a_ok &= ok
    print(f"  k={k}: charpoly(lam) = {sp.factor(cp_s.subs(s, sp.Symbol('s')))}")
    print(f"       Differenz zu Prod_m (lam - (k-2m) sqrt(s)): {diff}  -> {'identisch' if ok else 'NICHT identisch'}; Eigenwerte (k-2m)*sqrt(s), m=0..{k}")
    mult0 = sp.degree(sp.expand(cp_s), lam) - sp.degree(sp.expand(cp_s / lam**(1 if k % 2 == 0 else 0)), lam) if False else None
print(f"  K2(a) Eigenwertformel fuer k=1..6 identisch: {K2a_ok}")
print("  dim ker fuer s != 0 (algebraische Vielfachheit von 0 = 1 bei geradem k, 0 bei ungeradem k; Matrix diagonalisierbar bei s != 0 da Eigenwerte (k-2m)sqrt(s) einfach);")
# Rang fuer s != 0 und s = 0 exakt an Beispielen
print("  Exakter Rang/Kern an Beispielen (sympy):")
BEI_S0 = [("reell r=1: J*cos+K*sin+I, (cos,sin)=(3/5,4/5), +I", (1, sp.Rational(3, 5), sp.Rational(4, 5))),
          ("reell (3/5,4/5), -I", (-1, sp.Rational(3, 5), sp.Rational(4, 5))),
          ("reell r=2 (cos,sin)=(5/13,12/13), +I", (2, sp.Rational(10, 13), sp.Rational(24, 13))),
          ("reell (cos,sin)=(0,1), +I", (1, 0, 1)),
          ("komplex (0,1,i)", (0, 1, II)), ("komplex (0,1,-i)", (0, 1, -II)),
          ("komplex (2i,1,i sqrt5)", (2 * II, 1, II * sp.sqrt(5))),
          ("komplex (5,3,4)", (5, 3, 4)),
          ("komplex (1+i,1+i,0)", (1 + II, 1 + II, 0))]
BEI_S1 = [("(a,b,c)=(0,1,0)", (0, 1, 0)), ("(1,0,0)", (1, 0, 0)), ("(0,2,1)", (0, 2, 1)), ("(1,1,1)", (1, 1, 1)), ("(1,2,3)", (1, 2, 3)), ("(2,1,i)", (2, 1, II))]
K2a_exc = 0
for lab, (aa, bb, cc) in BEI_S0:
    uu = aa * I2 + bb * J2 + cc * K2m
    s0 = sp.simplify(-aa**2 + bb**2 + cc**2)
    ln = sp.Matrix([[sp.Symbol('l0'), sp.Symbol('l1')]]) * uu
    sol = sp.solve([ln[0], ln[1]], sp.symbols('l0 l1'), dict=True)[0]
    l1v = sol.get(sp.Symbol('l1'), 1) if sp.Symbol('l0') not in sol else None
    # Linksnullvektor (l0,l1): bestimme numerisch exakt
    nsv = uu.T.nullspace()
    lvec = nsv[0] if nsv else None
    ell = lvec[0] * x0 + lvec[1] * xe
    row = []
    for k in range(1, 7):
        Mk = rho(k, uu)
        rk = Mk.rank()
        nspace = Mk.nullspace()
        ell_k = sp.Poly(sp.expand(ell ** k), x0, xe)
        vk = sp.Matrix([ell_k.coeff_monomial(x0 ** (k - i) * xe ** i) for i in range(k + 1)])
        inker = sp.simplify(Mk * vk) == sp.zeros(k + 1, 1)
        ok = (rk == k) and (len(nspace) == 1) and inker
        if not ok:
            K2a_exc += 1
        row.append((k, rk, len(nspace), inker))
    print(f"   s=0: {lab}: u^2 = {s0}; Linksnullvektor l = {list(lvec)}; (k, Rang, dim ker, l^k in ker): {row}")
for lab, (aa, bb, cc) in BEI_S1:
    uu = aa * I2 + bb * J2 + cc * K2m
    s0 = sp.simplify(-aa**2 + bb**2 + cc**2)
    row = []
    for k in range(1, 7):
        Mk = rho(k, uu); nspace = Mk.nullspace()
        erw = 1 if k % 2 == 0 else 0
        pw = [lin_pot(vec2poly(k, v), k) is not None for v in nspace]
        row.append((k, len(nspace), erw, pw))
        if len(nspace) != erw or any(pw):
            K2a_exc += 1
    print(f"   s={s0}: {lab}: (k, dim ker, erwartet, Kern ist k-te Linearform-Potenz): {row}")
print(f"  K2(a) Ausnahmen in den exakten Beispielen: {K2a_exc}")

# ---- K2(b) Zufallsproben
print("\n" + "-" * 110 + "\nK2(b): 200 Zufallsproben je k = 1..8 (100 mit u^2 != 0, 100 mit u^2 = 0), SVD-Toleranz 1e-9\n" + "-" * 110)
RB = {}
for nm, u in (("I", I2), ("J", J2), ("K", K2m)):
    RB[nm] = {k: np.array(rho(k, u).evalf(), dtype=float) for k in range(1, 9)}


def rho_num(k, a, b, c):
    return a * RB["I"][k] + b * RB["J"][k] + c * RB["K"][k]


def kern_num(M, tol=1e-9):
    uu, ss, vh = np.linalg.svd(M)
    r = int((ss > tol).sum())
    return vh[r:].conj().T, ss


def pot_test(v, k):
    """Vektor v (Koeffizienten c_i von x0^(k-i) xe^i): Residuum zum naechsten l^k (l = al*x0 + be*xe)."""
    v = v / np.linalg.norm(v)
    best = None
    for rev in (False, True):
        w = v[::-1] if rev else v
        i0 = int(np.argmax(np.abs(w)))
        # Wurzel-Anpassung: c_0 = al^k; wenn c_0 klein, Umkehr
        if abs(w[0]) < 1e-3:
            continue
        al = w[0] ** (1.0 / k)
        be = w[1] / (k * al ** (k - 1))
        pred = np.array([comb(k, i) * al ** (k - i) * be ** i for i in range(k + 1)])
        # globale Phase freigeben
        ph = np.vdot(pred, w) / np.vdot(pred, pred)
        res = np.linalg.norm(w - ph * pred) / np.linalg.norm(w)
        best = res if best is None else min(best, res)
    # Diskriminantentest zusaetzlich: Polynom in t, genau eine k-fache Nullstelle <-> Residuum klein
    return best if best is not None else 1.0


def rand_c():
    return complex(rng.normal(), rng.normal())


ausn_tot = 0
print(f"  {'k':>2s} | {'s!=0: dim ker (Haeufigkeit)':32s} | {'s=0: dim ker (Haeufigkeit)':32s} | Ausn. s!=0 | Ausn. s=0 | min Res(Potenz) bei s!=0 gerade k | max Res s=0")
for k in range(1, 9):
    d1 = {}; d0 = {}; ex1 = 0; ex0 = 0; minres = None; maxres0 = 0.0
    exp1 = 1 if k % 2 == 0 else 0
    for it in range(100):
        # s != 0
        while True:
            a, b, c = rand_c(), rand_c(), rand_c()
            nrm = np.sqrt(abs(a)**2 + abs(b)**2 + abs(c)**2); a, b, c = a / nrm, b / nrm, c / nrm
            sv = -a * a + b * b + c * c
            if abs(sv) > 0.05:
                break
        Mk = rho_num(k, a, b, c); V, _ = kern_num(Mk)
        d1[V.shape[1]] = d1.get(V.shape[1], 0) + 1
        bad = V.shape[1] != exp1
        if V.shape[1] == 1 and k % 2 == 0 and k >= 2:
            r = pot_test(V[:, 0], k); minres = r if minres is None else min(minres, r)
            if r < 1e-6:
                bad = True
        ex1 += int(bad)
        # s = 0
        b, c = rand_c(), rand_c(); a = np.sqrt(b * b + c * c) * random.choice([1, -1])
        nrm = np.sqrt(abs(a)**2 + abs(b)**2 + abs(c)**2); a, b, c = a / nrm, b / nrm, c / nrm
        Mk = rho_num(k, a, b, c); V, _ = kern_num(Mk)
        d0[V.shape[1]] = d0.get(V.shape[1], 0) + 1
        bad = V.shape[1] != 1
        if V.shape[1] == 1:
            r = pot_test(V[:, 0], k); maxres0 = max(maxres0, r)
            if r > 1e-6:
                bad = True
        ex0 += int(bad)
    ausn_tot += ex1 + ex0
    print(f"  {k:2d} | {str(d1):32s} | {str(d0):32s} | {ex1:11d} | {ex0:9d} | {('%.3e' % minres) if minres is not None else '-':>33s} | {maxres0:.1e}")
print(f"  K2(b) Ausnahmen gesamt: {ausn_tot}")

# ---- K2(c) Harmonizitaet
print("\n" + "-" * 110 + "\nK2(c): Laplace (d0^2+de^2) und Wellenoperator (d0^2-de^2) der ruhenden Zustaende aus K1\n" + "-" * 110)
for nm, u, typ in FAELLE:
    row = []
    for k in range(1, 9):
        for p in KERN[(nm, k)]:
            lap = sp.expand(sp.diff(p, x0, 2) + sp.diff(p, xe, 2)); wav = sp.expand(sp.diff(p, x0, 2) - sp.diff(p, xe, 2))
            row.append((k, lap == 0, wav == 0))
    print(f"  {nm:12s} (k, Laplace=0, Wellen=0): {row}")
    harm = [k for (k, l, w) in row if l]
    wave = [k for (k, l, w) in row if w]
    print(f"      harmonisch fuer k in {harm}; Wellenoperator null fuer k in {wave}")

# =============================================================== K3
print("\n" + "=" * 110 + "\nK3: Anteil ohne Richtungen R: S_k -> Poly(x0, x_{n/2}) vom Grad k\n" + "=" * 110)


def sk_space(n, k):
    """S_k wie in k712 (F_k = ker L_D in H_k, dann Annullator von z). Rueckgabe c-Raum-Basis Ck (Spalten), Hilfsgroessen."""
    Ms = monos(n, k); N = len(Ms); idx = {m: i for i, m in enumerate(Ms)}
    Ms2 = monos(n, k - 2) if k >= 2 else []; idx2 = {m: i for i, m in enumerate(Ms2)}
    Ms1 = monos(n, k - 1); idx1 = {m: i for i, m in enumerate(Ms1)}
    L, R_ = LRe(n); G = -0.5 * L - R_
    C = np.diag([1.0] * (n // 2) + [-1.0] * (n // 2)); JB = L @ C
    kap = np.diag([1.0] + [-1.0] * (n - 1))
    ki = [0, n // 2]; di = [q for q in range(n) if q not in ki]
    GK = np.zeros_like(G); GK[np.ix_(ki, ki)] = G[np.ix_(ki, ki)]
    GD = G - GK
    sc = np.array([np.sqrt(np.prod([factorial(a) for a in m])) for m in Ms], float)
    S = np.diag(sc); Si = np.diag(1 / sc)
    toY = lambda Mc: S @ Mc @ Si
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
    ops = {}
    for nm_, Mc in (("LG", lie_matrix(G, n, Ms, idx)), ("LK", lie_matrix(GK, n, Ms, idx)), ("LD", lie_matrix(GD, n, Ms, idx)),
                    ("kap", comp_matrix(kap, n, Ms, idx)), ("JB", comp_matrix(np.linalg.inv(JB), n, Ms, idx))):
        ops[nm_] = Hy.T @ toY(Mc) @ Hy
    LG, LK, LD, Kh, Jh = ops["LG"], ops["LK"], ops["LD"], ops["kap"], ops["JB"]
    evG, UG = np.linalg.eigh(-1j * LG)
    order = np.argsort(evG)
    grs = []; cur = [order[0]]
    for i in order[1:]:
        if abs(evG[i] - evG[cur[-1]]) < 1e-6:
            cur.append(i)
        else:
            grs.append(cur); cur = [i]
    grs.append(cur)
    treffer = []
    for g in grs:
        B = UG[:, g]; KB = Kh @ B; JBq = Jh @ B
        Mq = np.linalg.pinv(JBq) @ KB
        lam_, V = np.linalg.eig(Mq)
        for lc in cluster_vals(list(lam_), 1e-6):
            l0 = np.mean(lc); A = KB - l0 * JBq
            nv = null_space(A, 1e-6)
            if nv.shape[1] == 0:
                continue
            if np.abs(A @ nv).max() < 1e-8:
                treffer.append(B @ nv)
    F = orth(np.hstack(treffer))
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
    if dz:
        Dz = [Hy.T @ toY(lie_matrix(A, n, Ms, idx)) @ Hy for A in As]
        stack = np.vstack([d @ F for d in Dz])
        Sk = F @ null_space(stack, 1e-8)
    else:
        Sk = F
    Sk = orth(Sk)
    Ck = Si @ Hy @ Sk                         # Koeffizienten in der Monombasis
    LKc = lie_matrix(GK, n, Ms, idx)          # L_K in c-Koordinaten
    return dict(Ms=Ms, idx=idx, Ck=Ck, LKc=LKc, ki=ki, di=di, G2=G[np.ix_(ki, ki)], N=N, dz=dz, h=h, D=F.shape[1])


K3 = {}
for n_, ks in ((4, range(1, 6)), (8, range(1, 4))):
    for k in ks:
        d = sk_space(n_, k); Ms = d["Ms"]; Ck = d["Ck"]; S_dim = Ck.shape[1]
        kern_rows = [i for i, m in enumerate(Ms) if all(m[q] == 0 for q in d["di"])]
        Rm = np.zeros((k + 1, d["N"]))
        # Zielbasis: x0^(k-i) x_{n/2}^i, i = 0..k
        tgt = {}
        for i in range(k + 1):
            mon = [0] * n_; mon[0] = k - i; mon[n_ // 2] = i
            tgt[tuple(mon)] = i
        for j, m in enumerate(Ms):
            if m in tgt:
                Rm[tgt[m], j] = 1.0
        RC = Rm @ Ck                           # (k+1) x S_dim
        sv = np.linalg.svd(RC, compute_uv=False)
        rank_R = int((sv > 1e-9).sum())
        # Drehung: R L_K = rho_Kern R
        Ms_k = monos(2, k); idx_k = {m: i for i, m in enumerate(Ms_k)}
        # Reihenfolge in Ms_k (a0,a1): in tgt-Reihenfolge i = a1 -> anordnen
        rho_K = lie_matrix(d["G2"], 2, Ms_k, idx_k)
        perm = np.zeros((k + 1, k + 1))
        for mm, i in zip(Ms_k, range(k + 1)):
            perm[idx_k[mm], tgt[(mm[0],) + (0,) * 0 + ()] if False else (mm[1])] = 1.0  # Ms_k-Index <- tgt-Index i = mm[1]
        # perm: Zeile Index in Ms_k, Spalte i
        rho_i = perm.T @ rho_K @ perm            # in Basis i
        rest_comm = float(np.abs(Rm @ d["LKc"] @ Ck - rho_i @ RC).max())
        # Urbild P_h von w0^a conj(w0)^b
        w0 = lambda pw: sp.Poly(sp.expand((x0 + pw * II * xe) ** 1), x0, xe)
        tab = []
        maxres = 0.0; maxq_err = 0.0
        for a in range(k + 1):
            b = k - a
            pol = sp.Poly(sp.expand((x0 + II * xe) ** a * (x0 - II * xe) ** b), x0, xe)
            tv = np.array([complex(pol.coeff_monomial(x0 ** (k - i) * xe ** i)) for i in range(k + 1)])
            coef, res_, rk_, _ = np.linalg.lstsq(RC.astype(complex), tv, rcond=None)
            r1 = np.linalg.norm(RC @ coef - tv)
            u = Ck @ coef
            Lu = d["LKc"] @ u
            q = (np.vdot(u, -1j * Lu) / np.vdot(u, u)).real
            r2 = np.linalg.norm(Lu - 1j * q * u) / np.linalg.norm(u)
            qsoll = 1.5 * (b - a)
            maxres = max(maxres, r1, r2); maxq_err = max(maxq_err, abs(q - qsoll))
            tab.append((a, b, q, qsoll, r1, r2))
        inj = (rank_R == S_dim)
        surj = (rank_R == k + 1)
        K3[(n_, k)] = dict(S=S_dim, rank=rank_R, inj=inj, surj=surj, comm=rest_comm, maxres=maxres, qerr=maxq_err, dz=d["dz"], D=d["D"])
        print(f"\n  n={n_}, k={k}: dim S_k = {S_dim} (k712: n=4 -> k+1; n=8 -> k+1); dim F_k = {d['D']}; dim z = {d['dz']}; Rang R|S_k = {rank_R} (Soll k+1 = {k+1}); injektiv: {inj}; surjektiv: {surj}")
        print(f"     Rest |R L_K - rho R| auf S_k = {rest_comm:.1e}; max Rest Urbild/Eigenvektor = {maxres:.1e}; max |q_K - 3(b-a)/2| = {maxq_err:.1e}")
        print(f"     {'a':>2s} {'b':>2s} {'q_K (num.)':>11s} {'3(b-a)/2':>9s} {'Rest R P_h':>11s} {'Rest L_K-Eigenw.':>16s}")
        for (a, b, q, qs, r1, r2) in tab:
            print(f"     {a:2d} {b:2d} {q:11.5f} {qs:9.3f} {r1:11.1e} {r2:16.1e}")
k3_ok = all(v["inj"] and v["surj"] and v["comm"] < 1e-9 and v["maxres"] < 1e-9 and v["qerr"] < 1e-9 for v in K3.values())
print(f"\n  K3 formal (Bijektion, Vertauschung mit Drehung, Ladungen 3(b-a)/2, Reste < 1e-9) fuer alle gerechneten (n,k): {'erfuellt' if k3_ok else 'nicht erfuellt'}")
print("  Tabelle (n,k): dim S_k / Rang R / Rest comm / max Rest / max q-Fehler")
for kk, v in K3.items():
    print(f"    {kk}: {v['S']} / {v['rank']} / {v['comm']:.1e} / {v['maxres']:.1e} / {v['qerr']:.1e}")

# =============================================================== Zaehlung
KMAX = 400


def zaehl_mp(Nlist, dps=25):
    """Loest sum_{k>=1} N(k) x^(sqrt(k(k+2))/sqrt3) = 1 per Bisektion; gamma_L = -log2 x, beta."""
    mp.mp.dps = dps
    fk = [mp.sqrt(k * (k + 2)) / mp.sqrt(3) for k in range(1, len(Nlist) + 1)]
    def Sx(x):
        lx = mp.log(x)
        return mp.fsum(Nlist[k] * mp.e ** (fk[k] * lx) for k in range(len(Nlist))) - 1
    lo, hi = mp.mpf('1e-6'), mp.mpf('0.999')
    for _ in range(90):
        mid = (lo + hi) / 2
        if Sx(mid) > 0:
            hi = mid
        else:
            lo = mid
    x = (lo + hi) / 2
    gam = -mp.log(x, 2)
    be = mp.sqrt((gam - 1) / (gam + 1))
    return x, gam, be


def Nbeta(beta, p, kmax=KMAX):
    t = (1 - mp.mpf(beta) ** 2) ** p
    out = []
    for k in range(1, kmax + 1):
        j2 = k  # 2j
        tot = mp.mpf(0)
        # m = -j..j in Schritten 1, d = j - |m| = (k - |2m|)/2
        for mm2 in range(-k, k + 1, 2):   # 2m
            d = (k - abs(mm2)) // 2
            tot += t ** d
        out.append(tot)
    return out


print("\n" + "=" * 110 + "\nK4: S6 mit J_B auf der Leiter q_K = 3m, m = -j..j (j = k/2)\n" + "=" * 110)
def zaehl_leiter(k):
    qs = [3 * (-k + 2 * i) / 2 for i in range(k + 1)]
    pos = [q for q in qs if q > 1e-12]
    partner = [-q for q in pos]
    null = [q for q in qs if abs(q) < 1e-12]
    return qs, len(pos), len(partner), len(null)
print(f"  {'k':>2s} | Stufen q_K | #(q>0) | #Partner(-q) | #Stufe 0 | N_A (ohne 0) | N_B (mit 0) | 2? A | 2? B")
NA, NB = [], []
for k in range(1, 13):
    qs, p_, pa, nu = zaehl_leiter(k)
    na = p_ + pa; nb = p_ + pa + nu
    print(f"  {k:2d} | {str([round(q,1) for q in qs]) if k<=6 else '(...)':36s} | {p_:6d} | {pa:12d} | {nu:8d} | {na:12d} | {nb:11d} | {na==2!s:5s} | {nb==2!s}")
for k in range(1, KMAX + 1):
    _, p_, pa, nu = zaehl_leiter(k); NA.append(p_ + pa); NB.append(p_ + pa + nu)
print(f"  N_A(k) = k+1 fuer ungerades k, k fuer gerades k: {all(NA[k-1] == (k+1 if k%2 else k) for k in range(1, KMAX+1))}; N_B(k) = k+1: {all(NB[k-1]==k+1 for k in range(1,KMAX+1))}")
print(f"  Zahl gleich 2 fuer alle k=1..{KMAX}: N_A: {all(v==2 for v in NA)}, N_B: {all(v==2 for v in NB)}  (nur k=1 liefert 2: N_A(1) = {NA[0]}, N_A(2) = {NA[1]})")
print(f"  {'Zaehlung':40s} | {'x':>14s} {'gamma_L':>12s} {'beta':>12s} | Fenster")
for lab, Nl in (("N_A (ohne Stufe 0)", NA), ("N_B (mit Stufe 0) = k+1", NB), ("N = 2 (Kontrolle K6)", [2] * KMAX), ("N = k+1 (Kontrolle K6)", [k + 1 for k in range(1, KMAX + 1)])):
    x, gam, be = zaehl_mp(Nl)
    ins = FENSTER[0] <= float(be) <= FENSTER[1]
    print(f"  {lab:40s} | {float(x):14.10f} {float(gam):12.7f} {float(be):12.7f} | {'ja' if ins else 'nein'}")

# =============================================================== K5
print("\n" + "=" * 110 + "\nK5(a): Frames, Vorzeichen u^2 nach H296 (Text aus Vorab_H482), ruhende Zustaende nach K2\n" + "=" * 110)
print(f"  {'Frame':3s} | {'u^2':5s} | k ungerade: dim ker | k gerade: dim ker | Kern = k-te Potenz einer Linearform (Ende)?")
for fr, sg, od, ev_, end in (("R", ">0", 0, 1, "nein (K2: keine Linearform-Potenz)"), ("M", ">0", 0, 1, "nein"), ("P", "=0", 1, 1, "ja (genau l^k, ein Ende je Erzeuger)"), ("T", "<0", 0, 1, "nein")):
    print(f"  {fr:3s} | {sg:5s} | {od:19d} | {ev_:17d} | {end}")
print("  (Dimensionen aus K1/K2: u=J,K [u^2=+1], u=I [u^2=-1]: dim 0/1 bei k ungerade/gerade; nilpotente u: dim 1 mit l^k)")

print("\n" + "-" * 110 + "\nK5(b): Abkopplung N_beta(j) = sum_m (1-beta^2)^(p (j-|m|)), j=k/2; F_p(beta) = beta der Zaehlung\n" + "-" * 110)
def Fp(beta, p):
    return zaehl_mp(Nbeta(beta, p))[2]
betas = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.99, 1.0, 0.5494056]
tab = {}
for p in (1, 2):
    for bt in betas:
        tab[(p, bt)] = Fp(bt, p)
print(f"  {'beta':>10s} | {'F_1(beta)':>12s} | {'F_2(beta)':>12s}")
for bt in betas:
    print(f"  {bt:10.7f} | {float(tab[(1,bt)]):12.7f} | {float(tab[(2,bt)]):12.7f}")
print(f"  Kontrolle: F_p(0) = 0.6044682 -> p=1: {float(tab[(1,0.0)]):.7f}, p=2: {float(tab[(2,0.0)]):.7f}; F_p(1) = 0.5494056 -> p=1: {float(tab[(1,1.0)]):.7f}, p=2: {float(tab[(2,1.0)]):.7f}")
fix = {}
for p in (1, 2):
    lo, hi = mp.mpf(0), mp.mpf(1)
    f = lambda bt: Fp(bt, p) - bt
    flo, fhi = f(lo), f(hi)
    for _ in range(40):
        mid = (lo + hi) / 2
        fm = f(mid)
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi, fhi = mid, fm
    bs = (lo + hi) / 2
    fix[p] = bs
    ins = FENSTER[0] <= float(bs) <= FENSTER[1]
    print(f"  p={p}: f(0) = {float(f(mp.mpf(0))):+.6f}, f(1) = {float(f(mp.mpf(1))):+.6f}; Fixpunkt beta* = {mp.nstr(bs, 12)}; F_p(beta*) = {mp.nstr(Fp(bs, p), 12)}; im Fenster {FENSTER}: {'ja' if ins else 'nein'}")
# Monotonie
for p in (1, 2):
    vals = [float(tab[(p, bt)]) for bt in betas[:13]]
    print(f"  p={p}: F_p monoton fallend auf dem Gitter: {all(vals[i] >= vals[i+1] for i in range(len(vals)-1))}")
k5_hit = any(FENSTER[0] <= float(fix[p]) <= FENSTER[1] for p in (1, 2))
print(f"  K5 formal: (b) Fixpunkt im Fenster: {'erfuellt' if k5_hit else 'nicht erfuellt'}; (a) Bestand ordnet M nilpotenten Erzeuger zu: nicht erfuellt (u^2 > 0 fuer M nach Vorab/H296)")

# =============================================================== K6
print("\n" + "=" * 110 + "\nK6: Kontrollen\n" + "=" * 110)
b2 = zaehl_mp([2] * KMAX)[2]; b3 = zaehl_mp([k + 1 for k in range(1, KMAX + 1)])[2]
print(f"  N = 2: beta = {float(b2):.7f}; |beta - 0.5494056| = {abs(float(b2)-0.5494056):.2e}; < 1e-6: {abs(float(b2)-0.5494056) < 1e-6}")
print(f"  N = k+1 = 2j+1: beta = {float(b3):.7f}; |beta - 0.6044682| = {abs(float(b3)-0.6044682):.2e}; < 1e-6: {abs(float(b3)-0.6044682) < 1e-6}")
print(f"\nLaufzeit {time.time() - T0:.1f} s\nEnde k713.")
