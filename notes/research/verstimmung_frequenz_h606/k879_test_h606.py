"""H606 (k879): Grund fuer Verstimmung = Frequenz. Vorab: Vorab_H606_Verstimmung_gleich_Frequenz.md (Commit 6df90b47).
Aufruf: python3 k879_test_h606.py > k879_out.txt.  Aufbau wie k873/k875 (Z2 = D_theta mit aeusserem i, Paar F_k, F_{-k} realifiziert)."""
import numpy as np, scipy.linalg as sl
from scipy.linalg import null_space
nrm = np.linalg.norm; N = 16; Id = np.eye(N); PASS = [0, 0]
def chk(lab, ok, info=""):
    PASS[0 if ok else 1] += 1; print(("PASS " if ok else "FAIL ") + lab + (" | " + info if info else ""))
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
E = np.eye(N)
LB = [np.array([mul(E[i], E[k]) for k in range(N)]).T for i in range(N)]
L8 = LB[8]; R8 = np.array([mul(E[k], E[8]) for k in range(N)]).T
C16 = np.diag([1.0] * 8 + [-1.0] * 8); JB = L8 @ C16; G = -0.5 * L8 - R8
def units(t): return [np.cos(t) * LB[i] + np.sin(t) * LB[i + 8] for i in range(1, 8)] + [L8]
maxre = lambda A: np.max(np.linalg.eigvals(A).real)
def realS(H): return np.block([[H.real, -H.imag], [H.imag, H.real]])
Om1 = np.block([[np.zeros((N, N)), Id], [-Id, np.zeros((N, N))]]); Om = np.kron(np.eye(2), Om1)
def S0(t, k):
    K = sum(k[j] * units(t)[j] for j in range(8)); Z = np.zeros((2 * N, 2 * N))
    return np.block([[realS(1j * K), Z], [Z, realS(-1j * K)]])
def pen(M, lam):
    Z = np.zeros((N, N)); Rm = np.block([[Id, Z, -M, Z], [Z, Id, Z, M], [-M, Z, Id, Z], [Z, M, Z, Id]]); return lam * Rm.T @ Rm
def jordan(A, w0=1j, tol=1e-6):
    n = A.shape[0]; M = A - w0 * np.eye(n)
    return n - np.linalg.matrix_rank(M, tol=tol), n - np.linalg.matrix_rank(M @ M, tol=tol)
S = lambda t: sl.expm(t * G)
phi = 0.0395773
TH = [0.0, np.pi/6, np.pi/4, np.pi/3, np.pi/2, 2*np.pi/3, 1.0, np.sqrt(2), np.pi/6 - 2*phi, np.pi/3 - 2*phi, 2.5, np.pi]
rng = np.random.default_rng(877)
chk("Vorbedingung: C16 ist Automorphismus (C16 (xy) = (C16 x)(C16 y), 200 Paare)",
    max(nrm(C16 @ mul(x, y) - mul(C16 @ x, C16 @ y)) for x, y in rng.normal(size=(200, 2, N))) < 1e-12)


rng = np.random.default_rng(879)
dirs = [d / nrm(d) for d in rng.normal(size=(20, 8))] + [np.eye(8)[j] for j in range(8)]
names = ["z%02d" % i for i in range(20)] + ["e%d" % (j + 1) for j in range(7)] + ["e8"]
ax = np.eye(8)[0]
def A(t, n, M, lam, kk=1.0): return Om @ (S0(t, kk * n) + pen(M, lam))
def pen_w(M, lam, W):
    Z = np.zeros((N, N)); Rm = np.block([[Id, Z, -M, Z], [Z, Id, Z, M], [-M, Z, Id, Z], [Z, M, Z, Id]])
    return lam * Rm.T @ np.kron(np.eye(4), W) @ Rm
