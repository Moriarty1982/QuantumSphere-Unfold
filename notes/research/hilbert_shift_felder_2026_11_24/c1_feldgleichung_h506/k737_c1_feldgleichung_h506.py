"""k737 (Test H506): Gibt die Feldgleichung die Kopplung der Kopien als Produkt zweier Generationsfelder her (Lesart C1)?
Rechenteil K0-K4 gemaess Vorab_H506.md, OHNE Urteil.
Aufruf aus diesem Ordner: python3 k737_c1_feldgleichung_h506.py > k737_out.txt 2> k737_err.txt
Bausteine (relative Pfade, per exec bis zu einer Marke, Ausgabe unterdrueckt): k481 (Sedenionen), k510 (mul, u, Lagen (N),(G+),(G-)),
  k732 (LBAS, Lval, Dd, T, abc, HS, nrm, VB, Dm). U_k, Lagen, delta wie k736. G wie k554/k542: G = -L(e8)/2 - R(e8).
Kompression M[Op]_ab = <U_a, Op U_b> (reelles Skalarprodukt R^16), Generationsbasis = Kopienbasis = Original-Basis von k732 (Index k <-> Kopie k).
Uebertragung: reell antisymmetrisch A -> iA (S8), symmetrisch bleibt. H = Msym + i Manti (hermitesch).
Zerlegung des u-linearen Teils H(u) = sum_c <u,u_c> M[Op(U_c)]:  H(u) ~ sum_Z L_Z(J_Z u) (Z = S,T,C) + Zirkulanten (Koeffizienten linear in u).
  allgemeines J_Z (2x2 reell, 4 Parameter) = Projektion auf die Linie; orthogonales J_Z (Drehung oder Spiegelung, mal Skala) = je 2 Parameter, alle 8 Kombinationen.
"""
import io, os, sys, math, itertools, contextlib
import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
np.set_printoptions(linewidth=200, precision=6, suppress=False)
deg = np.degrees
PHI0 = 0.0395773407
def banner(s): print("\n" + "=" * 118 + "\n" + s + "\n" + "=" * 118, flush=True)
def run_part(path, marker=None, name="part"):
    src = open(path, encoding="utf-8").read()
    if marker is not None: src = src[:src.index(marker)]
    ns = {"__file__": os.path.abspath(path), "__name__": name}
    cwd = os.getcwd(); os.chdir(os.path.dirname(os.path.abspath(path)))
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(src, path, "exec"), ns)
    finally: os.chdir(cwd)
    return ns
P = lambda *a: os.path.join(HERE, "..", *a)
N481 = run_part(P("woerterbuch_g2_h264", "k481_test_h264.py"), '\nprint("=" * 100); print("H264 (k481)', "k481_aufbau")
N510 = run_part(P("lage_generationen_h293", "k510_test_h293.py"), '\nprint("\\nT1 (nicht blind)', "k510_aufbau")
N732 = run_part(P("gsym_ausschluss_h501", "k732_gsym_ausschluss_h501.py"), "# ================================================================== K0", "k732_aufbau")
mul, u, ALL = N510["mul"], N510["u"], N510["ALL"]
LBAS, Lval, Dd, km, HS, nrm, abc, eb = (N732[k] for k in ("LBAS", "Lval", "Dd", "km", "HS", "nrm", "abc", "eb"))
Tn, T2n = km.T.astype(complex), (km.T @ km.T).astype(complex)
ONE = np.eye(3, dtype=complex); CS = Tn + T2n; UT = 1j * (Tn - T2n)
UKS = [Dd.T @ np.eye(3)[k] for k in range(3)]                     # Kopien-Richtungen u_c (2-Vektoren, ||u_c||^2 = 2/3)
print("=" * 118); print("H506 (k737)  Feldgleichung -> Kopplung der Kopien als Kompression <U_a, Op U_b> (Lesart C1)?  K0-K3 (Rechenteil, ohne Urteil)"); print("=" * 118)

