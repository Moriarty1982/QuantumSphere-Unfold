# k599b: unabhaengige Python-Gegenprobe (sympy/numpy) zu k599_tiefe.wl (H371).
# Cayley-Dickson (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)), wie qam/recipes/hs_tower.py.
import itertools, numpy as np, sympy as sp
y = sp.symbols('y1:5'); y1, y2, y3, y4 = y
r2 = sum(v**2 for v in y)
def conj(x): return [x[0]] + [-v for v in x[1:]]
def cd(x, yy):
    n = len(x)
    if n == 1: return [x[0]*yy[0]]
    h = n//2; a, b, c, d = x[:h], x[h:], yy[:h], yy[h:]
    f = [p-q for p, q in zip(cd(a, c), cd(conj(d), b))]
    s = [p+q for p, q in zip(cd(d, a), cd(b, conj(c)))]
    return f + s
def e(i): return [1 if k == i else 0 for k in range(16)]
Lc = {}
def L(i):
    if i not in Lc:
        Lc[i] = sp.Matrix(16, 16, lambda r, j: cd(e(i), e(j))[r])  # column j = e_i e_j
    return Lc[i]
Cm = sp.diag(*[1 if i in (0, 8) else 0 for i in range(16)]); Am = sp.eye(16) - Cm
def say(l, v): print(f"{l} = {v}")
def mons(n):
    return [sp.Mul(*[v**k for v, k in zip(y, a)]) for a in sorted([a for a in itertools.product(range(n+1), repeat=4) if sum(a) == n], reverse=True)]
def eul(f): return sum(v*sp.diff(f, v) for v in y)
def lap(f): return sum(sp.diff(f, v, 2) for v in y)
def gam(t): return [L(i) for i in t] + [L(8)]
def dirac(t, psi):
    g = gam(t); return sum((g[m]*psi.diff(y[m]) for m in range(4)), sp.zeros(16, 1))
def xsl(t, psi):
    g = gam(t); return sum((y[m]*g[m]*psi for m in range(4)), sp.zeros(16, 1))
def sols(t, n):
    mn = mons(n); mm = mons(n-1); g = gam(t); dP = len(mn)
    D = sp.zeros(len(mm), dP)  # block matrix per m
    rows = []
    blocks = []
    for m in range(4):
        B = sp.zeros(len(mm), dP)
        for j, mo in enumerate(mn):
            p = sp.Poly(sp.diff(mo, y[m]), *y)
            for k, mo2 in enumerate(mm):
                B[k, j] = p.coeff_monomial(mo2)
        blocks.append(B)
    from sympy.physics.quantum import TensorProduct as TP
    M = sum((TP(g[m], blocks[m]) for m in range(4)), sp.zeros(16*len(mm), 16*dP))
    ns = M.nullspace()
    out = []
    for v in ns:
        out.append(sp.Matrix([sum(v[i*dP+j]*mn[j] for j in range(dP)) for i in range(16)]))
    return out
def Ksp(t, w, c, psi):
    return 2*y4*(psi.applyfunc(eul) + w*psi) - r2*psi.diff(y4) + c*xsl(t, L(8)*psi)
def Ks(w, f): return 2*y4*(eul(f)+w*f) - r2*sp.diff(f, y4)
def coefvec(expr_list):
    out = []
    for ex in expr_list:
        ex = sp.expand(ex)
        if ex == 0: continue
        out += list(sp.Poly(ex, *y).coeffs())
    return out
print("py:", __import__('sys').version.split()[0], "sympy", sp.__version__)
# A
w = sp.symbols('w')
harm = [y1*y2, y1**2-y4**2, y1*y2*y3, y1**3-3*y1*y4**2, y1*y2*y3*y4, y1**4-6*y1**2*y2**2+y2**4]
assert all(sp.expand(lap(h)) == 0 for h in harm)
eqA = []
for h in harm: eqA += coefvec([lap(Ks(w, h))])
say("A: w mit Laplace(K8^(w) h) = 0 fuer harmonische Stichproben (Grad 2..4)", sp.solve(list(set(eqA)), w, dict=True))
# B
wc, cc_ = sp.symbols('w c')
def Bsolve(t):
    rows = []
    for n in (1, 2):
        for psi in sols(t, n):
            X = dirac(t, Ksp(t, wc, cc_, psi))
            for comp in X:
                ex = sp.expand(comp)
                if ex != 0: rows += [sp.expand(co) for co in sp.Poly(ex, *y).coeffs()]
    rows = list(set(rows))
    Mx = np.array([[float(r.coeff(wc, 1)), float(r.coeff(cc_, 1)), -float(r.subs({wc: 0, cc_: 0}))] for r in rows])
    A_, b_ = Mx[:, :2], Mx[:, 2]
    sol, *_ = np.linalg.lstsq(A_, b_, rcond=None)
    res = np.linalg.norm(A_@sol-b_)
    rank = np.linalg.matrix_rank(A_)
    return sol, res, rank, len(rows)
