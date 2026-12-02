"""k569 (Test H342): Haben das Kopien-Woerterbuch der Mischung und das Dixon-Woerterbuch in S zugleich Platz?
Vorab: Vorab_H342_Woerterbuecher_Platz.md (Commit e3f0f5a). Konventionen wie k567 (su(3), Q_k, Kopien) und k568 (Familie, g, Bildraeume).
Aufruf aus diesem Ordner: python k569_test_h342.py > k569_out.txt
"""
import math

import numpy as np

rng = np.random.default_rng(569)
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
TT = np.array([[mul(E[i], E[j]) for j in range(N)] for i in range(N)])
IDX = np.argmax(np.abs(TT), axis=2); SGN = np.take_along_axis(TT, IDX[:, :, None], axis=2)[:, :, 0].astype(int)
Lm = [TT[a].T.copy() for a in range(N)]; Rm = [TT[:, a].T.copy() for a in range(N)]
LmV = lambda x: np.einsum('i,ijk->kj', x, TT); RmV = lambda x: np.einsum('j,ijk->ki', x, TT)
G = -0.5 * Lm[8] - Rm[8]
HN = [0, 7, 8, 15]; COL = [i for i in range(N) if i not in HN]
FAM = [Rm[7], Rm[8], Rm[15]]


def nrm(M):
    return float(np.linalg.norm(M))


def null(A, tol=1e-9):
    _, s, vh = np.linalg.svd(A); r = int(np.sum(s > tol)); return vh[r:].conj().T


def derivations(Ct):
    n = Ct.shape[0]; M = []
    for idx in range(n * n):
        D = np.zeros(n * n); D[idx] = 1; D = D.reshape(n, n); cols = []
        for i in range(n):
            for j in range(n):
                cols.append(D @ Ct[i, j] - np.einsum('p,pk->k', D[:, i], Ct[:, j]) - np.einsum('p,pk->k', D[:, j], Ct[i, :]))
        M.append(np.concatenate(cols))
    _, s, vt = np.linalg.svd(np.array(M).T)
    return [v.reshape(n, n) for v in vt[np.sum(s > 1e-9):]]


G2 = [np.kron(np.eye(2), D) for D in derivations(TT[:8, :8, :8])]
GV = np.array([g.ravel() for g in G2])


def su3(f):
    M = np.array([g @ E[f] for g in G2]).T
    _, sv, vt = np.linalg.svd(M)
    return [(v @ GV).reshape(N, N) for v in vt[np.sum(sv > 1e-9):]]


def casimir(gens):
    """-sum T_a^2 mit orthonormalen T_a (Spurform), normiert auf 1 fuer einen Triplett-Vektor."""
    A = np.array([g.ravel() for g in gens]); q, _ = np.linalg.qr(A.T)
    Cm = -sum((q[:, i].reshape(N, N)) @ (q[:, i].reshape(N, N)) for i in range(q.shape[1]))
    return Cm


def u(ph, n):
    """Richtungsfeld cos(ph) n + sin(ph) n e8 fuer einen Vektor n in Im O."""
    return math.cos(ph) * n + math.sin(ph) * mul(n, E[8])


def commutant(ops, idx):
    n = len(idx); rows = []
    for A in ops:
        Ab = A[np.ix_(idx, idx)]
        rows.append(np.kron(Ab, np.eye(n)) - np.kron(np.eye(n), Ab.T))   # vec(AX - XA), Zeilenweise-Konvention
    K = null(np.vstack(rows))
    return [np.real_if_close(K[:, j]).reshape(n, n) for j in range(K.shape[1])]


