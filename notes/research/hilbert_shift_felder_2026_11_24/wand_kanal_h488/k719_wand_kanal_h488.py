"""k719 (Test H488): Waehlt die Wand den Kanal J_B fuer die Zaehlung?  Vorab: Vorab_H488.md.
Aufruf aus diesem Ordner:  python3 k719_wand_kanal_h488.py > k719_out.txt
Kein Urteil, nur Zahlen/Reste. sympy exakt (Matrizen aus ganzzahligen Cayley-Dickson-Strukturkonstanten).
Wand-Algebra und Muster wie k709 (H479): Komponentenreihenfolge (1, j, i, k) fuer GS = [+1,-1]; drei Waende (g1,g2,+1), X = e4.
Sedenionen/Oktonionen: Cayley-Dickson mit allen g = -1, e = e_{n/2}, wie k712/k718 (LRe)."""
import itertools, time
import numpy as np
import sympy as sp
import mpmath as mp

T0 = time.time()
R2 = sp.Rational
I_ = sp.I


# ------------------------------------------------------------------ Cayley-Dickson (wie k709 / k712)
def conj(x):
    n = len(x)
    if n == 1:
        return x.copy()
    h = n // 2
    return np.concatenate([conj(x[:h]), -x[h:]])


def mul(x, y, gs):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    g, rest = gs[-1], gs[:-1]
    return np.concatenate([mul(a, c, rest) + g * mul(conj(d), b, rest), mul(d, a, rest) + mul(b, conj(c), rest)])


def E(n, k):
    e = np.zeros(n, dtype=int)
    e[k] = 1
    return e


class Alg:
    def __init__(self, name, gs, sp_idx):
        self.name, self.gs, self.n = name, list(gs), 2 ** len(gs)
        n = self.n
        self.sidx = sp_idx
        self.Lb = [sp.Matrix(np.array([mul(E(n, k), E(n, q), self.gs) for q in range(n)]).T.tolist()) for k in range(n)]
        self.Rb = [sp.Matrix(np.array([mul(E(n, q), E(n, k), self.gs) for q in range(n)]).T.tolist()) for k in range(n)]
        self.iota = sp.zeros(n, 2)
        self.iota[0, 0] = 1
        self.iota[sp_idx, 1] = 1
        self.S = sp.Matrix(n, 1, lambda a, b: 1 if a == sp_idx else 0)
        self.one = sp.Matrix(n, 1, lambda a, b: 1 if a == 0 else 0)

    def L(self, u):
        return sum((u[k] * self.Lb[k] for k in range(self.n)), sp.zeros(self.n, self.n))

    def R(self, u):
        return sum((u[k] * self.Rb[k] for k in range(self.n)), sp.zeros(self.n, self.n))

    def prod(self, x, y):
        return self.L(x) * y


def simp(M):
    return M.applyfunc(lambda z: sp.simplify(sp.cancel(sp.expand(z))))


def is_zero(M):
    return all(sp.simplify(sp.cancel(sp.expand(z))) == 0 for z in M)


def fmtM(M):
    return str(simp(M).tolist())


def zero_or(M):
    Ms = simp(M)
    return "0 (exakt)" if all(z == 0 for z in Ms) else str(Ms.tolist())


SIG = sp.Matrix([[0, 1], [1, 0]])
I2 = sp.eye(2)

# Muster
walls = [Alg("eine Wand (GS=[+1,-1], Spiegel j)", [+1, -1], 1)]
for g12 in itertools.product((+1, -1), repeat=2):
    walls.append(Alg(f"drei Waende, Muster {tuple(list(g12) + [+1])}, Spiegel X = e4", list(g12) + [+1], 4))

print("=" * 100)
print("H488 (k719)  Waehlt die Wand den Kanal J_B?  (sympy exakt)")
print("=" * 100)

# Grundobjekte je Muster
for A in walls:
    n = A.n
    S = A.S
    A.LS, A.RS = A.L(S), A.R(S)
    A.JR = (A.LS.inv() * A.RS)
    A.G = -R2(1, 2) * A.LS - A.RS
    A.ep, A.em = (A.one + S) / 2, (A.one - S) / 2
    A.g = R2(1, 2) * sp.eye(n) + A.JR

