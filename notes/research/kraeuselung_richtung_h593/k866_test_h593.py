# -*- coding: utf-8 -*-
"""k866 - Rechnung zum Test H593 (Vorab_H593_Kraeuselung_Richtung.md): Legt der Bestand die Richtung n fest, die im Spiegel-Typ die
Kraeuselung K_w = ad(i)/2 erzeugt (Y = ad(n)/2 = (L(n) - R(n))/2, D Y = c K_w D)?  Teile a (exakt/numerisch), b (Mischfamilie), c (Operationen), d (Bestandsrichtungen).
Aufruf: python3 k866_test_h593.py > k866_out.txt     (Teilauswahl: python3 k866_test_h593.py a|b|c|d)
Das Skript rechnet nur und gibt Rohbefunde aus; KEIN Urteil. Detailentscheidungen G1 ... stehen am Ende der Ausgabe.
Aufbau (Sedenionen, L8, R8, C16, J_B, X, J_L, G, Wandalgebra, K_w, V_i, V_k, Klein16, psi) aus k854_test_h578.py uebernommen (Code kopiert)."""
import collections, itertools, random, sys, time
import numpy as np
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from scipy.linalg import expm, eig as sp_eig
from scipy.optimize import minimize

SECT = set(sys.argv[1:]) or {'a', 'b', 'c', 'd'}
SEED = 593
rng = np.random.default_rng(SEED); random.seed(SEED)
nrm = np.linalg.norm
TOL = 1e-9
I_ = sp.I
rad = lambda x: x * np.pi / 180


def P(s=""):
    print(s, flush=True)


def meminfo():
    try:
        for line in open("/proc/meminfo"):
            if line.startswith("MemAvailable"):
                return line.strip()
    except Exception as e:
        return "nicht lesbar: %s" % e


NP = [0, 0]
def chk(name, ok):
    ok = bool(ok); NP[0 if ok else 1] += 1
    P("   [%s] %s" % ("PASS" if ok else "FAIL", name))


BEF = collections.OrderedDict()      # Kriterium -> Rohbefund-Zeilen
def bef(key, text):
    BEF.setdefault(key, []).append(text)
    P("   BEFUND %s: %s" % (key, text))


# ---------------- Sedenionen (wie k854) ----------------
N = 16
def conj(x):
    y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
E = np.eye(N)
TT = np.array([[mul_rek(E[i], E[j]) for j in range(N)] for i in range(N)])
def mulS(x, y): return np.tensordot(x, TT, 1).T @ y
def Lsed(a): return np.array([mulS(E[a], E[k]) for k in range(N)]).T
def Rsed(a): return np.array([mulS(E[k], E[a]) for k in range(N)]).T
LA = [Lsed(a) for a in range(16)]; RA = [Rsed(a) for a in range(16)]
L8 = LA[8]; R8 = RA[8]
C16 = np.diag([1.0] * 8 + [-1.0] * 8)
JB = L8 @ C16; X = R8 @ C16; JL = np.linalg.inv(L8) @ R8; G = -0.5 * L8 - R8
def toS(M): return sp.Matrix(M.shape[0], M.shape[1], lambda r, c: sp.Rational(int(round(2 * M[r, c])), 2))
L8s, R8s, C16s, JBs, Xs, JLs = [toS(M) for M in (L8, R8, C16, JB, X, JL)]
LAs = [toS(M) for M in LA]; RAs = [toS(M) for M in RA]
I4s = sp.eye(4); I16s = sp.eye(16)

# ---------------- Wandalgebra (wie k854) ----------------
one = sp.eye(2)
i_g = sp.Matrix([[0, 1], [-1, 0]]); j_g = sp.Matrix([[1, 0], [0, -1]]); k_g = sp.Matrix([[0, 1], [1, 0]])
BAS = [one, i_g, j_g, k_g]
def co(M):
    return sp.Matrix([(M[0, 0] + M[1, 1]) / 2, (M[0, 1] - M[1, 0]) / 2, (M[0, 0] - M[1, 1]) / 2, (M[0, 1] + M[1, 0]) / 2])
def Lm(x): return sp.Matrix.hstack(*[co(x * b) for b in BAS])
def Rm(x): return sp.Matrix.hstack(*[co(b * x) for b in BAS])
def Adm(x): return sp.Matrix.hstack(*[co(x * b * x.inv()) for b in BAS])
nmap = {'i': i_g, 'j': j_g, 'k': k_g}
Kws = (Lm(i_g) - Rm(i_g)) / 2            # K_w = ad(i)/2
def npm(M): return np.array(M.tolist(), dtype=complex)
Kwn = npm(Kws).real
Ln = {n: npm(Lm(x)) for n, x in nmap.items()}; Rn = {n: npm(Rm(x)) for n, x in nmap.items()}
Adn = {n: npm(Adm(x)) for n, x in nmap.items()}
AD = {'Ad(i)': Adm(i_g), 'Ad(j)': Adm(j_g), 'Ad(k)': Adm(k_g)}

# ---------------- exakte Hilfen (wie k854) ----------------
def sysm(Pm, Q): return sp.kronecker_product(Pm.T, I4s) - sp.kronecker_product(I16s, Q)
def exact_null(M):
    dm = DomainMatrix.from_Matrix(M.applyfunc(sp.expand)).convert_to(sp.QQ_I)
    ns = dm.nullspace().to_Matrix()
    return [ns[r, :].T for r in range(ns.shape[0])]
