"""k735c (Nachtrag zu H504, zweite unabhaengige Rechnung; urspruenglich als k735 gelaufen und fuer den Nachtrag in k735c umbenannt): Legt eine Regel des Bestands fest, dass beide Sektoren im selben Rahmen stehen?  Rechenteil K0-K3 gemaess Vorab_H504.md, OHNE Urteil.
Aufruf aus diesem Ordner: python3 k735c_traeger_fassungen.py > k735c_out.txt 2> k735c_err.txt
Der Ordner liegt eine Ebene tiefer als beim urspruenglichen Lauf; nur der relative Pfad zu k732 wurde angepasst.
Bausteine (relative Pfade): k732 (gsym_ausschluss_h501): der Aufbau-Teil vor dem Abschnitt K0 wird unveraendert ausgefuehrt (Ausgabe unterdrueckt), liefert
  S, T, C (LBAS, EXc), Orts-/Kopien-Gruppe, Zuordnung Z01, Eigenbasis des Umlaufs; k525_modell (ueber k732).
sympy: exakte Rechnung (K0 exakt, K1, R6, Traegerraum, K3); numpy/scipy: Zahlen.
"""
import io, os, sys, math, itertools, contextlib
import numpy as np
import sympy as sp
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
K732 = os.path.join(HERE, "..", "..", "gsym_ausschluss_h501", "k732_gsym_ausschluss_h501.py")
_src = open(K732, encoding="utf-8").read()
_cut = _src.index("# ================================================================== K0")
NS = {"__file__": os.path.abspath(K732), "__name__": "k732_aufbau"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(_src[:_cut], K732, "exec"), NS)
(km, LBAS, Lval, UN, UN_O, VB, Dm, eb, abc, EXc, G_s, act, pairs, Z01) = (NS[k] for k in
    ("km", "LBAS", "Lval", "UN", "UN_O", "VB", "Dm", "eb", "abc", "EXc", "G_s", "act", "pairs", "Z"))
HS, nrm, PHI, P1, ucoord, Dd, Dsp, pinvD, Sc, Rr = (NS[k] for k in ("HS", "nrm", "PHI", "P1", "ucoord", "Dd", "Dsp", "pinvD", "Sc", "Rr"))
Sds, Rds, ocopies, do_exact, Tn, T2n, JA = (NS[k] for k in ("Sds", "Rds", "ocopies", "do_exact", "Tn", "T2n", "JA"))
(gt, Kt, _), (gs, Ks, _) = pairs[Z01]
deg, rad = np.degrees, np.radians
np.set_printoptions(linewidth=200, precision=6, suppress=False)
R2, R3 = math.sqrt(2), math.sqrt(3)
def banner(s): print("\n" + "=" * 118 + "\n" + s + "\n" + "=" * 118, flush=True)
print("=" * 118); print("H504 (k735)  Gemeinsamer Rahmen der Sektoren?  K0-K3 (Rechenteil, ohne Urteil)"); print("=" * 118)

# ------------------------------------------------------------------ gemeinsame Bausteine
ZN = "STC"
uvecs = [Dd.T @ np.eye(3)[k] for k in range(3)]               # ON-Koordinaten der Kopie k (e_k auf Sigma = 0 projiziert)
def jm(a, b):
    M = np.zeros((3, 3), complex); M[a, b] = 1j; M[b, a] = -1j; return M
def smm(a, b):
    M = np.zeros((3, 3), complex); M[a, b] = M[b, a] = 1; return M
def Pi(a):
    M = np.zeros((3, 3), complex); M[a, a] = 1; return M
opp = lambda k: tuple(i for i in range(3) if i != k)          # Kante gegenueber dem Ort k (a < b)
ZIRK = [np.eye(3, dtype=complex), Tn + T2n, 1j * (Tn - T2n)]  # Zirkulanten in der Original-Basis (km.T)
vec = lambda M: np.concatenate([np.asarray(M).real.ravel(), np.asarray(M).imag.ravel()])
def rest_rel(P, mats):
    B = np.array([vec(m) for m in mats]).T; y = vec(P)
    c, *_ = np.linalg.lstsq(B, y, rcond=None)
    return np.linalg.norm(y - B @ c) / np.linalg.norm(y), c
def mapgram(A, B): return sum(HS(A[k], B[k]) for k in range(2)).real / 2
SIGN_PAR = {}
for z in ZN:
    SIGN_PAR[z] = 1 if nrm(np.conj(LBAS[z][0]) - LBAS[z][0]) < 1e-12 else -1       # K-Paritaet: conj(L) = p L
Kpar = {"S": -1, "T": 1, "C": 1}

# exakte (sympy) Fassungen von S, T, C, normiert wie LBAS (||L(u=e_j)|| = 2, Vorzeichen wie numerisch)
def exON(key):
    A = [EXc[key][0] / sp.sqrt(2), EXc[key][1] / sp.sqrt(6)]
    out = [M * 2 / sp.sqrt(sp.simplify((M.H * M).trace())) for M in A]
    num = np.array(out[0].evalf(30).tolist(), dtype=complex)
    s = 1 if HS(LBAS[key][0], num).real > 0 else -1
    return [sp.simplify(s * M) for M in out]
EXL = {z: exON(z) for z in ZN}
for z in ZN:
    r = max(np.abs(np.array(EXL[z][j].evalf(30).tolist(), dtype=complex) - LBAS[z][j]).max() for j in range(2))
    print(f"  Aufbau: exakte Fassung L_{z} (sympy) gegen numerisches LBAS: max Abweichung {r:.1e}")
ddx = sp.Matrix([[1 / sp.sqrt(2), 1 / sp.sqrt(6)], [-1 / sp.sqrt(2), 1 / sp.sqrt(6)], [0, -2 / sp.sqrt(6)]])      # Dd exakt
def Lex(z, o):                                  # exakter Operator L_z(o), o in R^3 (Sigma-Anteil faellt weg)
    u = ddx.T * sp.Matrix(o)
    return sp.simplify(u[0] * EXL[z][0] + u[1] * EXL[z][1])
Ts = sp.Matrix([[0, 0, 1], [-1, 0, 0], [0, -1, 0]])
I_ = sp.I
def jsp(a, b):
    M = sp.zeros(3, 3); M[a, b] = I_; M[b, a] = -I_; return M
def ssp(a, b):
    M = sp.zeros(3, 3); M[a, b] = 1; M[b, a] = 1; return M
def Pisp(a):
    M = sp.zeros(3, 3); M[a, a] = 1; return M
