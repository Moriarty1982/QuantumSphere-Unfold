"""k563 (Test H336): Welche kopienfeste Groesse der Quarks ersetzt K, und was legt der Frame-Tausch fuer sie fest?
Vorab: Vorab_H336_Kopienfeste_Groesse_Quarks.md (Commit be3c22f). Definitionen wie k562.
Aufruf aus diesem Ordner: python k563_test_h336.py > k563_out.txt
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



rng = np.random.default_rng(563)
spec = importlib.util.spec_from_file_location("fs", os.path.join(HERE, "..", "..", "op3_family_su2_right_action_2026_11_14.py"))
fs = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(fs)
    _, _, _, _, _, _, Qs = fs.setup()
TAUSCH = [(f"X(m={m},k={k})", X(m, k)) for m, k in WAHL]


def sym_basis(n):
    out = []
    for i in range(n):
        for j in range(i, n):
            M = np.zeros((n, n)); M[i, j] = M[j, i] = 1; out.append(M)
    return out


def inv_forms(idx):
    """Basis der psi-festen quadratischen Formen auf span(e_i, i in idx): Kern von Q -> P^T Q P - Q"""
    P = PSI[np.ix_(idx, idx)]
    B = sym_basis(len(idx))
    A = np.array([(P.T @ M @ P - M).ravel() for M in B]).T
    u, s, vt = np.linalg.svd(A)
    null = vt[np.sum(s > 1e-9):]
    return [sum(c * M for c, M in zip(v, B)) for v in null]


# ------------------------------------------------------------------------------------- Teil A
print("=== Teil A: psi-feste Vektoren und quadratische Formen ===")
k1 = True
for lab, idx in [("farbiger Block", COL)] + list(V.items()) + [("Leptonblock H_n", HN)]:
    P = PSI[np.ix_(idx, idx)]
    nfix = len(idx) - np.linalg.matrix_rank(P - np.eye(len(idx)), tol=1e-9)
    F = inv_forms(idx)
    print(f"  {lab}: psi-feste Vektoren dim {nfix}; psi-feste quadratische Formen dim {len(F)} (von {len(idx)*(len(idx)+1)//2})")
    if lab != "Leptonblock H_n" and nfix != 0:
        k1 = False
    if lab != "Leptonblock H_n" and len(F) == 0:
        k1 = False
for lab, idx in [("farbiger Block", COL)] + list(V.items()):
    F = inv_forms(idx)
    Fm = np.array([f.ravel() for f in F])
    acts = []
    for xl, Xm in TAUSCH + [("J3", J3)]:
        Xv = Xm[np.ix_(idx, idx)]
        img = np.array([(Xv.T @ f @ Xv).ravel() for f in F])
        T = img @ np.linalg.pinv(Fm)                      # Darstellungsmatrix auf dem Formenraum
        bleibt = nrm(T @ Fm - img)
        acts.append((xl, T, bleibt))
    T0 = acts[0][1]
    gleich = max(nrm(T - T0) for (xl, T, b) in acts[:5])
    ev = np.round(np.linalg.eigvals(T0).real, 6)
    j3gleich = nrm(acts[5][1] - T0)
    Cv = C[np.ix_(idx, idx)]
    Tc = np.array([(Cv.T @ f @ Cv).ravel() for f in F]) @ np.linalg.pinv(Fm)
    print(f"  {lab}: Formenraum bleibt unter jedem Tausch in sich (Rest {max(b for _, _, b in acts):.1e}); fuenf Tausche gleich: Abweichung {gleich:.1e}; "
          f"= Wirkung von C allein: {nrm(Tc - T0):.1e}; J3 gegen Tausche: {j3gleich:.1e}; gerade {int(np.sum(ev > 0.5))}, ungerade {int(np.sum(ev < -0.5))}")
    if gleich > 1e-8:
        k1 = False
print(f"K1: {'erfuellt' if k1 else 'nicht erfuellt'}")

# ------------------------------------------------------------------------------------- Teil B
print("\n=== Teil B: Produkt zweier farbiger Felder ===")


def anteile(x):
    n2 = float(x @ x)
    if n2 < 1e-24:
        return (0, 0, 0, 0)
    return (float(x[[0, 8]] @ x[[0, 8]]) / n2, float(x[[7, 15]] @ x[[7, 15]]) / n2, float(x[COL] @ x[COL]) / n2, n2)


def Kq(a, b):
    x = mul(a, b)
    d2 = float(x[[7, 15]] @ x[[7, 15]])
    return np.inf if abs(x[0]) < 1e-14 else 1 / 3 + d2 / (6 * x[0] ** 2)


def rnd(idx):
    v = np.zeros(N); v[idx] = rng.normal(size=len(idx)); return v


names = list(V)
k2 = True
for i, vi in enumerate(names):
    for j, vj in enumerate(names):
        if j < i:
            continue
        ant = np.array([anteile(mul(rnd(V[vi]), rnd(V[vj])))[:3] for _ in range(200)])
        ziel = ""
        if i != j:
            third = [n for n in names if n not in (vi, vj)][0]
            fr = np.array([(lambda x: float(x[V[third]] @ x[V[third]]) / float(x @ x))(mul(rnd(V[vi]), rnd(V[vj]))) for _ in range(200)])
            ziel = f"; Anteil im dritten Raum {third}: min {fr.min():.6f}"
        print(f"  {vi} x {vj}: Anteile Kern / Lepton-Richtung / farbig (Mittel ueber 200): {ant[:,0].mean():.4f} / {ant[:,1].mean():.4f} / {ant[:,2].mean():.4f}; "
              f"farbig max {ant[:,2].max():.1e}{ziel}")
        if i == j and ant[:, 2].max() > 1e-12:
            k2 = False
# Realteil und e8-Teil getrennt, psi-Festigkeit
re0 = []; psi_dev = 0.0; vert = 0.0
for vn, idx in V.items():
    for _ in range(100):
        a, b = rnd(idx), rnd(idx)
        x = mul(a, b)
        re0.append(abs(x[0]) / np.sqrt(x @ x))
        psi_dev = max(psi_dev, abs(Kq(PSI @ a, PSI @ b) - Kq(a, b)) / Kq(a, b))
        vert = max(vert, abs(Kq(b, a) - Kq(a, b)) / Kq(a, b), abs(Kq(a, -b) - Kq(a, b)) / Kq(a, b))
        # Realteil = -<a,b>?
print(f"  Realteil von a b (relativ) ueber 300 Paare: min {min(re0):.4f}, Mittel {np.mean(re0):.4f}  (generisch ungleich null)")
a, b = rnd(V['V1']), rnd(V['V1']); x = mul(a, b)
print(f"  Beispiel: Re(a b) = {x[0]:+.6f}, -<a,b> = {-(a @ b):+.6f}; e8-Teil {x[8]:+.6f}; Richtung (e7, e15) = ({x[7]:+.6f}, {x[15]:+.6f}); |a b|^2 - |a|^2|b|^2 = {x @ x - (a @ a) * (b @ b):.1e}")
print(f"  K_q(psi a, psi b) = K_q(a, b): groesste relative Abweichung {psi_dev:.1e}; K_q(b, a), K_q(a, -b) gegen K_q(a, b): {vert:.1e}")
# Kernwinkel des Produkts unter psi
kw = 0.0
for _ in range(100):
    a, b = rnd(V['V2']), rnd(V['V2'])
    x, y = mul(a, b), mul(PSI @ a, PSI @ b)
    kw = max(kw, np.linalg.norm(x[[0, 8]] - y[[0, 8]]))
print(f"  Kernanteil (1, e8) von a b unter psi fest: groesste Abweichung {kw:.1e}")
if psi_dev > 1e-9 or min(re0) < 1e-6:
    k2 = False
print(f"K2: {'erfuellt' if k2 else 'nicht erfuellt'}")

# ------------------------------------------------------------------------------------- Teil C
print("\n=== Teil C: K_q auf tauschfesten Feldern ===")


def festraum(Xm, idx, sign=+1):
    Xv = Xm[np.ix_(idx, idx)]
    w, vec = np.linalg.eigh((Xv + Xv.T) / 2)
    cols = vec[:, (w * sign) > 0.5]
    out = []
    for c in cols.T:
        v = np.zeros(N); v[idx] = c; out.append(v)
    return out


# Lauf 1 (k563_out_lauf1_fehlerhaft.txt) benutzte ein Gitter in 7,5-Grad-Schritten und zaehlte verschiedene Werte; das taeuschte eine endliche
# Wertemenge vor. Hier: Zufallswinkel, geschlossene Form, und K3 aus der Zahl verschiedener Werte bei wachsender Stichprobe.
def winkel2(v):
    return float(np.degrees(np.arctan2(v[1], v[0])) % 360)


k3_endlich = True
form_dev = 0.0; e8_max = 0.0
for xl, Xm in TAUSCH:
    for vn, idx in V.items():
        f1, f2 = festraum(Xm, idx, +1)
        g1, g2 = festraum(Xm, idx, -1)
        Jr = (6 * (Qs[np.ix_(idx, idx)] - 0.5 * np.eye(4)) / 1j).real
        Jfull = np.zeros((N, N)); Jfull[np.ix_(idx, idx)] = Jr
        # fester Raum = komplexe Gerade von Jc: f2 = +-Jc f1
        s12 = float(f2 @ (Jfull @ f1))
        ks = []; dirs = set(); nvals = []
        for n in (50, 200, 800):
            al = rng.uniform(0, 2 * np.pi, n); be = rng.uniform(0, 2 * np.pi, n)
            vals = []
            for p, q in zip(al, be):
                a = np.cos(p) * f1 + np.sin(p) * f2; b = np.cos(q) * f1 + np.sin(q) * f2
                x = mul(a, b)
                chi = s12 * (q - p)                                   # b = exp(chi Jc) a
                e8_max = max(e8_max, abs(x[8]))
                form_dev = max(form_dev, abs(x[0] + np.cos(chi)), abs(np.hypot(x[7], x[15]) - abs(np.sin(chi))))
                if abs(np.sin(chi)) > 1e-6:
                    dirs.add(round(winkel2(np.array([x[7], x[15]]) / np.sin(chi)), 4))
                vals.append(round(Kq(a, b), 6))
            nvals.append(len(set(vals)))
        if nvals[2] > 100:
            k3_endlich = False
        a = f1
        x = mul(a, Jfull @ a)
        pm = [Kq(np.cos(p) * f1 + np.sin(p) * f2, np.cos(q) * g1 + np.sin(q) * g2) for p, q in zip(rng.uniform(0, 6.28, 50), rng.uniform(0, 6.28, 50))]
        xpm = mul(f1, g1)
        ld = achse(Xm[np.ix_([7, 15], [7, 15])])[1]
        # Bild des Produkts unter dem Tausch
        b = np.cos(0.7) * f1 + np.sin(0.7) * f2
        y = Xm @ mul(a, b)
        print(f"  {xl}, {vn}: f2 = {s12:+.0f} Jc f1; verschiedene K_q bei 50/200/800 Zufallspaaren: {nvals}; Richtung d von a b (Winkel in (e7,e15), Grad): {sorted(dirs)}; "
              f"feste Lepton-Richtungsachse von X: {ld:.1f}; K_q(a,a) = {Kq(a, a):.6f}; K_q(a, Jc a) = {Kq(a, Jfull @ a)}; "
              f"a fest, b aus (-1)-Raum: Anteile Kern/Richtung von a b = {anteile(xpm)[0]:.3f}/{anteile(xpm)[1]:.3f}, e8-Anteil {xpm[8]**2/(xpm@xpm):.3f}, Re {xpm[0]:+.1e}; "
              f"X(a b): Komponenten (1, e8, e7, e15) = ({y[0]:+.3f}, {y[8]:+.3f}, {y[7]:+.3f}, {y[15]:+.3f}) gegen a b = ({mul(a,b)[0]:+.3f}, {mul(a,b)[8]:+.3f}, {mul(a,b)[7]:+.3f}, {mul(a,b)[15]:+.3f})")
print(f"Geschlossene Form fuer tauschfeste Einheitsfelder a, b = exp(chi Jc) a:  a b = -cos chi + sin chi * d,  d Einheitsrichtung in (e7, e15), e8-Teil null.")
print(f"  groesste Abweichung von Re = -cos chi und |Richtung| = |sin chi|: {form_dev:.1e}; groesster e8-Teil: {e8_max:.1e}")
print("  => K_q = 1/3 + tan^2(chi)/6: ein freier Winkel chi (Kontinuum).")
k3 = k3_endlich
print(f"K3 (ein Wert oder endlich viele, unabhaengig vom Tausch): {'erfuellt' if k3 else 'nicht erfuellt'}  (Wertemenge fuer alle fuenf Tausche dieselbe: [1/3, unendlich))")

print("\nAllgemeine a, b aus V1 (nicht tauschfest), 2000 Zufallspaare:")
res = []
for _ in range(2000):
    a, b = rnd(V['V1']), rnd(V['V1'])
    x = mul(a, b)
    cchi = (a @ b) / np.sqrt((a @ a) * (b @ b))
    res.append((cchi ** 2, (x[0] ** 2) / (x @ x), (x[8] ** 2) / (x @ x), (x[7] ** 2 + x[15] ** 2) / (x @ x)))
res = np.array(res)
print(f"  Re(a b)^2/|a b|^2 = cos^2(Winkel zwischen a und b): groesste Abweichung {np.max(np.abs(res[:,0] - res[:,1])):.1e}")
print(f"  e8-Anteil: min {res[:,2].min():.4f}, max {res[:,2].max():.4f}; Richtungs-Anteil: min {res[:,3].min():.4f}, max {res[:,3].max():.4f}")
print("  => ohne Tausch zwei freie Groessen (Winkel und Aufteilung des Imaginaerteils auf e8 und Richtung); der Tausch nimmt eine weg (e8-Teil null).")

# ------------------------------------------------------------------------------------- Teil D
print("\n=== Teil D: Zahl und Ladung ===")
print("  Wertemenge ist ein Kontinuum; K_d und K_u liegen darin, ein Treffer waere keine Aussage. Die Kontrolle an verschobenen Zielen entfaellt.")
for lab, Kv in (("Leptonen 2/3", 2 / 3), (f"K_d = {KD}", KD), (f"K_u = {KU}", KU), ("H333: 3/4", 0.75), ("H333: 8/9", 8 / 9)):
    t2 = 6 * (Kv - 1 / 3)
    print(f"  Bericht: {lab}: tan^2 chi = {t2:.4f}, chi = {np.degrees(np.arctan(np.sqrt(t2))):.3f} Grad, cos^2 chi = {1/(1+t2):.5f}")
print("  Ladung: exp(chi Jc) = exp(-6 i chi (Q_* - 1/2)) ist die Ladungsdrehung; chi ist die relative Ladungsphase von a und b.")
print("  K_q ist gerade in chi (K_q(a, exp(chi Jc) a) = K_q(a, exp(-chi Jc) a)) und symmetrisch in a, b: der Drehsinn (Up gegen Down) geht nicht ein.")
k4 = False
print(f"K4: {'erfuellt' if k4 else 'nicht erfuellt'}")

print("\n=== Urteil nach Vorab-Regel ===")
u = "widerlegt" if not (k1 and k2) else ("traegt" if (k3 and k4) else "traegt teilweise")
print(f"K1 {k1}, K2 {k2}, K3 {k3}, K4 {k4} -> {u}")