# ------------------------------------------------------------------ Sedenionen-Operatoren
E16 = np.eye(16)
def Lmat(x): return np.array([mul(x, E16[k]) for k in range(16)]).T
def Rmat(x): return np.array([mul(E16[k], x) for k in range(16)]).T
def conjx(x): y = -x.copy(); y[0] = x[0]; return y
LB = [Lmat(E16[i]) for i in range(16)]; RB = [Rmat(E16[i]) for i in range(16)]
L8, R8 = LB[8], RB[8]
Gop = -0.5 * L8 - R8                                              # wie k554 (G = -L(e8)/2 - R(e8)); H288: G = -L(e8)(1/2 + J)
from scipy.linalg import expm
def Sth(t): return expm(t * Gop)
LAGEN = {"(N) e1,e2,e4": ALL["(N) e1, e2, e4"], "(G+) n2=+n0n1": ALL["(G) n2 = +n0 n1"], "(G-) n2=-n0n1": ALL["(G) n2 = -n0 n1"]}
D12 = math.pi / 12
DELTAS = {"pi/12": D12, "pi/12-phi": D12 - PHI0, "0 (Kontrolle)": 0.0}
def Ufield(delta, trip): return [u(2 * math.pi * k / 3 - delta, trip[k]) for k in range(3)]

# ------------------------------------------------------------------ Hilfsfunktionen
def vec(M): M = np.asarray(M); return np.concatenate([M.real.ravel(), M.imag.ravel()])
def vpair(Hp): return np.concatenate([vec(Hp[0]), vec(Hp[1])])
def compress(Op, U): Um = np.array(U).T; return Um.T @ Op @ Um                   # reell 3x3
def transfer(M):
    Ms, Ma = 0.5 * (M + M.T), 0.5 * (M - M.T); return Ms + 1j * Ma, np.linalg.norm(Ms), np.linalg.norm(Ma)
def Vvec(U, w): return sum(w[c] * U[c] for c in range(3))
def Hpair(opfun, U):
    """u-linearer Teil: H(e_j) = T(compress(Op(V(e_j)))), V(u) = sum_c <u,u_c> U_c."""
    out = []
    for j in range(2):
        w = [UKS[c][j] for c in range(3)]; out.append(transfer(compress(opfun(Vvec(U, w)), U))[0])
    return out
Pm = np.array([[0, -1], [1, 0]], float); Q0 = np.diag([1.0, -1.0]); Q1 = np.array([[0, 1], [1, 0]], float)
def LZpair(z, J):
    return [sum(J[k, j] * LBAS[z][k] for k in range(2)) for j in range(2)]
ZERO = np.zeros((3, 3), complex)
CIRC = [ONE / math.sqrt(3), CS / nrm(CS), UT / nrm(UT)]
def circcols():
    return [[m if j == i else ZERO for i in range(2)] for m in CIRC for j in range(2)]
def cols_general(z): return [LZpair(z, np.outer(np.eye(2)[k], np.eye(2)[j])) for k in range(2) for j in range(2)]
def cols_orth(z, refl):
    return [LZpair(z, (Q0 if refl else np.eye(2))), LZpair(z, (Q1 if refl else Pm))]
def fit(Hp, groups):
    """groups: dict name -> Liste Spaltenpaare.  Rueckgabe: Rest, Koeffizienten je Gruppe, Beitragsvektoren je Gruppe."""
    y = vpair(Hp); allc, idx = [], {}
    for g, cols in groups.items():
        idx[g] = (len(allc), len(allc) + len(cols)); allc += cols
    if not allc: return y, {}, {}
    B = np.array([vpair(c) for c in allc]).T
    c, *_ = np.linalg.lstsq(B, y, rcond=1e-12)
    parts = {g: B[:, a:b] @ c[a:b] for g, (a, b) in idx.items()}
    coef = {g: c[a:b] for g, (a, b) in idx.items()}
    return y - B @ c, coef, parts
