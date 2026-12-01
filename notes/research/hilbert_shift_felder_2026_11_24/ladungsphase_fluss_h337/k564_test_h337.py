"""k564 (Test H337): Legt die Feldgleichung die relative Ladungsphase chi zweier Quarkfelder fest?
Vorab: Vorab_H337_Ladungsphase_Fluss.md (Commit e285ba8). Definitionen wie k562/k563.
Aufruf aus diesem Ordner: python k564_test_h337.py > k564_out.txt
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


# ------------------------------------------------------------------------------------- Teil A
print("=== Teil A: Struktur von G und Jc auf den Bildraeumen ===")
Pc = np.zeros((N, N)); Pc[COL, COL] = 1
print(f"G = 1/2 L(e8) auf dem farbigen Block: Rest {nrm((G - 0.5 * L8) @ Pc):.1e}; psi = S(4 pi/3) dort: {nrm((PSI - S(4*np.pi/3)) @ Pc):.1e}; psi = S(-4 pi/3) dort: {nrm((PSI - S(-4*np.pi/3)) @ Pc):.1e}")
k1 = True
SIG = {}
for vn, idx in V.items():
    Jf = Jc_full(idx); P = np.zeros((N, N)); P[idx, idx] = 1
    Gv = G @ P
    komm = nrm(Gv @ Jf - Jf @ Gv)
    sig = -2 * Gv @ Jf
    SIG[vn] = sig
    s4 = sig[np.ix_(idx, idx)]
    inv = nrm(s4 @ s4 - np.eye(4)); symm = nrm(s4 - s4.T)
    flips = [nrm(Xm[np.ix_(idx, idx)] @ s4 @ Xm[np.ix_(idx, idx)].T + s4) for _, Xm in TAUSCH]
    print(f"  {vn}: [G, Jc] = {komm:.1e}; sigma = -2 G Jc: sigma^2 = 1 Rest {inv:.1e}, symmetrisch {symm:.1e}, Spur {np.trace(s4):+.1f}, G = 1/2 sigma Jc Rest {nrm(Gv - 0.5 * sig @ Jf):.1e}; "
          f"X sigma X^-1 = -sigma fuer alle fuenf Tausche: groesster Rest {max(flips):.1e}; sigma gegen C: {nrm(C[np.ix_(idx, idx)] @ s4 @ C[np.ix_(idx, idx)] + s4):.1e}")
    ev, evec = np.linalg.eigh(s4)
    print(f"      sigma = +1 auf span{[ [int(round(x)) if abs(abs(x)-1)<1e-9 else round(float(x),3) for x in evec[:, k]] for k in range(4) if ev[k] > 0]} (Koordinaten e_{idx}); "
          f"sigma = -1 auf {[ [int(round(x)) if abs(abs(x)-1)<1e-9 else round(float(x),3) for x in evec[:, k]] for k in range(4) if ev[k] < 0]}")
    if komm > 1e-9 or inv > 1e-9:
        k1 = False
worst = 0.0
for vn, idx in V.items():
    for c in (1.0, -1.0, 0.37):
        for _ in range(20):
            F0 = rnd(idx); x0, x8 = rng.normal(size=2)
            F = expm(c * x8 * A8) @ F0; f = S(c * x0) @ F
            worst = max(worst, nrm(c * (G @ f) + L8 @ (S(c * x0) @ (c * (A8 @ F)))), nrm(f[[i for i in range(N) if i not in idx]]),
                        nrm(F - np.exp(-c * x8 / 2) * F0))
print(f"Loesung f = S(c x0) exp(-c x8/2) F0 mit F0 in V_c: Rest von D_theta f, Anteil ausserhalb V_c, Abweichung vom Profil exp(-c x8/2): {worst:.1e}")
print(f"K1: {'erfuellt' if k1 else 'nicht erfuellt'}")

# ------------------------------------------------------------------------------------- Teil B
print("\n=== Teil B: a tauschfest, b = S(t) a (dieselbe Loesung laengs des Flusses) ===")
TS = np.array([0.3, 0.9, 1.7, 2.6, 4.0, 5.5])
k2_const = True
form = 0.0; alphas = set(); odd8 = 0.0; odd_dir = 0.0
for xl, Xm in TAUSCH:
    for vn, idx in V.items():
        f1, f2 = festraum(Xm, idx)
        vals = []
        for _ in range(40):
            p = rng.uniform(0, 2 * np.pi); a = np.cos(p) * f1 + np.sin(p) * f2
            for t in TS:
                x = mul(a, S(t) @ a); xm = mul(a, S(-t) @ a)
                dirn = np.hypot(x[7], x[15])
                form = max(form, abs(x[0] + np.cos(t / 2)), nrm(x[COL]))
                al = x[8] / np.sin(t / 2); be = dirn / abs(np.sin(t / 2))
                alphas.add((round(abs(al), 6), round(be, 6)))
                odd8 = max(odd8, abs(x[8] + xm[8])); odd_dir = max(odd_dir, abs(x[7] + xm[7]) + abs(x[15] + xm[15]))
                vals.append((t, Kq(a, S(t) @ a)))
        byt = {t: [v for (tt, v) in vals if tt == t] for t in TS}
        spread_a = max(np.ptp(byt[t]) / max(1e-12, abs(np.mean(byt[t]))) for t in TS if np.all(np.isfinite(byt[t])))
        spread_t = np.ptp([np.mean(byt[t]) for t in TS])
        if spread_t > 1e-9:
            k2_const = False
        if (xl, vn) in (("X(m=3,k=0)", "V1"), ("X(m=3,k=1)", "V1"), ("X(m=1,k=1)", "V2")):
            print(f"  {xl}, {vn}: K_q(a, S(t)a) fuer t = {list(TS)}: {[round(float(np.mean(byt[t])), 6) for t in TS]}; Abhaengigkeit von a (relativ): {spread_a:.1e}")
print(f"Re(a S(t)a) = -cos(t/2), farbiger Anteil null: groesste Abweichung {form:.1e}")
print(f"(|e8-Teil|, |Richtung|) / |sin(t/2)| ueber alle Tausche, Bildraeume, a und t: {sorted(alphas)}")
print(f"unter t -> -t: e8-Teil ungerade (Rest {odd8:.1e}); Richtung ungerade (Rest {odd_dir:.1e})")
(al0, be0) = sorted(alphas)[0] if len(alphas) == 1 else (None, None)
if al0 is not None:
    print(f"  => a S(t)a = -cos(t/2) + sin(t/2) (alpha e8 + beta d), alpha = {al0}, beta = {be0}; K_q(t) = 1/3 + beta^2 tan^2(t/2)/6")
print(f"K2 (K_q laengs des Flusses konstant oder endlich viele Werte): {'erfuellt' if k2_const else 'nicht erfuellt'}")

# ------------------------------------------------------------------------------------- Teil C
print("\n=== Teil C: diskrete Liste b = M a ===")
MLIST = [("psi", PSI), ("psi^2", PSI @ PSI)] + [(f"S({m} pi/3)", S(m * np.pi / 3)) for m in range(1, 6)] + [("C", C), ("J3", J3)] \
    + [(xl, Xm) for xl, Xm in TAUSCH] + [("Jc", None), ("J = L8^-1 R8", Jop), ("L(e8)", L8), ("R(e8)", R8),
                                          ("L(e7)", LB[7]), ("R(e7)", RB[7]), ("L(e15)", LB[15]), ("R(e15)", RB[15])]
feste = {}
for ml, M in MLIST:
    zeilen = []
    for xl, Xm in TAUSCH:
        for vn, idx in V.items():
            Mm = Jc_full(idx) if M is None else M
            f1, f2 = festraum(Xm, idx)
            ks = []; aus = 0.0
            for _ in range(40):
                p = rng.uniform(0, 2 * np.pi); a = np.cos(p) * f1 + np.sin(p) * f2
                b = Mm @ a
                aus = max(aus, nrm(b[[i for i in range(N) if i not in idx]]))
                ks.append(Kq(a, b))
            ks = np.array(ks)
            if aus > 1e-9:
                zeilen.append("verlaesst V_c")
            elif np.all(~np.isfinite(ks)):
                zeilen.append("inf")
            elif np.all(np.isfinite(ks)) and np.ptp(ks) < 1e-9 * max(1, abs(ks.mean())):
                zeilen.append(round(float(ks.mean()), 6))
            else:
                zeilen.append("haengt an a")
    z = Counter(zeilen)
    feste[ml] = z
    print(f"  M = {ml}: " + ", ".join(f"{k}: {v}" for k, v in sorted(z.items(), key=str)) + "   (15 Faelle: 5 Tausche x 3 Bildraeume)")
werte = sorted({k for z in feste.values() for k in z if isinstance(k, float)})
print(f"Von a unabhaengige endliche Werte (alle M, Tausche, Bildraeume): {werte}")

# ------------------------------------------------------------------------------------- Teil D
print("\n=== Teil D: Zahl und Ladung ===")


def treffer(kd, ku):
    return [(w, "d") for w in werte if abs(w - kd) <= 3 * SKD] + [(w, "u") for w in werte if abs(w - ku) <= 3 * SKU]


tr = treffer(KD, KU)
print(f"  Treffer innerhalb 3 sigma an (K_d, K_u) = ({KD}, {KU}): {tr}")
shifts = [s * n for n in range(1, 7) for s in (0.01, -0.01)] + [0.07]
ctr = [(round(s, 2), treffer(KD + s, KU + s)) for s in shifts]
ngetroffen = sum(1 for s, t in ctr if t)
print(f"  Kontrolle, 13 verschobene Zielpaare: getroffen {ngetroffen}; " + "; ".join(f"{s:+.2f}: {len(t)}" for s, t in ctr))
for w in werte:
    print(f"    Wert {w:.6f}: Abstand zu K_d {(w - KD)/SKD:+.1f} sigma, zu K_u {(w - KU)/SKU:+.1f} sigma")
k3 = len(tr) > 0 and ngetroffen <= 1
print(f"K3: {'erfuellt' if k3 else 'nicht erfuellt'}")
k4 = False
print("  Ladung: K_q(a, S(t)a) = K_q(a, S(-t)a) (K_q quadratisch in e8-Teil und Richtung, beide ungerade in t); kein Wertepaar, das am Drehsinn haengt.")
print(f"K4: {'erfuellt' if k4 else 'nicht erfuellt'}")

print("\n=== Urteil nach Vorab-Regel ===")
k2 = k2_const
if k2 and k3 and k4:
    u = "traegt"
elif (k1 and (k2 != k3)) or (k2 and k3 and not k4):
    u = "traegt teilweise"
elif not k2 and not k3:
    u = "widerlegt"
else:
    u = "traegt teilweise"
print(f"K1 {k1}, K2 {k2}, K3 {k3}, K4 {k4} -> {u}")
