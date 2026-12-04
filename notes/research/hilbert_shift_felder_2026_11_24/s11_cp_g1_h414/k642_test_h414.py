"""k642 (Test H414): Folgt "N-hat reell" (S11) aus einer antilinearen Symmetrie des Bestands (CP-Bedingung m = G m* G^T mit G = +-1)?
Vorab-Notiz Vorab_H414.md (Commit ea3aa24, vor der Rechnung). Teile A (nicht blind, exakt/numerisch) und C (K1, K2, K3, K4, R1, blind), D (Tabelle).
Bausteine unveraendert uebernommen:
  - Sedenionen, L, R, G, C, K0, D_theta, Symmetriesuche: k554 (H327), Suche hier erweitert (siehe unten);
  - Oktonion-Automorphismen: oct_auto aus k568 (H341);
  - brannen, field, Ue_T, obs_from_W, takagi, mixing_sym/mixing_herm, res_c: k641 (H413) bzw. k368 (H173);
  - Traeger z_k = s_k + i v_k, Gruppe S4 (24 Elemente (R, M)), T und A: k262 (setzungen_k262; der Teil bis "Loesungsraeume" wird ausgefuehrt);
  - Cayley-Dickson-Involution auf O mit Triplett (e4, e5, e6): k22-k26 (v4_8_0_r03_r12/llm);
  - Ladungen Q^L_u, Q^R_u, P0, P3, P3b: k637 (H409) mit op3_family_su2_right_action_2026_11_14.py;
  - K o S0: k256 (mischung).
Aufruf aus diesem Ordner: python3 k642_test_h414.py > k642_out.txt
"""
import contextlib
import importlib.util
import io
import itertools
import math
import os
import sys
import time
from collections import Counter, OrderedDict

import numpy as np
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
HSF = os.path.abspath(os.path.join(HERE, ".."))
RES = os.path.abspath(os.path.join(HERE, "..", ".."))
P = math.pi
X_LEP = 0.0395773407
TOL = 1e-10
np.set_printoptions(linewidth=200, suppress=True)


def p(*a):
    print(*a)


def hdr(t):
    p("\n" + "=" * 118)
    p(t)
    p("=" * 118)


# ============================================================================================ Sedenionen (k554)
N = 16


def conj(x):
    y = -x.copy(); y[0] = x[0]; return y


def mul(x, y):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])


E = np.eye(N); I16 = np.eye(N)
LB = [np.array([mul(E[i], E[k]) for k in range(N)]).T for i in range(N)]
RB = [np.array([mul(E[k], E[i]) for k in range(N)]).T for i in range(N)]
L8, R8 = LB[8], RB[8]
Gop = -0.5 * L8 - R8
Cm = np.diag([1.0] * 8 + [-1.0] * 8)
K0 = np.diag([1.0] + [-1.0] * 15)
IDX = np.zeros((N, N), int); SGN = np.zeros((N, N), int)
for i in range(N):
    for j in range(N):
        v = mul(E[i], E[j]); k = int(np.argmax(abs(v))); IDX[i, j] = k; SGN[i, j] = int(np.sign(v[k]))


def nrm(M):
    return float(np.linalg.norm(M))


def Lu(i, th):
    return math.cos(th) * LB[i] + math.sin(th) * LB[i + 8]


THS = (0.4, 1.1)
LUS = {(th, sg): np.array([Lu(j, sg * th) for j in range(1, 8)]) for th in THS for sg in (1, -1)}


def sgn_of(M, ref):
    """+1 / -1, falls M = +-ref (Toleranz), sonst 0."""
    if nrm(M - ref) < 1e-10:
        return 1
    if nrm(M + ref) < 1e-10:
        return -1
    return 0


def sym_search(Z, allow_perm):
    """Symmetrien (Z, Koordinatenspiegelungen/-vertauschungen der x_1..x_7, x_0, x_8) der Feldgleichung D_theta f = 0
    (wie k554 Teil C; bei allow_perm duerfen die x_1..x_7 zusaetzlich vertauscht werden). Liefert Liste von Dicts."""
    out = []
    Zt = Z.T
    for eps in (1, -1):
        s8 = 0
        for s in (1, -1):
            if nrm(s * Z @ L8 @ Zt - eps * L8) < 1e-10:
                s8 = s
        if s8 == 0:
            continue
        for thp in (1, -1):
            ok = True; perm = {}; signs = {}
            for i in range(1, 8):
                found = None
                for j in (range(1, 8) if allow_perm else [i]):
                    for s in (1, -1):
                        if all(nrm(s * Z @ Lu(i, th) @ Zt - eps * Lu(j, thp * th)) < 1e-10 for th in THS):
                            found = (j, s)
                if found is None:
                    ok = False; break
                perm[i], signs[i] = found
            if not ok or sorted(perm.values()) != list(range(1, 8)):
                continue
            ZG = Z @ Gop @ Zt
            g = sgn_of(ZG, Gop)
            zeta = sgn_of(Z @ R8 @ Zt, R8)
            out.append(dict(eps=eps, thp=thp, s8=s8, perm=perm, signs=signs, g=g, zeta=zeta,
                            perm_id=all(perm[i] == i for i in perm)))
    return out


def rest_D(Z):
    """kleinste Restnorm der Vertauschung mit D_theta ueber (eps, thp) und Vorzeichen je Richtung (ohne Vertauschung der x_i)."""
    best = 1e9
    Zt = Z.T
    for eps in (1, -1):
        for thp in (1, -1):
            tot = 0.0
            for s_ in range(1):
                a8 = min(nrm(s * Z @ L8 @ Zt - eps * L8) for s in (1, -1))
                tot += a8 ** 2
            for i in range(1, 8):
                tot += min(sum(nrm(s * Z @ Lu(i, th) @ Zt - eps * Lu(i, thp * th)) ** 2 for th in THS) for s in (1, -1)) / len(THS)
            best = min(best, math.sqrt(tot))
    return best


def rest_G(Z):
    ZG = Z @ Gop @ Z.T
    return min(nrm(ZG - Gop), nrm(ZG + Gop)), nrm(Z @ Gop - Gop @ Z)


def zeta_of(Z, op):
    M = Z @ op @ Z.T
    return sgn_of(M, op)


def is_auto(M):
    return max(nrm(M @ mul(E[i], E[j]) - mul(M[:, i], M[:, j])) for i in range(N) for j in range(N))


def is_antiauto(M):
    return max(nrm(M @ mul(E[i], E[j]) - mul(M[:, j], M[:, i])) for i in range(N) for j in range(N))


# ============================================================================================ N-hat (k368, k641)
T3 = np.array([[0, 0, 1], [-1, 0, 0], [0, -1, 0]], float)
A3 = np.array([[0, 0, -1], [0, 1, 0], [-1, 0, 0]], float)


def brannen(d, K=2.0 / 3.0):
    a = math.sqrt(6 * K - 2)
    return np.array([1 + a * math.cos(d + 2 * P * k / 3) for k in range(3)])


def field(lam_fixed, lam_rest, sign=+1):
    a = (lam_fixed + sum(lam_rest)) / 3
    c = lam_fixed - a
    b2 = ((lam_rest[0] - lam_rest[1]) ** 2 - c ** 2) / 8
    if b2 < -1e-14:
        return None
    b = sign * np.sqrt(max(b2, 0.0))
    return np.array([[a, b, c], [b, a, -b], [c, -b, a]])


def Ue_T():
    vals, vecs = np.linalg.eig(T3)
    o = [int(np.argmin(abs(vals - t))) for t in (1, np.exp(2j * P / 3), np.exp(-2j * P / 3))]
    return vecs[:, o]


