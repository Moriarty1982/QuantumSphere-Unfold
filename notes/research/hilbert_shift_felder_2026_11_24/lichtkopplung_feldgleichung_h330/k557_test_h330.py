"""k557 (Test H330): Kopplung zwischen Feld und gespiegeltem Feld in der Feldgleichung, G_g = G + g Psi_k, Psi_k = R(n_k) (V1) oder L(n_k) (V2).
Vorab: Vorab_H330_Lichtkopplung_Feldgleichung.md (Commit 1ffcd98a). Sedenionen wie k552/k556; Massendaten wie k401.
Aufruf aus diesem Ordner: python k557_test_h330.py > k557_out.txt
"""
import itertools
import math

import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq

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
G = -0.5 * Lm[8] - Rm[8]
DATA = {
    "Up PDG":   np.array([2.16e-3, 1.2730, 172.4]),
    "Down PDG": np.array([4.70e-3, 93.5e-3, 4.183]),
    "Up MZ":    np.array([7.04e-6, 3.56e-3, 0.967]),
    "Down MZ":  np.array([1.54e-5, 3.06e-4, 1.630e-2]),
}
ZIEL = {nm: (m[1] / m[0], m[2] / m[1], float(np.sum(m) / np.sum(np.sqrt(m)) ** 2)) for nm, m in DATA.items()}
LAGEN = {"(N)": (1, 2, 4), "(G)": (1, 2, 3)}
THETAS = {"pi/6": math.pi / 6, "pi/3": math.pi / 3}


def nrm(M):
    return float(np.linalg.norm(M))


def psi(var, n, k):
    return Rm[n[k]] if var == "V1" else Lm[n[k]]


def wurzeln(var, th, g, n):
    a = []
    for k in range(3):
        ph = 2 * math.pi * k / 3
        F0 = E[0] + math.cos(ph) * E[n[k]] + math.sin(ph) * E[n[k] + 8]
        F = expm(th * (G + g * psi(var, n, k))) @ F0
        a.append(F[0] + F[n[k]])
    return np.array(a)


def kenn(a):
    w = np.sort(np.abs(a)); m = w ** 2
    K = float(np.sum(m) / np.sum(w) ** 2)
    r1 = m[1] / m[0] if m[0] > 1e-300 else float("inf")
    r2 = m[2] / m[1] if m[1] > 1e-300 else float("inf")
    return K, r1, r2


# ------------------------------------------------------------------------------------------- Teil A
print("=== Teil A: Struktur von G_g = G + g Psi_k auf V_k = span(1, e8, n_k, e_(n_k+8)) ===")
n = LAGEN["(N)"]
for var in ("V1", "V2"):
    worst_as = 0.0; worst_inv = 0.0; rows = []
    for g in (0.3, 1.0, 4 / 3, 2.5):
        for k in range(3):
            Gg = G + g * psi(var, n, k)
            V = [0, 8, n[k], n[k] + 8]; rest = [i for i in range(N) if i not in V]
            worst_as = max(worst_as, nrm(Gg + Gg.T)); worst_inv = max(worst_inv, nrm(Gg[np.ix_(rest, V)]))
            ev = np.sort(np.abs(np.linalg.eigvals(Gg[np.ix_(V, V)]).imag))
            if k == 0:
                s = math.sqrt(1 + g * g) if var == "V1" else math.sqrt(0.25 + g * g)
                erw = sorted([abs(s - 0.5), abs(s - 0.5), s + 0.5, s + 0.5]) if var == "V1" else sorted([abs(s - 1), abs(s - 1), s + 1, s + 1])
                rows.append(f"g = {g:.4f}: Frequenzen {np.round(ev, 6)}, erwartet {np.round(erw, 6)}")
    print(f"{var} (Psi = {'R' if var == 'V1' else 'L'}(n_k)): schiefsymmetrisch (Rest {worst_as:.1e}), V_k fest (Kopplung nach aussen {worst_inv:.1e})")
    for r in rows:
        print("   " + r)
