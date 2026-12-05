"""k707 (Test H477): Sind die Stufen mit gemeinsamer Zeitrichtung und die drei Generationen (Kopien) dieselbe Menge?
Vorab: Vorab_H477_Zeitstufen_Generationen.md (Commit 0d35c2e, Nachtrag e549f71, vor dem Lauf).
Turm wie k253/k703: (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)). Sedenionen, G, g, psi wie k517/k568.
Aufruf aus diesem Ordner: python k707_test_h477.py > k707_out.txt
"""
import itertools
import math

import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize_scalar

TOL = 1e-10


def conj(x):
    y = -x.copy(); y[0] = x[0]; return y


def mul(x, y):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])


def tables(N):
    E = np.eye(N)
    TT = np.array([[mul(E[i], E[j]) for j in range(N)] for i in range(N)])
    Lm = [TT[a].T.copy() for a in range(N)]
    Rm = [TT[:, a].T.copy() for a in range(N)]
    return TT, Lm, Rm


def nrm(M):
    return float(np.max(np.abs(M))) if np.size(M) else 0.0


def Cmat(N):
    C = -np.eye(N); C[0, 0] = 1; return C


# ------------------------------------------------------------------ Kontrollen
print("# k707 / H477  Zeitstufen und Generationen")
print("\n== Kontrollen ==")
for n in range(1, 5):
    N = 2 ** n; _, Lm, Rm = tables(N)
    print(f"n={n}: L_e1^2+1 {nrm(Lm[1] @ Lm[1] + np.eye(N)):.1e}, R_e1^2+1 {nrm(Rm[1] @ Rm[1] + np.eye(N)):.1e}")

# ------------------------------------------------------------------ Teil A
print("\n== Teil A: Zaehlung der Stufen mit gemeinsamer Zeitrichtung ==")
print("Schritt n -> n-1, u = e1 im alten Teil. Rest des b-Blocks gegen die untere Zeit (I: b -> b, II: b -> conj b), nur gleiche Richtung (+).")
common = {"L": {}, "R": {}}
for n in range(2, 5):
    N = 2 ** n; h = N // 2
    _, Lm, Rm = tables(N); _, Ll, Rl = tables(h); C = Cmat(h)
    for F, X, Xlow in (("L", Lm[1], Ll[1]), ("R", Rm[1], Rl[1])):
        off = max(nrm(X[:h, h:]), nrm(X[h:, :h]))
        Ba, Bb = X[:h, :h], X[h:, h:]
        ra = nrm(Ba - Xlow); rI = nrm(Bb - Xlow); rII = nrm(C @ Bb @ C - Xlow)
        rIm = nrm(Bb + Xlow); rIIm = nrm(C @ Bb @ C + Xlow)
        res = min(rI, rII)
        common[F][n] = res < TOL
        print(f"  {F}-Fassung {n}->{n-1}: Nebendiag {off:.1e}, a-Block {ra:.1e}, b-Block I {rI:.2f}, II {rII:.2f} "
              f"(rueckwaerts: I {rIm:.2f}, II {rIIm:.2f}) -> gemeinsame Richtung: {res < TOL}")
for F in ("L", "R"):
    Z = [1]
    for n in range(2, 5):
        if common[F][n] and Z[-1] == n - 1:
            Z.append(n)
    print(f"Z_{F} (Stufen ab HS(1) mit durchgehend gemeinsamer Zeitrichtung, bis n = 4): {['HS(%d) = %d+1' % (k, 2**k - 1) for k in Z]}, |Z_{F}| = {len(Z)}")
print("Bestand (S6): Zeit = R der jeweils neuen Einheit (e8 auf S); kein Abstieg noetig, H473 Teil C: kein Kriterium sperrt -> Z = alle n >= 1 (unbeschraenkt).")
print("HS(0) = 0+1 traegt keine Zeitrichtung (keine imaginaere Einheit, S6 c != 0 unmoeglich).")
print(f"Richtungen: Basis von Im der hoechsten Stufe in Z_L: dim Im H = 3; Menge der Einheiten u mit L_u^2 = -1 in Im H: Kugel S^2 (keine endliche Menge).")

# ------------------------------------------------------------------ Sedenionen
N = 16
TT, Lm, Rm = tables(N)
E = np.eye(N); I16 = np.eye(N)
IDX = np.argmax(np.abs(TT), axis=2); SGN = np.take_along_axis(TT, IDX[:, :, None], axis=2)[:, :, 0].astype(int)
G = -0.5 * Lm[8] - Rm[8]