# ============================================================ K1
print("\n" + "=" * 100 + "\nK1: J_R^W = L(S)^-1 R(S), Kern-Ebene (1, S), Tausch sigma\n" + "=" * 100)
for A in walls:
    n = A.n
    print(f"\n--- {A.name} (n={n}) ---")
    print(f"  S*S = {(A.LS * A.S).T.tolist()} (Soll +1 an Index 0); L(S)^2 = 1: {is_zero(A.LS**2 - sp.eye(n))}")
    print(f"  Kern-Ebene invariant unter L(S): {is_zero((A.LS * A.iota) - A.iota * (A.iota.T * A.LS * A.iota))}; unter R(S): {is_zero((A.RS * A.iota) - A.iota * (A.iota.T * A.RS * A.iota))}")
    Lk = A.iota.T * A.LS * A.iota
    Rk = A.iota.T * A.RS * A.iota
    Jk = A.iota.T * A.JR * A.iota
    print(f"  L(S)|Kern = {Lk.tolist()}, R(S)|Kern = {Rk.tolist()}, J_R^W|Kern = {Jk.tolist()}")
    print(f"  sigma = L(S)|Kern = R(S)|Kern = [[0,1],[1,0]]: {Lk == SIG and Rk == SIG}")
    print(f"  J_R^W^2 = 1: {is_zero(A.JR**2 - sp.eye(n))}")
    rest = [q for q in range(n) if q not in (0, A.sidx)]
    JRr = A.JR.extract(rest, rest)
    print(f"  J_R^W Restblock ({len(rest)}x{len(rest)}) = -1: {is_zero(JRr + sp.eye(len(rest)))}; Kopplung Kern<->Rest = 0: {is_zero(A.JR.extract(rest, [0, A.sidx])) and is_zero(A.JR.extract([0, A.sidx], rest))}")
    print(f"  Spektrum J_R^W: {A.JR.eigenvals()}   (Kern-Ebene: {Jk.eigenvals()}; Rest: {JRr.eigenvals()})")
    print(f"  Spektrum g = 1/2 + J_R^W: {A.g.eigenvals()}")
    print(f"  G_S = -1/2 L(S) - R(S): Spektrum {A.G.eigenvals()}; G e+ = {(A.G * A.ep - R2(-3, 2) * A.ep).T.tolist()} (Rest zu -3/2 e+), G e- Rest zu +3/2 e-: {(A.G * A.em - R2(3, 2) * A.em).T.tolist()}")
    # J_B|Kern = sigma ?  (J_B = L C in k718 fuer e^2=-1; hier: Tausch der Kern-Ebene)
    print(f"  Hinweis: Tausch sigma der Kern-Ebene = L(S)|Kern = R(S)|Kern (exakt oben); Eigenvektoren e+ (Eigenwert +1), e- (Eigenwert -1)")


# ============================================================ Hilfsfunktionen K2/K3
def Phi_of(A, u):
    """Phi_u = iota*P + L_u*iota (n x 2), P orthogonaler (hermitescher) Projektor auf ker(L_u iota) in der Kern-Ebene."""
    M = A.L(u) * A.iota
    ns = M.nullspace()
    if ns:
        V = sp.Matrix.hstack(*ns)
        P = V * (V.H * V).inv() * V.H
        P = simp(P)
    else:
        P = sp.zeros(2, 2)
    return A.iota * P + M, P, M, ns


def kern_desc(ns):
    out = []
    for v in ns:
        v = sp.simplify(v)
        if v[0] != 0:
            v = v / v[0]
        out.append(f"(x0,xS) ~ ({sp.simplify(v[0])}, {sp.simplify(v[1])})")
    return out


def k2_case(A, label, u, extra=""):
    n = A.n
    Phi, P, M, ns = Phi_of(A, u)
    print(f"\n  [{label}] {extra}")
    print(f"    Rang L_u|Kern-Ebene = {M.rank()}, Kern: {kern_desc(ns) if ns else 'trivial'}; u*u = {sp.simplify(A.L(u) * u).T.tolist()[0][:1]} (Index 0), 1-Anteil u0 = {sp.simplify(u[0])}")
    L_e = {}
    for nm, v in (("e+", (1, 1)), ("e-", (1, -1))):
        vv = sp.Matrix([v[0], v[1]])
        L_e[nm] = sp.simplify((M * vv).norm()**2) if not any(s.free_symbols for s in M) else None
    res = {}
    for s in (+1, -1):
        Res = (R2(1, 2) * sp.eye(n) + A.JR) * Phi - Phi * (R2(1, 2) * I2 + s * SIG)
        res[s] = Res
        print(f"    (1/2 + J_R^W) Phi - Phi (1/2 {'+' if s > 0 else '-'} sigma) = {zero_or(Res)}")
    return Phi, P, M, ns, res


