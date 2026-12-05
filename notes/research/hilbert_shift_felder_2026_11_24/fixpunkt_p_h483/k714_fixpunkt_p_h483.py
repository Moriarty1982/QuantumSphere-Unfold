"""k714 (Test H483): Fixpunkt P. Vorab: Vorab_H483.md. Aufruf aus diesem Ordner:
python3 k714_fixpunkt_p_h483.py > k714_out.txt
Kein Urteil, nur Zahlen/Reste. Wiederverwendet (relativ zum Skript): Hilfsfunktionen aus k712, sk_space aus k713."""
import os, time
from math import comb
import numpy as np
import mpmath as mp
import sympy as sp

HIER = os.path.dirname(os.path.abspath(__file__))
_k712 = open(os.path.join(HIER, "..", "seitentausch_frametausch_h481", "k712_seitentausch_frametausch_h481.py")).read()
exec(_k712.split("def run(")[0], globals())
_k713 = open(os.path.join(HIER, "..", "multiplett_enden_h482", "k713_multiplett_enden_h482.py")).read()
exec("def sk_space" + _k713.split("def sk_space", 1)[1].split("K3 = {}", 1)[0], globals())
T0 = time.time()
FENSTER = (0.549074, 0.549784)
BETA = sp.Rational(5494056, 10**7)
x0, xe, t, tt = sp.symbols('x0 xe t tt')
II = sp.I
I2 = sp.Matrix([[0, -1], [1, 0]]); J2 = sp.Matrix([[1, 0], [0, -1]]); K2m = sp.Matrix([[0, 1], [1, 0]])


def rho(k, u):
    """Wirkung -sum_a d_a f (u x)_a auf Sym^k, Monombasis x0^(k-i) xe^i (wie k713)."""
    ux = u * sp.Matrix([x0, xe])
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


def lform(tv):
    """ell_t = x0 + t xe (Vorab-Konvention); tv = 'oo' -> xe."""
    return xe if tv == 'oo' else x0 + tv * xe


def prop(p, q):
    """p, q Polynome: p proportional zu q (beide != 0)?"""
    k = sp.Poly(sp.expand(p), x0, xe).total_degree()
    a, b = coeffs(p, k), coeffs(q, k)
    return all(sp.simplify(a[i] * b[j] - a[j] * b[i]) == 0 for i in range(len(a)) for j in range(i + 1, len(a)))


print("=" * 100); print("H483 (k714)  Fixpunkt P: Frame-Zustaende l_t^k, J_B, kappa"); print("=" * 100)

# ============================================================ K1
print("\n" + "=" * 100 + "\nK1: Wirkung der Erzeuger auf t = xe/x0; Vergleich mit H285\n" + "=" * 100)
V = {"i": (1 + t**2) / 2, "j": t, "k": (1 - t**2) / 2}  # H285: V_i = 1/2(1+t^2) d, V_j = t d, V_k = 1/2(1-t^2) d


def tdot(A, conv):
    """Vektorfeld-Koeffizient fuer t. conv: ('pt'|'form', sign): t = sign*xe/x0 fuer Punkt (Vektor x'=Ax) bzw. t = sign*b/a fuer Linearform a x0 + b xe (Koeffizienten mit A^T)."""
    kind, sg = conv
    B = A if kind == 'pt' else A.T
    # y = (y0, y1); tau = y1/y0 ; dtau = B10 + (B11-B00) tau - B01 tau^2 ; t = sg*tau -> dt = sg*dtau(tau = sg t)
    tau = sg * t
    return sp.expand(sg * (B[1, 0] + (B[1, 1] - B[0, 0]) * tau - B[0, 1] * tau**2))


for conv in (('pt', 1), ('pt', -1), ('form', 1), ('form', -1)):
    fac = {}
    rest = {}
    for nm, A in (("i", I2), ("j", J2), ("k", K2m)):
        d = tdot(A, conv)
        c = sp.simplify(sp.expand(d).coeff(t, 1) / sp.expand(V[nm]).coeff(t, 1)) if nm == "j" else sp.simplify(sp.expand(d).coeff(t, 0) / sp.expand(V[nm]).coeff(t, 0))
        fac[nm] = c; rest[nm] = sp.expand(d - c * V[nm])
    common = len(set(fac.values())) == 1
    print(f"  Konvention {conv}: Faktoren (i, j, k) = ({fac['i']}, {fac['j']}, {fac['k']}); Reste d - Faktor*V: {rest}; gemeinsamer Faktor: {common}")
