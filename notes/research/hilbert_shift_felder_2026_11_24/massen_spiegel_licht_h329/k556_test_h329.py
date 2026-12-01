"""k556 (Test H329): Massen aus der Ablesung im eigenen Sektor und am gespiegelten Feld (Spiegel aus H328), mit festen Kopplern.
Vorab: Vorab_H329_Massen_Spiegel_Lichtkoppler.md (Commit 6d88dfc1). Sedenionen wie k552/k555; Massendaten wie k401.
Aufruf aus diesem Ordner: python k556_test_h329.py > k556_out.txt
"""
import itertools
import math

import numpy as np

rng = np.random.default_rng(556)
N = 16
BETA = 0.5494056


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
Lm = [np.array([mul(E[i], E[k]) for k in range(N)]).T for i in range(N)]
Rm = [np.array([mul(E[k], E[i]) for k in range(N)]).T for i in range(N)]
Iop = Rm[8]
PPLUS = 0.5 * (I16 - 1j * Iop)
HN = [0, 7, 8, 15]; COL = [i for i in range(N) if i not in HN]
LAGEN = {"(N) n = (e1, e2, e4)": (1, 2, 4), "(G) n = (e1, e2, e3)": (1, 2, 3)}
DATA = {
    "Up PDG":   (np.array([2.16e-3, 1.2730, 172.4]), np.array([0.04e-3, 0.0028, 0.7])),
    "Down PDG": (np.array([4.70e-3, 93.5e-3, 4.183]), np.array([0.09e-3, 0.5e-3, 0.007])),
    "Up MZ":    (np.array([7.04e-6, 3.56e-3, 0.967]), np.array([0.15e-6, 0.06e-3, 0.004])),
    "Down MZ":  (np.array([1.54e-5, 3.06e-4, 1.630e-2]), np.array([0.02e-5, 0.04e-4, 0.009e-2])),
}
EINGABEN = {"Im-Sektor Daten (45 Grad, 0.2222)": (math.pi / 4, 0.2222), "Im-Baum (45 Grad, pi/12)": (math.pi / 4, math.pi / 12),
            "Re-Sektor Daten (45 Grad, 0.480)": (math.pi / 4, 0.480), "Re-Baum (90 Grad, pi/6)": (math.pi / 2, math.pi / 6)}


def feld(kappa, delta, n, k):
    ph = 2 * math.pi * k / 3 - delta
    return math.cos(kappa) * E[0] + math.sin(kappa) * E[8] + math.cos(ph) * E[n[k]] + math.sin(ph) * E[n[k] + 8], ph


def lese(n, k, v):
    return v[0] + v[n[k]]


# ------------------------------------------------------------------------------------------- Teil A
print("=== Teil A: Spiegel-Ablesung b_k = <1 + n_k, psi F_k> ===")
form = {}
for lag, n in LAGEN.items():
    for side, Ms in (("L", Lm), ("R", Rm)):
        for c in COL:
            for k in range(3):
                X, y = [], []
                for _ in range(12):
                    ka, de = rng.uniform(0, 2 * math.pi, 2)
                    F, ph = feld(ka, de, n, k)
                    X.append([math.cos(ka), math.sin(ka), math.cos(ph), math.sin(ph)]); y.append(lese(n, k, Ms[c] @ F))
                co, res, *_ = np.linalg.lstsq(np.array(X), np.array(y), rcond=None)
                rest = float(np.linalg.norm(np.array(X) @ co - np.array(y)))
                form[(lag, side, c, k)] = (tuple(int(round(v)) for v in co), rest)
    nz = {key: v for key, v in form.items() if key[0] == lag and any(v[0])}
    print(f"Lage {lag}: Spiegel mit b_k != 0: {len(nz)} von {24 * 3} (Spiegel, Kopie); groesster Rest der linearen Form {max(v[1] for v in form.values()):.1e}")
    for (lg, side, c, k), (co, rest) in sorted(nz.items(), key=lambda t: (t[0][1], t[0][2], t[0][3])):
        print(f"  {side}(e{c}), Kopie k = {k} (n_k = e{n[k]}): b_k = {co[0]:+d} Re z {co[1]:+d} Im z {co[2]:+d} cos(phi_k) {co[3]:+d} sin(phi_k)")
print("  mit phi_k = 2 pi k/3 - delta; a_k = Re z + cos(phi_k). Nur der Spiegel mit der eigenen Richtung der Kopie (c = n_k) gibt etwas.")

# ------------------------------------------------------------------------------------------- Teil B
print("\n=== Teil B: feste Koppler ===")


