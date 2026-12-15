"""H602 (k875): Ist die mit theta mitgedrehte Strafe J_B(theta) im Bestand begruendet? Vorab: Vorab_H602_Strafe_mitgedreht.md (Commit d6510929).
Aufruf: python3 k875_test_h602.py > k875_out.txt.  Aufbau wie k873 (H600): Z2 = D_theta mit aeusserem i, Paar F_k, F_{-k} realifiziert."""
import numpy as np
from scipy.linalg import null_space
nrm = np.linalg.norm; N = 16; rng = np.random.default_rng(873); Id = np.eye(N)
PASS = [0, 0]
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
RB = [np.array([mul(E[k], E[i]) for k in range(N)]).T for i in range(N)]
L8, R8 = LB[8], RB[8]; C16 = np.diag([1.0] * 8 + [-1.0] * 8)
JB = L8 @ C16; I = R8; G = -0.5 * L8 - R8
def units(t): return [np.cos(t) * LB[i] + np.sin(t) * LB[i + 8] for i in range(1, 8)] + [L8]
maxre = lambda A: np.max(np.linalg.eigvals(A).real)
def realS(H): return np.block([[H.real, -H.imag], [H.imag, H.real]])
Om1 = np.block([[np.zeros((N, N)), Id], [-Id, np.zeros((N, N))]]); Om = np.kron(np.eye(2), Om1); Jc = -Om
def S0(t, k):
    K = sum(k[j] * units(t)[j] for j in range(8)); Z = np.zeros((2 * N, 2 * N))
    return np.block([[realS(1j * K), Z], [Z, realS(-1j * K)]])
def Vanti(M, g):
    V = np.zeros((4 * N, 4 * N)); a1, b1, a2, b2 = [slice(i * N, (i + 1) * N) for i in range(4)]
    V[a2, a1] = g * M; V[a1, a2] = g * M.T; V[b2, b1] = -g * M; V[b1, b2] = -g * M.T; return V
def cplx(x): return x[:N] + 1j * x[N:2 * N], x[2 * N:3 * N] + 1j * x[3 * N:]
def thr(Af, glo=0.0, ghi=10.0):
    if maxre(Af(ghi)) < 1e-7: return np.inf
    for _ in range(60):
        gm = (glo + ghi) / 2
        if maxre(Af(gm)) > 1e-7: ghi = gm
import scipy.linalg as sl
rng = np.random.default_rng(875)
S = lambda t: sl.expm(t * G)
JBt = lambda t: S(t) @ JB @ S(t).T
def pen(M, lam):
    Z = np.zeros((N, N)); Rm = np.block([[Id, Z, -M, Z], [Z, Id, Z, M], [-M, Z, Id, Z], [Z, M, Z, Id]]); return lam * Rm.T @ Rm
phi = 0.0395773
TH = {"0": 0.0, "pi/6": np.pi/6, "pi/4": np.pi/4, "pi/3": np.pi/3, "pi/2": np.pi/2, "2pi/3": 2*np.pi/3, "1": 1.0, "sqrt2": np.sqrt(2),
      "pi/6-2phi (Im)": np.pi/6 - 2*phi, "pi/3-2phi (Re)": np.pi/3 - 2*phi, "2.5": 2.5, "pi": np.pi}

print("=" * 90); print("Teil a: Strafe mit J_B(theta) = S J_B S^T, S = e^{theta G}"); print("=" * 90)
chk("a0: D_theta = S(theta) D_0 S(theta)^T (Einheiten), theta = 0.7", max(nrm(S(0.7) @ u0 @ S(0.7).T - ut) for u0, ut in zip(units(0), units(0.7))) < 1e-12)
okA = True; worst = 0
for name, t in TH.items():
    M = JBt(t); ok1 = nrm(M - M.T) < 1e-12 and nrm(M @ M - Id) < 1e-12
    ok2 = all(nrm(pen(M, lam) - (2 * lam * np.eye(4 * N) + Vanti(M, -2 * lam))) < 1e-11 for lam in (0.5, 1.0))
    rates = [maxre(Om @ (S0(t, kk / nrm(kk)) + pen(M, lam))) for lam in (0.5, 1.0) for kk in rng.normal(size=(20, 8))]
    worst = max(worst, max(rates)); okA &= ok1 and ok2 and max(rates) < 1e-6
    print("   theta = %-15s involution %s, Zerlegung %s, max Re (40 Laeufe) %.2e" % (name, ok1, ok2, max(rates)))
chk("a: fuer alle 12 theta Strafe = 2 lam + Vanti(J_B(theta), -2 lam) und stabil (max Re <= 1e-6)", okA, "max %.2e" % worst)
# Gegenstueck: feste Strafe J_B bei denselben theta
for name, t in TH.items():
    rates = [maxre(Om @ (S0(t, kk / nrm(kk)) + pen(JB, 0.5))) for kk in rng.normal(size=(20, 8))]
    print("   Vergleich fest J_B: theta = %-15s max Re %.3e, Anteil instabil %.2f" % (name, max(rates), np.mean(np.array(rates) > 1e-6)))

print("\n" + "=" * 90); print("Teil b: Bestandsaussagen mit J_B(theta) beim Bestandswinkel"); print("=" * 90)
X = R8 @ C16; JL = -L8 @ R8
chk("Bestand: {1, J_B, X, J_L} Klein-Gruppe (fest)", nrm(JB @ X - X @ JB) < 1e-12 and nrm(JB @ X - JL) < 1e-12 and nrm(X @ X - Id) < 1e-12,
    "|J_B X - J_L| = %.1e" % nrm(JB @ X - JL))