# Kommutatoren der Vektorfelder und der Matrizen (Punktwirkung t = xe/x0 und t' = -xe/x0)
def lie(Fa, Fb):
    return sp.expand(Fa * sp.diff(Fb, t) - Fb * sp.diff(Fa, t))
print("  Kommutatoren H285-Felder: [V_i,V_j] - V_k =", sp.expand(lie(V['i'], V['j']) - V['k']), "; [V_j,V_k] + V_i =", sp.expand(lie(V['j'], V['k']) + V['i']),
      "; [V_k,V_i] - V_j =", sp.expand(lie(V['k'], V['i']) - V['j']))
print("  (Hinweis: [V_j,V_k] = -V_i, [V_k,V_i] = V_j nach Rechnung; Zeile zeigt die Reste der gewaehlten Vorzeichen.)")
print("  Matrix-Kommutatoren: [i,j] - 2k =", (I2 * J2 - J2 * I2 - 2 * K2m).tolist(), "; [j,k] - (-2 i)... [j,k] =", (J2 * K2m - K2m * J2).tolist(), "= 2*i*(-1)?", (J2 * K2m - K2m * J2 + 2 * I2).tolist(),
      "; [k,i] =", (K2m * I2 - I2 * K2m).tolist(), " [k,i]-2j =", (K2m * I2 - I2 * K2m - 2 * J2).tolist())
for conv in (('pt', 1), ('pt', -1)):
    X = {nm: tdot(A, conv) for nm, A in (("i", I2), ("j", J2), ("k", K2m))}
    mats = {"i": I2, "j": J2, "k": K2m}
    def decomp(M):
        return {"i": (M[1, 0] - M[0, 1]) / 2, "j": (M[0, 0] - M[1, 1]) / 2, "k": (M[0, 1] + M[1, 0]) / 2}
    for (a, b) in (("i", "j"), ("j", "k"), ("k", "i")):
        cF = lie(X[a], X[b]); Cm = mats[a] * mats[b] - mats[b] * mats[a]; dc = decomp(Cm)
        # cF soll = s * X_c fuer s = +1 (Homomorphie) oder -1 (Anti)
        res_plus = sp.expand(cF - sum(dc[c] * X[c] for c in "ijk"))
        res_minus = sp.expand(cF + sum(dc[c] * X[c] for c in "ijk"))
        print(f"  Konvention {conv}: [X_{a},X_{b}] gegen X_([{a},{b}]): Rest(Homomorphie +) = {res_plus}; Rest(Antihomomorphie -) = {res_minus}")
# Nilpotente Einbahn mit festem Punkt t0
t0 = sp.Symbol('t0')
Nt = sp.Matrix([[-t0, 1], [-t0**2, t0]])
print("\n  Nilpotente N_{t0} = (1,t0)^T (-t0, 1): N^2 =", sp.expand(Nt * Nt).tolist(), "; N (1,t0)^T =", sp.expand(Nt * sp.Matrix([1, t0])).T.tolist())
print("  N_{t0} = a i + b j + c k mit a, b, c =", sp.factor((Nt[1, 0] - Nt[0, 1]) / 2), ",", sp.factor((Nt[0, 0] - Nt[1, 1]) / 2), ",", sp.factor((Nt[0, 1] + Nt[1, 0]) / 2),
      " (a = -(1+t0^2)/2, b = -t0, c = (1-t0^2)/2: N = -(V_i-Koeff*i + t0 j - V_k-Koeff*k))")
