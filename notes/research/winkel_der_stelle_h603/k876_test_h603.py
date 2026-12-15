"""H603 (k876): Hat die Stelle einen eigenen Winkel? Vorab: Vorab_H603_Winkel_der_Stelle.md (Commit f2bdcd66).
Aufruf: python3 k876_test_h603.py > k876_out.txt.  Aufbau wie k873/k875 (Z2 = D_theta mit aeusserem i, Paar F_k, F_{-k} realifiziert)."""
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
rng = np.random.default_rng(876)
chk("Vorbedingung: C16 ist Automorphismus (C16 (xy) = (C16 x)(C16 y), 200 Paare)",
    max(nrm(C16 @ mul(x, y) - mul(C16 @ x, C16 @ y)) for x, y in rng.normal(size=(200, 2, N))) < 1e-12)

print("=" * 90); print("K1: Zeitumkehr C = C16 auf der Einheiten-Familie"); print("=" * 90)
ok = True
for t in rng.uniform(-4, 4, 10):
    U, Um = units(t), units(-t)
    ok &= all(nrm(C16 @ U[j] @ C16 - Um[j]) < 1e-12 for j in range(7)) and nrm(C16 @ L8 @ C16 + L8) < 1e-12
chk("a1: C16 L(u_theta) C16 = L(u_-theta), C16 L8 C16 = -L8 (10 zufaellige theta) => C16 D_theta(k) C16 = D_-theta(k~), k~_8 = -k_8", ok)
def fam_closed(t):  # Familie {±L(u_t,i)} unter C geschlossen?
    U, Um = units(t), units(-t)
    return all(min(nrm(Um[j] - U[j]), nrm(Um[j] + U[j])) < 1e-9 for j in range(7))
tt = np.linspace(0, 2 * np.pi, 2401)
cl = [round(t / np.pi, 4) for t in tt if fam_closed(t)]
print("   Familie (bis auf Vorzeichen je Einheit) unter C geschlossen fuer theta/pi in", cl)
chk("a1': Menge der C-geschlossenen theta = pi Z (Vorab-Erwartung)", cl == [0.0, 1.0, 2.0], "gefunden %s" % cl)
# Deckel mit festem J_B an den C-geschlossenen Winkeln
for t in [0, np.pi/2, np.pi, 3*np.pi/2]:
    d = rng.normal(size=8); d /= nrm(d); A = Om @ (S0(t, d) + pen(JB, 0.5))
    print("   theta/pi = %.2f: fester J_B, max Re %.2e, Jordan (dim ker, dim ker^2) %s" % (t / np.pi, maxre(A), jordan(A)))

print("\n" + "=" * 90); print("K2: Stelle laengs der Tiefe (k = e8), feste Strafe J_B"); print("=" * 90)
e8 = np.zeros(8); e8[7] = 1
chk("Vorbedingung: {J_B, L8} = 0", nrm(JB @ L8 + L8 @ JB) < 1e-12)
okA = True; rows = []
for t in TH:
    for lam in (0.5, 1.0):
        A = Om @ (S0(t, e8) + pen(JB, lam)); r = maxre(A); j = jordan(A); okA &= r < 1e-6 and j[1] > j[0]; rows.append((t, lam, r, j))
for t, lam, r, j in rows[::2]: print("   theta = %.6f, lam = 0.5: max Re %.2e, Jordan %s" % (t, r, j))
print("   |S0(theta,e8) - S0(0,e8)| max ueber theta:", max(nrm(S0(t, e8) - S0(0, e8)) for t in TH))
chk("a2: k = e8, fester J_B, 12 theta x 2 lam: stabil mit Jordan-Bloecken (theta faellt heraus)", okA)

print("\n   a5 Robustheit: k = cos(eps) e8 + sin(eps) n")
dirs = []
for _ in range(8):
    n = rng.normal(size=8); n[7] = 0; dirs.append(n / nrm(n))
for lab, t in [("pi/6", np.pi/6), ("Im gemessen", np.pi/6 - 2*phi), ("pi/3", np.pi/3), ("Re gemessen", np.pi/3 - 2*phi), ("pi/2", np.pi/2)]:
    edges = []; jsmall = []
    for n in dirs:
        kk = lambda e: np.cos(e) * e8 + np.sin(e) * n
        f = lambda e: maxre(Om @ (S0(t, kk(e)) + pen(JB, 0.5)))
        if f(np.pi / 2) < 1e-6: edges.append(np.inf); continue
        lo, hi = 0.0, np.pi / 2
        for _ in range(50):
            m = (lo + hi) / 2
            if f(m) > 1e-6: hi = m
            else: lo = m
        edges.append(hi); jsmall.append(jordan(Om @ (S0(t, kk(hi / 2)) + pen(JB, 0.5))))
    print("   theta = %-12s instabil ab eps/pi = %s | Jordan bei eps = Rand/2: %s" % (lab, np.round(np.array(edges) / np.pi, 6).tolist(), jsmall[:3]))

print("\n" + "=" * 90); print("K3: Kompensator-Energie laengs der G-Drift"); print("=" * 90)
P0 = pen(JB, 1.0); Kv = null_space(P0); print("   dim Kern der theta=0-Strafe:", Kv.shape[1])
SS = lambda t: np.kron(np.eye(4), S(t))
Es = []
for t in tt:
    W = SS(t) @ Kv; Q = W.T @ P0 @ W; w = np.linalg.eigvalsh((Q + Q.T) / 2); Es.append((t, w.min(), w.max()))
zmin = [round(t / np.pi, 4) for t, a, b in Es if b < 1e-9]; zany = [round(t / np.pi, 4) for t, a, b in Es if a < 1e-9]
print("   E(theta) = 0 fuer den ganzen Kern bei theta/pi in", zmin)
print("   E(theta) = 0 fuer mindestens einen Kernvektor bei theta/pi in", zany[:12], "..." if len(zany) > 12 else "", "(Anzahl %d von %d)" % (len(zany), len(tt)))
for tp in (0, 1/6, 1/4, 1/3, 1/2, 1):
    t = tp * np.pi; W = SS(t) @ Kv; w = np.linalg.eigvalsh(W.T @ P0 @ W); print("   theta/pi = %.4f: E min %.4f, max %.4f" % (tp, w.min(), w.max()))
chk("a3: Minima von E(theta) (ganzer Kern) = pi Z (Vorab-Erwartung)", zmin == [0.0, 1.0, 2.0], "gefunden %s" % zmin)

print("\n" + "=" * 90); print("K4: Kopien bei k pi/3, fester J_B"); print("=" * 90)
dd = [d / nrm(d) for d in rng.normal(size=(10, 8))]
dk = []
for m in range(6):
    t = m * np.pi / 3; r = max(maxre(Om @ (S0(t, d) + pen(JB, 0.5))) for d in dd); j = jordan(Om @ (S0(t, dd[0]) + pen(JB, 0.5)))
    deck = r < 1e-6 and j == (16, 32); dk.append(deck); print("   Kopie m = %d (theta = %d pi/3): max Re %.2e, Jordan %s, Deckel %s" % (m, m, r, j, deck))
chk("a4: Deckel mit festem J_B genau bei den Kopien m = 0, 3", dk == [True, False, False, True, False, False], str(dk))
print("\nZusammenfassung: %d PASS, %d FAIL" % tuple(PASS))