def sh(v, n2): return float(np.dot(v, v) / n2)
def pair_analysis(label, Hp, tol=1e-12):
    n2 = float(np.dot(vpair(Hp), vpair(Hp)))
    sym = sum(np.linalg.norm(0.5 * (h + h.T)) ** 2 for h in Hp); anti = sum(np.linalg.norm(0.5 * (h - h.T)) ** 2 for h in Hp)
    print(f"  {label}: ||H||^2 = {n2:.6e}  (Anteil Re-symm. / Im-antisymm. Teil der Matrizen: {sym/n2 if n2>0 else float('nan'):.4f} / {anti/n2 if n2>0 else float('nan'):.4f})")
    if n2 < 1e-24: print("      H = 0"); return dict(n2=n2)
    res = {}
    # (a) allgemeines J + Zirkulanten
    g = {z: cols_general(z) for z in "STC"}; g["Z"] = circcols()
    r, coef, parts = fit(Hp, g); res["gen+circ"] = dict(S=sh(parts["S"], n2), T=sh(parts["T"], n2), C=sh(parts["C"], n2), Z=sh(parts["Z"], n2), rest=sh(r, n2))
    r2, _, parts2 = fit(Hp, {z: cols_general(z) for z in "STC"}); res["gen"] = dict(S=sh(parts2["S"], n2), T=sh(parts2["T"], n2), C=sh(parts2["C"], n2), rest=sh(r2, n2))
    # nur eine Linie allein
    alone = {}
    for z in "STC": rr, _, pp = fit(Hp, {z: cols_general(z)}); alone[z] = sh(pp[z], n2)
    rr, _, pp = fit(Hp, {"Z": circcols()}); alone["Z"] = sh(pp["Z"], n2)
    # (c) orthogonales J je Linie, alle 8 Kombinationen, + Zirkulanten (und ohne)
    best = {}
    for circ in (True, False):
        bb = None
        for rf in itertools.product((False, True), repeat=3):
            gg = {z: cols_orth(z, rf[i]) for i, z in enumerate("STC")}
            if circ: gg["Z"] = circcols()
            r_, co, pa = fit(Hp, gg); rs = sh(r_, n2)
            if bb is None or rs < bb[0]: bb = (rs, rf, co, pa)
        best[circ] = bb
    out = {}
    for circ, (rs, rf, co, pa) in best.items():
        d = {}
        for i, z in enumerate("STC"):
            a_, b_ = co[z]; al = math.hypot(a_, b_); th = deg(math.atan2(b_, a_))
            d[z] = (sh(pa[z], n2), "Spiegel" if rf[i] else "Drehung", th)
        d["Z"] = sh(pa["Z"], n2) if circ else 0.0; d["rest"] = rs; out[circ] = d
    res["orth+circ"], res["orth"] = out[True], out[False]
    f = lambda d: ", ".join(f"{z} {d[z]:.3e}" for z in d)
    print(f"      allg. J + Zirk.:  S {res['gen+circ']['S']:.3e}, T {res['gen+circ']['T']:.3e}, C {res['gen+circ']['C']:.3e}, Zirk {res['gen+circ']['Z']:.3e}, Rest {res['gen+circ']['rest']:.3e}")
    print(f"      allg. J ohne Zirk.: S {res['gen']['S']:.3e}, T {res['gen']['T']:.3e}, C {res['gen']['C']:.3e}, Rest {res['gen']['rest']:.3e};  je Linie allein: S {alone['S']:.3e}, T {alone['T']:.3e}, C {alone['C']:.3e}, Zirk {alone['Z']:.3e}")
    for circ, nm in ((True, "orth. J + Zirk."), (False, "orth. J ohne Zirk.")):
        d = out[circ]
        print(f"      {nm}:  " + ", ".join(f"{z} {d[z][0]:.3e} ({d[z][1]} {d[z][2]:+.2f} Grad)" for z in "STC") + (f", Zirk {d['Z']:.3e}" if circ else "") + f", Rest {d['rest']:.3e}")
    res["alone"] = alone; res["n2"] = n2
    return res

