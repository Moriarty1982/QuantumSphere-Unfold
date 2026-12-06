"""k732 (Test H501): Schliesst eine Bedingung des Bestands die zwei symmetrischen Kopplungen aus?  Rechenteil K0-K4 gemaess Vorab_H501.md, OHNE Urteil.
Aufruf aus diesem Ordner: python3 k732_gsym_ausschluss_h501.py > k732_out.txt
Bausteine: k525_modell (relativer Pfad wie k731); Gruppenaufbau (Ortsgruppe, Zuordnungen Z00-Z11) wie k731/k475 von Hand uebernommen.
sympy: exakte Rechnung (K0 Eigenbasis, K1, K2, K3); numpy: Zahlen und K4.
"""
import math, os, sys, itertools
import numpy as np
import sympy as sp
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as km

np.set_printoptions(linewidth=200, precision=6, suppress=False)
deg, rad = np.degrees, np.radians
P0 = km.P0; PHI = P0["phi"]; ME, MMU, MTAU = P0["me"], P0["mmu"], P0["mtau"]
R2, R3 = math.sqrt(2), math.sqrt(3)
HS = lambda A, B: np.trace(A.conj().T @ B)
nrm = lambda A: math.sqrt(abs(HS(A, A)))
def banner(s): print("\n" + "=" * 118 + "\n" + s + "\n" + "=" * 118, flush=True)
print("=" * 118); print("H501 (k732)  Schliesst eine Bedingung des Bestands G_sym aus?  K0-K4 (Rechenteil, ohne Urteil)"); print("=" * 118)
SG = {"s12": 0.0064, "s13": 0.00056, "s23": 0.017}
MEAS = {"s12": 0.3036, "s13": 0.02248, "s23": 0.470}
DCP_MEAS, DCP_LO, DCP_HI = 212.0, 41.0, 26.0     # 212 +26 -41 (k257/H126, wie k729)

# ------------------------------------------------------------------ numerische Bausteine (wie k731)
Tn = km.T.astype(complex); T2n = Tn @ Tn
KAP = 2.0 / 3.0 * 6 * math.sqrt(2 / 3) * math.sin(PHI / 2); A_ = math.radians(-30.0) - PHI / 2
P1 = KAP * (math.cos(A_) * km.E1 + math.sin(A_) * km.E2)
UN = km.eig_sorted(km.Nhat(math.pi / 6 - PHI, 1, 2.0 / 3.0))[1]
def mix_from_M(M): Ue = km.eig_sorted(M)[1]; return km.angles(Ue.conj().T @ UN)
def jm(a, b):
    M = np.zeros((3, 3), complex); M[a, b] = 1j; M[b, a] = -1j; return M
J01, J12, J02 = jm(0, 1), jm(1, 2), jm(0, 2); JA = [J01, J12, J02]
symb = []
for i in range(3):
    for j in range(i + 1, 3):
        M = np.zeros((3, 3), complex); M[i, j] = M[j, i] = 1; symb.append(M)
for dvec in ([1, -1, 0], [1, 1, -2]): symb.append(np.diag(np.array(dvec, float)).astype(complex))
circ_s = Tn + T2n; circ_a = 1j * (Tn - T2n)
Q = []
for m in [circ_s / nrm(circ_s)] + [m / nrm(m) for m in symb]:
    v = m.copy()
    for q in Q: v = v - HS(q, v) * q
    if nrm(v) > 1e-10: Q.append(v / nrm(v))
GSYM = Q[1:]; GANTI = [km.E1, km.E2]

# ------------------------------------------------------------------ Gruppe, Zuordnungen (wie k731)
def act(gm, K, M): return gm @ (np.conj(M) if K else M) @ gm.T
fam = [km.T, km.T @ km.T, -km.T, -km.T @ km.T]
G_s = []
for perm in itertools.permutations(range(3)):
    for sg in itertools.product((1, -1), repeat=3):
        if sg[0] == -1: continue
        gm = np.zeros((3, 3))
        for i, pi in enumerate(perm): gm[pi, i] = sg[i]
        for K in (False, True):
            if any(np.allclose(act(gm, K, km.T), F_) for F_ in fam): G_s.append((gm, K))
def rep_e(gm, K):
    Mx = np.zeros((3, 3))
    for j, Jb in enumerate(JA):
        Y = act(gm, K, Jb)
        Mx[:, j] = np.linalg.lstsq(np.array([Jx.imag.ravel() for Jx in JA]).T, Y.imag.ravel(), rcond=None)[0]
    return Mx
REPS = [(gm, K, rep_e(gm, K)) for gm, K in G_s]
same = lambda A, B: np.allclose(A, B, atol=1e-12)
def order(Mx):
    P_ = np.eye(3)
    for n in range(1, 7):
        P_ = P_ @ Mx
        if same(P_, np.eye(3)): return n
pairs = []
for (gt, Kt, Mt) in REPS:
    if order(Mt) != 3: continue
    for (gs, Ks, Ms) in REPS:
        if order(Ms) == 2 and same(Ms @ Mt @ Ms, Mt @ Mt): pairs.append(((gt, Kt, Mt), (gs, Ks, Ms)))
Sc = np.zeros((3, 3)); Rr = np.zeros((3, 3))
for k in range(3): Sc[(k + 1) % 3, k] = 1; Rr[(-k) % 3, k] = 1
Dd = np.array([[1, -1, 0], [1, 1, -2]], float).T; Dd[:, 0] /= np.linalg.norm(Dd[:, 0]); Dd[:, 1] /= np.linalg.norm(Dd[:, 1])
ocopies = lambda d: np.array([math.cos(d + 2 * math.pi * k / 3) for k in range(3)])
do_exact = ocopies(math.pi / 6 - PHI) - ocopies(math.pi / 6)
Z = 1
(gt, Kt, Mt_), (gs, Ks, Ms_) = pairs[Z]

