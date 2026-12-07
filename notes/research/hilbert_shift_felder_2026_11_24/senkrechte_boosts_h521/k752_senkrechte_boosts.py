"""k752: H521, Zaehlregeln als Frames mit senkrechten Boosts (Vorab_H521.md, Commit 8fbfbbff).

Teil A: Kugel der Feldzustaende (r70) unter beliebigen Boosts des Feldes von R (E || B entlang z, |E| = |B|).
Teil B: Katalog von elf Zaehlregeln gegen Stufen senkrechter Schuebe.
"""
import itertools
import numpy as np
from mpmath import mp, mpf, exp, sqrt, findroot, pi, nsum, inf, log

mp.dps = 30
BETA = 0.5494056
ETA = float(np.arctanh(BETA))
TOL = 8.5e-4
rng = np.random.default_rng(752)


def boost(v):
    v = np.asarray(v, float); b2 = v @ v
    if b2 == 0:
        return np.eye(4)
    g = 1 / np.sqrt(1 - b2)
    L = np.eye(4); L[0, 0] = g; L[0, 1:] = L[1:, 0] = -g * v
    L[1:, 1:] += (g - 1) * np.outer(v, v) / b2
    return L


def ftensor(E, B):
    F = np.zeros((4, 4))
    F[0, 1:] = -E; F[1:, 0] = E
    F[1, 2], F[1, 3], F[2, 3] = -B[2], B[1], -B[0]
    F[2, 1], F[3, 1], F[3, 2] = B[2], -B[1], B[0]
    return F


def fields(F):
    E = F[1:, 0]; B = np.array([-F[2, 3], F[1, 3], -F[1, 2]])
    return E, B


def state(L):
    E, B = fields(L @ F0 @ L.T)
    u = (E @ E + B @ B) / 2
    return (E @ E - B @ B) / (2 * u), E @ B / u, np.linalg.norm(np.cross(E, B)) / u, u


F0 = ftensor(np.array([0, 0, 1.0]), np.array([0, 0, 1.0]))
x, y, z = np.eye(3)
print("== Teil A: Feld von R (E || B entlang z, |E| = |B|), u_R = 1")
print("Kontrolle: Schub eta_sym entlang x:", "b_S %.3e  b_C %.9f  b_3 %.9f  u %.9f" % state(boost(np.tanh(ETA) * x)),
      " 1/gamma_L = %.9f" % (1 / np.cosh(2 * ETA)))
rA1 = rA2 = rA2rel = rN = 0
for _ in range(2000):
    v = rng.normal(size=3); v *= rng.uniform(0, 0.99) / np.linalg.norm(v)
    w = rng.normal(size=3); w *= rng.uniform(0, 0.99) / np.linalg.norm(w)
    L = boost(w) @ boost(v)                      # zwei beliebige Boosts nacheinander (enthaelt eine Wigner-Drehung)
    bS, bC, b3, u = state(L)
    U = L @ np.array([1.0, 0, 0, 0])             # Vierergeschwindigkeit von R im neuen Frame; Gamma quer zum Feld:
    Linv = np.linalg.inv(L); uobs = Linv @ np.array([1.0, 0, 0, 0])   # Beobachter in Koordinaten von R
    G2 = 1 + uobs[1] ** 2 + uobs[2] ** 2         # Gamma_quer^2 = 1 + (u_x^2 + u_y^2)
    rA1 = max(rA1, abs(bS)); rA2 = max(rA2, abs(u - (2 * G2 - 1)), abs(1 / bC - (2 * G2 - 1)) / (2 * G2 - 1))
    rA2rel = max(rA2rel, abs(u / (2 * G2 - 1) - 1))
    rN = max(rN, abs(bS ** 2 + bC ** 2 + b3 ** 2 - 1))
print(f"A1: groesstes |b_S| ueber 2000 Doppel-Boosts = {rA1:.2e}; Norm-Rest = {rN:.2e}")
print(f"A2: groesster Rest von u/u_R = 1/b_C = 2 Gamma_quer^2 - 1 = {rA2:.2e} (absolut, u bis ~1e4); relativ {rA2rel:.2e}")
print("A2: Schub 1,3 entlang z:", "b_S %.3e  b_C %.12f  b_3 %.3e  u %.12f" % state(boost(np.tanh(1.3) * z)))
rA3 = 0
for a, b in ((0.3, 0.8), (ETA, ETA), (1.1, 0.2), (0.7, 1.4)):
    bS, bC, b3, u = state(boost(np.tanh(b) * y) @ boost(np.tanh(a) * x))
    G = np.cosh(a) * np.cosh(b)
    rA3 = max(rA3, abs(u - (2 * G * G - 1)))
    print(f"A3: a={a:.4f} (x), b={b:.4f} (y): u = {u:.9f}, 2 (cosh a cosh b)^2 - 1 = {2*G*G-1:.9f}, cosh 2a cosh 2b = {np.cosh(2*a)*np.cosh(2*b):.9f}")