def const_analysis(label, H, shortprint=False):
    """Konstante 3x3-Matrix H (hermitesch nach Uebertragung): Klassen der Umlauf-Eigenbasis (abc) und Zirkulanten; Stromform sum_Z L_Z(w_Z) + Zirkulanten."""
    n2 = float(np.real(HS(H, H)))
    if n2 < 1e-24: print(f"  {label}: H = 0 (||H||^2 = {n2:.1e})"); return dict(n2=n2)
    cc = [HS(m, H) for m in CIRC]; circ = sum(c * m for c, m in zip(cc, CIRC)); R = H - circ
    a, b, c, rest = abc(H); aR, bR, cR, restR = abc(R)
    # Stromform: H ~ sum_Z L_Z(w_Z) (w_Z in R^2) + Zirkulanten (reelle Koeffizienten), reeller LSQ
    cols = []
    for z in "STC":
        for k in range(2): cols.append(LBAS[z][k])
    for m in CIRC: cols.append(m)
    B = np.array([vec(m) for m in cols]).T; y = vec(H); co, *_ = np.linalg.lstsq(B, y, rcond=1e-12)
    part = lambda a_, b_: B[:, a_:b_] @ co[a_:b_]
    shS, shT, shC, shZ = (sh(part(0, 2), n2), sh(part(2, 4), n2), sh(part(4, 6), n2), sh(part(6, 9), n2)); shR = sh(y - B @ co, n2)
    f_ = lambda z: f"{z.real:+.4e}{z.imag:+.4e}i"
    print(f"  {label}: ||H||^2 = {n2:.6e}; Zirkulanten (1, T+T^2, U~) Koeff. {[float(np.round(np.real(x), 10)) for x in cc]} (Anteil {sum(abs(x)**2 for x in cc)/n2:.3e}); H - Zirk.: ||.||^2 = {np.real(HS(R, R)):.3e}")
    print(f"      abc(H):  a {f_(a)}, b {f_(b)}, c {f_(c)}, Rest {rest:.2e};  abc(H - Zirk.): a {f_(aR)}, b {f_(bR)}, c {f_(cR)}, Rest {restR:.2e};  |a+b| {abs(aR+bR):.2e}, |a-b| {abs(aR-bR):.2e}, |c| {abs(cR):.2e}")
    print(f"      Stromform (je Linie eigener Vektor w_Z) + Zirk.: S {shS:.3e}, T {shT:.3e}, C {shC:.3e}, Zirk {shZ:.3e}, Rest {shR:.3e}")
    return dict(n2=n2, S=shS, T=shT, C=shC, Z=shZ, rest=shR)

# ================================================================== K0
banner("K0  Kontrolle: Transponierte, Kovarianz [G, L(e_i)], U_k (k736), Gram der Linien")
rng = np.random.default_rng(737)
wl = wr = 0.0
for _ in range(50):
    x = rng.normal(size=16); wl = max(wl, np.abs(Lmat(x).T - Lmat(conjx(x))).max()); wr = max(wr, np.abs(Rmat(x).T - Rmat(conjx(x))).max())
print(f"  L(x)^T = L(xbar): max Rest 50 Zufalls-x: {wl:.1e};  R(x)^T = R(xbar): {wr:.1e}   (Schwelle 1e-12)")
resG = max(np.abs((Gop @ LB[i] - LB[i] @ Gop) - LB[i + 8]).max() for i in range(1, 8))
resG0 = max(np.abs((Gop @ LB[i] - LB[i] @ Gop) - LB[i + 8]).max() for i in range(0, 8))
resG8 = np.abs(Gop @ L8 - L8 @ Gop).max()
print(f"  G = -L(e8)/2 - R(e8): [G, L(e_i)] = L(e_(i+8)) fuer i = 1..7: max Rest {resG:.1e}; (i = 0..7: {resG0:.1e}); [G, L(e8)] = {resG8:.1e}; G^T + G = {np.abs(Gop + Gop.T).max():.1e} (G antisymmetrisch)")
cov = 0.0
for th in (0.3, math.pi / 6, math.pi / 3):
    St = Sth(th); Sm = Sth(-th)
    for i in range(1, 8):
        pred = math.cos(th) * LB[i] + math.sin(th) * LB[i + 8]
        cov = max(cov, np.abs(St @ LB[i] @ Sm - pred).max())
print(f"  S(th) L(e_i) S(-th) = cos th L(e_i) + sin th L(e_(i+8)) (th = 0.3, pi/6, pi/3): max Rest {cov:.1e}; S(th) orthogonal: {np.abs(Sth(0.3).T @ Sth(0.3) - np.eye(16)).max():.1e}")
for ln, trip in LAGEN.items():
    row = []
    for dn, dv in DELTAS.items():
        U = Ufield(dv, trip); Gm = np.array([[x @ y for y in U] for x in U])
        Uc = np.array(U).T; Lt = max(np.abs(Lmat(Vvec(U, [1, 0, 0])).T + Lmat(Vvec(U, [1, 0, 0]))).max(), 0)
        row.append(f"delta {dn}: |Gram-1| {np.abs(Gm-np.eye(3)).max():.1e}, L(U_0) antisymm. Rest {Lt:.1e}")
    print(f"  {ln}: " + "; ".join(row))
print(f"  Gram der Linien (S,T,C) aus k732 (mapgram): " + str([[round(sum(HS(LBAS[a][k], LBAS[b][k]) for k in range(2)).real / 2, 12) for b in "STC"] for a in "STC"]) +
      f"; Zirkulanten orthogonal zu den Linien (max |HS(Zirk., L_Z(e_k))|): {max(abs(HS(m, LBAS[z][k])) for m in CIRC for z in 'STC' for k in range(2)):.1e}")
