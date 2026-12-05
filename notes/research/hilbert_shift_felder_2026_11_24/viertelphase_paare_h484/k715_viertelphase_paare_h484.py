"""k715 (Test H484): Viertelphase V = diag(1, i) fuehrt P-Paar in Kern-Paar? Vorab: Vorab_H484.md.
Aufruf aus diesem Ordner: python3 k715_viertelphase_paare_h484.py > k715_out.txt
Kein Urteil, nur Zahlen/Reste. Wiederverwendet (relativ zum Skript): Hilfsfunktionen aus k712, sk_space aus k713."""
import os, time, itertools
import numpy as np
import mpmath as mp
import sympy as sp

HIER = os.path.dirname(os.path.abspath(__file__))
_k712 = open(os.path.join(HIER, "..", "seitentausch_frametausch_h481", "k712_seitentausch_frametausch_h481.py")).read()
exec(_k712.split("def run(")[0], globals())
_k713 = open(os.path.join(HIER, "..", "multiplett_enden_h482", "k713_multiplett_enden_h482.py")).read()
exec("def sk_space" + _k713.split("def sk_space", 1)[1].split("K3 = {}", 1)[0], globals())
T0 = time.time()
np.set_printoptions(precision=6, suppress=True, linewidth=160)
FENSTER = (0.549074, 0.549784)
x0, xe, t, tt = sp.symbols('x0 xe t tt')
II = sp.I
I2 = sp.Matrix([[0, -1], [1, 0]]); J2 = sp.Matrix([[1, 0], [0, -1]]); K2m = sp.Matrix([[0, 1], [1, 0]])
V = sp.diag(1, II); Vi = V.inv(); JB2 = sp.Matrix([[0, 1], [1, 0]]); KA = sp.diag(1, -1)


def sh(M):
    return sp.simplify(sp.expand(M)).tolist() if isinstance(M, sp.MatrixBase) else M


def mob(M):
    """Wirkung auf t = xe/x0 (Spaltenvektor (x0, xe)): t' = (c + d t)/(a + b t)."""
    a, b, c, d = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
    return sp.simplify((c + d * t) / (a + b * t))


def canon(M):
    """Matrix modulo Skalar: durch ersten nichtverschwindenden Eintrag teilen."""
    flat = list(M)
    for e in flat:
        if sp.simplify(e) != 0:
            return tuple(sp.simplify(sp.expand(x / e)) for x in flat)


def ratio_to(M, N):
    """c mit M = c N (oder None)."""
    c = None
    for a, b in zip(list(M), list(N)):
        a = sp.simplify(a); b = sp.simplify(b)
        if b == 0:
            if a != 0:
                return None
            continue
        r = sp.simplify(a / b)
        if c is None:
            c = r
        elif sp.simplify(c - r) != 0:
            return None
    return c


print("=" * 100); print("H484 (k715)  Viertelphase V = diag(1, i): P-Paar -> Kern-Paar?"); print("=" * 100)

# ============================================================ K1
print("\n" + "=" * 100 + "\nK1: Algebra (sympy exakt)\n" + "=" * 100)
print("  V = diag(1, i); J_B = [[0,1],[1,0]]; kappa = diag(1,-1); (x0, xe)^T, t = xe/x0")
M1 = sp.simplify(V * JB2 * Vi); M2 = sp.simplify(V * KA * Vi); M3 = sp.simplify(V * V)
kJ = sp.simplify(KA * JB2)
print("  V J_B V^-1 =", M1.tolist(), " ; kappa J_B =", kJ.tolist(), " ; V J_B V^-1 = c * kappa J_B mit c =", ratio_to(M1, kJ))
print("     projektiv: J_B: t -> ", mob(JB2), "; V: t -> ", mob(V), "; V J_B V^-1: t -> ", mob(M1), "; kappa J_B: t -> ", mob(kJ))
print("  V J_B V^-1 = c * (Wand-Erzeuger i = [[0,-1],[1,0]]): c =", ratio_to(M1, I2))
print("  V kappa V^-1 =", M2.tolist(), " ; = kappa:", sp.simplify(M2 - KA) == sp.zeros(2, 2), " ; Rest V kappa V^-1 - kappa =", (M2 - KA).tolist())
print("  V^2 =", M3.tolist(), " ; = kappa:", sp.simplify(M3 - KA) == sp.zeros(2, 2), " ; V^4 =", sp.simplify(V**4).tolist(), "; V^-1 =", Vi.tolist())
# Gruppe projektiv
def closure(gens, proj):
    key = (lambda M: canon(M)) if proj else (lambda M: tuple(sp.simplify(sp.expand(x)) for x in M))
    elems = {key(sp.eye(2)): sp.eye(2)}
    frontier = [sp.eye(2)]
    while frontier:
        new = []
        for A in frontier:
            for g in gens:
                B = (g * A).applyfunc(lambda z: sp.expand(z))
                kk = key(B)
                if kk not in elems:
                    elems[kk] = B; new.append(B)
        frontier = new
        if len(elems) > 200:
            break
    return elems
