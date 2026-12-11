# -*- coding: utf-8 -*-
"""k820 - Test H551: Zustandswirkung der Monodromie (Vorab: Vorab_H551_Zustandswirkung_der_Monodromie.md).
Reines sympy, exakt. Ausgabe ueber print (python3 k820_test_h551.py > k820_out.txt).
Das Skript rechnet nur; kein Gesamturteil."""
import sympy as sp

def P(s=""):
    print(s)

def meminfo():
    try:
        with open("/proc/meminfo") as f:
            for line in f:
                if line.startswith("MemAvailable"):
                    return line.strip()
    except Exception as e:
        return f"MemAvailable nicht lesbar: {e}"
    return "MemAvailable nicht gefunden"

RES = {}
def chk(name, ok):
    RES[name] = bool(ok); P(f"   [{'PASS' if ok else 'FAIL'}] {name}")

def yn(b): return "erfuellt" if b else "nicht erfuellt"

def Z(M): return M.applyfunc(sp.simplify) == sp.zeros(*M.shape)
def S(M): return M.applyfunc(sp.simplify)
def kron(A, B):
    r = A.shape[0]; c = A.shape[1]; r2 = B.shape[0]; c2 = B.shape[1]
    M = sp.zeros(r*r2, c*c2)
    for a in range(r):
        for b in range(c):
            M[a*r2:(a+1)*r2, b*c2:(b+1)*c2] = A[a, b]*B
    return M

P("k820 - Test H551 (Zustandswirkung der Monodromie), sympy exakt")
P("Freier Arbeitsspeicher: " + meminfo()); P()

# ---- Algebra (k776) ----
I2 = sp.eye(2)
i_g = sp.Matrix([[0, 1], [-1, 0]]); j_g = sp.Matrix([[1, 0], [0, -1]]); k_g = j_g*i_g
th = sp.symbols('theta', real=True)
def d(t): return sp.cos(t/2)*I2 - sp.sin(t/2)*i_g
ep = (I2 + j_g)/2; em = (I2 - j_g)/2
r2 = sp.sqrt(2)
C = sp.Matrix([1, 1])/r2; A = sp.Matrix([1, -1])/r2
CC = kron(C, C); AA = kron(A, A)
Bp = (CC + AA)/r2; Bm = (CC - AA)/r2
def Ad(X, Y): return S(X*Y*X.inv())
def ad_str(M):
    """Ausdruck M als a*1 + b*i + c*j + d*k (exakt)"""
    a, b, c, e = sp.symbols('a b c e')
    sol = sp.solve(list(sp.Matrix(a*I2 + b*i_g + c*j_g + e*k_g - M)), [a, b, c, e], dict=True)[0]
    out = []
    for nm, v in zip(['1', 'i', 'j', 'k'], [sol[a], sol[b], sol[c], sol[e]]):
        v = sp.simplify(v)
        if v != 0: out.append(f"({v})*{nm}")
    return " + ".join(out) if out else "0"

P("== V0 Kontrollen ==")
chk("V0.1 k = j*i = [[0,1],[1,0]]", k_g == sp.Matrix([[0, 1], [1, 0]]))
chk("V0.2 i^2 = -1, j^2 = 1, k^2 = 1", i_g**2 == -I2 and j_g**2 == I2 and k_g**2 == I2)
chk("V0.3 d(theta) = exp(-theta*i/2) (matrix exp, symbolisch theta=pi und generisch)",
    Z((-sp.pi*i_g/2).exp() - d(sp.pi)) and Z((-th*i_g/2).exp() - d(th)))
