"""k716 (Test H485): S6 in der Spiegel-Lesart? Vorab: Vorab_H485.md. Aufruf aus diesem Ordner:
python3 k716_s6_spiegel_lesart_h485.py > k716_out.txt
Kein Urteil, nur Zahlen/Reste. Wiederverwendet (relativ zum Skript): Hilfsfunktionen aus k712, sk_space aus k713 (wie k714/k715).
Konvention (durchgehend): rho(A) f = d/ds f(e^{-sA} x)|_{s=0} = -sum_a d_a f (A x)_a ;  der Fluss e^{s rho(A)} f = f o e^{-sA}.
  'Rate' eines Eigenzustands = Eigenwert von rho(A) (Rate < 0: f o e^{-sA} klingt fuer s -> +oo ab).
  Auf Sym^k der Kern-Ebene (x0, xe): Koordinaten x = (x0, xe)^T, Monombasis x0^(k-i) xe^i (wie k714: rho(k, u)).
  Im Turm: rho(A) = -lie_matrix(A) (k712: lie_matrix = +sum d_a f (M x)_a)."""
import os, time
from math import factorial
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
x0, xe, t, tt, w_ = sp.symbols('x0 xe t tt w')
II = sp.I
Rot = sp.Matrix([[0, -1], [1, 0]]); Sh = sp.Matrix([[0, 1], [1, 0]]); KA = sp.diag(1, -1); Vm = sp.diag(1, II); Vi = Vm.inv()
JB2 = Sh


def rho(k, u):
    """rho_k(u) f = -sum_a d_a f (u x)_a auf Sym^k(x0, xe), Monombasis x0^(k-i) xe^i (wie k714)."""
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


def poly(vec, k):
    return sum(vec[i] * x0 ** (k - i) * xe ** i for i in range(k + 1))


def rho_apply(u, f, k):
    return sp.expand(poly(rho(k, u) * coeffs(f, k), k))


def comp(f, g):
    """f o g (f(g x)), g 2x2 sympy."""
    return sp.expand(f.subs({x0: g[0, 0] * x0 + g[0, 1] * xe, xe: g[1, 0] * x0 + g[1, 1] * xe}, simultaneous=True))


def prop_to(p, q):
    """c mit p = c q (oder None)."""
    k = sp.Poly(sp.expand(q), x0, xe).total_degree()
    a, b = coeffs(p, k), coeffs(q, k)
    c = None
    for ai, bi in zip(a, b):
        ai = sp.simplify(ai); bi = sp.simplify(bi)
        if bi == 0:
            if ai != 0:
                return None
            continue
        r = sp.simplify(ai / bi)
        if c is None:
            c = r
        elif sp.simplify(c - r) != 0:
            return None
    return c


def ratio_to(M, N):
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


def mult_of(M, cands):
    out = {}
    for nm, Z in cands.items():
        c = ratio_to(M, Z)
        if c is not None:
            out[nm] = c
    return out


def lin_state(s, k):
    return (x0 + s * xe) ** k


print("=" * 100); print("H485 (k716)  S6 in der Spiegel-Lesart?  rho(A) f = d/ds f(e^{-sA} x); Rate = Eigenwert von rho(A)"); print("=" * 100)

