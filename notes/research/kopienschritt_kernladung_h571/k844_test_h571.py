"""H571 (k844, 11.12.2026): Kopienschritt mit L8 allein, Kernladung c. Aufruf: python3 k844_test_h571.py > k844_out.txt"""
import itertools, numpy as np
from fractions import Fraction
from scipy.linalg import expm
from scipy.optimize import minimize_scalar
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
C16 = np.diag([1.0] * 8 + [-1.0] * 8); JB = L8 @ C16; X = R8 @ C16; JL = np.linalg.inv(L8) @ R8; G = -0.5 * L8 - R8; K = 0.5 * (L8 + R8)
KI = [0, 8]; DI = [i for i in range(N) if i not in KI]; rad = np.radians
def T(a, b): return expm(rad(a) * L8 + rad(b) * R8)
def leg(t, s): U = expm(rad(t) * G + rad(s) * K); return U @ JB @ U.T
def ray(Jm):
    B = Jm[np.ix_(KI, KI)]; ev, V = np.linalg.eigh((B + B.T) / 2); v = V[:, 1]; return np.degrees(np.arctan2(v[1], v[0])) % 180
def dfix(p, g): return float(np.sum((g @ p - p) ** 2))
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
def fields(d, trip): return [u(2 * np.pi * k / 3 - d, trip[k]) for k in range(3)]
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
def kray(w): return np.degrees(np.arctan2(w[8], w[0])) % 180
def tfield(f):
    best = min((minimize_scalar(lambda t: dfix(f, leg(t, 0)), bounds=(a, a + 30), method="bounded", options={"xatol": 1e-11}) for a in range(0, 360, 30)), key=lambda r: r.fun)
    return best.x % 360
def count(Js, W, F):
    return sum(1 for w in W if min(dfix(w, g) for g in Js) < 1e-9), sum(1 for f in F if min(dfix(f, g) for g in Js) < 1e-9)
phi = 0.0395773; TN = [E[1], E[2], E[4]]; TG = [E[1], E[2], mul(E[1], E[2])]
print("== Teil A: Familie T(a,b) = exp(a L8 + b R8) ==")
print("  [T, G] = 0:", max(np.abs(T(a, b) @ G - G @ T(a, b)).max() for a, b in ((17, 5), (-40, 73))))
Tm = T(20, 7); th = 0.3; f = u(th, E[1]); g2 = Tm @ f
print("  Richtungen: u(th, e1) -> Phase %+.4f Grad (a - b = 13 erwartet bis aufs Vorzeichen); Kern: e0 -> Winkel %+.4f Grad (a + b = 27)" % (np.degrees(np.arctan2(g2[9], g2[1])) - np.degrees(th), np.degrees(np.arctan2((Tm @ E[0])[8], (Tm @ E[0])[0]))))
print("  Kernladung c = (a+b)/(a-b):  G = -L8/2 - R8: a=-1/2, b=-1 -> c = %s ;  psi-artig (a = -b): c = 0 ;  L8 allein: c = 1 ;  R8 allein: c = -1" % Fraction(-3, 2) / Fraction(1, 2) if False else "  Kernladung c = (a+b)/(a-b):  G (a=-1/2, b=-1): c = -3 ; psi-artig (a = -b): c = 0 ; L8 allein: c = +1 ; R8 allein: c = -1")
for lab, d in (("Baum", np.pi / 12), ("gemessen", np.pi / 12 - phi)):
    F = fields(d, TN); W = words(F, (2, 4, 6)); dd = np.degrees(d); t0 = tfield(F[0])
    print("  -- %s: delta = %.4f Grad, t_0 = %.4f, %d Kernwoerter (N) --" % (lab, dd, t0, len(W)))
    J0 = leg(t0, 3 * dd)
    for c in (-3, -2, -1, 0, 1, 2, 3, 4, 5, 6, Fraction(1, 2), Fraction(3, 2)):
        dm = -120.0; a = (float(c) + 1) * dm / 2; b = (float(c) - 1) * dm / 2
        Js = [np.linalg.matrix_power(T(a, b), k) @ J0 @ np.linalg.matrix_power(T(a, b), k).T for k in range(3)]
        cW, cF = count(Js, W, F); c120 = (float(c) * 120) % 180
        rule = abs(c120 - 60) < 1e-9 or abs(c120 - 120) < 1e-9
        print("    c = %4s: Kernstrahlen %s | Woerter %d/%d, Felder %d/3 | Regel c*120 = +-60 mod 180: %s | Regel stimmt: %s" % (c, [round(ray(g), 3) for g in Js], cW, len(W), cF, rule, rule == (cW == len(W) and cF == 3)))
print("\n== Teil B: Bestands-Operatoren, Produkte bis Laenge 3 ==")
PSI = -expm(rad(120) * G)
def aut_defect(P): return float(np.abs(np.einsum('kc,ijc->ijk', P, TT) - np.einsum('ai,bj,abk->ijk', P, P, TT)).max())
gfound = None
perm = {1: 2, 2: 4, 4: 1, 3: 6, 6: 5, 5: 3, 7: 7}
for sg in itertools.product((1, -1), repeat=7):
    P8 = np.zeros((8, 8)); P8[0, 0] = 1
    for i in range(1, 8): P8[perm[i], i] = sg[i - 1]
    P = np.zeros((16, 16)); P[:8, :8] = P8; P[8:, 8:] = P8
    if aut_defect(P) < 1e-12 and sg[0] == 1 and sg[1] == 1 and sg[3] == 1: gfound = P; break