def lie_report(basis):
    """Schiefer Teil einer Matrixalgebra: Dimension, Zentrum, einfache Ideale (Dimensionen), Rang."""
    n = basis[0].shape[0]
    sk = []
    A = np.array([b.ravel() for b in basis])
    # schiefe Elemente: Loesungen von sum c_i (B_i + B_i^T) = 0
    S = np.array([(b + b.T).ravel() for b in basis]).T
    for c in null(S).T:
        sk.append(np.real((c @ A).reshape(n, n)))
    d = len(sk)
    if d == 0:
        return 0, 0, [], 0
    q, _ = np.linalg.qr(np.array([s.ravel() for s in sk]).T); sk = [q[:, i].reshape(n, n) for i in range(d)]
    V = np.array([s.ravel() for s in sk])
    ad = np.zeros((d, d, d))
    for i in range(d):
        for j in range(d):
            ad[i, :, j] = V @ (sk[i] @ sk[j] - sk[j] @ sk[i]).ravel()
    kil = np.einsum('iab,jba->ij', ad, ad)
    w = np.linalg.eigvalsh(kil); center = int(np.sum(np.abs(w) < 1e-8))
    c = rng.normal(size=d); X = sum(ci * a for ci, a in zip(c, ad))
    # einfache Ideale = Eigenraeume eines generischen symmetrischen Operators, der mit der adjungierten Darstellung vertauscht
    rows = [np.kron(ad[i], np.eye(d)) - np.kron(np.eye(d), ad[i].T) for i in range(d)]
    Kc = null(np.vstack(rows)); Z = sum(rng.normal() * Kc[:, j].reshape(d, d) for j in range(Kc.shape[1]))
    Z = (Z + Z.T) / 2
    ev = np.round(np.linalg.eigvalsh(Z), 6); vals, counts = np.unique(ev, return_counts=True)
    rank = d - np.linalg.matrix_rank(X, 1e-8)
    return d, center, sorted(int(c) for c in counts), int(rank)


print("=== Vorbereitung ===")
S7 = su3(7); Cas7 = casimir(S7); cas_trip = float(E[1] @ Cas7 @ E[1])
print(f"dim G2 = {len(G2)}; dim su(3)_7 = {len(S7)}; Casimir auf e1 (Triplett) = {cas_trip:.6f} (Einheit), auf e0, e7, e8, e15: {[round(float(E[i] @ Cas7 @ E[i]) / cas_trip, 9) for i in HN]}")
F = [np.array([math.cos(t), math.sin(t)]) for t in (0, 2 * math.pi / 3, 4 * math.pi / 3)]


def emb(a, f):
    x = np.zeros(N); x[1:8] = f[0] * a; x[9:16] = f[1] * a; return x


U7 = [emb(np.eye(7)[6], f) for f in F]
B = [np.array([E[0]] + [emb(np.eye(7)[i], f) for i in range(7)]) for f in F]
Q = [0.5 * I16 - 1j / 6 * LmV(x) - 1j / 3 * RmV(x) for x in U7]
for k in range(3):
    print(f"  Spektrum Q_{k} auf Kopie C_{k}: {[float(z) for z in sorted(np.round(np.linalg.eigvals(B[k] @ Q[k] @ B[k].T).real, 6))]}")
c, s = math.cos(2 * math.pi / 3), math.sin(2 * math.pi / 3); psi = np.eye(N)
for i in range(1, 8):
    psi[i, i] = c; psi[i + 8, i + 8] = c; psi[i, i + 8] = -s; psi[i + 8, i] = s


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
        M[:, i] = g[i]; M[:, i + 8] = mul(g[i], E[8])
    return M


g = oct_auto((E[2], E[4], E[1]))
print(f"g (e1->e2->e4): g e7 = e7: {nrm(g @ E[7] - E[7]):.1e}; g normalisiert su(3)_7: {max(nrm((np.eye(N * N) - (lambda q: q @ q.T)(np.linalg.qr(np.array([t.ravel() for t in S7]).T)[0])) @ (g @ t @ g.T).ravel()) for t in S7):.1e}")
ev = np.round(np.linalg.eigvals(g[1:7, 1:7]), 6)
print(f"  Eigenwerte von g auf span(e1..e6): 1 x{int(np.sum(np.abs(ev - 1) < 1e-5))}, omega x{int(np.sum(np.abs(ev - np.exp(2j * math.pi / 3)) < 1e-5))}, omega^2 x{int(np.sum(np.abs(ev - np.exp(-2j * math.pi / 3)) < 1e-5))}; g ist Oktonion-Automorphismus mit fester Achse e7, also Element der Gruppe SU(3)_7")