# ------------------------------------------------------------------ exakter aequivarianter Raum fuer Z01 (sympy, Gauss-rationale Basis wie k731)
isp = sp.I
def Es(i, j): M = sp.zeros(3, 3); M[i, j] = 1; return M
Ts = sp.Matrix([[0, 0, 1], [-1, 0, 0], [0, -1, 0]])
b_anti = [isp * (-Es(0, 1) + Es(1, 0) + Es(1, 2) - Es(2, 1)), isp * (Es(0, 1) - Es(1, 0) + Es(1, 2) - Es(2, 1) - 2 * Es(0, 2) + 2 * Es(2, 0))]
S01, S12, S02 = Es(0, 1) + Es(1, 0), Es(1, 2) + Es(2, 1), Es(0, 2) + Es(2, 0)
cs_sp = Ts + Ts.T
sym5 = [S01, S12, S02, sp.diag(1, -1, 0), sp.diag(1, 1, -2)]
hsr = lambda A, B: sum(A[i, j] * B[i, j] for i in range(3) for j in range(3))
cvec = sp.Matrix([hsr(cs_sp, m) for m in sym5])
b_gsym = [sum((a[i] * sym5[i] for i in range(5)), sp.zeros(3, 3)) for a in cvec.T.nullspace()]
assert len(b_gsym) == 4
def vecm(M): return sp.Matrix([sp.re(M[i, j]) for i in range(3) for j in range(3)] + [sp.im(M[i, j]) for i in range(3) for j in range(3)])
def actsp(g, K, M):
    g = sp.Matrix(g.astype(int).tolist()); return g * (M.conjugate() if K else M) * g.T
def repsp(g, K, basis):
    Bm = sp.Matrix.hstack(*[vecm(b) for b in basis]); pinv = (Bm.T * Bm).inv() * Bm.T
    cols = []
    for b in basis:
        y = vecm(actsp(g, K, b)); c = pinv * y
        assert sp.simplify(Bm * c - y) == sp.zeros(18, 1)
        cols.append(c)
    return sp.Matrix.hstack(*cols)
Scs, Rrs = sp.Matrix(Sc.astype(int).tolist()), sp.Matrix(Rr.astype(int).tolist())
Dsp = sp.Matrix([[1, 1], [-1, 1], [0, -2]]); pinvD = (Dsp.T * Dsp).inv() * Dsp.T
Sds, Rds = pinvD * Scs * Dsp, pinvD * Rrs * Dsp          # Dublett in Koordinaten w (o_perp = Dsp w)
def homsp(Mt, Ms):
    n, m = Mt.shape[0], Sds.shape[0]; L = sp.Matrix(n, m, lambda i, j: sp.Symbol(f"l{i}_{j}"))
    eqs = list(L * Sds - Mt * L) + list(L * Rds - Ms * L)
    unk = list(L); Am = sp.Matrix([[sp.diff(e, u) for u in unk] for e in eqs])
    out = []
    for v in Am.nullspace(): out.append(sp.Matrix(n, m, list(v)))
    return out
def op_of(Lm, basis, w):       # Operator L(w) = sum_j (Lm w)_j basis_j
    c = Lm * w; return sum((c[j] * basis[j] for j in range(len(basis))), sp.zeros(3, 3))
HA = homsp(repsp(gt, Kt, b_anti), repsp(gs, Ks, b_anti)); HG = homsp(repsp(gt, Kt, b_gsym), repsp(gs, Ks, b_gsym))
assert len(HA) == 1 and len(HG) == 2
W1, W2 = sp.Matrix([1, 0]), sp.Matrix([0, 1])        # w-Koordinaten (Dsp-Basis); ON-Koordinaten u: w = (u1/sqrt2, u2/sqrt6)
def Lop3(i):                   # i = 0: L_anti(exakt, unnormiert), 1,2: Basis von Hom(D -> G_sym) (unnormiert)
    Lm, bas = (HA[0], b_anti) if i == 0 else (HG[i - 1], b_gsym)
    return [op_of(Lm, bas, W1), op_of(Lm, bas, W2)]       # (L(w=e1), L(w=e2))
EX = [Lop3(i) for i in range(3)]
def npm(M): return np.array(M.evalf(30).tolist(), dtype=complex)
# ON-Koordinaten u: Vektoren u1 <-> w=(1/sqrt2,0), u2 <-> w=(0,1/sqrt6)
S2n, S6n = 1 / R2, 1 / math.sqrt(6)
def LON(i):  return [npm(EX[i][0]) * S2n, npm(EX[i][1]) * S6n]      # (L(u=e1), L(u=e2)) numerisch

# ------------------------------------------------------------------ Eigenbasis von n.L (Basis D), Condon-Shortley-Phasen
Dm = np.diag([1.0, -1.0, 1.0]).astype(complex)
eps3 = np.zeros((3, 3, 3))
for a_, b_, c_ in ((0, 1, 2), (1, 2, 0), (2, 0, 1)): eps3[a_, b_, c_] = 1; eps3[a_, c_, b_] = -1
Lk = [-1j * eps3[k] for k in range(3)]
nhat = np.ones(3) / R3
e1v = np.array([1, -1, 0]) / R2; e2v = np.cross(nhat, e1v)           # e1 x e2 = n  (rechtshaendig)
Lx_, Ly_, Ln_ = [sum(v[k] * Lk[k] for k in range(3)) for v in (e1v, e2v, nhat)]
Lp_, Lm_ = Lx_ + 1j * Ly_, Lx_ - 1j * Ly_
v0 = nhat.astype(complex); vp = Lp_ @ v0 / R2; vm = Lm_ @ v0 / R2    # |0>, |+1>, |-1> (CS: L+- |0> = sqrt2 |+-1>)
VB = np.array([v0, vp, vm]).T                                       # Spalten m = 0, +1, -1
UN_O = Dm @ Ln_ @ Dm                                                # n.L in der Original-(k525-)Basis; = circ_a/sqrt3 (exakt, siehe K0)
def eb(M): return VB.conj().T @ (Dm @ M @ Dm) @ VB                  # Matrix der Original-Basis -> Eigenbasis (m = 0, +1, -1)
def abc(A):
    B = eb(A); rest = B.copy(); rest[1, 0] = rest[0, 2] = rest[2, 1] = 0
    return B[1, 0], B[0, 2], B[2, 1], np.abs(rest).max()            # a = <+|A|0>, b = <0|A|->, c = <-|A|+>, Rest ausserhalb

# kanonische Basis (exakt: EX0, EX1-2EX2, EX1+EX2), normiert ||L(e_k)|| = 2 (ON-Koordinaten u)
EXc = {"S": EX[0], "T": [EX[1][k] - 2 * EX[2][k] for k in range(2)], "C": [EX[1][k] + EX[2][k] for k in range(2)]}
def LNc(key, sign=1.0):
    A = [npm(EXc[key][0]) * S2n, npm(EXc[key][1]) * S6n]
    return [sign * 2 * a_ / nrm(a_) for a_ in A]
