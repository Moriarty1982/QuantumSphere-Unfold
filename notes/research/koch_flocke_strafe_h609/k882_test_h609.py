"""H609 (k882): Strafe als Koch-Flocke. Vorab: Vorab_H609_Koch_Flocke_Strafe.md (Commit a3f7b3f7).
Aufruf: python3 k882_test_h609.py > k882_out.txt.  Geruest wie k881."""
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

# ---------------- Teil a (Handrechnung, exakt mit sympy)
import sympy as sp
l, s, N_ = sp.symbols('lambda s N', positive=True)
r = (1 - 2*l)/(1 + 2*l)
chk("a1: lambda=1/4 -> Zweige 3/2, -1/2, Verhaeltnis 3 = 1/r_Koch", sp.simplify(r.subs(l, sp.Rational(1,4)) - sp.Rational(1,3)) == 0)
D = sp.log(4)/sp.log(3)
chk("a1: 1/2 ln 3 = ln 2 / D_Koch", sp.simplify(sp.log(3)/2 - sp.log(2)/D) == 0)
sol = sp.solve(sp.Eq((N_-2)/(N_+2), 1/(N_-1)), N_)
chk("a1: r=(N-2)/(N+2)=1/(N-1) nur bei N=4", sol == [4], str(sol))
lam_a2 = sp.solve(sp.Eq(sp.sin(sp.pi/3), 1/(4*l)), l)[0]
chk("a2: J_B-Rand pi/3 <=> lambda = 1/(2 sqrt3), t = 1/sqrt3", sp.simplify(lam_a2 - 1/(2*sp.sqrt(3))) == 0,
    "lambda=%s=%.6f, Rapiditaet artanh(1/sqrt3)=%.6f, 1/2 ln(2+sqrt3)=%.6f" % (lam_a2, float(lam_a2), float(sp.atanh(1/sp.sqrt(3))), float(sp.log(2+sp.sqrt(3))/2)))
chk("a2: C-Rand pi/3 = pi/2 - pi/6 <=> lambda = 1/2", sp.simplify(sp.sin(sp.pi/6) - 1/(4*sp.Rational(1,2))) == 0)
n_a3 = sp.log(2)/sp.log(sp.Rational(4,3))
chk("a3: lambda_n = 1/4 (4/3)^n trifft 1/2 nicht ganzzahlig", not float(n_a3).is_integer(), "n = %.6f" % float(n_a3))
th_l = {sp.Rational(1,4): sp.asin(sp.Rational(1,8)/sp.Rational(1,4)), sp.Rational(1,2): sp.asin(sp.Rational(1,4))}
chk("a4: Achsen: Frequenz^2-Verhaeltnis 3 <=> lambda sin theta = 1/8; lambda=1/4 -> pi/6", sp.simplify(th_l[sp.Rational(1,4)] - sp.pi/6) == 0,
    "lambda=1/2 -> theta=%.6f rad" % float(th_l[sp.Rational(1,2)]))
HS = R8 @ G; ev = np.sort(np.linalg.eigvalsh((HS + HS.T)/2))
chk("a5: H_S Vielfachheiten 14 x 1/2, 2 x 3/2", np.sum(np.abs(ev-0.5)<1e-9)==14 and np.sum(np.abs(ev-1.5)<1e-9)==2)
# Zweig-Vielfachheiten in Z2 (C-linearer Teil S0 + 2 lam 1 auf Achse e1, theta=0)
n1 = np.eye(8)[0]; Hlin = S0(0.0, n1) + 2*0.25*np.eye(64)
evl = np.sort(np.linalg.eigvalsh((Hlin+Hlin.T)/2))
chk("a5: Zweige (C-linear) bei lambda=1/4: 3/2 und -1/2 je 32 reelle Dim (16:16 komplex)",
    np.sum(np.abs(evl-1.5)<1e-9)==32 and np.sum(np.abs(evl+0.5)<1e-9)==32, str(sorted(set(np.round(evl,6)))))
# ---------------- Teil b1
dirs27 = [d for d, nm in zip(dirs, names) if nm != "e8"]
def f2ratio(Am):
    w = np.linalg.eigvals(Am); f = np.abs(w.imag[w.imag > 1e-9]); re = np.max(np.abs(w.real))
    return (f.max()/f.min())**2, re
print("b1: Frequenz^2-Verhaeltnis max/min je Richtung")
res = {}
for lam, th in [(0.25, np.pi/6), (0.125, np.pi/2), (1/(2*np.sqrt(3)), np.arcsin(1/(8/(2*np.sqrt(3))))), (0.5, np.arcsin(0.25))]:
    vals = []
    for n, nm in zip(dirs, names):
        if nm == "e8": continue
        q, re = f2ratio(A(th, n, JB, lam)); vals.append(q)
    vals = np.array(vals); res[lam] = vals
    print("  lambda=%.6f theta=%.6f: min %.6f max %.6f, Achsen e1..e7: %s" % (lam, th, vals.min(), vals.max(), np.round(vals[20:27], 6)))
chk("b1: bei lambda=1/4, theta=pi/6 alle 27 Richtungen Verhaeltnis 3", np.all(np.abs(res[0.25]-3) < 1e-6),
    "Abweichung max %.3e" % np.max(np.abs(res[0.25]-3)))
# ---------------- Teil b2
print("b2: Jordan-Bloecke bei Koch-Winkeln")
hits = {}
for lam in [0.125, 0.25, 0.5]:
    for Mn, M in [("J_B", JB), ("C16", C16)]:
        for th in [np.pi/3, 2*np.pi/3]:
            cnt = 0; ex = []
            for n, nm in zip(dirs, names):
                if nm == "e8": continue
                jb = jordan_any(A(th, n, M, lam))
                if jb: cnt += 1; ex.append((nm, jb[:2]))
            hits[(lam, Mn, round(th, 4))] = cnt
            print("  lambda=%.3f %s theta=%.4f: Richtungen mit Jordan-Block %d %s" % (lam, Mn, th, cnt, ex[:2]))
q = sum(v for (lam, _, _), v in hits.items() if lam == 0.25) > 0 and sum(v for (lam, _, _), v in hits.items() if lam != 0.25) == 0
chk("b2: Jordan-Block bei Koch-Winkel nur bei lambda=1/4", q)
print("Summe: %d PASS, %d FAIL" % tuple(PASS))