absG = sl.sqrtm(G.T @ G).real
print("|G| Eigenwerte:", np.round(np.sort(np.linalg.eigvalsh(absG)), 6))
# ---------------- Teil a
print("=" * 90); print("Teil a (nicht blind)"); print("=" * 90)
H0 = S0(0.3, ax); ev = np.sort(np.linalg.eigvalsh(H0 + 2 * 0.5 * np.eye(64)))
print("a1: Eigenwerte von S0 + 2*lam*1 bei lam = 1/2 (theta = 0.3, e1): min %.2e, max %.6f, Zahl der Nullen %d" % (ev[0], ev[-1], np.sum(np.abs(ev) < 1e-9)))
evs = {lam: np.unique(np.round(np.linalg.eigvalsh(S0(t, n) + 2 * lam * np.eye(64)), 9)) for lam in (0.25, 0.5, 1.0) for t, n in [(0.3, ax)]}
for lam in (0.25, 0.5, 1.0): print("    lam = %.2f: %s" % (lam, evs[lam]))
chk("a1: S0 + 2 lam 1 hat Eigenwerte +-1 + 2 lam (T-Zweig ruht bei lam = 1/2)", all(np.allclose(evs[l], sorted({-1 + 2 * l, 1 + 2 * l})) for l in (0.25, 0.5, 1.0)))
for lam in (0.5, 1.0, 2.0):
    th = np.arcsin(1 / (4 * lam)); Ae = A(th, ax, JB, lam); w = np.linalg.eigvals(Ae)
    alg = int(np.sum(np.abs(w) < 1e-4)); geo = 64 - np.linalg.matrix_rank(Ae, tol=1e-7); geo2 = 64 - np.linalg.matrix_rank(Ae @ Ae, tol=1e-7)
    print("a2: lam = %.2f, theta* = %.6f pi: Eigenwert 0 algebraisch %d, dim Kern A %d, dim Kern A^2 %d" % (lam, th / np.pi, alg, geo, geo2))
    if lam == 0.5: a2 = (alg, geo, geo2)
chk("a2: Rand ist Jordan-Punkt bei Frequenz 0 (alg 32, geo 16)", a2[0] == 32 and a2[1] == 16 and a2[2] == 32, str(a2))
# ---------------- Teil b1
print("=" * 90); print("b1: kleinste Strafe lam_PSD, ab der S0 + pen positiv semidefinit ist"); print("=" * 90)
def psd(t, n, lam, M=JB, kk=1.0, W=None):
    P = pen(M, lam) if W is None else pen_w(M, lam, W)
    return np.linalg.eigvalsh(S0(t, kk * n) + P)[0] > -1e-9
def lam_psd(t, n, M=JB, kk=1.0, hi=10.0):
    if not psd(t, n, hi, M, kk): return np.inf
    a, b = 0.0, hi
    while b - a > 1e-7:
        m = 0.5 * (a + b)
        if psd(t, n, m, M, kk): b = m
        else: a = m
    return b
THB = [0.0, np.pi/12, np.pi/6, np.pi/4, np.pi/3, np.pi/2]
LP = {}
for t in THB:
    row = [lam_psd(t, n) for n in dirs]; LP[t] = row
    fin = [x for x in row if np.isfinite(x)]
    print("theta = %.4f pi: endlich %d/28, min %s, max %s" % (t / np.pi, len(fin), "%.6f" % min(fin) if fin else "-", "%.6f" % max(fin) if fin else "-"))
    print("    " + " ".join("%s:%s" % (nm, "inf" if not np.isfinite(x) else "%.4f" % x) for nm, x in zip(names, row)))
b1 = any(all(np.isfinite(x) and abs(x - 0.5) < 1e-4 for x in LP[t]) for t in (0.0, np.pi/6))
chk("b1: lam_PSD = 1/2 fuer alle Richtungen bei theta = 0 oder pi/6", b1)
# ---------------- Teil b2
print("=" * 90); print("b2: Strafe mit |G| gewichtet, Koeffizient 1"); print("=" * 90)
def stabW(t, n, lam, W, M=JB, kk=1.0): return maxre(Om @ (S0(t, kk * n) + pen_w(M, lam, W))) < 1e-6
def edgeW(n, lam, W, M=JB, kk=1.0, scan=300):
    ts = np.linspace(0, np.pi / 2, scan + 1); prev = 0.0
    for t in ts[1:]:
        if not stabW(t, n, lam, W, M, kk):
            a, b = prev, t
            while b - a > 1e-6 * np.pi:
                m = 0.5 * (a + b)
                if stabW(m, n, lam, W, M, kk): a = m
                else: b = m
            return 0.5 * (a + b) / np.pi
        prev = t
    return None