Gp = closure([V, JB2], True)
Ga = closure([V, JB2], False)
print(f"  Gruppe erzeugt von V, J_B: projektiv (mod Skalar) {len(Gp)} Elemente; als Matrizen {len(Ga)} Elemente")
print("  Elemente als Moebius-Abbildungen t -> ...  (Ordnung projektiv):")
def porder(M):
    P = sp.eye(2)
    for n in range(1, 13):
        P = sp.simplify(P * M)
        if canon(P) == canon(sp.eye(2)):
            return n
    return None
cnt = {}
for kk, M in sorted(Gp.items(), key=lambda kv: str(mob(kv[1]))):
    o = porder(M); cnt[o] = cnt.get(o, 0) + 1
    print(f"     {str(mob(M)):12s} Ordnung {o}")
print("  Ordnungsverteilung (Ordnung: Anzahl):", cnt, " (D4: 1x1, 5x2, 2x4)")
Vp = canon(V); JBp = canon(JB2)
def pe(M, N):
    return canon(sp.simplify(M)) == canon(sp.simplify(N))
print("  Dieder-Relationen projektiv: V^4 = 1:", pe(V**4, sp.eye(2)), "; J_B^2 = 1:", pe(JB2**2, sp.eye(2)), "; (J_B V)^2 = 1:", pe((JB2 * V)**2, sp.eye(2)),
      "; J_B V J_B^-1 = V^-1:", pe(JB2 * V * JB2.inv(), Vi))
print("     als Matrizen: J_B V J_B^-1 =", sp.simplify(JB2 * V * JB2.inv()).tolist(), "= c V^-1 mit c =", ratio_to(JB2 * V * JB2.inv(), Vi))
print("  Z(Gruppe) projektiv: V^2 (= kappa, t -> -t) kommutiert mit J_B projektiv:", pe(V**2 * JB2, JB2 * V**2))

print("\n  Bild von (x0 + s xe)^k, s = +-1, unter drei Konventionen (k = 1..8):")
print("   (A) Sym^k(V): V wirkt auf die Basisvektoren x0 -> x0, xe -> i xe (Substitution xe -> i xe)")
print("   (B) f(V^-1 x): xe -> -i xe     (C) f(V x): xe -> i xe (gleich (A) fuer diagonales V)")
def which_power(poly, k):
    for s_ in (1, -1, II, -II):
        if sp.expand(poly - (x0 + s_ * xe) ** k) == 0:
            return f"(x0 {'+' if s_ in (1, II) else '-'} {'i ' if s_ in (II, -II) else ''}xe)^{k}"
    for s_ in (1, -1, II, -II):
        for c_ in (1, -1, II, -II):
            if sp.expand(poly - c_ * (x0 + s_ * xe) ** k) == 0:
                return f"{c_} * (x0 + ({s_}) xe)^{k}"
    return "?"
allA = allB = True
for sg in (1, -1):
    outA, outB = [], []
    for k in range(1, 9):
        base = (x0 + sg * xe) ** k
        A_ = sp.expand(base.subs(xe, II * xe)); B_ = sp.expand(base.subs(xe, -II * xe))
        outA.append(which_power(A_, k)); outB.append(which_power(B_, k))
    print(f"   s = {sg:+d}: (A) Sym^k(V) / (C) f(Vx): {outA}")
    print(f"          (B) f(V^-1 x): {outB}")