UE = Ue_T()


def obs_from_W(W):
    V = UE.conj().T @ W
    Pm = abs(V) ** 2
    s13 = Pm[0, 2]; s12 = Pm[0, 1] / (1 - s13); s23 = Pm[1, 2] / (1 - s13)
    J = np.imag(V[0, 0] * V[1, 1] * np.conj(V[0, 1]) * np.conj(V[1, 0]))
    sd = J / math.sqrt(s12 * (1 - s12) * s23 * (1 - s23) * s13) / (1 - s13)
    I1 = np.imag((np.conj(V[0, 0]) * V[0, 1]) ** 2)
    I2 = np.imag((np.conj(V[0, 0]) * V[0, 2]) ** 2)
    return dict(s13=s13, s12=s12, s23=s23, sd=sd, I1=I1, I2=I2)


def takagi(M):
    U, S, Vh = np.linalg.svd(M)
    D = U.conj().T @ Vh.T
    Dh = np.diag(np.exp(1j * np.angle(np.diag(D)) / 2))
    return U @ Dh, S


def mixing_sym(M):
    W, S = takagi(M)
    return obs_from_W(W[:, ::-1])


OBSK = ("s13", "s12", "s23", "sd", "I1", "I2")


def ovec(o):
    return np.array([o[k] for k in OBSK])


def fmt_obs(o):
    return "s13 %+.6f, s12 %+.6f, s23 %+.6f, sd %+.6f, I1 %+.6f, I2 %+.6f" % tuple(o[k] for k in OBSK)


def Mc(pv):
    f = pv[0] + 1j * pv[1]; d = pv[2] + 1j * pv[3]; b = pv[4] + 1j * pv[5]; c = pv[6] + 1j * pv[7]
    return np.array([[f, b, c], [b, d, -b], [c, -b, f]])


def unpack_c(M):
    return np.array([M[0, 0].real, M[0, 0].imag, M[1, 1].real, M[1, 1].imag, M[0, 1].real, M[0, 1].imag, M[0, 2].real, M[0, 2].imag])


def make_res(absr, mode):
    def res(pv):
        M = Mc(pv)
        s = np.sort(np.linalg.svd(M, compute_uv=False))
        r = list(s - np.sort(absr))
        r.append(abs(M[0, 0] + M[0, 2]) - np.sort(absr)[0])           # w = (1,0,1)/sqrt2 gehoert zur kleinsten Masse (wie k641)
        if mode == "abs":
            r.append(abs(M[0, 0]) - abs(M[1, 1]))
        elif mode == "eq":
            r += [(M[0, 0] - M[1, 1]).real, (M[0, 0] - M[1, 1]).imag]
        return np.array(r)
    return res


def roots_at(delta):
    rr = brannen(delta)
    ro = rr[np.argsort(abs(rr))]
    return ro


def cp_nullspace(Gm):
    """reell-lineare Loesungsmenge pv in R^8 (A-invariante komplex-symmetrische Form Mc) mit m = G m* G^T."""
    cols = []
    for i in range(8):
        e = np.zeros(8); e[i] = 1.0
        m = Mc(e)
        r = m - Gm @ m.conj() @ Gm.T
        cols.append(np.concatenate([r.real.ravel(), r.imag.ravel()]))
    Amat = np.array(cols).T
    u, s, vt = np.linalg.svd(Amat)
    rank = int(np.sum(s > 1e-10))
    return vt[rank:].T          # 8 x (8 - rank)


def solve_cp(Gm, delta, mode, n_start=200, seed=0, tol=1e-11):
    """Loesungen der A-invarianten komplex-symmetrischen Form mit CP-Bedingung m = G m* G^T, Brannen-Singulaerwerten bei delta,
    w-Bedingung und |f| = |d| (mode 'abs') bzw. f = d (mode 'eq'). Liefert (dim, Liste (pv, Beobachtungsvektor), kleinster Rest)."""
    B = cp_nullspace(Gm)
    dim = B.shape[1]
    if dim == 0:
        return 0, [], np.inf
    ro = roots_at(delta); absr = abs(ro)
    res = make_res(absr, mode)
    rng = np.random.default_rng(seed)
    sols = []; best = np.inf
    for _ in range(n_start):
        y0 = rng.normal(size=dim) * 1.5
        try:
            r = least_squares(lambda y: res(B @ y), y0, xtol=1e-14, ftol=1e-14, gtol=1e-14, method="lm")
        except Exception:
            continue
        rr = np.linalg.norm(r.fun)
        best = min(best, rr)
        if rr < tol:
            M = Mc(B @ r.x)
            try:
                o = mixing_sym(M)
            except Exception:
                continue
            sols.append((B @ r.x, ovec(o)))
    return dim, sols, best


def cluster(sols, nd=5):
    d = OrderedDict()
    for pv, ov in sols:
        key = tuple(np.round(ov, nd) + 0.0)
        d.setdefault(key, 0)
        d[key] += 1
    return d


# ============================================================================================ TEIL A
hdr("H414 (k642)  CP-Bedingung m = G m* G^T mit G = +-1 aus einer antilinearen Symmetrie?  Teil A, C (K1-K4, R1), D")
dK = P / 6 - X_LEP
ro = roots_at(dK)
Nreal_p = field(ro[0], ro[1:], sign=+1)
Nreal_m = field(ro[0], ro[1:], sign=-1)
p(f"phi = x = {X_LEP}; delta = pi/6 - phi = {dK:.10f}; Brannen-Wurzeln (nach |r| sortiert) {np.round(ro, 8).tolist()}")
p(f"Platzbasis: T = {T3.astype(int).tolist()}, A = {A3.astype(int).tolist()} (k262b, k368, k641); A-invariante Form {{f,b,c}},{{b,d,-b}},{{c,-b,f}}")

hdr("TEIL A (nicht blind): reelle Loesung von N-hat = Fixpunkt von m -> G m* G^T bei G = +1 und G = -1; messneutrale Umphasungen")
ob_p = mixing_sym(Nreal_p); ob_m = mixing_sym(Nreal_m)
p("A1  reelle Loesung (H173) b > 0: " + fmt_obs(ob_p))
p("    reelle Loesung (H173) b < 0: " + fmt_obs(ob_m))
for lab, Gm in (("G = +1", np.eye(3, dtype=complex)), ("G = -1", -np.eye(3, dtype=complex))):
    r1 = max(nrm(Nr - Gm @ Nr.conj() @ Gm.T) for Nr in (Nreal_p, Nreal_m))
    B = cp_nullspace(Gm)
    p(f"    {lab}: Rest von m - G m* G^T fuer beide reellen Loesungen {r1:.1e}; Loesungsraum in der A-invarianten komplex-symmetrischen Form: Dimension {B.shape[1]} (von 8 reellen Parametern)")
B1 = cp_nullspace(np.eye(3, dtype=complex)); B2 = cp_nullspace(-np.eye(3, dtype=complex))
p(f"    Raeume fuer G = +1 und G = -1 gleich (Projektoren, Abstand): {nrm(B1 @ B1.T - B2 @ B2.T):.1e}")
p("    Der Raum ist die reelle A-invariante Form {f,d,b,c} reell (4 Parameter); +1 und -1 geben dieselbe Bedingung, da G m* G^T das Vorzeichen von G nicht sieht.")
for mode in ("abs", "eq"):
    dim, sols, best = solve_cp(np.eye(3, dtype=complex), dK, mode, n_start=120, seed=1)
    cl = cluster(sols)
    p(f"A2  Loesungen im Raum G = 1 bei delta = pi/6 - phi, Diagonale '{mode}' (Brannen-Singulaerwerte, w-Bedingung): {len(sols)} von 120 Starts, {len(cl)} verschiedene Beobachtungsvektoren")
    for k_, n_ in cl.items():
        p("      (s13, s12, s23, sd, I1, I2) = " + ", ".join(f"{x:+.5f}" for x in k_) + f"   [{n_}x]")