ucoord = Dd.T @ do_exact
LNS = LNc("S")
if nrm((2 / 3) * (ucoord[0] * LNS[0] + ucoord[1] * LNS[1]) - P1) > 1e-8: LNS = [-x for x in LNS]
LNT = LNc("T"); LNC = LNc("C")
if abc(LNT[0] + 1j * LNT[1])[0].real < 0: LNT = [-x for x in LNT]
if abc(LNC[0] + 1j * LNC[1])[2].imag < 0: LNC = [-x for x in LNC]
LBAS = {"S": LNS, "T": LNT, "C": LNC}
def Lval(Lpair, u): return u[0] * Lpair[0] + u[1] * Lpair[1]
def Lcomb(al, be, ga, u): return al * Lval(LNS, u) + be * Lval(LNT, u) + ga * Lval(LNC, u)
def mapgram(A, B): return sum(HS(A[k], B[k]) for k in range(2)).real / 2

# ================================================================== K0
banner("K0  Kontrolle: Raum aus H500 (Z01), P0 = (2/3) L_anti(Delta o); Eigenbasis von n.L (Basis D, CS-Phasen)")
print(f"  Zuordnung Z01: Ortsgruppe {len(G_s)} Elemente, {len(pairs)} Zuordnungen; Z01: Kt (Ordnung-3-Element) antilinear = {Kt}, Ks (Spiegel) antilinear = {Ks}")
print(f"  exakter aequivarianter Raum Hom(D -> G_anti) = {len(HA)}, Hom(D -> G_sym) = {len(HG)} (sympy); Dimension gesamt {len(HA)+len(HG)}  (H500: 3 = 1 + 2)")
print(f"  P0: ||(2/3) L_anti(Delta o) - P0|| = {nrm((2/3)*Lval(LNS, ucoord) - P1):.2e}   (P0 = km-Formel; Delta o in ON-Koordinaten u = Dd^T Delta o = {ucoord})")
print(f"  Isotropie ||L(e_k)|| = 2: S {[round(nrm(x),12) for x in LNS]}, T {[round(nrm(x),12) for x in LNT]}, C {[round(nrm(x),12) for x in LNC]}; Gram der Abbildungen (S,T,C): " +
      str([[round(mapgram(LBAS[a], LBAS[b]), 12) for b in "STC"] for a in "STC"]))
print(f"  U = n.L in der Original-Basis (D n.L D) minus circ_a/sqrt3 = i(T - T^2)/sqrt3: {nrm(UN_O - circ_a/R3):.1e}; Eigenwerte {np.round(np.linalg.eigvalsh(UN_O),12)}")
print(f"  Eigenbasis: |0> = n = (1,1,1)/sqrt3, |+1> = L+|0>/sqrt2, |-1> = L-|0>/sqrt2 (L+- = e1.L +- i e2.L, e1 = (1,-1,0)/sqrt2, e2 = n x e1; Basis D); Orthonormalitaet {np.abs(VB.conj().T@VB-np.eye(3)).max():.1e}; |-1> = -conj|+1>: {np.abs(vm+np.conj(vp)).max():.1e}")
print("  Komplexe Kombination A(u+) = L(e1) + i L(e2) (u+ = u1 + i u2 in den ON-Koordinaten u = Dd^T o; e1 ~ (1,-1,0), e2 ~ (1,1,-2)); Klasse-1-Operator A = a|+><0| + b|0><-| + c|-><+|")
print("  (a = <+|A|0>, b = <0|A|->, c = <-|A|+>; Rest = groesster Eintrag ausserhalb dieser drei Positionen). L(e1) - i L(e2) = A^dagger (L hermitesch).")
print(f"  {'':8s} {'a':>22s} {'b':>22s} {'c':>22s} {'Rest':>9s}   Lesart")
LES = {"S": "a = b, c = 0: L+ (Strom, Vektor-Dublett L_x', L_y')", "T": "a = -b, c = 0: {n.L, L+} (Tensor-Dublett)", "C": "a = b = 0: |-><+| (L-^2-artig, Tensor-Dublett vom Gewicht 2)"}
for k, nm in (("S", "L_anti"), ("T", "L_1:=L_T"), ("C", "L_2:=L_C")):
    a, b, c, r = abc(LBAS[k][0] + 1j * LBAS[k][1]); f_ = lambda z: f"{z.real:+.6f}{z.imag:+.6f}i"
    print(f"  {nm:8s} {f_(a):>22s} {f_(b):>22s} {f_(c):>22s} {r:9.1e}   {LES[k]}")
print("  Die symmetrischen Kopplungen H500 (L1, L2 mit Drehung eta) liegen im Spann von L_T und L_C: die hier gewaehlten Linien sind die zwei Linien mit c = 0 (L_T) und a = b = 0 (L_C); beide HS-orthogonal (Gram oben).")
print("  Vorzeichen: L_anti so, dass P0 = (2/3) L_anti(Delta o); L_T so, dass Re a > 0; L_C so, dass Im c > 0 (Konventionen, ohne Bedeutung).")

# ================================================================== K1
banner("K1  Bedingung (A): i[L(u),L(v)] = f (u x v) U  und  i[U,L(u)] in Bild(L)   (sympy exakt, Basis S,T,C kanonisch-exakt)")
al, be, ga, fs = sp.symbols("alpha beta gamma f", real=True)
Jm = sp.Matrix(2, 2, lambda i, j: sp.Symbol(f"J{i}{j}", real=True))
Ut_ = isp * (Ts - Ts * Ts)                                          # i(T - T^2) = sqrt3 * U
com = lambda A, B: A * B - B * A
Lw = [al * EXc["S"][k] + be * EXc["T"][k] + ga * EXc["C"][k] for k in range(2)]   # L(w=e_k), w-Koordinaten (Dsp)
def polys(Mlist):
    out = []
    for M in Mlist:
        for i in range(3):
            for j in range(3):
                e = sp.expand(M[i, j]); out += [sp.expand(sp.re(e)), sp.expand(sp.im(e))]
    return list(dict.fromkeys([e for e in out if e != 0]))
EQ_A = polys([isp * com(Lw[0], Lw[1]) - fs * Ut_] + [isp * com(Ut_, Lw[j]) - sum((Jm[k, j] * Lw[k] for k in range(2)), sp.zeros(3, 3)) for j in range(2)])
print(f"  Gleichungen: i[L(w1),L(w2)] = f U~ (U~ = i(T-T^2) = sqrt3 n.L) und i[U~, L(w_j)] = sum_k J_kj L(w_k): {len(EQ_A)} reelle Polynomgleichungen in (alpha,beta,gamma,f,J00..J11) (L = alpha L_S + beta L_T + gamma L_C, w-Koordinaten, Skala der Linien beliebig)")
CH = [("alpha = 1", {al: 1}), ("alpha = 0, beta = 1", {al: 0, be: 1}), ("alpha = beta = 0, gamma = 1", {al: 0, be: 0, ga: 1})]
SOLS = {}
for nm, sub in CH:
    E = [sp.expand(e.subs(sub)) for e in EQ_A]; E = [e for e in E if e != 0]
    vs = [v for v in (be, ga, fs, *Jm) if v not in sub]
    sol = sp.solve(E, vs, dict=True)
    gb = sp.groebner(E, *vs, order="lex")
    SOLS[nm] = sol
    print(f"  Karte {nm}: reelle Loesungen {sol}")
    print(f"      Groebner-Basis (lex, {len(gb.exprs)} Polynome), nulldimensional: {gb.is_zero_dimensional}; Loesungszahl {len(sol)}")