print("   V1: Frequenzen sqrt(1 + g^2) +- 1/2; V2: sqrt(1/4 + g^2) +- 1")
a0 = wurzeln("V1", math.pi / 6, 0.0, n); K0, r10, r20 = kenn(a0)
print(f"Kontrolle g = 0, theta = pi/6 (Im-Baum): Wurzeln {np.round(np.sort(np.abs(a0)), 6)}, K = {K0:.6f}")
ag = wurzeln("V1", math.pi / 6, 0.4, LAGEN["(G)"]); an = wurzeln("V1", math.pi / 6, 0.4, n)
print(f"Lage (G) gegen (N) bei g = 0.4: Abweichung der Wurzeln {nrm(np.sort(ag) - np.sort(an)):.1e}")

# ------------------------------------------------------------------------------------------- Teil B
print("\n=== Teil B: K(theta, g) an den festen Stellen ===")
GS = np.linspace(-5.0, 5.0, 20001)
tabK = {}
for var in ("V1", "V2"):
    for tl, th in THETAS.items():
        Ks = np.array([kenn(wurzeln(var, th, g, n))[0] for g in GS[::10]])
        tabK[(var, tl)] = Ks
        gg = GS[::10]
        line = f"{var}, theta = {tl}: K von {Ks.min():.4f} (g = {gg[Ks.argmin()]:+.3f}) bis {Ks.max():.4f} (g = {gg[Ks.argmax()]:+.3f}); K(g = 0) = {Ks[len(Ks) // 2]:.4f}"
        sols = {}
        for nm, (t1, t2, Kt) in ZIEL.items():
            d = Ks - Kt; idx = np.where(np.sign(d[:-1]) * np.sign(d[1:]) < 0)[0]
            ss = []
            for i in idx:
                try:
                    ss.append(brentq(lambda g: kenn(wurzeln(var, th, g, n))[0] - Kt, gg[i], gg[i + 1], xtol=1e-12))
                except ValueError:
                    pass
            sols[nm] = ss
        print(line)
        for nm, ss in sols.items():
            print(f"     K = K({nm}) = {ZIEL[nm][2]:.4f} bei g = {[round(s, 4) for s in ss] if ss else 'nie'}")

# ------------------------------------------------------------------------------------------- Teil C
print("\n=== Teil C: g an m3/m2 angepasst, m2/m1 vorhergesagt ===")


def loesungen(var, th, sgn, t2):
    gg = GS[GS > 0] if sgn > 0 else GS[GS < 0]
    f = np.array([math.log(max(kenn(wurzeln(var, th, g, n))[2], 1e-300)) - math.log(t2) if math.isfinite(kenn(wurzeln(var, th, g, n))[2]) else np.nan for g in gg[::5]])
    g5 = gg[::5]; out = []
    for i in range(len(f) - 1):
        if np.isfinite(f[i]) and np.isfinite(f[i + 1]) and f[i] * f[i + 1] < 0 and abs(f[i] - f[i + 1]) < 3.0:
            try:
                out.append(brentq(lambda g: math.log(kenn(wurzeln(var, th, g, n))[2]) - math.log(t2), g5[i], g5[i + 1], xtol=1e-12))
            except ValueError:
                pass
    return out


def hit(r, t):
    return math.isfinite(r) and r > 0 and abs(math.log(r / t)) <= math.log(2)