print("  Operatoren: f generisch Grad 4 (Koeffizienten c_ij); g = f(x0, i xe) (= f o V) bzw. f o V^-1:")
cs = sp.symbols('c0:15')
mon = [x0 ** (4 - i) * xe ** i for i in range(5)] + [x0 ** (3 - i) * xe ** i for i in range(4)] + [x0 ** (2 - i) * xe ** i for i in range(3)]
f = sum(c * m for c, m in zip(cs, mon))
for lab, sub in (("f o V   (xe -> i xe)", II), ("f o V^-1 (xe -> -i xe)", -II)):
    g = f.subs(xe, sub * xe)
    W = lambda h: sp.diff(h, x0, 2) - sp.diff(h, xe, 2)
    H_ = lambda h: sp.diff(h, x0, 2) + sp.diff(h, xe, 2)
    r1 = sp.expand(H_(g) - W(f).subs(xe, sub * xe)); r2 = sp.expand(W(g) - H_(f).subs(xe, sub * xe))
    print(f"   {lab}: (d0^2+de^2)(g) - [(d0^2-de^2) f] o A = {r1};  (d0^2-de^2)(g) - [(d0^2+de^2) f] o A = {r2}   (g = f o A, A = V bzw. V^-1)")
print("  Wand-Erzeuger i = [[0,-1],[1,0]], j = diag(1,-1), k = [[0,1],[1,0]]; Konjugation X -> V X V^-1:")
for nm, X in (("i", I2), ("j", J2), ("k", K2m)):
    Y = sp.simplify(V * X * Vi)
    cands = {"i": I2, "j": J2, "k": K2m}
    exp_ = {nm2: ratio_to(Y, Z) for nm2, Z in cands.items()}
    exp_ = {a: b for a, b in exp_.items() if b is not None}
    print(f"     V {nm} V^-1 = {Y.tolist()} = {exp_}")
a_, b_, c_ = sp.symbols('a b c')
u = a_ * I2 + b_ * J2 + c_ * K2m
u2 = sp.expand(u * u); Vu = sp.simplify(V * u * Vi); Vu2 = sp.expand(Vu * Vu)
print("   u = a i + b j + c k: u^2 =", u2.tolist(), "  (= (b^2 + c^2 - a^2) * 1)")
print("   V u V^-1 =", Vu.tolist(), " ; (V u V^-1)^2 =", Vu2.tolist(), " ; Rest (VuV^-1)^2 - u^2 =", sp.simplify(Vu2 - u2).tolist())
print("   Koeffizienten von V u V^-1 in (i, j, k): i-Koeff.", sp.simplify((Vu[1, 0] - Vu[0, 1]) / 2), ", j-Koeff.", sp.simplify((Vu[0, 0] - Vu[1, 1]) / 2), ", k-Koeff.", sp.simplify((Vu[0, 1] + Vu[1, 0]) / 2),
      " (V: a <-> c mit Faktor i, b fest)")
print("   V u V (statt V^-1) =", sp.simplify(V * u * V).tolist(), " (Gegenprobe, nicht Konjugation)")

# ============================================================ K2
print("\n" + "=" * 100 + "\nK2: V_C und V_kappa im Turm (numerisch, komplex)\n" + "=" * 100)


def comp_c(A, n, Ms, idx):
    """f -> f(A x), A komplex."""
    N = len(Ms); P = np.zeros((N, N), dtype=complex)
    lin = []
    for i in range(n):
        lin.append({tuple(1 if q == j else 0 for q in range(n)): A[i, j] for j in range(n) if A[i, j] != 0})
    one = {tuple([0] * n): 1.0 + 0j}
    for j, m in enumerate(Ms):
        p = one
        for i in range(n):
            for _ in range(m[i]):
                p = pmul(p, lin[i])
        for mon_, c in p.items():
            if c != 0:
                P[idx[mon_], j] += c
    return P


def mx(M):
    return float(np.abs(M).max()) if M.size else 0.0


def cmaxrank(M, tol=1e-8):
    return int((np.linalg.svd(M, compute_uv=False) > tol).sum()) if M.size else 0


SK = {}
for n_, ks in ((4, range(1, 6)), (8, range(1, 4))):
    for k in ks:
        SK[(n_, k)] = sk_space(n_, k)

