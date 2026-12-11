"""H570 (k840): neu entworfener Heisenberg-Kompensator. Vorab: Vorab_H570.md (Commit 7dd8a244).
Aufruf: python3 k840_test_h570.py > k840_out.txt
Konstruktion wie k616/k617 (Sedenionen, L8, R8, C16 = diag(1^8,-1^8), J_B = L8.C16, J_L = L8^-1 R8, G = -L8/2 - R8), Felder wie k510."""
import itertools
import numpy as np
from scipy.linalg import expm
nrm = np.linalg.norm; N = 16; TOL = 1e-10; rng = np.random.default_rng(840)
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
E = np.eye(N); I = np.eye(N)
TT = np.array([[mul_rek(E[i], E[j]) for j in range(N)] for i in range(N)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
L8 = np.array([mul(E[8], E[k]) for k in range(N)]).T; R8 = np.array([mul(E[k], E[8]) for k in range(N)]).T
C16 = np.diag([1.0] * 8 + [-1.0] * 8); JB = L8 @ C16; JL = np.linalg.inv(L8) @ R8; X = R8 @ C16; G = -0.5 * L8 - R8
Pker = np.zeros((N, N)); Pker[0, 0] = Pker[8, 8] = 1
def ker(th): v = np.zeros(N); v[0] = np.cos(th); v[8] = np.sin(th); return v
def dfc(psi, g): return float((psi @ psi) ** 2 - (psi @ g @ psi) ** 2)
def rk(M): return int(np.linalg.matrix_rank(M, tol=1e-9))
deg = np.degrees

print("=" * 100); print("H570 (k840) Teil A (nicht blind, exakt erwartet)"); print("=" * 100)
print("A1 Gruppe: ||X - J_B J_L|| = %.1e; ||[J_B,J_L]|| = %.1e; ||[J_B,X]|| = %.1e; Quadrate-1: %.1e %.1e %.1e; symmetrisch: %s" % (
    nrm(X - JB @ JL), nrm(JB @ JL - JL @ JB), nrm(JB @ X - X @ JB), nrm(JB @ JB - I), nrm(X @ X - I), nrm(JL @ JL - I),
    [bool(nrm(M - M.T) < TOL) for M in (JB, X, JL)]))
e = {(a, b): 0.25 * (I + a * JB) @ (I + b * JL) for a in (1, -1) for b in (1, -1)}
for k, P in e.items():
    print("   e%+d%+d: idempotent %.1e, Rang %d, Spur %.6f, im Kern: %s" % (k[0], k[1], nrm(P @ P - P), rk(P), np.trace(P), bool(nrm(P - Pker @ P @ Pker) < TOL)))
print("   Summe = 1: %.1e; 1/2(1+J_B) = e++ + e+-: %.1e; 1/2(1+X) = e++ + e--: %.1e; 1/2(1+J_L) = e++ + e-+: %.1e" % (
    nrm(sum(e.values()) - I), nrm((I + JB) / 2 - e[1, 1] - e[1, -1]), nrm((I + X) / 2 - e[1, 1] - e[-1, -1]), nrm((I + JL) / 2 - e[1, 1] - e[-1, 1])))
v45 = ker(np.pi / 4); print("   e++ = |45°><45°|: %.1e; e-+ = |-45°><-45°|: %.1e; Mittelung 1/4 Sum g = e++: %.1e" % (
    nrm(e[1, 1] - np.outer(v45, v45)), nrm(e[-1, 1] - np.outer(ker(-np.pi / 4), ker(-np.pi / 4))), nrm((I + JB + X + JL) / 4 - e[1, 1])))
print("A2 Defekt = Kommutatorquadrat (20 Zufallszustaende, max Abweichung):", max(
    abs(dfc(p, g) - 0.5 * nrm(g @ np.outer(p, p) - np.outer(p, p) @ g) ** 2) for p in rng.normal(size=(20, N)) for g in (JB, X, JL)))
ths = np.linspace(0, np.pi, 3601)
for nm, g in (("J_B", JB), ("X", X), ("J_L", JL), ("C16", C16)):
    d = np.array([dfc(ker(t), g) for t in ths])
    print("   Kern, Kanal %-4s: max|D - cos^2 2th| = %.1e; max|D - sin^2 2th| = %.1e; max|D| = %.1e" % (nm, np.abs(d - np.cos(2 * ths) ** 2).max(), np.abs(d - np.sin(2 * ths) ** 2).max(), np.abs(d).max()))
bad = 0; flat = 0
for _ in range(1000):
    a = rng.random(3) * (rng.random(3) < 0.8)
    d = np.array([a[0] * dfc(ker(t), JB) + a[1] * dfc(ker(t), X) + a[2] * dfc(ker(t), JL) for t in ths[::10]])
    if d.max() - d.min() < 1e-12: flat += 1; continue
    tm = deg(ths[::10][np.argmin(d)]) % 90
    if abs(tm - 45) > 1e-6 or d.min() < -1e-12: bad += 1
print("   1000 zufaellige Gewichte a >= 0: Minimum nicht bei +-45° oder D < 0: %d; flach (a_B = a_X = 0): %d" % (bad, flat))
print("A3 Fluss: ", end="")
for t in (0.3, 2 * np.pi / 3, 4 * np.pi / 3):
    U = expm(t * G); JBt = U @ JB @ U.T
    kb = JBt[np.ix_([0, 8], [0, 8])]; w, V = np.linalg.eigh(kb); ang = deg(np.arctan2(V[1, 1], V[0, 1])) % 180
    q = np.zeros(8); q[1] = 1; al = np.linspace(0, np.pi, 1801); dd = [dfc(np.concatenate([np.cos(x) * q, np.sin(x) * q]), JBt) for x in al]
    print("t = %.4f: ||J_L,t - J_L|| = %.1e, Kern-Fixstrahl von J_B,t bei %.4f°, Richtung e1: Abschluss bei %.2f° (mod 90);  " % (
        t, nrm(U @ JL @ U.T - JL), ang, deg(al[int(np.argmin(dd))]) % 90), end="")
print()
print("A4 Kontrollen: C16 allein: Abschluss auf dem Kern bei 0°/90° (s. Kanal C16 oben: D = sin^2 2th); P = ganzer Kern: ||[g,Pker]|| =", [float(nrm(g @ Pker - Pker @ g)) for g in (JB, X, JL)])

print(); print("=" * 100); print("Teil B (Felder aus k510; Erwartung notiert)"); print("=" * 100)
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
def jab(a, b): M = np.zeros((3, 3), complex); M[a, b] = 1j; M[b, a] = -1j; return M
EDGES = [(0, 1), (1, 2), (0, 2)]; J3 = [jab(*x) for x in EDGES]; CF = {}
for x in range(3):
    for y in range(3):
        if x != y:
            Cm = J3[x] @ J3[y] - J3[y] @ J3[x]; CF[(x, y)] = [np.real(np.trace((1j * J3[g]).conj().T @ Cm)) / 2.0 for g in range(3)]
def fields(delta, trip): return [u(2 * np.pi * k / 3 - delta, trip[k]) for k in range(3)]
def resid(delta, trip):
    U = fields(delta, trip); Y = [0.5 * (mul(U[a], U[b]) - mul(U[b], U[a])) for (a, b) in EDGES]; best = 9
    for sg in (1, -1):
        Ls, Rs = [], []
        for (x, y), coef in CF.items():
            Ls.append(mul(Y[x], Y[y]) - mul(Y[y], Y[x])); Rs.append(sg * sum(c * 2 * (G @ Y[g]) for g, c in enumerate(coef)))
        Ls, Rs = np.array(Ls), np.array(Rs)
        if np.sum(Ls ** 2) < 1e-20 or np.sum(Rs ** 2) < 1e-20: continue
        lam = np.sum(Ls * Rs) / np.sum(Rs * Rs)
        if lam > 0: best = min(best, float(np.sqrt(np.sum((Ls - lam * Rs) ** 2) / np.sum(Ls ** 2))))
    return best
TN = [E[1], E[2], E[4]]; TG = [E[1], E[2], mul(E[1], E[2])]
PHI = 0.0395773; dl = np.linspace(0.01, np.pi / 2 - 0.01, 60)
for nm, trip in (("(N) e1,e2,e4", TN), ("(G) e1,e2,e1e2", TG)):
    dv = max(abs(dfc(U, JB) - np.cos(2 * d + 2 * np.pi * k / 3) ** 2) for d in dl for k, U in enumerate(fields(d, trip)))
    r2 = [(resid(d, trip) ** 2, 16 * np.prod([dfc(U, JB) for U in fields(d, trip)]), np.cos(6 * d) ** 2) for d in dl]
    ok = [x for x in r2 if x[0] < 80]
    print("%s: max|d_k - cos^2(2delta + 2pi k/3)| = %.1e; ueber %d delta-Werte mit loesbarem Vorzeichen: max|Rest^2 - 16 Prod d_k| = %.1e, max|Rest^2 - cos^2 6delta| = %.1e" % (
        nm, dv, len(ok), max(abs(a - b) for a, b, c in ok), max(abs(a - c) for a, b, c in ok)))
    for lab, d in (("Im-Baum pi/12", np.pi / 12), ("Re-Baum pi/6", np.pi / 6), ("gemessen pi/12 - phi", np.pi / 12 - PHI), ("pi/4", np.pi / 4)):
        F = fields(d, trip); print("   %-22s Defekte d_k gegen J_B: %s; <U,J_B U>: %s; Rest = %.6f" % (lab, np.round([dfc(U, JB) for U in F], 6).tolist(), np.round([U @ JB @ U for U in F], 6).tolist(), resid(d, trip)))
print("B2 Zwischenlagen n2 = cos(chi) e1e2 + sin(chi) e4:")
for chi in (0, 1, 15, 45, 75, 89, 90):
    c = np.radians(chi); trip = [E[1], E[2], np.cos(c) * mul(E[1], E[2]) + np.sin(c) * E[4]]
    rr = [resid(d, trip) for d in np.linspace(0, np.pi / 2, 721)]
    print("   chi = %2d°: min_delta Rest = %.6f (|sin 2chi| = %.6f); 16 Prod d_k bei pi/12 = %.2e" % (chi, min(rr), abs(np.sin(2 * c)), 16 * np.prod([dfc(U, JB) for U in fields(np.pi / 12, trip)])))

print(); print("=" * 100); print("Teil C (blind)"); print("=" * 100)
def bracketings(n):
    if n == 1: return ["x"]
    out = []
    for i in range(1, n):
        for a in bracketings(i):
            for b in bracketings(n - i): out.append((a, b))
    return out
def ev(tree, letters):
    it = iter(letters)
    def rec(t): return next(it) if t == "x" else mul(rec(t[0]), rec(t[1]))
    return rec(tree)
def leftn(n):
    t = "x"
    for _ in range(n - 1): t = (t, "x")
    return t
def rightn(n):
    t = "x"
    for _ in range(n - 1): t = ("x", t)
    return t
def words(F, n):
    trees = bracketings(n) if n <= 4 else [leftn(n), rightn(n)]
    for idx in itertools.product(range(3), repeat=n):
        for tr in trees: yield idx, ev(tr, [F[i] for i in idx])
print("C1 Kernwoerter: je Grad alle Buchstabenfolgen ueber U_0,U_1,U_2 (Grad <= 4 alle Klammerungen, darueber links- und rechtsgenormt).")
print("   'rein' = Wort liegt ganz im Kern (Anteil > 1 - 1e-10); Winkel im Kern mod 180°, Defekt gegen J_B = cos^2 2theta.")
for nm, trip in (("(N)", TN), ("(G)", TG)):
    for lab, d in (("Baum pi/12", np.pi / 12), ("gemessen", np.pi / 12 - PHI)):
        F = fields(d, trip)
        for n in range(2, 7):
            tot = 0; withk = 0; pure = {}; mixed_ang = {}; allsame = {}
            for idx, w in words(F, n):
                tot += 1; k2 = w[0] ** 2 + w[8] ** 2; n2 = w @ w
                if n2 < 1e-20 or k2 / n2 < 1e-10: continue
                withk += 1; ang = round(deg(np.arctan2(w[8], w[0])) % 180, 3) % 180
                if k2 / n2 > 1 - 1e-10:
                    pure[ang] = pure.get(ang, 0) + 1
                    if len(set(idx)) == 3 or n < 3: allsame[ang] = allsame.get(ang, 0) + 1
                else: mixed_ang[ang] = mixed_ang.get(ang, 0) + 1
            pc = sum(v for a, v in pure.items() if abs(a % 90 - 45) < 1e-3)
            print("   %s %-10s Grad %d: %5d Woerter, %5d mit Kernanteil; rein im Kern %5d, davon bei +-45°: %5d; Winkel (rein): %s" % (
                nm, lab, n, tot, withk, sum(pure.values()), pc, dict(sorted(pure.items()))))
            if n <= 3: print("        gemischte Woerter (Kern + Richtungen), Kernwinkel: %s" % dict(sorted(mixed_ang.items())))
print("C2 Gemeinsamer Abschluss der drei U_k:")
tg = np.linspace(0, 4 * np.pi, 1441)
Ut = [expm(t * G) for t in tg]; JBt = [U @ JB @ U.T for U in Ut]
def jb_at(t): U = expm(t * G); return U @ JB @ U.T
for nm, trip in (("(N)", TN),):
    out_a = []; out_b = {}
    dgrid = np.linspace(0, np.pi, 361)
    for d in dgrid:
        F = fields(d, trip); out_a.append(min(sum(dfc(U, Jt) for U in F) for Jt in JBt))
    print("   (a) ein gemeinsames t: min ueber t und delta von Sum_k d_k = %.6f (bei delta = %.2f°); Maximum ueber delta des t-Minimums = %.6f" % (min(out_a), deg(dgrid[int(np.argmin(out_a))]), max(out_a)))
    for sgn in (+1, -1):
        res = []
        for d in dgrid:
            F = fields(d, trip); best = 9
            for t0 in tg[::8]:
                best = min(best, sum(dfc(F[k], jb_at(t0 + sgn * 4 * np.pi * k / 3)) for k in range(3)))
            res.append(best)
        res = np.array(res); zs = [round(float(deg(x)), 1) for x, r in zip(dgrid, res) if r < 1e-9]
        print("   (b) kopienweise t_k = t0 %s 4 pi k/3: min ueber t0: Nullstellen in delta (Raster 0,5°): %s; Spanne des Minimums ueber delta: [%.2e, %.2e]" % ("+" if sgn > 0 else "-", zs[:12], res.min(), res.max()))
    for sgn in (+1, -1):
        for lab, d in (("pi/12", np.pi / 12), ("pi/6", np.pi / 6)):
            F = fields(d, trip); vals = [(sum(dfc(F[k], jb_at(t0 + sgn * 4 * np.pi * k / 3)) for k in range(3)), t0) for t0 in tg]
            m = min(vals); print("       delta = %s, Vorzeichen %+d: bestes t0 = %.4f (= %.4f pi), Summe der Defekte = %.2e, Kern-Fixstrahl dort bei %.3f°" % (
                lab, sgn, m[1], m[1] / np.pi, m[0], deg(np.arctan2(*np.linalg.eigh(jb_at(m[1])[np.ix_([0, 8], [0, 8])])[1][::-1, 1])) % 180))