# ------------------------------------------------------------------------------------------ Teil A
print("\n=== Teil A: Abzaehlen (Kontrolle zu H141) ===")
Csp = np.vstack(B)
PL = np.zeros((N, N)); PL[HN, HN] = 1; PC = I16 - PL
print(f"drei Dixon-Generationen: 3 x 8 = 24 Zustaende; Rang in C x S: {np.linalg.matrix_rank(Csp, 1e-9)} (Kern {24 - np.linalg.matrix_rank(Csp, 1e-9)}); fehlende Richtung: e{[int(i) for i in np.where(np.abs(null(Csp)).sum(1) > 1e-9)[0]]}")
print(f"  Leptonen (nu, e je Kopie: 6 Zustaende): Rang im Leptonblock {np.linalg.matrix_rank(Csp @ PL, 1e-9)}; Quarks (18 Zustaende): Rang im farbigen Block {np.linalg.matrix_rank(Csp @ PC, 1e-9)} von 12")

# ------------------------------------------------------------------------------------------ Teil B
print("\n=== Teil B: Dixon-Lesung der Generationsfelder der Mischung ===")
S1 = null(np.vstack(S7)); Ps = np.real(S1 @ S1.conj().T)
phi = 0.0395773407
for name, d0 in (("Baum, delta = pi/12", math.pi / 12), ("Registerpunkt, delta = pi/12 - phi", math.pi / 12 - phi)):
    print(f"{name}; Lage (N), Richtungen e1, e2, e4, Phase delta + 2 pi k/3:")
    for k, n in enumerate((1, 2, 4)):
        x = u(d0 + 2 * math.pi * k / 3, E[n])
        cs = float(x @ Cas7 @ x) / cas_trip; sing = float(x @ Ps @ x)
        qs = []
        for j in range(3):
            m = np.vdot(x, Q[j] @ x).real; v = np.vdot(Q[j] @ x, Q[j] @ x).real - m * m; qs.append(f"<Q_{j}> = {m:.4f} (Streuung {math.sqrt(max(v, 0)):.4f})")
        print(f"  U_{k}: Farb-Casimir {cs:.6f} (Triplett = 1), Anteil Farbsingulett {sing:.1e}; " + "; ".join(qs))
print("Bahn mit g = 1 auf der Ladungsrichtung (H247): U_k = u(delta + 2 pi k/3, e7), delta = pi/12:")
for k in range(3):
    x = u(math.pi / 12 + 2 * math.pi * k / 3, E[7])
    print(f"  U_{k}: Farb-Casimir {float(x @ Cas7 @ x) / cas_trip:.1e}, Anteil Farbsingulett {float(x @ Ps @ x):.6f}; " +
          "; ".join(f"<Q_{j}> = {np.vdot(x, Q[j] @ x).real:.4f}" for j in range(3)))
lin = np.array([u(math.pi / 12 + 2 * math.pi * k / 3, E[7]) for k in range(3)])
print(f"  diese drei Felder sind linear abhaengig: Rang {np.linalg.matrix_rank(lin, 1e-9)} (eine Richtung, drei Phasen in der Ebene (e7, e15))")
for k in range(3):
    w, V = np.linalg.eig(Q[0]); x = u(math.pi / 12 + 2 * math.pi * k / 3, E[(1, 2, 4)[k]]).astype(complex)
    co = np.linalg.solve(V, x); wts = {}
    for z, cf, col in zip(np.round(w.real, 6), co, V.T):
        wts[float(z)] = wts.get(float(z), 0) + abs(cf) ** 2 * np.vdot(col, col).real
    if k == 0:
        print(f"Zerlegung von U_0 (Baum) nach Eigenwerten von Q_0 (Gewichte, Q_0 ist normal: {nrm(Q[0] @ Q[0].conj().T - Q[0].conj().T @ Q[0]):.1e}): " + ", ".join(f"Q = {z:.4f}: {v:.4f}" for z, v in sorted(wts.items()) if v > 1e-9))