fass = []
for var in ("V1", "V2"):
    for tl, th in THETAS.items():
        for sgn in (1, -1):
            row = {}
            for nm, (t1, t2, Kt) in ZIEL.items():
                row[nm] = [(g, kenn(wurzeln(var, th, g, n))) for g in loesungen(var, th, sgn, t2)]
            fass.append((var, tl, sgn, row))
            print(f"{var}, theta = {tl}, g {'> 0' if sgn > 0 else '< 0'}:")
            for nm, lst in row.items():
                t1 = ZIEL[nm][0]
                if not lst:
                    print(f"   {nm}: m3/m2 = {ZIEL[nm][1]:.1f} wird nie erreicht"); continue
                for g, (K, r1, r2) in lst:
                    print(f"   {nm}: g = {g:+.5f}: m3/m2 = {r2:.1f} (angepasst), m2/m1 = {r1:.4g} (Ziel {t1:.1f}; Faktor {r1 / t1:.3g}) {'TREFFER' if hit(r1, t1) else ''}; K = {K:.4f} (Ziel {ZIEL[nm][2]:.4f})")


def doppel(shift_up=0, shift_down=0):
    cnt = 0; wo = []
    for var, tl, sgn, row in fass:
        for skala in ("PDG", "MZ"):
            u = any(hit(k[1], ZIEL[f"Up {skala}"][0] * 10.0 ** shift_up) for g, k in row[f"Up {skala}"])
            d = any(hit(k[1], ZIEL[f"Down {skala}"][0] * 10.0 ** shift_down) for g, k in row[f"Down {skala}"])
            if u and d:
                cnt += 1; wo.append((var, tl, sgn, skala))
    return cnt, wo


c0, wo = doppel()
einzel = sum(1 for var, tl, sgn, row in fass for nm, lst in row.items() if any(hit(k[1], ZIEL[nm][0]) for g, k in lst))
print(f"\nEinzeltreffer (ein Sektor, eine Skala, eine Fassung): {einzel} von {len(fass) * 4}")
print(f"Doppeltreffer (Up und Down in derselben Fassung und Skalenwahl): {c0} von {len(fass) * 2}" + (f": {wo}" if wo else ""))

# ------------------------------------------------------------------------------------------- Teil D
print("\n=== Teil D: Kontrolle mit verschobenen Zielen fuer m2/m1 ===")
tot = 0; nz = 0; einz_c = 0; nz1 = 0
for su, sd in itertools.product((-2, -1, 0, 1, 2), repeat=2):
    if (su, sd) == (0, 0):
        continue
    c, _ = doppel(su, sd); tot += c; nz += 1
for s in (-2, -1, 1, 2):
    nz1 += 1
    einz_c += sum(1 for var, tl, sgn, row in fass for nm, lst in row.items() if any(hit(k[1], ZIEL[nm][0] * 10.0 ** s) for g, k in lst))
print(f"Doppeltreffer an {nz} verschobenen Zielpaaren: {tot}, je Zielpaar {tot / nz:.3f} (echt: {c0})")
print(f"Einzeltreffer an {nz1} Verschiebungen: {einz_c}, je Verschiebung {einz_c / nz1:.2f} (echt: {einzel})")

# ------------------------------------------------------------------------------------------- Teil E
print("\n=== Teil E (Bericht): angepasste g gegen die feste Liste ===")
KAND = {"1/3": 1 / 3, "1/2": 0.5, "2/3": 2 / 3, "1/sqrt2": 1 / math.sqrt(2), "beta": BETA, "1": 1.0, "4/3": 4 / 3, "3/2": 1.5, "2": 2.0, "sqrt3/2": math.sqrt(3) / 2}
for var, tl, sgn, row in fass:
    for sek in ("Up", "Down"):
        a = [abs(g) for g, k in row[f"{sek} PDG"]]; b = [abs(g) for g, k in row[f"{sek} MZ"]]
        for x, y in zip(a, b):
            lo, hi = min(x, y), max(x, y)
            inn = [k for k, v in KAND.items() if lo <= v <= hi]
            print(f"  {var}, theta = {tl}, g {'> 0' if sgn > 0 else '< 0'}, {sek}: |g| zwischen {lo:.4f} und {hi:.4f} (PDG bis M_Z); Kandidaten darin: {inn if inn else 'keine'}")