chk("V0.4 d(pi)^2 = -1 exakt", Z(d(sp.pi)**2 + I2))
chk("V0.5 d(pi)^4 = +1 exakt", Z(d(sp.pi)**4 - I2))
chk("V0.6 C Eigenvektor von k zu +1", Z(k_g*C - C))
chk("V0.7 A Eigenvektor von k zu -1", Z(k_g*A + A))
chk("V0.8 C, A orthonormal", sp.simplify((C.T*A)[0]) == 0 and sp.simplify((C.T*C)[0]) == 1 and sp.simplify((A.T*A)[0]) == 1)
Xp = d(sp.pi)
SX = None
def pairmat(X):
    """X(x)X auf span{CC,AA}: (2x2-Matrix, Residuum ausserhalb des Unterraums)"""
    Y = kron(X, X); M = sp.zeros(2, 2); res = sp.zeros(4, 1)
    for col, v in enumerate([CC, AA]):
        w = Y*v
        co = [sp.simplify((CC.T*w)[0]), sp.simplify((AA.T*w)[0])]
        M[0, col] = co[0]; M[1, col] = co[1]
        res += (w - co[0]*CC - co[1]*AA).applyfunc(sp.simplify)
    return M, S(res)
M_dpi, res_dpi = pairmat(Xp)
chk("V0.9 d(pi)(x)d(pi) auf {CC,AA} = sigma_x exakt, Unterraum invariant", M_dpi == sp.Matrix([[0, 1], [1, 0]]) and res_dpi == sp.zeros(4, 1))
chk("V0.10 B+ Eigenvektor von sigma_x(Paarraum) zu +1 (Rest 0)", Z(kron(Xp, Xp)*Bp - Bp))
chk("V0.11 B- Eigenvektor von sigma_x(Paarraum) zu -1 (Rest 0)", Z(kron(Xp, Xp)*Bm + Bm))
chk("V0.12 det d(theta) = 1 symbolisch fuer alle theta", sp.simplify(d(th).det()) == 1)
Adth_j = S((d(th)*j_g*d(-th)).applyfunc(lambda x: sp.simplify(sp.expand_trig(sp.expand(x)))))
Adth_i = S((d(th)*i_g*d(-th)).applyfunc(lambda x: sp.simplify(sp.expand_trig(sp.expand(x)))))
chk("V0.13a d(th)*d(-th) = 1 (Inverse d(-th))", Z((d(th)*d(-th)).applyfunc(lambda x: sp.expand_trig(sp.expand(x)))-I2) or Z((d(th)*d(-th)).applyfunc(lambda x: sp.simplify(sp.expand_trig(sp.expand(x))))-I2))
chk("V0.13b Ad_d(theta) j = cos(theta) j + sin(theta) k (symbolisch)", Z(Adth_j - (sp.cos(th)*j_g + sp.sin(th)*k_g)))
chk("V0.13c Ad_d(theta) i = i (symbolisch)", Z(Adth_i - i_g))
P("   Ad_d(theta) j = " + ad_str(Adth_j) + " ; Ad_d(theta) i = " + ad_str(Adth_i))
P()