print("  Projektive Geraden (alpha:beta:gamma), die (A) erfuellen: siehe Karten: (1:0:0), (0:1:0), (0:0:1) und keine weiteren (Karte alpha=1: nur beta=gamma=0; Karte alpha=0,beta=1: gamma=0 ist die Loesung (0:1:0); gamma != 0 dort ohne Loesung; Karte (0:0:1): Loesung)")
print("  Komplexe (alpha,beta,gamma) sind keine Kopplungen (L muss hermitesch bleiben, reelle Koeffizienten); die Rechnung ist ueber den Reellen gefuehrt.")
# Zahlen: f, J je Linie (ON-Koordinaten, ||L(e_k)|| = 2, U = n.L mit Eigenwerten 0, +-1)
def commON(Lp_): return 1j * (Lp_[0] @ Lp_[1] - Lp_[1] @ Lp_[0])
print(f"  Zahlen je Linie (ON-Koordinaten u, ||L(e_k)|| = 2, U = n.L (Eigenwerte 0,+-1)):")
for k, nm in (("S", "L_anti"), ("T", "L_T"), ("C", "L_C")):
    Lp_ = LBAS[k]; Qm = commON(Lp_); fON = HS(UN_O, Qm).real / HS(UN_O, UN_O).real
    resid = nrm(Qm - fON * UN_O)
    Jq = np.zeros((2, 2))
    for j in range(2):
        Rm = 1j * (UN_O @ Lp_[j] - Lp_[j] @ UN_O)
        for kk in range(2): Jq[kk, j] = HS(Lp_[kk], Rm).real / HS(Lp_[kk], Lp_[kk]).real
        assert nrm(Rm - sum(Jq[kk, j] * Lp_[kk] for kk in range(2))) < 1e-10
    print(f"    {nm:7s}: i[L(e1),L(e2)] = f U mit f = {fON:+.6f} (Rest {resid:.1e}); i[U,L(e_j)] = sum_k Jq_kj L(e_k), Jq = {np.round(Jq,6).tolist()} (Drehrate q = {abs(Jq[1,0]):.4f}); Vorzeichen f: {'+' if fON>0 else '-'}")
# Zusaetzlich: gemischte Punkte numerisch (Gegenprobe der Loesungsmenge): minimaler Rest ueber die Einheitskugel
def resid_A(x):
    al_, be_, ga_ = x / np.linalg.norm(x); Lp_ = [al_ * LNS[k] + be_ * LNT[k] + ga_ * LNC[k] for k in range(2)]
    Qm = commON(Lp_); fON = HS(UN_O, Qm).real / HS(UN_O, UN_O).real; r1 = nrm(Qm - fON * UN_O)
    Rs = []
    for j in range(2):
        Rm = 1j * (UN_O @ Lp_[j] - Lp_[j] @ UN_O)
        co = np.array([HS(Lp_[kk], Rm) for kk in range(2)]) / 4.0
        Rs.append(nrm(Rm - sum(co[kk].real * Lp_[kk] for kk in range(2))))
    return r1 + sum(Rs)
rng = np.random.default_rng(1)
best = []
for _ in range(60):
    r = least_squares(lambda x: [resid_A(x)], rng.normal(size=3), xtol=1e-14, ftol=1e-14)
    xx = r.x / np.linalg.norm(r.x); xx = xx * np.sign(xx[np.argmax(abs(xx))]); best.append((round(r.fun[0], 8), tuple(np.round(xx, 4))))
print("  Numerische Gegenprobe (60 Zufallsstarts, Minimierung des Gesamtrests ueber die Einheitskugel; Rest < 1e-6 nur an den Achsen): " + str(sorted(set((a, tuple(abs(np.array(b)))) for a, b in best if a < 1e-6))[:6]) + f"; kleinster Rest ausserhalb der Achsen (bei Start-Mischung): {min([a for a, b in best if max(abs(np.array(b))) < 0.99] or [float('nan')])}")
# Ueberlapp mit dem Tensorteil {n.L, b.L} aus H499 (b = B x n, D P D = B.L; hier fuer P = L_anti(u), u = e1, e2 und u = Delta o)
Ldot = lambda v: sum(v[k] * Lk[k] for k in range(3))
def H499_parts(P):
    B = np.array([np.trace(Lk[k] @ (Dm @ P @ Dm)).real / 2 for k in range(3)]); b = np.cross(B, nhat); Lb = Ldot(b)
    return Dm @ Lb @ Dm, Dm @ (Ln_ @ Lb + Lb @ Ln_) @ Dm          # Vektorteil b.L, Tensorteil {n.L, b.L} (Original-Basis)
cosf = lambda A, B: HS(A, B).real / (nrm(A) * nrm(B))
print("\n  Ueberlapp mit dem H499-Tensorteil {n.L, b.L} (b = B x n aus P = L_anti(u); Vektorteil b.L). b steht senkrecht auf B = Richtung von P, also ist die Abbildung u -> b(u).L eine Drehung von L_anti um 90 Grad im Dublett.")
print("  Je Abbildung u -> X(u) (X = Vektor- bzw. Tensorteil) wird X(e_j) in die Bilder L_Z(e_k) projiziert (Koeffizientenmatrix M_kj) und der Rest gemessen:")
def coefmat(Xs, Lpair):
    M = np.array([[HS(Lpair[k], Xs[j]).real / HS(Lpair[k], Lpair[k]).real for j in range(2)] for k in range(2)])
    rest = max(nrm(Xs[j] - sum(M[k, j] * Lpair[k] for k in range(2))) for j in range(2))
    return M, rest
XV, XT = [], []
for uu in (np.array([1.0, 0]), np.array([0, 1.0])):
    vec, ten = H499_parts(Lval(LNS, uu)); XV.append(vec); XT.append(ten)
for nm, Xs in (("Vektorteil b.L", XV), ("Tensorteil {n.L, b.L}", XT)):
    for k, zn in (("S", "L_anti"), ("T", "L_T"), ("C", "L_C")):
        M, rest = coefmat(Xs, LBAS[k])
        print(f"    {nm:22s} gegen {zn:7s}: M = {np.round(M,6).tolist()}, Rest ausserhalb des Bildes {rest:.2e}, ||X(e1)|| = {nrm(Xs[0]):.6f}")