def vmat(n_, kind):
    d = np.ones(n_, dtype=complex)
    if kind == "C":
        d[n_ // 2:] = 1j
    else:
        d[1:] = 1j
    return np.diag(d)

for kind, lab in (("C", "V_C = 1/2(1+C) + i 1/2(1-C)  [Funktion von C: Hälften]"), ("K", "V_kappa = 1/2(1+kappa) + i 1/2(1-kappa)  [kappa = volle Konjugation diag(1,-1,...,-1)]")):
    print("\n" + "-" * 100 + f"\n{lab}\n" + "-" * 100)
    print("  (a) Leiter S_k unter f -> f o V^-1 und f -> f o V:")
    for n_, ks in ((4, range(1, 6)), (8, range(1, 4))):
        Vn = vmat(n_, kind); Vin = np.linalg.inv(Vn)
        h = n_ // 2
        wv = np.array([1.0] * h + [-1.0] * h)
        for k in ks:
            d = SK[(n_, k)]; Ms = d["Ms"]; idx = d["idx"]; Ck = d["Ck"].astype(complex); N = d["N"]
            Ms2 = monos(n_, k - 2) if k >= 2 else []; idx2 = {m: i for i, m in enumerate(Ms2)}
            Lap = np.zeros((len(Ms2), N)); Wv = np.zeros((len(Ms2), N))
            for j_, m in enumerate(Ms):
                for a in range(n_):
                    if m[a] >= 2:
                        mm = list(m); mm[a] -= 2
                        Lap[idx2[tuple(mm)], j_] += m[a] * (m[a] - 1); Wv[idx2[tuple(mm)], j_] += wv[a] * m[a] * (m[a] - 1)
            dimS = Ck.shape[1]
            line = f"   n={n_}, k={k} (dim S_k = {dimS}, Lap S_k = {mx(Lap @ Ck):.1e}):"
            for nm, A in (("V^-1", Vin), ("V", Vn)):
                Cm = comp_c(A, n_, Ms, idx)
                Q = np.linalg.pinv(Ck) @ Cm @ Ck
                res = mx(Cm @ Ck - Ck @ Q)
                inter = 2 * dimS - cmaxrank(np.hstack([Ck, Cm @ Ck]))
                wres = mx(Wv @ Cm @ Ck) if k >= 2 else 0.0
                lres = mx(Lap @ Cm @ Ck) if k >= 2 else 0.0
                inH = dimS - cmaxrank(Lap @ Cm @ Ck) if k >= 2 else dimS
                line += f"\n      f o {nm}: Rest(Bild in S_k) = {res:.1e}; dim(S_k ∩ Bild) = {inter}; Rest Wellen-Op. (Σ_erste d² − Σ_zweite d²) Bild = {wres:.1e}; Rest Laplace Bild = {lres:.1e}; dim(Bild ∩ harmonisch) = {inH}"
            print(line)
    print("  (b) V G V^-1 gegen G (G = -1/2 L(e) - R(e); Bloecke: Kern = {0, n/2}, Richtungen = Rest):")
    for n_ in (4, 8):
        L, R_ = LRe(n_); G = -0.5 * L - R_
        Vn = vmat(n_, kind); Vin = np.linalg.inv(Vn)
        Gv = Vn @ G @ Vin
        ki = [0, n_ // 2]; di = [q for q in range(n_) if q not in ki]
        def blk(M, r, c_):
            return M[np.ix_(r, c_)]
        parts = {"Kern": (ki, ki), "Richtungen": (di, di), "gemischt Kern-Richt.": (ki, di), "gemischt Richt.-Kern": (di, ki)}
        print(f"   n={n_}: ||VGV^-1 - G||max = {mx(Gv - G):.3f}, ||VGV^-1 + G||max = {mx(Gv + G):.3f}; ||G||max = {mx(G):.3f}")
        for nm, (r, c_) in parts.items():
            print(f"      Block {nm:22s}: ||VGV^-1 - G|| = {mx(blk(Gv - G, r, c_)):.3f}; ||VGV^-1 + G|| = {mx(blk(Gv + G, r, c_)):.3f}; ||G|| = {mx(blk(G, r, c_)):.3f}")
        print(f"      Kernblock G = {np.round(blk(G, ki, ki), 6).tolist()}; VGV^-1 = {np.round(blk(Gv, ki, ki), 6).tolist()}")
        evG = np.linalg.eigvals(G); evV = np.linalg.eigvals(Gv); evG = evG[np.argsort(evG.imag, kind='stable')]; evV = evV[np.argsort(evV.imag, kind='stable')]
        print(f"      Eigenwerte G (gerundet): {np.round(evG, 5).tolist()}")
        print(f"      Eigenwerte VGV^-1 (gerundet): {np.round(evV, 5).tolist()}; max Abstand der sortierten Mengen = {np.abs(evG - evV).max():.1e}")
        print(f"      G reell: {mx(G.imag if np.iscomplexobj(G) else 0*G) < 1e-12}, antisymmetrisch G + G^T = {mx(G + G.T):.1e}; VGV^-1 reell (max|Im|) = {mx(Gv.imag):.3f}, "
              f"hermitesch (||M-M^H||) = {mx(Gv - Gv.conj().T):.3f}, antihermitesch (||M+M^H||) = {mx(Gv + Gv.conj().T):.3f}; komplex-symmetrisch (M-M^T) = {mx(Gv - Gv.T):.3f}")
    print("  (c) Automorphismus/Antiautomorphismus des komplexifizierten Produkts (Basispaare):")
    for n_ in (4, 8):
        gs = [-1] * int(np.log2(n_)); E = np.eye(n_, dtype=complex)
        Vn = vmat(n_, kind); mA = mB = 0.0; badA = badB = 0
        for p in range(n_):
            for q in range(n_):
                xy = mul(E[p], E[q], gs)
                a1 = Vn @ xy; vx = Vn @ E[p]; vy = Vn @ E[q]
                ra = mx(a1 - mul(vx, vy, gs)); rb = mx(a1 - mul(vy, vx, gs))
                mA = max(mA, ra); mB = max(mB, rb)
                badA += ra > 1e-9; badB += rb > 1e-9
        # Vertraeglichkeit mit Konjugation
        cj = np.array([mul(E[0], E[0], gs)])  # dummy
        Cc = -np.eye(n_, dtype=complex); Cc[0, 0] = 1
        print(f"   n={n_}: max Rest V(xy) - V(x)V(y) = {mA:.3f} ({badA} von {n_*n_} Paaren); max Rest V(xy) - V(y)V(x) = {mB:.3f} ({badB} von {n_*n_} Paaren); [V, Cayley-Dickson-Konjugation] = {mx(Vn @ Cc - Cc @ Vn):.1e}")
    print("  (d) Kommutatoren [V, X] (max-Norm) und V X V^-1 gegen Phase * Y:")
    for n_ in (4, 8):
        L, R_ = LRe(n_)
        C = np.diag([1.0] * (n_ // 2) + [-1.0] * (n_ // 2)); JB = L @ C; kap = np.diag([1.0] + [-1.0] * (n_ - 1))
        Vn = vmat(n_, kind); Vin = np.linalg.inv(Vn)
        Xs = {"J_B": JB, "kappa": kap.astype(complex), "L(e)": L, "R(e)": R_, "C": C.astype(complex), "G": -0.5 * L - R_}
        row = []
        for nm, X in Xs.items():
            row.append(f"[V,{nm}] = {mx(Vn @ X - X @ Vn):.3f}")
        print(f"   n={n_}: " + "; ".join(row))
        Y = Vn @ JB @ Vin
        for lab2, Z in (("kappa J_B", kap @ JB), ("C J_B", C @ JB), ("J_B", JB), ("J_B^-1 kappa", np.linalg.inv(JB) @ kap)):
            best = min(((mx(Y - ph * Z), ph) for ph in (1, -1, 1j, -1j)), key=lambda z: z[0])
            print(f"       V J_B V^-1 gegen Phase*{lab2}: kleinster Rest {best[0]:.1e} bei Phase {best[1]}")
        for nm in ("L(e)", "R(e)"):
            X = Xs[nm]; Y2 = Vn @ X @ Vin
            best = min(((mx(Y2 - ph * X), ph) for ph in (1, -1, 1j, -1j)), key=lambda z: z[0])
            print(f"       V {nm} V^-1 gegen Phase*{nm}: kleinster Rest {best[0]:.3f} bei Phase {best[1]}")
print("\n  Unterschied V_C / V_kappa: Diagonaleintraege")
for n_ in (4, 8):
    dC = np.diag(vmat(n_, "C")); dK = np.diag(vmat(n_, "K"))
    diff = [q for q in range(n_) if abs(dC[q] - dK[q]) > 1e-12]
    print(f"   n={n_}: V_C = {np.round(dC, 3).tolist()}; V_kappa = {np.round(dK, 3).tolist()}; verschieden an Indizes {diff} (Kern {{0,{n_//2}}} gleich: {all(q not in diff for q in (0, n_//2))})")

# ============================================================ K3
print("\n" + "=" * 100 + "\nK3(a): Koide als Funktion des Kern-Winkels (Formel: H471 Ergebnis (a)2 und H379 A1)\n" + "=" * 100)
print("  Formel aus Ergebnis_H471.md (a) Punkt 2 (k701 selbst enthaelt keinen Code dafuer, nur Teil-C-Varianten): K = 2/3 - N/(3 a^2), N = a^2 - b^2 (Minkowski-Norm der Ebene (1,J)),")
print("  a = Spur-Komponente (x0), b = spurfreie Komponente (xe), t = b/a = tan(theta). Gleichwertig H379 A1: K = 1/(N_Kopien cos^2 theta) mit N_Kopien = 3.")
a_, b_ = sp.symbols('a b')
Kf = sp.Rational(2, 3) - (a_**2 - b_**2) / (3 * a_**2)
Kt = sp.simplify(Kf.subs(b_, t * a_))
print("  K(t) =", Kt, " = (1 + t^2)/3 ; K(theta) =", sp.simplify(Kt.subs(t, sp.tan(sp.Symbol('theta')))), "; 1/(3 cos^2 theta) - K =",
      sp.simplify(sp.simplify(1 / (3 * sp.cos(sp.Symbol('theta'))**2)) - Kt.subs(t, sp.tan(sp.Symbol('theta')))))
print("  Loesungen K = 2/3 in t (komplex):", sp.solve(sp.Eq(Kt, sp.Rational(2, 3)), t), "; K = 2/3 in theta (0..2pi):", sorted(set(sp.solve(sp.Eq(1 / (3 * sp.cos(sp.Symbol('theta'))**2), sp.Rational(2, 3)), sp.Symbol('theta'))), key=lambda z: float(z)) if False else "theta = +-45°, +-135° (cos^2 = 1/2)")
for tv in (1, -1, II, -II, 0, sp.Rational(1, 2)):
    Qm = sp.simplify(1 - tv**2); Qe = sp.simplify(1 + tv**2)
    print(f"   t = {tv}: K = {sp.simplify(Kt.subs(t, tv))}; Q_M/x0^2 = (1 - t^2) = {Qm}; Q_E/x0^2 = (1 + t^2) = {Qe}   [Q_M = x0^2 - xe^2, Q_E = x0^2 + xe^2]")
print("  Q_M, Q_E exakt am Punkt (x0, xe) = (1, t): t=1: (0, 2); t=-1: (0, 2); t=i: (2, 0); t=-i: (2, 0)")
print("  Anmerkung: K(t=+-i) = 0 mit Spur a = x0 (nicht normiert auf Q_E); bei t = +-i ist a^2 - b^2 = 2 a^2, also N/(3a^2) = 2/3.")
print("  V: t -> i t; K(V t) = (1 - t^2)/3 = 2/3 - (1+t^2)/3 +... : K(i t) =", sp.simplify(Kt.subs(t, II * t)), "; K(t) + K(i t) =", sp.simplify(Kt + Kt.subs(t, II * t)),
      "; Q_M(V x) = x0^2 + xe^2 = Q_E(x):", sp.simplify((x0**2 - (II * xe)**2) - (x0**2 + xe**2)) == 0, "; Q_E(V x) = Q_M(x):", sp.simplify((x0**2 + (II * xe)**2) - (x0**2 - xe**2)) == 0)

print("\n" + "=" * 100 + "\nK3(b): Schub rho_k(k), Drehung rho_k(i) auf Sym^k; Casimir; Zaehlsumme\n" + "=" * 100)
def rho(k, uu):
    """f -> -sum_a d_a f (u x)_a auf Sym^k, Monombasis x0^(k-i) xe^i (wie k714)."""
    ux = uu * sp.Matrix([x0, xe])
    M = sp.zeros(k + 1, k + 1)
    for i in range(k + 1):
        m = x0 ** (k - i) * xe ** i
        r = sp.expand(-(sp.diff(m, x0) * ux[0] + sp.diff(m, xe) * ux[1]))
        for (e0, e1), co in sp.Poly(r, x0, xe).terms():
            M[e1, i] += co
    return M
def coeffs(p, k):
    P = sp.Poly(sp.expand(p), x0, xe)
    return sp.Matrix([P.coeff_monomial(x0 ** (k - i) * xe ** i) for i in range(k + 1)])
def poly(vec, k):
    return sum(vec[i] * x0 ** (k - i) * xe ** i for i in range(k + 1))
casvals = {}
for k in range(1, 9):
    Rk, Ri, Rj = rho(k, K2m), rho(k, I2), rho(k, J2)
    # Lie-Homomorphie (Probe)
    hom = sp.simplify((Rj * Rk - Rk * Rj) - rho(k, J2 * K2m - K2m * J2))
    ek = sorted(Rk.eigenvals().items(), key=lambda kv: float(sp.re(kv[0])))
    ei = sorted(Ri.eigenvals().items(), key=lambda kv: float(sp.im(kv[0])))
    row = f"  k={k}: Schub: Eigenwerte {[str(e) for e, m in ek]}; Drehung: Eigenwerte {[str(e) for e, m in ei]}; "
    res = []
    for sg in (1, -1):
        f_ = (x0 + sg * xe) ** k
        r_ = sp.expand(poly(Rk * coeffs(f_, k), k))
        lam = sp.simplify(sp.Poly(r_, x0, xe).coeff_monomial(x0 ** k) / sp.Poly(f_, x0, xe).coeff_monomial(x0 ** k))
        res.append(f"rho(k)(x0{'+' if sg > 0 else '-'}xe)^k = {lam}*(.) [Rest {sp.expand(r_ - lam * f_)}]")
    for sg in (1, -1):
        f_ = (x0 + sg * II * xe) ** k
        r_ = sp.expand(poly(Ri * coeffs(f_, k), k))
        lam = sp.simplify(sp.Poly(r_, x0, xe).coeff_monomial(x0 ** k) / sp.Poly(f_, x0, xe).coeff_monomial(x0 ** k))
        res.append(f"rho(i)(x0{'+' if sg > 0 else '-'}i xe)^k = {lam}*(.) [Rest {sp.expand(r_ - lam * f_)}]")
    print(row)
    print("      " + "; ".join(res))
    # Casimir mit u^2 = b^2 + c^2 - a^2: C = rho(j)^2 + rho(k)^2 - rho(i)^2
    Cas = sp.simplify(Rj * Rj + Rk * Rk - Ri * Ri)
    c0 = Cas[0, 0]
    iscal = sp.simplify(Cas - c0 * sp.eye(k + 1)) == sp.zeros(k + 1, k + 1)
    casvals[k] = c0
    # alle drei Paare der Erzeuger geben dieselbe Zahl (Kontrolle: Casimir in anderer Zusammensetzung gleich)
    Rip, Rkp = II * Rk, II * Ri   # rho(V i V^-1) = i rho(k), rho(V k V^-1) = i rho(i)
    Cas2 = sp.simplify(Rj * Rj + Rkp * Rkp - Rip * Rip)
    print(f"      Casimir in V-konjugierten Erzeugern (i' = i k, k' = i i, j' = j): {sp.simplify(Cas2[0, 0])} * 1, gleich: {sp.simplify(Cas2 - Cas) == sp.zeros(k + 1, k + 1)}")
    print(f"      Casimir (rho(j)^2 + rho(k)^2 - rho(i)^2) = {c0} * 1 (Skalar: {iscal}); k(k+2) = {k*(k+2)}; Homomorphie-Rest [rho j, rho k] - rho([j,k]) = {hom.tolist() if hom != sp.zeros(k+1, k+1) else 0}")
print("  Anmerkung: Eigenwerte (x0+xe)^k bzw. (x0-xe)^k unter dem Schub sind -k bzw. +k (Extremwerte der Leiter -k, -k+2, ..., k);")
print("             (x0 -+ i xe)^k unter der Drehung: Eigenwerte -+ i k bzw. entsprechend (siehe Zeilen oben).")

KMAX = 400
def zaehl_mp(Nlist, flist, dps=25):
    mp.mp.dps = dps
    def Sx(x):
        lx = mp.log(x)
        return mp.fsum(Nlist[k] * mp.e ** (flist[k] * lx) for k in range(len(Nlist)) if Nlist[k] != 0) - 1
    lo, hi = mp.mpf('1e-6'), mp.mpf('0.999999')
    if Sx(hi) < 0:
        return None
    for _ in range(100):
        mid = (lo + hi) / 2
        if Sx(mid) > 0: hi = mid
        else: lo = mid
    x = (lo + hi) / 2
    gam = -mp.log(x, 2)
    q = (gam - 1) / (gam + 1)
    return x, gam, (mp.sqrt(q) if q >= 0 else mp.mpf('nan'))

def fmt(res):
    if res is None:
        return "keine Loesung"
    x, g, b = res
    return f"x = {float(x):.10f}, gamma_L = {float(g):.7f}, beta = {float(b):.7f}, im Fenster {FENSTER}: {'ja' if FENSTER[0] <= float(b) <= FENSTER[1] else 'nein'}"

# Casimir-Fläche f_k = sqrt(Casimir_k / 3); Casimir_k aus Matrix (k<=8), sonst k(k+2)
fl_mat = [mp.sqrt(mp.mpf(int(casvals[k])) / 3) if k in casvals else mp.sqrt(mp.mpf(k * (k + 2)) / 3) for k in range(1, KMAX + 1)]
fl_f = [mp.sqrt(mp.mpf(k * (k + 2)) / 3) for k in range(1, KMAX + 1)]
print("\n  Rang der Zustandsmengen je k (lin. unabhaengig in Sym^k, exakt k<=12; k>12 als min(Anzahl, k+1) gesetzt, verschiedene Linien):")
sets = {"P-Paar {(x0+xe)^k, (x0-xe)^k}": [1, -1], "Kern-Paar {(x0+i xe)^k, (x0-i xe)^k}": [II, -II], "beide Paare (4 Linien)": [1, -1, II, -II]}
Nl = {}
for lab, ss in sets.items():
    row = []
    for k in range(1, 13):
        M = sp.Matrix([list(coeffs((x0 + s_ * xe) ** k, k)) for s_ in ss]); row.append(M.rank())
    full = row + [min(len(ss), k + 1) for k in range(13, KMAX + 1)]
    Nl[lab] = full
    print(f"   {lab}: Rang k=1..12 = {row}")
    print(f"        Zaehlsumme N(k) mit Casimir-Flaeche f_k = sqrt(Cas_k/3) (Cas_k aus Matrix k<=8): {fmt(zaehl_mp(full, fl_mat))}")
    print(f"        dieselbe mit f_k = sqrt(k(k+2)/3): {fmt(zaehl_mp(full, fl_f))}")
print("  Anmerkung: die Zaehlsumme sieht nur N(k) und die Casimir-Flaeche; die Zustaende selbst gehen nicht ein.")

# ============================================================ K5
print("\n" + "=" * 100 + "\nK5: Kontrolle\n" + "=" * 100)
b2 = zaehl_mp([2] * KMAX, fl_f)[2]
print(f"  N = 2 (alle k): beta = {float(b2):.7f}; |beta - 0.5494056| = {abs(float(b2) - 0.5494056):.2e}; < 1e-6: {abs(float(b2) - 0.5494056) < 1e-6}")
print("  K(45°) = K(t=1) =", sp.simplify(Kt.subs(t, 1)), "; = 2/3 exakt:", sp.simplify(Kt.subs(t, 1) - sp.Rational(2, 3)) == 0, "; K(t=-1) =", Kt.subs(t, -1), "; 1/(3 cos^2(pi/4)) =", sp.simplify(1 / (3 * sp.cos(sp.pi / 4)**2)))
print(f"\nLaufzeit {time.time() - T0:.1f} s\nEnde k715.")