# ---- Teil a ----
P("== Teil a: Kandidaten ==")
cands = [
    ("k", k_g), ("-k", -k_g),
    ("d(pi)", d(sp.pi)), ("-d(pi)", -d(sp.pi)),
    ("d(-pi)", d(-sp.pi)), ("-d(-pi)", -d(-sp.pi)),
    ("j", j_g), ("-j", -j_g), ("i", i_g), ("-i", -i_g),
]
P("   Matrizen: " + "; ".join(f"{n} = {M.tolist()}" for n, M in cands))
P("   Hinweis: d(pi) = -i, d(-pi) = +i; die Kandidaten d(pi), -d(pi), d(-pi), -d(-pi), i, -i liegen also in {+i, -i} (Wiederholungen bewusst nicht entfernt).")
Adpi = {nm: Ad(d(sp.pi), M) for nm, M in [('1', I2), ('i', i_g), ('j', j_g), ('k', k_g)]}
cond = {}
P()
for name, X in cands:
    P(f"-- Kandidat X = {name} = {X.tolist()}  (det = {X.det()})")
    imgs = {}
    for nm, Y in [('i', i_g), ('j', j_g), ('k', k_g), ('e+', ep), ('e-', em)]:
        imgs[nm] = Ad(X, Y)
        P(f"   Ad_X({nm}) = {ad_str(imgs[nm]) if nm in ('i','j','k') else imgs[nm].tolist()}")
    M, res = pairmat(X)
    inv = (res == sp.zeros(4, 1))
    P(f"   Paarwirkung X(x)X auf span{{CC,AA}}: Unterraum invariant: {inv}; Matrix (Basis CC, AA) = {M.tolist()}")
    # Strahl-Ebene: monomial-offdiagonal / diagonal
    offdiag_ray = inv and M[0, 0] == 0 and M[1, 1] == 0 and M[0, 1] != 0 and M[1, 0] != 0
    diag_ray = inv and M[0, 1] == 0 and M[1, 0] == 0
    sx = (M == sp.Matrix([[0, 1], [1, 0]]))
    P(f"   Paarwirkung: exakt = sigma_x: {sx}; Strahlen-Ebene (bis auf Phase/Vorzeichen) CC<->AA vertauscht: {offdiag_ray}; Strahlen fest: {diag_ray}; exakt = Einheit: {M == sp.eye(2)}")
    c1 = Z(imgs['j'] + j_g)
    c2 = Z(imgs['e+'] - em)
    c3 = inv and sx
    # (4): Lift von Ad_d(theta), theta 0..pi: Ad_X = Ad_d(pi) auf Basis 1,i,j,k, det X = +1 (Komponente der 1), X = +-d(pi)
    c4a = all(Z(Ad(X, Y) - Adpi[nm]) for nm, Y in [('i', i_g), ('j', j_g), ('k', k_g)])
    c4b = sp.simplify(X.det()) == 1
    c4c = Z(X - d(sp.pi)) or Z(X + d(sp.pi))
    c4 = c4a and c4b and c4c
    cond[name] = (c1, c2, c3, c4)
    P(f"   (1) j -> -j: {yn(c1)}")
    P(f"   (2) e+ <-> e- (Ad_X e+ = e-): {yn(c2)}")
    P(f"   (3) CC <-> AA exakt (sigma_x, Unterraum invariant): {yn(c3)}   [Strahlen-Ebene: {yn(offdiag_ray)}]")
    P(f"   (4) Lift von Ad_d(theta), theta 0->pi: Ad_X = Ad_d(pi) auf i,j,k: {c4a}; det X = +1 (Zshgskomponente der 1): {c4b}; X = +-d(pi): {c4c} => {yn(c4)}")
    P()

P("== Teil a: Eindeutigkeit des Lifts (exakt) ==")
a_, b_, c_, e_ = sp.symbols('a b c e', real=True)
Xg = sp.Matrix([[a_, b_], [c_, e_]])
eqs = []
for Y in [I2, i_g, j_g, k_g]:
    eqs += list(Xg*Y - Ad(d(sp.pi), Y)*Xg)
sol = sp.solve(eqs, [a_, b_, c_, e_], dict=True)
P(f"   Allgemeines X in M2(R) mit Ad_X = Ad_d(pi) (lineare Bedingung X*Y = Ad_d(pi)(Y)*X fuer Y in 1,i,j,k): {sol}")
Xsol = Xg.subs(sol[0]); free = list(Xsol.free_symbols)
P(f"   Loesungsraum: X = {Xsol.tolist()}, freie Parameter {free}")
chk("Teil a.E1 Loesungsraum eindimensional (X = lambda*Y, zentral)", len(free) == 1)
lam = free[0]
dets = sp.solve(sp.Eq(Xsol.det(), 1), lam)
P(f"   det X = 1 => {lam} in {dets}; X in {[Xsol.subs(lam, v).tolist() for v in dets]}")
chk("Teil a.E2 det X = 1 gibt genau X = +-d(pi)",
    len(dets) == 2 and all(Z(Xsol.subs(lam, v) - d(sp.pi)) or Z(Xsol.subs(lam, v) + d(sp.pi)) for v in dets))