kern = [0, 8]
def kern2(M): return M[np.ix_(kern, kern)]
print("   Kern invariant unter G:", nrm(G[np.ix_([i for i in range(N) if i not in kern], kern)]) < 1e-12, "| G auf Kern:", np.round(kern2(G), 6).tolist())
def fixangles(M):
    w, V = np.linalg.eigh(kern2(M)); out = []
    for j in range(2):
        a = np.degrees(np.arctan2(V[1, j], V[0, j])) % 180; out.append((round(w[j], 9), a))
    return out
def check_b(t, label):
    M = JBt(t)
    leak = nrm(M[np.ix_([i for i in range(N) if i not in kern], kern)])
    b1 = nrm(M @ X - X @ M) < 1e-10 and nrm(M @ X - JL) < 1e-10
    fa = fixangles(M); plus = [a for w, a in fa if w > 0][0]
    b2 = min(abs(plus - 45), abs(plus - 135)) < 1e-7
    # b3: reine Fixpunkte von Phi_g auf dem Kern = Eigenstrahlen von g (2x2)
    g2 = kern2(M); w, V = np.linalg.eigh(g2); rays = sorted(np.degrees(np.arctan2(V[1], V[0])) % 180)
    # Pruefe direkt: rho = P_psi fix unter Phi_g
    fix = []
    for a in np.linspace(0, 180, 3601)[:-1]:
        p = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]); P = np.outer(p, p)
        if nrm(P - 0.5 * (P + g2 @ P @ g2)) < 1e-3: fix.append(round(a, 2))
    b3 = all(min(abs(r - 45), abs(r - 135)) < 1e-7 for r in rays)
    print("   %-28s theta = %.7f: Kern-Leck %.1e | b1 Klein mit festem X,J_L: %s (|[J,X]| %.2e) | Fixstrahl(+1) %.6f deg | Kern-Eigenstrahlen %s | Raster-Fixpunkte %s"
          % (label, t, leak, b1, nrm(M @ X - X @ M), plus, np.round(rays, 6).tolist(), fix[:6]))
    return b1, b2, b3, plus
res = {}
for lab, t in [("Im-Sektor Baum (d=pi/12)", np.pi/6), ("Im-Sektor gemessen", np.pi/6 - 2*phi), ("Re-Sektor Baum (d=pi/6)", np.pi/3), ("Re-Sektor gemessen", np.pi/3 - 2*phi)]:
    res[lab] = check_b(t, lab)
for lab in res:
    b1, b2, b3, a = res[lab]; chk("b (%s): b1 %s, b2 %s, b3 %s" % (lab, b1, b2, b3), b1 and b2 and b3, "Fixstrahl %.6f deg" % a)
# Formel Fixstrahl(theta)
ts = np.linspace(-3, 3, 61); dev = max(abs(((fixangles(JBt(t))[1][1] if fixangles(JBt(t))[1][0] > 0 else fixangles(JBt(t))[0][1]) - (45 + np.degrees(1.5 * t))) % 180) for t in ts)
dev = min(dev, 180 - dev) if dev > 90 else dev
dev2 = max(min(abs(((x - (45 - np.degrees(1.5 * t))) % 180)), 180 - abs(((x - (45 - np.degrees(1.5 * t))) % 180))) for t in ts for x in [[a for w, a in fixangles(JBt(t)) if w > 0][0]])
dev1 = max(min(abs(((x - (45 + np.degrees(1.5 * t))) % 180)), 180 - abs(((x - (45 + np.degrees(1.5 * t))) % 180))) for t in ts for x in [[a for w, a in fixangles(JBt(t)) if w > 0][0]])
print("   Fixstrahl(+1) von J_B(theta) gegen 45 + 3theta/2: max Abw %.2e deg; gegen 45 - 3theta/2: %.2e deg" % (dev1, dev2))
chk("Formel: Fixstrahl von J_B(theta) auf dem Kern = 45 deg -+ 3 theta/2 (eine der beiden Vorzeichen-Konventionen)", min(dev1, dev2) < 1e-7)

print("\n" + "=" * 90); print("Zusatz d: wann ist J_B(theta) = J_B, wann gilt b"); print("=" * 90)
tt = np.linspace(0, 4 * np.pi, 4001)
eq = [round(t / np.pi, 4) for t in tt if nrm(JBt(t) - JB) < 1e-8]
print("   J_B(theta) = J_B fuer theta/pi in", eq)
b2set = [round(t / np.pi, 4) for t in tt if min(abs([a for w, a in fixangles(JBt(t)) if w > 0][0] - 45), abs([a for w, a in fixangles(JBt(t)) if w > 0][0] - 135)) < 1e-6]
print("   Kern-Fixstrahlen-Menge {45,135} fuer theta/pi in", b2set)
b1set = [round(t / np.pi, 4) for t in tt if nrm(JBt(t) @ X - X @ JBt(t)) < 1e-8]
print("   [J_B(theta), X] = 0 fuer theta/pi in", b1set)
# Wirkung auf Richtungen: Anteil ausserhalb Kern
print("   |J_B(theta) - J_B| auf Richtungen (theta = pi/6, pi/3):", round(nrm((JBt(np.pi/6) - JB)[2:, 2:]), 4), round(nrm((JBt(np.pi/3) - JB)[2:, 2:]), 4))
print("\nZusammenfassung: %d PASS, %d FAIL" % tuple(PASS))