ZIRKX = [sp.eye(3), Ts + Ts.T, I_ * (Ts - Ts.T)]
HSr = lambda A, B: sp.simplify(sp.re(sp.expand((A.H * B).trace())))
def gs_orth(mats):
    ortho = []
    for m in mats:
        v = m
        for b, nb in ortho: v = v - (HSr(b, v) / nb) * b
        v = v.applyfunc(sp.simplify)
        nv = HSr(v, v)
        if nv != 0: ortho.append((v, nv))
    return ortho
def exact_rest(P, mats):                        # relativer Rest (exakt) von P gegen den reellen Spann von mats
    orth = gs_orth(mats); pp = HSr(P, P)
    res = sp.simplify(pp - sum(HSr(b, P) ** 2 / nb for b, nb in orth))
    return sp.simplify(sp.sqrt(sp.simplify(res / pp)))
def qproj(M):                                   # Projektion auf das HS-Orthogonalkomplement der Zirkulanten {1, T+T^2, i(T-T^2)}
    out = M
    for z in ZIRKX: out = out - (HSr(z, M) / HSr(z, z)) * z
    return out.applyfunc(sp.simplify)
def spnum(M): return np.array(M.evalf(30).tolist(), dtype=complex)

# ================================================================== K0
banner("K0  Kontrolle: S, T, C (a, b, c in der Eigenbasis des Umlaufs) und P_k = L_S(e_k) (+ Umlauf-Anhang) = sqrt2 j_(Kante gegenueber k)")
EXACT_ABC = {"S": (2, 2, 0), "T": (2, -2, 0), "C": (0, 0, 2 * R2 * 1j)}
for k in ZN:
    a, b, c, r = abc(LBAS[k][0] + 1j * LBAS[k][1]); ea, eb_, ec = EXACT_ABC[k]
    print(f"  {k}: (a, b, c) = ({a:.6f}, {b:.6f}, {c:.6f}), Rest ausserhalb {r:.1e}; exakt ({ea}, {eb_}, {ec}): max Abweichung {max(abs(a-ea), abs(b-eb_), abs(c-ec)):.2e}")
print("  ||L_Z(e_j)|| (Soll 2): " + ", ".join(f"{z}: {[round(nrm(x), 12) for x in LBAS[z]]}" for z in ZN) + "; Gram (S,T,C): " +
      str([[round(mapgram(LBAS[a], LBAS[b]), 12) for b in ZN] for a in ZN]))
print(f"  P0: ||(2/3) L_S(Delta o) - P0(k732)|| = {nrm((2/3) * Lval(LBAS['S'], ucoord) - P1):.2e}; K-Paritaet (conj L = p L): " + ", ".join(f"{z}: {SIGN_PAR[z]:+d}" for z in ZN) + " (H501: S ungerade, T, C gerade)")
print(f"  Gruppe Z01: Kt (Dreierzyklus, antilinear) = {Kt}, Ks (Spiegel, antilinear) = {Ks}; gt = {np.round(gt).astype(int).tolist()}, gs = {np.round(gs).astype(int).tolist()}")
print(f"  U = n.L (Umlauf) = circ_a/sqrt3 = i(T - T^2)/sqrt3: Rest {nrm(UN_O - ZIRK[2] / R3):.1e};  i(T - T^2) = J01 + J12 + J02: Rest {nrm(ZIRK[2] - (jm(0,1) + jm(1,2) + jm(0,2))):.1e}")
print("\n  Kantenbilder P_k = L_Z(u_k) (u_k = ON-Koordinaten der Kopie k, Sigma P_k = 0); Anpassung P_k + m U = sigma sqrt2 j_ab (m frei, sigma = +-1), Rest je Kante (a,b):")
print(f"  Summe P_k (S, T, C): " + ", ".join(f"{nrm(sum(Lval(LBAS[z], u) for u in uvecs)):.1e}" for z in ZN))
EDGE_OF_COPY = {}
for k in range(3):
    Pk = Lval(LBAS["S"], uvecs[k]); row = []
    for (a, b) in ((0, 1), (1, 2), (0, 2)):
        for sg in (1, -1):
            # minimiere ||P_k + m U - sg sqrt2 j_ab|| ueber m (linear)
            m = HS(UN_O, sg * R2 * jm(a, b) - Pk).real / HS(UN_O, UN_O).real
            res = nrm(Pk + m * UN_O - sg * R2 * jm(a, b)); row.append(((a, b), sg, m, res))
    best = min(row, key=lambda r: r[3])
    EDGE_OF_COPY[k] = best[0]
    print(f"   Kopie {k}: " + "; ".join(f"j{r[0][0]}{r[0][1]}{'+' if r[1]>0 else '-'}: {r[3]:.1e}" for r in row) + f"  -> beste Kante {best[0]} (sigma = {best[1]:+d}, m = {best[2]:+.6f}); Kante gegenueber Ort {k} = {opp(k)}: {'ja' if best[0] == opp(k) else 'NEIN'}")
print(f"  m = sqrt(2/3) = {math.sqrt(2/3):.6f} (Soll); Kopie k <-> Kante gegenueber k fuer alle drei: {all(EDGE_OF_COPY[k] == opp(k) for k in range(3))}")
print("  Exakt (sympy): L_S(e_k) - sqrt2 qproj(j_opp(k)) (qproj = Abzug der Zirkulanten-Anteile 1, T+T^2, i(T-T^2)):")
for k in range(3):
    e_k = [1 if i == k else 0 for i in range(3)]
    print(f"   k = {k}, Kante {opp(k)}: Rest = {sp.simplify((Lex('S', e_k) - sp.sqrt(2) * qproj(jsp(*opp(k)))).norm())}   (L_S(e_k) liegt im Orthogonalkomplement der Zirkulanten: {[HSr(z, Lex('S', e_k)) for z in ZIRKX]})")

# ================================================================== K1
banner("K1  Lineare Ortsvertauschungen g_c (ohne K) mit theta -> -theta: g (C0(delta) + L_Z(u)) g^+ = C0(-delta) + e_Z L_Z(R_c u)")
g_list = [("R", gs, np.eye(2)), ("RS", gs @ gt, np.eye(2)), ("RS^2", gs @ gt @ gt, np.eye(2))]
Sd_ex = ddx.T * sp.Matrix(Sc.astype(int).tolist()) * ddx; Rd_ex = ddx.T * sp.Matrix(Rr.astype(int).tolist()) * ddx
Rc_ex = {"R": Rd_ex, "RS": Rd_ex * Sd_ex, "RS^2": Rd_ex * Sd_ex * Sd_ex}
for nm in Rc_ex: Rc_ex[nm] = Rc_ex[nm].applyfunc(sp.simplify)
print("  Orts-Elemente g_c = gs gt^n (signierte Permutationen, linear, ohne K) und Kopien-Matrizen R_c = Dd^T (Rr Sc^n) Dd (ON-Koordinaten, exakt):")
for nm, gm, _ in g_list:
    print(f"   {nm:5s}: g = {np.round(gm).astype(int).tolist()},  R_c = {Rc_ex[nm].tolist()},  g T g^T = {'T^2' if np.allclose(gm @ km.T @ gm.T, km.T @ km.T) else ('-T^2' if np.allclose(gm @ km.T @ gm.T, -km.T @ km.T) else '?')}")
