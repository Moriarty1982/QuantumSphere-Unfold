"""H607 (k880): T-Zweig ruht = Lichtpunkt P, drei Werte fuer beta. Vorab: Vorab_H607_T_Zweig_Lichtpunkt.md (Commit 6f81e2d1).
Aufruf: python3 k880_test_h607.py > k880_out.txt.  Aufbau wie k879."""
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
BET = {"beta_sym": 0.5494056, "halb_ln3": 0.5*np.log(3), "beta_S": 0.549417509080936}
twoal = np.degrees(np.arccos(1/1.8646995798675325691))
BW = {"15": 15.0, "30": 30.0, "45": 45.0, "60": 60.0, "75": 75.0, "2al": twoal, "90-2al": 90 - twoal,
      "30-2phi": 30 - 2*np.degrees(phi), "60-2phi": 60 - 2*np.degrees(phi), "15+2phi": 15 + 2*np.degrees(phi), "15-2phi": 15 - 2*np.degrees(phi)}
print("=" * 90); print("Teil a (nicht blind)"); print("=" * 90)
for t in (0.25, 0.5, 1.0, 2.0):
    lam = t / 2; ev = np.unique(np.round(np.linalg.eigvalsh(S0(0.3, ax) + 2 * lam * np.eye(64)), 9))
    Ep, Em = 1 + t, t - 1
    print("t = %.2f: Eigenwerte %s, E+/|E-| = %s, e^(2 artanh t) = %s" % (t, ev, "inf" if Em == 0 else "%.9f" % (Ep / abs(Em)), "-" if t >= 1 else "%.9f" % np.exp(2 * np.arctanh(t))))
chk("a1: T-Zweig-Energie t - 1 null genau bei t = 1 (P)", np.isclose(np.unique(np.round(np.linalg.eigvalsh(S0(0.3, ax) + np.eye(64)), 9))[0], 0))
chk("a2: E+/|E-| = e^(2 artanh t) bei t = 1/2 gleich 3", np.isclose(1.5 / 0.5, np.exp(2 * np.arctanh(0.5))))
chk("a3: artanh(1/2) = 1/2 ln 3", np.isclose(np.arctanh(0.5), 0.5 * np.log(3), atol=1e-15))
def unstable(t, n, lam): return maxre(A(t, n, JB, lam)) > 1e-6
def edge(n, lam):
    gr = np.linspace(0, np.pi / 2, 91)[1:]
    for i, th in enumerate(gr):
        if unstable(th, n, lam):
            a, b = (gr[i - 1] if i else 0.0), th
            while b - a > 1e-9:
                m = 0.5 * (a + b)
                if unstable(m, n, lam): b = m
                else: a = m
            return b
    return np.inf
print("=" * 90); print("b1: Rand theta* an M (lam = beta/2) und T (lam = 1/(2 beta))"); print("=" * 90)
RES = {}
for key, b in BET.items():
    for fr, lam in (("M", b / 2), ("T", 1 / (2 * b))):
        es = [edge(n, lam) for n in dirs]; fin = [e for e in es if np.isfinite(e)]
        mn = np.degrees(min(fin)) if fin else np.inf
        ex = np.degrees(np.arcsin(min(1.0, 1 / (4 * lam))))
        RES[(key, fr)] = mn
        hits = [k for k, v in BW.items() if np.isfinite(mn) and abs(mn - v) < 1e-6 * 180]
        print("%-9s %s: lam = %.9f, theta*_min = %s deg (exakt arcsin(1/(4lam)) = %.9f), Streuung %s, endlich %d/28, Treffer %s" % (
            key, fr, lam, "inf" if not np.isfinite(mn) else "%.7f" % mn, ex,
            "-" if not fin else "%.4f-%.4f deg" % (np.degrees(min(fin)), np.degrees(max(fin))), len(fin), hits))
        print("    naechster Bestandswinkel: %s" % (min(((round(abs(mn - v), 6), k) for k, v in BW.items())),) if np.isfinite(mn) else "    -")