print("  psi = -exp(120 G): Automorphismus-Defekt %.1e, Kern fest: %s" % (aut_defect(PSI), np.allclose(PSI[np.ix_(KI, KI)], np.eye(2))))
print("  g (e1->e2->e4->e1 als Automorphismus) gefunden:", gfound is not None)
ops = {"psi": PSI, "U120": expm(rad(120) * G), "C": C16, "JB": JB, "X": X, "JL": JL, "L8": L8, "R8": R8}
if gfound is not None: ops["g"] = gfound; ops["tau"] = PSI @ gfound
F = fields(np.pi / 12 - phi, TN)
def cyc(M):
    for sh in (1, 2):
        if all(min(np.abs(M @ F[k] - F[(k + sh) % 3]).max(), np.abs(M @ F[k] + F[(k + sh) % 3]).max()) < 1e-9 for k in range(3)): return sh
    return 0
def kact(M):
    B = M[np.ix_(KI, KI)]
    if np.abs(M[np.ix_(KI, DI)]).max() > 1e-9 or not np.allclose(B @ B.T, np.eye(2)): return None
    return ("Dreh", round(np.degrees(np.arctan2(B[1, 0], B[0, 0])) % 360, 3)) if np.linalg.det(B) > 0 else ("Spiegel", round((np.degrees(np.arctan2(B[1, 0], B[0, 0])) / 2) % 180, 3))
names = list(ops); tot = 0; ncyc = 0; hit = 0; kset = set()
for n in (1, 2, 3):
    for combo in itertools.product(names, repeat=n):
        M = np.eye(16)
        for nm in combo: M = M @ ops[nm]
        tot += 1; ka = kact(M); kset.add(ka); sh = cyc(M)
        if sh:
            ncyc += 1
            if ka and ka[0] == "Dreh" and (abs(ka[1] % 180 - 60) < 1e-6 or abs(ka[1] % 180 - 120) < 1e-6): hit += 1
print("  %d Operatoren, %d Produkte bis Laenge 3; davon vertauschen %d die drei Felder (N) zyklisch (bis aufs Vorzeichen); davon mit Kern-Drehung +-60 mod 180: %d" % (len(names), tot, ncyc, hit))
print("  vorkommende Kern-Wirkungen:", sorted(kset, key=str))
print("  Kontrolle: T(-120, 0) (L8 allein): zyklisch %d, Kern %s ; T(0, 120) (R8 allein): zyklisch %d, Kern %s" % (cyc(T(-120, 0)), kact(T(-120, 0)), cyc(T(0, 120)), kact(T(0, 120))))
print("  Automorphismus-Defekt von T(-120, 0): %.3f ; von T(0, 120): %.3f" % (aut_defect(T(-120, 0)), aut_defect(T(0, 120))))
print("\n== Teil C (blind): Lage (G), Felder (e1, e2, e1e2) ==")
for lab, d in (("Baum", np.pi / 12), ("gemessen", np.pi / 12 - phi)):
    F = fields(d, TG); dd = np.degrees(d); W = words(F, (2, 3, 4, 5, 6)); tk = [tfield(f) for f in F]
    rays = sorted(set(round(kray(w), 3) % 180 for w in W)); cnt = {r: sum(1 for w in W if abs((kray(w) - r + 90) % 180 - 90) < 1e-3) for r in rays}
    print("  -- %s: delta = %.4f, 3 delta = %.4f, %d Kernwoerter (G); Strahlen und Anzahl: %s" % (lab, dd, 3 * dd, len(W), cnt))
    print("     Feld-Beine t_k = %s ; Kernstrahlen ungebogen %s" % ([round(t, 4) for t in tk], [round(ray(leg(t, 0)), 4) for t in tk]))
    J0 = [leg(t, 0) for t in tk]; cW, cF = count(J0, W, F); print("     ohne Biegung: Woerter %d/%d, Felder %d/3" % (cW, len(W), cF))
    allowed = {"0": 0.0, "+3d": 3 * dd, "-3d": -3 * dd, "+6d": 6 * dd, "-6d": -6 * dd}
    best = []
    for combo in itertools.product(allowed, repeat=3):
        Js = [leg(t, allowed[s]) for t, s in zip(tk, combo)]; cW, cF = count(Js, W, F); best.append((cW, cF, combo))
    best.sort(reverse=True); print("     beste Biegungen aus {0, +-3 delta, +-6 delta}: %s" % best[:3])
    need = [((m - ray(leg(tk[0], 0)) + 90) % 180) - 90 for m in rays]
    print("     noetige Biegungen (Marke - ungebogener Strahl): %s  ; in Einheiten von 3 delta: %s" % ([round(x, 4) for x in need], [round(x / (3 * dd), 4) for x in need]))
    # zum Vergleich: Kopienschritt L8 allein in (G)
    Js = [np.linalg.matrix_power(T(-120, 0), k) @ leg(tk[0], 3 * dd) @ np.linalg.matrix_power(T(-120, 0), k).T for k in range(3)]; print("     Vergleich L8-allein-Beine (wie Lage N): Woerter %d/%d, Felder %d/3" % (count(Js, W, F)[0], len(W), count(Js, W, F)[1]))