rho_, dl_ = sp.symbols("rho delta", real=True)
C0 = lambda d: sp.eye(3) + rho_ / sp.sqrt(2) * (sp.exp(I_ * d) * Ts + sp.exp(-I_ * d) * Ts * Ts)
u1_, u2_ = sp.symbols("u1 u2", real=True)
print("  (a) Exakt (sympy), Zirkulant: g C0(delta) g^T - C0(-delta) = 0 ?  und (b) g L_Z(u) g^T - e_Z L_Z(R_c u) = 0 mit e_Z = K-Paritaet (S -1, T +1, C +1) fuer symbolisches u = (u1, u2); (c) Summe:")
E_Z = {}
for nm, gm, _ in g_list:
    gx = sp.Matrix(np.round(gm).astype(int).tolist())
    r_a = sp.simplify(gx * C0(dl_) * gx.T - C0(-dl_))
    out = []
    for z in ZN:
        Lu = lambda u: u[0] * EXL[z][0] + u[1] * EXL[z][1]
        u = sp.Matrix([u1_, u2_]); Ru = Rc_ex[nm] * u
        lhs = gx * Lu(u) * gx.T
        res = {e: sp.simplify((lhs - e * Lu(Ru)).norm()) for e in (1, -1)}
        ez = [e for e in (1, -1) if res[e] == 0]
        E_Z[(nm, z)] = ez
        tot = sp.simplify((gx * (C0(dl_) + Lu(u)) * gx.T - (C0(-dl_) + (ez[0] if ez else 1) * Lu(Ru))).norm())
        out.append(f"{z}: e_Z = {ez[0] if ez else 'keins'} (Rest e=+1: {res[1]}, e=-1: {res[-1]}), Summe Rest {tot}")
    print(f"   g_{nm:5s}: Zirkulant Rest {sp.simplify(r_a.norm())};  " + "; ".join(out))
print(f"  e_Z aus den K-Paritaeten (K0): S {Kpar['S']:+d}, T {Kpar['T']:+d}, C {Kpar['C']:+d}; gefunden (alle drei g_c gleich): " + ", ".join(f"{z}: {sorted(set(E_Z[(nm, z)][0] for nm in Rc_ex if E_Z[(nm, z)]))}" for z in ZN))
# Register-Versatz: Delta o(-phi) = -R_c Delta o(phi)  (H502 K1 (c))
def dob(ph): return ocopies(math.pi / 6 - ph) - ocopies(math.pi / 6)
print("  Register-Versatz Delta o(phi): Delta o(-phi) + R_c Delta o(phi) (Rest, phi des Registers und phi = 0.3), je Spiegelung c (R_c in o-Koordinaten Rr Sc^n):")
Rn = {"R": Rr, "RS": Rr @ Sc, "RS^2": Rr @ Sc @ Sc}
for nm in Rn:
    print(f"   {nm:5s}: " + ", ".join(f"{np.abs(dob(-ph) + Rn[nm] @ dob(ph)).max():.2e}" for ph in (PHI, 0.3)))
cm_ = [nm for nm in Rn if np.abs(dob(-PHI) + Rn[nm] @ dob(PHI)).max() < 1e-12]
print(f"  -> Spiegelung(en) mit Delta o(-phi) = -R_c Delta o(phi): {cm_}")
for nm in cm_:
    gm = dict((n_, g_) for n_, g_, _ in g_list)[nm]
    for z in ZN:
        Lp = lambda ph: (2 / 3) * Lval(LBAS[z], Dd.T @ dob(ph))
        d = lambda ph: math.pi * 2 / 3 + math.pi / 12 - ph
        Mphi = km.Cmat(0.9993, d(PHI)) + Lp(PHI)
        lhs = gm @ Mphi @ gm.T
        e = Kpar[z]                                  # e_Z; Delta o(-phi) = -R_c Delta o(phi) => L(R_c Delta o(phi)) = -L(Delta o(-phi))
        Mspieg = km.Cmat(0.9993, -d(PHI)) - e * Lp(-PHI)
        print(f"   {z} (g_{nm}): g M(phi) g^T - [C0(-delta(phi)) - e_Z P_{z}(-phi)] = {nrm(lhs - Mspieg):.1e}   (e_Z = {e:+d}: " + ("S: gespiegelter Zirkulant und +P_S(-phi), also P(phi) -> P(-phi)" if e == -1 else "T/C: gespiegelter Zirkulant und -P(-phi): P(phi) -> -P(-phi)") + ")")
        Mgleich = km.Cmat(0.9993, -d(PHI)) + Lp(-PHI)
        print(f"        Vergleich mit gespiegelter Phase UND +P(-phi) (S-Form): {nrm(lhs - Mgleich):.1e}")
# Raum der Kopplungen mit g L(u) g^+ = L(-R_c u) fuer alle drei c (w-Koordinaten, rational; sympy exakt)
print("\n  Raum der Kopplungen L: Dublett -> Herm_0(3) (reell-linear) mit g_c L(w) g_c^T = L(-R_c w) fuer alle drei c (w-Koordinaten o_perp = Dsp w; exakt, sympy):")
Sw_, Rw_ = Sds, Rds
Rw_c = {"R": Rw_, "RS": Rw_ * Sw_, "RS^2": Rw_ * Sw_ * Sw_}
def hermbasis():
    B = []
    for i in range(3):
        for j in range(i + 1, 3):
            B.append(sp.Matrix(3, 3, lambda a, b: 1 if (a, b) in ((i, j), (j, i)) else 0)); B.append(sp.Matrix(3, 3, lambda a, b: (I_ if (a, b) == (i, j) else (-I_ if (a, b) == (j, i) else 0))))
    B.append(sp.diag(1, -1, 0)); B.append(sp.diag(1, 1, -2)); return B