hitb1 = [k for k in RES if np.isfinite(RES[k]) and any(abs(RES[k] - v) < 1.8e-4 for v in BW.values())]
chk("b1: theta*_M oder theta*_T ist fuer genau einen beta-Wert ein Bestandswinkel", len({k[0] for k in hitb1}) == 1, str(hitb1))
print("=" * 90); print("b2: Jordan-Bloecke an M und T bei Bestandswinkeln"); print("=" * 90)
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
# Berichtigung beim ersten Lauf: Rundung des Clusterzentrums auf 5 Stellen gab falsche "Jordan"-Treffer mit dim Kern = 0 (kein Eigenwert); jetzt Mittelwert des Clusters und dim Kern > 0 verlangt.
THJ = {"0": 0.0, "pi/6": np.pi/6, "pi/3": np.pi/3, "pi/6-2phi": np.pi/6 - 2*phi, "pi/3-2phi": np.pi/3 - 2*phi}
b2hits = []
for key, b in BET.items():
    for fr, lam in (("M", b / 2), ("T", 1 / (2 * b))):
        for nm, th in THJ.items():
            for dn, n in (("e1", ax), ("z00", dirs[0]), ("e8", np.eye(8)[7])):
                J = jordan_any(A(th, n, JB, lam))
                if J: b2hits.append((key, fr, nm, dn, J[:2]))
for h in b2hits: print("   Jordan:", h)
print("   Zahl der Faelle mit Jordan-Block: %d von %d" % (len(b2hits), 3 * 2 * 5 * 3))
nonzero = [h for h in b2hits if h[2] != "0"]
print("   davon theta != 0: %d, Richtungen dort: %s" % (len(nonzero), sorted({h[3] for h in nonzero})))
ctrl = [(lam, nm, bool(jordan_any(A(th, np.eye(8)[7], JB, lam)))) for lam in (0.137, 0.37, 0.5, 1.3) for nm, th in (("pi/6", np.pi/6), ("pi/3", np.pi/3))]
print("   Kontrolle k || e8 bei beliebigem lam (H603):", ctrl)
chk("b2 (Wortlaut): Jordan-Block an M oder T bei Bestandswinkel theta != 0", len(nonzero) > 0)
chk("b2 (Sache): Jordan-Block bei theta != 0 ausserhalb der Achse e8 (nicht schon H603)", any(h[3] != "e8" for h in nonzero))
print("=" * 90); print("b3: Dualitaet t -> 1/t"); print("=" * 90)
b3ok = False
for t in (0.4, BET["beta_sym"], 0.8, 1.0, 1.25):
    l1, l2 = t / 2, 1 / (2 * t)
    e1 = np.degrees(np.arcsin(min(1, 1 / (4 * l1)))); e2 = np.degrees(np.arcsin(min(1, 1 / (4 * l2))))
    s1 = np.sort_complex(np.round(np.linalg.eigvals(A(0.4, ax, JB, l1)), 8)); s2 = np.sort_complex(np.round(np.linalg.eigvals(A(0.4, ax, JB, l2)), 8))
    rat = np.max(np.abs(s2)) / np.max(np.abs(s1))
    same = np.allclose(np.sort(np.abs(s1)) * rat, np.sort(np.abs(s2)), atol=1e-6)
    print("t = %.4f: theta*(t) = %.6f, theta*(1/t) = %.6f, 90 - theta*(t) = %.6f, Spektrum bis auf Skala gleich: %s" % (t, e1, e2, 90 - e1, same))
    if t != 1.0 and (abs(e2 - (90 - e1)) < 1e-6 or same): b3ok = True
chk("b3: Dualitaet verknuepft Rand oder Spektrum bei t und 1/t (t != 1)", b3ok)
print("=" * 90); print("b4: Verstaerkung des Abstands der beta-Werte"); print("=" * 90)
db = abs(BET["beta_sym"] - BET["halb_ln3"]) / BET["beta_sym"]
for fr in ("M", "T"):
    a1_, a2_ = RES[("beta_sym", fr)], RES[("halb_ln3", fr)]
    print("%s: theta* beta_sym %.7f, 1/2 ln 3 %.7f, rel. Abstand %.3e (beta: %.3e), Verstaerkung %.2f" % (fr, a1_, a2_, abs(a1_ - a2_) / a1_, db, abs(a1_ - a2_) / a1_ / db))
chk("b4: eine Groesse trennt die beta-Werte staerker als ihr eigener Abstand (Faktor > 10)",
    any(abs(RES[("beta_sym", f)] - RES[("halb_ln3", f)]) / RES[("beta_sym", f)] / db > 10 for f in ("M", "T")))
print("=" * 90); print("Summe: %d PASS, %d FAIL" % tuple(PASS))
