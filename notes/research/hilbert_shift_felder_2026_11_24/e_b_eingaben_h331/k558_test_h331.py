"""k558 (Test H331): E und B als zwei Eingaben. Erzeuger A = G + B X + i E Psi_k auf V_k = span(1, e8, n_k, e_(n_k+8)),
X = R(e8) oder L(e8), Psi_k = R(n_k) oder L(n_k). Vorab: Vorab_H331_E_B_Eingaben.md (Commit 76809506).
Sedenionen wie k552/k557; Massendaten wie k401. Aufruf aus diesem Ordner: python k558_test_h331.py > k558_out.txt
"""
import itertools
import math

import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq, root

N = 16


def conj(x):
    y = -x.copy(); y[0] = x[0]; return y


def mul(x, y):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])


E16 = np.eye(N)
Lm = [np.array([mul(E16[i], E16[k]) for k in range(N)]).T for i in range(N)]
Rm = [np.array([mul(E16[k], E16[i]) for k in range(N)]).T for i in range(N)]
G = -0.5 * Lm[8] - Rm[8]
NK = (1, 2, 4)
DATA = {
    "Up PDG":   np.array([2.16e-3, 1.2730, 172.4]),
    "Down PDG": np.array([4.70e-3, 93.5e-3, 4.183]),
    "Up MZ":    np.array([7.04e-6, 3.56e-3, 0.967]),
    "Down MZ":  np.array([1.54e-5, 3.06e-4, 1.630e-2]),
}
ZIEL = {nm: (m[1] / m[0], m[2] / m[1]) for nm, m in DATA.items()}
THETAS = {"pi/6": math.pi / 6, "pi/3": math.pi / 3}
FASS = [(x, p) for x in ("R8", "L8") for p in ("Rn", "Ln")]
LN2 = math.log(2)

BLK = []
for k in range(3):
    ix = [0, 8, NK[k], NK[k] + 8]
    rest = [i for i in range(N) if i not in ix]
    b = {"G": G[np.ix_(ix, ix)], "R8": Rm[8][np.ix_(ix, ix)], "L8": Lm[8][np.ix_(ix, ix)], "Rn": Rm[NK[k]][np.ix_(ix, ix)], "Ln": Lm[NK[k]][np.ix_(ix, ix)]}
    b["aus"] = max(float(np.linalg.norm(M[np.ix_(rest, ix)])) for M in (G, Rm[8], Lm[8], Rm[NK[k]], Lm[NK[k]]))
    ph = 2 * math.pi * k / 3
    b["F0"] = np.array([1.0, 0.0, math.cos(ph), math.sin(ph)], dtype=complex)
    BLK.append(b)