print("    Lesart: Rest 0 mit M = Vielfaches einer Drehung (M^T M = c 1) heisst: die Abbildung u -> X(u) liegt im Raum der Linie (Dublett in der Linie). Die Linie, die den Tensorteil erzeugt, ist daran zu erkennen.")
print("    Erwartung der Vorab-Notiz (c = 0, |a| = |b| -> zwei Linien L+ und {n.L, L+}): eingetroffen fuer die Linien S und T, aber nicht vollstaendig: (A) laesst auch die Linie C (a = b = 0, c != 0) zu, die die Erwartung (c = 0) ausschloss.")

# ================================================================== K2
banner("K2  Prueffgleichung in Matrixform (H293/H295; Kantenbilder P_k = L(e_k), zyklisch, gemeinsames lambda)")
print("""  Quelle (lage_generationen_h293/Ergebnis, Vorab; H269): Algebra-Seite [sigma X_e, sigma X_f] = lambda c sigma (2G) X_g, c = Strukturkonstanten der Flavor-Algebra j_ab = i(E_ab - E_ba),
  (2G) := 'i' (eine Drehung), lambda > 0 gemeinsam fuer alle drei Relationen; Kantenstroeme Y_ab (a<b) tragen die Phase der gegenueberliegenden Kopie c; j_ab <-> sigma Y_ab.
  Matrixseite: die j_ab sind die Hermiteschen J_ab = i(E_ab - E_ba) (JA), es gilt i[J_e, J_f] = c_efg J_g (Strukturkonstanten c = -1 fuer die zyklische Ordnung (J01,J12,J02) -> hier unten ausgerechnet).
  Matrix-Analogie der Pruefgleichung: i[P_e, P_f] = lambda' P_g  (lambda' = +-lambda; das Vorzeichen s = +-1 haengt an der zyklischen Zuordnung Kopie <-> Kante, 'lambda > 0' heisst: s frei, lambda = |lambda'|).
  Kantenbilder: P_k := L(e_k) (e_k = k-te Kopie, projiziert auf Sigma = 0, w-Koordinaten pinvD e_k; Kante gegenueber der Kopie k).""")
print("  Strukturkonstanten: " + "; ".join(f"i[{n1},{n2}] = " + str([round((HS(Jx, 1j*(x@y-y@x))/2).real, 3) for Jx in JA]) + " (in J01,J12,J02)" for (n1, x), (n2, y) in [(("J01", J01), ("J12", J12)), (("J12", J12), ("J02", J02)), (("J02", J02), ("J01", J01))]))
wk = [pinvD * sp.Matrix([1 if i == k else 0 for i in range(3)]) for k in range(3)]
print(f"  w_k (exakt, Dsp-Koordinaten) = {[list(w) for w in wk]}; Summe = {list(sum(wk, sp.zeros(2,1)))} (Sigma-Null: P_0+P_1+P_2 = 0)")
# numerische Pruefung L_anti
pD = np.array(pinvD.tolist(), float); uk = [np.diag([R2, math.sqrt(6)]) @ pD[:, :] @ np.eye(3)[:, k] for k in range(3)]
cm = lambda A, B: A @ B - B @ A
def lam_fit(Pk, rhs=None):
    out = []
    for (a_, b_, c_) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        Qm = 1j * cm(Pk[a_], Pk[b_]); R_ = Pk[c_] if rhs is None else rhs(Pk[c_])
        lam = HS(R_, Qm).real / HS(R_, R_).real if nrm(R_) > 1e-14 else float('nan')
        out.append((lam, nrm(Qm - lam * R_) if nrm(R_) > 1e-14 else nrm(Qm)))
    return out
print("  (A) Ohne Singlet-Anhang: P_k = L_Z(e_k) mit Sigma P_k = 0:")
for k, nm in (("S", "L_anti"), ("T", "L_T"), ("C", "L_C")):
    Pk = [Lval(LBAS[k], u) for u in uk]
    fl = lam_fit(Pk)
    print(f"    {nm:7s}: |sum P_k| = {nrm(sum(Pk)):.1e}; i[P0,P1] - i[P1,P2] = {nrm(1j*cm(Pk[0],Pk[1])-1j*cm(Pk[1],Pk[2])):.1e}; bestes lambda' und Rest je Relation: " + "; ".join(f"{l:+.4f} / {r:.3e}" for l, r in fl) + f"   (Rest relativ zu ||i[P0,P1]||: {max(r for l,r in fl)/nrm(1j*cm(Pk[0],Pk[1])):.3f})")
print("  -> Fuer jede lineare Kopplung auf dem Dublett gilt P_0 + P_1 + P_2 = 0, also i[P_0,P_1] = i[P_1,P_2] = i[P_2,P_0] =: Q.  Die drei Relationen i[P_e,P_f] = lambda' P_g verlangen dann Q = lambda' P_0 = lambda' P_1 = lambda' P_2, also P_0 = P_1 = P_2 = 0.")
print("     Die Pruefgleichung hat auf dem Dublett allein keine nichttriviale Loesung; auch L_anti erfuellt sie in dieser Form NICHT. Uebersetzung (A) zaehlt nicht (Vorab: 'erfuellt L_anti sie nicht, wird das berichtet und K2 zaehlt nicht').")
# (B) mit Singlet-Anhang: P_k = L(e_k) + m U~ (Singlet Sigma o_k  -> invariante Umlauf-Richtung U~ = i(T-T^2)); 'ganze Kopie' e_k statt projiziert
print("  (B) Mit Singlet-Anhang (Wahl): die Kopien-Amplitude e_k (nicht projiziert) hat den Singlet-Anteil (1/3)(1,1,1); der invariante Umlauf U~ = i(T-T^2) = sqrt3 n.L ist die einzige Zirkulante in G (H500: Hom(Singlet -> Herm0) enthaelt sie).")
print("      Ansatz P_k = L(e_k) + m U~, m reell frei (eine zusaetzliche Setzung: Singlet -> U~ mit Staerke m). (2G) <-> i (Matrix-i) ist die Hauptuebersetzung; (C) unten mit (2G) <-> ad(U).")
mm, lm = sp.symbols("m lambda_", real=True)
Pk_s = [sum((wk[k][j] * Lw[j] for j in range(2)), sp.zeros(3, 3)) + mm * Ut_ for k in range(3)]
def eqs_B(rhs_type):
    M = []
    for (a_, b_, c_) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        if rhs_type == "i":   M.append(isp * com(Pk_s[a_], Pk_s[b_]) - lm * Pk_s[c_])
        else:                 M.append(com(Pk_s[a_], Pk_s[b_]) - lm * com(Ut_, Pk_s[c_]))
    return polys(M)