print(f"  Kopien-Richtungen u_c (ON-Koordinaten): {[np.round(x, 6).tolist() for x in UKS]}, ||u_c||^2 = {UKS[0] @ UKS[0]:.6f}, Summe u_c = {np.round(sum(UKS), 12).tolist()}")

# ================================================================== K0b exakt (sympy)
banner("K0b/K1 exakt (sympy)  Lage (N), delta symbolisch: Kompression von L(U_c), R(U_c); Antisymmetrie und Eintraege")
def sconj(x): y = [-t for t in x]; y[0] = x[0]; return y
def smul(x, y):
    n = len(x)
    if n == 1: return [x[0] * y[0]]
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    ac = smul(a, c); db = smul(sconj(d), b); da = smul(d, a); bc = smul(b, sconj(c))
    return [ac[i] - db[i] for i in range(h)] + [da[i] + bc[i] for i in range(h)]
dl = sp.symbols("delta", real=True)
tripN = LAGEN["(N) e1,e2,e4"]
def sU(k):
    th = sp.Rational(2 * k, 3) * sp.pi - dl; n = [sp.nsimplify(float(t)) for t in tripN[k][:8]]
    return [sp.cos(th) * t for t in n] + [sp.sin(th) * t for t in n]
SU = [sU(k) for k in range(3)]
ip = lambda x, y: sum(x[i] * y[i] for i in range(16))
for side in ("L", "R"):
    Mex = []
    for c in range(3):
        Mc = sp.zeros(3, 3)
        for a in range(3):
            for b in range(3):
                pr = smul(SU[c], SU[b]) if side == "L" else smul(SU[b], SU[c])
                Mc[a, b] = sp.simplify(ip(SU[a], pr))
        Mex.append(Mc)
    anti = [sp.simplify(Mc + Mc.T) == sp.zeros(3, 3) for Mc in Mex]
    print(f"  {side}(U_c): Kompression M_c = <U_a, {side}(U_c) U_b> (Lage (N), delta symbolisch): M_c + M_c^T = 0 exakt: {anti}")
    for c in range(3):
        print(f"     M_{c} = {Mex[c].tolist()}")
        print(f"       bei delta = pi/12: {sp.simplify(Mex[c].subs(dl, sp.pi / 12)).tolist()}  numerisch {np.round(np.array(Mex[c].subs(dl, sp.pi / 12).evalf(), dtype=float), 8).tolist()}")
    if side == "L": MEXL = Mex

# ================================================================== K1
banner("K1  Op = L(V(u)) und R(V(u)), V(u) = sum_c <u,u_c> U_c: u-linearer Teil; Zerlegung in L_S(J u), L_T(J u), L_C(J u) + Zirkulanten; einzeln V = U_c")
RES = {}
for ln, trip in LAGEN.items():
    for dn, dv in DELTAS.items():
        U = Ufield(dv, trip)
        print(f"\n--- Lage {ln}, delta = {dn} ({deg(dv):.6f} Grad) ---")
        for side, fn in (("L", Lmat), ("R", Rmat)):
            Hp = Hpair(fn, U)
            print(f"  {side}(V(u)): Symmetrie der Kompression: ||sym||/||anti|| je M_c: " + ", ".join(
                f"{np.linalg.norm(0.5*(compress(fn(U[c]),U)+compress(fn(U[c]),U).T)):.1e}/{np.linalg.norm(0.5*(compress(fn(U[c]),U)-compress(fn(U[c]),U).T)):.3e}" for c in range(3)))
            RES[(ln, dn, side)] = pair_analysis(f"{side}(V(u))  [u = e1, e2]", Hp)
            # Linearitaet und Zufalls-u
            worst = 0.0; relfit = []
            gcols = {z: cols_general(z) for z in "STC"}; gcols["Z"] = circcols()
            r0, coef0, parts0 = fit(Hp, gcols)
            for _ in range(5):
                uu = rng.normal(size=2); w = [UKS[c] @ uu for c in range(3)]
                Hu = transfer(compress(fn(Vvec(U, w)), U))[0]; lin = uu[0] * Hp[0] + uu[1] * Hp[1]
                worst = max(worst, np.abs(Hu - lin).max())
            print(f"      Linearitaet H(u) = u1 H(e1) + u2 H(e2): max Abweichung 5 Zufalls-u: {worst:.1e}; die Zerlegung ist u-unabhaengig (lineare Abbildung R^2 -> Matrizen), Zufalls-u liefern dieselben Anteile")
            for c in range(3):
                const_analysis(f"{side}(U_{c}) einzeln", transfer(compress(fn(U[c]), U))[0])