p("\nA3  diagonale Umphasungen G = diag(e^{i a1}, e^{i a2}, e^{i a3}): m = D R D, D = diag(e^{i a_k/2}), R = reelle Loesung (b > 0).")


def obs_phase(al, R):
    D = np.diag(np.exp(1j * np.array(al) / 2))
    return ovec(mixing_sym(D @ R @ D))


o0 = obs_phase((0, 0, 0), Nreal_p)


def jac_fd(R, h=1e-5):
    J = np.zeros((6, 3))
    for k in range(3):
        a = np.zeros(3); a[k] = h
        J[:, k] = (obs_phase(a, R) - obs_phase(-a, R)) / (2 * h)
    return J


Jm = jac_fd(Nreal_p)
u_, s_, vt_ = np.linalg.svd(Jm)
p(f"    Jacobi-Matrix der Messgroessen (s13, s12, s23, sd, I1, I2) nach (a1, a2, a3) bei a = 0 (b > 0): Singulaerwerte {np.round(s_, 6).tolist()}")
nv = vt_[-1]
p(f"    Nullrichtung (Singulaerwert {s_[-1]:.1e}): {np.round(nv / np.max(abs(nv)), 6).tolist()}  (= (1,1,1): gemeinsame Phase e^{{i a}} * 1)")
p("    Spalten der Jacobi-Matrix (Wirkung von a1, a2, a3 einzeln):")
for k in range(3):
    p(f"      d/d a{k+1}: " + ", ".join(f"{x:+.5f}" for x in Jm[:, k]))
n = 24
bad = []; good = []
for a1, a2, a3 in itertools.product(range(n), repeat=3):
    al = (2 * P * a1 / n, 2 * P * a2 / n, 2 * P * a3 / n)
    try:
        d = np.max(abs(obs_phase(al, Nreal_p) - o0))
    except Exception:
        continue
    (good if d < 1e-8 else bad).append((a1, a2, a3))
p(f"    Gitter a_k in (2 pi/{n}) Z: {n**3} Punkte; messneutral (alle 6 Groessen auf 1e-8): {len(good)}")
same = [g for g in good if g[0] == g[1] == g[2]]
p(f"      davon mit a1 = a2 = a3 (G = e^{{i a}} 1): {len(same)} (Erwartung {n}); andere messneutrale Punkte: {[g for g in good if not (g[0]==g[1]==g[2])][:12]}")
signflip = ovec(mixing_sym(np.diag([1, -1, 1]) @ Nreal_p @ np.diag([1, -1, 1])))
p(f"    G = 1 mit D = diag(1,-1,1) (Vorzeichen von b): Beobachtungsvektor {np.round(signflip,6).tolist()} (sd wechselt das Vorzeichen: G = 1 legt das Vorzeichen von b nicht fest)")
p("    Ergebnis A3: messneutral ist nur die gemeinsame Phase G = e^{i a} * 1 (Majorana-Invarianten I1, I2 eingeschlossen); die Einzelphasen a_k aendern Messgroessen.")

# ============================================================================================ TEIL C K1, K2 (Feldebene)
hdr("TEIL C, K1/K2, Feldebene (blind): Z gegen D_theta und G; S6-Einheit i = sign(c) R(e8); Abbildung c -> c' = eps g c")
p("Konvention: Symmetrie (Z, Koordinatenspiegelungen): s_i Z L(u_i(theta)) Z^T = eps L(u_i'(thp theta)), s8 Z L(e8) Z^T = eps L(e8), x0-Vorzeichen = eps (k554 Teil C).")
p("  g: Z G Z^T = g G. Neue Rate c' = eps g c (Herleitung: Z (D + c G) Z^T = eps D' + c g G). zeta: Z R(e8) Z^T = zeta R(e8).")
p("  Antilinear bezueglich fester Einheit R(e8): zeta = -1. Antilinear unter S6 (Einheit i = sign(c) R(e8) wird mitgenommen): Z i Z^T = sign(c) zeta R(e8), i' = sign(c') R(e8) = eps g sign(c) R(e8):")
p("  unter S6 linear genau dann, wenn zeta = eps g, antilinear genau dann, wenn zeta = -eps g. Zusaetzlich: Verhalten gegen L(e7), R(e7) (Einheit i der Ladungsrichtung e7, H8/k262).")

phi8 = None
# Oktonion-Automorphismen (k568) auf O, fortgesetzt mit (a, b) -> (g a, g b)


def oct_auto(img):
    g = {0: E[0], 1: img[0], 2: img[1], 4: img[2]}
    for (pp, qq) in ((1, 2), (1, 4), (2, 4)):
        g[int(IDX[pp, qq])] = SGN[pp, qq] * mul(g[pp], g[qq])
    rest = [i for i in range(1, 8) if i not in g][0]
    for pp in range(1, 8):
        for qq in range(1, 8):
            if pp != qq and IDX[pp, qq] == rest and pp in g and qq in g and rest not in g:
                g[rest] = SGN[pp, qq] * mul(g[pp], g[qq])
    M = np.zeros((N, N))
    for i in range(8):
        M[:, i] = g[i]
        M[:, i + 8] = SGN[i, 8] * mul(g[i], E[8]) if i else E[8]
    return M


# Cayley-Dickson-Involution auf O (H8): p + q l -> p - q l, e1, e2, e3 fest, e4..e7 negiert; auf S fortgesetzt als (a, b) -> (phi a, phi b)
jcd8 = np.diag([1.0] * 4 + [-1.0] * 4)
CD_O = np.block([[jcd8, np.zeros((8, 8))], [np.zeros((8, 8)), jcd8]])
p(f"\nCayley-Dickson-Involution auf O (H8, e1,e2,e3 fest, e4..e7 negiert), fortgesetzt (a,b) -> (phi a, phi b) auf S: Automorphismus-Defekt {is_auto(CD_O):.1e}")
p(f"Cayley-Dickson-Involution auf S mit l = e8 (p + q l -> p - q l, p, q in O): Z = C = diag(1^8, -1^8): Automorphismus-Defekt {is_auto(Cm):.1e}; K0 Anti-Automorphismus-Defekt {is_antiauto(K0):.1e}")

CANDS = OrderedDict([
    ("1", I16),
    ("C  (CD-Involution auf S, l = e8)", Cm),
    ("K0 (Konjugation)", K0),
    ("C K0", Cm @ K0),
    ("CD_O (CD-Involution auf O, H8)", CD_O),
    ("CD_O C", CD_O @ Cm),
    ("K0 CD_O", K0 @ CD_O),
    ("K0 C CD_O", K0 @ Cm @ CD_O),
])
p("\nKandidaten und Eigenschaften (Restnorm: kleinste ueber eps, thp und die Vorzeichen je Richtung, ohne Vertauschung der x_i):")
p(f"{'Z':36s} {'Rest D_theta':>12s} {'Rest G(+-)':>11s} {'[Z,G]':>8s} {'zeta(R8)':>8s} {'zeta(L8)':>8s} {'z(L7)':>6s} {'z(R7)':>6s}  Symmetrien (nur Spiegelungen | mit Vertauschung)")
SYMS = {}
for nm, Z in CANDS.items():
    rd = rest_D(Z); rg, cg = rest_G(Z)
    s0 = sym_search(Z, False); s1 = sym_search(Z, True)
    SYMS[nm] = s0
    p(f"{nm:36s} {rd:12.2e} {rg:11.2e} {cg:8.1e} {zeta_of(Z, R8):8d} {zeta_of(Z, L8):8d} {zeta_of(Z, LB[7]):6d} {zeta_of(Z, RB[7]):6d}  {len(s0)} | {len(s1)}")