def charts_solve(E_all, vars4, extra):
    res = []
    names = ["alpha", "beta", "gamma", "m"]
    pos = {"alpha": al, "beta": be, "gamma": ga, "m": mm}
    for ci in range(len(vars4)):
        sub = {vars4[j]: 0 for j in range(ci)}; sub[vars4[ci]] = 1
        E = [sp.expand(e.subs(sub)) for e in E_all]; E = [e for e in E if e != 0]
        vs = [v for v in vars4[ci + 1:]] + extra
        sol = sp.solve(E, vs, dict=True) if vs else ([{}] if all(e == 0 for e in E) else [])
        res.append((sub, vs, sol))
    return res
def show_sol(res, label):
    for sub, vs, sol in res:
        d = ", ".join(f"{k} = {v}" for k, v in sub.items())
        print(f"      Karte {d}: " + (str(sol) if sol else "keine Loesung"))
print("  (B-i) i[P_e,P_f] = lambda' P_g, zyklisch, P_k = L(e_k) + m U~:  (alpha, beta, gamma, m) projektiv, lambda' frei  (exakt, sympy, reelle Loesungen)")
E_Bi = eqs_B("i")
RES_Bi = charts_solve(E_Bi, [al, be, ga, mm], [lm])
show_sol(RES_Bi, "B-i")
print("  (B-ad) [P_e,P_f] = lambda' [U~, P_g] (Uebersetzung (2G) <-> ad U~), P_k = L(e_k) + m U~:")
E_Bad = eqs_B("ad")
RES_Bad = charts_solve(E_Bad, [al, be, ga, mm], [lm])
show_sol(RES_Bad, "B-ad")
# numerische Gegenprobe zu (B): Anpassung (m, lambda') an die normierten Linien (||L(e_k)|| = 2, U = n.L mit Eigenwerten 0,+-1)
print("  Numerische Kontrolle (B-i) je Linie (Python, ohne sympy; P_k = L_Z(u_k) + m_n U mit U = n.L, u_k = ON-Koordinaten der Kopie k):")
SOLB = {}
for k, nm in (("S", "L_anti"), ("T", "L_T"), ("C", "L_C")):
    # alle Loesungen mit Rest < 1e-12 einsammeln
    found = []
    for m0 in np.linspace(-2, 2, 9):
        for l0 in np.linspace(-4, 4, 9):
            def resB(x, k=k):
                Pk = [Lval(LBAS[k], u) + x[0] * UN_O for u in uk]; r = []
                for (a_, b_, c_) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
                    d = 1j * cm(Pk[a_], Pk[b_]) - x[1] * Pk[c_]; r += list(d.real.ravel()) + list(d.imag.ravel())
                return r
            rr = least_squares(resB, [m0, l0], xtol=1e-15, ftol=1e-15, gtol=1e-15)
            if rr.cost < 1e-24 and not any(abs(rr.x[0]-f_[0]) < 1e-7 and abs(rr.x[1]-f_[1]) < 1e-7 for f_ in found): found.append(tuple(rr.x))
    SOLB[k] = found
    print(f"    {nm:7s}: Loesungen (m_n, lambda') mit Rest < 1e-12: " + ", ".join(f"({m_:+.6f}, {l_:+.6f})" for m_, l_ in sorted(found)))
# Zusammenhang mit den echten Kanten fuer L_anti
Pk_true = [math.sqrt(2) * JA[e] for e in (1, 2, 0)]     # Kopie 0 <-> J12, 1 <-> J02, 2 <-> J01 (Kante gegenueber)
mS = [m_ for m_, l_ in SOLB["S"] if l_ < 0]
if mS: print(f"    L_anti-Zweig lambda' < 0: ||(L_anti(u_k) + m_n U) - sqrt2 J_(gegenueberliegende Kante)|| = {max(nrm(Lval(LBAS['S'], uk[k]) + mS[0]*UN_O - Pk_true[k]) for k in range(3)):.2e}  (m_n = {mS[0]:+.6f}); also P_k = sqrt2 j_(Kante k), i[P_e,P_f] = -sqrt2 P_g (c = -1 der Strukturkonstanten, lambda = sqrt2 > 0, eigentliche Prueffgleichung mit Matrix-i).")
print("""  Zusammenfassung K2: (A) (nur Dublett) hat fuer keine Kopplung (auch nicht fuer L_anti) eine Loesung (Sigma P_k = 0). (B-i) (Singlet-Anhang m U~, (2G) <-> Matrix-i) wird von genau den drei Linien S, T, C
  erfuellt (je mit eindeutigem m bis auf das Paar (m, lambda') <-> (-m, -lambda')); alle Mischungen (alpha,beta,gamma) mit zwei oder drei Komponenten haben dort nur lambda' = 0 (vertauschende P_k, lambda > 0 verletzt)
  oder keine Loesung. (B-ad) ((2G) <-> ad U~) wird von keiner Linie mit lambda' != 0 erfuellt, auch nicht von L_anti: zaehlt nicht.""")

# ================================================================== K3
banner("K3  Zeitumkehr: komplexe Konjugation K von M (H497 D4), Aequivarianz, C (theta -> -theta, H455) auf den Kopien")
print("  (i) K: M -> conj(M).  Die Basis k525 (Original) hat T reell und die J_ab imaginaer antisymmetrisch; die Basis D = diag(1,-1,1) ist reell (D conj(M) D = conj(D M D)): K ist in beiden Basen dieselbe Abbildung (komplexe Konjugation der Matrixeintraege).")
print("      In der Eigenbasis von n.L (CS-Phasen, |-1> = -conj|+1>, |0> reell) vertauscht conj die Zustaende m <-> -m (conj(U) = -U); die Klasse-1-Operatoren A (Z3-Ladung 1) gehen in conj(A) mit Ladung -1 ueber.")
KL = {}
for k, nm in (("S", "L_anti"), ("T", "L_T"), ("C", "L_C")):
    Lp_ = LBAS[k]; sg_ = [np.sign(HS(Lp_[j], np.conj(Lp_[j])).real / 4) for j in range(2)]
    res = [nrm(np.conj(Lp_[j]) - sg_[j] * Lp_[j]) for j in range(2)]
    KL[k] = sg_[0]
    print(f"      conj(L_{nm[2:] if k!='S' else 'anti'}(u)) = {int(sg_[0]):+d} * L(u)  (Rest {max(res):.1e}); in Basis D: conj(D L D) = {int(sg_[0]):+d} D L D (Rest {max(nrm(np.conj(Dm@Lp_[j]@Dm) - sg_[j]*(Dm@Lp_[j]@Dm)) for j in range(2)):.1e}); fuer A(u+) = L(e1) + iL(e2) folgt conj(A) = {int(sg_[0]):+d} * A^dagger (Klasse -1)")
