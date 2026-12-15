"""H604 (k877): Zeitumkehr C als Strafe. Vorab: Vorab_H604_Zeitumkehr_als_Strafe.md (Commit cf51211d).
Aufruf: python3 k877_test_h604.py > k877_out.txt.  Aufbau wie k873/k875 (Z2 = D_theta mit aeusserem i, Paar F_k, F_{-k} realifiziert)."""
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

print("=" * 90); print("K1: Zeitumkehr C = C16 auf der Einheiten-Familie"); print("=" * 90)
ok = True
X = R8 @ C16; JL = -L8 @ R8
Z = np.zeros((N, N))
def comm(a, b): return nrm(a @ b - b @ a)
def acomm(a, b): return nrm(a @ b + b @ a)
print("=" * 90); print("a: Zerlegung der C-Strafe"); print("=" * 90)
ok = True
for lam in (0.3, 0.5, 1.0):
    P = pen(C16, lam)
    Mpair = np.block([[Z, Z, -C16, Z], [Z, Z, Z, C16], [-C16, Z, Z, Z], [Z, C16, Z, Z]])
    ok &= nrm(P - (2 * lam * np.eye(4 * N) + 2 * lam * Mpair)) < 1e-12
chk("a: pen(C16, lam) = 2 lam 1 + 2 lam * Paarkopplung(M = C16)  (Verstimmung = |g| = 2 lam)", ok)
print("   Vorzeichen: C16 mit L_i (i<8):", max(comm(C16, LB[i]) for i in range(1, 8)), " antikomm. mit L8, L_i+8:",
      acomm(C16, L8), max(acomm(C16, LB[i]) for i in range(9, 16)))

print("\n" + "=" * 90); print("b: Deckelwinkel der festen C-Strafe (10 Richtungen)"); print("=" * 90)
dd = [d / nrm(d) for d in rng.normal(size=(10, 8))]
def deck(t, M, lam=0.5, dirs=dd):
    r = max(maxre(Om @ (S0(t, d) + pen(M, lam))) for d in dirs)
    j = jordan(Om @ (S0(t, dirs[0]) + pen(M, lam)))
    return r < 1e-6 and j == (16, 32), r, j
grid = np.linspace(0, 2 * np.pi, 2401)[:-1]
dd3 = dd[:3]
coarse = [t for t in grid if max(maxre(Om @ (S0(t, d) + pen(C16, 0.5))) for d in dd3) < 1e-6]
cp = [float(round(t / np.pi, 4)) for t in coarse]; iv = []
for x in cp:
    if iv and abs(x - iv[-1][1] - 2 / 2400) < 1e-3: iv[-1][1] = x
    else: iv.append([x, x])
print("   stabil fuer 3 Richtungen (lam = 0.5) bei theta/pi in den Intervallen (Gitter 2400):", iv)
ThC = [float(round(t / np.pi, 4)) for t in coarse if deck(t, C16)[0]]
print("   Deckel (10 Richtungen, Jordan 16/32) bei theta/pi:", ThC)
BW = {"pi/6": np.pi/6, "pi/3": np.pi/3, "pi/6-2phi": np.pi/6 - 2*phi, "pi/3-2phi": np.pi/3 - 2*phi, "0": 0.0, "pi/2": np.pi/2, "pi": np.pi}
hit = False
for lab, t in BW.items():
    for lam in (0.5, 1.0):
        d, r, j = deck(t, C16, lam); print("   C16 theta = %-10s lam = %.1f: max Re %.3e, Jordan %s, Deckel %s" % (lab, lam, r, j, d))
        if lab in ("pi/6", "pi/3", "pi/6-2phi", "pi/3-2phi") and d: hit = True
    d, r, j = deck(t, JB); print("   J_B theta = %-10s lam = 0.5: max Re %.3e, Jordan %s, Deckel %s" % (lab, r, j, d))