def k3_case(A, label, u, Jmat=None, JRmat=None, Dm=None):
    """Loese J (2x2, reell/symbolisch) aus J_R L_u iota Dm = L_u iota Dm J."""
    n = A.n
    p, q, r, s = sp.symbols('p q r s')
    J = sp.Matrix([[p, q], [r, s]])
    JRm = A.JR if JRmat is None else JRmat
    Dd = I2 if Dm is None else Dm
    M = A.L(u) * A.iota * Dd
    eqs = list(simp(JRm * M - M * J))
    eqs = [e for e in eqs if e != 0]
    sol = sp.linsolve(eqs, [p, q, r, s]) if eqs else None
    if sol is None:
        Jf = J
    else:
        sol = list(sol)
        if not sol:
            print(f"\n  [{label}] lineares System unloesbar: keine J")
            return None
        Jf = sp.Matrix([[sol[0][0], sol[0][1]], [sol[0][2], sol[0][3]]])
    free = sorted(Jf.free_symbols & {p, q, r, s}, key=str)
    print(f"\n  [{label}] Rang(L_u iota D) = {M.rank()}; Loesungsmenge von J_R M = M J (affin): J = {Jf.tolist()}  (freie Parameter {free})")
    inv_eq = [e for e in simp(Jf * Jf - I2) if e != 0]
    if free:
        invsol = sp.solve(inv_eq, free, dict=True) if inv_eq else [{}]
    else:
        invsol = [{}] if not inv_eq else []
    print(f"    Involutionen (J^2 = 1) aus der Familie: {len(invsol)} Loesungsast/aeste")
    out = []
    for sl in invsol:
        Ji = simp(Jf.subs(sl))
        freei = sorted(Ji.free_symbols & {p, q, r, s}, key=str)
        ortho_eq = [e for e in simp(Ji.T * Ji - I2) if e != 0]
        if freei:
            osol = sp.solve(ortho_eq, freei, dict=True) if ortho_eq else [{}]
        else:
            osol = [{}] if not ortho_eq else []
        print(f"      J = {Ji.tolist()}  (freie Param. {freei})")
        for o in osol:
            Jo = simp(Ji.subs(o))
            tag = []
            if Jo == -I2: tag.append("= -1")
            if Jo == I2: tag.append("= +1")
            if Jo == SIG: tag.append("= +sigma")
            if Jo == -SIG: tag.append("= -sigma")
            print(f"         orthogonal (J^T J = 1): J = {Jo.tolist()} {' '.join(tag)}  (Param. {sorted(Jo.free_symbols & {p,q,r,s}, key=str)})")
        if not osol:
            print("         orthogonal: keine Loesung in dieser Familie")
        out.append((Ji, osol))
    return Jf, out


# ============================================================ K2 / K3
A1 = walls[0]
n_ = A1.n
iv, jv = sp.Matrix(E(4, 2).tolist()), sp.Matrix(E(4, 1).tolist())
kv = sp.Matrix(mul(E(4, 1), E(4, 2), A1.gs).tolist())
npl = (A1.em * 0 + (A1.prod(A1.em, iv))) if False else None
em1, ep1 = A1.em, A1.ep
npl = A1.L(A1.L(em1) * iv) * ep1
nmi = A1.L(A1.L(ep1) * iv) * em1
Aa, Bb = sp.symbols('A B', real=True)
print("\n" + "=" * 100 + "\nK2: (1/2 + J_R^W) Phi_u = Phi_u (1/2 +- sigma) auf der Kern-Ebene\n" + "=" * 100)
print("\n--- eine Wand ---")
print(f"  n+ = e- i e+ = {npl.T.tolist()}, n- = e+ i e- = {nmi.T.tolist()}  (Komponenten 1, j, i, k)")
K2res = {}
K2res['n+'] = k2_case(A1, "i) Einbahn u = n+ (annulliert e-)", npl)
K2res['n-'] = k2_case(A1, "i) Einbahn u = n- (annulliert e+)", nmi)
K2res['AB'] = k2_case(A1, "ii) u = A n+ + B n- (A,B reell, symbolisch, AB != 0)", Aa * npl + Bb * nmi)
Phi, P, M, ns, res = K2res['AB']
for s in (+1, -1):
    conds = [sp.simplify(z) for z in res[s] if sp.simplify(z) != 0]
    print(f"    Bedingung Rest(s={s:+d}) = 0 fuer alle Eintraege: Loesungen (A,B) = {sp.solve(conds, [Aa, Bb], dict=True)}")
for (A_, B_) in ((1, 1), (1, -1), (2, 3)):
    k2_case(A1, f"ii) u = {A_} n+ + {B_} n- (numerisch)", A_ * npl + B_ * nmi)