# ================================================================== K2
banner("K2  Op in {G, L(e8), R(e8), S(pi/6), S(pi/3)}: Kompression (konstante 3x3-Matrix), Zerlegung")
OPS = {"G": Gop, "L(e8)": L8, "R(e8)": R8, "S(pi/6)": Sth(math.pi / 6), "S(pi/3)": Sth(math.pi / 3)}
K2 = {}
for ln, trip in LAGEN.items():
    for dn, dv in DELTAS.items():
        U = Ufield(dv, trip)
        print(f"\n--- Lage {ln}, delta = {dn} ---")
        for on, Op in OPS.items():
            M = compress(Op, U); H, ns_, na_ = transfer(M)
            print(f"  {on}: ||M_sym|| = {ns_:.3e}, ||M_anti|| = {na_:.3e}; M = {np.round(M, 6).tolist()}")
            K2[(ln, dn, on)] = const_analysis(f"{on} (H = Msym + i Manti)", H)

# ================================================================== K3
banner("K3  zweite Ordnung (Bericht): L(U_c)L(U_c'), {L(V(u)), G}, L(V(u))^2")
K3 = {}
for ln, trip in LAGEN.items():
    for dn, dv in DELTAS.items():
        U = Ufield(dv, trip)
        print(f"\n--- Lage {ln}, delta = {dn} ---")
        LU = [Lmat(U[c]) for c in range(3)]
        for c in range(3):
            for c2 in range(3):
                M = compress(LU[c] @ LU[c2], U); H, ns_, na_ = transfer(M)
                print(f"  L(U_{c})L(U_{c2}): ||M_sym|| {ns_:.3e}, ||M_anti|| {na_:.3e}")
                K3[(ln, dn, "LL", c, c2)] = const_analysis(f"L(U_{c})L(U_{c2})", H)
        Hp = Hpair(lambda V: Lmat(V) @ Gop + Gop @ Lmat(V), U)
        K3[(ln, dn, "LG+")] = pair_analysis("{L(V(u)), G}  [u-linear, u = e1, e2]", Hp)
        Hp = Hpair(lambda V: Lmat(V) @ Gop - Gop @ Lmat(V), U)
        K3[(ln, dn, "LG-")] = pair_analysis("[L(V(u)), G]  [u-linear, u = e1, e2] (Kontrolle: = L(V'(u)), Kovarianz)", Hp)
        # quadratisch: Q(u) = sum_cc' <u,u_c><u,u_c'> M[L(U_c)L(U_c')]  (L(V(u))^2); singulett = |u|^2-Teil, E-Paar (u1^2-u2^2, 2 u1 u2)
        Mcc = {(c, c2): transfer(compress(LU[c] @ LU[c2], U))[0] for c in range(3) for c2 in range(3)}
        Qm = [[sum(UKS[c][j] * UKS[c2][k] * Mcc[(c, c2)] for c in range(3) for c2 in range(3)) for k in range(2)] for j in range(2)]
        Qs = [[0.5 * (Qm[j][k] + Qm[k][j]) for k in range(2)] for j in range(2)]
        sing = 0.5 * (Qs[0][0] + Qs[1][1]); Epair = [0.5 * (Qs[0][0] - Qs[1][1]), Qs[0][1]]
        # Kontrolle: Q(u) = |u|^2 sing + (u1^2-u2^2) E1 + 2 u1 u2 E2
        wq = 0.0
        for _ in range(5):
            uu = rng.normal(size=2); w = [UKS[c] @ uu for c in range(3)]
            Hu = transfer(compress(Lmat(Vvec(U, w)) @ Lmat(Vvec(U, w)), U))[0]
            pred = (uu @ uu) * sing + (uu[0] ** 2 - uu[1] ** 2) * Epair[0] + 2 * uu[0] * uu[1] * Epair[1]; wq = max(wq, np.abs(Hu - pred).max())
        print(f"  L(V(u))^2: Zerlegung u^2 = |u|^2 (Singulett) + (u1^2-u2^2, 2u1u2) (E-Paar): max Abweichung 5 Zufalls-u: {wq:.1e}")
        K3[(ln, dn, "Lsq_sing")] = const_analysis("L(V(u))^2, Singulett-Teil (Koeff. von |u|^2)", sing)
        K3[(ln, dn, "Lsq_E")] = pair_analysis("L(V(u))^2, E-Paar (Koeff. von (u1^2-u2^2, 2 u1 u2)), als Dublett behandelt", Epair)

