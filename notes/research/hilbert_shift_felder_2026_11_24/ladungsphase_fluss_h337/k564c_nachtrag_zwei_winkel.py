"""k564c: Nachtrag zu k564 (Test H337), NACH der Hauptrechnung (nachtraeglich, zaehlt nicht fuer das Urteil).
Produkt eines tauschfesten Felds a mit b = exp(chi Jc) S(t) a: Fluss und Ladungsdrehung zusammen. Definitionen wie k564.
Aufruf aus diesem Ordner: python k564c_nachtrag_zwei_winkel.py > k564c_out.txt
"""
import contextlib
import importlib.util
import io
import os
from collections import Counter, defaultdict

import numpy as np
from scipy.linalg import expm

N = 16
TOL = 1e-10
HERE = os.path.dirname(os.path.abspath(__file__))


def conj(x):
    y = -x.copy(); y[0] = x[0]; return y


def mul(x, y):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])


E = np.eye(N); I16 = np.eye(N)
LB = [np.array([mul(E[i], E[k]) for k in range(N)]).T for i in range(N)]
RB = [np.array([mul(E[k], E[i]) for k in range(N)]).T for i in range(N)]
L8, R8 = LB[8], RB[8]
G = -0.5 * L8 - R8
Jop = np.linalg.inv(L8) @ R8
C = np.diag([1.0] * 8 + [-1.0] * 8)
PSI = np.eye(N)
c3, s3 = np.cos(2 * np.pi / 3), np.sin(2 * np.pi / 3)
for i in range(1, 8):
    PSI[i, i] = c3; PSI[i, 8 + i] = -s3; PSI[8 + i, i] = s3; PSI[8 + i, 8 + i] = c3
J3 = np.zeros((N, N)); J3[8, 0] = 1; J3[0, 8] = 1
P_dir = np.diag([0.0] + [1.0] * 7 + [0.0] + [1.0] * 7)
J3 = J3 + P_dir @ L8 @ C @ P_dir

HN = [0, 7, 8, 15]
COL = [i for i in range(N) if i not in HN]
V = {"V1": [1, 6, 9, 14], "V2": [2, 5, 10, 13], "V3": [3, 4, 11, 12]}
WAHL = [(1, 1), (3, 0), (3, 1), (3, 2), (5, 2)]      # (m, k): theta0 = m pi/3, X = psi^k S(theta0) C  (H322)
KD, SKD, KU, SKU = 0.7478, 0.0011, 0.8876, 0.0008


def S(t):
    return expm(t * G)


def X(m, k):
    return np.linalg.matrix_power(PSI, k) @ S(m * np.pi / 3) @ C


def nrm(M):
    return float(np.linalg.norm(M))


def proj(idx):
    P = np.zeros((N, N)); P[idx, idx] = 1; return P


def achse(M2):
    """2x2 orthogonal: Spiegelung -> Winkel der Achse mit Eigenwert +1 (Grad mod 180); Drehung -> ('Drehung', Winkel)"""
    d = np.linalg.det(M2)
    if abs(d + 1) < 1e-9:
        w, v = np.linalg.eig(M2)
        k = int(np.argmin(abs(w - 1)))
        return ("Spiegel", float(np.degrees(np.arctan2(v[1, k].real, v[0, k].real)) % 180))
    if abs(d - 1) < 1e-9:
        return ("Drehung", float(np.degrees(np.arctan2(M2[1, 0], M2[0, 0]))))
    return ("?", d)


def Kvon(kap_deg):
    c2 = np.cos(np.radians(kap_deg)) ** 2
    return np.inf if c2 < 1e-15 else 1 / 3 + 1 / (6 * c2)



rng = np.random.default_rng(564)
spec = importlib.util.spec_from_file_location("fs", os.path.join(HERE, "..", "..", "op3_family_su2_right_action_2026_11_14.py"))
fs = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(fs)
    _, _, _, _, _, _, Qs = fs.setup()
TAUSCH = [(f"X(m={m},k={k})", X(m, k)) for m, k in WAHL]



L8, R8 = LB[8], RB[8]
T8 = -L8 @ R8
A8 = 0.5 * I16 + T8


def festraum(Xm, idx, sign=+1):
    Xv = Xm[np.ix_(idx, idx)]
    w, vec = np.linalg.eigh((Xv + Xv.T) / 2)
    out = []
    for c in vec[:, (w * sign) > 0.5].T:
        v = np.zeros(N); v[idx] = c; out.append(v)
    return out


def Jc_full(idx):
    Jr = (6 * (Qs[np.ix_(idx, idx)] - 0.5 * np.eye(4)) / 1j).real
    Jf = np.zeros((N, N)); Jf[np.ix_(idx, idx)] = Jr
    return Jf


def Kq(a, b):
    x = mul(a, b)
    d2 = float(x[[7, 15]] @ x[[7, 15]])
    return np.inf if abs(x[0]) < 1e-12 * max(1.0, np.sqrt(x @ x)) else 1 / 3 + d2 / (6 * x[0] ** 2)


def rnd(idx):
    v = np.zeros(N); v[idx] = rng.normal(size=len(idx)); return v