def is_auto(M):
    return max(nrm(M @ TT[i, j] - mul(M[:, i], M[:, j])) for i in range(N) for j in range(N))


def oct_auto(img):
    g = {0: E[0], 1: img[0], 2: img[1], 4: img[2]}
    for (p, q) in ((1, 2), (1, 4), (2, 4)):
        g[int(IDX[p, q])] = SGN[p, q] * mul(g[p], g[q])
    rest = [i for i in range(1, 8) if i not in g][0]
    for p in range(1, 8):
        for q in range(1, 8):
            if p != q and IDX[p, q] == rest and p in g and q in g and rest not in g:
                g[rest] = SGN[p, q] * mul(g[p], g[q])
    M = np.zeros((N, N))
    for i in range(8):
        M[:, i] = g[i]; M[:, i + 8] = SGN[i, 8] * mul(g[i], E[8]) if i else E[8]
    return M


g = oct_auto((E[2], E[4], E[1]))
psi = expm(4 * math.pi / 3 * G)
tau = psi @ g
kap = np.diag([1.0] * 8 + [-1.0] * 8)  # (a, b) -> (a, -b)
print("\n== Kontrollen Sedenionen ==")
for name, M in (("g", g), ("psi", psi), ("tau", tau), ("kappa", kap)):
    o = next(k for k in range(1, 7) if nrm(np.linalg.matrix_power(M, k) - I16) < TOL)
    print(f"{name}: Automorphismus-Rest {is_auto(M):.1e}, Ordnung {o}")


# Kopien O_v = span{1} + {v0 a + v1 a': a in Im O}, a' = a in der zweiten Haelfte (H138)
def copy_basis(theta):
    B = [E[0]]
    for a in range(1, 8):
        x = np.zeros(N); x[a] = math.cos(theta); x[a + 8] = math.sin(theta); B.append(x)
    return np.array(B).T


def proj(B):
    Q, _ = np.linalg.qr(B); return Q @ Q.T


def closure(B):
    P = proj(B); d = 0.0
    for i in range(B.shape[1]):
        for j in range(B.shape[1]):
            z = mul(B[:, i], B[:, j]); d = max(d, float(np.max(np.abs(z - P @ z))))
    return d


TH = [0.0, math.pi / 3, 2 * math.pi / 3]
COP = [proj(copy_basis(t)) for t in TH]
print(f"H138 reproduziert: Abschluss der Kopien 0, 60, 120 Grad: {[f'{closure(copy_basis(t)):.1e}' for t in TH]}; bei 30 Grad: {closure(copy_basis(math.pi/6)):.2f}")


def copy_perm(M):
    out = []
    for k in range(3):
        Pm = M @ COP[k] @ M.T
        j = [nrm(Pm - COP[l]) < 1e-8 for l in range(3)]
        out.append(j.index(True) if any(j) else None)
    return out


# ------------------------------------------------------------------ Teil B
print("\n== Teil B: natuerliche Bijektion (Aequivarianz) ==")
grp = {}
for a in range(3):
    for b in range(3):
        for c in range(2):
            grp[f"g^{a} psi^{b} kappa^{c}"] = np.linalg.matrix_power(g, a) @ np.linalg.matrix_power(psi, b) @ np.linalg.matrix_power(kap, c)
print(f"Gruppe aus g, psi, kappa: {len(grp)} Elemente, alle Automorphismen: {max(is_auto(M) for M in grp.values()) < 1e-9}")
# Quaternion-Unteralgebren aus Basis-Tripeln von S
triples = sorted({tuple(sorted((a, b, int(IDX[a, b])))) for a in range(1, 16) for b in range(1, 16) if a != b})
print(f"Basis-Tripel (Quaternion-Unteralgebren span{{1, e_a, e_b, e_ab}}) in S: {len(triples)}")


def line_perm(M, tri):
    """Bildet M die Algebra auf sich ab? Wenn ja: Permutation der drei Geraden (oder None, wenn nicht permutiert)."""
    P = np.zeros((N, N)); idx = [0] + list(tri); P[idx, idx] = 1
    if nrm(M @ P @ M.T - P) > 1e-8:
        return "nicht invariant"
    pm = []
    for t in tri:
        im = M[:, t]; k = int(np.argmax(np.abs(im)))
        if abs(abs(im[k]) - 1) > 1e-8 or k not in tri:
            return "invariant, dreht (keine Permutation der Einheiten)"
        pm.append(tri.index(k))
    return tuple(pm)


