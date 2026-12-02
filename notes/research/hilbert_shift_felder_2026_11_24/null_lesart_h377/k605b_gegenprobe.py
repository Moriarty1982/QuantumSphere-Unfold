# k605b: unabhaengige Python-Gegenprobe zu k605 (H377). Eigene Cayley-Dickson-Implementierung, numpy/sympy.
import numpy as np, sympy as sp, itertools
from collections import Counter
TOL = 1e-12
rng = np.random.default_rng(12345)

def conj(x):
    y = -x.copy(); y[0] = x[0]; return y
def cd(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2
    a, b = x[:h], x[h:]; c, d = y[:h], y[h:]
    return np.concatenate([cd(a, c) - cd(conj(d), b), cd(d, a) + cd(b, conj(c))])
E = np.eye(16, dtype=np.int64)
def Lm(i): return np.array([cd(E[i], E[j]) for j in range(16)], dtype=np.int64).T
def Rm(i): return np.array([cd(E[j], E[i]) for j in range(16)], dtype=np.int64).T
I16 = np.eye(16, dtype=np.int64)
L = [Lm(i) for i in range(16)]
L8, R8 = L[8], Rm(8)
J = -L8 @ R8
G = -sp.Rational(1, 2) * sp.Matrix(L8) - sp.Matrix(R8)
Lam_s = sp.Matrix(L8) * G
Jm = sp.Matrix(J)
Lam = np.array(Lam_s.tolist(), dtype=float)
Jf = J.astype(float)
nrm = lambda M: float(np.linalg.norm(M))
def ac(A, B): return A @ B + B @ A
def cm(A, B): return A @ B - B @ A
def eigmult(M, nd=9):
    ev = np.linalg.eigvals(M)
    c = Counter()
    for v in ev: c[(round(v.real, nd) + 0.0, round(v.imag, nd) + 0.0)] += 1
    return sorted(c.items())
print("k605b Gegenprobe (Python, numpy %s, sympy %s)" % (np.__version__, sp.__version__))
print("Sedenionen per eigener Cayley-Dickson-Implementierung; Basis e_0..e_15")
print("Kontrolle: e1*e2 =", cd(E[1], E[2]).tolist(), " e8*e8 =", cd(E[8], E[8]).tolist())

print("\n== A ==")
print("A0: Lam == 1/2 + J exakt:", Lam_s == sp.eye(16) / 2 + Jm, "; J^2 = 1:", bool((J @ J == I16).all()))
print("A0: Eigenwerte Lam mit Vielfachheit:", eigmult(Lam), " exakt (sympy):", {k: v for k, v in Lam_s.eigenvals().items()})
print("A1: {L_i,L_j} = -2 delta, i,j=1..8: ", all((ac(L[i], L[j]) == -2 * (i == j) * I16).all() for i in range(1, 9) for j in range(1, 9)))
viol = [(i, j) for i in range(1, 16) for j in range(i, 16) if not (ac(L[i], L[j]) == -2 * (i == j) * I16).all()]
print("A1': verletzte Paare (i<=j, 1..15) von 120:", len(viol))
Bm = {a: L8 @ L[a] for a in range(1, 8)}
print("A2: B_a^2 = -1, a=1..7:", [bool((Bm[a] @ Bm[a] == -I16).all()) for a in Bm])
print("A3: {J,B_a}=0:", [bool((ac(J, Bm[a]) == 0).all()) for a in Bm])
print("A3': [J,B_a]=0:", [bool((cm(J, Bm[a]) == 0).all()) for a in Bm])
print("A3'': Restnormen ||{J,B_a}||, ||[J,B_a]||:", [(round(nrm(ac(J, Bm[a])), 6), round(nrm(cm(J, Bm[a])), 6)) for a in Bm])

PK = (I16 + J) // 2 if ((I16 + J) % 2 == 0).all() else None
PD = (I16 - J) // 2
print("\n== B ==")
print("B0: PK Projektor:", bool((PK @ PK == PK).all()), " Rang PK, PD:", np.linalg.matrix_rank(PK), np.linalg.matrix_rank(PD))
print("B0: Bild von PK = span{e0,e8}:", sorted(set(np.nonzero(PK)[0].tolist())), "; PK == e0e0+e8e8:", bool((PK == np.diag([1 if k in (0, 8) else 0 for k in range(16)])).all()))
def Pspan(idx):
    P = np.zeros((16, 16), dtype=np.int64)
    for k in idx: P[k, k] = 1
    return P
Q = {a: PK + Pspan([a, 8 + a]) for a in range(1, 8)}
C = {a: I16 - Q[a] for a in Q}
print("B1: Q_a Projektor, Rang 4:", [bool((Q[a] @ Q[a] == Q[a]).all()) and int(np.linalg.matrix_rank(Q[a])) == 4 for a in Q])
print("B1: [Q_a,B_a]=0, [Q_a,J]=0:", [(bool((cm(Q[a], Bm[a]) == 0).all()), bool((cm(Q[a], J) == 0).all())) for a in Q])
res = []
for a in Q:
    ok1 = ok2 = 0.0; okJ = nrm(J @ C[a] + C[a])
    for _ in range(5):
        m, p = rng.normal(), rng.normal()
        T = m * Lam + 1j * p * Bm[a] - m / 2 * I16
        N = m * Lam + 1j * p * Bm[a]
        ok1 = max(ok1, nrm(Q[a] @ T @ T @ Q[a] - (m**2 + p**2) * Q[a]))
        X = (N + m / 2 * I16) @ C[a]
        ok2 = max(ok2, nrm(X @ X - p**2 * C[a]))
    res.append((a, ok1 < TOL, ok2 < TOL, okJ < TOL))
print("B1: (a, Q T^2 Q=(m^2+p^2)Q, C(N+m/2)^2=p^2 C, J=-1 auf C) zufaellig m,p:", res)
# symbolisch a=1
m, p = sp.symbols('m p')
Bs = sp.Matrix(Bm[1]); Qs = sp.Matrix(Q[1]); Cs = sp.Matrix(C[1])
Ts = m * Lam_s + sp.I * p * Bs - m / 2 * sp.eye(16)
Ns = m * Lam_s + sp.I * p * Bs
print("B1 sympy a=1: Q T^2 Q - (m^2+p^2) Q == 0:", sp.simplify(Qs * Ts * Ts * Qs - (m**2 + p**2) * Qs) == sp.zeros(16))
Xs = (Ns + m / 2 * sp.eye(16)) * Cs
print("B1 sympy a=1: (C(N+m/2))^2 - p^2 C == 0:", sp.simplify(Xs * Xs - p**2 * Cs) == sp.zeros(16))
print("B1 sympy a=1: Eigenwerte N:", Ns.eigenvals())
mv, pv = 1.0, 0.7
for a in (1, 4, 7):
    N = mv * Lam + 1j * pv * Bm[a]
    print("B1 numerisch a=%d: Eigenwerte N (m=1,p=0.7):" % a, eigmult(N, 8))
print("   erwartet: 1/2 +- sqrt(1+p^2) =", round(.5 + np.sqrt(1 + pv**2), 9), round(.5 - np.sqrt(1 + pv**2), 9), "je 2; -1/2 +- p =", -.5 + pv, -.5 - pv, "je 6")
pq = np.array([1, 2, 2, 0, 0, 0, 0.])
Nq = Lam + 1j * sum(pq[a - 1] * Bm[a] for a in range(1, 8))
print("B2: p=(1,2,2,0,0,0,0), m=1: Eigenwerte:", eigmult(Nq, 8), " erwartet 1/2+-sqrt(10) =", round(.5 + 10**.5, 9), round(.5 - 10**.5, 9), "(2 je), -1/2+-3 =", 2.5, -3.5, "(6 je)")
# weitere Richtungen
for pp in ([0, 0, 0, 3, 4, 0, 0], [1, 1, 1, 1, 1, 1, 1], [0.3, -1, 0, 2, 0, 0.5, 0]):
    pp = np.array(pp, float); Np = Lam + 1j * sum(pp[a - 1] * Bm[a] for a in range(1, 8)); nn = np.linalg.norm(pp)
    print("B2: p=%s |p|=%.6f Eigenwerte:" % (pp.tolist(), nn), eigmult(Np, 8), "erw. 1/2+-sqrt(1+p^2)=%.6f/%.6f, -1/2+-|p|=%.6f/%.6f" % (.5 + np.sqrt(1 + nn**2), .5 - np.sqrt(1 + nn**2), -.5 + nn, -.5 - nn))
# Null-Punkt
# p = i: i*p*B = i*i*B = -B
N0 = sp.Matrix(Lam_s + sp.I * sp.I * Bs)
T0 = sp.Matrix(Lam_s - sp.eye(16) / 2 + sp.I * sp.I * Bs)
print("B4: Null-Punkt m=1, p=i: Eigenwerte N (sympy):", N0.eigenvals())
QT = Qs * T0 * Qs
print("B4: Q1 T^2 Q1 == 0:", Qs * T0 * T0 * Qs == sp.zeros(16), "; Q1 T Q1 != 0:", QT != sp.zeros(16), "; Rang Q1 T Q1:", QT.rank())
print("B4: T^2 auf ganzem Raum Rang:", (T0 * T0).rank(), "; T^2 Q1 = 0:", T0 * T0 * Qs == sp.zeros(16))
for k in (1, 2):
    M = (N0 - sp.eye(16) / 2) ** k
    print("B4: Rang (N-1/2)^%d auf Block Q1: %d (Q1-Block hat dim 4);  auf ganzem Raum: %d" % (k, (M * Qs).rank(), M.rank()))
print("B4: Jordan am Eigenwert 1/2: dim ker(N-1/2) =", 16 - (N0 - sp.eye(16) / 2).rank(), ", dim ker (N-1/2)^2 =", 16 - ((N0 - sp.eye(16) / 2) ** 2).rank(),
      ", alg. Vielfachheit =", N0.eigenvals().get(sp.Rational(1, 2)))
print("B4: C1: (N+1/2)^2 = -1 auf C1:", sp.simplify(((N0 + sp.eye(16) / 2) * Cs) ** 2 + Cs) == sp.zeros(16))
print("B4: Eigenwerte N (m=1,p=i) numerisch gerundet:", eigmult(np.array(N0.evalf().tolist(), dtype=complex), 6))

print("\n== C ==")
eta = lambda s: 0.5 * np.log(abs((0.5 + s) / (0.5 - s)))
print("C0: eta(1) =", eta(1.0), " ln3/2 =", 0.5 * np.log(3), "; eta(s->0): eta(1e-9) =", eta(1e-9), " eta(0) =", eta(0.0))
ss = np.linspace(0, 5, 2000001); f = eta(ss + 1e-18) - 0.5 * np.log(3)
roots = []
for i in range(len(ss) - 1):
    if f[i] == 0 or f[i] * f[i + 1] < 0:
        lo, hi = ss[i], ss[i + 1]
        for _ in range(80):
            mid = (lo + hi) / 2
            if (eta(lo) - .5 * np.log(3)) * (eta(mid) - .5 * np.log(3)) <= 0: hi = mid
            else: lo = mid
        roots.append((lo + hi) / 2)
roots = [r for k, r in enumerate(roots) if k == 0 or abs(r - roots[k - 1]) > 1e-6]
print("C0: numerische Nullstellen s >= 0 (Gitter 2e6 Punkte, s in [0,5]):", [round(r, 10) for r in roots])
s_ = sp.symbols('s', positive=True)
sol = sp.solve(sp.Eq((sp.Rational(1, 2) + s_) / sp.Abs(sp.Rational(1, 2) - s_), 3), s_)
print("C0: analytisch (sympy) (1/2+s)/|1/2-s| = 3:", sol, " ; Fall (1/2+s)/(1/2-s)=1/3 hat keine Loesung s>=0 (s=-1)")
for r in (0.25, 1.0):
    print("C0: s=%.2f: T^2/m^2 = s^2 = %.6f ; p^2/m^2 = s^2-1 = %.6f" % (r, r**2, r**2 - 1))
print("C1: Scan p^2 in [-1.5,3], m=1, Block Q_1: T^2 = (1+p^2) auf Q1 (Kontrolle numerisch via komplexem p)")
B1 = Bm[1]
print("   p^2     T^2(Q1)   Art        s=sqrt|T^2|  eta (reell?)")
nonT_eta = []
for p2 in np.arange(-1.5, 3.0001, 0.25):
    pc = np.sqrt(complex(p2))
    T = Lam + 1j * pc * B1 - .5 * np.eye(16)
    t2 = (Q[1] @ T @ T @ Q[1])
    # Eigenwert von T^2 auf Q1 (skalar)
    t2v = np.trace(t2) / 4; assert nrm(t2 - t2v * Q[1]) < 1e-10
    t2v = t2v.real
    art = "Schub" if t2v > 1e-12 else ("null" if abs(t2v) <= 1e-12 else "Drehung")
    if art == "Schub":
        s = np.sqrt(t2v); e = eta(s) if abs(s - .5) > 1e-12 else float('inf'); es = "%.6f" % e
        if abs(e - .5 * np.log(3)) < 1e-9: nonT_eta.append((p2, art))
    elif art == "null": s = 0.0; e = eta(0.0); es = "%.6f (Jordan, nilpotent)" % e
    else: s = np.sqrt(-t2v); es = "komplex (Drehung, kein reelles eta)"
    print("  %6.2f  %8.4f  %-8s  %10.6f   %s" % (p2, t2v, art, s, es))
print("C1: eta = 1/2 ln 3 im Scan auch bei s=1/4 (p^2=-15/16): T^2=1/16 > 0 Schub; Scan-Stellen mit eta=1/2 ln3 und Art:", nonT_eta)
# feines Scan-Kriterium
ps = np.linspace(-1.5, 3, 4500001); t2 = 1 + ps; mask = t2 > 0
sv = np.sqrt(t2[mask]); ev = 0.5 * np.log(np.abs((.5 + sv) / (.5 - sv)))
hit = ps[mask][np.abs(ev - .5 * np.log(3)) < 2e-6]
print("C1: fein: p^2-Werte mit eta=1/2ln3 (nur T^2>0 vorhanden):", sorted(set(np.round(hit, 3).tolist())), "| alle haben T^2>0:", bool(((1 + hit) > 0).all()))
print("C1: einziger Null-Punkt T^2=0 bei p^2 = -1: eta =", eta(0.0), "; Drehung fuer p^2<-1: kein reelles eta")

print("\n== D ==")
print("D1: ||PK L_a PK||:", [float(nrm(PK @ L[a] @ PK)) for a in range(1, 8)], " ||PK B_a PK||:", [float(nrm(PK @ Bm[a] @ PK)) for a in range(1, 8)])
print("D2: Singulaerwerte PD L_1 PD:", np.round(np.linalg.svd(PD @ L[1] @ PD, compute_uv=False), 10).tolist())
print("D2': Singulaerwerte PD B_1 PD:", np.round(np.linalg.svd(PD @ Bm[1] @ PD, compute_uv=False), 10).tolist())
print("D3: Rang PK L_a PD, PD L_a PK (a=1..7):", [(int(np.linalg.matrix_rank(PK @ L[a] @ PD)), int(np.linalg.matrix_rank(PD @ L[a] @ PK))) for a in range(1, 8)])
print("D3: Rang PD L_a PD (a=1..7):", [int(np.linalg.matrix_rank(PD @ L[a] @ PD)) for a in range(1, 8)])
print("D4: Rest C_1: C L_1 C = L_1 C?:", bool((C[1] @ L[1] @ C[1] == L[1] @ C[1]).all()), "; (C B C)^2 = -C:", bool(((C[1] @ Bm[1] @ C[1]) @ (C[1] @ Bm[1] @ C[1]) == -C[1]).all()),
      "; Singulaerwerte C B_1 C:", sorted(set(np.round(np.linalg.svd(C[1] @ Bm[1] @ C[1], compute_uv=False), 10).tolist())))
Dl = [PD @ B @ PD for B in Bm.values()]
print("D4: {PD B_a PD, PD B_b PD} = -2 delta PD (a,b=1..7):", all((ac(Dl[a - 1], Dl[b - 1]) == -2 * (a == b) * PD).all() for a in range(1, 8) for b in range(1, 8)))

print("\n== E ==")
lo_, hi_ = 0.549074, 0.549784
eta0 = 0.0
frob = float(np.linalg.norm(np.array(QT.tolist(), dtype=complex)))
reads = [("eta0 (D1)", eta0), ("tanh eta0 (D2)", np.tanh(eta0)), ("Spuranteil 1/2 (D3)", 0.5),
         ("Frobenius(Q1 T Q1)/2 (D3), Frob=%.9f" % frob, frob / 2), ("|p|/m (D4)", 1.0)]
for n, v in reads: print("E: %-42s = %.9f  im Korridor [%g;%g]: %s" % (n, v, lo_, hi_, lo_ <= v <= hi_))
print("E: Kontrolle: eta(1)=1/2 ln3 = %.9f im Korridor: %s ; tanh = %.9f ; e^-eta = %.9f ; (artanh 1/2 = %.9f)" % (.5 * np.log(3), lo_ <= .5 * np.log(3) <= hi_, np.tanh(.5 * np.log(3)), 3**-.5, np.arctanh(.5)))
