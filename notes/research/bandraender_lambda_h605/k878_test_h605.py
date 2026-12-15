"""H605 (k878): Bandraender der Strafe gegen lambda. Vorab: Vorab_H605_Bandraender_lambda.md (Commit a3610398).
Aufruf: python3 k878_test_h605.py > k878_out.txt.  Aufbau wie k873/k875 (Z2 = D_theta mit aeusserem i, Paar F_k, F_{-k} realifiziert)."""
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

rng = np.random.default_rng(878)
def A(t, n, M, lam, kk=1.0): return Om @ (S0(t, kk * n) + pen(M, lam))
def stab(t, n, M, lam, kk=1.0): return maxre(A(t, n, M, lam, kk)) < 1e-6
def edge(n, lam, M=None, kk=1.0, scan=300):
    M = JB if M is None else M
    ts = np.linspace(0, np.pi / 2, scan + 1)
    prev = 0.0
    for t in ts[1:]:
        if not stab(t, n, M, lam, kk):
            a, b = prev, t
            while b - a > 1e-6 * np.pi:
                m = 0.5 * (a + b)
                if stab(m, n, M, lam, kk): a = m
                else: b = m
            return 0.5 * (a + b) / np.pi
        prev = t
    return None
dirs = [d / nrm(d) for d in rng.normal(size=(20, 8))] + [np.eye(8)[j] for j in range(8)]
names = ["z%02d" % i for i in range(20)] + ["e%d" % (j + 1) for j in range(7)] + ["e8"]
LAM = [0.1, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 4.0]
print("=" * 90); print("a: Rand theta*/pi der festen J_B-Strafe (kleinstes theta > 0 mit Instabilitaet)"); print("=" * 90)
T = {}
for lam in LAM:
    row = [edge(n, lam) for n in dirs]; T[lam] = row
    fin = [x for x in row if x is not None]
    if fin: print("lam = %4.2f: min %.5f  median %.5f  max %.5f  (stabil bis pi/2: %d)" % (lam, min(fin), float(np.median(fin)), max(fin), row.count(None)))
    else: print("lam = %4.2f: alle %d Richtungen stabil bis pi/2" % (lam, len(row)))
    print("    " + " ".join("%s:%s" % (nm, "  -   " if x is None else "%.4f" % x) for nm, x in zip(names, row)))
print("\nSkalierung: |k| = 2, lam = 1 gegen |k| = 1, lam = 1/2 (4 Richtungen):")
sc = max(abs(edge(n, 1.0, kk=2.0) - edge(n, 0.5)) for n in dirs[:4]); print("   max Abw. %.2e" % sc)
chk("a0: theta* haengt nur von lam/|k| ab", sc < 1e-5)
print("\nKontrolle C-Strafe: Rand = 1/2 - theta*(J_B) (3 Richtungen, lam = 1/2):")
cc = 0.0
for n in dirs[:3]:
    tj = edge(n, 0.5)
    # C-Strafe stabil knapp innerhalb, instabil knapp ausserhalb von pi/2 - theta*
    ok1 = stab((0.5 - tj + 2e-3) * np.pi, n, C16, 0.5) and not stab((0.5 - tj - 2e-3) * np.pi, n, C16, 0.5)
    print("   theta*_J = %.5f, C stabil bei 1/2 - theta* + 0.002 und instabil bei - 0.002: %s" % (tj, ok1)); cc += (not ok1)
chk("a1: C-Rand = pi/2 - J_B-Rand", cc == 0)
allv = [x for lam in LAM for x in T[lam] if x is not None]
print("\n" + "=" * 90); print("b: theta* = 1/6 fuer alle lam und Richtungen?"); print("=" * 90)
dev = max(abs(x - 1/6) for x in allv) if allv else 9
chk("b: |theta* - 1/6| < 1e-3 ueberall", dev < 1e-3 and all(x is not None for lam in LAM for x in T[lam]), "max Abw. %.4f" % dev)
print("\n" + "=" * 90); print("c: Gibt es ein lam*, bei dem alle Richtungen bei 1/6 liegen?"); print("=" * 90)
spread = {lam: (max(x for x in T[lam] if x is not None) - min(x for x in T[lam] if x is not None)) if any(x is not None for x in T[lam]) else float("nan") for lam in LAM}
for lam in LAM: print("   lam = %4.2f: Streuung ueber Richtungen %.5f" % (lam, spread[lam]))
chk("c (Rechenteil): bei einem lam Streuung < 1e-3 und Wert 1/6", any(spread[l] < 1e-3 and None not in T[l] and abs(np.median(T[l]) - 1/6) < 1e-3 for l in LAM))
print("\n" + "=" * 90); print("d: Minimum ueber Richtungen bei lam = 1/2"); print("=" * 90)
m5 = min(x for x in T[0.5] if x is not None)
chk("d: min_n theta*(1/2, n) = 1/6 (|.| < 1e-4)", abs(m5 - 1/6) < 1e-4, "min %.6f, Abstand %.2e" % (m5, abs(m5 - 1/6)))
print("\n" + "=" * 90); print("a2 (nachtraeglich, nach Sicht der Tabelle): Achsenrichtungen e1..e7 = Minimum; Formel sin theta* = 1/(4 lam)"); print("=" * 90)
mx = 0.0
for lam in (0.26, 0.3, 0.4, 0.5, 0.6, 0.8, 1.2, 3.0, 8.0):
    th = edge(np.eye(8)[0], lam, scan=600); f = np.arcsin(1 / (4 * lam)) / np.pi; mx = max(mx, abs(th - f))
    print("   lam = %4.2f: theta*(e1) = %.6f, arcsin(1/(4 lam))/pi = %.6f" % (lam, th, f))
chk("a2: theta*(e1) = arcsin(1/(4 lam))/pi (9 lam, < 1e-5)", mx < 1e-5, "max Abw. %.2e" % mx)
okm = all(min(x for x in T[l] if x is not None) >= np.arcsin(1 / (4 * l)) / np.pi - 1e-5 for l in LAM if l > 0.25)
chk("a3: kein Rasterpunkt unter der Achsenformel (Minimum ueber Richtungen = Achse)", okm)
print("\nZusammenfassung: %d PASS, %d FAIL" % tuple(PASS))