# drei Waende
three = {}
for A in walls[1:]:
    n = A.n
    print(f"\n--- {A.name} ---")
    for lam, lab in ((R2(-1, 2), "-1/2"), (R2(1, 2), "+1/2")):
        ns_ = (A.G - lam * sp.eye(n)).nullspace()
        Bm = sp.Matrix.hstack(*ns_)
        print(f"  Eigenraum G_X = {lab}: Dimension {len(ns_)}; 1-Anteile (Index 0) = {[sp.simplify(v[0]) for v in ns_]}; |L_v e+| = {[sp.simplify((A.L(v) * A.ep).norm()) for v in ns_]}, |L_v e-| = {[sp.simplify((A.L(v) * A.em).norm()) for v in ns_]}")
        c = sp.symbols('c1 c2 c3', real=True)
        u = sum((c[t] * ns_[t] for t in range(len(ns_))), sp.zeros(n, 1))
        three[(A.name, lab)] = (ns_, u, c)
        k2_case(A, f"i) Einbahn: allgemeines Element des Eigenraums G_X = {lab} (c1,c2,c3 symbolisch)", u)
        # numerische Elemente
        rng = np.random.default_rng(488)
        for t in range(2):
            cc = [int(z) for z in rng.integers(-3, 4, size=3)]
            uu = sum((cc[q_] * ns_[q_] for q_ in range(3)), sp.zeros(n, 1))
            k2_case(A, f"i) Einbahn: Eigenraum {lab}, c = {cc}", uu)
    # (ii) allgemeine u
    (nsm, _, _) = three[(A.name, "-1/2")]; (nsp, _, _) = three[(A.name, "+1/2")]
    a_el = nsm[0] + 2 * nsm[1] - nsm[2]
    b_el = 3 * nsp[0] - nsp[1] + nsp[2]
    k2_case(A, "ii) u = A a + B b (a in E(-1/2), b in E(+1/2) fest, A,B symbolisch)", Aa * a_el + Bb * b_el)
    rng = np.random.default_rng(7)
    for t in range(3):
        v = [int(z) for z in rng.integers(-3, 4, size=n - 1)]
        uu = sp.Matrix([0] + v)
        k2_case(A, f"ii) Zufalls-u ohne 1-Anteil (ganzzahlig) {v}", uu)

# ============================================================ K3
print("\n" + "=" * 100 + "\nK3: Menge der Involutionen J (2x2) mit J_R^W L_u = L_u J auf der Kern-Ebene; orthogonale Loesungen\n" + "=" * 100)
print("\n--- eine Wand ---")
k3_case(A1, "a) Einbahn u = n+", npl)
k3_case(A1, "a) Einbahn u = n-", nmi)
k3_case(A1, "b) u = A n+ + B n- (symbolisch)", Aa * npl + Bb * nmi)
k3_case(A1, "b) u = n+ + n-", npl + nmi)
for A in walls[1:]:
    print(f"\n--- {A.name} ---")
    for lab in ("-1/2", "+1/2"):
        ns_, u, c = three[(A.name, lab)]
        k3_case(A, f"a) Einbahn, allgemeines Element Eigenraum G_X = {lab} (symbolisch)", u)
        k3_case(A, f"a) Einbahn, Eigenraum {lab}, c = (1,2,-1)", ns_[0] + 2 * ns_[1] - ns_[2])
    (nsm, _, _) = three[(A.name, "-1/2")]; (nsp, _, _) = three[(A.name, "+1/2")]
    a_el = nsm[0] + 2 * nsm[1] - nsm[2]
    b_el = 3 * nsp[0] - nsp[1] + nsp[2]
    k3_case(A, "b) u = A a + B b (symbolisch)", Aa * a_el + Bb * b_el)
    k3_case(A, "b) u = a + b (numerisch)", a_el + b_el)
    rng = np.random.default_rng(11)
    v = [int(z) for z in rng.integers(-3, 4, size=A.n - 1)]
    k3_case(A, f"b) Zufalls-u {v}", sp.Matrix([0] + v))

# ============================================================ K4
print("\n" + "=" * 100 + "\nK4: Sym^k, Eigenwerte von g = 1/2 + J_R^W auf Phi(e+)^k, Phi(e-)^k; G-Werte\n" + "=" * 100)


def eig_on(Mx, v):
    """Eigenwert von Mx auf v (exakt) oder None; Rest."""
    w = Mx * v
    idx = [t for t in range(len(v)) if v[t] != 0]
    lam = sp.simplify(w[idx[0]] / v[idx[0]])
    rest = sp.simplify((w - lam * v).norm())
    return lam, rest