def spiegel_wahlen(n):
    w = {"R(n_k) je Kopie": [Rm[n[k]] for k in range(3)], "L(n_k) je Kopie": [Lm[n[k]] for k in range(3)]}
    for j in range(3):
        w[f"R(e{n[j]}) fuer alle"] = [Rm[n[j]]] * 3
        w[f"L(e{n[j]}) fuer alle"] = [Lm[n[j]]] * 3
    return w


def wurzeln(kop, kappa, delta, n, Ms):
    out = []
    for k in range(3):
        F, ph = feld(kappa, delta, n, k)
        a = lese(n, k, F); b = lese(n, k, Ms[k] @ F)
        if kop == "L1+": w = abs(a + b)
        elif kop == "L1-": w = abs(a - b)
        elif kop == "L2": w = abs(a + 1j * b)
        elif kop == "L3a": w = abs(a * b)
        elif kop == "L3b": w = math.sqrt(abs(a * b))
        else:
            Fp = PPLUS @ F
            A = lese(n, k, Fp); B = lese(n, k, Ms[k] @ Fp)
            w = abs(A + B) if kop == "L4+" else abs(A - B)
        out.append(w)
    return np.sort(np.array(out))


def kennzahlen(w):
    m = w ** 2
    K = float(np.sum(m) / np.sum(w) ** 2) if np.sum(w) > 1e-12 else float("nan")
    r1 = m[1] / m[0] if m[0] > 1e-14 else float("inf")
    r2 = m[2] / m[1] if m[1] > 1e-14 else float("inf")
    return K, r1, r2


KOPPLER = ("L1+", "L1-", "L2", "L3a", "L3b", "L4+", "L4-")
ZIELE = {nm: (m[1] / m[0], m[2] / m[1]) for nm, (m, s) in DATA.items()}
print("Ziele (m2/m1, m3/m2): " + "; ".join(f"{nm}: {t[0]:.1f}, {t[1]:.1f}" for nm, t in ZIELE.items()))
for nm, (m, s) in DATA.items():
    w = np.sqrt(m); print(f"  Koide-Wert {nm}: K = {np.sum(m) / np.sum(w) ** 2:.4f}")


def treffer(r1, r2, t):
    return (math.isfinite(r1) and math.isfinite(r2) and abs(math.log(r1 / t[0])) <= math.log(2) and abs(math.log(r2 / t[1])) <= math.log(2))


zeilen = []
seen = set()
for lag, n in LAGEN.items():
    for sw, Ms in spiegel_wahlen(n).items():
        for ein, (ka, de) in EINGABEN.items():
            for kop in KOPPLER:
                w = wurzeln(kop, ka, de, n, Ms)
                K, r1, r2 = kennzahlen(w)
                zeilen.append((lag, sw, ein, kop, w, K, r1, r2))
print(f"Kombinationen: {len(zeilen)} (2 Lagen x 8 Spiegelwahlen x 4 Eingaben x 7 Koppler)")
hits = [(z, nm) for z in zeilen for nm, t in ZIELE.items() if treffer(z[6], z[7], t)]
print(f"Treffer (beide Verhaeltnisse je auf Faktor 2): {len(hits)}")
for z, nm in hits:
    print(f"  {nm}: {z[0]}, {z[1]}, {z[2]}, {z[3]}: m2/m1 = {z[6]:.2f}, m3/m2 = {z[7]:.2f}, K = {z[5]:.4f}")
inK = [z for z in zeilen if math.isfinite(z[5]) and 2 / 3 + 1e-9 < z[5] < 1 - 1e-9]
print(f"Kombinationen mit 2/3 < K < 1 (K3): {len(inK)}")
gez = set()
for z in inK:
    key = (z[1].split(" ")[0][0] + z[1][1:], z[2], z[3], round(z[5], 6))
    if key in gez:
        continue
    gez.add(key)
    print(f"  {z[0][:3]} {z[1]}, {z[2]}, {z[3]}: Wurzeln {np.round(z[4], 5)}, K = {z[5]:.4f}, m2/m1 = {z[6]:.3g}, m3/m2 = {z[7]:.3g}")
print("Uebersicht je Koppler mit dem Spiegel R(n_k) je Kopie, Lage (N):")
n = LAGEN["(N) n = (e1, e2, e4)"]; Ms = spiegel_wahlen(n)["R(n_k) je Kopie"]
for ein, (ka, de) in EINGABEN.items():
    for kop in KOPPLER:
        w = wurzeln(kop, ka, de, n, Ms); K, r1, r2 = kennzahlen(w)
        print(f"  {ein:34s} {kop:4s}: Wurzeln {np.round(w, 5)}, K = {K:.4f}, m2/m1 = {r1:.4g}, m3/m2 = {r2:.4g}")