print("=== Nachtrag: a tauschfest, b = exp(chi Jc) S(t) a ===")
dev = 0.0; devK = 0.0; dirs = defaultdict(set); sgn8 = defaultdict(set)
for xl, Xm in TAUSCH:
    for vn, idx in V.items():
        f1, f2 = festraum(Xm, idx); Jf = Jc_full(idx)
        for _ in range(60):
            p, chi, t = rng.uniform(0, 2 * np.pi, 3)
            a = np.cos(p) * f1 + np.sin(p) * f2
            b = expm(chi * Jf) @ (S(t) @ a)
            x = mul(a, b)
            kern = np.array([x[0], x[8]]); d = np.array([x[7], x[15]])
            dev = max(dev, abs(np.linalg.norm(kern) - abs(np.cos(chi))), abs(np.linalg.norm(d) - abs(np.sin(chi))), nrm(x[COL]),
                      abs(x[0] + np.cos(chi) * np.cos(t / 2)), abs(abs(x[8]) - abs(np.cos(chi) * np.sin(t / 2))))
            if abs(np.cos(chi) * np.cos(t / 2)) > 1e-3:
                devK = max(devK, abs(Kq(a, b) - (1 / 3 + np.tan(chi) ** 2 / (6 * np.cos(t / 2) ** 2))) / Kq(a, b))
            if abs(np.cos(chi) * np.sin(t / 2)) > 1e-6:
                sgn8[(xl, vn)].add(int(np.sign(x[8] / (np.cos(chi) * np.sin(t / 2)))))
print(f"|Kernteil| = |cos chi|, |Richtungsteil| = |sin chi|, Re = -cos chi cos(t/2), |e8-Teil| = |cos chi sin(t/2)|, farbig null: groesste Abweichung {dev:.1e}")
print(f"K_q = 1/3 + tan^2(chi) / (6 cos^2(t/2)): groesste relative Abweichung {devK:.1e}")
print(f"Vorzeichen des e8-Teils gegen cos chi sin(t/2) je (Tausch, Bildraum) einheitlich: {all(len(s) == 1 for s in sgn8.values())}; Werte {sorted(set().union(*sgn8.values()))}")
print("Lesart: Der Fluss von G dreht nur den Kern des Produkts (Winkel t/2 in der Ebene (1, e8)); die Ladungsdrehung teilt nur zwischen Kern und Richtung auf (Winkel chi).")
print("Der Punkt der Leptonen (Kern bei 45 Grad, |Kern| = |Richtung|, K = 2/3) ist t/2 = 45 Grad und chi = 45 Grad:")
print(f"  K_q(chi = 45, t/2 = 45) = {1/3 + 1/(6*0.5):.6f}")
print("Bericht (kein Befund): Kurven gleicher K_q in der Ebene (chi, t/2)")
for lab, Kv in (("2/3", 2 / 3), ("K_d = 0.7478", 0.7478), ("K_u = 0.8876", 0.8876)):
    r = 6 * (Kv - 1 / 3)
    print(f"  K = {lab}: tan^2 chi = {r:.4f} cos^2(t/2);  bei t = 0: chi = {np.degrees(np.arctan(np.sqrt(r))):.3f} Grad;  bei t/2 = 45: chi = {np.degrees(np.arctan(np.sqrt(r/2))):.3f} Grad;  bei chi = 45: t/2 = {('%.3f Grad' % np.degrees(np.arccos(np.sqrt(1/r)))) if r >= 1 else 'keine Loesung'}")

print("\n=== Nachtrag 2: Wirkung des Tauschs auf das Produkt (Kernwinkel t/2, Aufteilung chi) ===")
res = defaultdict(set); dev2 = 0.0
for xl, Xm in TAUSCH:
    ak = achse(Xm[np.ix_([0, 8], [0, 8])])[1]
    for vn, idx in V.items():
        f1, f2 = festraum(Xm, idx); Jf = Jc_full(idx)
        for _ in range(40):
            p, chi, t = rng.uniform(0, 2 * np.pi, 3)
            a = np.cos(p) * f1 + np.sin(p) * f2
            x = mul(a, expm(chi * Jf) @ (S(t) @ a)); y = Xm @ x
            w1 = np.degrees(np.arctan2(x[8], x[0])); w2 = np.degrees(np.arctan2(y[8], y[0]))
            dev2 = max(dev2, abs(np.hypot(y[0], y[8]) - np.hypot(x[0], x[8])), abs(np.hypot(y[7], y[15]) - np.hypot(x[7], x[15])))
            res[xl].add(round((w1 + w2) % 360, 4))
for xl in res:
    print(f"  {xl}: Kernwinkel(X(a b)) + Kernwinkel(a b) = {sorted(res[xl])} Grad (konstant = Spiegelung des Kernwinkels an der Haelfte davon)")
print(f"  |Kern| und |Richtung| des Produkts unter X fest: groesste Abweichung {dev2:.1e}  => der Tausch spiegelt t/2 und laesst chi fest.")
print("  Tauschfest ist das Produkt also genau bei Kern auf der Achse des Tauschs (45 bzw. 135 Grad, wie bei den Leptonen); chi bleibt frei.")
print("  Bei t/2 = 45 Grad ist K_q = (1 + tan^2 chi)/3: chi ist dort der Winkel theta aus k376 (Leptonen 45, Down 48.11, Up 52.21 Grad).")