HB = hermbasis()
def vec_sp(M): return sp.Matrix([sp.re(M[i, j]) for i in range(3) for j in range(3)] + [sp.im(M[i, j]) for i in range(3) for j in range(3)])
def space_dim(target_basis, sign, which="all", extra=None):
    """Dimension des Raums {L = (L1, L2) in target^2 : g L(w) g^T = sign L(R_c w) fuer c in which}; liefert Basis (Koeffizientenvektoren)."""
    n = len(target_basis); xs = sp.symbols(f"x0:{2*n}", real=True)
    Lw = [sum((xs[j * n + i] * target_basis[i] for i in range(n)), sp.zeros(3, 3)) for j in range(2)]
    eqs = []
    for nm, gm, _ in g_list:
        if which != "all" and nm not in which: continue
        gx = sp.Matrix(np.round(gm).astype(int).tolist())
        Rw = Rw_c[nm]
        for j in range(2):
            lhs = gx * Lw[j] * gx.T; rhs = sign * sum((Rw[i, j] * Lw[i] for i in range(2)), sp.zeros(3, 3))
            d = lhs - rhs
            eqs += [sp.re(sp.expand(d[a, b])) for a in range(3) for b in range(3)] + [sp.im(sp.expand(d[a, b])) for a in range(3) for b in range(3)]
    eqs = [e for e in eqs if e != 0]
    A = sp.Matrix([[sp.diff(e, x) for x in xs] for e in eqs]) if eqs else sp.zeros(1, len(xs))
    ns = A.nullspace()
    return len(ns), ns, Lw, xs
# Basis von Q (Orthogonalkomplement der Zirkulanten in Herm_0): 6 Matrizen
Q_basis = [m for m in gs_orth([qproj(m) for m in HB]) ]
Q_basis = [b for b, nb in Q_basis]
def L_from(ns_vec, Lw, xs): return [m.subs(dict(zip(xs, ns_vec))) for m in Lw]
w_basis_ST = {z: [sp.sqrt(2) * EXL[z][0], sp.sqrt(6) * EXL[z][1]] for z in ZN}           # S, T, C in w-Koordinaten (exakt)
def in_span_maps(Lmap, ref_list):                    # Rest der Abbildung Lmap (w -> Matrizen) gegen den Spann der Abbildungen ref_list
    cols = [sp.Matrix.vstack(vec_sp(r[0]), vec_sp(r[1])) for r in ref_list]; y = sp.Matrix.vstack(vec_sp(Lmap[0]), vec_sp(Lmap[1]))
    B = sp.Matrix.hstack(*cols); sol = (B.T * B).pinv() * B.T * y
    return sp.simplify((B * sol - y).norm()), [sp.nsimplify(sp.simplify(s)) for s in sol]
for lab, tb in (("Herm_0(3) (8-dim)", HB), ("Q = Orthogonalkomplement der Zirkulanten (6-dim)", Q_basis)):
    for sign in (-1, 1):
        d_, ns, Lw, xs = space_dim(tb, sign)
        coefs = []
        for v in ns:
            Lm = L_from(v, Lw, xs); rr, cc = in_span_maps(Lm, [w_basis_ST[z] for z in ZN]); coefs.append((rr, cc))
        print(f"   Ziel {lab}, Vorzeichen {'-' if sign < 0 else '+'}: Dimension {d_}; Rest gegen span{{S,T,C}} je Basisvektor: {[str(c[0]) for c in coefs]}; Koeffizienten (S,T,C) bei Rest 0: {[[str(x) for x in c[1]] for c in coefs if c[0] == 0]}")
# nur Z01-aequivariant (aus H500) und im Spann S,T,C: g L g^T = -L(Rw) -> nur S
al_, be_, ga_ = sp.symbols("alpha beta gamma", real=True)
Lcomb = [al_ * w_basis_ST["S"][j] + be_ * w_basis_ST["T"][j] + ga_ * w_basis_ST["C"][j] for j in range(2)]
eqs = []
for nm, gm, _ in g_list:
    gx = sp.Matrix(np.round(gm).astype(int).tolist()); Rw = Rw_c[nm]
    for j in range(2):
        d = gx * Lcomb[j] * gx.T + sum((Rw[i, j] * Lcomb[i] for i in range(2)), sp.zeros(3, 3))
        eqs += [sp.re(sp.expand(d[a, b])) for a in range(3) for b in range(3)] + [sp.im(sp.expand(d[a, b])) for a in range(3) for b in range(3)]
eqs = [sp.simplify(e) for e in eqs if sp.simplify(e) != 0]
A = sp.Matrix([[sp.diff(e, x) for x in (al_, be_, ga_)] for e in eqs]); ns = A.nullspace()
print(f"   L = alpha S + beta T + gamma C mit g_c L(u) g_c^T = L(-R_c u) fuer alle drei c: Dimension {len(ns)}, Basis (alpha, beta, gamma) = {[list(v) for v in ns]}")
for nm, gm, _ in g_list:
    gx = sp.Matrix(np.round(gm).astype(int).tolist()); Rw = Rw_c[nm]
    eq1 = []
    for j in range(2):
        d = gx * Lcomb[j] * gx.T + sum((Rw[i, j] * Lcomb[i] for i in range(2)), sp.zeros(3, 3))
        eq1 += [sp.re(sp.expand(d[a, b])) for a in range(3) for b in range(3)] + [sp.im(sp.expand(d[a, b])) for a in range(3) for b in range(3)]
    eq1 = [sp.simplify(e) for e in eq1 if sp.simplify(e) != 0]
    A1 = sp.Matrix([[sp.diff(e, x) for x in (al_, be_, ga_)] for e in eq1]); print(f"      nur g_{nm}: Dimension {len(A1.nullspace())}")

# ================================================================== K2
banner("K2  Regeln R1 bis R6 am Pruefstein (S erfuellt / T erfuellt (urspruenglicher Rahmen) / C erfuellt); Rest in Klammern")
RES = {}
# --- R1
print("R1  S8: reell-lineare, hermitesche Kopplung; Fortsetzung L(w) = w A' + conj(w) A'^+ mit einem i, w = u1 + i u2, A' = (L(e1) - i L(e2))/2; Klasse-1-Operator A = L(e1) + i L(e2)")
rng = np.random.default_rng(7)
for z in ZN:
    L1, L2 = LBAS[z]; Ap = (L1 - 1j * L2) / 2; herm = max(nrm(L1 - L1.conj().T), nrm(L2 - L2.conj().T))
    cl = 0
    for _ in range(5):
        u = rng.normal(size=2); w = u[0] + 1j * u[1]; cl = max(cl, nrm(w * Ap + np.conj(w) * Ap.conj().T - (u[0] * L1 + u[1] * L2)))
    a, b, c, r = abc(L1 + 1j * L2)
    RES[("R1", z)] = max(herm, cl, r)
    print(f"   {z}: hermitesch Rest {herm:.1e}; C-lineare Fortsetzung Rest {cl:.1e}; A in einer Klasse (Rest ausserhalb a,b,c-Positionen) {r:.1e}")