chk("Teil a.E3 k, -k, j, -j: det = -1 (nicht in der Komponente der 1) und Ad_X != Ad_d(pi)",
    all(sp.simplify(M.det()) == -1 and not Z(Ad(M, i_g) - Adpi['i']) for n, M in cands if n in ('k', '-k', 'j', '-j')))
P(f"   Ad_k(i) = {ad_str(Ad(k_g, i_g))}, Ad_j(i) = {ad_str(Ad(j_g, i_g))}  gegen Ad_d(pi)(i) = {ad_str(Adpi['i'])}")
P()
P("== Teil a: Tabelle der Bedingungen (1)(2)(3)(4) ==")
for name, _ in cands:
    P(f"   {name:8s}: (1) {cond[name][0]!s:5s} (2) {cond[name][1]!s:5s} (3) {cond[name][2]!s:5s} (4) {cond[name][3]!s:5s}")
allfour = [n for n, _ in cands if all(cond[n])]
expected = [n for n, M in cands if Z(M - i_g) or Z(M + i_g)]
P(f"   Kandidaten mit (1)-(4): {allfour}; Kandidaten mit Matrix in {{+d(pi), -d(pi)}}: {expected}")
exact_class = (allfour == expected) and len(allfour) > 0
P(f"   Kandidaten mit (1)-(3), aber nicht (4): {[n for n,_ in cands if all(cond[n][:3]) and not cond[n][3]]}")
P(f"   Kandidaten, die (3) erfuellen: {[n for n,_ in cands if cond[n][2]]}; k und -k induzieren die Einheit: "
  f"{all(pairmat(M)[0] == sp.eye(2) for n, M in cands if n in ('k','-k'))}")
H551a = exact_class
P()

# ---- Teil b ----
P("== Teil b: Transport des ruhenden Zustands ==")
P("   T = X*d(2 pi k), Paar T(x)T; Kandidaten X = d(pi), d(-pi) (erfuellen (1)-(4) aus Teil a; X und -X sind in der Menge, gleiche Ad-Wirkung)")
Xs_b = [("d(pi)", d(sp.pi)), ("d(-pi)", d(-sp.pi))]
def u_eff(s): return j_g + s*i_g
psi0 = {}
for s in (1, -1):
    ns = u_eff(s).nullspace(); v = ns[0]; v = S(v/sp.sqrt(sp.simplify((v.T*v)[0])))
    psi0[s] = v
    P(f"   s={s:+d}: u_eff = {u_eff(s).tolist()}, Kern 1-dim: {len(ns)==1}, psi0 = {v.T.tolist()[0]}  (= {'A' if Z(v-A) or Z(v+A) else ('C' if Z(v-C) or Z(v+C) else '?')} bis auf Vorzeichen)")
    chk(f"Teil b.1 Kern(u_eff) 1-dim und psi0 in {{+-A, +-C}}, s={s:+d}", len(ns) == 1 and (Z(v-A) or Z(v+A) or Z(v-C) or Z(v+C)))
def rel(v, w):
    """Beziehung w zu v: '=' (gleich), '-' (negativ), 'Strahl' (parallel, anderer Faktor), 'fremd' (nicht parallel); bis auf Phase nur reelle Vielfache"""
    if Z(w - v): return "="
    if Z(w + v): return "-"
    n = len(v); rk = sp.Matrix.hstack(v, w).rank()
    return "Strahl" if rk == 1 else "fremd"
def rel_str(r): return {"=": "Rueckkehr (Vektor gleich)", "-": "Rueckkehr nur bis auf Vorzeichen (gleicher Strahl)", "Strahl": "gleicher Strahl", "fremd": "keine Rueckkehr"}[r]
def mpow_vec(M, n, v):
    w = v
    for _ in range(n): w = S(M*w)
    return w