# ------------------------------------------------------------------------------------------ Teil C
print("\n=== Teil C: farblose Richtungen fuer jede Farb-su(3) aus G2 ===")
for f in range(1, 8):
    Sf = su3(f); Kf = null(np.vstack(Sf)); P = np.real(Kf @ Kf.conj().T)
    axes = [i for i in range(N) if abs(P[i, i] - 1) < 1e-9]
    imO = np.linalg.matrix_rank(P[1:8, 1:8], 1e-9)
    print(f"  su(3)_{f}: dim {len(Sf)}; Singulettraum in S: Dimension {Kf.shape[1]}, Achsen e{axes}; farblose Richtungen in Im O: {imO} (noetig fuer die Mischung: 3 orthonormale)")
r = rng.normal(size=7); r /= np.linalg.norm(r); fr = np.zeros(N); fr[1:8] = r
Sr = [t for t in null(np.array([g2 @ fr for g2 in G2]).T).T]
Srm = [(c_ @ GV).reshape(N, N) for c_ in Sr]
Kr = null(np.vstack(Srm))
print(f"  Stabilisator einer Zufallsachse in Im O: dim {len(Srm)}; Singulettraum Dimension {Kr.shape[1]}; farblose Richtungen in Im O: {np.linalg.matrix_rank(np.real(Kr @ Kr.conj().T)[1:8, 1:8], 1e-9)}")

# ------------------------------------------------------------------------------------------ Teil D
print("\n=== Teil D: Kommutanten ===")
for name, ops, idx in (("Familie + g auf dem farbigen Block", FAM + [g], COL), ("Familie + g auf ganz S", FAM + [g], list(range(N))),
                       ("Familie + g + G auf ganz S", FAM + [g, G], list(range(N)))):
    Cb = commutant(ops, idx); d, cen, ideals, rk = lie_report(Cb)
    print(f"{name}: Kommutant Dimension {len(Cb)}; schiefer Teil (kompakte Lie-Algebra): Dimension {d}, Zentrum {cen}, Eigenraum-Dimensionen des Schur-Operators {ideals}, Rang {rk}; su(3) (Dimension 8, Rang 2) als Ideal: {8 in ideals}")
print("  (einfache Ideale der Dimension 3 = su(2), 10 = sp(2); sp(2) = so(5) enthaelt keine su(3): die kleinste treue reelle Darstellung von su(3) hat Dimension 6)")
for name, ops, idx in (("su(3)_7 + Familie auf ganz S", S7 + FAM, list(range(N))), ("su(3)_7 + Familie auf dem Leptonblock (Farbsinguletts)", S7 + FAM, HN),
                       ("su(3)_7 + Familie auf dem farbigen Block", S7 + FAM, COL), ("su(3)_7 allein auf dem farbigen Block", S7, COL)):
    Cb = commutant(ops, idx); d, cen, ideals, rk = lie_report(Cb)
    line = f"{name}: Kommutant Dimension {len(Cb)}; schiefer Teil Dimension {d}, Zentrum {cen}, Eigenraum-Dimensionen {ideals}"
    if "Leptonblock" in name or "farbigen Block" in name and "Familie" in name:
        # Divisionsalgebra? jedes Element a = sum c_i B_i: det != 0 und a^T a proportional zu 1
        worst = 0.0; mind = 1e9
        for _ in range(200):
            a = sum(rng.normal() * b for b in Cb); worst = max(worst, nrm(a.T @ a - np.trace(a.T @ a) / a.shape[0] * np.eye(a.shape[0])) / nrm(a.T @ a))
            mind = min(mind, abs(np.linalg.det(a)) ** (1 / a.shape[0]) / (nrm(a) / math.sqrt(a.shape[0])))
        line += f"; a^T a = |a|^2 fuer alle Elemente (Rest {worst:.1e}), also Divisionsalgebra: kein Projektor, kein Operator mit Eigenwerten 1 und omega zugleich"
    print(line)