def tens_pow_apply(Mx, v, k):
    Mn = np.array(Mx.tolist(), dtype=float); vn = np.array(v.tolist(), dtype=float).ravel()
    T = vn
    for _ in range(k - 1):
        T = np.kron(T, vn)
    Tn = T.reshape([len(vn)] * k)
    for ax in range(k):
        Tn = np.moveaxis(np.tensordot(Mn, Tn, axes=([1], [ax])), 0, ax)
    return T, Tn.ravel()


cases = [(A1, "eine Wand, u = n+ (annulliert e-)", npl), (A1, "eine Wand, u = n- (annulliert e+)", nmi)]
for A in walls[1:]:
    for lab in ("-1/2", "+1/2"):
        ns_, u, c = three[(A.name, lab)]
        cases.append((A, f"{A.name}, E(G_X={lab}), c = (1,2,-1)", ns_[0] + 2 * ns_[1] - ns_[2]))
for A, lab, u in cases:
    Phi, P, M, ns, res = Phi_of(A, u) + (None,)
    pe = Phi * sp.Matrix([1, 1]) / 2   # Phi(e+)
    pm = Phi * sp.Matrix([1, -1]) / 2  # Phi(e-)
    print(f"\n  [{lab}]")
    for nm, v in (("Phi(e+)", pe), ("Phi(e-)", pm)):
        lam, r1 = eig_on(A.g, v)
        gl, r2 = eig_on(A.G, v)
        print(f"    {nm}: |.|^2 = {sp.simplify(v.dot(v))}; (1/2+J_R^W) Phi = {lam} Phi (Rest {r1}); G Phi = {gl} Phi (Rest {r2}); Phi(e) in Kern-Ebene: {all(v[t] == 0 for t in range(A.n) if t not in (0, A.sidx))}")
    l1, _ = eig_on(A.g, pe); l2, _ = eig_on(A.g, pm)
    print(f"    Verhaeltnis lambda(Phi e+)/lambda(Phi e-) = {sp.simplify(l1 / l2)}; Betrag {sp.simplify(abs(l1 / l2))}")
    for k in range(1, 6):
        outs = []
        for nm, v, l in (("e+", pe, l1), ("e-", pm, l2)):
            T, T2 = tens_pow_apply(A.g, v, k)
            ratio = T2[np.argmax(np.abs(T))] / T[np.argmax(np.abs(T))]
            rest = np.abs(T2 - ratio * T).max()
            outs.append((ratio, rest, float(l) ** k))
        print(f"    k={k}: g^(x k) auf Phi(e+)^k = {outs[0][0]:+.6f} (Soll {outs[0][2]:+.6f}, Rest {outs[0][1]:.1e}); auf Phi(e-)^k = {outs[1][0]:+.6f} (Soll {outs[1][2]:+.6f}, Rest {outs[1][1]:.1e}); |Verhaeltnis| = {abs(outs[0][0]/outs[1][0]):.8f} (3^-k = {3.0**-k:.8f}, 3^k = {3.0**k:.1f})")
print("  Hinweis: Die Sym^k-Pruefung ist tautologisch (g^(x k) v^(x k) = (g v)^(x k)); sie bestaetigt nur (Eigenwert)^k.")

# ============================================================ K5
print("\n" + "=" * 100 + "\nK5: Sedenionen (n=16), Oktonionen (n=8): x(1 +- e) = 0 / x(1 +- i e) = 0 im Richtungsraum\n" + "=" * 100)


class CDfull:
    def __init__(self, n):
        self.n = n
        self.gs = [-1] * int(np.log2(n))
        self.h = n // 2
        self.Lb = [sp.Matrix(np.array([mul(E(n, k), E(n, q), self.gs) for q in range(n)]).T.tolist()) for k in range(n)]
        self.Rb = [sp.Matrix(np.array([mul(E(n, q), E(n, k), self.gs) for q in range(n)]).T.tolist()) for k in range(n)]
        self.Le, self.Re = self.Lb[self.h], self.Rb[self.h]
        self.JR = self.Le.inv() * self.Re
        C = sp.diag(*([1] * self.h + [-1] * self.h))
        self.JB = self.Le * C
        self.iota = sp.zeros(n, 2); self.iota[0, 0] = 1; self.iota[self.h, 1] = 1

    def L(self, x):
        return sum((x[k] * self.Lb[k] for k in range(self.n) if x[k] != 0), sp.zeros(self.n, self.n))