dist = sorted(((min(math.hypot(math.log10(z[6] / t[0]), math.log10(z[7] / t[1])) if math.isfinite(z[6]) and math.isfinite(z[7]) and z[6] > 0 and z[7] > 0 else 99.0
                    for t in ZIELE.values()), z) for z in zeilen), key=lambda t: t[0])
d0, z0 = dist[0]
print(f"naechste Kombination an einem Ziel: Abstand {d0:.2f} Dekaden ({z0[0][:3]} {z0[1]}, {z0[2]}, {z0[3]}: m2/m1 = {z0[6]:.3g}, m3/m2 = {z0[7]:.3g})")

# ------------------------------------------------------------------------------------------- Teil C
print("\n=== Teil C: Kontrolle gegen verschobene Ziele ===")
ctrl = 0; nz = 0
for nm, t in ZIELE.items():
    for s1, s2 in itertools.product((-2, -1, 0, 1, 2), repeat=2):
        if (s1, s2) == (0, 0):
            continue
        tt = (t[0] * 10.0 ** s1, t[1] * 10.0 ** s2); nz += 1
        ctrl += sum(1 for z in zeilen if treffer(z[6], z[7], tt))
print(f"verschobene Ziele: {nz}; Treffer insgesamt {ctrl}, je Ziel {ctrl / nz:.3f}; echte Ziele: {len(hits)} Treffer bei {len(ZIELE)} Zielen, je Ziel {len(hits) / len(ZIELE):.3f}")

# ------------------------------------------------------------------------------------------- Teil D
print("\n=== Teil D (Bericht, angepasst): Koppler mit freiem Winkel ===")
print("Mit b_k = Re z - cos(phi_k) ist cos(chi) a_k + sin(chi) b_k = (cos chi + sin chi) Re z + (cos chi - sin chi) cos(phi_k):")
print("  wieder die Form r_eff + cos(phi_k), mit r_eff = Re z (1 + tan chi)/(1 - tan chi); K = 1/3 + 1/(6 r_eff^2). Der Winkel ist eine Umbenennung von K.")
KAND = {"1/2": 0.5, "1/3": 1 / 3, "2/3": 2 / 3, "3/4": 0.75, "3/5": 0.6, "4/5": 0.8, "beta^2": BETA ** 2, "2 beta^2": 2 * BETA ** 2, "1 - beta^2": 1 - BETA ** 2,
        "cos^2(pi/12)": math.cos(math.pi / 12) ** 2}
NACH = ("3/5", "4/5", "2 beta^2")
for nm, (m, s) in DATA.items():
    Ks = []
    for _ in range(20000):
        mm = np.abs(m + s * rng.normal(size=3)); w = np.sqrt(mm); Ks.append(np.sum(mm) / np.sum(w) ** 2)
    Ks = np.array(Ks); K0 = np.sum(m) / np.sum(np.sqrt(m)) ** 2
    T = 2.0 / (6.0 * (Ks - 1 / 3)); T0 = 2.0 / (6.0 * (K0 - 1 / 3))
    lo, hi = np.percentile(T, [16, 84]); lo2, hi2 = np.percentile(T, [2.5, 97.5])
    chi = math.degrees(math.atan(math.sqrt(T0)) - math.pi / 4)
    # delta aus dem kleinsten Verhaeltnis: Wurzeln r + cos(delta + 2 pi k/3), r = sqrt(T0/2)
    r = math.sqrt(T0 / 2)
    best = min(((abs(math.log((np.sort(np.abs(r + np.cos(d + 2 * math.pi * np.arange(3) / 3))) ** 2)[1] /
                             (np.sort(np.abs(r + np.cos(d + 2 * math.pi * np.arange(3) / 3))) ** 2)[0]) - math.log(m[1] / m[0])), d)
                for d in np.linspace(0.0005, math.pi / 3, 20000)), key=lambda t: t[0])
    inside = [f"{k}{' (nachtraeglich)' if k in NACH else ''}" for k, v in KAND.items() if lo <= v <= hi]
    inside2 = [f"{k}{' (nachtraeglich)' if k in NACH else ''}" for k, v in KAND.items() if lo2 <= v <= hi2 and not (lo <= v <= hi)]
    print(f"  {nm}: K = {K0:.4f}; T = (Re z_eff / Re z_Lepton)^2 = {T0:.4f}, 68 %-Band [{lo:.4f}, {hi:.4f}], 95 %-Band [{lo2:.4f}, {hi2:.4f}]; chi = {chi:+.2f} Grad, delta = {best[1]:.4f}")
    print(f"      Kandidaten im 68 %-Band: {inside if inside else 'keine'}; zusaetzlich im 95 %-Band: {inside2 if inside2 else 'keine'}")
print("  Kandidatenwerte: " + ", ".join(f"{k} = {v:.4f}" for k, v in KAND.items()))