sol, res, rk, nr = Bsolve((1, 2, 3))
say("B: (w, c) mit D(K8 psi) = 0 fuer alle Loesungen n=1,2, Tripel {1,2,3}", f"w={sol[0]:.12g}, c={sol[1]:.12g}, residual={res:.3g}, rank={rk}, eqs={nr}")
sp.var('x')
say("B': L(e8).L(e8) = -1", L(8)*L(8) == -sp.eye(16))
print("B (alle 35 Tripel in {1..7}):")
allok = True
for t in itertools.combinations(range(1, 8), 3):
    sol, res, rk, nr = Bsolve(t)
    ok = abs(sol[0]-2) < 1e-9 and abs(sol[1]-1) < 1e-9 and res < 1e-9 and rk == 2
    allok &= ok
    print(f"  t={t}: w={sol[0]:.10g} c={sol[1]:.10g} residual={res:.3g} rank={rk} -> {'(2,1)' if ok else 'ANDERS'}")
say("B: alle 35 Tripel (w,c)=(2,1) eindeutig, Residuum 0", allok)
# C
def Cres(t, wp, branch='grow'):
    rows = []
    for n in (1, 2):
        for psi in sols(t, n):
            d = Cm*Ksp(t, 2, 1, psi) - (Cm*psi).applyfunc(lambda f: Ks(wp, f))
            for comp in d:
                ex = sp.expand(comp)
                if ex != 0: rows += [sp.expand(co) for co in sp.Poly(ex, *y).coeffs()]
    return list(set(rows))
res = []
for t in [(1, 2, 3), (1, 2, 4), (3, 5, 6)]:
    rows = Cres(t, w)
    # linear in w: least squares
    Mx = np.array([[float(r.coeff(w, 1)), -float(r.subs(w, 0))] for r in rows]).reshape(-1, 2)
    if len(rows) == 0: res.append((t, "w' beliebig")); continue
    sw, *_ = np.linalg.lstsq(Mx[:, :1], Mx[:, 1], rcond=None)
    rr = np.linalg.norm(Mx[:, :1]@sw-Mx[:, 1])
    # exact: any w' solves?
    exact = sp.solve(rows, w, dict=True)
    res.append((t, exact, f"best w'={sw[0]:.6g}, min residual={rr:.4g}"))
say("C: wachsender Zweig, n = 1, 2: w' mit C K8^sp psi = K8^(w') (C psi)", res)
# Kelvin (abfallend), Tripel {1,2,3}
t = (1, 2, 3)
rows = []
for n, plist in ((0, [sp.Matrix(e(i)) for i in range(16)]), (1, sols(t, 1))):
    for psi in plist:
        psi2 = xsl(t, psi)/r2**(n+2)
        d = (Cm*Ksp(t, 2, 1, psi2) - (Cm*psi2).applyfunc(lambda f: Ks(w, f)))
        for comp in d:
            ex = sp.numer(sp.together(comp))
            ex = sp.expand(ex)
            if ex != 0: rows += [sp.expand(co) for co in sp.Poly(ex, *y).coeffs()]
rows = list(set(rows))
say("C: abfallender Zweig (Kelvin), n = 0, 1, Tripel {1,2,3}: w'", sp.solve(rows, w, dict=True) if rows else "alle w")
mixnz = False
for psi in sols(t, 1):
    mix = Cm*(sum((y[a]*L(t[a])*L(8) for a in range(3)), sp.zeros(16, 16)))*(Am*psi)
    if any(sp.expand(c) != 0 for c in mix): mixnz = True
say("C: Mischterm C Sum_a x_a Gamma_a Gamma_8 A psi ungleich null (n=1)?", mixnz)
# D
Dsp = lambda p: p.applyfunc(eul) + sp.Rational(3, 2)*p
Psp = lambda p: p.diff(y4)
Kf = lambda p: Ksp(t, 2, 1, p)
chk = [[], [], []]
for n in (1, 2):
    for psi in sols(t, n):
        chk[0].append((Dsp(Psp(psi))-Psp(Dsp(psi))+Psp(psi)).expand().is_zero_matrix)
        chk[1].append((Dsp(Kf(psi))-Kf(Dsp(psi))-Kf(psi)).expand().is_zero_matrix)
        chk[2].append((Psp(Kf(psi))-Kf(Psp(psi))-2*Dsp(psi)).expand().is_zero_matrix)
say("D: Einzelpruefung je Relation (alle Loesungen)", [all(c) for c in chk])
say("D: [D,P] = -P, [D,K] = K, [P,K] = 2D auf allen Loesungen n=1,2 (Tripel {1,2,3})", all(all(c) for c in chk))
a, b, c = sp.symbols('a b c')
adD = sp.Matrix([[0,0,0],[0,-1,0],[0,0,1]]); adP = sp.Matrix([[0,0,2],[1,0,0],[0,0,0]]); adK = sp.Matrix([[0,-2,0],[0,0,0],[-1,0,0]])
ad = a*adD+b*adP+c*adK
kil = sp.expand((ad*ad).trace())
say("D: Killing-Form B(aD+bP+cK) (symbolisch)", kil)
kf = lambda va, vb, vc: kil.subs({a: va, b: vb, c: vc})
say("D: B(D), B(P), B(P+K), B(P-K)", [kf(1,0,0), kf(0,1,0), kf(0,1,1), kf(0,1,-1)])
H = sp.hessian(kil, (a, b, c))/2
say("D: Signatur der Killing-Form", sorted(int(sp.sign(ev)) for ev in H.eigenvals()))
