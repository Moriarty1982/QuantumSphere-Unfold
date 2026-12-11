"""Erkundung k841 (11.12.2026, Idee des Autors): zwei Kreise, zusaetzliches Bein am Kompensator.
Aufruf: python3 k841_beine.py > k841_out.txt"""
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
def J(tdeg): U = expm(np.radians(tdeg) * G); return U @ JB @ U.T
def dcom(p, g): return float((p @ p) ** 2 - (p @ g @ p) ** 2)       # Abschluss [g, P_psi] = 0 (zwei Strahlen)
def dfix(p, g): return float(np.sum((g @ p - p) ** 2))               # einseitig g psi = psi (ein Strahl)
TOL = 1e-9
TN = [E[1], E[2], E[4]]; TG = [E[1], E[2], mul(E[1], E[2])]
def words(F, degs):
    W = []
    for n in degs:
        for idx in itertools.product(range(3), repeat=n):
            w = F[idx[0]]
            for i in idx[1:]: w = mul(w, F[i])
            v = F[idx[-1]]
            for i in reversed(idx[:-1]): v = mul(F[i], v)
            for x in (w, v):
                if x[0] ** 2 + x[8] ** 2 > 1e-10: W.append((n, x / np.linalg.norm(x)))
    return W
def kang(w): return np.degrees(np.arctan2(w[8], w[0])) % 180
print("== 0. Kernblock von J_B,t (Zeilen/Spalten e0, e8) und fester Strahl ==")
for t in (0, 10, 20, 30, 40, 120):
    B = J(t)[np.ix_([0, 8], [0, 8])]; ev, V = np.linalg.eigh(B); v = V[:, 1]
    print("  t=%4d  Block=[[%.4f %.4f],[%.4f %.4f]]  fester Strahl bei %.2f Grad" % (t, B[0, 0], B[0, 1], B[1, 0], B[1, 1], np.degrees(np.arctan2(v[1], v[0])) % 180))
print("  max |J(t+120) - J(t)| im Kernblock:", max(np.abs(J(t + 120) - J(t))[np.ix_([0, 8], [0, 8])].max() for t in (0, 7, 33)))
print("  max |J(t+120) - J(t)| auf ganz S :", max(np.abs(J(t + 120) - J(t)).max() for t in (0, 7, 33)))
BAU = {"A (1 Spiegelung, beidseitig, 2 Strahlen)": ([0], dcom), "B (3 Stellungen 20 Grad, beidseitig, 6 Strahlen)": ([0, 20, 40], dcom),
       "C (3 Spiegelungen 40 Grad, einseitig, 3 Strahlen)": ([0, 40, 80], dfix), "D (1 Spiegelung, einseitig, 1 Strahl)": ([0], dfix)}
GRID = np.arange(0, 120, 0.5)
for lab, d in (("Baum delta = pi/12", np.pi / 12), ("gemessen delta = pi/12 - phi", np.pi / 12 - 0.0395773)):
    FN = fields(d, TN); FG = fields(d, TG); WN = words(FN, (2, 4, 6)); WG = words(FG, (2, 3, 4, 5, 6))
    print("\n==== %s ====" % lab)
    for nm, W in (("(N)", WN), ("(G)", WG)):
        off = max(np.sqrt(1 - w[0] ** 2 - w[8] ** 2) if w[0] ** 2 + w[8] ** 2 < 1 else 0 for n, w in W)
        h = {}
        for n, w in W: h[round(kang(w), 3) % 180] = h.get(round(kang(w), 3) % 180, 0) + 1
        print("Lage %s: %d Kernwoerter, groesster Anteil ausserhalb des Kerns %.2e, Kernwinkel (Grad: Anzahl): %s" % (nm, len(W), off, dict(sorted(h.items()))))
    for bl, (offs, dfn) in BAU.items():
        best = []
        for t0 in GRID:
            Js = [J(t0 + o) for o in offs]
            cN = sum(1 for n, w in WN if min(dfn(w, g) for g in Js) < TOL); cG = sum(1 for n, w in WG if min(dfn(w, g) for g in Js) < TOL)
            fgem = sum(1 for f in FN if min(dfn(f, g) for g in Js) < TOL)
            fkop = sum(1 for k, f in enumerate(FN) if min(dfn(f, J(t0 + o - 240 * k)) for o in offs) < TOL)
            fmin = min(min(dfn(f, g) for g in Js) for f in FN)
            if cN or cG or fgem or fkop: best.append((t0, cN, cG, fgem, fkop, fmin))
        print("Bauart %s:" % bl)
        if not best: print("   keine Stellung im Raster schliesst etwas")
        for b in best: print("   t0=%6.1f  (N) %3d/%d  (G) %3d/%d  Felder gemeinsam %d/3  kopienweise %d/3  kleinster Feld-Defekt %.4f" % (b[0], b[1], len(WN), b[2], len(WG), b[3], b[4], b[5]))
    # Feld-Abschluss genauer: t, bei dem Feld k schliesst (beidseitig / einseitig), Raster 0.01
    fine = np.arange(0, 360, 0.05)
    for k, f in enumerate(FN):
        dc = [dcom(f, J(t)) for t in fine]; df = [dfix(f, J(t)) for t in fine]
        zc = [round(t, 2) for t, x in zip(fine, dc) if x < 1e-6]; zf = [round(t, 2) for t, x in zip(fine, df) if x < 1e-6]
        print("   Feld %d (N): beidseitig geschlossen bei t ~ %s ; einseitig bei t ~ %s ; min einseitig %.4f" % (k, zc[:8], zf[:8], min(df)))