def Dsym(v): return sp.Matrix(4, 16, lambda r, c: v[c * 4 + r])
def vecs(D): return sp.Matrix(64, 1, lambda q, _: D[q % 4, q // 4])        # Spalten gestapelt (vec_col)
def srank(M): return DomainMatrix.from_Matrix(M.applyfunc(sp.expand)).convert_to(sp.QQ_I).rank()

# ---------------- numerische Hilfen ----------------
def rk(M, tol=TOL):
    s = np.linalg.svd(M, compute_uv=False)
    return int((s > tol * s[0]).sum()) if s[0] > 1e-12 else 0
def Dof(v): return v.reshape(16, 4).T
def vecD(D): return D.T.reshape(-1)
def Mlin(Pm, Q): return np.kron(np.asarray(Pm).T.astype(complex), np.eye(4)) - np.kron(np.eye(16), Q)
def null_c(blocks, tol=TOL):
    if not blocks: return np.eye(64, dtype=complex)
    H = sum((lambda M: M.conj().T @ M)(Mlin(Pm, Q)) for Pm, Q in blocks)
    w, V = np.linalg.eigh(H); return V[:, w < tol]
def rank_kern(D): return rk(D), rk(D[:, [0, 8]])
def interdim(B1, B2, tol=1e-8):
    if B1.shape[1] == 0 or B2.shape[1] == 0: return 0
    s = np.linalg.svd(np.hstack([B1, B2]), compute_uv=False)
    return B1.shape[1] + B2.shape[1] - int((s > tol * s[0]).sum())

blocksK = [(JB, Ln['j']), (X, Rn['j'])]
Vi = null_c(blocksK + [(C16, Adn['i'])]); Vk = null_c(blocksK + [(C16, Adn['k'])]); Vj = null_c(blocksK + [(C16, Adn['j'])]); K16 = null_c(blocksK)
SPACES = [('Klein16', K16), ('V_i', Vi), ('V_k', Vk)]
psi = -expm(rad(120) * G)
psi2 = psi @ psi

def Yvec(n):
    """Y = ad(n)/2 = (L(n) - R(n))/2 fuer reelle n (16-Vektor)."""
    Y = np.zeros((16, 16))
    for a in range(16):
        if n[a] != 0: Y = Y + n[a] * (LA[a] - RA[a])
    return Y / 2
def Ymat(n): return Yvec(n)
def pencil(B, Yn):
    d = B.shape[1]
    A1 = np.stack([vecD(Dof(B[:, m]) @ Yn) for m in range(d)], 1)
    A0 = np.stack([vecD(Kwn @ Dof(B[:, m])) for m in range(d)], 1)
    return A1, A0
def find_c(B, Yn, ncomp=3, ret_best=False):
    """c != 0 mit nichttrivialer Loesung t: (A1 - c A0) t = 0, t nicht im triv. Raum T = ker [A0; A1] (D Y = 0 = K_w D). Rueckgabe: Liste (c, dim, Basis N der Loesungen in D-Koordinaten von B)."""
    A1, A0 = pencil(B, Yn); d = B.shape[1]
    S = np.vstack([A0, A1]); U, s, Vh = np.linalg.svd(S, full_matrices=True); r = int((s > 1e-9 * s[0]).sum())
    Q = Vh[:r].conj().T; dp = Q.shape[1]
    out = []
    if dp == 0: return (out, 1e9) if ret_best else out
    A1r = A1 @ Q; A0r = A0 @ Q; sc = nrm(A1r) + nrm(A0r)
    cands = []
    for _ in range(ncomp):
        R = rng.normal(size=(dp, 64)) + 1j * rng.normal(size=(dp, 64))
        w = sp_eig(R @ A1r, R @ A0r, right=False)
        cands += [c for c in w if np.isfinite(c) and abs(c) > 1e-7]
    best = 1e9
    def smin(c): return np.linalg.svd(A1r - c * A0r, compute_uv=False)[-1] / (nrm(A1r) + abs(c) * nrm(A0r))
    for c in cands: best = min(best, smin(c))
    for c in cands:
        if smin(c) < 1e-9 and all(abs(c - o[0]) > 1e-6 for o in out):
            U2, s2, V2 = np.linalg.svd(A1r - c * A0r); nul = int((s2 < 1e-9 * (nrm(A1r) + abs(c) * nrm(A0r))).sum())
            Nsp = Q @ V2[len(s2) - nul:].conj().T if nul else np.zeros((d, 0))
            # s2 hat dp Elemente; nul kleinste
            Nsp = Q @ V2[dp - nul:].conj().T
            out.append((c, nul, Nsp))
    return (out, best) if ret_best else out
def near_best(B, Yn):
    """Naehe an einer Loesung: min ueber Kandidaten-c und reelles Gitter c in [-3,3] von sigma_min(A1r - c A0r)/Skala (nur diagnostisch)."""
    A1, A0 = pencil(B, Yn)
    S = np.vstack([A0, A1]); U, s, Vh = np.linalg.svd(S, full_matrices=True); r = int((s > 1e-9 * s[0]).sum()); Q = Vh[:r].conj().T
    if Q.shape[1] == 0: return 1e9
    A1r = A1 @ Q; A0r = A0 @ Q
    def smin(c):
        if abs(c) > 3.0 or abs(c) < 0.5: return 1e9       # 0.5 <= |c| <= 3 (Skala der Bestands-c: |c| = |n| = 1); c -> 0 ist die Loesung D Y = 0, kein Urbild
        return np.linalg.svd(A1r - c * A0r, compute_uv=False)[-1] / (nrm(A1r) + nrm(A0r))
    cs = list(np.linspace(-3, 3, 241)); cs = [c for c in cs if abs(c) >= 0.5]
    v = [smin(c) for c in cs]; i0 = int(np.argmin(v)); best = v[i0]
    r_ = minimize(lambda z: smin(z[0] + 1j * z[1]), [cs[i0], 0.0], method='Nelder-Mead', options=dict(xatol=1e-12, fatol=1e-15, maxiter=300))
    return min(best, r_.fun)
def nullity_c0(B, Yn):
    A1, A0 = pencil(B, Yn); s = np.linalg.svd(A1, compute_uv=False); return int((s < 1e-9 * max(s[0], 1e-300)).sum()) + max(0, A1.shape[1] - len(s))
def nvec(idx, coef):
    n = np.zeros(16)
    for a, v in zip(idx, coef): n[a] = v
    return n / nrm(n)
def nmix(d, a):
    n = np.zeros(16); n[a] = np.cos(d); n[a + 8] = np.sin(d); return n
def punten(n): return float(np.sum(n[1:8] ** 2))
def urb(B, n):
    """Urbild-Daten fuer Richtung n im Raum B: Liste (c, dim, rang, kernrang)."""
    res = find_c(B, Yvec(n)); out = []
    for c, nul, Nsp in res:
        rr = (0, 0)
        for _ in range(3):
            p_ = rng.normal(size=Nsp.shape[1]) + 1j * rng.normal(size=Nsp.shape[1]); D = Dof(B @ (Nsp @ p_)); a_ = rank_kern(D); rr = (max(rr[0], a_[0]), max(rr[1], a_[1]))
        out.append((c, nul, rr[0], rr[1]))
    return out
def fmtc(c):
    c = complex(c)
    return ("%+.4g" % c.real) if abs(c.imag) < 1e-7 else ("%+.4g%+.4gi" % (c.real, c.imag))
def fmtu(u):
    return "kein Urbild" if not u else "; ".join("c=%s dim %d Rang %d/Kern %d" % (fmtc(c), d, r, k) for c, d, r, k in u)

DETAILS = []
def G_(t): DETAILS.append(t)

P("k866 - Rechnung zum Test H593 (Richtung der Kraeuselung), numpy %s, sympy %s" % (np.__version__, sp.__version__))
P("Freier Arbeitsspeicher (vor dem Lauf, /proc/meminfo): " + str(meminfo()))
P("Seed: %d (numpy default_rng, random); Teile: %s" % (SEED, sorted(SECT)))
P()
P("== Teil 0: Grunddaten ==")
chk("0.1 L8^2 = R8^2 = -1, [L8,R8] = 0, C^2 = 1, C antikommutiert mit L8, R8 (exakt)", L8s * L8s == -I16s and R8s * R8s == -I16s and L8s * R8s == R8s * L8s
    and C16s * C16s == I16s and C16s * L8s == -L8s * C16s and C16s * R8s == -R8s * C16s)
chk("0.2 J_B = L8 C, X = R8 C, J_L = L8^-1 R8: Quadrate 1, paarweise vertauschbar", JBs * JBs == I16s and Xs * Xs == I16s and JLs * JLs == I16s and Xs == JBs * JLs
    and JBs * Xs == Xs * JBs and JBs * JLs == JLs * JBs)
chk("0.3 K_w = ad(i)/2: K_w 1 = K_w i = 0, K_w j = -k, K_w k = j", Kws[:, 0] == sp.zeros(4, 1) and Kws[:, 1] == sp.zeros(4, 1) and Kws[:, 2] == sp.Matrix([0, 0, 0, -1]) and Kws[:, 3] == sp.Matrix([0, 0, 1, 0]))
chk("0.4 Raumdimensionen: V_i = 8, V_k = 8, Klein16 = 16, V_j = 0 (Ad(j) als C-Gegenstueck)", Vi.shape[1] == 8 and Vk.shape[1] == 8 and K16.shape[1] == 16 and Vj.shape[1] == 0)
P("   dim(V_i cap V_k) = %d, dim(V_i + V_k) = %d (in Klein16 der Dimension 16)" % (interdim(Vi, Vk), 16 - interdim(Vi, Vk)))
chk("0.5 psi = -exp(120 deg G): psi^3 = 1, fixiert e0 und e8", nrm(np.linalg.matrix_power(psi, 3) - np.eye(16)) < 1e-12 and nrm(psi[:, 0] - E[0]) < 1e-12 and nrm(psi[:, 8] - E[8]) < 1e-12)
am = max(nrm(psi @ LA[a] @ np.linalg.inv(psi) - sum(psi[b, a] * LA[b] for b in range(16))) for a in range(16))
chk("0.6 psi ist Sedenionen-Automorphismus: psi L(x) psi^-1 = L(psi x) (alle Basis-x), also Y(psi n) = psi Y(n) psi^-1", am < 1e-12)
pcom = {nm: nrm(psi @ T - T @ psi) for nm, T in (('J_B', JB), ('X', X), ('J_L', JL), ('C', C16))}
P("   ||psi T - T psi||: " + ", ".join("%s %.3g" % kv for kv in pcom.items()))
P("   p_unten(psi e_a) = %s (a = 1; Bild von e_9: %s)" % (round(punten(psi[:, 1]), 6), round(punten(psi[:, 9]), 6)))
P()

# =====================================================================================
if 'a' in SECT:
    P("== Teil H593a: Urbilder fuer allgemeine Einheitsrichtungen der unteren (V_i) bzw. oberen (V_k) Haelfte ==")
    P("-- (1) numerisch, 200 Zufallsrichtungen je Haelfte (Saat 593) --")
    stat = collections.defaultdict(list)
    for half, lo in (('unten', 1), ('oben', 9)):
        for t in range(200):
            n = np.zeros(16); n[lo:lo + 7] = rng.normal(size=7); n /= nrm(n)
            for nm, B in (('V_i', Vi), ('V_k', Vk), ('Klein16', K16)):
                u = urb(B, n); stat[(half, nm)].append(u)
    for half in ('unten', 'oben'):
        for nm in ('V_i', 'V_k', 'Klein16'):
            L_ = stat[(half, nm)]; nsol = sum(1 for u in L_ if u)
            cs = sorted({(round(complex(x[0]).real, 6)) for u in L_ for x in u})
            dims = sorted({x[1] for u in L_ for x in u}); rks = sorted({(x[2], x[3]) for u in L_ for x in u})
            P("   Haelfte %-5s Raum %-8s: Urbild in %3d von 200, c-Werte %s, Loesungsdimension %s, (Rang, Kern-Rang) %s" % (half, nm, nsol, cs, dims, rks))
    chk("a1.1 untere Haelfte: Urbild in V_i fuer alle 200 Richtungen, c = +-1 (je Dimension 1, Rang 4, Kern-Rang 2); in V_k keines",
        all(len(u) == 2 and all(x[1] == 1 and x[2] == 4 and x[3] == 2 for x in u) and abs(abs(u[0][0]) - 1) < 1e-6 and abs(abs(u[1][0]) - 1) < 1e-6 and abs(u[0][0] + u[1][0]) < 1e-6 for u in stat[('unten', 'V_i')])
        and all(not u for u in stat[('unten', 'V_k')]))
    chk("a1.2 obere Haelfte: Urbild in V_k fuer alle 200 Richtungen, c = +-1 (je Dimension 1, Rang 4, Kern-Rang 2); in V_i keines",
        all(len(u) == 2 and all(x[1] == 1 and x[2] == 4 and x[3] == 2 for x in u) and abs(abs(u[0][0]) - 1) < 1e-6 and abs(abs(u[1][0]) - 1) < 1e-6 and abs(u[0][0] + u[1][0]) < 1e-6 for u in stat[('oben', 'V_k')])
        and all(not u for u in stat[('oben', 'V_i')]))
    chk("a1.3 in Klein16 (ohne C-Gleichung) dieselben Urbilder wie in V_i (unten) bzw. V_k (oben): c = +-1, Dimension 1",
        all(len(u) == 2 and all(x[1] == 1 for x in u) for u in stat[('unten', 'Klein16')]) and all(len(u) == 2 and all(x[1] == 1 for x in u) for u in stat[('oben', 'Klein16')]))
    bef("H593a", "200 Zufallsrichtungen je Haelfte: untere Haelfte Urbild in V_i %d/200 (c = +-1, Dim 1, Rang 4/Kern 2), in V_k %d/200; obere Haelfte in V_k %d/200, in V_i %d/200; Klein16 unten %d/200, oben %d/200" % (
        sum(1 for u in stat[('unten', 'V_i')] if u), sum(1 for u in stat[('unten', 'V_k')] if u), sum(1 for u in stat[('oben', 'V_k')] if u), sum(1 for u in stat[('oben', 'V_i')] if u),
        sum(1 for u in stat[('unten', 'Klein16')] if u), sum(1 for u in stat[('oben', 'Klein16')] if u)))
    # Skalierung
    n0 = np.zeros(16); n0[1:8] = rng.normal(size=7); n0 /= nrm(n0)
    u2 = urb(Vi, 2.5 * n0); chk("a1.4 nicht normiertes n = 2.5 n_hat: c = +-2.5 (c ist die Norm von n)", len(u2) == 2 and sorted(abs(complex(x[0])) for x in u2) == sorted([2.5, 2.5]) or all(abs(abs(complex(x[0])) - 2.5) < 1e-6 for x in u2))
    P()
    P("-- (2) exakt (sympy, QQ(i)): die Gerade D_n als affine Abbildung von n; Gauge D(1)[0,0] = 1/2 --")
    t0 = time.time()
    NS_i = exact_null(sp.Matrix.vstack(*[sysm(Pm, Q) for Pm, Q in [(JBs, Lm(j_g)), (Xs, Rm(j_g)), (C16s, AD['Ad(i)'])]]))
    NS_k = exact_null(sp.Matrix.vstack(*[sysm(Pm, Q) for Pm, Q in [(JBs, Lm(j_g)), (Xs, Rm(j_g)), (C16s, AD['Ad(k)'])]]))
    P("   exakte Basen: dim V_i = %d, dim V_k = %d (%.1f s)" % (len(NS_i), len(NS_k), time.time() - t0))
    def sp_blocks(NS_name):
        return [(JBs, Lm(j_g)), (Xs, Rm(j_g)), (C16s, AD['Ad(i)'] if NS_name == 'V_i' else AD['Ad(k)'])]
    def in_space(D, nm):
        return all((D * Pm - Q * D) == sp.zeros(4, 16) for Pm, Q in sp_blocks(nm))
    def exact_line(nm, aidx, sgn):
        """Loesung D (4x16) in Raum nm fuer n = sgn*e_a, c = +1 (c = sgn... siehe unten): D Y(n) = c K_w D mit c = +1; Gauge D[0,0] = 1/2"""
        n = sgn * sp.Integer(1)
        Ys = n * (LAs[aidx] - RAs[aidx]) / 2
        M = sp.Matrix.vstack(*([sysm(Pm, Q) for Pm, Q in sp_blocks(nm)] + [sysm(Ys, Kws)]))
        ns = exact_null(M)
        if len(ns) != 1: return None, len(ns)
        D = Dsym(ns[0]); D = (D / D[0, 0] / 2).applyfunc(sp.simplify) if D[0, 0] != 0 else D
        return D, 1
    ymat = {b: (LAs[b] - RAs[b]) / 2 for b in range(1, 16)}
    for nm, rng_a in (('V_i', range(1, 8)), ('V_k', range(9, 16))):
        Dp = {}; Dm_ = {}; okdim = True
        for a in rng_a:
            Dp[a], d1 = exact_line(nm, a, 1); Dm_[a], d2 = exact_line(nm, a, -1)
            if Dp[a] is None or Dm_[a] is None: okdim = False
        chk("a2.%s.0 exakt: fuer n = +e_a und n = -e_a (c = +1) je genau eine Gerade D in %s (a = %d..%d), D[0,0] != 0" % (nm, nm, rng_a[0], rng_a[-1]), okdim)
        D0s = [(Dp[a] + Dm_[a]) / 2 for a in rng_a]
        Das = {a: (Dp[a] - Dm_[a]) / 2 for a in rng_a}
        chk("a2.%s.1 exakt: D_0 = (D(+e_a) + D(-e_a))/2 ist von a unabhaengig; in %s; Kern-Teil von D_a null; D_0 hat Rang 2" % (nm, nm),
            all(D0s[0] == d_ for d_ in D0s) and in_space(D0s[0], nm) and all(in_space(Das[a], nm) for a in rng_a) and all(kernpart == sp.zeros(4, 2) for kernpart in [Das[a][:, [0, 8]] for a in rng_a]) and srank(D0s[0]) == 2)
        D0 = D0s[0]
        P("     D_0 (Spalten e0, e8): %s | %s ; Richtungsteil von D_0: %s" % (list(D0[:, 0]), list(D0[:, 8]), 'null' if all(D0[:, c] == sp.zeros(4, 1) for c in range(16) if c not in (0, 8)) else 'nicht null'))
        # Identitaeten
        ids1 = all((D0 * ymat[b] - Kws * Das[b]) == sp.zeros(4, 16) for b in rng_a)
        ids2 = all((Das[a] * ymat[b] + Das[b] * ymat[a] - (2 * Kws * D0 if a == b else sp.zeros(4, 16))) == sp.zeros(4, 16) for a in rng_a for b in rng_a)
        chk("a2.%s.2 exakt: (i) D_0 y_b = K_w D_b fuer alle b; (ii) D_a y_b + D_b y_a = 2 delta_ab K_w D_0 (y_b = ad(e_b)/2)" % nm, ids1 and ids2)
        # symbolisch: D(n) = D_0 + c sum n_a D_a erfuellt D Y(n) = c K_w D modulo |n|^2 = 1
        nsym = sp.symbols('n1:8', real=True) if nm == 'V_i' else sp.symbols('m1:8', real=True)
        sumsq = sum(x ** 2 for x in nsym); okS = True
        Yn = sum((nsym[q] * ymat[a] for q, a in enumerate(rng_a)), sp.zeros(16, 16))
        for c in (1, -1):
            Dn = D0 + c * sum((nsym[q] * Das[a] for q, a in enumerate(rng_a)), sp.zeros(4, 16))
            Rr = (Dn * Yn - c * Kws * Dn).applyfunc(sp.expand)
            Rr = Rr.applyfunc(lambda e: sp.expand(e.subs(nsym[-1] ** 2, 1 - sum(x ** 2 for x in nsym[:-1]))))
            okS = okS and Rr == sp.zeros(4, 16)
        chk("a2.%s.3 SYMBOLISCH (sympy, 7 Symbole, Rest modulo n.n = 1): D(n) = D_0 + c sum_a n_a D_a loest D Y(n) = c K_w D fuer c = +1 und c = -1 und alle Einheits-n der Haelfte" % nm, okS)
        # Injektivitaet / Linearitaet
        Mrk = sp.Matrix.hstack(*[vecs(Das[a]) for a in rng_a]); rk7 = srank(Mrk)
        chk("a2.%s.4 exakt: die sieben D_a sind linear unabhaengig (Rang %d von 7), also n -> D_n = D_0 + c sum n_a D_a ist injektiv, verschiedene n geben verschiedene Geraden" % (nm, rk7), rk7 == 7)
        chk("a2.%s.5 exakt: D_0 und die D_a liegen in %s; D_0 (Kern-Gerade) von n unabhaengig, also n -> D_n affin, nicht linear (D_n(c=+1) und D_n(c=-1) = D_(-n)(c=+1) verschiedene Geraden)" % (nm, nm), rk7 == 7 and Das[rng_a[0]] != sp.zeros(4, 16))
        globals()['D0_' + nm] = D0; globals()['Das_' + nm] = Das
        bef("H593a", "%s: D_n = D_0 + c sum_a n_a D_a (affin; D_0 Rang 2 = Kern-Gerade D1, D(1) = D(e8)-Teil, D_a Rang 2 reine Richtungsteile, sieben D_a linear unabhaengig; exakt und symbolisch mit n.n = 1)" % nm)
    chk("a2.6 exakt: D_0 der oberen Haelfte (V_k) ist gleich D_0 der unteren Haelfte (V_i) (dieselbe Kern-Gerade D1)", globals()['D0_V_i'] == globals()['D0_V_k'])
    P("   Zusammenhang der D_a: D_a(V_k) und D_a(V_i) sind verschieden (anderer Raum); Vergleich ueber Vorzeichen-Operator Sigma (a3.4 in k854) nicht Teil dieses Tests")
    P()
    P("-- (3) exakt: rationale Einheitsrichtungen, vollstaendiger Nullraum bei c = +1 und c = -1, Spektrum der c --")
    rats = [((1, 2, 2, 0, 0, 0, 0), 3), ((2, 3, 6, 0, 0, 0, 0), 7), ((1, 1, 1, 1, 2, 2, 2), 4), ((1, 2, 2, 4, 0, 0, 0), 5), ((3, 4, 0, 0, 0, 0, 0), 5)]
    def exact_c_spec(NSb, Ys, ntry=2):
        d = len(NSb); A1 = sp.Matrix.hstack(*[vecs(Dsym(b) * Ys) for b in NSb]); A0 = sp.Matrix.hstack(*[vecs(Kws * Dsym(b)) for b in NSb])
        cs = sp.symbols('cc'); pols = []
        for _ in range(ntry):
            Rm_ = sp.Matrix(d, 64, lambda r, c: random.randint(-3, 3))
            M = (Rm_ * A1 - cs * Rm_ * A0).applyfunc(sp.expand)
            pols.append(sp.Poly(M.det(method='berkowitz'), cs, domain=sp.QQ_I))
        g = pols[0]
        for q in pols[1:]: g = g.gcd(q)
        return g, cs, [q.degree() for q in pols]
    for half, NSb, nm, lo in (('unten', NS_i, 'V_i', 1), ('oben', NS_k, 'V_k', 9)):
        for (ci, den) in rats:
            vec = [sp.Rational(x, den) for x in ci]
            Ys = sum((vec[q] * ymat[lo + q] for q in range(7)), sp.zeros(16, 16))
            dims = []; infos = []
            for c in (1, -1):
                M = sp.Matrix.vstack(*([sysm(Pm, Q) for Pm, Q in sp_blocks(nm)] + [sysm(Ys, c * Kws)]))
                ns = exact_null(M); dims.append(len(ns))
                if ns:
                    mem = sum((ns[q] * (q + 1 + I_) for q in range(len(ns))), sp.zeros(64, 1)); Dm = Dsym(mem)
                    infos.append((srank(Dm), srank(Dm[:, [0, 8]]), (Kws * Dm).applyfunc(sp.expand) != sp.zeros(4, 16)))
            ok = dims == [1, 1] and all(i_ == (4, 2, True) for i_ in infos)
            chk("a3.%s n=%s/%d (exakt): Nullraum bei c = +1 und c = -1 je Dimension 1, Rang 4, Kern-Rang 2, K_w D != 0 (Dimensionen %s, %s)" % (nm, ci, den, dims, infos), ok)
    # Gegenraum: untere Richtung in V_k, obere in V_i
    for (ci, den) in rats[:2]:
        vec = [sp.Rational(x, den) for x in ci]
        for half, NSb, nm, lo in (('unten', NS_k, 'V_k', 1), ('oben', NS_i, 'V_i', 9)):
            Ys = sum((vec[q] * ymat[lo + q] for q in range(7)), sp.zeros(16, 16))
            dd = [len(exact_null(sp.Matrix.vstack(*([sysm(Pm, Q) for Pm, Q in sp_blocks(nm)] + [sysm(Ys, c * Kws)])))) for c in (1, -1)]
            chk("a3.x n=%s/%d, Richtung %s in %s (exakt): bei c = +-1 kein Nullraum (%s)" % (ci, den, half, nm, dd), dd == [0, 0])
    P("   Exaktes c-Spektrum (gcd zweier komprimierter Determinanten det(R A1 - c R A0), R zufaellig ganzzahlig; wahre c sind Nullstellen des gcd):")
    t0 = time.time()
    for (nm, NSb, lo, ci, den) in (('V_i', NS_i, 1, rats[0][0], rats[0][1]), ('V_i', NS_i, 1, rats[1][0], rats[1][1]), ('V_k', NS_k, 1, rats[0][0], rats[0][1]), ('V_k', NS_k, 9, rats[0][0], rats[0][1])):
        vec = [sp.Rational(x, den) for x in ci]; Ys = sum((vec[q] * ymat[lo + q] for q in range(7)), sp.zeros(16, 16))
        g, cs, degs = exact_c_spec(NSb, Ys)
        P("     Raum %s, n=%s/%d in Haelfte lo=%d: Grade der Determinanten %s, gcd = %s" % (nm, ci, den, lo, degs, sp.factor_list(g.as_expr(), extension=I_) if g.degree() > 0 else g.as_expr()))
        if nm == 'V_i' and lo == 1: chk("a3.s1 gcd hat die Nullstellen c = +1, -1 und keine weiteren (V_i, untere Richtung)", sp.Poly(g.as_expr(), cs).degree() == 2 and g.as_expr().subs(cs, 1) == 0 and g.as_expr().subs(cs, -1) == 0)
        if nm == 'V_k' and lo == 1: chk("a3.s2 gcd ist konstant (kein c) fuer untere Richtung in V_k", g.degree() <= 0)
        if nm == 'V_k' and lo == 9: chk("a3.s3 gcd hat die Nullstellen c = +1, -1 und keine weiteren (V_k, obere Richtung)", g.degree() == 2 and g.as_expr().subs(cs, 1) == 0 and g.as_expr().subs(cs, -1) == 0)
    P("   (Zeit %.1f s)" % (time.time() - t0))
    G_("G1  Urbild-Gleichung D Y = c K_w D mit Y = ad(n)/2 = (L(n) - R(n))/2, n reell, n.n = 1 (|n| in 14-dim Richtungsraum, e8 ausgenommen); c wird frei gelassen (komplex erlaubt) und als Eigenwert des Paares (A1, A0) gesucht (Kandidaten aus drei zufaellig komprimierten quadratischen Pencils, danach Pruefung mit sigma_min < 1e-9 des vollen Pencils). 'Urbild' = nichttriviale Loesung ausserhalb T = ker [K_w D; D Y] (D Y = 0 = K_w D), c != 0; Rang 4/Kern-Rang 2 wird am Zufallselement des Loesungsraums gemessen.")
    G_("G2  Gauge der Geraden D_n: D[0,0] = 1/2 (die Kern-Gerade D1 hat D(1) = (1/2, 0, 0, 0)); D_0 ist dann konstant (n-unabhaengig).")
    G_("G3  Exaktes c-Spektrum: gcd zweier Determinanten von zufaellig (ganzzahlig, -3..3) komprimierten Pencils; die wahren c sind Nullstellen des gcd (obere Schranke), die wahren Nullstellen werden durch die exakten Nullraeume bestaetigt. Rationale Einheitsrichtungen aus pythagoraeischen Vielfachen (3, 7, 4, 5, 5).")
    P()

# =====================================================================================
BEST = [0, np.pi / 12, np.pi / 6, np.pi / 4, np.pi / 3, np.pi / 2, 2 * np.pi / 3, 2 / 9]
BESTN = ['0', 'pi/12', 'pi/6', 'pi/4', 'pi/3', 'pi/2', '2pi/3', '2/9 (Brannen)']
def CT(t): return expm(t * G) @ C16 @ expm(-t * G)
if 'b' in SECT:
    P("== Teil H593b: Mischfamilie n(delta; a) = cos(delta) e_a + sin(delta) e_(a+8), a = 1..7, in Klein16 (und V_i, V_k als Kontrolle) ==")
    P("-- (1) feines Raster delta = k*pi/720, k = 0..720, a = 1..7, drei Raeume --")
    t0 = time.time(); hits = {nm: collections.defaultdict(list) for nm, _ in SPACES}
    for a in range(1, 8):
        for k in range(721):
            n = nmix(k * np.pi / 720, a)
            for nm, B in SPACES:
                u = urb(B, n)
                if u: hits[nm][a].append((k, u))
    P("   Laufzeit %.1f s" % (time.time() - t0))
    for nm, _ in SPACES:
        for a in range(1, 8):
            ks = [k for k, _u in hits[nm][a]]
            P("   Raum %-8s a = %d: Rasterpunkte mit Urbild (k, delta = k pi/720): %s" % (nm, a, ks))
    for nm in ('Klein16', 'V_i', 'V_k'):
        allk = sorted({tuple(k for k, _u in hits[nm][a]) for a in range(1, 8)})
        P("   Raum %-8s: Menge der Treffer-k ueber die sieben a identisch: %s" % (nm, 'ja' if len(allk) == 1 else 'nein (%s)' % allk))
    chk("b1.1 Klein16: Urbild genau bei delta in {0, pi/2, pi} (k = 0, 360, 720), fuer jedes a = 1..7, sonst auf dem Raster nirgends", all([k for k, _u in hits['Klein16'][a]] == [0, 360, 720] for a in range(1, 8)))
    chk("b1.2 V_i (Kontrolle): Urbild nur bei delta in {0, pi} (k = 0, 720); V_k: nur bei delta = pi/2 (k = 360)", all([k for k, _u in hits['V_i'][a]] == [0, 720] for a in range(1, 8)) and all([k for k, _u in hits['V_k'][a]] == [360] for a in range(1, 8)))
    for a in (1,):
        for k, u in hits['Klein16'][a]: P("      Klein16, a = 1, k = %d (delta = %.4f): %s" % (k, k * np.pi / 720, fmtu(u)))
    bef("H593b", "Raster 721 Werte x a = 1..7: Klein16-Urbild genau bei delta = 0, pi/2, pi (k = 0, 360, 720) fuer alle sieben a (Trefferzahl je a: %s), V_i nur bei 0 und pi, V_k nur bei pi/2; kein Kontinuum auf dem Raster" % [len(hits['Klein16'][a]) for a in range(1, 8)])
    P()
    P("-- (2) Bestandswinkel und Pruefwinkel, alle a = 1..7: Urbild ja/nein, Naehe an einer Loesung (diagnostisch) --")
    tabb = {}
    for dn, d in zip(BESTN, BEST):
        row = {}
        for nm, B in SPACES:
            us = [urb(B, nmix(d, a)) for a in range(1, 8)]
            nb = min(near_best(B, Yvec(nmix(d, a))) for a in range(1, 8))
            row[nm] = (sum(1 for u in us if u), nb, us)
        tabb[dn] = row
        c0 = [nullity_c0(K16, Yvec(nmix(d, a))) for a in range(1, 8)]
        P("   delta = %-14s (%.6f): Klein16: Urbild bei %d/7 a, kleinste Naehe %.3g | V_i: %d/7, %.3g | V_k: %d/7, %.3g | dim ker(D -> D Y) (c = 0, Klein16) je a = %s" % (dn, d, row['Klein16'][0], row['Klein16'][1], row['V_i'][0], row['V_i'][1], row['V_k'][0], row['V_k'][1], c0))
    chk("b2.1 Bestandswinkel: Klein16-Urbild nur bei delta = 0 und pi/2 (alle a); bei pi/12, pi/6, pi/4, pi/3, 2pi/3 und 2/9 bei keinem a", all(tabb[dn]['Klein16'][0] == (7 if dn in ('0', 'pi/2') else 0) for dn in BESTN))
    P("   Naehe (diagnostisch): die kleinste Naehe der Nicht-Loesungen liegt bei %.3g (Mindestabstand ueber alle Bestandswinkel ohne Loesung, Klein16), Loesungen bei < 1e-9" % min(tabb[dn]['Klein16'][1] for dn in BESTN if dn not in ('0', 'pi/2')))
    P("   Lokale Struktur bei delta = 0 (Klein16, a = 1): Naehe(delta) fuer kleine delta (Gerade, kein Plateau = isolierter Punkt):")
    for d in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5):
        P("      delta = %.0e : Naehe %.3g ; Naehe/delta = %.3g" % (d, near_best(K16, Yvec(nmix(d, 1))), near_best(K16, Yvec(nmix(d, 1))) / d))
    bef("H593b", "Bestandswinkel (alle a): Klein16-Urbild nur bei delta = 0 (a = 1..7: 7/7) und delta = pi/2 (7/7); pi/12, pi/6, pi/4, pi/3, 2pi/3 und 2/9: 0/7; kleinste Naehe der Nicht-Loesungen %.3g" % min(tabb[dn]['Klein16'][1] for dn in BESTN if dn not in ('0', 'pi/2')))
    P()
    P("-- (3) C-Gleichung der Urbilder bei delta = 0 und pi/2 (Klein16, a = 1): Schnitt des Loesungsraums mit V_i, V_k --")
    for dn, d in (('0', 0.0), ('pi/2', np.pi / 2), ('pi', np.pi)):
        n = nmix(d, 1); res = find_c(K16, Yvec(n))
        for c, nul, Nsp in res:
            Dsp = K16 @ Nsp
            ci_ = interdim(Dsp, Vi); ck_ = interdim(Dsp, Vk)
            D = Dof(Dsp[:, 0]); P("      delta = %-5s c = %s: Loesungsdimension %d, Rang/Kern-Rang %s, Schnitt mit V_i: %d, mit V_k: %d, mit V_j: 0 (V_j = {0})" % (dn, fmtc(c), nul, rank_kern(D), ci_, ck_))
    chk("b3.1 delta = 0: Loesungsraum (c = +-1) liegt ganz in V_i (Schnitt 1 von 1), nicht in V_k; delta = pi/2: ganz in V_k, nicht in V_i",
        all(interdim(K16 @ Nsp, Vi) == 1 and interdim(K16 @ Nsp, Vk) == 0 for c, nul, Nsp in find_c(K16, Yvec(nmix(0.0, 1)))) and all(interdim(K16 @ Nsp, Vk) == 1 and interdim(K16 @ Nsp, Vi) == 0 for c, nul, Nsp in find_c(K16, Yvec(nmix(np.pi / 2, 1)))))
    P("      Hinweis: V_i und V_k schneiden sich in Dimension %d; Klein16 = V_i + V_k (Summe)." % interdim(Vi, Vk))
    bef("H593b", "C-Gleichung: delta = 0 -> D in V_i (D C = Ad(i) D, Ad(i) wirkt als Drehsinn erhaltend); delta = pi/2 -> D in V_k (D C = Ad(k) D, Drehsinn kehrt um); Ad(j) nie (V_j = {0}); kein Urbild mit anderer C-Wirkung")
    P()
    P("-- (4) gedrehte Konjugation C_t = exp(tG) C exp(-tG): gibt es t, fuer das die Urbild-D bei delta = 0 / pi/2 ein D C_t = Ad(x) D tragen? --")
    for dn, d, B in (('0', 0.0, Vi), ('pi/2', np.pi / 2, Vk)):
        c, nul, Nsp = find_c(K16, Yvec(nmix(d, 1)))[0]; D = Dof(K16 @ Nsp[:, 0]); Dp_ = np.linalg.pinv(D)
        sols = []; ninv = 0; ts = np.linspace(0, 4 * np.pi, 2881, endpoint=False)
        for t in ts:
            Ct = CT(t); M = D @ Ct; res = nrm(M - (M @ Dp_) @ D) / nrm(M)
            if res < 1e-8:
                ninv += 1; A = M @ Dp_; nm_ = min((nrm(A - Adn[x]), x) for x in 'ijk')
                if nm_[0] < 1e-6: sols.append((round(float(t), 4), nm_[1]))
        P("      D (delta = %s, a = 1): t in [0, 4 pi), 2881 Punkte: Zeilenraum von D unter C_t invariant bei %d Punkten (D hat nur Spalten e0, e1, e8, e9, G erhaelt diesen Raum: daher immer); D C_t = Ad(x) D mit x in {i,j,k} bei %d Punkten: %s" % (dn, ninv, len(sols), sols[:12]))
        globals().setdefault('B4SOL', []).append(sols)
    chk("b4.1 D C_t = Ad(x) D nur bei t = 0 (delta = 0: x = i; delta = pi/2: x = k) und bei keinem weiteren Rasterpunkt t in (0, 4pi)", len(B4SOL[0]) >= 1 and B4SOL[0][0] == (0.0, 'i') and B4SOL[1][0] == (0.0, 'k') and all(len(q) == 1 for q in B4SOL))
    P("      (Periode von exp(tG): Eigenwerte von G sind +-3i/2, +-i/2, also exp(tG) hat Periode 4 pi; C_t hat Periode 2 pi in t, falls C und -1 gleichwertig; Raster deckt 4 pi ab)")
    P("      Konjugation Y -> C_t^-1 Y C_t: Rest gegen die ad-Form (Teil c).")
    G_("G4  Mischfamilie n(delta; a): a = 1..7; Raster delta = k pi/720, k = 0..720 (delta und delta + pi geben n und -n, c -> -c, daher [0, pi]). Existenz = find_c-Treffer (sigma_min < 1e-9 relativ). 'Naehe' = Minimum ueber die Kandidaten-c, ein reelles Gitter c in [-3,3] (241 Punkte) und eine Nelder-Mead-Verfeinerung in der komplexen c-Ebene von sigma_min(A1r - c A0r)/(|A1r| + |A0r|) mit 0.5 <= |c| <= 3 (diagnostisch, kein Beweis des Fehlens); 0.5 <= |c| <= 3 beschraenkt (erster Lauf ohne Schranken: Naehe ~ 1e-16 bei delta = pi/4 war ein Artefakt von c -> 0, der Loesung D Y = 0 ausserhalb der Urbild-Bedingung c != 0; siehe k866_out_lauf1_fehlerhaft.txt), Nenner |A1r| + |A0r|.")
    G_("G5  'Brannen-Winkel' = 2/9 rad (Pruefwinkel, nicht rueckwaerts bestimmt, nur als eine Stelle der Mischfamilie).")
    G_("G6  Gedrehte Konjugation C_t = exp(tG) C exp(-tG), t in [0, 4 pi) auf 2881 Punkten (Eigenwerte von G: +-3i/2, +-i/2); Test: D C_t (1 - D^+ D) = 0 (Zeilenraum von D invariant), dann A = D C_t D^+ mit Ad(x) verglichen.")
    P()

# =====================================================================================
def adspan14():
    return np.stack([vecD(((LA[a] - RA[a]) / 2)) for a in range(16) if a not in (0, 8)], 1)
DIRS = [a for a in range(16) if a not in (0, 8)]
def conj_dirs(T, inv_side):
    """Bild von Y(e_a) = ad(e_a)/2 unter T^-1 Y T (inv_side=0) bzw. T Y T^-1 (inv_side=1), projiziert auf die ad-Form (14 Richtungen). Rueckgabe: Koeffizientenmatrix N (14x14), relativer Rest je Richtung."""
    Ti = np.linalg.inv(T); S = adspan14(); cols = []; res = []
    for a in DIRS:
        Y = (LA[a] - RA[a]) / 2; Z = (Ti @ Y @ T) if inv_side == 0 else (T @ Y @ Ti)
        co_, *_ = np.linalg.lstsq(S, vecD(Z), rcond=None); r = nrm(S @ co_ - vecD(Z)) / nrm(Z); cols.append(co_); res.append(r)
    return np.array(cols).T, np.array(res)
if 'c' in SECT:
    P("== Teil H593c: Wirkung der Bestandsoperationen auf die Paare (n, D_n) ==")
    P("Regel: D Y = c K_w D, D' = D T  =>  D' (T^-1 Y T) = c K_w D'; also gehoert zu D T die Y' = T^-1 Y T (und zu D T^-1 die T Y T^-1).")
    OPS = [('psi', psi), ('psi^2', psi2), ('J_B', JB), ('X', X), ('J_L', JL), ('C', C16), ('L8', L8), ('R8', R8),
           ('C_1 = psi C psi^-1', psi @ C16 @ np.linalg.inv(psi)), ('C_2 = psi^2 C psi^-2', psi2 @ C16 @ np.linalg.inv(psi2))]
    for t_, nm_ in ((2 * np.pi / 3, '2pi/3'), (np.pi / 3, 'pi/3'), (np.pi / 2, 'pi/2'), (np.pi, 'pi'), (1.0, '1.0 (generisch)'), (4 * np.pi / 3, '4pi/3')):
        OPS.append(('exp(tG), t=' + nm_, expm(t_ * G)))
    SPA = [('V_i', Vi), ('V_k', Vk), ('Klein16', K16)]
    def act(B, T): return np.stack([vecD(Dof(B[:, m]) @ T) for m in range(B.shape[1])], 1)
    table = {}
    P("-- (1) Raumabbildung D -> D T und D -> D T^-1: Dimension des Schnitts (V T) cap W; (V ist 8- bzw. 16-dim.) --")
    for nm, T in OPS:
        Ti = np.linalg.inv(T); row = {}
        for sn, B in SPA:
            for lab, TT_ in (('T', T), ('T^-1', Ti)):
                BT = act(B, TT_); row[(sn, lab)] = [interdim(BT, W) for _, W in SPA]
        table[nm] = row
        P("   %-24s V_i T cap (V_i, V_k, Klein16) = %s | V_k T cap (..) = %s | Klein16 T cap Klein16 = %d | (T^-1: V_i %s, V_k %s)" % (nm, row[('V_i', 'T')], row[('V_k', 'T')], row[('Klein16', 'T')][2], row[('V_i', 'T^-1')], row[('V_k', 'T^-1')]))
    P("-- (2) Wirkung auf die Richtungen: T^-1 Y(e_a) T in der ad-Form? (14x14-Matrix N_T, Rest) --")
    Ninfo = {}
    for nm, T in OPS:
        for side in (0, 1):
            N_, res = conj_dirs(T, side)
            Ninfo[(nm, side)] = (N_, res)
        N_, res = Ninfo[(nm, 0)]; N2, res2 = Ninfo[(nm, 1)]
        adform = res.max() < 1e-8
        if adform:
            lo = N_[:, :7]; hi = N_[:, 7:]
            pl = [float(np.sum(N_[:7, q] ** 2)) for q in range(14)]
            ev = np.linalg.eigvals(N_); n_p1 = int(np.sum(abs(ev - 1) < 1e-8)); n_m1 = int(np.sum(abs(ev + 1) < 1e-8))
            orth = nrm(N_.T @ N_ - np.eye(14)) < 1e-8
            preserve = all(abs(p - 1) < 1e-8 for p in pl[:7]) and all(abs(p) < 1e-8 for p in pl[7:])
            P("   %-24s ad-Form JA (Rest %.1e), N_T orthogonal %s; p_unten(Bild von e_1..e_7) = %s, p_unten(Bild von e_9..e_15) = %s; Eigenwert +1: %d, -1: %d; Haelften erhalten: %s" % (nm, res.max(), orth, np.round(pl[:7], 4).tolist(), np.round(pl[7:], 4).tolist(), n_p1, n_m1, preserve))
            if nm == 'C':
                chk("c2.C C Y(e_a) C = +Y(e_a) fuer a unten, -Y(e_a) fuer a oben: C fixiert jede Richtung bis auf Vorzeichen", np.allclose(np.diag(N_), [1] * 7 + [-1] * 7, atol=1e-9) and nrm(N_ - np.diag(np.diag(N_))) < 1e-9)
        else:
            Sp = adspan14(); Z = np.stack([vecD(np.linalg.inv(T) @ ((LA[a] - RA[a]) / 2) @ T) for a in DIRS], 1)
            P("   %-24s ad-Form NEIN: Rest des Bildes von Y(e_a) gegen die ad-Form: min %.3f, max %.3f, mittel %.3f (T^-1 Y T)" % (nm, res.min(), res.max(), res.mean()))
    P("-- (3) exp(tG): fuer welche t ist die Konjugation ad-treu? (Raster t = k*4pi/720, Richtung e_1) --")
    ts = np.linspace(0, 4 * np.pi, 720, endpoint=False); good = []
    for t in ts:
        T = expm(t * G); Ti = np.linalg.inv(T); Y = (LA[1] - RA[1]) / 2; S = adspan14(); Z = Ti @ Y @ T
        co_, *_ = np.linalg.lstsq(S, vecD(Z), rcond=None); r = nrm(S @ co_ - vecD(Z)) / nrm(Z)
        if r < 1e-8: good.append(round(float(t), 4))
    P("   ad-treu bei t = %s (Vielfache von 4pi/720 = %.4f)" % (good, 4 * np.pi / 720))
    chk("c3.1 ad-treu nur bei t in {0, 2pi/3, 4pi/3, ...} (t = 2 pi k / 3 mod 4 pi: exp(tG) = +-psi^k)", all(any(abs(t - m * 2 * np.pi / 3) < 1e-3 for m in range(0, 7)) for t in good) and len(good) >= 2)
    P("-- (4) Paare unter T: Zufallsprobe, NPAIR = 30 untere n mit D_n in V_i (c = +1), D' = D_n T, Y' = T^-1 Y T; Raumzugehoerigkeit von D' und Anteil der ad-Form --")
    pairres = {}; NPAIR = 30
    for nm, T in OPS:
        mem = collections.Counter(); admax = 0
        Ti = np.linalg.inv(T)
        for _ in range(NPAIR):
            n = np.zeros(16); n[1:8] = rng.normal(size=7); n /= nrm(n); res = find_c(Vi, Yvec(n))
            c, nul, Nsp = [r for r in res if r[0].real > 0][0]; D = Dof(Vi @ Nsp[:, 0]); Dp = D @ T; v = vecD(Dp)
            for sn, B in SPA:
                pr = B @ (np.linalg.pinv(B) @ v); mem[sn] += int(nrm(pr - v) < 1e-8 * nrm(v))
            Yp = Ti @ Yvec(n) @ T; co_, *_ = np.linalg.lstsq(adspan14(), vecD(Yp), rcond=None); admax = max(admax, nrm(adspan14() @ co_ - vecD(Yp)) / nrm(Yp))
        pairres[nm] = (dict(mem), admax)
        P("   %-24s D_n T in V_i: %3d/%d, in V_k: %3d/%d, in Klein16: %3d/%d; max Rest von T^-1 Y T gegen ad-Form: %.2e" % (nm, mem['V_i'], NPAIR, mem['V_k'], NPAIR, mem['Klein16'], NPAIR, admax))
    P("-- (5) Kopien-Konjugationen: Raeume {D: D J_B = L(j) D, D X = R(j) D, D C_m = A D} und Urbilder (Standard-Rahmen) --")
    for m in (0, 1, 2):
        Cm = np.linalg.matrix_power(psi, m) @ C16 @ np.linalg.inv(np.linalg.matrix_power(psi, m))
        for an in ('i', 'j', 'k'):
            B = null_c(blocksK + [(Cm, Adn[an])]); P("   m = %d, A = Ad(%s): Raumdimension %d%s" % (m, an, B.shape[1], '' if B.shape[1] == 0 else '; Urbild fuer e_1: ' + fmtu(urb(B, nvec([1], [1]))) + ' | fuer e_9: ' + fmtu(urb(B, nvec([9], [1])))))
    P("-- (6) Stabilisator: welche Operationen erhalten die Menge der Paare (D' in V_i bzw. V_k und Y' = ad(n') mit n' in derselben Haelfte)? --")
    stab = []
    for nm, T in OPS:
        mem, admax = pairres[nm]; N_, res = Ninfo[(nm, 0)]
        ok = admax < 1e-8 and (mem.get('V_i', 0) == NPAIR or mem.get('V_k', 0) == NPAIR)
        stab.append((nm, ok))
    P("   erhalten Paare in V_i oder V_k mit ad-Form: %s" % [nm for nm, ok in stab if ok])
    P("   erhalten sie zugleich die Haelften: C (alle Richtungen fest, bis auf Vorzeichen)")
    bef("H593c", "Raumabbildungen: " + "; ".join("%s: V_i->(V_i %d, V_k %d, K16 %d) von 8" % (nm, table[nm][('V_i', 'T')][0], table[nm][('V_i', 'T')][1], table[nm][('V_i', 'T')][2]) for nm, _ in OPS[:8]))
    bef("H593c", "ad-Form (T^-1 Y T = ad(n')/2): " + ", ".join("%s %s" % (nm, 'ja' if Ninfo[(nm, 0)][1].max() < 1e-8 else 'nein') for nm, _ in OPS))
    bef("H593c", "Paare (D_n T in V_i / V_k / Klein16 von %d): " % NPAIR + "; ".join("%s %d/%d/%d" % (nm, pairres[nm][0].get('V_i', 0), pairres[nm][0].get('V_k', 0), pairres[nm][0].get('Klein16', 0)) for nm, _ in OPS))
    G_("G7  Operationen T aus F3: psi, psi^2, J_B, X, J_L, C, L8, R8 (L8(.) als Abbildung der Richtungen: e_a -> +-e_(a+8), geprueft ueber die Konjugation), Kopien-Konjugationen C_m = psi^m C psi^-m (m = 1, 2) als Operation, exp(tG) fuer t in {2pi/3, pi/3, pi/2, pi, 1.0, 4pi/3}; R8 und L8 zusaetzlich zu J_B, X. 'ad-Form' = T^-1 Y(e_a) T liegt (Rest < 1e-8) im Raum der ad(n)/2, n in den 14 Richtungen (ohne e0, e8).")
    G_("G8  Die Richtung der Wirkung: D' = D T gehoert zu Y' = T^-1 Y T; als Raumabbildung wird D -> D T und D -> D T^-1 untersucht (beide Richtungen in der Ausgabe). Schnitte mit Toleranz 1e-8 auf den Singulaerwerten.")
    P()

# =====================================================================================
if 'd' in SECT:
    P("== Teil H593d: Bestandsrichtungen R1 bis R4 ==")
    def short(u):
        return "kein Urbild" if not u else "c=" + "/".join(fmtc(c) for c, d, r, k in u) + " dim%d R%d/K%d" % (u[0][1], u[0][2], u[0][3])
    def row(label, n):
        u = [urb(B, n) for _, B in SPACES]
        P("   %-34s p_unten %.4f | Klein16: %-22s | V_i: %-22s | V_k: %s" % (label, punten(n), short(u[0]), short(u[1]), short(u[2])))
        return u
    allrows = []
    P("-- R1: Kopien-Richtungen n_m(a) = psi^m e_a, m = 0, 1, 2, a = 1..7 (Standard-Rahmen) --")
    for m in (0, 1, 2):
        Tm = np.linalg.matrix_power(psi, m)
        for a in range(1, 8):
            n = Tm @ E[a]; u = row("R1 m=%d a=%d" % (m, a), n); allrows.append(('R1', m, a, punten(n), u))
    # Transport im konjugierten Rahmen
    ok_tr = True
    for m in (1, 2):
        Tm = np.linalg.matrix_power(psi, m); Ti = np.linalg.inv(Tm)
        for a in range(1, 8):
            n0 = E[a]; res = find_c(Vi, Yvec(n0)); c, nul, Nsp = res[0]; D = Dof(Vi @ Nsp[:, 0]); Dp = D @ Ti
            r = nrm(Dp @ Yvec(Tm @ n0) - c * Kwn @ Dp) / nrm(Dp)
            Cm = Tm @ C16 @ Ti; JBm = Tm @ JB @ Ti; Xm = Tm @ X @ Ti
            r2 = max(nrm(Dp @ Cm - Adn['i'] @ Dp), nrm(Dp @ JBm - Ln['j'] @ Dp), nrm(Dp @ Xm - Rn['j'] @ Dp)) / nrm(Dp)
            ok_tr = ok_tr and r < 1e-9 and r2 < 1e-9
    chk("d1.1 Transport: (psi^m e_a, D psi^-m) loest D' Y(psi^m e_a) = c K_w D' und D' C_m = Ad(i) D', D' J_B^(m) = L(j) D', D' X^(m) = R(j) D' (m = 1, 2; a = 1..7) -- also Urbild im konjugierten Rahmen immer da", ok_tr)
    P("-- R2: Mischfamilie: siehe Teil b (Bestandswinkel) --")
    P("-- R3: Generationsrichtungen der Lage (N): orthonormale Tripel ohne gemeinsame Fano-Gerade (Indizes mit a xor b xor c != 0 und kein Paar mit dritter Einheit) und ihre psi-Bilder --")
    def fano_ok(tr):
        a, b, c = tr; return (a ^ b) != c and (a ^ c) != b and (b ^ c) != a
    triples = [(1, 2, 4), (1, 2, 5), (3, 5, 7)]
    chk("d2.0 die drei Tripel haben keine gemeinsame Fano-Gerade (Fano-Geraden {a,b,a^b})", all(fano_ok(t) for t in triples))
    for tr in triples:
        for lab, n0 in [("e_%d" % a, E[a]) for a in tr] + [("Summe " + str(tr), nvec(list(tr), [1, 1, 1]))]:
            for m in (0, 1, 2):
                n = np.linalg.matrix_power(psi, m) @ n0; u = row("R3 %s psi^%d" % (lab, m), n); allrows.append(('R3', tr, lab, m, punten(n), u))
    P("-- R4: Summenrichtungen wie in k854: Fano-Geraden (a, b, a xor b) / sqrt 3 (unten und oben) und alle sieben / sqrt 7, mit psi-Bildern --")
    lines = [(1, 2, 3), (1, 4, 5), (1, 6, 7), (2, 4, 6), (2, 5, 7), (3, 4, 7), (3, 5, 6)]
    for ln in lines:
        for off, hl in ((0, 'unten'), (8, 'oben')):
            n = nvec([a + off for a in ln], [1, 1, 1]); u = row("R4 Gerade %s %s" % (ln, hl), n); allrows.append(('R4', ln, hl, 0, punten(n), u))
        for m in (1, 2):
            n = np.linalg.matrix_power(psi, m) @ nvec(list(ln), [1, 1, 1]); u = row("R4 Gerade %s unten psi^%d" % (ln, m), n); allrows.append(('R4', ln, 'unten', m, punten(n), u))
    for off, hl in ((0, 'unten'), (8, 'oben')):
        n = nvec([a + off for a in range(1, 8)], [1] * 7); u = row("R4 alle sieben %s" % hl, n); allrows.append(('R4', 'alle', hl, 0, punten(n), u))
        for m in (1, 2):
            n2 = np.linalg.matrix_power(psi, m) @ n; u = row("R4 alle sieben %s psi^%d" % (hl, m), n2); allrows.append(('R4', 'alle', hl, m, punten(n2), u))
    # Auswertung
    def has(u): return bool(u)
    def cls(u3):
        t = []
        if u3[0]: t.append('K16')
        if u3[1]: t.append('V_i')
        if u3[2]: t.append('V_k')
        return '+'.join(t) if t else 'keines'
    summ = collections.Counter()
    for r in allrows:
        kind = r[0]; p = r[3] if kind == 'R1' else (r[4] if kind in ('R3', 'R4') else None)
        u = r[-1]; summ[(kind, 'p=1' if abs(p - 1) < 1e-9 else 'p=0' if abs(p) < 1e-9 else 'gemischt', cls(u))] += 1
    P("   Auswertung (Art, Haelftenanteil, Raeume mit Urbild): Anzahl")
    for k_, v in sorted(summ.items()): P("      %-4s %-9s %-14s : %3d" % (k_[0], k_[1], k_[2], v))
    chk("d3.1 Urbild gibt es genau fuer reine Haelften (p_unten = 1 -> V_i, p = 0 -> V_k); jede gemischte Richtung (p_unten in (0,1)) hat in keinem der drei Raeume ein Urbild",
        all((any(r[-1]) == (abs(((r[3] if r[0] == 'R1' else r[4])) - 1) < 1e-9 or abs((r[3] if r[0] == 'R1' else r[4])) < 1e-9)) for r in allrows))
    chk("d3.2 p_unten = 1 -> Urbild in V_i (und Klein16), nie in V_k; p_unten = 0 -> in V_k (und Klein16), nie in V_i",
        all((bool(r[-1][1]) and not r[-1][2] and bool(r[-1][0])) for r in allrows if abs((r[3] if r[0] == 'R1' else r[4]) - 1) < 1e-9) and all((bool(r[-1][2]) and not r[-1][1] and bool(r[-1][0])) for r in allrows if abs((r[3] if r[0] == 'R1' else r[4])) < 1e-9))
    P("-- Kontrolle: 200 zufaellige Einheitsrichtungen aus dem 14-dim. Richtungsraum (Saat 593, F5) --")
    cnt = collections.Counter(); pu = []
    for _ in range(200):
        n = np.zeros(16); v = rng.normal(size=14); n[[a for a in range(16) if a not in (0, 8)]] = v / nrm(v)
        u = [urb(B, n) for _, B in SPACES]; pu.append(punten(n))
        cnt['K16'] += bool(u[0]); cnt['V_i'] += bool(u[1]); cnt['V_k'] += bool(u[2]); cnt['irgendein'] += bool(u[0] or u[1] or u[2])
    P("   Zufallsrichtungen: Urbild in Klein16 %d/200, V_i %d/200, V_k %d/200, irgendein Raum %d/200 (p_unten Mittel %.3f, Bereich %.3f..%.3f)" % (cnt['K16'], cnt['V_i'], cnt['V_k'], cnt['irgendein'], np.mean(pu), min(pu), max(pu)))
    chk("d4.1 Zufallskontrolle: kein Treffer in 200 Zufallsrichtungen (Toleranz 0)", cnt['irgendein'] == 0)
    bef("H593d", "R1 (psi^m e_a): m = 0: p_unten = 1, Urbild in V_i; m = 1, 2: p_unten = 1/4 (psi e_a), kein Urbild im Standard-Rahmen (Klein16, V_i, V_k); im konjugierten Rahmen (D psi^-m) immer; R3/R4: Treffer genau bei p_unten in {0, 1}; Zufallskontrolle: %d/200 (K16 %d, V_i %d, V_k %d)" % (cnt['irgendein'], cnt['K16'], cnt['V_i'], cnt['V_k']))
    G_("G9  R3: Tripel (e1,e2,e4), (e1,e2,e5), (e3,e5,e7) (Indizes a xor b != c fuer alle Paarungen = keine gemeinsame Fano-Gerade; die gewaehlten Tripel sind lineare Basen des Z2^3 nach F3); Einzelrichtungen, normierte Summe e_a+e_b+e_c und jeweils psi^1, psi^2. R4: 14 Fano-Geraden (7 unten, 7 oben) und alle sieben (unten/oben) mit psi-Bildern der unteren.")
    G_("G10 Zufallskontrolle F5: Gauss-Vektor im 14-dim. Raum (e0 und e8 ausgenommen), normiert, Saat 593 (die RNG-Folge laeuft ueber alle Teile; fuer Wiederholung einzeln: Teil d allein hat dieselbe Folge nur bei Aufruf `python3 k866_test_h593.py d`).")
    P()

# =====================================================================================
P("== Zusammenfassung ==")
P("PASS: %d, FAIL: %d" % (NP[0], NP[1]))
P()
P("== Detailentscheidungen ueber die Vorab-Notiz hinaus ==")
for t in DETAILS: P(t)
G_n = len(DETAILS)
P("G%d  Pencil-Loesung im Raum V mit komplexem c erlaubt (nur c = +-1 tritt auf); V_j (D C = Ad(j) D) hat Dimension 0 und wird nur in Teil 0 gefuehrt. Die Operationen der Teile b/c/d sind rein numerisch (Toleranz 1e-8/1e-9), exakt (sympy) sind nur Teil a (2)(3)." % (G_n + 1))
P()
P("== Kriterium -> Rohbefund (ohne Urteil) ==")
for k_, v in BEF.items():
    for line in v: P("   %-7s %s" % (k_, line))
P("Freier Arbeitsspeicher (nach dem Lauf): " + str(meminfo()))
