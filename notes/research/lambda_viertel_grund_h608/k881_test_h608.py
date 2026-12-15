"""H608 (k881): Bestandsgrund fuer lambda = 1/4. Vorab: Vorab_H608_Lambda_Viertel_Grund.md (Commit e238bfb6).
Aufruf: python3 k881_test_h608.py > k881_out.txt.  Geruest wie k880."""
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
names27 = names[:27]; dirs27 = dirs[:27]
def jordan_any(Am):
    w = np.linalg.eigvals(Am); out = []; used = np.zeros(len(w), bool)
    for i in range(len(w)):
        if used[i]: continue
        cl = np.abs(w - w[i]) < 1e-4; used |= cl
        if cl.sum() < 2: continue
        c = w[cl].mean(); Mm = Am - c * np.eye(64)
        g1 = 64 - np.linalg.matrix_rank(Mm, tol=1e-6); g2 = 64 - np.linalg.matrix_rank(Mm @ Mm, tol=1e-6)
        if g1 > 0 and g2 > g1: out.append((complex(np.round(c, 6)), int(g1), int(g2)))
    return out
def edge_gen(P, n, tol=1e-6):
    un = lambda th: maxre(Om @ (S0(th, n) + P)) > tol
    gr = np.linspace(0, np.pi / 2, 91)[1:]
    for i, th in enumerate(gr):
        if un(th):
            a, b = (gr[i - 1] if i else 0.0), th
            while b - a > 1e-9:
                m = 0.5 * (a + b)
                if un(m): b = m
                else: a = m
            return b
    return np.inf
def minedge(P):
    es = [edge_gen(P, n) for n in dirs27]; fin = [e for e in es if np.isfinite(e)]
    return (min(fin) if fin else np.inf), len(fin)
BWr = {"pi/12": np.pi/12, "pi/6": np.pi/6, "pi/4": np.pi/4, "pi/3": np.pi/3, "5pi/12": 5*np.pi/12, "pi/2": np.pi/2,
       "2al": np.arccos(1/1.8646995798675325691), "pi/2-2al": np.pi/2 - np.arccos(1/1.8646995798675325691),
       "pi/6-2phi": np.pi/6 - 2*phi, "pi/3-2phi": np.pi/3 - 2*phi}
# ---------------- Teil a
print("=" * 90); print("Teil a (nicht blind)"); print("=" * 90)
KR = np.block([[JB, np.zeros((N, N))], [np.zeros((N, N)), -JB]])       # F -> J_B conj(F) auf (Re, Im)
Pp = 0.5 * (np.eye(2 * N) + KR)
rng2 = np.random.default_rng(881); Fs = rng2.normal(size=(50, 2 * N))
d1 = max(abs(nrm(f - KR @ f) ** 2 - 4 * nrm((np.eye(2 * N) - Pp) @ f) ** 2) for f in Fs)
chk("a1: K^2 = 1, P^2 = P, ||F - KF||^2 = 4 ||(1-P)F||^2 (50 Felder), Rang P = 16",
    nrm(KR @ KR - np.eye(2 * N)) < 1e-12 and nrm(Pp @ Pp - Pp) < 1e-12 and d1 < 1e-10 and np.linalg.matrix_rank(Pp) == 16, "max Abw. %.1e" % d1)