# ---------------------------------------------------------------- Turm-Ausgangsdaten
G2 = {}
for n_ in (4, 8):
    L, R_ = LRe(n_); G = -0.5 * L - R_
    ki = [0, n_ // 2]
    G2[n_] = G[np.ix_(ki, ki)]

# ============================================================ K1
print("\n" + "=" * 100 + "\nK1: Woerterbuch auf dem Kern (sympy exakt, k = 1..8)\n" + "=" * 100)
print("  Rot = [[0,-1],[1,0]], S = [[0,1],[1,0]] (= J_B auf dem Kern), kappa = diag(1,-1), V = diag(1, i)")
print("  (a) V Rot V^-1 =", sp.simplify(Vm * Rot * Vi).tolist(), "= c*S mit c =", ratio_to(sp.simplify(Vm * Rot * Vi), Sh))
print("      V S V^-1   =", sp.simplify(Vm * Sh * Vi).tolist(), "= c*Rot mit c =", ratio_to(sp.simplify(Vm * Sh * Vi), Rot))
print("      V kappa V^-1 =", sp.simplify(Vm * KA * Vi).tolist(), "(= kappa: ", sp.simplify(Vm * KA * Vi - KA) == sp.zeros(2, 2), ")")
for n_ in (4, 8):
    g = G2[n_]
    gq = sp.Matrix(2, 2, lambda a, b: sp.nsimplify(round(float(g[a, b]), 9), rational=True))
    print(f"      G auf dem Kern (Turm n={n_}, Block Indizes 0, n/2) = {gq.tolist()} ; = c_G*Rot mit c_G = {ratio_to(gq, Rot)} (Rest {sp.simplify(gq - ratio_to(gq, Rot) * Rot).tolist()}); |c_G| = {abs(ratio_to(gq, Rot))}")
cG = ratio_to(sp.Matrix(2, 2, lambda a, b: sp.nsimplify(round(float(G2[4][a, b]), 9), rational=True)), Rot)
# e^{t G} auf dem Kern
Gk = cG * Rot
EtG = sp.simplify((t * Gk).exp())
print("      e^{tG} auf dem Kern (Matrix auf x) =", sp.trigsimp(sp.simplify(EtG)).tolist())
VEV = sp.simplify(Vm * EtG * Vi)
print("      V e^{tG} V^-1 =", sp.trigsimp(sp.simplify(VEV)).tolist())
cand = sp.simplify(sp.cos(cG * t) * sp.eye(2) + II * sp.sin(cG * t) * Sh)
print(f"      geschlossen: V e^{{tG}} V^-1 = cos(c_G t)*1 + i sin(c_G t)*S = exp(i c_G t S); Rest {sp.simplify(sp.expand(VEV - cand)).tolist()}; (c_G = {cG})")
Ssub = sp.simplify(VEV.subs(t, II * t))
print("      Einsetzen t -> i t:", sp.simplify(Ssub.rewrite(sp.exp)).tolist())
cand2 = sp.simplify(sp.cosh(cG * t) * sp.eye(2) - sp.sinh(cG * t) * Sh)
print(f"      = cosh(c_G t)*1 - sinh(c_G t)*S = exp(-c_G t S)  Rest {sp.simplify(sp.expand((Ssub - cand2).rewrite(sp.exp))).tolist()}  (reell, Schub-Fluss mit Rate -c_G = {-cG} (auf x))")
print("  (b) Eigenwerte rho_k(Rot) auf (x0 +- i xe)^k, rho_k(S) auf (x0 +- xe)^k (Eigenwert, Rest):")
for k in range(1, 9):
    row = []
    for sg in (1, -1):
        f_ = lin_state(sg * II, k); r_ = rho_apply(Rot, f_, k); lam = prop_to(r_, f_)
        row.append(f"rho(Rot)(x0{'+' if sg > 0 else '-'}i xe)^{k}: {lam} [Rest {sp.expand(r_ - lam * f_) if lam is not None else 'kein Eigenzustand'}]")
    for sg in (1, -1):
        f_ = lin_state(sg, k); r_ = rho_apply(Sh, f_, k); lam = prop_to(r_, f_)
        row.append(f"rho(S)(x0{'+' if sg > 0 else '-'}xe)^{k}: {lam} [Rest {sp.expand(r_ - lam * f_) if lam is not None else 'kein Eigenzustand'}]")
    print(f"   k={k}: " + "; ".join(row))
print("  Volles Spektrum:")
for k in range(1, 9):
    es = sorted(rho(k, Sh).eigenvals().items(), key=lambda kv: float(sp.re(kv[0])))
    ei = sorted(rho(k, Rot).eigenvals().items(), key=lambda kv: float(sp.im(kv[0])))
    print(f"   k={k}: rho_k(S): {[str(a) for a, m in es]} (je Vielfachheit {sorted(set(m for a, m in es))}); rho_k(Rot): {[str(a) for a, m in ei]}")

print("  (c) Tabelle: Wirkung f -> f o g (g = J_B = S, kappa, kappa*J_B) auf die Paare; Faktor c in f o g = c * (Zustand):")
mats = {"J_B": Sh, "kappa": KA, "kappa*J_B": KA * Sh}
pairs = {"Kern-Paar {(x0 + i xe)^k, (x0 - i xe)^k}": (II, -II), "P-Paar {(x0 + xe)^k, (x0 - xe)^k}": (1, -1)}
tab = {}
for pn, (sa, sb) in pairs.items():
    print(f"   {pn}")
    for gn, g in mats.items():
        outs = []
        for k in range(1, 9):
            fa, fb = lin_state(sa, k), lin_state(sb, k)
            r = []
            for f_, o_ in ((fa, fb), (fb, fa)):
                h = comp(f_, g)
                cs, co = prop_to(h, f_), prop_to(h, o_)
                if cs is not None:
                    r.append(("fest", cs))
                elif co is not None:
                    r.append(("tausch", co))
                else:
                    r.append(("anders", None))
            outs.append(r)
        kinds = [(r[0][0], r[1][0]) for r in outs]
        allfest = all(a == "fest" and b == "fest" for a, b in kinds); alltausch = all(a == "tausch" and b == "tausch" for a, b in kinds)
        tab[(pn, gn)] = "festgehalten (je Zustand)" if allfest else ("vertauscht" if alltausch else "gemischt")
        print(f"     {gn:10s}: " + "; ".join(f"k{k}: {a[0]},{b[0]}" for k, (a, b) in zip(range(1, 9), outs)) + f"   => {tab[(pn, gn)]}")
        print(f"                  Faktoren (+ ,-): " + "; ".join(f"k{k}: ({a[1]}, {b[1]})" for k, (a, b) in zip(range(1, 9), outs)))
print("  (d) Konjugation g X g^-1 (g = J_B, kappa, kappa*J_B) von Rot und S:")
for gn, g in mats.items():
    for xn, X in (("Rot", Rot), ("S", Sh)):
        Y = sp.simplify(g * X * g.inv())
        print(f"     {gn:10s} {xn:3s} {gn}^-1 = {Y.tolist()}  = {mult_of(Y, {'Rot': Rot, 'S': Sh})}")

# ============================================================ K2 (Turm)
print("\n" + "=" * 100 + "\nK2: Turm (numerisch, komplex): W_k = {f o V_C^-1 : f in S_k}; n=4: k<=5, n=8: k<=3\n" + "=" * 100)
print("  rho(A) = -lie_matrix(A) (Monombasis); Invarianz-Rest = max|rho(A) B - B Q|, Q = pinv(B) rho(A) B, B = Basis des Raums; 'Kern-Einschraenkung' = Setzen aller x_a ausser x_0, x_{n/2} auf 0.")


def comp_c(A, n, Ms, idx):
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


def expm(M):
    """Matrixexponential per Skalierung + Quadrierung + Taylor (scipy nicht vorhanden)."""
    nrm = np.abs(M).sum(axis=1).max()
    sq = max(0, int(np.ceil(np.log2(max(nrm, 1e-16)))) + 2)
    A = M / (2 ** sq)
    E = np.eye(M.shape[0], dtype=complex); term = np.eye(M.shape[0], dtype=complex)
    for q in range(1, 30):
        term = term @ A / q
        E = E + term
    for _ in range(sq):
        E = E @ E
    return E


def cl_vals(vals, tol=1e-5):
    groups = []
    for v in vals:
        for g in groups:
            if abs(g[0] - v) < tol:
                g.append(v); break
        else:
            groups.append([v])
    return [(complex(np.round(np.mean(g), 5)), len(g)) for g in sorted(groups, key=lambda g: (round(np.mean(g).real, 4), np.mean(g).imag))]


def fmtc(z):
    z = complex(z)
    if abs(z.imag) < 1e-7:
        return f"{z.real:+.4f}"
    if abs(z.real) < 1e-7:
        return f"{z.imag:+.4f}i"
    return f"{z.real:+.4f}{z.imag:+.4f}i"


def fmt_eigs(ev):
    return "[" + ", ".join(f"{fmtc(v)}x{m}" for v, m in ev) + "]"


def kern_restr_idx(n, k, Ms):
    """Index-Zeilen der Monome, die nur in x0 und x_{n/2} leben -> Position i (Potenz von xe)."""
    rows = {}
    for j, m in enumerate(Ms):
        if all(m[a] == 0 for a in range(n) if a not in (0, n // 2)):
            rows[j] = m[n // 2]
    return rows


CAND = {"(x0+xe)^k": 1, "(x0-xe)^k": -1, "(x0+i xe)^k": II, "(x0-i xe)^k": -II}


def kern_report(vecs, n, k, Ms, label):
    """vecs: Spalten (Koeffizienten im Monom-Raum). Gibt String ueber Kern-Einschraenkung."""
    rows = kern_restr_idx(n, k, Ms)
    P = np.zeros((k + 1, vecs.shape[1]), dtype=complex)
    for j, i in rows.items():
        P[i, :] += vecs[j, :]
    rk = cmaxrank(P, 1e-8)
    if rk == 0:
        return "Kern-Einschraenkung = 0"
    parts = []
    for nm, s in CAND.items():
        cv = np.array([complex(c) for c in coeffs(lin_state(s, k), k)])
        cv = cv / np.linalg.norm(cv)
        res = np.abs(P - np.outer(cv, cv.conj() @ P)).max() / max(np.abs(P).max(), 1e-300)
        parts.append(f"{nm}:{res:.1e}")
    return f"Rang der Kern-Einschraenkung {rk}; relativer Rest gegen " + ", ".join(parts)


SK = {}
for n_, ks in ((4, range(1, 6)), (8, range(1, 4))):
    for k in ks:
        SK[(n_, k)] = sk_space(n_, k)
OPS = {}
for n_ in (4, 8):
    L, R_ = LRe(n_)
    C = np.diag([1.0] * (n_ // 2) + [-1.0] * (n_ // 2)); JB = L @ C
    OPS[n_] = {"J_B": JB, "C*J_B": C @ JB, "L(e)": L, "R(e)": R_, "G": -0.5 * L - R_}
    print(f"  n={n_}: J_B^2 = 1: Rest {mx(JB @ JB - np.eye(n_)):.1e}; C*J_B^2: {mx((C @ JB) @ (C @ JB) - np.eye(n_)):.1e}; L(e)^2+1: {mx(L @ L + np.eye(n_)):.1e}")
    cands = {"+L(e)": L, "-L(e)": -L, "+R(e)": R_, "-R(e)": -R_, "+J_B": JB, "-J_B": -JB, "+C": C, "-C": -C, "+JB^-1 C": JB @ C, "-C J_B C": -(C @ JB @ C)}
    print(f"     C*J_B gegen Kandidaten (max-Rest): " + "; ".join(f"{nm}: {mx(C @ JB - M):.2e}" for nm, M in cands.items()))
    print(f"     J_B = L(e) C ; C*J_B*C = ", f"{mx(C @ JB @ C - JB):.2e} (gegen J_B), {mx(C @ JB @ C + JB):.2e} (gegen -J_B); [L(e), C]: {mx(L @ C - C @ L):.2e}; {{L(e), C}}: {mx(L @ C + C @ L):.2e}")
    print(f"     Kernblock (Indizes 0, n/2): J_B = {JB[np.ix_([0, n_//2], [0, n_//2])].tolist()}; C J_B = {(C @ JB)[np.ix_([0, n_//2], [0, n_//2])].tolist()}; L(e) = {L[np.ix_([0, n_//2], [0, n_//2])].tolist()}; R(e) = {R_[np.ix_([0, n_//2], [0, n_//2])].tolist()}; G = {OPS[n_]['G'][np.ix_([0, n_//2], [0, n_//2])].tolist()}")

EIG = {}   # (n,k,raum,A) -> eigenvalue list
for sp_lab in ("W", "S"):
    print("\n" + "-" * 100 + f"\nK2({'a' if sp_lab == 'W' else 'b'}): Lie-Ableitung rho(A) auf {'W_k = S_k o V_C^-1' if sp_lab == 'W' else 'S_k'}\n" + "-" * 100)
    for n_, ks in ((4, range(1, 6)), (8, range(1, 4))):
        h = n_ // 2
        d_ = np.ones(n_, dtype=complex); d_[h:] = 1j
        Vn = np.diag(d_); Vin = np.linalg.inv(Vn)
        for k in ks:
            d = SK[(n_, k)]; Ms = d["Ms"]; idx = d["idx"]; Ck = d["Ck"].astype(complex)
            B = Ck if sp_lab == "S" else comp_c(Vin, n_, Ms, idx) @ Ck
            dim = B.shape[1]
            print(f"   n={n_}, k={k} (dim {dim}):")
            for nm in ("J_B", "C*J_B", "L(e)", "R(e)", "G"):
                if sp_lab == "S" and nm == "C*J_B":
                    pass
                Rm = -lie_matrix(OPS[n_][nm], n_, Ms, idx).astype(complex)
                Q = np.linalg.pinv(B) @ Rm @ B
                res = mx(Rm @ B - B @ Q)
                line = f"      A = {nm:6s}: Invarianz-Rest {res:.1e}"
                if res < 1e-8:
                    ev = np.linalg.eigvals(Q)
                    cv = cl_vals(list(ev))
                    EIG[(n_, k, sp_lab, nm)] = cv
                    line += f" -> invariant; Eigenwerte {fmt_eigs(cv)}"
                    # extreme Eigenwerte
                    vals = [c for c, m in cv]
                    ext = []
                    re_ = [v.real for v in vals]; im_ = [v.imag for v in vals]
                    if max(abs(x) for x in re_) > 1e-7:
                        ext += [vals[int(np.argmin(re_))], vals[int(np.argmax(re_))]]
                    if max(abs(x) for x in im_) > 1e-7:
                        ext += [vals[int(np.argmin(im_))], vals[int(np.argmax(im_))]]
                    seen = []
                    for e in ext:
                        if any(abs(e - s_) < 1e-6 for s_ in seen):
                            continue
                        seen.append(e)
                        M_ = (Rm - e * np.eye(len(Ms))) @ B
                        nsp = null_space(M_, 1e-7)
                        line += f"\n         extremer Eigenwert {fmtc(e)} (Eigenraum-Dim {nsp.shape[1]}): " + kern_report(B @ nsp, n_, k, Ms, "")
                print(line)

print("\n" + "-" * 100 + "\nK2(b) Zusatz: gemeinsame Eigenwerte von G und L(e) auf S_k (Verhaeltnis G/L(e))\n" + "-" * 100)
for n_, ks in ((4, range(1, 6)), (8, range(1, 4))):
    for k in ks:
        d = SK[(n_, k)]; Ms = d["Ms"]; idx = d["idx"]; Ck = d["Ck"].astype(complex)
        Qs = {}
        for nm in ("L(e)", "G", "R(e)"):
            Rm = -lie_matrix(OPS[n_][nm], n_, Ms, idx).astype(complex)
            Qs[nm] = np.linalg.pinv(Ck) @ Rm @ Ck
        comm = mx(Qs["L(e)"] @ Qs["G"] - Qs["G"] @ Qs["L(e)"])
        w_, Vv = np.linalg.eig(Qs["L(e)"] + 0.7351 * Qs["G"] + 0.3127 * Qs["R(e)"])
        rowsr = []
        for i in range(len(w_)):
            v = Vv[:, i]
            lL = (v.conj() @ Qs["L(e)"] @ v) / (v.conj() @ v); lG = (v.conj() @ Qs["G"] @ v) / (v.conj() @ v); lR = (v.conj() @ Qs["R(e)"] @ v) / (v.conj() @ v)
            res = max(np.abs(Qs["L(e)"] @ v - lL * v).max(), np.abs(Qs["G"] @ v - lG * v).max())
            rowsr.append((lL.imag, lG.imag, lR.imag, res))
        rowsr.sort()
        print(f"   n={n_}, k={k}: ||[Q_L, Q_G]|| = {comm:.1e}; (Im lam_L, Im lam_G, Im lam_R, G/L, max Eigen-Rest): " + "; ".join(f"({a:+.3f}, {b:+.3f}, {c:+.3f}, {(b / a if abs(a) > 1e-6 else float('nan')):.4f}, {r:.0e})" for a, b, c, r in rowsr))

print("\n" + "-" * 100 + "\nK2(c): Fluesse auf W_k und S_k (Rest = max|Bild - Projektion auf Raum|, dim(Raum ∩ Bild))\n" + "-" * 100)
for n_, ks in ((4, range(1, 6)), (8, range(1, 4))):
    h = n_ // 2
    d_ = np.ones(n_, dtype=complex); d_[h:] = 1j
    Vin = np.linalg.inv(np.diag(d_))
    G = OPS[n_]["G"]; JB = OPS[n_]["J_B"]
    for k in ks:
        d = SK[(n_, k)]; Ms = d["Ms"]; idx = d["idx"]; Ck = d["Ck"].astype(complex)
        Wk = comp_c(Vin, n_, Ms, idx) @ Ck
        for s in (0.3, 1.0):
            gG = expm(s * G).real; gJ = np.cosh(s) * np.eye(n_) + np.sinh(s) * JB
            jb_chk = mx(expm(s * JB) - gJ)
            line = f"   n={n_}, k={k}, s={s}:"
            for fl, g in (("e^{sG}", gG), ("e^{sJ_B}", gJ)):
                Cm = comp_c(g, n_, Ms, idx)
                for rn, B in (("W_k", Wk), ("S_k", Ck)):
                    Q = np.linalg.pinv(B) @ Cm @ B
                    res = mx(Cm @ B - B @ Q)
                    inter = B.shape[1] * 2 - cmaxrank(np.hstack([B, Cm @ B]))
                    line += f"\n      f o {fl} auf {rn}: Rest {res:.1e}; dim(Raum ∩ Bild) = {inter} von {B.shape[1]}"
            print(line + f"   [e^{{sJ_B}} = cosh + sinh J_B: Rest {jb_chk:.1e}]")

# ============================================================ K3
print("\n" + "=" * 100 + "\nK3(a): Schub-Fluss e^{s rho(S)} auf Sym^k der Kern-Ebene (exakt)\n" + "=" * 100)
neg = {}; zero = {}; pos = {}
for k in range(1, 9):
    Rk = rho(k, Sh)
    rows = []
    cn = cz = cp = 0
    for m in range(k + 1):
        f_ = sp.expand((x0 + xe) ** (k - m) * (x0 - xe) ** m)
        r_ = rho_apply(Sh, f_, k); lam = prop_to(r_, f_)
        rows.append((lam, sp.expand(r_ - lam * f_)))
        cn += int(bool(lam < 0)); cz += int(bool(lam == 0)); cp += int(bool(lam > 0))
    neg[k], zero[k], pos[k] = cn, cz, cp
    print(f"  k={k}: Eigenzustaende (x0+xe)^(k-m)(x0-xe)^m, m=0..k: Raten {[str(l) for l, _ in rows]}; max Rest {max(sp.Poly(r, x0, xe).total_degree() if r != 0 else -1 for _, r in rows)} (-1 = alle 0); "
          f"Rate<0: {cn}, Rate=0: {cz}, Rate>0: {cp};  ceil(k/2) = {-(-k // 2)}, floor(k/2)+1 = {k // 2 + 1}")
print("  Frame-Zustaende l_t^k = (x0 + t xe)^k, t in C u {oo} (l_oo = xe^k): Eigenzustaende von rho_k(S)?  (ggT der 2x2-Minoren von (l^k, rho(S) l^k) in t)")
for k in range(1, 9):
    f_ = (x0 + tt * xe) ** k
    r_ = sp.expand(-(sp.diff(f_, x0) * xe + sp.diff(f_, xe) * x0))
    a, b = coeffs(f_, k), coeffs(r_, k)
    minors = [sp.expand(a[i] * b[j] - a[j] * b[i]) for i in range(k + 1) for j in range(i + 1, k + 1)]
    gg = sp.gcd_list([m for m in minors if m != 0])
    rts = sp.roots(sp.Poly(gg, tt)) if gg != 0 and sp.Poly(gg, tt).degree() > 0 else {}
    ok = []
    for rt in rts:
        fq = lin_state(rt, k); rq = rho_apply(Sh, fq, k); lam = prop_to(rq, fq)
        if lam is not None:
            ok.append((rt, lam))
    # t = oo
    finf = xe ** k; rinf = rho_apply(Sh, finf, k); linf = prop_to(rinf, finf)
    if linf is not None:
        ok.append(("oo", linf))
    print(f"   k={k}: ggT = {sp.factor(gg)}; Eigenzustaende unter den Frame-Zustaenden: {[(str(a_), str(b_)) for a_, b_ in ok]} ; davon Rate<0: {[str(a_) for a_, b_ in ok if b_ < 0]}")
print("  Tower: J_B-Fluss auf W_k und S_k: Zahl der Eigenwerte mit Re<0 / =0 / >0 (aus K2; mit Vielfachheit):")
for (n_, k, rl, nm), cv in sorted(EIG.items()):
    if nm == "J_B":
        nn = sum(m for v, m in cv if v.real < -1e-6); nz = sum(m for v, m in cv if abs(v.real) <= 1e-6); npp = sum(m for v, m in cv if v.real > 1e-6)
        print(f"   n={n_}, k={k}, {rl}_k: <0: {nn}, =0: {nz}, >0: {npp}; Eigenwerte {fmt_eigs(cv)}")
for (n_, k, rl, nm) in sorted(set((a, b, c, d) for (a, b, c, d) in [(a, b, c, "J_B") for (a, b, c, d) in EIG if True])):
    if (n_, k, rl, "J_B") not in EIG:
        print(f"   n={n_}, k={k}, {rl}_k: J_B-Fluss erhaelt den Raum NICHT (siehe K2)")

print("\n" + "=" * 100 + "\nK3(b): kappa auf dem Schub\n" + "=" * 100)
print("  kappa S kappa^-1 =", (KA * Sh * KA.inv()).tolist(), "= c*S mit c =", ratio_to(KA * Sh * KA.inv(), Sh), "; kappa Rot kappa^-1 =", (KA * Rot * KA.inv()).tolist(), "= c*Rot mit c =", ratio_to(KA * Rot * KA.inv(), Rot))
for k in range(1, 9):
    f_ = lin_state(1, k)               # abklingender Frame-Zustand unter rho(S): Rate -k
    h = comp(f_, KA)                    # kappa-Bild: (x0 - xe)^k
    rS = prop_to(rho_apply(Sh, h, k), h); rmS = prop_to(rho_apply(-Sh, h, k), h)
    r0 = prop_to(rho_apply(Sh, f_, k), f_); r0m = prop_to(rho_apply(-Sh, f_, k), f_)
    print(f"  k={k}: abklingend unter S: (x0+xe)^k, Rate {r0} (unter -S: {r0m}); kappa-Bild = {sp.factor(h)}: Rate unter S = {rS}, unter -S = {rmS}")
print("  => unter -S ist (x0-xe)^k abklingend (Rate -k); unter S ist es (x0+xe)^k. Je Seite (S bzw. -S) ein abklingender Frame-Zustand.")

print("\n" + "=" * 100 + "\nK3(c): Zaehlsumme beta\n" + "=" * 100)
KMAX = 400
mp.mp.dps = 25


def zaehl_mp(Nlist, dps=25):
    mp.mp.dps = dps
    fk = [mp.sqrt(mp.mpf(k) * (k + 2) / 3) for k in range(1, len(Nlist) + 1)]

    def Sx(x):
        lx = mp.log(x)
        return mp.fsum(Nlist[k] * mp.e ** (fk[k] * lx) for k in range(len(Nlist)) if Nlist[k] != 0) - 1
    lo, hi = mp.mpf('1e-6'), mp.mpf('0.999999')
    if Sx(hi) < 0:
        return None
    for _ in range(100):
        mid = (lo + hi) / 2
        if Sx(mid) > 0:
            hi = mid
        else:
            lo = mid
    x = (lo + hi) / 2
    gam = -mp.log(x, 2)
    q = (gam - 1) / (gam + 1)
    return x, gam, (mp.sqrt(q) if q >= 0 else mp.mpf('nan'))


def fmt(res):
    if res is None:
        return "keine Loesung (Summe < 1 selbst bei x -> 1 bei KMAX)"
    x, g, b = res
    if float(b) != float(b):
        return f"x = {float(x):.10f}, gamma_L = {float(g):.7f} (< 1: beta nicht reell)"
    return f"x = {float(x):.10f}, gamma_L = {float(g):.7f}, beta = {float(b):.7f}, im Fenster {FENSTER}: {'ja' if FENSTER[0] <= float(b) <= FENSTER[1] else 'nein'}"


# Casimir-Kontrolle (Fläche^2 = k(k+2)/3 aus Casimir rho(j)^2 + rho(k)^2 - rho(i)^2 = k(k+2))
J2 = sp.diag(1, -1)
cas_ok = []
for k in range(1, 9):
    Cas = sp.simplify(rho(k, J2) ** 2 + rho(k, Sh) ** 2 - rho(k, Rot) ** 2)
    cas_ok.append(sp.simplify(Cas - k * (k + 2) * sp.eye(k + 1)) == sp.zeros(k + 1, k + 1))
print(f"  Kontrolle Casimir rho(j)^2 + rho(S)^2 - rho(Rot)^2 = k(k+2)*1 fuer k=1..8: {cas_ok}")
Nvar = {
    "N = 2 (Frame-Zustand: ein abklingender je Seite, zwei Seiten)": [2] * KMAX,
    "N(k) = 2 * (Zahl Rate<0)  = 2*ceil(k/2)": [2 * (-(-k // 2)) for k in range(1, KMAX + 1)],
    "N(k) = 2 * (Zahl Rate<=0) = 2*(floor(k/2)+1)": [2 * (k // 2 + 1) for k in range(1, KMAX + 1)],
    "ohne Faktor 2: ceil(k/2) (Rate<0, eine Seite)": [(-(-k // 2)) for k in range(1, KMAX + 1)],
    "ohne Faktor 2: floor(k/2)+1 (Rate<=0, eine Seite)": [k // 2 + 1 for k in range(1, KMAX + 1)],
    "N(k) = k+1 (alle Zustaende)": [k + 1 for k in range(1, KMAX + 1)],
}
for lab, Nl in Nvar.items():
    print(f"  {lab}: N(1..10) = {Nl[:10]}: {fmt(zaehl_mp(Nl))}")

# ============================================================ K4
print("\n" + "=" * 100 + "\nK4(a): H375 gegen Eigenwert-Betraege von G im Turm\n" + "=" * 100)
print("  Zitat Ergebnis_H375.md Z. 6-8: 'Am Antikink sind genau die zwei Kernmoden gebunden (Abklingrate 3/2·mu), am Kink genau die 14 Richtungsmoden (Rate 1/2·mu)... Ratenverhaeltnis 3 : 1';")
print("  Z. 17: 'G gibt 3/2 / -1/2' (Gamma_8 G auf Kern/Richtungen); Z. 18: 'psi = cosh(x_8)^(mu*lambda) v ... Normierbar: Kink 14 (Richtungen), Antikink 2 (Kern)'.")
for n_ in (4, 8):
    L, R_ = LRe(n_); G = -0.5 * L - R_
    ki = [0, n_ // 2]; di = [q for q in range(n_) if q not in ki]
    ek = np.linalg.eigvals(G[np.ix_(ki, ki)]); ed = np.linalg.eigvals(G[np.ix_(di, di)])
    print(f"  n={n_}: |Eigenwerte G| Kern-Block = {sorted(set(float(x) for x in np.round(np.abs(ek), 6)))} ; Richtungs-Block = {sorted(set(float(x) for x in np.round(np.abs(ed), 6)))}; Verhaeltnis {max(abs(ek)) / max(abs(ed)):.6f}; "
          f"Kopplung Kern-Richtungen max|G| = {mx(G[np.ix_(ki, di)]):.1e}")
print("  Eigenwert-Betraege aus dem Turm (K2): max |Eigenwert| von G auf S_k, von L(e) auf S_k, von J_B auf W_k, jeweils je k:")
for n_, ks in ((4, range(1, 6)), (8, range(1, 4))):
    for k in ks:
        gS = max(abs(v) for v, m in EIG[(n_, k, "S", "G")]); lS = max(abs(v) for v, m in EIG[(n_, k, "S", "L(e)")]); jW = max(abs(v) for v, m in EIG[(n_, k, "W", "J_B")])
        print(f"   n={n_}, k={k}: max|G| auf S_k = {gS:.4f} (= 3k/2 = {1.5 * k}); max|L(e)| auf S_k = {lS:.4f}; max|J_B| auf W_k = {jW:.4f}; Verhaeltnis G/J_B(W) = {gS / jW:.4f}")
print(f"  G auf dem Kern: |c_G| = {abs(cG)} (K1); Schub-Rate auf Grad 1 ohne G: 1 (rho_1(S) = -+1); e^{{tG}} -> (V, t -> it) -> exp(-c_G t S) mit Rate |c_G| = {abs(cG)} auf (x0 +- xe); Richtungen: |G| = 1/2 (Turm oben).")

print("\n" + "=" * 100 + "\nK4(b): Schub-Raten -+k gegen Tiefen-Exponenten innen k + w, aussen -(k + 2 - w)\n" + "=" * 100)
kk = sp.symbols('k', positive=True)
w = sp.symbols('w')
for lab, eq in (("innen: k + w = +k", sp.Eq(kk + w, kk)), ("innen: k + w = -k", sp.Eq(kk + w, -kk)),
                ("aussen: -(k + 2 - w) = -k", sp.Eq(-(kk + 2 - w), -kk)), ("aussen: -(k + 2 - w) = +k", sp.Eq(-(kk + 2 - w), kk))):
    print(f"  {lab}: w = {sp.solve(eq, w)}")
jj = kk / 2
FL = (jj + sp.Rational(1, 2)) ** 2 - ((1 - w) / 2) ** 2
print("  Flaeche^2 = (j+1/2)^2 - ((1-w)/2)^2, j = k/2:  Flaeche^2 - j(j+1) =", sp.factor(sp.simplify(FL - jj * (jj + 1))), "(= w(2-w)/4)")
for lab, wv in (("w=0 (innen = +k)", 0), ("w=2 (aussen = -k)", 2), ("w=1", 1), ("w=-2k (innen = -k)", -2 * kk), ("w=2k+2 (aussen = +k)", 2 * kk + 2)):
    val = sp.simplify(FL.subs(w, wv))
    print(f"   {lab}: Flaeche^2 = {sp.factor(val)}; Casimir j(j+1) = {sp.factor(sp.simplify(jj*(jj+1)))}; Differenz = {sp.factor(sp.simplify(val - jj*(jj+1)))}")
print("  Zusatz H480-Exponenten fuer w=0: innen k, aussen -(k+2)  (Schub-Raten -k/+k nur fuer die innen-Seite; die aussen-Rate -(k+2) ist nicht +-k);")
print("  w=2: innen k+2, aussen -k;  w=1: innen k+1, aussen -(k+1): Raten +-(k+1) (Zylinderfrequenz H370), also nicht +-k.")
for lab, wv in (("w=0", 0), ("w=1", 1), ("w=2", 2)):
    print(f"   {lab}: innen {sp.simplify(kk + wv)}, aussen {sp.simplify(-(kk + 2 - wv))}; Differenz innen+aussen = {sp.simplify(kk + wv - (kk + 2 - wv))}; Flaeche^2 = {sp.factor(sp.simplify(FL.subs(w, wv)))}")

# ============================================================ K5
print("\n" + "=" * 100 + "\nK5: Kontrolle\n" + "=" * 100)
b2 = zaehl_mp([2] * KMAX)[2]; b3 = zaehl_mp([k + 1 for k in range(1, KMAX + 1)])[2]
print(f"  N = 2: beta = {float(b2):.7f}; |beta - 0.5494056| = {abs(float(b2) - 0.5494056):.2e}; < 1e-6: {abs(float(b2) - 0.5494056) < 1e-6}")
print(f"  N = 2j+1 = k+1: beta = {float(b3):.7f}; |beta - 0.6044682| = {abs(float(b3) - 0.6044682):.2e}; < 1e-6: {abs(float(b3) - 0.6044682) < 1e-6}")
print(f"\nLaufzeit {time.time() - T0:.1f} s\nEnde k716.")