# --- R2
print("R2  S11/Ein-Feld/Spalte (1,0,1)/sqrt2: Neutrino-Seite im urspruenglichen Rahmen")
Nh = km.Nhat(math.pi / 6 - PHI, 1, 2.0 / 3.0)
col = [min(np.abs(UN[:, c] - s * np.array([1, 0, 1]) / R2).max() for s in (1, -1)) for c in range(3)]
print(f"   N^ reell symmetrisch: Rest {np.abs(Nh - Nh.T).max():.1e} (Imaginaerteil 0 per Konstruktion); Spalte (1,0,1)/sqrt2 in UN: Abweichung je Spalte {[f'{x:.1e}' for x in col]}; N^ haengt von Z nicht ab: Neutrino-Seite fuer S, T, C identisch (Rest 0)")
for z in ZN: RES[("R2", z)] = min(col)
# --- R3
print("R3  Aequivarianz unter Z01 (H258/H500): L_Z(q u) = act(g_q, K_q, L_Z(u)), q in den sechs Elementen der Kopien-S3")
Sd_on = Dd.T @ Sc @ Dd; Rd_on = Dd.T @ Rr @ Dd
els = [("1", np.eye(2), np.eye(3), False), ("S", Sd_on, gt, Kt), ("S^2", Sd_on @ Sd_on, gt @ gt, False if Kt == Kt else False),
       ("R", Rd_on, gs, Ks), ("RS", Rd_on @ Sd_on, gs @ gt, Ks != Kt), ("RS^2", Rd_on @ Sd_on @ Sd_on, gs @ gt @ gt, Ks)]
for z in ZN:
    r = max(max(nrm(Lval(LBAS[z], Mu @ np.eye(2)[:, j]) - act(gm, Km, Lval(LBAS[z], np.eye(2)[:, j]))) for j in range(2)) for nm, Mu, gm, Km in els)
    RES[("R3", z)] = r; print(f"   {z}: groesster Rest ueber die sechs Elemente {r:.1e}")
# --- R4 / R5 (wie k732 K1, K2)
U_ = UN_O
def commON(Lp_): return 1j * (Lp_[0] @ Lp_[1] - Lp_[1] @ Lp_[0])
print("R4  Abschluss (A): i[L(e1),L(e2)] = f U und i[U, L(e_j)] = sum_k J_kj L(e_k)")
for z in ZN:
    Lp_ = LBAS[z]; Qm = commON(Lp_); f = HS(U_, Qm).real / HS(U_, U_).real; r1 = nrm(Qm - f * U_); rr = 0
    for j in range(2):
        Rm = 1j * (U_ @ Lp_[j] - Lp_[j] @ U_); co = [HS(Lp_[kk], Rm).real / HS(Lp_[kk], Lp_[kk]).real for kk in range(2)]
        rr = max(rr, nrm(Rm - sum(co[kk] * Lp_[kk] for kk in range(2))))
    RES[("R4", z)] = max(r1, rr); print(f"   {z}: f = {f:+.6f}, Rest {r1:.1e}; Rest der Drehung {rr:.1e}")
cm = lambda A, B: A @ B - B @ A
print("R5  Pruefgleichung (B-i): P_k = L(e_k) + m U, i[P_e, P_f] = lambda' P_g (zyklisch); numerisch, Loesungen (m, lambda') mit Rest < 1e-12")
for z in ZN:
    found = []
    for m0 in np.linspace(-2, 2, 9):
        for l0 in np.linspace(-4, 4, 9):
            def resB(x, z=z):
                Pk = [Lval(LBAS[z], u) + x[0] * UN_O for u in uvecs]; r = []
                for (a_, b_, c_) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
                    d = 1j * cm(Pk[a_], Pk[b_]) - x[1] * Pk[c_]; r += list(d.real.ravel()) + list(d.imag.ravel())
                return r
            rr = least_squares(resB, [m0, l0], xtol=1e-15, ftol=1e-15, gtol=1e-15)
            if rr.cost < 1e-24 and not any(abs(rr.x[0] - f_[0]) < 1e-7 and abs(rr.x[1] - f_[1]) < 1e-7 for f_ in found): found.append(tuple(rr.x))
    RES[("R5", z)] = (min(resB(f_) and max(abs(np.array(resB(f_)))) for f_ in found) if found else float('nan'))
    print(f"   {z}: Loesungen (m, lambda') = " + ", ".join(f"({m_:+.6f}, {l_:+.6f})" for m_, l_ in sorted(found)) + f"; Rest {RES[('R5', z)]:.1e}")

# --- R6
print("\nR6  Traeger auf der Kante: P_k = L_Z(e_k) (Sigma = 0 projiziert) liegt in E_k + Zirkulanten, E_k = span{j_ab, s_ab, Pi_a - Pi_b} der Kante (a,b) = gegenueber k, Zirkulanten span{1, T+T^2, i(T-T^2)}")
def R6_rest(z, k, edge, parts, zirk=True, numeric=True):
    a, b = edge; mats = []
    if "j" in parts: mats.append(jm(a, b))
    if "s" in parts: mats.append(smm(a, b))
    if "d" in parts: mats.append(Pi(a) - Pi(b))
    if "D" in parts: mats += [Pi(a), Pi(b)]
    if zirk: mats += ZIRK
    P = Lval(LBAS[z], uvecs[k]); return rest_rel(P, mats)[0]
print("   (Hauptfall, Vorab-Fassung E_k = {j, s, Pi_a - Pi_b} + Zirkulanten, Kante gegenueber k)  relativer Rest ||P_k - Proj|| / ||P_k||:")
tab = {}
for z in ZN:
    rs = [R6_rest(z, k, opp(k), "jsd") for k in range(3)]; tab[z] = rs
    RES[("R6", z)] = max(rs); print(f"    {z}: k = 0, 1, 2: " + ", ".join(f"{r:.3e}" for r in rs))
print("   Exakt (sympy), Hauptfall: relativer Rest")
EXR = {}
for z in ZN:
    out = []
    for k in range(3):
        a, b = opp(k); P = Lex(z, [1 if i == k else 0 for i in range(3)])
        out.append(exact_rest(P, [jsp(a, b), ssp(a, b), Pisp(a) - Pisp(b)] + ZIRKX[1:]))
    EXR[z] = out; print(f"    {z}: " + ", ".join(str(o) + f" ({float(o):.6f})" for o in out))