print("  Vektorfeld von N_{t0} auf t = xe/x0:", sp.factor(tdot(Nt, ('pt', 1))), "(Soll -(t-t0)^2: Rest", sp.expand(tdot(Nt, ('pt', 1)) + (t - t0)**2), ")")
# Kern in Sym^k
print("  Kern von rho_k(N_{t0}) (symbolisch t0): ")
kerok = True
for k in range(1, 9):
    uxs = Nt * sp.Matrix([x0, xe]); ell = -t0 * x0 + xe   # w.x, w = (-t0, 1)
    f = ell**k
    r = sp.expand(-(sp.diff(f, x0) * uxs[0] + sp.diff(f, xe) * uxs[1]))
    # Rang bei Zahlenwerten (R:0, M:BETA, P:1, T:1/BETA, -1, i, -i, rational Beispiel)
    ranks = {}
    for lab, tv in (("R0", 0), ("M", BETA), ("P+1", 1), ("T", 1 / BETA), ("-1", -1), ("+i", II), ("-i", -II), ("2/7", sp.Rational(2, 7))):
        M = rho(k, Nt.subs(t0, tv)); ranks[lab] = (k + 1 - M.rank())
    Mg = rho(k, Nt.subs(t0, sp.Rational(3, 11))); gen = k + 1 - Mg.rank()
    # Kern-Polynom bei t0 = 3/11 gleich (xe - t0 x0)^k ?
    ns = Mg.nullspace()
    pp = sum(ns[0][i] * x0 ** (k - i) * xe ** i for i in range(k + 1))
    same = prop(pp, (-sp.Rational(3, 11) * x0 + xe)**k)
    kerok &= (r == 0 and gen == 1 and same and all(v == 1 for v in ranks.values()))
    print(f"    k={k}: rho(N_t0) (xe - t0 x0)^k = {r} (Rest); dim ker bei t0 in {{0,beta,1,1/beta,-1,i,-i,2/7}}: {list(ranks.values())}; dim ker bei 3/11: {gen}; Kernpolynom prop. zu (xe - t0 x0)^k: {same}")
print("  Grenzfall t0 = oo (Einbahn K+I): Kern von rho_k(K+I):", [(k + 1 - rho(k, K2m + I2).rank()) for k in range(1, 9)], "; Kernpolynom k=3:", sp.factor(sum(rho(3, K2m + I2).nullspace()[0][i] * x0 ** (3 - i) * xe ** i for i in range(4))))
print(f"  K1 Reste alle 0, Kern genau (xe - t0 x0)^k fuer k=1..8: {kerok}")
print("  Woerterbuch: die ruhende Linearform ist w.x = xe - t0 x0 (verschwindet auf dem festen Punkt (1,t0)), d.h. die zum Punkt t0 ORTHOGONALE/duale Form;")
print("    in der Vorab-Form l_s = x0 + s xe ist s = -1/t0. Punkt-Frames: R t0=0 -> xe^k (s=oo); M t0=beta -> s=-1/beta; P t0=1 -> s=-1; T t0=1/beta -> s=-beta; Gegenpol oo -> x0^k (s=0).")
print(f"    beta = {float(BETA)}, 1/beta = {float(1/BETA):.7f}, -1/beta = {float(-1/BETA):.7f}, -beta = {float(-BETA)}")