print("      Also: unter K allein (Kopien-Amplituden o_k reell, K wirkt nicht auf sie) ist L_anti ungerade (P -> -P, wie H497 D4), L_T und L_C gerade (P -> +P).  D4 laesst offen, wie K auf den Kopien wirkt.")
# (ii) Zuordnung Z01: Elemente
print("\n  (ii) Antilineare Elemente: die Ortsgruppe hat 12 Elemente, davon 6 mit K. Die Zuordnung Z01 (S3 -> Ortsgruppe, Bild 6 Elemente) enthaelt:")
Sd_on = Dd.T @ Sc @ Dd; Rd_on = Dd.T @ Rr @ Dd
print(f"      Ortsgruppe: mit K {sum(1 for g_, K_ in G_s if K_)}, ohne K {sum(1 for g_, K_ in G_s if not K_)}; reine Konjugation (g = 1, K) in der Ortsgruppe: {any(np.allclose(g_, np.eye(3)) and K_ for g_, K_ in G_s)}")
elem = []   # S3-Elemente als (Name, u-Matrix, Herm-Wirkung (g,K))
def hermact(gm, Km, M): return act(gm, Km, M)
S3_el = [("1", np.eye(2), (np.eye(3), False)),
         ("S", Sd_on, (gt, Kt)), ("S^2", Sd_on @ Sd_on, (gt @ gt if not Kt else gt @ gt.conj(), False if not Kt else False)),
         ("R", Rd_on, (gs, Ks)), ("R S", Rd_on @ Sd_on, None), ("R S^2", Rd_on @ Sd_on @ Sd_on, None)]
def herm_of(Mu, ref):   # Herm-Wirkung als Funktion: finde durch Aequivarianz (alle drei Linien): Rest der Gleichung L(Mu u) = act(g,K,L(u))
    return None
def equiv_res(Mu, gm, Km):
    r = 0
    for k in "STC":
        for j in range(2):
            u = np.eye(2)[:, j]
            r = max(r, nrm(Lval(LBAS[k], Mu @ u) - act(gm, Km, Lval(LBAS[k], u))))
    return r
# S^2 = Zuordnung (gt^2, K^2)
gt2 = gt @ gt; gs_s = gs @ gt; gs_s2 = gs @ gt2
S3_el = [("1", np.eye(2), np.eye(3), False), ("S", Sd_on, gt, Kt), ("S^2", Sd_on @ Sd_on, gt2, False),
         ("R", Rd_on, gs, Ks), ("R S", Rd_on @ Sd_on, gs @ gt, Ks), ("R S^2", Rd_on @ Sd_on @ Sd_on, gs @ gt2, Ks)]
print("      Aequivarianz L_Z(q u) = act(g_q, K_q, L_Z(u)) fuer die sechs Elemente q der Kopien-S3 (Zuordnung Z01), Rest je Kopplung (S, T, C):")
for nm, Mu, gm, Km in S3_el:
    print(f"        q = {nm:5s}: Herm-Wirkung g = {np.round(gm).astype(int).tolist()}, K = {Km}: Reste S/T/C = " + "/".join(f"{max(nrm(Lval(LBAS[k], Mu @ np.eye(2)[:, j]) - act(gm, Km, Lval(LBAS[k], np.eye(2)[:, j]))) for j in range(2)):.1e}" for k in "STC"))
print("      (Die drei Spiegelungen R, RS, RS^2 haben die antilineare Wirkung K; die Drehungen 1, S, S^2 sind linear. Aequivarianz fuer alle drei Kopplungen ist dadurch schon erfuellt; das ist die Annahme von H500.)")
# (iii) C: theta -> -theta auf den Kopien
print("\n  (iii) C (H455: u(theta,q) -> u(-theta,q)) auf die Kopien: o_k(d) = cos(d + 2 pi k/3); C: d -> -d, o_k(-d) = cos(-d + 2 pi k/3) = o_{-k}(d)")
dd_ = 0.37
print(f"      Probe: o(-d) - R o(d) = {np.abs(ocopies(-dd_) - Rr @ ocopies(dd_)).max():.1e} (R: k -> -k, Rr = Spiegelung der Kopien-S3, die in Z01 mit Herm-Wirkung (g_s, K) gepaart ist).  Delta o(x) = o(pi/6 - x) - o(pi/6): C Delta o(x) = o(-pi/6 + x) - o(-pi/6) = R Delta o(x)  (Probe {np.abs(ocopies(-(math.pi/6-PHI)) - ocopies(-math.pi/6) - Rr@do_exact).max():.1e}).")
print("      Also wirkt C auf die Kopien-Amplituden als die Spiegelung R der S3 (x -> -x mit Umnummerierung k -> -k): C ist auf den Kopien KEIN neues Element, sondern ein Element der Kopien-S3, das in der Zuordnung Z01 schon eine Herm-Wirkung (g_s, K) hat.")
print("      Neu waere nur, auf der Herm-Seite C mit einer ZUSAETZLICHEN Zeitumkehr (reines K, Kopien-Wirkung q) zu paaren. Die Bestandsstellen dazu: H497 D4 (J_B = K auf M, ohne Aussage zu den Kopien), H455 (C auf u(theta,q); keine Aussage zu M).")
# Aequivarianz-Rest und Dimension fuer Paarung (q, eps): conj(L(u)) = eps L(q u)
c_sym = sp.symbols("c0 c1 c2", real=True)
def pair_dim(Mu, eps):
    rows = []
    for j in range(2):
        u = np.eye(2)[:, j]
        cols = [np.concatenate([(np.conj(Lval(LBAS[k], u)) - eps * Lval(LBAS[k], Mu @ u)).real.ravel(), (np.conj(Lval(LBAS[k], u)) - eps * Lval(LBAS[k], Mu @ u)).imag.ravel()]) for k in "STC"]
        rows.append(np.array(cols).T)
    Amat = np.vstack(rows)
    uu, ss, vt = np.linalg.svd(Amat); null = vt[np.sum(ss > 1e-9):]
    return len(null), null, ss
