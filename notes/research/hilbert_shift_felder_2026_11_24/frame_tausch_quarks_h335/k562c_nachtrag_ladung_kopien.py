"""k562c: Nachtrag zu k562 (Test H335), NACH der Hauptrechnung (nachtraeglich, zaehlt nicht fuer das Urteil).
(1) Welche komplexe Struktur traegt Q_* auf den Bildraeumen V_c, und wie liegt der feste Raum des Tauschs dazu?
(2) Achsen des Kernbilds gegen Lepton-Kern und Lepton-Richtung fuer alle (theta0 = m pi/3, k) mit Involution.
(3) Ist die uebertragene Ablesung K unter dem Kopienwechsel psi fest?
Definitionen wie k562. Aufruf aus diesem Ordner: python k562c_nachtrag_ladung_kopien.py > k562c_out.txt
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



spec = importlib.util.spec_from_file_location("fs", os.path.join(HERE, "..", "..", "op3_family_su2_right_action_2026_11_14.py"))
fs = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(fs)
    _, _, _, _, _, _, Qs = fs.setup()

print("=== (1) Komplexe Struktur von Q_* auf V_c ===")
for vn, idx in V.items():
    Qv = Qs[np.ix_(idx, idx)]
    Jc = (6 * (Qv - 0.5 * np.eye(4)) / 1j)
    print(f"  {vn}: Q_* = 1/2 + (i/6) Jc mit Jc reell (Imag.-Rest {nrm(Jc.imag):.1e}), Jc^2 = -1 (Rest {nrm(Jc.real @ Jc.real + np.eye(4)):.1e})")
    Jr = Jc.real
    cands = {"R(e7)": RB[7], "R(e8)": RB[8], "R(e15)": RB[15], "L(e7)": LB[7], "L(e8)": LB[8], "L(e15)": LB[15]}
    tr = [f"{n}: {'+' if nrm(Jr - M[np.ix_(idx, idx)]) < TOL else ('-' if nrm(Jr + M[np.ix_(idx, idx)]) < TOL else '0')}" for n, M in cands.items()]
    print("      Jc gegen Einheiten auf V_c (+: gleich, -: entgegengesetzt, 0: weder noch): " + ", ".join(tr))
    for (mm, k) in WAHL:
        Xv = X(mm, k)[np.ix_(idx, idx)]
        w, vec = np.linalg.eigh((Xv + Xv.T) / 2)
        F = vec[:, w > 0.5]
        komm = nrm(Xv @ Jr - Jr @ Xv); anti = nrm(Xv @ Jr + Jr @ Xv)
        inv = nrm(Jr @ F - F @ (F.T @ Jr @ F))
        # Ladungsanteile eines reellen festen Vektors: Projektor auf Q = 2/3 ist (1 - i Jc)/2
        v = F[:, 0]; p23 = np.linalg.norm((v - 1j * Jr @ v) / 2) ** 2; p13 = np.linalg.norm((v + 1j * Jr @ v) / 2) ** 2
        print(f"      X(m={mm},k={k}): fester Raum dim {F.shape[1]}; [X, Jc] = {komm:.1e}, {{X, Jc}} = {anti:.1e}; fester Raum unter Jc fest: Rest {inv:.1e}; "
              f"Anteile Q=2/3 : Q=1/3 eines festen Vektors = {p23:.3f} : {p13:.3f}")

print("\n=== (2) Achsen fuer alle Involutionen X = psi^k S(m pi/3) C, m = 0..5 ===")
print("m | k | Lepton-Kern | Lepton-Richtung (e7,e15) | Kernbild unter R(e1) | Kernbild unter R(e9)")
c7 = [7, 15]
for mm in range(6):
    for k in range(3):
        Xm = X(mm, k)
        if nrm(Xm @ Xm - I16) > 1e-9:
            continue
        ak = achse(Xm[np.ix_([0, 8], [0, 8])]); ad = achse(Xm[np.ix_(c7, c7)])
        out = []
        for c in (1, 9):
            Bk = RB[c][:, [0, 8]]
            out.append(achse(Bk.T @ Xm @ Bk))
        print(f"  {mm} | {k} | {ak[1]:8.3f} | {ad[1]:8.3f} | {out[0][1]:8.3f} | {out[1][1]:8.3f}")
print("Lesart: Lepton-Kern haengt nur an m (Rate 3/2, psi wirkt nicht); Lepton-Richtung und Kernbild haengen an m und k (Rate 1/2, psi dreht um 120 Grad).")

print("\n=== (3) Uebertragene Ablesung K unter dem Kopienwechsel psi ===")
def Kvon(kap):
    return 1 / 3 + 1 / (6 * np.cos(kap) ** 2)
for c in (1, 9):
    Bk = RB[c][:, [0, 8]]
    Mk = Bk.T @ PSI @ Bk
    leck = nrm(PSI @ Bk - Bk @ Mk)
    a = achse(Mk)
    print(f"  psi auf dem Kernbild von R(e{c}): {a[0]} um {a[1]:.3f} Grad (bleibt in sich: Rest {leck:.1e}); auf dem Lepton-Kern: Rest gegen 1 {nrm(PSI[np.ix_([0,8],[0,8])] - np.eye(2)):.1e}")
for kap0 in (45.0, 50.644, 56.745):
    ks = [Kvon(np.radians(kap0 + 120 * j)) for j in range(3)]
    print(f"  Kernbild-Winkel {kap0:.3f} Grad und seine Kopien (+120, +240): K = " + ", ".join(f"{x:.4f}" for x in ks))
print("Die uebertragene Ablesung ist nicht kopienfest: K ist auf den Bildern keine wohldefinierte Groesse (wie H328: Ablesung im Bild nicht definiert).")
