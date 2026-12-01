"""k562 (Test H335): Was macht der Frame-Tausch der Feldgleichung auf dem farbigen Block?
Vorab: Vorab_H335_Frame_Tausch_Quarks.md (Commit d268bf0). Sedenionen wie k550/k555; Q_* aus dem OP3-Modul wie k561c.
Aufruf aus diesem Ordner: python k562_test_h335.py > k562_out.txt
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


# ------------------------------------------------------------------------------------- Kontrolle: Leptonblock (H322)
print("=== Kontrolle: Leptonblock wie H322 ===")
for m, k in WAHL:
    Xm = X(m, k)
    a = achse(Xm[np.ix_([0, 8], [0, 8])])
    print(f"  X(m={m}, k={k}): X^2 = 1 Rest {nrm(Xm @ Xm - I16):.1e}; Kern {a[0]} Achse {a[1]:.4f} Grad; "
          f"H_n fest: {nrm((I16 - proj(HN)) @ Xm @ proj(HN)):.1e}")

# ------------------------------------------------------------------------------------- Teil A
print("\n=== Teil A: Struktur auf V1, V2, V3 ===")
k1 = True
for lab, Xm in [(f"X(m={m},k={k})", X(m, k)) for m, k in WAHL] + [("J3", J3)]:
    zeile = []
    for vn, idx in V.items():
        P = proj(idx)
        inv = nrm((I16 - P) @ Xm @ P)
        Xv = Xm[np.ix_(idx, idx)]
        invol = nrm(Xv @ Xv - np.eye(4))
        zeile.append(f"{vn}: fest {inv:.1e}, Involution {invol:.1e}")
        if lab != "J3" and (inv > TOL or invol > TOL):
            k1 = False
    print(f"  {lab}: " + "; ".join(zeile))
print(f"K1 (alle fuenf X lassen jedes V_c fest, Involution dort): {'erfuellt' if k1 else 'nicht erfuellt'}")

print("\nJ = L(e8)^-1 R(e8) (k550), J^2 je Teilraum (Pruefung H178 in den Sedenionen):")
J2 = Jop @ Jop
for lab, idx in [("Kern (1, e8)", [0, 8]), ("Lepton-Richtungen (e7, e15)", [7, 15])] + list(V.items()):
    B = J2[np.ix_(idx, idx)]
    s = "+1" if nrm(B - np.eye(len(idx))) < TOL else ("-1" if nrm(B + np.eye(len(idx))) < TOL else "gemischt")
    print(f"  {lab}: J^2 = {s}; J laesst fest: {nrm((I16 - proj(idx)) @ Jop @ proj(idx)) < TOL}")

# ------------------------------------------------------------------------------------- Teil B
print("\n=== Teil B: feste Lagen der Bilder psi_c(F), psi_c = R(e_c) ===")
rows = []
for c in COL:
    psi = RB[c]
    B = psi[:, HN]
    vn = [n for n, idx in V.items() if nrm(B[[i for i in range(N) if i not in idx], :]) < TOL][0]
    Bk = psi[:, [0, 8]]; Bd = psi[:, [7, 15]]
    for m, k in WAHL:
        Xm = X(m, k)
        Mk = Bk.T @ Xm @ Bk; Md = Bd.T @ Xm @ Bd
        leck_k = nrm(Xm @ Bk - Bk @ Mk); leck_d = nrm(Xm @ Bd - Bd @ Md)
        mix = nrm(Bd.T @ Xm @ Bk)
        ak, ad = achse(Mk), achse(Md)
        rows.append((c, vn, m, k, leck_k, leck_d, mix, ak, ad))
print("c | V | (m,k) | Kernbild: Art, Achse | Richtungsbild: Art, Achse | Kernbild bleibt in sich (Rest) | Mischung Kern->Richtung")
for (c, vn, m, k, lk, ld, mix, ak, ad) in rows:
    print(f"  e{c:<2d} | {vn} | ({m},{k}) | {ak[0]} {ak[1]:9.4f} | {ad[0]} {ad[1]:9.4f} | {lk:.1e} | {mix:.1e}")

print("\nZusammenfassung Kernbild-Achsen je Wahl (ueber alle 12 c):")
k2 = False
ach_je_wahl = defaultdict(set)
for (c, vn, m, k, lk, ld, mix, ak, ad) in rows:
    ach_je_wahl[(m, k)].add((ak[0], round(ak[1], 6)))
for w in WAHL:
    print(f"  (m,k) = {w}: {sorted(ach_je_wahl[w])}")
alle = set().union(*ach_je_wahl.values())
nicht45 = [a for a in alle if not (a[0] == "Spiegel" and (abs(a[1] - 45) < 1e-6 or abs(a[1] - 135) < 1e-6))]
k2 = len(alle) > 1 or len(nicht45) > 0
print(f"verschiedene (Art, Achse) insgesamt: {sorted(alle)}")
print(f"K2 (auf den Bildern nicht alle gleich bzw. nicht alle bei +-45): {'erfuellt' if k2 else 'nicht erfuellt'}")
print("Leptonblock zum Vergleich: alle fuenf Wahlen Kern-Achse 45 bzw. 135 Grad (siehe Kontrolle).")

# ------------------------------------------------------------------------------------- Teil C
print("\n=== Teil C: K an den festen Kernbildern (Ablesung uebertragen, Lesart) ===")
k3 = False
seen = set()
for (c, vn, m, k, lk, ld, mix, ak, ad) in rows:
    if ak[0] != "Spiegel":
        continue
    key = round(ak[1], 6)
    if key in seen:
        continue
    seen.add(key)
    for lab, kap in (("Achse (+1)", ak[1]), ("senkrecht (-1)", (ak[1] + 90) % 180)):
        K = Kvon(kap)
        zd, zu = (K - KD) / SKD, (K - KU) / SKU
        if lab.startswith("Achse") and (abs(zd) <= 3 or abs(zu) <= 3):
            k3 = True
        print(f"  Kernbild {lab} bei {kap:9.4f} Grad: K = {K:.6f}; gegen K_d {zd:+.1f} sigma, gegen K_u {zu:+.1f} sigma")
kd_kap = np.degrees(np.arccos(np.sqrt(1 / (6 * (KD - 1 / 3)))))
ku_kap = np.degrees(np.arccos(np.sqrt(1 / (6 * (KU - 1 / 3)))))
print(f"Daten als Kernwinkel: Down {kd_kap:.3f} Grad, Up {ku_kap:.3f} Grad (Leptonen 45 Grad)")
print(f"K3 (eine feste Achse innerhalb 3 sigma von K_d oder K_u): {'erfuellt' if k3 else 'nicht erfuellt'}")

# ------------------------------------------------------------------------------------- Teil D
print("\n=== Teil D: Ladung Q_* (OP3-Modul) ===")
spec = importlib.util.spec_from_file_location("fs", os.path.join(HERE, "..", "..", "op3_family_su2_right_action_2026_11_14.py"))
fs = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(fs)
    _, _, _, _, _, _, Qs = fs.setup()
print(f"Kontrolle Produkt: |L(e8) Modul - L(e8) hier| = {nrm(fs.L(fs.su(8)) - L8):.1e}")
for vn, idx in V.items():
    P = proj(idx)
    print(f"  {vn}: Q_* laesst fest {nrm((I16 - P) @ Qs @ P):.1e}; Spektrum dort {sorted(set(np.round(np.linalg.eigvals(Qs[np.ix_(idx, idx)]).real, 6)))}")
k4 = False
for lab, Xm in [(f"X(m={m},k={k})", X(m, k)) for m, k in WAHL] + [("J3", J3)]:
    Xi = np.linalg.inv(Xm)
    T = Xm @ Qs @ Xi
    tests = {"Q": nrm(T - Qs), "conj(Q)": nrm(T - Qs.conj()), "1-Q": nrm(T - (I16 - Qs)), "1-conj(Q)": nrm(T - (I16 - Qs.conj()))}
    Tc = T[np.ix_(COL, COL)]; Qc = Qs[np.ix_(COL, COL)]
    tests_c = {"Q": nrm(Tc - Qc), "conj(Q)": nrm(Tc - Qc.conj()), "1-Q": nrm(Tc - (np.eye(12) - Qc)), "1-conj(Q)": nrm(Tc - (np.eye(12) - Qc.conj()))}
    best = min(tests, key=tests.get); best_c = min(tests_c, key=tests_c.get)
    print(f"  {lab}: X Q_* X^-1 = {best} (Rest {tests[best]:.1e}); auf dem farbigen Block = {best_c} (Rest {tests_c[best_c]:.1e})")
# Unterscheiden die festen Lagen die Ladungsklassen? Kernbild-Ebene psi_c(1), psi_c(e8): Erwartungswert von Q_* (komplex fortgesetzt)
print("Ladung des Kernbilds je c (Eigenwerte von Q_* auf der komplexen Huelle von psi_c(1), psi_c(e8)) und Achsen:")
klasse = defaultdict(set)
for c in COL:
    Bk = RB[c][:, [0, 8]].astype(complex)
    ev = sorted(set(np.round(np.linalg.eigvals(Bk.conj().T @ Qs @ Bk).real, 6)))
    ach = tuple(sorted({(r[2], r[3], r[7][0], round(r[7][1], 4)) for r in rows if r[0] == c}))
    klasse[tuple(ev)].add(ach)
    print(f"  e{c:<2d}: Q_* auf Kernbild {ev}; Achsen {[(a[0], a[1], a[3]) for a in ach]}")
for kl, achs in klasse.items():
    print(f"  Klasse {kl}: {len(achs)} verschiedene Achsen-Muster")
muster = [frozenset(a) for a in klasse.values()]
k4 = len(klasse) > 1 and len(set().union(*[set(m) for m in muster])) > 1 and all(len(a) == 1 for a in klasse.values()) and len(set(muster)) > 1
print(f"K4 (Ladungsklassen unterscheiden die festen Lagen): {'erfuellt' if k4 else 'nicht erfuellt'}")

print("\n=== Urteil nach Vorab-Regel ===")
if not (k1 and k2):
    u = "widerlegt"
elif k3 and k4:
    u = "traegt"
else:
    u = "traegt teilweise"
print(f"K1 {k1}, K2 {k2}, K3 {k3}, K4 {k4} -> {u}")