# ============================================================ K2
print("\n" + "=" * 100 + "\nK2: J_B und kappa auf Sym^k ueber S_k <-> Sym^k\n" + "=" * 100)
FOUND = {}   # (n,k) -> (A_J, A_K)
swapP = lambda k: np.array([[1.0 if i == k - j else 0.0 for j in range(k + 1)] for i in range(k + 1)])
for n_, ks in ((4, range(1, 6)), (8, range(1, 4))):
    L, R_ = LRe(n_)
    C = np.diag([1.0] * (n_ // 2) + [-1.0] * (n_ // 2)); JB = L @ C
    kap = np.diag([1.0] + [-1.0] * (n_ - 1))
    for k in ks:
        d = sk_space(n_, k); Ms = d["Ms"]; idx = d["idx"]; Ck = d["Ck"]
        tgt = {}
        for i in range(k + 1):
            mon = [0] * n_; mon[0] = k - i; mon[n_ // 2] = i; tgt[tuple(mon)] = i
        Rm = np.zeros((k + 1, d["N"]))
        for j, m in enumerate(Ms):
            if m in tgt:
                Rm[tgt[m], j] = 1.0
        RC = Rm @ Ck
        res = {}
        for nm, Amat in (("JB", np.linalg.inv(JB)), ("JB^-1", JB), ("kap", kap)):
            Cm = comp_matrix(Amat, n_, Ms, idx)
            Q = np.linalg.pinv(Ck) @ Cm @ Ck
            inv_res = float(np.abs(Cm @ Ck - Ck @ Q).max())      # S_k invariant?
            A = RC @ Q @ np.linalg.inv(RC)
            res[nm] = (A, inv_res)
        AJ, rJ = res["JB"]; AK, rK = res["kap"]; AJi, _ = res["JB^-1"]
        P = swapP(k)
        lamJ = np.trace(P.T @ AJ) / (k + 1); resJ = float(np.abs(AJ - lamJ * P).max())
        D = np.diag([(-1.0) ** i for i in range(k + 1)])
        lamK = np.trace(D.T @ AK) / (k + 1); resK = float(np.abs(AK - lamK * D).max())
        FOUND[(n_, k)] = (AJ, AK, AJi)
        print(f"  n={n_}, k={k}: S_k-invariant unter f->f(JB^-1 x): {rJ:.1e}, unter f->f(kappa x): {rK:.1e}; "
              f"J_B = lam*Tausch: lam = {lamJ:.6f} (|lam| = {abs(lamJ):.6f}), Rest = {resJ:.1e}; kappa = lam*(xe->-xe): lam = {lamK:.6f}, Rest = {resK:.1e}")
# 2x2-Matrix aus k=1 und Fit der Potenzen
print("\n  2x2-Wirkung auf (x0, xe) aus k=1 (Basis x0, xe; f -> f(g x), Spalten = Bilder von x0, xe):")
for n_ in (4, 8):
    AJ, AK, AJi = FOUND[(n_, 1)]
    print(f"   n={n_}: g_J = {np.round(AJ, 9).tolist()} ; g_kappa = {np.round(AK, 9).tolist()}")
    for k in range(1, 6 if n_ == 4 else 4):
        for lab, g1, Ak in (("J_B", AJ, FOUND[(n_, k)][0]), ("kappa", AK, FOUND[(n_, k)][1])):
            Ms2 = monos(2, k); idx2 = {m: i for i, m in enumerate(Ms2)}
            Sy = comp_matrix(g1, 2, Ms2, idx2)
            # eigene Reihenfolge: Ms2 = (k,0),(k-1,1),... entspricht i = a1  OK
            lam = np.trace(Sy.conj().T @ Ak) / np.trace(Sy.conj().T @ Sy)
            print(f"     n={n_}, k={k}, {lab}: A_k = lam * Sym^k(g(k=1)): lam = {lam:.6f}, |lam| = {abs(lam):.6f}, Rest = {np.abs(Ak - lam * Sy).max():.1e}")
print("  Hinweis: Matrizen sind reell/komplexlinear in c-Koordinaten (Antilinearitaet tritt nicht auf: Wirkung f->f(Mx) mit reeller Matrix M).")

# endgueltige Abbildungen (exakt gerundet), aus k=1 (n=4, n=8 stimmen? Vergleich)
def nice(g):
    g = np.array(g)
    # globale Phase so, dass groesster Eintrag reell positiv
    i = np.unravel_index(np.argmax(np.abs(g)), g.shape); g = g / (g[i] / abs(g[i]))
    return sp.Matrix(2, 2, lambda a, b: sp.nsimplify(round(float(g[a, b].real), 9), rational=True) + II * sp.nsimplify(round(float(g[a, b].imag), 9), rational=True))
gJ = nice(FOUND[(4, 1)][0]); gK = nice(FOUND[(4, 1)][1])
gJ8 = nice(FOUND[(8, 1)][0]); gK8 = nice(FOUND[(8, 1)][1])
print(f"  Gefunden (bis auf Phase, normiert): g_J(n=4) = {gJ.tolist()}, g_J(n=8) = {gJ8.tolist()}, g_kappa(n=4) = {gK.tolist()}, g_kappa(n=8) = {gK8.tolist()}")
SWAP = sp.Matrix([[0, 1], [1, 0]]); KAP = sp.Matrix([[1, 0], [0, -1]])
isJ = (gJ - SWAP).norm() == 0 or (gJ + SWAP).norm() == 0
isK = (gK - KAP).norm() == 0 or (gK + KAP).norm() == 0
print(f"  Erwartung: J_B = Tausch ({'ja' if isJ else 'NEIN'}), kappa = xe->-xe ({'ja' if isK else 'NEIN'})")

# ============================================================ K3
def mobius_fixed(g):
    """Feste Punkte s (Form x0 + s xe, oo = xe) der Abbildung l -> l o g (f -> f(g x))."""
    a_, b_ = g[0, 0] + tt * g[1, 0], g[0, 1] + tt * g[1, 1]    # l o g = a_ x0 + b_ xe -> s' = b_/a_
    eq = sp.numer(sp.together(b_ - tt * a_))
    sols = set(sp.solve(sp.Poly(sp.expand(eq), tt).as_expr(), tt))
    # unendlich fest, falls a_ == 0 bei Form xe: xe o g = g10 x0 + g11 xe -> prop xe iff g10 = 0
    if sp.simplify(g[1, 0]) == 0:
        sols.add('oo')
    return sols


print("\n" + "=" * 100 + "\nK3: Fixpunkte (J_B = Tausch)\n" + "=" * 100)
def k3a(g, label):
    print(f"  K3(a) [{label}], g = {g.tolist()}: Menge der s mit l_s^k o g prop. l_s^k (s komplex):")
    allok = True
    for k in range(1, 9):
        p = (x0 + tt * xe) ** k
        q = sp.expand(p.subs({x0: g[0, 0] * x0 + g[0, 1] * xe, xe: g[1, 0] * x0 + g[1, 1] * xe}, simultaneous=True))
        a, b = coeffs(p, k), coeffs(q, k)
        minors = [sp.expand(a[i] * b[j] - a[j] * b[i]) for i in range(k + 1) for j in range(i + 1, k + 1)]
        gg = sp.gcd_list([m for m in minors if m != 0]) if any(m != 0 for m in minors) else sp.Integer(0)
        rts = sp.roots(sp.Poly(gg, tt)) if gg != 0 and sp.Poly(gg, tt).degree() > 0 else {}
        # t=oo : xe^k o g prop xe^k ?
        qi = sp.expand((xe**k).subs({x0: g[0, 0] * x0 + g[0, 1] * xe, xe: g[1, 0] * x0 + g[1, 1] * xe}, simultaneous=True))
        inf_fix = prop(xe**k, qi) if qi != 0 else False
        # prop-Test bei Wurzeln (Wurzeln des ggT; ggT kann Faktoren t^m enthalten, die nur Eintrag-Nullstellen sind)
        verified = []
        for r_ in rts:
            pr = sp.expand(((x0 + r_ * xe) ** k)); qr = sp.expand(pr.subs({x0: g[0, 0] * x0 + g[0, 1] * xe, xe: g[1, 0] * x0 + g[1, 1] * xe}, simultaneous=True))
            if qr != 0 and prop(pr, qr):
                verified.append(sp.nsimplify(r_))
        if inf_fix:
            verified.append('oo')
        print(f"    k={k}: ggT der 2x2-Minoren = {sp.factor(gg)}; feste s (verifiziert) = {sorted(map(str, verified))}")
        allok &= (len(verified) == 2)
    print(f"    genau zwei feste Frame-Zustaende fuer jedes k=1..8: {allok}")
k3a(SWAP, "Tausch")
if not isJ:
    k3a(gJ, "gefundene Abbildung")
print("\n  K3(b): Dimension der Eigenraeume von J_B auf Sym^k (aus der Uebertragung, n=4/8) und fuer den reinen Tausch:")
for k in range(1, 9):
    P = np.array(sp.Matrix(k + 1, k + 1, lambda i, j: 1 if i == k - j else 0).tolist(), dtype=float)
    ev = np.round(np.linalg.eigvals(P).real).astype(int)
    row = f"    k={k}: reiner Tausch: dim(+1) = {(ev == 1).sum()}, dim(-1) = {(ev == -1).sum()}"
    if (4, k) in FOUND:
        for nn in (4, 8):
            if (nn, k) in FOUND:
                ew = np.linalg.eigvals(FOUND[(nn, k)][0])
                # Eigenwerte normieren auf Betrag 1 und Phasen clustern
                grp = cluster_vals(list(ew), 1e-6)
                row += f"; n={nn}: Eigenwerte J_B (Phasen, Vielfachheit) = {[(complex(np.round(np.mean(g), 6)), len(g)) for g in grp]}"
    print(row)

def k3c(gs, label):
    print(f"\n  K3(c)/(d) [{label}] Frame-Zustaende s in C u {{oo}} fest unter kappa, J_B, kappa*J_B (l o g prop l):")
    maps = {"kappa": gs["kappa"], "J_B": gs["JB"], "kappa.J_B": gs["kappa"] * gs["JB"]}
    fixed = {}
    for nm, g in maps.items():
        fx = mobius_fixed(g)
        fixed[nm] = fx
        print(f"    {nm}: g = {g.tolist()}, feste s = {sorted(map(str, fx))}")
    allst = []
    for nm in maps:
        for s_ in fixed[nm]:
            if s_ not in allst:
                allst.append(s_)
    print("  K3(d): Eigenzustand der Drehung rho_k(i) (f -> xe d0 f - x0 de f), harmonisch (d0^2+de^2), Wellengleichung (d0^2-de^2); k = 1..8:")
    for s_ in allst:
        row_e, row_h, row_w = [], [], []
        for k in range(1, 9):
            f = sp.expand(lform(s_) ** k)
            rf = sp.expand(xe * sp.diff(f, x0) - x0 * sp.diff(f, xe))
            ev_ = None
            if rf == 0:
                ev_ = 0
            else:
                cf, cr = coeffs(f, k), coeffs(rf, k)
                nz = [i for i in range(k + 1) if cf[i] != 0][0]
                lam_ = sp.simplify(cr[nz] / cf[nz])
                if sp.expand(rf - lam_ * f) == 0:
                    ev_ = lam_
            row_e.append(ev_)
            row_h.append(sp.expand(sp.diff(f, x0, 2) + sp.diff(f, xe, 2)) == 0)
            row_w.append(sp.expand(sp.diff(f, x0, 2) - sp.diff(f, xe, 2)) == 0)
        print(f"    s = {s_}: Eigenwert rho(i) [None = kein Eigenzustand] k=1..8: {[str(v) for v in row_e]}; harmonisch: {row_h}; Wellengl.: {row_w}")
    return fixed
fixedS = k3c({"kappa": KAP, "JB": SWAP}, "J_B = Tausch, kappa = xe->-xe")
if not (isJ and isK):
    k3c({"kappa": gK, "JB": gJ}, "gefundene Abbildungen")

# ============================================================ K4
print("\n" + "=" * 100 + "\nK4: (x0 +- xe)^k nach Stufen w0^a conj(w0)^b, w0 = x0 + i xe\n" + "=" * 100)
w, wb = sp.symbols('w wb')
sub = {x0: (w + wb) / 2, xe: (w - wb) / (2 * II)}
for sg in (+1, -1):
    print(f"\n  (x0 {'+' if sg > 0 else '-'} xe)^k:")
    for k in range(1, 9):
        p = sp.expand(((x0 + sg * xe) ** k).subs(sub, simultaneous=True))
        P = sp.Poly(p, w, wb)
        row = []
        tot = 0; tot_f = 0
        for a in range(k + 1):
            c = sp.nsimplify(sp.simplify(P.coeff_monomial(w ** a * wb ** (k - a))))
            row.append(c); tot += abs(c)**2; tot_f += abs(c)**2 * sp.factorial(a) * sp.factorial(k - a) * 2**k
        occ = sum(1 for c in row if sp.simplify(c) != 0)
        if k <= 4:
            print(f"    k={k}: Koeffizienten c_(a,b=k-a) a=0..k: {[str(sp.nsimplify(c)) for c in row]}")
        print(f"    k={k}: besetzte Stufen {occ} von {k+1}; |c|^2/Summe (a=0..k) = {[str(sp.nsimplify(abs(c)**2 / tot)) for c in row]}; "
              f"Fischer-Gewichte |c|^2 a!b!2^k/Summe = {[str(sp.nsimplify(abs(c)**2*sp.factorial(a)*sp.factorial(k-a)*2**k/tot_f)) for a, c in enumerate(row)]}")

# ============================================================ Zaehlsumme
KMAX = 400
def zaehl_mp(Nlist, dps=25):
    mp.mp.dps = dps
    fk = [mp.sqrt(k * (k + 2)) / mp.sqrt(3) for k in range(1, len(Nlist) + 1)]
    def Sx(x):
        lx = mp.log(x)
        return mp.fsum(Nlist[k] * mp.e ** (fk[k] * lx) for k in range(len(Nlist)) if Nlist[k] != 0) - 1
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
        return "keine Loesung (Summe < 1 selbst bei x -> 1 bei KMAX)"
    x, g, b = res
    if float(b) != float(b):
        return f"x = {float(x):.10f}, gamma_L = {float(g):.7f} (< 1: (gamma-1)/(gamma+1) = {float((g-1)/(g+1)):.7f} < 0, beta nicht reell)"
    return f"x = {float(x):.10f}, gamma_L = {float(g):.7f}, beta = {float(b):.7f}, im Fenster {FENSTER}: {'ja' if FENSTER[0] <= float(b) <= FENSTER[1] else 'nein'}"

# ============================================================ K5
print("\n" + "=" * 100 + "\nK5(a): S1-symmetrische Auswahlen von Frame-Zustaenden (l_s = x0 + s xe)\n" + "=" * 100)
sel = {"{+1,-1}": [1, -1], "{M,T}: s = beta, 1/beta": [BETA, 1 / BETA], "{M,T} Punkt-Woerterbuch: s = -1/beta, -beta": [-1 / BETA, -BETA], "{+i,-i}": [II, -II],
       "{R,Gegenpol}: s = 0, oo": [0, 'oo']}
for lab, ss in sel.items():
    Nl = []
    for k in range(1, KMAX + 1):
        if k <= 12:
            M = sp.Matrix([list(coeffs(lform(s_) ** k, k)) for s_ in ss])
            Nl.append(M.rank())
        else:
            Nl.append(2)   # fuer k > 12 voller Rang (verschiedene Linien, Vandermonde); bis k=12 exakt geprueft
    print(f"  {lab}: Zustaende je Spin (lin. unabh., k=1..12 exakt) = {Nl[:12]}; k>12 als 2 gesetzt (Vandermonde, verschiedene Linien); Zaehlsumme: {fmt(zaehl_mp(Nl))}")
print("\n" + "-" * 100 + "\nK5(b): Bahn {R, Gegenpol} als Wand gelesen\n" + "-" * 100)
dS, dD = [], []
for k in range(1, 9):
    dS.append(k + 1 - rho(k, K2m).rank()); dD.append(k + 1 - rho(k, I2).rank())
print(f"  k=1..8: dim ker rho_k(k) (reiner Schub) = {dS}; dim ker rho_k(i) (reine Drehung) = {dD}")
print(f"  Zusatz Dehnung rho_k(j): dim ker = {[k + 1 - rho(k, J2).rank() for k in range(1, 9)]}")
NS, ND = [], []
for k in range(1, KMAX + 1):
    v = 1 if k % 2 == 0 else 0       # Eigenwerte (k-2m) sqrt(s) einfach; 0 genau bei geradem k (K1/K2 aus k713)
    NS.append(v); ND.append(v)
Nsum = [a + b for a, b in zip(NS, ND)]
print(f"  Verallgemeinerung k>8: Eigenwerte (k-2m)*sqrt(s) (k713 K2a, symbolisch k<=6), dim ker = 1 bei geradem, 0 bei ungeradem k.")
print(f"  N(k) = Schub + Drehung = {Nsum[:12]}...; Zaehlsumme (f_T(1) unveraendert, N(1) = 0): {fmt(zaehl_mp(Nsum))}")
print(f"  N(k) = Schub allein = {NS[:12]}...; Zaehlsumme: {fmt(zaehl_mp(NS))}")

# ============================================================ K6
print("\n" + "=" * 100 + "\nK6: Kontrolle\n" + "=" * 100)
b2 = zaehl_mp([2] * KMAX)[2]; b3 = zaehl_mp([k + 1 for k in range(1, KMAX + 1)])[2]
print(f"  N = 2: beta = {float(b2):.7f}; |beta - 0.5494056| = {abs(float(b2)-0.5494056):.2e}; < 1e-6: {abs(float(b2)-0.5494056) < 1e-6}")
print(f"  N = 2j+1 = k+1: beta = {float(b3):.7f}; |beta - 0.6044682| = {abs(float(b3)-0.6044682):.2e}; < 1e-6: {abs(float(b3)-0.6044682) < 1e-6}")
print(f"\nLaufzeit {time.time() - T0:.1f} s\nEnde k714.")
