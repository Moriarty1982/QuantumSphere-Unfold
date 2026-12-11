"""Erkundung k842 (11.12.2026): Beine des Kompensators verbiegen, bis Wort-Kreis und Feld-Kreis sich decken.
Aufruf: python3 k842_biegen.py > k842_out.txt"""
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
C16 = np.diag([1.0] * 8 + [-1.0] * 8); JB = L8 @ C16; G = -0.5 * L8 - R8; K = 0.5 * (L8 + R8)
KI = [0, 8]; DI = [i for i in range(N) if i not in KI]
print("== 0. Der Bieger K = (L8 + R8)/2 ==")
print("  K auf den 14 Richtungen: max |K| =", np.abs(K[np.ix_(DI, DI)]).max(), "; Kopplung Kern-Richtungen:", np.abs(K[np.ix_(KI, DI)]).max())
print("  K im Kern (e0, e8):", K[np.ix_(KI, KI)].tolist(), "; [K, G] = 0:", np.abs(K @ G - G @ K).max(), "; [K, L8] = 0:", np.abs(K @ L8 - L8 @ K).max())
print("  G + K/1 ... Vergleich: L8 auf Richtungen = 2G:", np.abs((L8 - 2 * G)[np.ix_(DI, DI)]).max(), "; -L8/2 im Kern:", (-0.5 * L8)[np.ix_(KI, KI)].tolist(), "; G im Kern:", G[np.ix_(KI, KI)].tolist())
def leg(t, s): U = expm(np.radians(t) * G + np.radians(s) * K); return U @ JB @ U.T
def ray(Jm): B = Jm[np.ix_(KI, KI)]; ev, V = np.linalg.eigh(B); v = V[:, 1]; return np.degrees(np.arctan2(v[1], v[0])) % 180
def dfix(p, g): return float(np.sum((g @ p - p) ** 2))
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
def fields(d, trip): return [u(2 * np.pi * k / 3 - d, trip[k]) for k in range(3)]
TN = [E[1], E[2], E[4]]
def words(F, degs):
    W = []
    for n in degs:
        for idx in itertools.product(range(3), repeat=n):
            w = F[idx[0]]
            for i in idx[1:]: w = mul(w, F[i])
            v = F[idx[-1]]
            for i in reversed(idx[:-1]): v = mul(F[i], v)
            for x in (w, v):
                if x[0] ** 2 + x[8] ** 2 > 1e-10: W.append(x / np.linalg.norm(x))
    return W
print("  fester Kernstrahl von leg(t, s): t=0,s=0: %.3f ; t=0,s=10: %.3f ; t=10,s=0: %.3f  (Biegung s dreht den Strahl um s, t um -3t/2)" % (ray(leg(0, 0)), ray(leg(0, 10)), ray(leg(10, 0))))
phi = 0.0395773
for lab, d in (("Baum delta = pi/12", np.pi / 12), ("gemessen delta = pi/12 - phi", np.pi / 12 - phi)):
    F = fields(d, TN); W = words(F, (2, 4, 6)); dd = np.degrees(d)
    print("\n==== %s  (delta = %.4f Grad, 3 delta = %.4f Grad) ====" % (lab, dd, 3 * dd))
    fine = np.arange(0, 360, 0.001)
    tk = []
    for k, f in enumerate(F):
        # einseitiger Feld-Abschluss: analytisch erwartet t_k = 2 delta + 30 + 120k ... numerisch suchen
        from scipy.optimize import minimize_scalar
        best = min((minimize_scalar(lambda t: dfix(f, leg(t, 0)), bounds=(a, a + 30), method="bounded", options={"xatol": 1e-10}) for a in range(0, 360, 30)), key=lambda r: r.fun)
        tk.append(best.x % 360); r0 = ray(leg(best.x, 0))
        print("  Feld %d: schliesst einseitig bei t = %.4f Grad (Defekt %.1e); Biegung aendert den Feld-Defekt nicht: %.1e ; Kernstrahl dort %.4f Grad" % (k, best.x % 360, best.fun, dfix(f, leg(best.x, 37.0)), r0))
    r0 = ray(leg(tk[0], 0))
    print("  Kernstrahl der drei ungebogenen Feld-Beine:", [round(ray(leg(t, 0)), 4) for t in tk], " -> 180 - 3 delta = %.4f" % (180 - 3 * dd))
    print("  noetige Biegung je Bein (Marke - Kernstrahl, kleinster Betrag mod 180):")
    for perm in itertools.permutations((0, 60, 120)):
        s = [((m - ray(leg(t, 0)) + 90) % 180) - 90 for m, t in zip(perm, tk)]
        Js = [leg(t, si) for t, si in zip(tk, s)]
        cW = sum(1 for w in W if min(dfix(w, g) for g in Js) < 1e-9); cF = sum(1 for k, f in enumerate(F) if dfix(f, Js[k]) < 1e-9)
        print("    Marken %s: Biegungen %s Grad | Kernwoerter %d/%d, Felder %d/3 | Summe |s| = %.3f" % (perm, [round(x, 4) for x in s], cW, len(W), cF, sum(abs(x) for x in s)))
    # gleiche Biegung fuer alle? eine gemeinsame Biegung s0 plus Kopien-Schritt mit anderem Erzeuger
    print("  Test: Beine als Kopien mit Erzeuger -L8/2 statt G (Kern geht je Schritt um 60 statt 180 Grad mit), plus gemeinsame Biegung c:")
    for c in (3 * dd, 3 * dd - 60, 3 * dd - 120):
        Js = []
        for k in range(3):
            U = expm(np.radians(tk[0]) * G + np.radians(c) * K) ; V = expm(np.radians(240 * k) * (-0.5 * L8)); Js.append(V @ U @ JB @ U.T @ V.T)
        for sg in (1, -1):
            Js2 = [expm(np.radians(sg * 240 * k) * (-0.5 * L8)) @ expm(np.radians(tk[0]) * G + np.radians(c) * K) @ JB @ expm(np.radians(tk[0]) * G + np.radians(c) * K).T @ expm(np.radians(sg * 240 * k) * (-0.5 * L8)).T for k in range(3)]
            cW = sum(1 for w in W if min(dfix(w, g) for g in Js2) < 1e-9); cF = sum(1 for k, f in enumerate(F) if min(dfix(f, g) for g in Js2) < 1e-9)
            print("    c = %.4f, Schritt %+d*240 Grad: Kernstrahlen %s | Kernwoerter %d/%d, Felder %d/3" % (c, sg, [round(ray(g), 3) for g in Js2], cW, len(W), cF))