p("\nSymmetrien der Feldgleichung je Kandidat (Z, eps = Vorzeichen von x0, thp, g, c' = eps g c, zeta; linear/antilinear):")
ROWS = []
for nm, Z in CANDS.items():
    for s in sym_search(Z, False):
        eps, thp, g, zeta = s["eps"], s["thp"], s["g"], s["zeta"]
        cflip = eps * g
        fixedI = "antilinear" if zeta == -1 else "linear"
        s6 = "linear" if zeta == cflip else "antilinear"
        ROWS.append((nm, eps, thp, g, zeta, cflip, fixedI, s6, s))
        sg = "".join("+" if s["signs"][i] > 0 else "-" for i in range(1, 8))
        p(f"  Z = {nm:34s} x0 {eps:+d}, x1..x7 {sg}, x8 {s['s8']:+d}; D -> {eps:+d} D; theta -> {thp:+d} theta; G -> {g:+d} G; c -> {cflip:+d} c; zeta(R8) = {zeta:+d}; "
          f"feste Einheit R(e8): {fixedI}; unter S6: {s6}")
p(f"Anzahl Symmetrien (nur Spiegelungen): {len(ROWS)}")
p("Kontrolle k554: Z in {1, C} liefert 4 Symmetrien, K0 und C K0 keine: " + str({nm: len(sym_search(Z, False)) for nm, Z in list(CANDS.items())[:4]}))

# ============================================================================================ K3 Suche ueber Aut / Anti-Aut
hdr("TEIL C, K3, Feldebene (blind): Suche ueber alle Vorzeichen-Permutations-Automorphismen und -Anti-Automorphismen von S")
t0 = time.time()
unit = [(j, s) for j in range(1, 8) for s in (1, -1)]
autos = []
for i1, i2, i4 in itertools.permutations(unit, 3):
    try:
        M = oct_auto((i1[1] * E[i1[0]], i2[1] * E[i2[0]], i4[1] * E[i4[0]]))
    except Exception:
        continue
    if is_auto(M) < 1e-12:
        autos.append(M)
p(f"Oktonion-Automorphismen mit Vorzeichen-Permutationsmatrix (1, 2, 4 -> Bilder), fortgesetzt auf S: {len(autos)} (Erwartung 1344); mit C: {2*len(autos)} (H341: 2688)")
ZALL = []
for M in autos:
    ZALL.append(("Aut", M)); ZALL.append(("Aut C", M @ Cm)); ZALL.append(("K0 Aut", K0 @ M)); ZALL.append(("K0 Aut C", K0 @ M @ Cm))
cnt = Counter(); example = {}
nsym_Z = Counter()
for typ, Z in ZALL:
    ss = sym_search(Z, True)
    nsym_Z[typ] += (len(ss) > 0)
    for s in ss:
        eps, thp, g, zeta = s["eps"], s["thp"], s["g"], s["zeta"]
        cflip = eps * g
        key = (typ, eps, thp, g, zeta, cflip, "antilinear" if zeta == -1 else "linear", "linear" if zeta == cflip else "antilinear", s["perm_id"])
        cnt[key] += 1
        example.setdefault(key, Z)
p(f"Z geprueft: {len(ZALL)} (4 Familien je {len(autos)}); Z mit mindestens einer Symmetrie (mit Vertauschung der x_1..x_7): {dict(nsym_Z)}; Rechenzeit {time.time()-t0:.0f} s")
p("Klassen (Familie, eps, thp, g, zeta, c'/c, fest-R(e8), unter S6, Vertauschung = id?) : Anzahl")
for key, v in sorted(cnt.items(), key=lambda kv: str(kv[0])):
    p(f"  {key}: {v}")
classes = sorted({(k[1], k[2], k[3], k[4], k[5], k[6], k[7]) for k in cnt})
p(f"Verschiedene Klassen (eps, thp, g, zeta, c'/c, fest, S6) ueber alle Z: {len(classes)}")
for c_ in classes:
    p("  " + str(c_))
anti6 = [c_ for c_ in classes if c_[6] == "antilinear"]
p(f"Davon unter S6 antilinear: {len(anti6)}: {anti6}")