print("   (a) ohne Projektion von e_k auf Sigma = 0 (roher Basisvektor): Fortsetzung L((1,1,1)) = 0 ist identisch mit dem Hauptfall; Fortsetzung mit freiem Zirkulanten-Bild L((1,1,1)) = z, z in span{1, T+T^2, i(T-T^2)} (hier z = 0.7 (T+T^2) - 0.3 i(T-T^2) + 0.2*1, Zirkulanten sind im Spann): absoluter Rest / ||L_Z(u_k)||:")
for z in ZN:
    rr = []
    for k in range(3):
        Lraw = Lval(LBAS[z], Dd.T @ np.eye(3)[k])                  # L(e_k) mit L((1,1,1)) = 0
        zz = 0.7 * ZIRK[1] - 0.3 * ZIRK[2] + 0.2 * np.eye(3)        # freies Zirkulanten-Bild fuer (1,1,1)/3
        rel, _ = rest_rel(Lraw + zz / 3, [jm(*opp(k)), smm(*opp(k)), Pi(opp(k)[0]) - Pi(opp(k)[1])] + ZIRK)
        rr.append(rel * np.linalg.norm(vec(Lraw + zz / 3)) / np.linalg.norm(vec(Lraw)))
    print(f"    {z}: " + ", ".join(f"{r:.3e}" for r in rr) + "   (gleich dem Hauptfall)")
print("   (b) Kontrolle: Kante a bzw. b statt gegenueber k (die beiden anderen Kanten, relativer Rest, k = 0, 1, 2):")
for z in ZN:
    for sh, nm in ((1, "naechste Kante"), (2, "uebernaechste Kante")):
        edges = [opp((k + sh) % 3) for k in range(3)]
        rs = [R6_rest(z, k, edges[k], "jsd") for k in range(3)]; print(f"    {z} {nm} (Kante {edges}): " + ", ".join(f"{r:.3e}" for r in rs))
print("   (c) kleinerer Traeger (mit Zirkulanten): nur j_ab; j_ab und s_ab; nur s_ab; nur Pi_a - Pi_b; relativer Rest je Kopie k = 0, 1, 2:")
for z in ZN:
    for parts, nm in (("j", "span{j}"), ("js", "span{j,s}"), ("s", "span{s}"), ("d", "span{Pi_a-Pi_b}"), ("jd", "span{j,Pi_a-Pi_b}"), ("sd", "span{s,Pi_a-Pi_b}")):
        rs = [R6_rest(z, k, opp(k), parts) for k in range(3)]; print(f"    {z} {nm:20s}: " + ", ".join(f"{r:.3e}" for r in rs))
print("   (d) ohne Zirkulanten-Abzug (E_k allein, kein Umlauf-Anhang): relativer Rest je k = 0, 1, 2:")
for z in ZN:
    rs = [R6_rest(z, k, opp(k), "jsd", zirk=False) for k in range(3)]; print(f"    {z}: " + ", ".join(f"{r:.3e}" for r in rs))
print("   (e) Variante 'ganzer 2x2-Block' (Vorab-Fassung erweitert um Pi_a und Pi_b einzeln: Eintraege auf Kante (a,b) einschliesslich beider Diagonalen), mit Zirkulanten {1, T+T^2, i(T-T^2)}:")
for z in ZN:
    rs = [R6_rest(z, k, opp(k), "jsD") for k in range(3)]; print(f"    {z}: " + ", ".join(f"{r:.3e}" for r in rs))
    ex = []
    for k in range(3):
        a, b = opp(k); P = Lex(z, [1 if i == k else 0 for i in range(3)])
        ex.append(exact_rest(P, [jsp(a, b), ssp(a, b), Pisp(a), Pisp(b)] + ZIRKX))
    print(f"       exakt: " + ", ".join(str(o) + f" ({float(o):.6f})" for o in ex))
print("   (f) Zerlegung von P_k (mod Zirkulanten) auf der Kante gegenueber k: Koeffizienten (j, s, Pi_a - Pi_b | circ_s, circ_a) der besten Anpassung und Betrag des Restes (Hauptfall):")
for z in ZN:
    for k in range(3):
        a, b = opp(k); P = Lval(LBAS[z], uvecs[k]); mats = [jm(a, b), smm(a, b), Pi(a) - Pi(b), ZIRK[1], ZIRK[2]]
        r, c = rest_rel(P, mats); print(f"    {z} k={k}, Kante ({a},{b}): c = {np.round(c, 6).tolist()}, ||P_k|| = {nrm(P):.6f}, Rest abs {r * nrm(P):.3e}")

# --- Raum der aequivarianten Kopplungen mit Traeger auf der Kante (exakt, sympy, w-Koordinaten)
print("\n  Raum der Z01-aequivarianten Kopplungen mit Traeger auf der Kante gegenueber k (exakt): L(e_k) = x_k j_opp + y_k s_opp + z_k (Pi_a - Pi_b) (+ Zirkulant frei, abgezogen), k = 0,1,2; Dublett-Einschraenkung; Aequivarianz modulo Zirkulanten")
dvecs = [sp.Matrix([1, -1, 0]), sp.Matrix([1, 1, -2])]            # w-Basis (o_perp = Dsp w)
Sc_x, Rr_x = sp.Matrix(Sc.astype(int).tolist()), sp.Matrix(Rr.astype(int).tolist())
gt_x, gs_x = sp.Matrix(np.round(gt).astype(int).tolist()), sp.Matrix(np.round(gs).astype(int).tolist())
def actx(gx, K, M): return gx * (M.conjugate() if K else M) * gx.T
def traeger(parts_fn, label, nper):
    xs = sp.symbols(f"p0:{3 * nper}", real=True)
    Le = []
    for k in range(3):
        ms = parts_fn(opp(k)); Le.append(sum((xs[k * nper + i] * ms[i] for i in range(nper)), sp.zeros(3, 3)))
    Lq = lambda v: qproj(sum((v[k] * Le[k] for k in range(3)), sp.zeros(3, 3)))
    base = [Lq(v) for v in dvecs]                                    # Lq(d_j)
    ver_params = lambda M: sp.Matrix([sp.diff(e, x) for e in [M] for x in xs])
    # Aequivarianzgleichungen: Lq(Sc d_j) = qproj(act(gt,Kt, Lq(d_j))), Lq(Rr d_j) = qproj(act(gs,Ks,Lq(d_j)))
    eqs = []
    for (Pm, gx, K) in ((Sc_x, gt_x, Kt), (Rr_x, gs_x, Ks)):
        for v in dvecs:
            d = Lq(Pm * v) - qproj(actx(gx, K, Lq(v)))
            eqs += [sp.re(sp.expand(d[a, b])) for a in range(3) for b in range(3)] + [sp.im(sp.expand(d[a, b])) for a in range(3) for b in range(3)]
    eqs = [e for e in eqs if sp.simplify(e) != 0]
    Aeq = sp.Matrix([[sp.diff(e, x) for x in xs] for e in eqs]) if eqs else sp.zeros(1, len(xs))
    ns = Aeq.nullspace()
    # Bilder (Abbildung w -> Matrizen) von Dublett: Lq(w=e1) mit w-Basis dvecs entspricht o_perp = Dsp w, d1 = (1,-1,0) = Dsp e1, d2 = Dsp e2
    def image(vp):
        sub = dict(zip(xs, vp)); return [b.subs(sub).applyfunc(sp.simplify) for b in base]
    imgs = [image(v) for v in ns]
    # Allgemeiner Bildraum (ohne Aequivarianz)
    Phi_cols = []
    for i in range(len(xs)):
        e = [1 if j == i else 0 for j in range(len(xs))]; im = image(e); Phi_cols.append(sp.Matrix.vstack(vec_sp(im[0]), vec_sp(im[1])))
    Phi = sp.Matrix.hstack(*Phi_cols)
    ST = [sp.Matrix.vstack(vec_sp(w_basis_ST[z][0]), vec_sp(w_basis_ST[z][1])) for z in ZN]
    out = {"dim_params": len(xs), "rank_img": Phi.rank(), "dim_equiv_params": len(ns)}
    if imgs:
        Bq = sp.Matrix.hstack(*[sp.Matrix.vstack(vec_sp(im[0]), vec_sp(im[1])) for im in imgs]); out["dim_equiv_img"] = Bq.rank()
        STm = sp.Matrix.hstack(*ST)
        # Koeffizienten der Basis in (S,T,C)
        sol = []
        for im in imgs:
            y = sp.Matrix.vstack(vec_sp(im[0]), vec_sp(im[1])); c = (STm.T * STm).inv() * STm.T * y
            sol.append((sp.simplify((STm * c - y).norm()), [sp.simplify(x) for x in c]))
        out["coef"] = sol
        # Enthaelt das Bild die Linien S, T, C?  Rang-Test
        cont = {}
        for zi, z in enumerate(ZN):
            r2 = sp.Matrix.hstack(Bq, ST[zi]).rank(); cont[z] = (r2 == out["dim_equiv_img"])
        out["contains"] = cont
        out["Bq"] = Bq
    else:
        out["dim_equiv_img"] = 0; out["coef"] = []; out["contains"] = {z: False for z in ZN}
    print(f"   {label}: Parameter {len(xs)}, Rang des Bildes (ohne Aequivarianz) {out['rank_img']}, aequivariante Parameter {out['dim_equiv_params']}, Dimension des aequivarianten Bildes {out['dim_equiv_img']}; enthaelt S, T, C als Gerade: {out['contains']}")
    for rr, cc in out["coef"]: print(f"      Basisvektor in (S,T,C): {[str(x) for x in cc]} (Rest ausserhalb span{{S,T,C}}: {rr})")
    return out