stage_sets = {"C = span{1,e1}": (1,), "H = span{1,e1,e2,e3}": (1, 2, 3)}
hits = []; cyc_copies = 0; summary = {}
for name, M in grp.items():
    cp = copy_perm(M)
    cyc = cp is not None and None not in cp and sorted(cp) == [0, 1, 2] and all(cp[k] != k for k in range(3))
    cyc_copies += cyc
    for tri in triples:
        r = line_perm(M, tri)
        key = (cyc, r if isinstance(r, str) else ("zyklisch" if sorted(r) == [0, 1, 2] and all(r[k] != k for k in range(3)) else "fest/Transposition"))
        summary[key] = summary.get(key, 0) + 1
        if cyc and not isinstance(r, str) and key[1] == "zyklisch":
            hits.append((name, tri))
print(f"Elemente, die die Kopien zyklisch vertauschen: {cyc_copies} von {len(grp)}")
for k, v in sorted(summary.items(), key=lambda x: str(x)):
    print(f"  Kopien zyklisch: {k[0]!s:5} | Quaternion-Tripel: {k[1]:50} | Faelle (Element x Tripel): {v}")
print(f"K3-Treffer (Kopien zyklisch UND ein Quaternion-Tripel zyklisch auf sich): {len(hits)} {hits[:5]}")
# Stufen-Unteralgebren R < C < H < O: Dimensionen
print("Stufen-Unteralgebren HS(0..3) in S: Dimensionen 1, 2, 4, 8 (paarweise verschieden) -> kein Automorphismus bildet eine auf eine andere ab.")
for sname, tri in stage_sets.items():
    P = np.zeros((N, N)); idx = [0] + list(tri); P[idx, idx] = 1
    inv = [n for n, M in grp.items() if nrm(M @ P @ M.T - P) < 1e-8]
    inv_cyc = [n for n in inv if (lambda cp: cp is not None and None not in cp and sorted(cp) == [0, 1, 2] and all(cp[k] != k for k in range(3)))(copy_perm(grp[n]))]
    print(f"  {sname}: invariant unter {len(inv)} Elementen, davon vertauschen die Kopien zyklisch: {len(inv_cyc)}")
# H_t mit der Zeit-Einheit e8
print("H_t = span{1, e8, e_a, e_(a+8)} (Stufe 3+1 mit Bestandszeit):")
for a in range(1, 8):
    tri = tuple(sorted((8, a, a + 8)))
    print(f"  a={a}: Tripel {tri} ist Basis-Tripel: {tri in triples}; psi: {line_perm(psi, tri)}; tau: {line_perm(tau, tri)}", end="")
    if a == 1:
        th = math.degrees(math.atan2(psi[9, 1], psi[1, 1])); print(f"; psi e8 = e8: {nrm(psi[:, 8] - E[8]):.1e}; Drehwinkel in span(e1, e9): {th:+.1f} Grad")
    else:
        print()
print("  Schnitt Kopie k mit H_1: Gerade cos(th_k) e1 + sin(th_k) e9, th_k = 0, 60, 120 Grad; Winkel zwischen den Geraden:",
      [round(math.degrees(math.acos(abs(math.cos(TH[i] - TH[j])))), 3) for i, j in ((0, 1), (1, 2), (0, 2))],
      "; Winkel zur Zeit-Einheit e8: 90 Grad (Geraden in der Ebene senkrecht zur Zeit)")
v = np.zeros(N); v[1] = 1
orb = [v, psi @ v, psi @ psi @ v]
print("  Bahn von e1 unter psi (als Geraden): Winkel th =", [round(math.degrees(math.atan2(w[9], w[1])) % 180, 3) for w in orb],
      "-> Kopien", [int(np.argmin([abs(((math.degrees(math.atan2(w[9], w[1])) - math.degrees(t)) + 90) % 180 - 90) for t in TH])) for w in orb])