CDs = {}
for n in (8, 16):
    C = CDfull(n)
    CDs[n] = C
    h = C.h
    print(f"\n--- n = {n} (e = e_{h}, e*e = {mul(E(n,h),E(n,h),C.gs)[0]:+d}); J_R = L(e)^-1 R(e): Kernblock {C.iota.T*C.JR*C.iota}, J_R^2 = 1: {is_zero(C.JR**2-sp.eye(n))}; J_B = L(e) C: Kernblock {(C.iota.T*C.JB*C.iota).tolist()}")
    dirs = [q for q in range(n) if q not in (0, h)]
    # Spalten: Bild von e_q (q in dirs) unter x -> x*(1 + s*c*e), c in {1, i}
    for lab, cc in (("1 + e", 1), ("1 - e", -1), ("1 + i e", I_), ("1 - i e", -I_)):
        Mx = sp.Matrix.hstack(*[sp.Matrix(mul(E(n, q), E(n, 0), C.gs).tolist()) + cc * sp.Matrix(mul(E(n, q), E(n, h), C.gs).tolist()) for q in dirs])
        rk = Mx.rank()
        print(f"  x*({lab}) = 0, x in Richtungsraum (dim {len(dirs)}): Rang {rk}, Nullraum-Dimension {len(dirs) - rk}  ({'reell' if cc in (1,-1) else 'komplex (Koeffizienten in C)'})")
    # Kontrolle auch: x in allen n Dimensionen (mit 1- und e-Anteil)
    for lab, cc in (("1 + e", 1), ("1 + i e", I_)):
        Mx = sp.Matrix.hstack(*[sp.Matrix(mul(E(n, q), E(n, 0), C.gs).tolist()) + cc * sp.Matrix(mul(E(n, q), E(n, h), C.gs).tolist()) for q in range(n)])
        print(f"  Kontrolle: x in ganz R^{n} / C^{n}: x*({lab}) = 0, Nullraum-Dimension {n - Mx.rank()}")
    # K2 / K3 dort wiederholen fuer (1 +- i e)
    for sgn in (+1, -1):
        cc = sgn * I_
        Mx = sp.Matrix.hstack(*[sp.Matrix(mul(E(n, q), E(n, 0), C.gs).tolist()) + cc * sp.Matrix(mul(E(n, q), E(n, h), C.gs).tolist()) for q in dirs])
        ns_ = Mx.nullspace()
        print(f"\n  K2 dort fuer x*(1 {'+' if sgn>0 else '-'} i e) = 0 (Nullraum dim {len(ns_)}):")
        if not ns_:
            continue
        # Elemente x in C^n (Koordinaten im Richtungsraum -> volle Koordinaten)
        def embed(v):
            x = sp.zeros(n, 1)
            for t, q in enumerate(dirs):
                x[q] = v[t]
            return x
        xs = [embed(v) for v in ns_]
        xgen = sum((R2(t + 2, 3) * xs[t] + I_ * R2(1, t + 2) * xs[t] for t in range(len(xs))), sp.zeros(n, 1))
        # Test: jedes Basiselement und ein allgemeines Element
        for lab, x in [(f"Basiselement {t+1}", xs[t]) for t in range(len(xs))] + [("allgemeines komplexes Element", xgen)]:
            Lx = C.L(x)
            Mk = Lx * C.iota
            nsk = Mk.nullspace()
            if nsk:
                V = sp.Matrix.hstack(*nsk)
                Pp = simp(V * (V.H * V).inv() * V.H)
            else:
                Pp = sp.zeros(2, 2)
            Phi = C.iota * Pp + Mk
            JBk = SIG
            r = []
            rho = C.iota.T * C.L(sp.Matrix(E(n, C.h).tolist())) * C.iota  # L(e)|Kern (Drehung)
            for tag, T in (("+J_B|Kern", JBk), ("-J_B|Kern", -JBk), ("+i*L(e)|Kern", I_ * rho), ("-i*L(e)|Kern", -I_ * rho)):
                Res = (R2(1, 2) * sp.eye(n) + C.JR) * Phi - Phi * (R2(1, 2) * I2 + T)
                r.append(f"{tag}: {'0' if is_zero(Res) else 'Rest != 0 (max |.| = ' + str(max(abs(sp.N(z)) for z in simp(Res))) + ')'}")
            Ker = [list(sp.simplify(v / v[0])) for v in nsk]
            print(f"    {lab}: Rang L_x|Kern = {Mk.rank()}, Kern(L_x|Kern) = {Ker}; (1/2+J_R)Phi = Phi(1/2 + T), T = +-J_B|Kern bzw. +-i L(e)|Kern: " + "; ".join(r) + f"; x*x = {sp.simplify((C.L(x)*x)[0])}")
        # K3: J mit J_R L_x iota = L_x iota J (komplexe 2x2)
        rho0 = C.iota.T * C.L(sp.Matrix(E(n, C.h).tolist())) * C.iota
        p, q_, r_, s_ = sp.symbols('p q r s')
        J = sp.Matrix([[p, q_], [r_, s_]])
        Lx = C.L(xgen) * C.iota
        eqs = [e for e in simp(C.JR * Lx - Lx * J) if e != 0]
        sol = list(sp.linsolve(eqs, [p, q_, r_, s_]))
        if not sol:
            print("    K3 dort: keine J")
        else:
            Jf = sp.Matrix([[sol[0][0], sol[0][1]], [sol[0][2], sol[0][3]]])
            print(f"    K3 dort (allgemeines Element): Loesungsfamilie J_R L_x = L_x J: J = {simp(Jf).tolist()}")
            fr = sorted(Jf.free_symbols & {p, q_, r_, s_}, key=str)
            inv_eq = [e for e in simp(Jf * Jf - I2) if e != 0]
            invsol = sp.solve(inv_eq, fr, dict=True) if (inv_eq and fr) else ([{}] if not inv_eq else [])
            for sl in invsol:
                Ji = simp(Jf.subs(sl))
                print(f"      Involution: J = {Ji.tolist()}")
                fi = sorted(Ji.free_symbols & {p, q_, r_, s_}, key=str)
                if fi:
                    aa, bb = sp.symbols('aa bb', real=True)
                    Jr = Ji.subs({fi[0]: aa + I_ * bb})
                    ue = [sp.simplify(w) for e in (Jr.H * Jr - I2) for w in (sp.re(sp.expand(e)), sp.im(sp.expand(e)))]
                    ue = [e for e in ue if e != 0]
                    us = sp.solve(ue, [aa, bb], dict=True)
                    print(f"        unitaer (J^H J = 1) in dieser Familie: {[simp(Jr.subs(u_)).tolist() for u_ in us]}; = +-i L(e)|Kern: {[simp(Jr.subs(u_)) in (I_*rho0, -I_*rho0) for u_ in us]}")
                else:
                    print(f"        unitaer: {simp(Ji.H*Ji - I2) == sp.zeros(2,2)}")