print(f"A3: groesster Rest = {rA3:.2e}")
ux = np.linalg.inv(boost(np.tanh(ETA) * x)) @ np.array([1.0, 0, 0, 0])
uy = np.linalg.inv(boost(np.tanh(ETA) * y)) @ np.array([1.0, 0, 0, 0])
eta_m = np.diag([1.0, -1, -1, -1])
sx, sy = state(boost(np.tanh(ETA) * x)), state(boost(np.tanh(ETA) * y))
print(f"A4: M_x und M_y: Lorentz-Faktor gegeneinander = {ux @ eta_m @ uy:.9f}, cosh^2 eta_sym = {np.cosh(ETA)**2:.9f};"
      f" Abstand der Punkte auf der Kugel = {np.linalg.norm(np.array(sx[:3]) - np.array(sy[:3])):.2e}")

print("\n== Teil B: Katalog")
cas = lambda j: sqrt(j * (j + 1)); lin = lambda j: j + mpf(1) / 2


def gam(area, weight, spins):
    if spins == "one":
        f = lambda g: weight(mpf(1) / 2) * exp(-2 * pi * g * area(mpf(1) / 2)) - 1
    elif spins == "all":
        f = lambda g: nsum(lambda n: weight(n / 2) * exp(-2 * pi * g * area(n / 2)), [1, inf]) - 1
    elif spins == "half":
        f = lambda g: nsum(lambda n: weight(n + mpf(1) / 2) * exp(-2 * pi * g * area(n + mpf(1) / 2)), [0, inf]) - 1
    else:
        f = lambda g: nsum(lambda n: weight(n) * exp(-2 * pi * g * area(n)), [1, inf]) - 1
    return float(findroot(f, (mpf("0.05"), mpf("0.6")), solver="anderson"))


two = lambda j: 2
K = {"ABCK": gam(cas, two, "one"), "S1": gam(cas, lambda j: 1, "all"), "S2=DL": gam(cas, two, "all"),
     "S3": gam(cas, lambda j: 2 * j + 1, "all"), "E1": gam(lin, lambda j: 1, "all"), "E2": gam(lin, two, "all"),
     "E3": gam(lin, lambda j: 2 * j + 1, "all"), "KrS": gam(cas, two, "half"), "KrE": gam(lin, two, "half"),
     "GzS": gam(cas, two, "int"), "GzE": gam(lin, two, "int")}
for k, v in sorted(K.items(), key=lambda kv: kv[1]):
    print(f"  {k:6s} {v:.9f}")
gL = K["S2=DL"] / K["ABCK"]
print(f"Kontrolle: gamma_L = {gL:.9f}, Kramers = {K['KrS']:.6f}, ln3/(2 pi) = {float(log(3)/(2*pi)):.9f}")
names = list(K)
near = lambda r, t: abs(r / t - 1) <= TOL

print("\nB1: Stufen n = 1, 2, 3 senkrechter Schuebe eta_sym")
Gn = [np.cosh(ETA) ** n for n in (1, 2, 3)]
for law, steps in (("gamma ~ Gamma", Gn), ("gamma ~ u = 2 Gamma^2 - 1", [2 * g * g - 1 for g in Gn])):
    print(f"  Gesetz {law}: Stufen " + ", ".join(f"{s:.5f}" for s in steps))
    best = 0
    for base in names:
        hits = [(n + 1, o) for n, s in enumerate(steps) for o in names if near(K[o] / K[base], s)]
        lev = len({h[0] for h in hits}); best = max(best, lev)
        if hits:
            print(f"    Basis {base}: Treffer {hits}")
    cl = min(((abs(K[o] / K[b] / s - 1), b, o, n + 1) for b in names for o in names if o != b for n, s in enumerate(steps)))
    print(f"    meiste belegte Stufen ueber einer Basis: {best} (noetig 2); naechstes Einzelverhaeltnis: {cl[2]}/{cl[1]} zu Stufe {cl[3]}, Abweichung {cl[0]:.2e}")

print("\nB2: gleiche senkrechte Schritte zwischen ABCK und DL")
for m in (2, 3):
    for i in range(1, m):
        t = K["ABCK"] * gL ** (i / m)
        d, o = min((abs(K[o] / t - 1), o) for o in names)
        print(f"  m={m}, Zwischenwert {i}: {t:.6f}; naechste Regel {o} ({K[o]:.6f}), Abweichung {d:.2e}  {'TREFFER' if d <= TOL else 'kein Treffer'}")

print("\nB3 (nicht blind, nur Bericht): Paare gegen Ziele")
targets = {"sqrt gamma_L": gL ** 0.5, "gamma_L^(1/3)": gL ** (1 / 3), "cosh eta_sym": np.cosh(ETA), "cosh^2 eta_sym": np.cosh(ETA) ** 2}
pairs = [(a, b, max(K[a], K[b]) / min(K[a], K[b])) for a, b in itertools.combinations(names, 2)]
for tn, t in targets.items():
    d, a, b, r = min((abs(r / t - 1), a, b, r) for a, b, r in pairs)
    print(f"  {tn:15s} = {t:.6f}: naechstes Paar {a}/{b} = {r:.6f}, Abweichung {d:.2e}  {'im Fenster' if d <= TOL else 'ausserhalb'}")
lr = [np.log(r) for _, _, r in pairs]
exp_hits = len(pairs) * len(targets) * 2 * TOL / (max(lr) - min(lr))
print(f"  Paare {len(pairs)}, Ziele {len(targets)}, Bereich ln r = [{min(lr):.3f}, {max(lr):.3f}]: Zufallserwartung {exp_hits:.2f} Treffer")