# ================================================================== K1-Zusatz
banner("K1-Zusatz (Bericht)  Koeffizienten der Zirkulanten-Gruppe im u-linearen Teil; Aequivarianz H(R u) gegen T H(u) T^T unter dem Umlauf der Kopien")
# Drehung R mit R u_c = u_(c+1) (Dublett), T = km.T (Umlauf der Kopien in der Original-Basis)
Rrot = np.array([UKS[(c + 1) % 3] for c in range(3)]).T @ np.linalg.pinv(np.array([UKS[c] for c in range(3)]).T)
print(f"  R mit R u_c = u_(c+1): Rest {np.abs(Rrot @ np.array([UKS[c] for c in range(3)]).T - np.array([UKS[(c+1)%3] for c in range(3)]).T).max():.1e}, det R = {np.linalg.det(Rrot):+.6f}")
for ln in ("(G+) n2=+n0n1", "(G-) n2=-n0n1"):
    for dn in ("pi/12", "0 (Kontrolle)"):
        U = Ufield(DELTAS[dn], LAGEN[ln]); Hp = Hpair(Lmat, U)
        g = {z: cols_general(z) for z in "STC"}; g["Z"] = circcols()
        r, coef, parts = fit(Hp, g)
        Hf = lambda uu: uu[0] * Hp[0] + uu[1] * Hp[1]
        res = {}
        for nm, Tm in (("T", km.T.astype(float)), ("T^-1", km.T.T.astype(float))):
            for cj in (False, True):
                w = 0.0
                for e_ in (np.array([1.0, 0]), np.array([0, 1.0])):
                    A = Hf(Rrot @ e_); B = Tm @ Hf(e_) @ Tm.T
                    if cj: B = np.conj(B)
                    w = max(w, np.abs(A - B).max())
                res[nm + (" mit Konj." if cj else "")] = w
        print(f"  {ln}, delta {dn}: Zirkulanten-Koeffizienten (Basis 1/sqrt3, (T+T^2)/||.||, U~/||.||; je u1, u2): {np.round(coef['Z'], 6).tolist()}; Aequivarianz-Rest max|H(R e_j) - T H(e_j) T^T|: " + ", ".join(f"{k}: {v:.2e}" for k, v in res.items()))

# ================================================================== K4
banner("K4  Benutzte Eingaben")
print("""  Aus dem Bestand (Quelle): Sedenionen, Kopienfelder u(theta, q), U_k = u(2 pi k/3 - delta, n_k), Lagen (N), (G+), (G-), delta = pi/12 bzw. pi/12 - phi (k481, k510, k736/H505);
  D_theta = sum_i L(u_i(theta)) d_i (+ c G), G = -L(e8)/2 - R(e8), [G, L(e_i)] = L(e_(i+8)) (H327, k554; H288);
  Matrixseite S, T, C = LBAS, u_c = Dd^T e_c, Zirkulanten 1, T+T^2, U~ = i(T-T^2), Umlauf-Eigenbasis abc (k732; H500/H501).
  Neu benannt fuer den Test: (i) Kompression <U_a, Op U_b> eines Gleichungs-Operators auf span{U_0,U_1,U_2} als Kopplung (Kopienbasis = Generationsbasis, H265);
  (ii) V(u) = sum_c <u,u_c> U_c als Richtung der Stoerung (Dublett u -> Feld); (iii) A -> iA fuer antisymmetrische Teile (S8); (iv) Anpassung H(u) ~ sum_Z L_Z(J_Z u) + Zirkulanten:
  J_Z allgemein (Projektion auf die Linie) bzw. orthogonal (Drehung oder Spiegelung, mal Skala); Zirkulanten-Koeffizienten linear in u.
  Schwellen: exakt = 1e-12 (K0, T, C-Anteile), 'widerlegt' ab T-/C-Anteil > 1e-6 (Vorab); keine Schwelle geaendert; Fundstellen: k737_fundstellen.md.""")
print("Fertig.")