TR = {}
TR["jsd"] = traeger(lambda e: [jsp(*e), ssp(*e), Pisp(e[0]) - Pisp(e[1])], "Vorab-Fassung {j, s, Pi_a-Pi_b}", 3)
TR["j"] = traeger(lambda e: [jsp(*e)], "nur {j}", 1)
TR["s"] = traeger(lambda e: [ssp(*e)], "nur {s}", 1)
TR["d"] = traeger(lambda e: [Pisp(e[0]) - Pisp(e[1])], "nur {Pi_a - Pi_b}", 1)
TR["js"] = traeger(lambda e: [jsp(*e), ssp(*e)], "{j, s}", 2)
TR["jsD"] = traeger(lambda e: [jsp(*e), ssp(*e), Pisp(e[0]), Pisp(e[1])], "Block {j, s, Pi_a, Pi_b} (ganzer 2x2-Block)", 4)
# Abschluss (A) im Traegerraum: (A) hat im Spann S,T,C genau die drei Achsen (H501 K1)
print("  Abschluss (A) im Traegerraum (Vorab-Fassung): (A) erfuellen in span{S,T,C} genau die drei Achsen; im Traegerraum liegen von ihnen: " + str(TR["jsd"]["contains"]) + "  (Zusatz: Bilder der Achsen in Block-Fassung: " + str(TR["jsD"]["contains"]) + ")")
# numerische Stichprobe: Mischelemente des Traegerraums (Vorab-Fassung) auf (A)
def resA_pair(Lp_):
    Qm = commON(Lp_); f = HS(U_, Qm).real / HS(U_, U_).real; r1 = nrm(Qm - f * U_); rr = 0
    for j in range(2):
        Rm = 1j * (U_ @ Lp_[j] - Lp_[j] @ U_); co = [HS(Lp_[kk], Rm).real / max(HS(Lp_[kk], Lp_[kk]).real, 1e-300) for kk in range(2)]
        rr = max(rr, nrm(Rm - sum(co[kk] * Lp_[kk] for kk in range(2))))
    return r1, rr
for lab in ("jsd", "jsD"):
    t = TR[lab]
    if t["dim_equiv_img"] >= 2 and "Bq" in t:
        cs = [c for _, c in t["coef"]]
        print(f"  Stichprobe (A) fuer Mischungen im Traegerraum {lab} (Zufallskoeffizienten, Koordinaten (alpha,beta,gamma)):")
        for _ in range(3):
            lam = rng.normal(size=len(cs)); ab = [sum(lam[i] * float(cs[i][j]) for i in range(len(cs))) for j in range(3)]
            Lp_ = [ab[0] * LBAS["S"][j] + ab[1] * LBAS["T"][j] + ab[2] * LBAS["C"][j] for j in range(2)]
            print(f"     (alpha:beta:gamma) = {np.round(np.array(ab) / np.linalg.norm(ab), 4).tolist()}: Rest (A): {resA_pair(Lp_)}")

# ================================================================== K3
banner("K3  Zerlegung des symmetrischen Teils: (i) Kantenbetrag-Kopplung u -> sum u_k s_opp(k) (ohne Zirkulant), (ii) Orts-Kopplung u -> sum u_k Pi_k (spurfrei)")
def mapL(fn):                                    # Kopplung als Abbildung ON-Koordinate -> Matrix aus Kopien-Bildern fn(k)
    Lk = [qproj(fn(k)) for k in range(3)]
    return [sp.simplify(sum((ddx[k, j] * Lk[k] for k in range(3)), sp.zeros(3, 3))) for j in range(2)]
def mapnorm(M): return sp.sqrt(sp.simplify(sum((HSr(M[j], M[j]) for j in range(2))) / 2))
def normalize(M): n = mapnorm(M); return [sp.simplify(2 * m / n) for m in M]
def mapip(A, B): return sp.simplify(sum((HSr(A[j], B[j]) for j in range(2))) / 2)
def equiv_res_x(M):                              # Rest der Z01-Aequivarianz (exakt) in ON-Koordinaten
    res = 0
    for (Pm, gx, K) in ((Sd_ex, gt_x, Kt), (Rd_ex, gs_x, Ks)):
        for j in range(2):
            Mu = [Pm[i, j] for i in range(2)]
            lhs = sum((Mu[i] * M[i] for i in range(2)), sp.zeros(3, 3)); d = lhs - actx(gx, K, M[j])
            res = max(res, float(sp.simplify(d.norm())))
    return res