Ad = Om @ (S0(0.0, ax) + pen_w(JB, 1.0, absG)); jd = jordan(Ad)
print("Deckel theta = 0, e1: max Re %.2e, dim Kern(A - i) %d, dim Kern(A - i)^2 %d" % (maxre(Ad), jd[0], jd[1]))
EW = [edgeW(n, 1.0, absG) for n in dirs]
print("    " + " ".join("%s:%s" % (nm, "  -   " if x is None else "%.4f" % x) for nm, x in zip(names, EW)))
fin = [x for x in EW if x is not None]; mn = min(fin) if fin else None
print("Minimum ueber Richtungen: %s" % ("-" if mn is None else "%.6f" % mn))
deck = all(maxre(Om @ (S0(0.0, n) + pen_w(JB, 1.0, absG))) < 1e-6 for n in dirs)
chk("b2: Minimum theta* = 1/6 und Deckel bei theta = 0 (alle Richtungen stabil)", mn is not None and abs(mn - 1/6) < 1e-4 and deck, "min %s, Deckel stabil %s" % (mn, deck))
# ---------------- Teil b3
print("=" * 90); print("b3: Kontrollen"); print("=" * 90)
sk = max(abs(lam_psd(0.0, n, kk=2.0) - 2 * lam_psd(0.0, n)) if np.isfinite(lam_psd(0.0, n)) else 0 for n in dirs[:4])
print("b3a: lam_PSD(|k| = 2) - 2 lam_PSD(|k| = 1), theta = 0, 4 Richtungen: max %.2e" % sk)
lc = [lam_psd(np.pi / 2, n, M=C16) for n in dirs[:6]]; lj = [lam_psd(0.0, n) for n in dirs[:6]]
print("b3b: C-Strafe bei pi/2 gegen J_B-Strafe bei 0 (6 Richtungen):", ["%.4f/%.4f" % (a, b) for a, b in zip(lc, lj)])
chk("b3: Skalierung und C = J_B um pi/2 gedreht", sk < 1e-5 and all((not np.isfinite(a) and not np.isfinite(b)) or abs(a - b) < 1e-5 for a, b in zip(lc, lj)))
print("=" * 90); print("Summe: %d PASS, %d FAIL" % tuple(PASS))
# ---------------- Nachtrag c (nachtraeglich, nach Sicht der Ausgabe, kein Kriterium)
print("=" * 90); print("Nachtrag (nachtraeglich): S0 auf dem Kern der Strafe F = J_B conj F; Rand der |G|-Strafe"); print("=" * 90)
Zq = np.zeros((N, N)); Rm = np.block([[Id, Zq, -JB, Zq], [Zq, Id, Zq, JB], [-JB, Zq, Id, Zq], [Zq, JB, Zq, Id]])
Kb = null_space(Rm)
for t in (0.0, np.pi / 6, np.pi / 2):
    for nm, n in (("e1", ax), ("z00", dirs[0])):
        e = np.linalg.eigvalsh(Kb.T @ S0(t, n) @ Kb); print("theta = %.4f pi, %s: dim Kern %d, Eigenwerte von S0 dort min %.6f max %.6f" % (t / np.pi, nm, Kb.shape[1], e[0], e[-1]))
print("|G|-Strafe, Achse e1: sin theta* = %.8f, 1/(2 sqrt 3) = %.8f" % (np.sin(min(fin) * np.pi), 1 / (2 * np.sqrt(3))))
for lam in (0.5, 2.0, 10.0, 100.0):
    print("theta = 0, e1, lam = %6.1f: kleinster Eigenwert von S0 + pen %.6f" % (lam, np.linalg.eigvalsh(S0(0.0, ax) + pen(JB, lam))[0]))