print("\n      Paarungen (q, eps): conj(L(u)) = eps * L(q u) fuer alle u, q in der Kopien-S3 (Dublett-Wirkung, ON-Koordinaten), eps = +-1. Dimension des Teilraums von (alpha,beta,gamma) (L = alpha L_S + beta L_T + gamma L_C):")
print(f"      {'q':6s} {'eps':>4s} | dim | Basis des Teilraums (alpha,beta,gamma)")
PAIRTAB = {}
for nm, Mu, gm, Km in S3_el:
    for eps in (1, -1):
        d, null, ss = pair_dim(Mu, eps); PAIRTAB[(nm, eps)] = d
        basis_str = "; ".join("(" + ", ".join(f"{x:+.4f}" for x in (v if abs(v).max() > 0 else v)) + ")" for v in null) if d else "-"
        print(f"      {nm:6s} {eps:+4d} | {d:3d} | {basis_str}")
print("      Zeilen q = 1: reine Zeitumkehr ohne Wirkung auf die Kopien (eps = -1: L_anti allein, dim 1; eps = +1: L_T, L_C, dim 2).")
print("      Zeilen q = R (Spiegelung, die C auf den Kopien wirkt): conj(L(u)) = +- L(R u): siehe Tabelle; q = RS, RS^2 sind konjugiert (gleiche Dimension).")
print(f"      Kleinster von Null verschiedener Singularwert in den Tabellenzeilen (Trennung vom Nullraum, Schwelle 1e-9): " + f"{min(min([x for x in pair_dim(Mu, e)[2] if x > 1e-9] or [9]) for _, Mu, _, _ in S3_el for e in (1,-1)):.4f}")

# ================================================================== K4
banner("K4  Mischung des vollen Modells mit P = (2/3) L(Delta o) fuer die Linien von K1 (Massenfit wie full_model/solve_charged); Abstand zur Messung in sigma")
def fit_masses(P, start):
    sq = np.sqrt(np.array((ME, MMU, MTAU))); tgt = sq / sq[2]
    f = lambda q: np.sort(abs(np.linalg.eigvalsh(km.Cmat(q[0], q[1]) + P)))
    res = lambda q: (f(q)[:2] / f(q)[2] - tgt[:2]) / tgt[:2]
    r = least_squares(res, start, xtol=1e-15, ftol=1e-15, gtol=1e-15)
    return r.x, np.max(abs(r.fun))
def mixP(P):
    best = None
    for st in ([1.0, km.START_D], [1.0, km.START_D + 0.3], [1.0, km.START_D - 0.3], [1.0, km.START_D + 0.6], [1.0, km.START_D - 0.6]):
        try: q, err = fit_masses(P, st)
        except Exception: continue
        if best is None or err < best[1]: best = (q, err)
        if err < 1e-9: break
    q, err = best
    if err > 1e-9: return None, q, err
    M = km.Cmat(q[0], q[1]) + P; return km.angles(mix_from_M(M) if False else (km.eig_sorted(M)[1].conj().T @ UN)), q, err
def sig(A):
    d = {k: (A[k] - MEAS[k]) / SG[k] for k in SG}
    dc = A["dcp"]; dcp_d = ((dc - DCP_MEAS) / DCP_HI) if dc >= DCP_MEAS else ((dc - DCP_MEAS) / DCP_LO)
    d["dcp"] = dcp_d; return d
def line_row(label, P):
    A, q, err = mixP(P)
    if A is None: print(f"  {label:34s}: kein Massenfit (Rest {err:.1e}); ||P|| = {nrm(P):.6f}"); return
    d = sig(A)
    print(f"  {label:34s}: s12 {A['s12']:.6f} s13 {A['s13']:.6f} s23 {A['s23']:.6f} dCP {A['dcp']:8.3f} | in sigma (Messung): s12 {d['s12']:+7.2f} s13 {d['s13']:+7.2f} s23 {d['s23']:+6.2f} dCP {d['dcp']:+6.2f} | ||P|| {nrm(P):.6f} rho {q[0]:.6f} de {deg(q[1])%360:.4f}")
    return A, d
print(f"  Messwerte: sin2 th12 {MEAS['s12']} +- {SG['s12']}, sin2 th13 {MEAS['s13']} +- {SG['s13']}, sin2 th23 {MEAS['s23']} +- {SG['s23']}; dCP {DCP_MEAS} (+{DCP_HI} / -{DCP_LO}) Grad. Register: 0.30405, 0.02180, 0.49449, 101.5 Grad.")
print(f"  Eingaben: P = (2/3) * L_Z(Delta o), Delta o = o(pi/6 - phi) - o(pi/6), phi = {PHI}, ||L(e_k)|| = 2 (wie H500); L_Z ueber die Linien S, T, C der Basis K0.")
Pref = (2 / 3) * Lval(LNS, ucoord)
line_row("Register (full_model)", P1); line_row("L_anti, +", Pref); line_row("L_anti, -", -Pref)
for k, nm in (("T", "L_T"), ("C", "L_C")):
    for sgn in (1, -1):
        line_row(f"{nm}, {'+' if sgn>0 else '-'}", sgn * (2 / 3) * Lval(LBAS[k], ucoord))
print("\n  Zum Vergleich die Basis L1, L2 aus k731/H500 (Hom(D->G_sym), unnormierte exakte Basis HG[0], HG[1], dann normiert ||L(e_k)|| = 2; Mischungen aus T und C):")
for i_, nm in ((1, "EX1"), (2, "EX2")):
    A_ = [npm(EX[i_][0]) * S2n, npm(EX[i_][1]) * S6n]; A_ = [2 * a_ / nrm(a_) for a_ in A_]
    cT = mapgram(A_, LNT) / 4; cC = mapgram(A_, LNC) / 4
    for sgn in (1, -1):
        line_row(f"{nm} (T {cT:+.3f}, C {cC:+.3f}), {'+' if sgn>0 else '-'}", sgn * (2 / 3) * Lval(A_, ucoord))
print("\n  Drehung eta in der Ebene (L_T, L_C): L_eta = cos(eta) L_T + sin(eta) L_C, P = (2/3) L_eta(Delta o); Abstaende in sigma (zur Einordnung, keine Linien von K1 ausser eta = 0, 90, 180, 270):")
for eta in range(0, 360, 30):
    Le = [math.cos(rad(eta)) * LNT[j] + math.sin(rad(eta)) * LNC[j] for j in range(2)]
    line_row(f"eta = {eta:3d}", (2 / 3) * Lval(Le, ucoord))
print("  Hinweis: Der Massenfit nimmt (rho, delta_e) frei (wie solve_charged); die Zahlen sind Verwendbarkeit des Ansatzes P = (2/3) L(Delta o) mit gesetzter Staerke, keine Anpassung an die Mischung. Rueckwaerts bestimmt, kein Eintrag in ein Urteil.")