K = range(1, 9); NS = (1, 2, 4)
ret = {}   # (Xname, s, notion, k, n) -> rel
for xn, X in Xs_b:
    for k in K:
        chk_d = Z(d(2*sp.pi*k) - (-1)**k*I2)
        if not chk_d: P("   WARNUNG d(2 pi k) != (-1)^k")
    for s in (1, -1):
        P(f"-- X = {xn}, s = {s:+d}, psi0 = {psi0[s].T.tolist()[0]}")
        for k in K:
            T = S(X*d(2*sp.pi*k)); TT = kron(T, T)
            pp = kron(psi0[s], psi0[s])
            row = []
            for n in NS:
                rv = rel(psi0[s], mpow_vec(T, n, psi0[s]))
                rr = "=" if rv in ("=",) else ("Strahl" if rv in ("-", "Strahl") else "fremd")
                rp = rel(pp, mpow_vec(TT, n, pp))
                ret[(xn, s, "vec", k, n)] = rv
                ret[(xn, s, "pair", k, n)] = rp
                row.append(f"n={n}: Vektor {rv:6s} Paar {rp:6s}")
            P(f"   k={k}: " + " | ".join(row))
    # B+- Transport
    for k in K:
        T = S(X*d(2*sp.pi*k)); TT = kron(T, T)
        row = []
        for n in NS:
            rbp = rel(Bp, mpow_vec(TT, n, Bp)); rbm = rel(Bm, mpow_vec(TT, n, Bm))
            ret[(xn, 0, "Bp", k, n)] = rbp; ret[(xn, 0, "Bm", k, n)] = rbm
            row.append(f"n={n}: B+ {rbp:6s} B- {rbm:6s}")
        P(f"   X={xn}, B+-: k={k}: " + " | ".join(row))
P("   Legende: '=' gleich, '-' negativ (gleicher Strahl), 'Strahl' parallel mit anderem Faktor, 'fremd' nicht parallel.")
# k-Abhaengigkeit
kdep = False
for (xn, s, notion, k, n), r in ret.items():
    if r != ret[(xn, s, notion, 1, n)]: kdep = True
chk("Teil b.2 Rueckkehr-Muster unabhaengig von k = 1..8 (alle X, s, Notionen, n)", not kdep)
P(f"   k-abhaengiges Muster gefunden: {kdep}")
# H551b-Lesung
def Kset(xn, s, notion, reading):
    out = []
    for k in K:
        if reading == "R1":
            ok = any(ret[(xn, s, notion, k, 1)] == v for v in (["="] if notion == "pair" or notion == "vec" else ["="]))
        else:
            ok = any(ret[(xn, s, notion, k, n)] == "=" for n in NS)
        out.append(ok)
    return [k for k, o in zip(K, out) if o]
def Kset_ray(xn, s, notion, reading):
    ns_ = (1,) if reading == "R1" else NS
    return [k for k in K if any(ret[(xn, s, notion, k, n)] in ("=", "-") for n in ns_)]
b_ok = False
P("   Rueckkehrmengen K (k in 1..8, bei denen der ruhende Zustand zurueckkehrt):")
for xn, _ in Xs_b:
    for s in (1, -1):
        for notion in ("vec", "pair"):
            for reading in ("R1", "R2"):
                kv = Kset(xn, s, notion, reading); kr = Kset_ray(xn, s, notion, reading)
                P(f"   X={xn}, s={s:+d}, {notion:4s}, {'nur 1 Umlauf' if reading=='R1' else 'n in {1,2,4}'}: exakt {kv}; bis auf Vorzeichen {kr}")
                for kk in (kv, kr):
                    if 3 not in kk and 4 in kk: b_ok = True
P(f"   Existiert eine Notion/Lesart, die k=3 ausschliesst und k=4 zulaesst: {b_ok}")
H551b = b_ok
P()