Li_sgn = {}
print("  (i) Kantenbetrag-Kopplung s_ab = |a><b| + |b><a| (Original-Basis, a < b), Vorzeichen eps_k pro Kante; Aequivarianz (Rest) und K-Paritaet fuer alle 8 Vorzeichenwahlen:")
for eps in itertools.product((1, -1), repeat=3):
    Mi = mapL(lambda k, eps=eps: eps[k] * ssp(*opp(k))); r = equiv_res_x(Mi) if mapnorm(Mi) != 0 else float('nan')
    Li_sgn[eps] = (Mi, r); print(f"     eps = {eps}: ||L(u)|| (u Einheit) = {sp.nsimplify(mapnorm(Mi))}, Aequivarianz-Rest {r:.1e}")
EQ_EPS = [e for e, (_, r) in Li_sgn.items() if r < 1e-12]
print(f"  -> aequivariante Vorzeichenwahlen: {EQ_EPS}; Vorzeichenwahl der Vorab-Notiz (+,+,+): {'aequivariant' if (1,1,1) in EQ_EPS else 'NICHT aequivariant'}")
EPS = EQ_EPS[0] if EQ_EPS else (1, 1, 1)
Mi = Li_sgn[EPS][0]; Li_n = normalize(Mi)
Mii = mapL(lambda k: Pisp(k)); r_ii = equiv_res_x(Mii); Lii_n = normalize(Mii)
print(f"  (ii) Orts-Kopplung sum u_k Pi_k (spurfrei, Zirkulant abgezogen: nichts abzuziehen, Diagonale): Aequivarianz-Rest {r_ii:.1e}, ||L(u)|| vor Normierung = {sp.nsimplify(mapnorm(Mii))}")
print(f"  Gram (normiert, ||L(u)|| = 2) von (i) [{EPS}] und (ii): <i,i> = {mapip(Li_n, Li_n)}, <ii,ii> = {mapip(Lii_n, Lii_n)}, <i,ii> = {mapip(Li_n, Lii_n)}")
print("  K-Paritaet: s und Pi reell symmetrisch -> beide K-gerade (conj L = +L): Rest " + str(max(float(sp.simplify((m.conjugate() - m).norm())) for m in Li_n + Lii_n)))
# Basis des K-geraden aequivarianten Raums: T und C liegen darin? Zerlegung
B2 = [Li_n, Lii_n]
for z in ("T", "C"):
    Tz = [sp.simplify(EXL[z][j]) for j in range(2)]
    a_ = mapip(B2[0], Tz) / mapip(B2[0], B2[0]); b_ = mapip(B2[1], Tz) / mapip(B2[1], B2[1])
    # allgemein: Gram-Matrix loesen
    G = sp.Matrix([[mapip(B2[i], B2[j]) for j in range(2)] for i in range(2)]); v = sp.Matrix([mapip(B2[i], Tz) for i in range(2)])
    c = sp.simplify(G.inv() * v)
    rest = [sp.simplify((Tz[j] - c[0] * B2[0][j] - c[1] * B2[1][j]).norm()) for j in range(2)]
    nrmT = mapnorm(Tz)
    ang = sp.atan2(c[1], c[0]);
    print(f"  {z} = {c[0]} * L_(i) + {c[1]} * L_(ii)  (exakt; Rest {rest}); Koeffizienten numerisch ({float(c[0]):.6f}, {float(c[1]):.6f}); Anteile |c|^2/4: ({float(c[0])**2/4:.6f}, {float(c[1])**2/4:.6f}), Summe {float(c[0])**2/4 + float(c[1])**2/4:.6f}")
    print(f"      Winkel in der Ebene (L_(i), L_(ii)) (bei <i,ii> = 0 orthonormal bis auf Faktor 2): arctan2(c_ii, c_i) = {float(ang)*180/math.pi:.6f} Grad (exakt {sp.nsimplify(sp.simplify(ang))}); rein (i): {abs(float(c[1])) < 1e-12}, rein (ii): {abs(float(c[0])) < 1e-12}")
# G_sym-Spann: Dimension des Bildraums der beiden Kopplungen
M2 = sp.Matrix.hstack(*[sp.Matrix.vstack(vec_sp(m[0]), vec_sp(m[1])) for m in B2]); print(f"  Rang von {{(i), (ii)}} als Abbildungen: {M2.rank()}; Rang von {{T, C}}: {sp.Matrix.hstack(*[sp.Matrix.vstack(vec_sp(EXL[z][0]), vec_sp(EXL[z][1])) for z in ('T','C')]).rank()}; Rang von {{(i),(ii),T,C}}: {sp.Matrix.hstack(M2, *[sp.Matrix.vstack(vec_sp(EXL[z][0]), vec_sp(EXL[z][1])) for z in ('T','C')]).rank()}  -> (i), (ii) spannen G_sym-Raum (T, C) auf: {sp.Matrix.hstack(M2, *[sp.Matrix.vstack(vec_sp(EXL[z][0]), vec_sp(EXL[z][1])) for z in ('T','C')]).rank() == 2}")
# Umkehrung: (i) und (ii) in T, C
for nm, Bv in (("(i)", B2[0]), ("(ii)", B2[1])):
    cT = mapip(Bv, EXL["T"]) / 4; cC = mapip(Bv, EXL["C"]) / 4
    print(f"  {nm} = {sp.simplify(cT)} * T + {sp.simplify(cC)} * C  (Gram von T, C: <T,C> = {mapip(EXL['T'], EXL['C'])}, <T,T> = {mapip(EXL['T'], EXL['T'])}, <C,C> = {mapip(EXL['C'], EXL['C'])})")
for nm, Bv in (("(i)", B2[0]), ("(ii)", B2[1])):
    Lnum = [spnum(Bv[j]) for j in range(2)]
    # Spiegel in Original-Basis der ON-Koordinaten: Bv ist bereits Abbildung ON-Koordinaten -> Matrix
    print(f"  Abschluss (A) fuer die reine Kopplung {nm}: Rest (i[L1,L2] - f U, Drehung) = {resA_pair(Lnum)}")
print("  Folge fuer R6: Traeger der Kopplung (i): s_opp(k) liegt auf der Kante (a,b) gegenueber k; (ii): Pi_k liegt auf dem Ort k, also AUSSERHALB der Kante gegenueber k, aber Pi_k = 1 - Pi_a - Pi_b liegt mod Einheit auf der Kante (Variante (e) oben, ganzer 2x2-Block).")
print("\nENDE")