# ------------------------------------------------------------------ Teil C
print("\n== Teil C: Stufenschritt gegen tau ==")
print(f"Dimensionen der Stufen: {[2**n for n in range(5)]}; tau: Ordnung 3 auf fester Dimension 16, Spur {np.trace(tau):+.3f}; ein Verdopplungsschritt aendert die Dimension, keine Potenz kehrt zurueck.")

# ------------------------------------------------------------------ Teil D
print("\n== Teil D: Fassung der Zeit, Automorphismen im Zeitfluss ==")
cand = {"G (Bestand, S6)": G, "R(e8)": Rm[8], "L(e8)": Lm[8], "-R(e8)": -Rm[8], "-2G (I auf Richtungen, H293)": -2 * G}


def auto_res(X, t):
    M = expm(t * X)
    return max(nrm(M @ TT[i, j] - mul(M[:, i], M[:, j])) for i in range(0, N) for j in range(i, N))


for name, X in cand.items():
    ev = np.unique(np.round(np.abs(np.linalg.eigvals(X).imag), 9))
    T = 2 * math.pi / math.gcd(*[int(round(2 * e)) for e in ev if e > 1e-9]) * 2 if len(ev) else 2 * math.pi
    ts = np.linspace(0, T, 1441)[:-1]
    f = np.array([auto_res(X, t) for t in ts])
    zeros = []
    for k in range(len(ts)):
        if f[k] <= f[k - 1] and f[k] <= f[(k + 1) % len(ts)] and f[k] < 0.3:
            r = minimize_scalar(lambda t: auto_res(X, t), bounds=(ts[k] - T / 1440, ts[k] + T / 1440), method="bounded", options={"xatol": 1e-12})
            if r.fun < 1e-7 and not any(abs(r.x - z) < 1e-6 for z in zeros):
                zeros.append(r.x)
    zeros = sorted(z % T for z in zeros)
    perms = [copy_perm(expm(z * X)) for z in zeros]
    print(f"{name}: Periode {T/math.pi:.3f} pi; Automorphismen bei t/pi = {[round(z/math.pi, 6) for z in zeros]} (Ordnung {len(zeros)}); Kopien-Permutation {perms}")

# ------------------------------------------------------------------ Teil E
print("\n== Teil E: Kopien je Verdopplung A_n -> A_(n+1) ==")
for n in range(1, 4):
    h = 2 ** n; NN = 2 * h

    def cb(theta):
        B = [np.eye(NN)[0]]
        for a in range(1, h):
            x = np.zeros(NN); x[a] = math.cos(theta); x[a + h] = math.sin(theta); B.append(x)
        return np.array(B).T

    def clo(theta):
        B = cb(theta); Q, _ = np.linalg.qr(B); P = Q @ Q.T; d = 0.0
        for i in range(B.shape[1]):
            for j in range(B.shape[1]):
                z = mul(B[:, i], B[:, j]); d = max(d, float(np.max(np.abs(z - P @ z))))
        return d

    ths = np.linspace(0, math.pi, 3601)[:-1]
    f = np.array([clo(t) for t in ths])
    if np.max(f) < 1e-12:
        res = "alle Winkel (Kreis, unendlich viele)"
    else:
        zs = []
        for k in range(len(ths)):
            if f[k] <= f[k - 1] and f[k] <= f[(k + 1) % len(ths)]:
                r = minimize_scalar(clo, bounds=(ths[k] - math.pi / 3600, ths[k] + math.pi / 3600), method="bounded", options={"xatol": 1e-13})
                if r.fun < 1e-7 and not any(abs(r.x - z) < 1e-6 for z in zs):
                    zs.append(r.x % math.pi)
        res = f"{len(zs)} Winkel: {[round(math.degrees(z), 6) for z in sorted(zs)]}"
    _, Ll, Rl = tables(h)
    comm = nrm(Ll[1] - Rl[1]) if h > 1 else 0.0
    lam = min(abs(np.linalg.eigvalsh(np.eye(1)))) if False else None
    print(f"A_{n} -> A_{n+1} ({h}-dim -> {NN}-dim): Kopien span{{1}} + Im A_{n} (x) v: {res}; max Abschlussdefekt {np.max(f):.2f}; "
          f"A_{n} kommutativ: {comm < TOL} (|L_e1 - R_e1| = {comm:.1f})")
print("Neben H473 (L-Fassung): Rest 0 am Schritt C <-> H, ungleich 0 ab H <-> O (Teil A oben).")