# ---- Teil c ----
P("== Teil c: Familien unter der Monodromie ==")
cok = True
for xn, X in Xs_b:
    ai = Ad(X, i_g)
    keep_i = Z(ai - i_g)
    P(f"-- X = {xn}: Ad_X i = {ad_str(ai)} -> i fest: {keep_i}")
    cok = cok and keep_i
    for s in (1, -1):
        img = Ad(X, u_eff(s)); tgt = -j_g + s*i_g
        eq = Z(img - tgt)
        negfam = Z(img + u_eff(-s))
        P(f"   s={s:+d}: Ad_X(j + s i) = {ad_str(img)}  (soll (-j)+s i: {eq}); = -(j + (-s) i) = -u_eff(-s): {negfam}")
        cok = cok and eq
        # Kern der Bildfamilie = Strahl von psi0(-s)
        kimg = img.nullspace()[0]
        chk(f"Teil c.1 Kern(Ad_X u_eff(s)) ist Strahl von psi0(-s), X={xn}, s={s:+d}", sp.Matrix.hstack(kimg, psi0[-s]).rank() == 1)
        chk(f"Teil c.2 X psi0(s) ist Strahl von psi0(-s), X={xn}, s={s:+d}", sp.Matrix.hstack(S(X*psi0[s]), psi0[-s]).rank() == 1)
H551c = cok
P("   Ruhender Paarzustand je Familie s: psi0(x)psi0 mit (u_eff(s) (x) 1) annulliert:")
I2k = I2
for s in (1, -1):
    ann = {}
    for nm, v in (("CC", CC), ("AA", AA)):
        ann[nm] = Z(kron(u_eff(s), I2)*v) and Z(kron(I2, u_eff(s))*v)
    P(f"   s={s:+d}: CC annulliert: {ann['CC']}, AA annulliert: {ann['AA']}  -> ruhender Paarzustand: {[n for n in ann if ann[n]]}")
    chk(f"Teil c.3 genau ein von CC, AA ruht in Familie s={s:+d}", sum(ann.values()) == 1)
    chk(f"Teil c.4 ruhender Paarzustand = psi0(x)psi0 (bis Vorzeichen), s={s:+d}", Z(kron(psi0[s], psi0[s]) - (AA if ann['AA'] else CC)) or Z(kron(psi0[s], psi0[s]) + (AA if ann['AA'] else CC)))
for nm, B in (("B+", Bp), ("B-", Bm)):
    cc = sp.simplify((CC.T*B)[0]); aa = sp.simplify((AA.T*B)[0])
    both = cc != 0 and aa != 0
    ann_s = {s: (Z(kron(u_eff(s), I2)*B)) for s in (1, -1)}
    P(f"   {nm} = {cc}*CC + {aa}*AA: beide Anteile ungleich 0: {both}; von u_eff(s)(x)1 annulliert (s=+1, s=-1): {ann_s[1]}, {ann_s[-1]}")
    chk(f"Teil c.5 {nm} ist Ueberlagerung beider ruhender Zustaende (Gewichte 1/sqrt2, kein Familienzustand)", both and not ann_s[1] and not ann_s[-1])
P()

# ---- Kriterien ----
npass = sum(RES.values()); nfail = len(RES) - npass
P("== Zaehlung ==")
P(f"   Kontrollen/Pruefungen: {len(RES)}; PASS {npass}; FAIL {nfail}")
if nfail: P("   FAIL: " + "; ".join(k for k, v in RES.items() if not v))
P()
P("== Kriterien (nur Wortlaut der Vorab-Notiz) ==")
P(f"   H551a (genau die Klasse d(+-pi) erfuellt (1)-(4)): {yn(H551a)}")
P(f"   H551b (k = 3 ausgeschlossen, k = 4 zugelassen): {yn(H551b)}")
P(f"   H551c (Ad_X i = +i und Ad_X(j + s i) = (-j) + s i): {yn(H551c)}")