# ============================================================================================ Traeger (k262)
hdr("TEIL C, K1/K2, Traeger (blind): Wirkung auf z_k = s_k + i v_k (k262, Platzbasis), induziertes G")
src = open(os.path.join(HSF, "setzungen_k262", "k262_setzungen.py")).read().split("# ---------- Loesungsraeume ----------")[0]
ns262 = {"__name__": "k262part", "__file__": os.path.join(HSF, "setzungen_k262", "k262_setzungen.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, ns262)
cube, S3, repR, repS, PW, Fm = ns262["cube"], ns262["S3"], ns262["repR"], ns262["repS"], ns262["PW"], ns262["F"]
Nn = ns262["N"]
elems = []
for ir, R in enumerate(cube):
    for im, M in enumerate(S3):
        g = repR(R) @ repS(M)
        if np.abs((np.eye(Nn) - PW) @ g @ PW).max() < 1e-9:
            m = Fm @ g @ Fm.T
            Am = np.round(m[:3, :3]); B_ = m[3:, 3:]
            anti = 0 if np.abs(B_ - Am).max() < 1e-9 else 1
            elems.append((ir, im, Am, anti, R, M))
p("Traegerdefinition (k262, Zeilen 1-60 von k262_setzungen.py): Platz k = Schlitz pos[k] der Albert-Matrix; s_k = Skalaranteil des Schlitzes k, v_k = Anteil laengs u_k = rho^k e7 (Ladungsrichtung der Kopie k); z_k = s_k + i v_k.")
p("  S3 der Kopien: rho = Drehung (e_i, e_{i+8}) um 2 pi/3 (i = 1..7), refl = C = diag(1^8, -1^8); M-Nummern 0..5 = 1, rho, rho^2, refl, refl rho, refl rho^2.")
p(f"  Elemente der Gruppe (R, M) mit R in den 24 Wuerfeldrehungen: {len(elems)}; je M-Nummer: {dict(Counter(e[1] for e in elems))}")
Mname = {0: "1", 1: "rho", 2: "rho^2", 3: "refl = C", 4: "refl rho", 5: "refl rho^2"}
idT = [e for e in elems if np.array_equal(e[2], T3) and e[3] == 0]
idA = [e for e in elems if np.array_equal(e[2], A3)]
p(f"  T (Z3 der geladenen Leptonen, k262b) = A-Matrix von (R, M) = {[(e[0], Mname[e[1]], 'antilinear' if e[3] else 'linear') for e in idT]}")
p(f"  A (ungerade Z2 von N-hat, k262b)     = A-Matrix von (R, M) = {[(e[0], Mname[e[1]], 'antilinear auf z' if e[3] else 'linear auf z') for e in idA]}")
p("  Elemente nach M (A-Matrix auf s, Wirkung auf v = +-A, det A):")
for im in range(6):
    sub = [e for e in elems if e[1] == im]
    p(f"   M = {Mname[im]:11s}: " + "; ".join(f"R#{e[0]}: A = {e[2].astype(int).tolist()} {'antilinear' if e[3] else 'linear'} det {int(round(np.linalg.det(e[2])))}" for e in sub))
odd = [e for e in elems if e[3] == 1]
p(f"  ungerade (antilineare) Elemente: {len(odd)}; alle mit M in {sorted({Mname[e[1]] for e in odd})}; ihre A-Matrizen sind Spiegelungen/Drehspiegelungen (det -1), nie +-1: "
  f"{all(not np.array_equal(e[2], np.eye(3)) and not np.array_equal(e[2], -np.eye(3)) for e in odd)}")
p(f"  +-1 unter den 24 A-Matrizen: +1 {sum(np.array_equal(e[2], np.eye(3)) for e in elems)} (nur die Identitaet), -1: {sum(np.array_equal(e[2], -np.eye(3)) for e in elems)}")

# Basiswechsel in die Z3-Eigenbasis (mass basis der geladenen Leptonen)
def G_mass(Gm):
    return UE.conj().T @ Gm @ UE.conj()


p("\n  Induziertes G im Platzbasis -> in der Z3-Eigenbasis der geladenen Leptonen (G' = Ue^dagger G Ue^*):")
p("    G = 1:        G' = " + str(np.round(G_mass(np.eye(3)).real, 6).tolist()) + "   (Vertauschung der Zeilen 2,3: mu-tau-Spiegelung, k262b)")
for e in odd:
    Gp = G_mass(e[2].astype(complex))
    kind = "Vertauschung/Permutation" if np.allclose(np.abs(Gp) ** 2, np.round(np.abs(Gp) ** 2)) else "gemischt"
    p(f"    G = A von (R#{e[0]}, M = {Mname[e[1]]}): A = {e[2].astype(int).tolist()};  G' = {np.round(Gp, 4).tolist()}  [{kind}]")

# ============================================================================================ H8-Traeger
hdr("TEIL C, K2, Traeger H8 (blind): Cayley-Dickson-Involution auf O, Triplett (e4, e5, e6), komplexe Struktur L(e7), Basis des vorzeichenfreien Triolen-Lifts")
H8DIR = os.path.join(RES, "v4_8_0_r03_r12", "llm")
ns26 = {"__name__": "k26part", "__file__": os.path.join(H8DIR, "k26_test_h8.py")}
src26 = open(os.path.join(H8DIR, "k26_test_h8.py")).read().split("OBS = {")[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src26, ns26)
src_k25 = open(os.path.join(H8DIR, "k25_test_h7.py")).read()
Jcd = ns26["Jcd"] if "Jcd" in ns26 else [Jk for Jk in ns26["signs"] if ns26["fixed_line"](Jk) == (1, 2, 3)][0]
Jc = np.zeros((6, 6))
for kk in range(1, 7):
    s_, m_ = ns26["T"][7, kk]; Jc[m_ - 1, kk - 1] = s_
f_idx = ns26["f"]
Jsq = np.zeros((6, 6))
Acd = Jcd[:6, :6]


def zcoord(wv):
    return np.array([wv[f_idx[j]] + 1j * (Jc[:, f_idx[j]] @ wv) for j in range(3)])


rng0 = np.random.default_rng(14)
resid = 0.0; Xm = np.zeros((3, 3), complex)
for k in range(3):
    w_ = np.zeros(6); w_[f_idx[k]] = 1.0
    Xm[:, k] = zcoord(Acd @ w_)             # Bild von e_{f_k} (z = e_k reell) = X conj(e_k) = X e_k
for _ in range(50):
    w_ = rng0.normal(size=6)
    resid = max(resid, np.max(abs(zcoord(Acd @ w_) - Xm @ zcoord(w_).conj())))
p(f"CD-Involution Jcd = {np.diag(Jcd).astype(int).tolist()} (e1..e7); auf (e1..e6) antikommutiert mit der komplexen Struktur L(e7): {np.allclose(Acd @ Jc, -Jc @ Acd)}")
p(f"Wirkung auf z (komplexe Koordinaten z_k = Koeffizient von e_(k+3) + i * Koeffizient von L(e7) e_(k+3)): z -> X conj(z) mit X = {np.round(Xm.real, 6).tolist()}, Rest {resid:.1e}")
g3 = ns26["cmat"](ns26["lifts3"][3]).real
p(f"Basis: Triolen-Lift lifts3[3] (vorzeichenfrei), g3 = zyklische Vertauschung: {np.round(g3, 6).astype(int).tolist()}")
hs_tm1 = [C_.real for M_, C_ in ns26["lifts_rel"](ns26["lifts3"][3])["TM1"]]
p(f"TM1-Involutionen h (reelle 3x3, Platzbasis des H8): {[np.round(h_).astype(int).tolist() for h_ in hs_tm1]}; alle det +1: {all(abs(np.linalg.det(h_)-1)<1e-9 for h_ in hs_tm1)}")
p(f"  Jcd vertauscht mit g3 und jedem h (Kommutatorrest): {max(nrm(g3 @ Xm.real - Xm.real @ g3), max(nrm(h_ @ Xm.real - Xm.real @ h_) for h_ in hs_tm1)):.1e}")
# Vergleich mit k262-Platzbasis: Vorzeichen-Diagonalbasis D mit D T D = g3
found = None
for dg in itertools.product((1, -1), repeat=3):
    Dd = np.diag(dg)
    if np.allclose(Dd @ T3 @ Dd, g3) or np.allclose(Dd @ T3 @ Dd, g3.T):
        found = (dg, np.allclose(Dd @ T3 @ Dd, g3))
if found:
    Dd = np.diag(found[0])
    Ad = Dd @ A3 @ Dd
    p(f"k262-T = g3 nach Vorzeichen-Diagonalbasis D = diag{found[0]} (Orientierung g3: {found[1]}); dort A_k262 = {np.round(Ad).astype(int).tolist()}; "
      f"gleich +-h fuer ein h der TM1-Liste: {any(np.allclose(Ad, s_ * h_) for h_ in hs_tm1 for s_ in (1, -1))}")
else:
    p("k262-T und g3 gehen nicht durch eine Vorzeichen-Diagonalbasis ineinander ueber.")
p("  Folgerung (Rechnung): H8-Triplett und k262-Traeger tragen dieselbe Gruppe S4 (g3, h); CD_O wirkt dort als G = -1 (z -> -z*), in k262 gibt es kein Element mit A = +-1.")
GH8 = -np.eye(3, dtype=complex)
p("  Induziertes G (H8): " + str(np.round(Xm.real, 6).tolist()) + "; in der Z3-Eigenbasis G' = " + str(np.round(G_mass(Xm).real, 6).tolist()))

# K o S0 aus k256
a_, b_ = 1 / np.sqrt(3), np.sqrt(2 / 3); thc = [0, 2 * P / 3, 4 * P / 3]
Gc = np.array([[a_, b_ * math.cos(t), b_ * math.sin(t)] for t in thc])
Kk = np.diag([1, -1, -1.0]); S0 = np.diag([1, 1, -1.0])
KS0 = Gc @ (Kk @ S0) @ Gc.T
S0c = Gc @ S0 @ Gc.T
p("\nK o S0 (k256, V_w mit Koordinaten (1, w f0, w f0_perp), Kopienbasis g_k orthonormal): Matrix in der Kopienbasis")
p(f"  S0  = {np.round(S0c, 6).tolist()} (Vertauschung der Kopien 1, 2: A-Typ, Platz 0 fest)")
p(f"  K S0 = {np.round(KS0, 6).tolist()} (reelle Spiegelung, -1-Eigenvektor (2,-1,-1)/sqrt6); kein Vorzeichen-Permutationsmatrix: {not np.allclose(np.abs(KS0), np.round(np.abs(KS0)))}")
p("  K S0 ist auf V_w linear und reell; in V_w = R + C (C = Doppelebene der Kopien, z -> e^{i theta}) wirkt S0 als z -> z*, K S0 als z -> -z*; die Z3-Fourierbasis macht daraus die Vertauschung (omega <-> omega^2).")

# ============================================================================================ K4 Ladung
hdr("TEIL C, K4 (blind): Wirkung von Theta auf den Term c G und auf die Ladung Q (Neutralitaet q = 0), ohne die Lesart c = 0")
p("c G unter Theta (aus der Tabelle oben): c' = eps g c. Theta ist fuer den festen Wert c eine Symmetrie der Gleichung genau dann, wenn c' = c oder c = 0.")
p(f"{'Kandidat':34s} {'x0':>3s} {'thp':>3s} {'g':>3s} {'c->':>4s}  exakt bei c = 0   exakt bei c = 1 (fester Zweig)  S6")
for nm, eps, thp, g, zeta, cflip, fixedI, s6, s in ROWS:
    p(f"{nm:34s} {eps:+3d} {thp:+3d} {g:+3d} {cflip:+4d}  ja                {'ja' if cflip == 1 else 'nein (c=1 -> c=-1)'}                      {s6}")

with contextlib.redirect_stdout(io.StringIO()):
    spec = importlib.util.spec_from_file_location("fs", os.path.join(RES, "op3_family_su2_right_action_2026_11_14.py"))
    fs = importlib.util.module_from_spec(spec); spec.loader.exec_module(fs)
    PSI, SU3, P0, Pc, P3, P3b, Qstar_fs = fs.setup()
PSI = np.real(PSI)
Lop = lambda u: sum(u[i] * LB[i] for i in range(N))
QL = lambda u: P0 @ (0.5 * I16 - 0.5j * Lop(u)) @ P0 + (2 / 3) * P3 + (1 / 3) * P3b
QR = lambda u: P0 @ (0.5 * I16 - 0.5j * sum(u[i] * RB[i] for i in range(N))) @ P0 + (2 / 3) * P3 + (1 / 3) * P3b
Qp = QL(E[8]); Qm = QL(-E[8])


def qproj(Q, q):
    w, V = np.linalg.eigh((Q + Q.conj().T) / 2)
    idx = [i for i in range(len(w)) if abs(w[i] - q) < 1e-8]
    Vq = V[:, idx]
    return Vq @ Vq.conj().T, len(idx)


P_q0, d0 = qproj(Qp, 0.0); P_q1, d1 = qproj(Qp, 1.0)
p(f"\nLadung Q = Q^L_{{+e8}} (H409/H410, k637): Spektrum {np.round(np.linalg.eigvalsh((Qp+Qp.conj().T)/2), 4).tolist()}; Dimension q = 0: {d0}, q = 1: {d1}; Q hermitesch: {nrm(Qp - Qp.conj().T):.1e}")
p(f"  Q^L_(-e8) = konj(Q^L_(+e8)) (Konjugation des aeusseren i): {nrm(Qm - Qp.conj()):.1e}; Q-bar = 1 - Q: {nrm(Qp.conj() - (np.eye(16) - Qp)):.1e}")
p(f"  Vergleich: Q^L_(-e8) gegen 1 - Q^L_(+e8) (Konjugation aendert q -> 1 - q auf dem neutralen Block): {nrm(Qm - (np.eye(16)-Qp)):.1e}")
p("  Theta_lin = Z (linear auf C (x) S), Theta_anti = Z o K (K = Konjugation des aeusseren i, eintragsweise wie k637). Rest ||Theta Q Theta^-1 - Q'||, q = 0 -> q = 0 (Projektorrest):")
p(f"  {'Z':34s} | linear:  Q(=Q)  Q(=Q^L_-e8)  Q(=1-Q)  P(q0)->P(q0)  P(q0)->P(q1) | antilinear: Q(=Q)  Q(=Q^L_-e8)  Q(=1-Q)  P(q0)->P(q0)  P(q0)->P(q1)")
for nm, Z in CANDS.items():
    if nm.startswith("K0"):
        continue
    ZQ = Z @ Qp @ Z.T; ZQa = Z @ Qp.conj() @ Z.T
    ZP = Z @ P_q0 @ Z.T; ZPa = Z @ P_q0.conj() @ Z.T
    p(f"  {nm:34s} | {nrm(ZQ-Qp):8.1e} {nrm(ZQ-Qm):8.1e} {nrm(ZQ-(np.eye(16)-Qp)):8.1e} {nrm(ZP-P_q0):10.1e} {nrm(ZP-P_q1):10.1e}   | {nrm(ZQa-Qp):8.1e} {nrm(ZQa-Qm):8.1e} {nrm(ZQa-(np.eye(16)-Qp)):8.1e} {nrm(ZPa-P_q0):10.1e} {nrm(ZPa-P_q1):10.1e}")
p("  K0 (Konjugation von S, keine Symmetrie der Feldgleichung), nur zur Kontrolle:")
for nm in ("K0 (Konjugation)", "C K0"):
    Z = CANDS[nm]
    ZQ = Z @ Qp @ Z.T; ZQa = Z @ Qp.conj() @ Z.T
    p(f"  {nm:34s} | linear: Q {nrm(ZQ-Qp):8.1e}, Q^L_-e8 {nrm(ZQ-Qm):8.1e}; antilinear: Q {nrm(ZQa-Qp):8.1e}, Q^L_-e8 {nrm(ZQa-Qm):8.1e}")
p("  Lesart: Theta vertauscht mit Q (Rest 0 in der Spalte 'Q(=Q)') genau dann, wenn Z o K (antilinear) mit Z = C; Z = 1 mit K bildet q = 0 auf q = 1 ab (Q-bar = 1 - Q).")
p("  Das ist die Ladungskonjugation H168/H169 (Re/Im-Sektor als Real- und Imaginaerteil derselben Form), hier als Operator auf C (x) S gerechnet; ob Theta ueber Z o K oder Z allein wirkt, legt die Feldgleichung nicht fest (beide vertauschen mit D_theta und G).")

# ============================================================================================ K3 / R1 : G auf dem Traeger
hdr("TEIL C, K3 und R1, Traeger (blind): alle antilinearen Kandidaten G, Vertraeglichkeit mit T und A, Loesungen bei delta = pi/6 -+ phi")
p("Kandidatenliste G (Wirkung z -> G z* in der Platzbasis):")
p("  Theta_K       : G = +1   (S6-Label bei c -> -c mit Z = 1, Symmetrie #2; Wirkung auf den Komponenten trivial)")
p("  Theta_H8      : G = -1   (CD_O auf dem H8-Triplett, X = -1)")
p("  Theta_odd_k   : G = A von (R, M) fuer die 12 ungeraden Elemente der k262-Gruppe (Z = C o Kopienverschiebung o Wuerfeldrehung)")
CAND_G = OrderedDict()
CAND_G["Theta_K (G=1)"] = np.eye(3, dtype=complex)
CAND_G["Theta_H8 (G=-1)"] = -np.eye(3, dtype=complex)
for e in odd:
    CAND_G[f"odd (R#{e[0]}, M={Mname[e[1]]})"] = e[2].astype(complex)


def normalizes_T(Gm):
    Tt = T3.astype(complex)
    X1 = Gm @ Tt.conj() @ Gm.conj().T      # Theta T Theta^-1 = G T* G^-1 (G unitaer)
    return ("T" if nrm(X1 - Tt) < 1e-9 else ("T^-1" if nrm(X1 - np.linalg.inv(Tt)) < 1e-9 else "nein"))


def commutes_A(Gm):
    Aa = A3.astype(complex)
    X1 = Gm @ Aa.conj() @ Gm.conj().T
    return "ja" if nrm(X1 - Aa) < 1e-9 else "nein"


p(f"\n{'Kandidat':32s} {'Theta T Theta^-1':>16s} {'Theta A Theta^-1 = A':>20s} {'dim L(CP, A-inv.)':>18s} {'dim CP allein (12)':>18s}")
dimfull = {}
for nm, Gm in CAND_G.items():
    cols = []
    Bs = []
    for a in range(3):
        for b in range(a, 3):
            for ph in ([1] if a == b else [1, 1j]):
                pass
    # CP allein: komplex-symmetrische 3x3 (12 reelle Parameter)
    basis = []
    for a in range(3):
        for b in range(a, 3):
            for ph in (1, 1j):
                Mx = np.zeros((3, 3), complex); Mx[a, b] = ph; Mx[b, a] = ph; basis.append(Mx)
    rowsM = []
    for Mx in basis:
        r = Mx - Gm @ Mx.conj() @ Gm.T
        rowsM.append(np.concatenate([r.real.ravel(), r.imag.ravel()]))
    Am_ = np.array(rowsM).T
    sv = np.linalg.svd(Am_, compute_uv=False)
    dimcp = len(basis) - int(np.sum(sv > 1e-10))
    dimA = cp_nullspace(Gm).shape[1]
    dimfull[nm] = (dimA, dimcp)
    p(f"{nm:32s} {normalizes_T(Gm):>16s} {commutes_A(Gm):>20s} {dimA:18d} {dimcp:18d}")
p("  (dim L = Dimension von {A-invariante komplex-symmetrische Form m mit m = G m* G^T}; Gesamtraum A-invariant: 8; CP allein: komplex-symmetrisch 12.)")

# R1 und K3: Loesungen bei delta = pi/6 -+ phi
dP = P / 6 + X_LEP
b2m = ((ro[1] - ro[2]) ** 2 - (ro[0] - (ro[0] + ro[1] + ro[2]) / 3) ** 2) / 8
roP = roots_at(dP)
a_p = (roP[0] + roP[1] + roP[2]) / 3
b2P = ((roP[1] - roP[2]) ** 2 - (roP[0] - a_p) ** 2) / 8
a_m = (ro[0] + ro[1] + ro[2]) / 3
b2M = ((ro[1] - ro[2]) ** 2 - (ro[0] - a_m) ** 2) / 8
p(f"\nb^2 der A-invarianten Ein-Feld-Form (H173): bei delta = pi/6 - phi: {b2M:+.6f}; bei delta = pi/6 + phi: {b2P:+.6f}")
p("Loesungen von {m = G m* G^T, A-invariant, Brannen-Singulaerwerte, w-Bedingung, |f| = |d|} je Kandidat; Zahl der Starts 150; Beobachtungsvektor (s13, s12, s23, sd, I1, I2):")
RESULT = {}
for nm, Gm in CAND_G.items():
    row = {}
    for lab, dd in (("pi/6 - phi", dK), ("pi/6 + phi", dP)):
        dim, sols, best = solve_cp(Gm, dd, "abs", n_start=150, seed=3)
        cl = cluster(sols)
        row[lab] = (dim, len(sols), best, cl)
    RESULT[nm] = row
    p(f"  {nm}:")
    for lab in ("pi/6 - phi", "pi/6 + phi"):
        dim, ns_, best, cl = row[lab]
        p(f"    delta = {lab}: Dimension {dim}; Loesungen {ns_}; kleinster Rest {best:.2e}; verschiedene Beobachtungsvektoren {len(cl)}")
        for k_, n_ in list(cl.items())[:6]:
            p("        " + ", ".join(f"{x:+.5f}" for x in k_) + f"   [{n_}x]")

p("\nVergleich der Messgroessen bei delta = pi/6 - phi ueber alle Kandidaten mit nichtleerer Loesungsmenge:")
allv = {}
for nm in CAND_G:
    cl = RESULT[nm]["pi/6 - phi"][3]
    allv[nm] = sorted(cl.keys())
refset = None
for nm, vs in allv.items():
    if not vs:
        p(f"  {nm}: keine Loesung")
        continue
    p(f"  {nm}: {len(vs)} Beobachtungsvektor(en); sin^2 th13 in [{min(v[0] for v in vs):.6f}, {max(v[0] for v in vs):.6f}], sin^2 th12 in [{min(v[1] for v in vs):.6f}, {max(v[1] for v in vs):.6f}], "
      f"sin^2 th23 in [{min(v[2] for v in vs):.6f}, {max(v[2] for v in vs):.6f}], sd in [{min(v[3] for v in vs):+.6f}, {max(v[3] for v in vs):+.6f}]")
real_keys = set(allv["Theta_K (G=1)"])
same_as_real = [nm for nm, vs in allv.items() if vs and set(vs) == real_keys]
p(f"  Kandidaten mit exakt derselben Menge von Beobachtungsvektoren wie G = 1: {same_as_real}")

# Modus ohne lineare A-Invarianz: wenn A auf z antilinear wirkt, ist die lineare A-Invarianz von N-hat nicht verfuegbar
p("\nOhne lineare A-Invarianz (Lesart A: A wirkt auf z antilinear, nur Theta): komplex-symmetrische 3x3 m mit m = G m* G^T und Brannen-Singulaerwerten")
rng2 = np.random.default_rng(7)


def solve_free(Gm, delta, n_start=120, tol=1e-11):
    basis = []
    for a in range(3):
        for b in range(a, 3):
            for ph in (1, 1j):
                Mx = np.zeros((3, 3), complex); Mx[a, b] = ph; Mx[b, a] = ph; basis.append(Mx)
    rowsM = []
    for Mx in basis:
        r = Mx - Gm @ Mx.conj() @ Gm.T
        rowsM.append(np.concatenate([r.real.ravel(), r.imag.ravel()]))
    u, s, vt = np.linalg.svd(np.array(rowsM).T)
    rank = int(np.sum(s > 1e-10)); Bn = vt[rank:].T
    dim = Bn.shape[1]
    absr = np.sort(abs(roots_at(delta)))

    def mk(y):
        c = Bn @ y
        return sum(ci * Mx for ci, Mx in zip(c, basis))

    def res(y):
        return np.sort(np.linalg.svd(mk(y), compute_uv=False)) - absr
    obs = []
    for _ in range(n_start):
        r = least_squares(res, rng2.normal(size=dim) * 1.5, method="trf", xtol=1e-14, ftol=1e-14, gtol=1e-14)
        if np.linalg.norm(r.fun) < tol:
            try:
                obs.append(ovec(mixing_sym(mk(r.x))))
            except Exception:
                pass
    return dim, obs


for nm in ("Theta_K (G=1)",) + tuple(k for k in CAND_G if k.startswith("odd"))[:12]:
    dim, obs = solve_free(CAND_G[nm], dK)
    if obs:
        o_ = np.array(obs)
        p(f"  {nm:30s}: Dimension {dim}; {len(obs)} Loesungen; s13 in [{o_[:,0].min():.4f}, {o_[:,0].max():.4f}], s12 in [{o_[:,1].min():.4f}, {o_[:,1].max():.4f}], s23 in [{o_[:,2].min():.4f}, {o_[:,2].max():.4f}], sd in [{o_[:,3].min():+.4f}, {o_[:,3].max():+.4f}], I1 in [{o_[:,4].min():+.4f}, {o_[:,4].max():+.4f}]")
    else:
        p(f"  {nm:30s}: Dimension {dim}; keine Loesung")

# R1: nur pi/6 - phi hat eine invariante Loesung (reelle Form)
hdr("R1 (blind): mit G = +-1 hat nur delta = pi/6 - phi eine invariante Loesung (Brannen-Eigenwerte, gleiche Diagonale)")
for lab, dd, bb in (("pi/6 - phi", dK, b2M), ("pi/6 + phi", dP, b2P)):
    res_ = {}
    for mode in ("abs", "eq"):
        dim, sols, best = solve_cp(np.eye(3, dtype=complex), dd, mode, n_start=150, seed=5)
        res_[mode] = (len(sols), best)
    p(f"  delta = {lab}: b^2 = {bb:+.6f}; Loesungen (G = 1, abs): {res_['abs'][0]} von 150, kleinster Rest {res_['abs'][1]:.2e}; (G = 1, eq): {res_['eq'][0]}, Rest {res_['eq'][1]:.2e}")
p("  Hinweis: Im Modus der Betraege (Singulaerwerte |r|) gibt es auch bei pi/6 + phi reelle Loesungen (andere Vorzeichenmuster der Eigenwerte, andere Beobachtungsvektoren); mit den signierten Brannen-Wurzeln (naechster Block) nicht.")
p("\n  Mit VORZEICHEN der Brannen-Wurzeln (reelle Form: Eigenwerte von m = signierte Wurzeln r, w-Bedingung f + c = r_min, f = d; so ist N-hat in H173/k368 definiert):")
Breal = cp_nullspace(np.eye(3, dtype=complex))


def solve_real_signed(dd, n_start=200, seed=11):
    rr_ = roots_at(dd); rs = np.sort(rr_)
    rng_ = np.random.default_rng(seed)
    out_ = []; best_ = np.inf
    for _ in range(n_start):
        def res_(y):
            M = Mc(Breal @ y).real
            return np.concatenate([np.linalg.eigvalsh(M) - rs, [M[0, 0] + M[0, 2] - rr_[0], M[0, 0] - M[1, 1]]])
        r = least_squares(res_, rng_.normal(size=Breal.shape[1]) * 1.5, method="lm", xtol=1e-14, ftol=1e-14, gtol=1e-14)
        best_ = min(best_, np.linalg.norm(r.fun))
        if np.linalg.norm(r.fun) < 1e-11:
            out_.append(ovec(mixing_sym(Mc(Breal @ r.x))))
    return out_, best_


for lab, dd in (("pi/6 - phi", dK), ("pi/6 + phi", dP)):
    o_, b_ = solve_real_signed(dd)
    cl_ = cluster([(None, v) for v in o_])
    p(f"  delta = {lab}: {len(o_)} von 200 Starts mit Rest < 1e-11; kleinster Rest {b_:.3e}; verschiedene Beobachtungsvektoren {len(cl_)}")
    for k_, n_ in cl_.items():
        p("      " + ", ".join(f"{x:+.5f}" for x in k_) + f"   [{n_}x]")
sc = []
for dd in np.linspace(0, P / 3, 61):
    ro_ = roots_at(dd); a__ = ro_.sum() / 3
    sc.append(((ro_[1] - ro_[2]) ** 2 - (ro_[0] - a__) ** 2) / 8)
p(f"  b^2 >= 0 auf delta in [0, pi/3] (61 Punkte): {sum(1 for v in sc if v >= -1e-12)} von 61; Nullstelle bei pi/6 = {P/6:.6f}")

# ============================================================================================ D Tabelle
hdr("TEIL D: Tabelle Kandidat x (Symmetrie der Feldgleichung? | antilinear unter S6? | G in der Platzbasis | ungebrochen im Re-Sektor wegen ... | Status)")
rows = [
    ("Sym #2: Z = 1, x -> -x (alle Koordinaten), D -> -D, c -> -c",
     "ja (exakt, 4 Symmetrien nach k554/k642)", "antilinear (zeta = +1, eps g = -1)", "G = +1 (Komponenten unveraendert; Antilinearitaet nur ueber das S6-Label)",
     "c = 0 (c -> -c ist dort die Identitaet); bei c = 1 auf den Spiegelzweig c = -1 abgebildet, kein Fixpunkt", "Symmetrie der Gleichung; antilinear nur ueber S6; Re-Sektor = c = 0 ist Lesart (H99)"),
    ("Sym #3: Z = C, x8 -> -x8, theta -> -theta, G -> -G, c -> -c",
     "ja (exakt)", "linear (zeta = -1 = eps g)", "Traeger: Z = C = M refl; induziert die ungeraden Elemente (R, refl): G = A (Spiegelung), nie +-1",
     "c = 0; bei c = 1 auf c = -1 abgebildet", "linear unter S6, antilinear nur bezueglich fester Einheit R(e8); G ist Permutationstyp"),
    ("Sym #4: Z = C, x0..x7 gespiegelt, theta -> -theta, G -> -G, c fest",
     "ja (exakt, fuer jedes c)", "antilinear (zeta = -1, eps g = +1)", "wie #3: G = A (Spiegelung) im k262-Traeger (vier Elemente (R, refl), vier verschiedene A, siehe oben); G' in der Z3-Basis je nach R gemischt oder diagonal (R#6)",
     "ungebrochen bei jedem c (auch c = 1): nicht an c = 0 gebunden, trennt Re und Im nicht", "Symmetrie der Gleichung, antilinear unter S6, aber G = A (nicht +-1)"),
    ("Cayley-Dickson-Involution auf S (l = e8) = C",
     "ja, als Z von #3 und #4; allein (ohne Spiegelung der Koordinaten) nein", "siehe #3/#4", "G = A", "siehe #3/#4", "= C; keine eigene Symmetrie neben #3/#4"),
    ("Cayley-Dickson-Involution auf O (H8) = CD_O",
     "ja: raeumliche Spiegelung x4..x7 (eps = +1, c fest, g = +1)", "linear (zeta(R8) = +1, eps g = +1)", "G = -1 auf dem H8-Triplett (antilinear bezueglich L(e7), nicht R(e8))",
     "ungebrochen fuer jedes c; Antilinearitaet haengt an der Einheit L(e7) (Ladungsrichtung), nicht an I", "Spiegelungssymmetrie; als CP nur bei Einheit i = L(e7)"),
    ("K0 (Konjugation), C K0", "nein (Restnorm > 0)", "-", "-", "-", "keine Symmetrie (H327)"),
    ("K o S0 (k256)", "nicht auf S gerechnet (V_w)", "linear auf V_w", "reelle Spiegelung (kein G = +-1); in Z3-Basis Vertauschung", "-", "Struktur/Lesart (k256)"),
]
for r_ in rows:
    p("- " + r_[0])
    p("    Symmetrie der Feldgleichung?  " + r_[1])
    p("    antilinear unter S6?          " + r_[2])
    p("    G in der Platzbasis           " + r_[3])
    p("    ungebrochen im Re-Sektor wegen " + r_[4])
    p("    Status                        " + r_[5])
p("\nHinweis: Die Tabelle fasst die oben gedruckten Rechenergebnisse zusammen; Urteil nicht in dieser Datei.")