# ============================================================ K6
print("\n" + "=" * 100 + "\nK6: Woerterbuch DW (1 -> 1, e8 -> i_c j), Bild reeller Kern-Strahlen; J mit J_R^W L_u D = L_u D J\n" + "=" * 100)
print("  D = diag(1, i_c) in der Kern-Ebene (1, j) der einen Wand; J reell/komplex 2x2 auf der reellen Ebene (x0, x8).")


def k3_complex(A, label, u, Dm, real_J=True):
    p, q, r, s = sp.symbols('p q r s', real=real_J)
    J = sp.Matrix([[p, q], [r, s]])
    M = A.L(u) * A.iota * Dm
    eqs = []
    for z in simp(A.JR * M - M * J):
        z = sp.expand(z)
        if real_J:
            re_, im_ = sp.re(z), sp.im(z)
            eqs += [sp.simplify(re_), sp.simplify(im_)]
        else:
            eqs.append(z)
    eqs = [e for e in eqs if e != 0]
    sol = list(sp.linsolve(eqs, [p, q, r, s])) if eqs else None
    kind = "reell" if real_J else "komplex"
    print(f"\n  [{label}; J {kind}] Rang(L_u iota D) = {M.rank()}, Kern(L_u iota D) = {kern_desc(M.nullspace()) if M.nullspace() else 'trivial'}")
    if sol is None:
        Jf = J
    elif not sol:
        print("    keine Loesung J")
        return
    else:
        Jf = sp.Matrix([[sol[0][0], sol[0][1]], [sol[0][2], sol[0][3]]])
    print(f"    Loesungsfamilie J = {simp(Jf).tolist()}")
    fr = sorted(Jf.free_symbols & {p, q, r, s}, key=str)
    inv_eq = [e for e in simp(Jf * Jf - I2) if e != 0]
    if real_J:
        inv_eq = [sp.simplify(w) for e in inv_eq for w in (sp.re(sp.expand(e)), sp.im(sp.expand(e)))]
        inv_eq = [e for e in inv_eq if e != 0]
    invsol = sp.solve(inv_eq, fr, dict=True) if (inv_eq and fr) else ([{}] if not inv_eq else [])
    print(f"    Involutionen J^2 = 1: {len(invsol)} Aeste")
    for sl in invsol:
        Ji = simp(Jf.subs(sl))
        fi = sorted(Ji.free_symbols & {p, q, r, s}, key=str)
        orth = [e for e in simp(Ji.T * Ji - I2) if e != 0]
        osol = (sp.solve([sp.simplify(w) for e in orth for w in (sp.re(sp.expand(e)), sp.im(sp.expand(e)))], fi, dict=True) if fi else ([{}] if not orth else [])) if real_J else None
        print(f"      J = {Ji.tolist()}  (frei {fi}); orthogonal: {[simp(Ji.subs(o)).tolist() for o in osol] if osol is not None else 'n/a'}")