def logverh(fass, th, Ev, Bv):
    """log(m2/m1), log(m3/m2) fuer Felder Ev, Bv (gleich lange Arrays)."""
    Ev = np.atleast_1d(np.asarray(Ev, float)); Bv = np.atleast_1d(np.asarray(Bv, float))
    w = np.empty((len(Ev), 3))
    for k in range(3):
        b = BLK[k]
        A = b["G"][None] + Bv[:, None, None] * b[fass[0]][None] + 1j * Ev[:, None, None] * b[fass[1]][None]
        F = expm(th * A) @ b["F0"]
        w[:, k] = np.abs(F[:, 0] + F[:, 2])
    w.sort(axis=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        return 2 * np.log(w[:, 1] / w[:, 0]), 2 * np.log(w[:, 2] / w[:, 1]), w


def hit(lr, t):
    return np.isfinite(lr) and abs(lr - math.log(t)) <= LN2


# ------------------------------------------------------------------------------------------- Teil A
print("=== Teil A: Struktur und Kontrolle ===")
print(f"V_k bleibt fest (groesste Kopplung nach aussen): {max(b['aus'] for b in BLK):.1e}")
l1, l2, w = logverh(FASS[0], math.pi / 6, [0.0], [0.0])
print(f"E = B = 0, theta = pi/6: Wurzeln {np.round(w[0], 6)} (Im-Baum), K = {np.sum(w[0] ** 2) / np.sum(w[0]) ** 2:.6f}")
for fass in FASS:
    b = BLK[0]; A = b["G"] + 0.7 * b[fass[0]] + 1j * 0.4 * b[fass[1]]
    ev = np.linalg.eigvals(A)
    print(f"  Fassung X = {fass[0]}, Psi = {fass[1]}: Eigenwerte von A bei B = 0.7, E = 0.4: {np.round(np.sort_complex(ev), 5)}; "
          f"normerhaltend: {'ja' if np.allclose(A + A.conj().T, 0) else 'nein (Schub)'}")
_, _, w0 = logverh(("R8", "Rn"), math.pi / 6, [0.0, 0.0], [0.0, 0.5])
print(f"E = 0: B = 0.5 mit X = R8 gibt Wurzeln {np.round(w0[1], 5)}; G = -1/2 L8 - R8, also nur eine andere Rate laengs R8")

# ------------------------------------------------------------------------------------------- Teil B
print("\n=== Teil B: Erreichbarkeit mit zwei freien Zahlen (E, B), |E|, |B| <= 3, Raster 0.01 (zweiter Lauf; Suche wie im Nachtrag der Vorab-Notiz) ===")
gv = np.round(np.arange(-3.0, 3.0 + 1e-9, 0.01), 6)
EE, BB = np.meshgrid(gv, gv, indexing="ij")
KARTE = {}
for fass in FASS:
    for tl, th in THETAS.items():
        l1 = np.empty(EE.size); l2 = np.empty(EE.size)
        ev = EE.ravel(); bv = BB.ravel()
        for c0 in range(0, EE.size, 60000):
            a_, b_, _ = logverh(fass, th, ev[c0:c0 + 60000], bv[c0:c0 + 60000]); l1[c0:c0 + 60000] = a_; l2[c0:c0 + 60000] = b_
        KARTE[(fass, tl)] = (l1.reshape(EE.shape), l2.reshape(EE.shape))


def loesungen(fass, tl, t):
    """Start des Loesers in jeder Zelle, in der m3/m2 das Ziel kreuzt (keine Sprung-Sperre fuer m2/m1)."""
    th = THETAS[tl]
    L1, L2 = KARTE[(fass, tl)]
    d2 = L2 - math.log(t[1])
    c = np.stack([d2[:-1, :-1], d2[1:, :-1], d2[:-1, 1:], d2[1:, 1:]])
    cells = np.argwhere(np.all(np.isfinite(c), axis=0) & (c.min(axis=0) < 0) & (c.max(axis=0) > 0))
    sols = []

    def f(x):
        a, b, _ = logverh(fass, th, [x[0]], [x[1]])
        return [a[0] - math.log(t[0]), b[0] - math.log(t[1])]

    for i, j in cells:
        x0 = np.array([gv[i] + 0.005, gv[j] + 0.005])
        try:
            r = root(f, x0, method="hybr", tol=1e-12)
        except Exception:
            continue
        x = r.x
        if not np.all(np.isfinite(x)) or abs(x[0]) > 3 or abs(x[1]) > 3 or np.linalg.norm(x - x0) > 0.05:
            continue
        fx = f(x)
        if np.all(np.isfinite(fx)) and np.linalg.norm(fx) < 1e-8 and not any(np.linalg.norm(x - s_) < 1e-5 for s_ in sols):
            sols.append(x)
    return sols, len(cells)


SOL = {}
for fass in FASS:
    for tl in THETAS:
        line = []
        for nm, t in ZIEL.items():
            s, nc = loesungen(fass, tl, t); SOL[(fass, tl, nm)] = s
            line.append(f"{nm}: {len(s)} ({nc} Zellen)")
        print(f"X = {fass[0]}, Psi = {fass[1]}, theta = {tl}: Loesungen " + "; ".join(line))
k1 = False
for fass in FASS:
    for sk in ("PDG", "MZ"):
        u = any(SOL[(fass, tl, f"Up {sk}")] for tl in THETAS); d = any(SOL[(fass, tl, f"Down {sk}")] for tl in THETAS)
        if u and d:
            k1 = True
print(f"K1 (Up und Down je in derselben Kopplerfassung und Skalenwahl erreichbar): {'ja' if k1 else 'nein'}")
bsp = [(key, s[0]) for key, s in SOL.items() if s][:6]
for (fass, tl, nm), x in bsp:
    a, b, w = logverh(fass, THETAS[tl], [x[0]], [x[1]])
    print(f"  Beispiel {nm}, X = {fass[0]}, Psi = {fass[1]}, theta = {tl}: E = {x[0]:+.5f}, B = {x[1]:+.5f}: m2/m1 = {math.exp(a[0]):.2f}, m3/m2 = {math.exp(b[0]):.2f}, "
          f"K = {np.sum(w[0] ** 2) / np.sum(w[0]) ** 2:.4f}, E^2 - B^2 = {x[0] ** 2 - x[1] ** 2:+.4f}")

# ------------------------------------------------------------------------------------------- Teil C
print("\n=== Teil C (T1): Lichtfall E = sigma B, B an m3/m2 angepasst, m2/m1 vorhergesagt ===")
b1 = np.round(np.arange(-3.0, 3.0 + 1e-9, 0.0005), 6)
T1 = {}
for fass in FASS:
    for tl, th in THETAS.items():
        for sg in (1, -1):
            L1, L2, _ = logverh(fass, th, sg * b1, b1)
            for vz in (1, -1):
                sel = np.where(b1 > 0)[0] if vz > 0 else np.where(b1 < 0)[0]
                row = {}
                for nm, t in ZIEL.items():
                    d = L2[sel] - math.log(t[1]); bs = b1[sel]; lst = []
                    for i in range(len(d) - 1):
                        if np.isfinite(d[i]) and np.isfinite(d[i + 1]) and d[i] * d[i + 1] < 0 and abs(d[i] - d[i + 1]) < 3.0:
                            try:
                                x = brentq(lambda v: logverh(fass, th, [sg * v], [v])[1][0] - math.log(t[1]), bs[i], bs[i + 1], xtol=1e-13)
                            except ValueError:
                                continue
                            lst.append((x, logverh(fass, th, [sg * x], [x])[0][0]))
                    row[nm] = lst
                T1[(fass, tl, sg, vz)] = row


def t1_zaehle(su=0, sd=0, liste=False):
    dop = 0; einz = 0; wo = []
    for key, row in T1.items():
        for sk in ("PDG", "MZ"):
            u = [x for x, lr in row[f"Up {sk}"] if hit(lr, ZIEL[f"Up {sk}"][0] * 10.0 ** su)]
            d = [x for x, lr in row[f"Down {sk}"] if hit(lr, ZIEL[f"Down {sk}"][0] * 10.0 ** sd)]
            einz += (1 if u else 0) + (1 if d else 0)
            if u and d:
                dop += 1; wo.append((key, sk, u, d))
    return dop, einz, wo


nsol = sum(len(v) for row in T1.values() for v in row.values())
nie = sum(1 for row in T1.values() for v in row.values() if not v)
d0, e0, wo = t1_zaehle()
print(f"Fassungen: {len(T1)} (4 Koppler x 2 theta x sigma x Vorzeichen von B); angepasste Loesungen insgesamt {nsol}; (Fassung, Ziel) ohne Loesung: {nie} von {len(T1) * 4}")
print(f"Einzeltreffer: {e0} von {len(T1) * 4}; Doppeltreffer: {d0} von {len(T1) * 2}")
for key, sk, u, d in wo[:20]:
    fass, tl, sg, vz = key
    row = T1[key]
    print(f"  DOPPELTREFFER {sk}: X = {fass[0]}, Psi = {fass[1]}, theta = {tl}, E = {'+' if sg > 0 else '-'}B, B {'> 0' if vz > 0 else '< 0'}: "
          f"Up B = {[round(x, 5) for x in u]} (m2/m1 = {[round(math.exp(lr), 1) for x, lr in row[f'Up {sk}'] if x in u]}, Ziel {ZIEL[f'Up {sk}'][0]:.0f}); "
          f"Down B = {[round(x, 5) for x in d]} (m2/m1 = {[round(math.exp(lr), 1) for x, lr in row[f'Down {sk}'] if x in d]}, Ziel {ZIEL[f'Down {sk}'][0]:.1f})")
ct = 0; ce = 0; nz = 0
for su, sd in itertools.product((-2, -1, 0, 1, 2), repeat=2):
    if (su, sd) == (0, 0):
        continue
    a, b, _ = t1_zaehle(su, sd); ct += a; ce += b; nz += 1
print(f"Kontrolle T1: Doppeltreffer an {nz} verschobenen Zielpaaren: {ct}, je Zielpaar {ct / nz:.3f} (echt: {d0}); Einzeltreffer je Zielpaar {ce / nz:.2f} (echt: {e0})")

# ------------------------------------------------------------------------------------------- Teil D
print("\n=== Teil D (T2): (E, B) an Up angepasst, Down aus der Abbildung R ===")
REL = {"(B, E) [J_B]": lambda e, b: (b, e), "(-B, E) [Dualitaet 90 Grad]": lambda e, b: (-b, e), "(E, -B) [Konjugation]": lambda e, b: (e, -b),
       "(-E, -B)": lambda e, b: (-e, -b)}
PRED = []
for fass in FASS:
    for tlu in THETAS:
        for sk in ("PDG", "MZ"):
            for x in SOL[(fass, tlu, f"Up {sk}")]:
                for rn, rf in REL.items():
                    e2, b2 = rf(x[0], x[1])
                    for tld, thd in THETAS.items():
                        a, b, _ = logverh(fass, thd, [e2], [b2])
                        PRED.append((fass, tlu, tld, sk, rn, x, a[0], b[0]))
print(f"Loesungen fuer Up: {sum(len(SOL[(f, t, 'Up ' + s)]) for f in FASS for t in THETAS for s in ('PDG', 'MZ'))}; Vorhersagen fuer Down: {len(PRED)}")


def t2_zaehle(s1=0, s2=0):
    out = []
    for p in PRED:
        t = ZIEL[f"Down {p[3]}"]
        if hit(p[6], t[0] * 10.0 ** s1) and hit(p[7], t[1] * 10.0 ** s2):
            out.append(p)
    return out


h2 = t2_zaehle()
print(f"Treffer (beide Verhaeltnisse von Down je auf Faktor 2): {len(h2)}")
for p in h2[:20]:
    t = ZIEL[f"Down {p[3]}"]
    print(f"  TREFFER {p[3]}: X = {p[0][0]}, Psi = {p[0][1]}, theta_Up = {p[1]}, theta_Down = {p[2]}, R = {p[4]}: Up (E, B) = ({p[5][0]:+.5f}, {p[5][1]:+.5f}); "
          f"Down m2/m1 = {math.exp(p[6]):.1f} (Ziel {t[0]:.1f}), m3/m2 = {math.exp(p[7]):.1f} (Ziel {t[1]:.1f})")
einz2 = sum(1 for p in PRED if hit(p[6], ZIEL[f"Down {p[3]}"][0])) , sum(1 for p in PRED if hit(p[7], ZIEL[f"Down {p[3]}"][1]))
print(f"nur m2/m1 getroffen: {einz2[0]}; nur m3/m2 getroffen: {einz2[1]} (von {len(PRED)})")
if PRED:
    dist = sorted(PRED, key=lambda p: math.hypot((p[6] - math.log(ZIEL[f'Down {p[3]}'][0])) if np.isfinite(p[6]) else 99, (p[7] - math.log(ZIEL[f'Down {p[3]}'][1])) if np.isfinite(p[7]) else 99))
    p = dist[0]; t = ZIEL[f"Down {p[3]}"]
    print(f"naechste Vorhersage: {p[3]}, X = {p[0][0]}, Psi = {p[0][1]}, theta_Up = {p[1]}, theta_Down = {p[2]}, R = {p[4]}: m2/m1 = {math.exp(p[6]):.2f} (Ziel {t[0]:.1f}), m3/m2 = {math.exp(p[7]):.2f} (Ziel {t[1]:.1f})")

# ------------------------------------------------------------------------------------------- Teil E
print("\n=== Teil E: Kontrolle T2 mit verschobenen Zielen fuer Down ===")
tot = 0; nz = 0
for s1, s2 in itertools.product((-2, -1, 0, 1, 2), repeat=2):
    if (s1, s2) == (0, 0):
        continue
    tot += len(t2_zaehle(s1, s2)); nz += 1
print(f"Treffer an {nz} verschobenen Zielen: {tot}, je Ziel {tot / nz:.3f} (echt: {len(h2)})")
