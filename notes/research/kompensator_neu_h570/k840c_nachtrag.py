"""H570 Nachtrag k840c (Erkundung, Idee des Autors 11.12.2026): zwei Kreise gegeneinander verschieben.
Kreis 1: Kernwinkel der Kernwoerter der Lage (N). Kreis 2: Abschlussstrahlen des mit dem Fluss mitgefuehrten Kompensators J_B,t.
Aufruf: python3 k840c_nachtrag.py > k840c_out.txt   (liest Definitionen aus k840_test_h570.py nicht ein; eigene kurze Konstruktion)"""
import itertools, numpy as np
from scipy.linalg import expm
N = 16
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mr(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mr(a, c) - mr(conj(d), b), mr(d, a) + mr(b, conj(c))])
E = np.eye(N); TT = np.array([[mr(E[i], E[j]) for j in range(N)] for i in range(N)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
L8 = np.array([mul(E[8], E[k]) for k in range(N)]).T; R8 = np.array([mul(E[k], E[8]) for k in range(N)]).T
C16 = np.diag([1.0] * 8 + [-1.0] * 8); JB = L8 @ C16; G = -0.5 * L8 - R8
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
def fields(d, trip): return [u(2 * np.pi * k / 3 - d, trip[k]) for k in range(3)]
def dfc(p, g): return float((p @ p) ** 2 - (p @ g @ p) ** 2)
TN = [E[1], E[2], E[4]]
def leftn(F, idx):
    w = F[idx[0]]
    for i in idx[1:]: w = mul(w, F[i])
    return w
def rightn(F, idx):
    w = F[idx[-1]]
    for i in reversed(idx[:-1]): w = mul(F[i], w)
    return w
for lab, d in (("Baum pi/12", np.pi / 12), ("gemessen pi/12 - phi", np.pi / 12 - 0.0395773)):
    F = fields(d, TN); W = []
    for n in (2, 4, 6):
        for idx in itertools.product(range(3), repeat=n):
            for f in (leftn, rightn):
                w = f(F, idx)
                if w[0] ** 2 + w[8] ** 2 > 1e-10: W.append((n, w / np.linalg.norm(w)))
    print("%s, Lage (N): %d Kernwoerter (Grad 2, 4, 6; links- und rechtsgenormt)" % (lab, len(W)))
    print("   t0 in Grad | geschlossene Kernwoerter (Defekt < 1e-9) | Summe der Feld-Defekte gemeinsam | kopienweise (t_k = t0 - 4 pi k/3)")
    for t0d in (0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 110, 120, 130, 150, 170):
        t0 = np.radians(t0d); U = expm(t0 * G); Jt = U @ JB @ U.T
        cl = sum(1 for n, w in W if dfc(w, Jt) < 1e-9)
        cop = sum(dfc(F[k], (lambda V: V @ JB @ V.T)(expm((t0 - 4 * np.pi * k / 3) * G))) for k in range(3))
        print("   %5d | %4d von %d | %.4f | %.4f" % (t0d, cl, len(W), sum(dfc(f, Jt) for f in F), cop))