A14 = Om @ (S0(np.pi / 2, ax) + pen(JB, 0.25))
w = np.linalg.eigvals(A14); print("lam = 1/4, theta = pi/2, e1: Eigenwerte (gerundet, eindeutig):", np.unique(np.round(w, 6)))
J14 = jordan_any(A14); print("   Jordan:", J14)
chk("a2: lam = 1/4, theta = pi/2, Achse e1: Frequenz 0 mit Jordan-Block, max Re ~ 0", any(abs(c) < 1e-5 for c, g1, g2 in J14) and maxre(A14) < 1e-5)
e25 = minedge(pen(JB, 0.25)); e26 = minedge(pen(JB, 0.26)); e24 = minedge(pen(JB, 0.24))
print("Rand J_B-Strafe: lam 0.24 %s, 0.25 %s, 0.26 %.6f (arcsin(1/1.04) = %.6f)" % (e24, e25, e26[0], np.arcsin(1 / 1.04)))
chk("a2': lam <= 1/4 voll stabil bis pi/2, lam > 1/4 nicht", not np.isfinite(e24[0]) and not np.isfinite(e25[0]) and np.isfinite(e26[0]))
cJ = bool(jordan_any(Om @ (S0(np.pi / 2, ax) + pen(C16, 0.25))))
cs1 = maxre(Om @ (S0(0.02, ax) + pen(C16, 0.25))); cs2 = maxre(Om @ (S0(0.02, ax) + pen(C16, 0.3)))
print("C-Strafe: Deckel bei pi/2 (Jordan) %s; max Re bei theta = 0.02: lam 1/4 %.2e, lam 0.3 %.2e" % (cJ, cs1, cs2))
chk("a3: bei lam = 1/4 reicht der C-Rand bis theta = 0 (J_B-Deckel), bei 0.3 nicht", cs1 < 1e-6 and cs2 > 1e-6)
# ---------------- b1
print("=" * 90); print("b1: gemeinsame Strafe J_B + C16"); print("=" * 90)
LAMS = [0.125, 0.25, 0.375, 0.5, 1.0]
Mc = JB + C16
print("(J_B + C16)^2 = 2:", nrm(Mc @ Mc - 2 * np.eye(N)) < 1e-12, "| {J_B, C16} =", nrm(JB @ C16 + C16 @ JB))
b1rows = {}
for lam in LAMS:
    P = pen(JB, lam) + pen(C16, lam)
    mn, nf = minedge(P)
    jh = []
    for nm, th in BWr.items():
        for dn, n in (("e1", ax), ("z00", dirs[0])):
            J = jordan_any(Om @ (S0(th, n) + P))
            if J: jh.append((nm, dn, J[:2]))
    hit = [k for k, v in BWr.items() if np.isfinite(mn) and abs(mn - v) < 1e-6]
    b1rows[lam] = (mn, hit, jh)
    print("lam = %.3f: Rand min %s (endlich %d/27), Bestandswinkel-Treffer %s, Jordan bei Bestandswinkeln: %s" % (
        lam, "inf" if not np.isfinite(mn) else "%.7f rad = %.5f deg" % (mn, np.degrees(mn)), nf, hit, jh if jh else "keiner"))
sel = [lam for lam in LAMS if b1rows[lam][1] or b1rows[lam][2]]
chk("b1: genau lam = 1/4 ausgezeichnet (Rand-Treffer oder Jordan bei Bestandswinkel)", sel == [0.25], "ausgezeichnet: %s" % sel)
# ---------------- b2
print("=" * 90); print("b2: Projektor-Strafe Gewicht 1 in der Bestands-Energie"); print("=" * 90)
HS = R8 @ G; HS = 0.5 * (HS + HS.T) if nrm(HS - HS.T) < 1e-12 else HS
print("H_S = R8 G symmetrisch: %s, Eigenwerte %s, [H_S, J_B] = %.1e" % (nrm(R8 @ G - (R8 @ G).T) < 1e-12, np.unique(np.round(np.linalg.eigvalsh(0.5 * (HS + HS.T)), 6)), nrm(HS @ JB - JB @ HS)))
b2hit = []
for wn, W in (("H_S", 0.5 * (HS + HS.T)), ("|G|", absG)):
    mn, nf = minedge(pen_w(JB, 0.25, W))
    hit = [k for k, v in BWr.items() if np.isfinite(mn) and abs(mn - v) < 1e-6]
    print("W = %s: Rand min %s (endlich %d/27), Treffer %s" % (wn, "inf" if not np.isfinite(mn) else "%.7f rad = %.5f deg, sin = %.7f" % (mn, np.degrees(mn), np.sin(mn)), nf, hit))
    if hit: b2hit.append((wn, hit))
chk("b2: Einheits-Projektorstrafe in H_S (bzw. |G|) trifft Rand pi/2 oder Bestandswinkel", bool(b2hit), str(b2hit))
print("=" * 90); print("Summe: %d PASS, %d FAIL" % tuple(PASS))