chk("b: Theta_C enthaelt einen Bestandswinkel (pi/6, pi/3, gemessen)", hit)
chk("b': Theta_C = pi/2 + pi Z (Handrechnung)", ThC == [0.5, 1.5], str(ThC))
# Antikommutation mit allen Einheiten genau bei cos theta = 0
ac = [float(round(t / np.pi, 4)) for t in grid if max(acomm(C16, U) for U in units(t)) < 1e-9]
print("   C16 antikommutiert mit allen 8 Einheiten bei theta/pi:", ac)
print("   Folge: S(pi/2) L_i S(pi/2)^T = L(u_pi/2)_i, S L8 S^T = L8, also C-Strafe bei theta = S-Konjugat der (-J_B)-Strafe bei theta - pi/2")

print("\n" + "=" * 90); print("c: Kernwirkung"); print("=" * 90)
Ck = C16[np.ix_([0, 8], [0, 8])]; Jk = JB[np.ix_([0, 8], [0, 8])]
print("   C auf Kern (1, e8):\n", Ck, "\n   J_B auf Kern:\n", Jk)
def fixrays(Mk):
    out = []
    for a in np.arange(0, 180, 0.5):
        v = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]); w = Mk @ v
        if min(nrm(w - v), nrm(w + v)) < 1e-9: out.append(a)
    return out
fc = fixrays(Ck); print("   Fixstrahlen C:", [float(x) for x in fc], " J_B:", [float(x) for x in fixrays(Jk)])
chk("c: 45 Grad unter den Fixstrahlen von C (Z2 bleibt)", 45.0 in fc, str([float(x) for x in fc]))

print("\n" + "=" * 90); print("d: Klein-Gruppe"); print("=" * 90)
for lab, K in (("J_B", JB), ("X", X), ("J_L", JL)):
    print("   [C16, %s] = %.3e, {C16, %s} = %.3e" % (lab, comm(C16, K), lab, acomm(C16, K)))
print("   C16 = J_B * ? : J_B C16 = L8, X C16 = R8 (Pruefung):", nrm(JB @ C16 - L8), nrm(X @ C16 - R8))

print("\n" + "=" * 90); print("e: Ist C16 eine gedrehte J_B?"); print("=" * 90)
best = (9, None)
for t in grid:
    Jt = S(t) @ JB @ S(t).T
    for s in (1, -1):
        for lab, K in (("1", Id), ("J_B", JB), ("X", X), ("J_L", JL)):
            v = nrm(C16 - s * Jt @ K)
            if v < best[0]: best = (float(v), (float(round(t / np.pi, 4)), s, lab))
print("   min || C16 - s J_B(theta) K || =", best)
chk("e: C16 = s J_B(theta) K fuer ein theta, K in Klein (gedrehte J_B-Strafe)", best[0] < 1e-9, str(best))
# Spektrale Aequivalenz: C-Strafe bei theta vs J_B-Strafe bei theta - pi/2
# Folge: C-Strafe bei theta ist J_B-Strafe bei theta - pi/2 (Spektren gleich)
dv = 0.0
for t in (np.pi/2, np.pi/6, np.pi/3, 1.0):
    for d in dd3:
        a = np.linalg.eigvals(Om @ (S0(t, d) + pen(C16, 0.5)))
        b = np.linalg.eigvals(Om @ (S0(t - np.pi/2, d) + pen(JB, 0.5)))
        from scipy.optimize import linear_sum_assignment
        cost = np.abs(a[:, None] - b[None, :]); r_, c_ = linear_sum_assignment(cost)
        dv = max(dv, cost[r_, c_].max())  # Zuordnung statt Sortierung (Sortierung ist bei Entartung instabil)
chk("e': Spektrum C-Strafe bei theta = Spektrum J_B-Strafe bei theta - pi/2 (4 theta x 3 Richtungen)", dv < 1e-4, "max Abw. %.2e (Jordan-Bloecke bei pi/2: Abw. ~ sqrt(eps))" % dv)
print("\nZusammenfassung: %d PASS, %d FAIL" % tuple(PASS))