for nm, Dm in (("DW", sp.diag(1, I_)), ("DW'", sp.diag(1, -I_)), ("D1 (zur Kontrolle: e8 -> j reell)", I2)):
    print(f"\n  === Woerterbuch {nm} ===")
    for lab, u in (("u = n+ (Einbahn)", npl), ("u = n- (Einbahn)", nmi), ("u = n+ + n- (AB != 0)", npl + nmi), ("u = A n+ + B n- (symbolisch)", Aa * npl + Bb * nmi)):
        k3_complex(A1, f"{nm}, {lab}", u, Dm, real_J=True)
    # komplexe Nullerzeuger u = (s^2+t^2) i + (s^2-t^2) j + 2 s t k, hier (s,t) = (1, 2), (1, i)
    for (s_, t_) in ((1, 2), (1, I_), (1, 0), (0, 1)):
        u = (s_**2 + t_**2) * iv + (s_**2 - t_**2) * jv + 2 * s_ * t_ * kv
        k3_complex(A1, f"{nm}, komplexer Null-Erzeuger (s,t) = ({s_},{t_})", u, Dm, real_J=False)
    for lab, u in (("u = n+ (Einbahn)", npl), ("u = n- (Einbahn)", nmi)):
        k3_complex(A1, f"{nm}, {lab}", u, Dm, real_J=False)
    # K2-artig fuer DW: ruhender reeller Strahl?
    for lab, u in (("n+", npl), ("n-", nmi)):
        M = A1.L(u) * A1.iota * Dm
        print(f"  Kern von L_{lab} D im reellen Strahl-Raum (x0,x8) in R^2: dim {len([v for v in M.nullspace() if all(sp.im(z)==0 for z in v)])} (komplexer Kern: {len(M.nullspace())})")
    # Phi_u mit D: P auf reellen Kern
    for lab, u in (("n+", npl), ("n-", nmi)):
        Mx = A1.L(u) * A1.iota * Dm
        Mr = sp.Matrix.vstack(sp.re(Mx), sp.im(Mx))
        print(f"  reeller Kern von x -> L_{lab} D x (x in R^2): dim {2 - Mr.rank()}")

# ============================================================ Kontrolle
print("\n" + "=" * 100 + "\nKontrolle\n" + "=" * 100)
kk = sp.Symbol('kk', integer=True, positive=True)
print(f"  Sum_(k>=1) 2*3^-k = {sp.summation(2 * R2(1, 3)**kk, (kk, 1, sp.oo))}")
mp.mp.dps = 30
half_ln3 = mp.log(3) / 2
print(f"  (1/2) ln 3 = {mp.nstr(half_ln3, 15)}; im Fenster [0.549074, 0.549784]: {0.549074 <= float(half_ln3) <= 0.549784}")


def zaehl(Nn=2, K=400):
    fk = [mp.sqrt(mp.mpf(k) * (k + 2) / 3) for k in range(1, K + 1)]
    Sx = lambda x: mp.fsum(Nn * mp.e ** (fk[k] * mp.log(x)) for k in range(K)) - 1
    lo, hi = mp.mpf('1e-6'), mp.mpf('0.999999')
    for _ in range(120):
        mid = (lo + hi) / 2
        if Sx(mid) > 0: hi = mid
        else: lo = mid
    x = (lo + hi) / 2
    gam = -mp.log(x, 2)
    q = (gam - 1) / (gam + 1)
    return x, gam, mp.sqrt(q)


xs_, gam_, beta_ = zaehl()
print(f"  Register-Zaehlregel (N=2, Casimir-Flaeche^2 = k(k+2)/3, Summe = 1): x = {mp.nstr(xs_, 15)}, beta = {mp.nstr(beta_, 12)}; |beta - 0.5494056| = {float(abs(beta_ - mp.mpf('0.5494056'))):.2e}; im Fenster: {0.549074 <= float(beta_) <= 0.549784}")
print(f"\nLaufzeit {time.time() - T0:.1f} s\nEnde k719.")
