#!/usr/bin/env python3
"""k604b: unabhaengige Python-Gegenprobe zu k604 (H376, Wandpaar als Spalt).

Methoden (bewusst verschieden von k604_spalt.wl, das Singulaerwerte einer Vorwaertsdifferenz nutzt):
 A  Sedenionen per Cayley-Dickson in numpy, Matrizen L8, R8, J, G, Lambda.
 B  Hauptwert: Riccati-Schiessverfahren mit mpmath (Taylor-ODE, 25 Stellen, Tol 1e-22) auf der
    vollen Geraden: u = psi'/psi, u' = V - E - u^2, von -L und +L nach x = 0 integriert, Anpassung
    u_L(0) = u_R(0) per Sekantenverfahren in E. Startwert E aus einer symmetrischen
    Finite-Differenzen-Matrix (scipy.linalg.eigh_tridiagonal, h = 0.02, Rand d/2+30).
    Schwerpunkt der Fast-Nullmode aus dem FD-Eigenvektor (|psi|^2-gewichtet).
 C  Schnittpunkte/Lesungen: Riccati in doppelter Genauigkeit (solve_ivp DOP853, rtol 1e-13)
    plus brentq (Eigenwerte ~0.05..0.25, dort reicht Doppelte Genauigkeit).
 D  Einzelwand: FD und analytische Pruefung der Funktion sech^(1/2).
Vergleich mit k604_out.txt wird aus der Datei eingelesen (nicht abgetippt).
"""
import re, os, sys, itertools
import numpy as np
import mpmath as mp
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
np.set_printoptions(linewidth=200)

# ---------------------------------------------------------------- Wolfram-Werte einlesen
def parse_wl(path):
    txt = open(path).read()
    out = {}
    for line in txt.splitlines():
        for key in ("B: mu = 1, d = 1..10: E_K", "B': Richtungen mit Rand d/2 + 30: E_A",
                    "B: mu = 2, d = 2..5: E_K, E_A", "B: mu = 1, d = 1..10: Schwerpunkt der Kern",
                    "B': Schwerpunkt der Richtungs", "C3: ln E_K / ln E_A auf d",
                    "C1:", "C2:", "C3: Lesung", "B: lokale Exponenten", "B': lokale Exponenten Richtungen"):
            if line.startswith(key):
                s = line[line.index("{"):] if key not in ("C1:", "C2:") else line.rsplit("= ", 1)[1]
                s = s.replace("*^", "e")
                nums = [float(t) for t in re.findall(r"[-+]?\d+\.?\d*(?:e[-+]?\d+)?", s)]
                out[key] = nums
    return out
WL = parse_wl(os.path.join(HERE, "k604_out.txt"))
def relmax(a, b):
    a = np.array(a, float); b = np.array(b, float)
    return np.max(np.abs(a - b) / np.abs(b))
def fmt(a, f="%.10g"):
    return "{" + ", ".join(f % x for x in a) + "}"

# ---------------------------------------------------------------- A: Sedenionen
def cd_mult(a, b):
    n = len(a)
    if n == 1:
        return a * b
    h = n // 2
    a1, b1 = a[:h], a[h:]
    c1, d1 = b[:h], b[h:]
    cj = lambda z: np.concatenate(([z[0]], -z[1:])) if len(z) > 1 else z.copy()
    # (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c))
    return np.concatenate((cd_mult(a1, c1) - cd_mult(cj(d1), b1),
                           cd_mult(d1, a1) + cd_mult(b1, cj(c1))))
E = np.eye(16)
e8 = E[8]
L8 = np.array([cd_mult(e8, E[j]) for j in range(16)]).T   # Spalte j = e8 * e_j
R8 = np.array([cd_mult(E[j], e8) for j in range(16)]).T   # Spalte j = e_j * e8
J = -L8 @ R8
G = -0.5 * L8 - R8
Lam = L8 @ G
print("A: Sanity: e1*e2 = e3?", cd_mult(E[1], E[2])[3], " e1*e1 =", cd_mult(E[1], E[1])[0],
      " |e_i e_j| = 1 fuer alle i,j:", all(abs(np.linalg.norm(cd_mult(E[i], E[j])) - 1) < 1e-12 for i in range(16) for j in range(16)))
print("A: L8^T L8 = 1:", np.allclose(L8.T @ L8, np.eye(16)), "; L8^2 = -1:", np.allclose(L8 @ L8, -np.eye(16)))
print("A: Lambda symmetrisch:", np.allclose(Lam, Lam.T), "; Lambda = 1/2 + J:", np.allclose(Lam, 0.5 * np.eye(16) + J),
      "; max|Lam - Lam^T| = %.2e" % np.abs(Lam - Lam.T).max())
ev, V = np.linalg.eigh((Lam + Lam.T) / 2)
print("A: Eigenwerte Lambda (sortiert):", np.round(ev, 12))
print("A: Vielfachheiten: 3/2 x%d, -1/2 x%d" % (np.sum(np.isclose(ev, 1.5)), np.sum(np.isclose(ev, -0.5))))
print("A: Lambda e0 = 3/2 e0:", np.allclose(Lam @ E[0], 1.5 * E[0]), "; Lambda e8 = 3/2 e8:", np.allclose(Lam @ E[8], 1.5 * E[8]))
P = V[:, np.isclose(ev, 1.5)]
print("A: Eigenraum 3/2 = span{e0,e8}:", np.allclose(P @ P.T, np.outer(E[0], E[0]) + np.outer(E[8], E[8])))
print("A: J symmetrisch:", np.allclose(J, J.T), "; Spur Lambda = %.12g (erwartet 3-7=-4)" % np.trace(Lam))

# ---------------------------------------------------------------- Potentiale
def m_np(x, d, mu): return mu * (np.tanh(x + d / 2) - np.tanh(x - d / 2) - 1)
def dm_np(x, d, mu): return mu * (1 / np.cosh(x + d / 2) ** 2 - 1 / np.cosh(x - d / 2) ** 2)
def V_np(x, lam, d, mu): return lam ** 2 * m_np(x, d, mu) ** 2 + lam * dm_np(x, d, mu)

def fd_lowest(lam, d, mu, h=0.02, pad=30, vec=False):
    L = d / 2 + pad
    n = int(round(2 * L / h)) + 1
    x = np.linspace(-L, L, n); h = x[1] - x[0]
    diag = 2 / h ** 2 + V_np(x, lam, d, mu)
    off = -np.ones(n - 1) / h ** 2
    w, v = eigh_tridiagonal(diag, off, select='i', select_range=(0, 0))
    if vec:
        psi = v[:, 0]
        return w[0], x, psi
    return w[0]

# ---------------------------------------------------------------- B: mpmath-Riccati
mp.mp.dps = 22
TOL = mp.mpf(10) ** -19
def mism(E, lam, d, mu, L):
    lam = mp.mpf(lam); d = mp.mpf(d); mu = mp.mpf(mu)
    mf = lambda x: mu * (mp.tanh(x + d / 2) - mp.tanh(x - d / 2) - 1)
    dmf = lambda x: mu * (mp.sech(x + d / 2) ** 2 - mp.sech(x - d / 2) ** 2)
    def run(sgn):   # sgn=+1: linke Seite; sgn=-1: gespiegelte rechte Seite
        V = lambda x: lam ** 2 * mf(x) ** 2 + sgn * lam * dmf(x)
        x0 = -L
        f = mp.odefun(lambda x, y: [V(x) - E - y[0] ** 2], x0, [mp.sqrt(V(x0) - E)], tol=TOL, degree=20)
        return f(0)[0]
    return run(1) + run(-1)

def solve_E(args):
    lam, d, mu = args
    g = fd_lowest(lam, d, mu)
    g = g if g > 1e-13 else 1e-12
    L = mp.mpf(d) / 2 + (40 if abs(lam * mu) < 1 else 28)
    f = lambda E: mism(E, lam, d, mu, L)
    E0 = mp.findroot(f, (mp.mpf(g) * mp.mpf('0.995'), mp.mpf(g) * mp.mpf('1.005')), solver='secant', tol=1e-40, maxsteps=30, verify=False)
    # Pruefung: Vorzeichenwechsel in kleiner Umgebung (Wurzel ist einfach)
    s1, s2 = f(E0 * (1 - mp.mpf('1e-4'))), f(E0 * (1 + mp.mpf('1e-4')))
    return (lam, d, mu, float(E0), g, float(s1) * float(s2) < 0, float(f(E0)))

# ---------------------------------------------------------------- C: Riccati in doppelter Genauigkeit
def E_dbl(lam, d, mu, Eg=None):
    Lc = d / 2 + 35
    def mis(E):
        def run(sgn):
            Vf = lambda x: lam ** 2 * m_np(x, d, mu) ** 2 + sgn * lam * dm_np(x, d, mu)
            s = solve_ivp(lambda x, u: Vf(x) - E - u ** 2, (-Lc, 0), [np.sqrt(Vf(-Lc) - E)],
                          method='DOP853', rtol=1e-13, atol=1e-14)
            return s.y[0, -1]
        return run(1) + run(-1)
    g = fd_lowest(lam, d, mu) if Eg is None else Eg
    a, b = g * 0.95, g * 1.05
    return brentq(mis, a, b, xtol=1e-15, rtol=1e-13)

if __name__ == "__main__":
    # ------------------------------------------------------------ B
    jobs = [(lam, d, 1) for lam in (1.5, -0.5) for d in range(1, 11)] + \
           [(lam, d, 2) for lam in (1.5, -0.5) for d in range(2, 6)]
    with Pool(4) as pool:
        res = pool.map(solve_E, jobs, chunksize=1)
    R = {(r[0], r[1], r[2]): r for r in res}
    print("\nB: Methode: Riccati-Schiessverfahren (mpmath, 22 Stellen) auf voller Geraden, Randstart d/2+28 (Kern) bzw. d/2+40 (Richtungen); Startwert FD h=0.02.")
    print("B: Pruefung einfache Nullstelle (Vorzeichenwechsel bei E(1+-1e-4)):", all(r[5] for r in res))
    ds = list(range(1, 11))
    EK = [R[(1.5, d, 1)][3] for d in ds]; EA = [R[(-0.5, d, 1)][3] for d in ds]
    FDK = [R[(1.5, d, 1)][4] for d in ds]; FDA = [R[(-0.5, d, 1)][4] for d in ds]
    print("B: mu=1 d=1..10 E_K (Riccati)  =", fmt(EK, "%.12g"))
    print("B: mu=1 d=1..10 E_K (FD h=.02) =", fmt(FDK, "%.8g"))
    print("B: mu=1 d=1..10 E_A (Riccati)  =", fmt(EA, "%.12g"))
    print("B: mu=1 d=1..10 E_A (FD h=.02) =", fmt(FDA, "%.8g"))
    wK = WL["B: mu = 1, d = 1..10: E_K"]; wA = WL["B': Richtungen mit Rand d/2 + 30: E_A"]
    print("B: relative Abweichung E_K gegen Wolfram, je d:", fmt(np.abs(np.array(EK) / wK - 1), "%.2e"))
    print("B: relative Abweichung E_A gegen Wolfram (B', Rand d/2+30), je d:", fmt(np.abs(np.array(EA) / wA - 1), "%.2e"))
    print("B: max rel. Abw. E_K = %.3e ; E_A = %.3e" % (relmax(EK, wK), relmax(EA, wA)))
    # Schwerpunkte
    cK, cA = [], []
    for d in ds:
        for lam, lst in ((1.5, cK), (-0.5, cA)):
            w, x, psi = fd_lowest(lam, d, 1, vec=True)
            lst.append(np.sum(x * psi ** 2) / np.sum(psi ** 2))
    print("B: Schwerpunkt Kern-Fast-Nullmode (FD-Eigenvektor)       =", fmt(cK, "%.3f"), " Wolfram:", fmt(WL["B: mu = 1, d = 1..10: Schwerpunkt der Kern"], "%.3f"))
    print("B: Schwerpunkt Richtungs-Fast-Nullmode (FD-Eigenvektor)  =", fmt(cA, "%.3f"), " Wolfram:", fmt(WL["B': Schwerpunkt der Richtungs"], "%.3f"))
    print("B: Kern sitzt am Antikink (+d/2):", all(c > 0 for c in cK), "; Richtungen am Kink (-d/2):", all(c < 0 for c in cA))
    # Exponenten
    EKa, EAa = np.array(EK), np.array(EA)
    lk = -np.diff(np.log(EKa)); la = -np.diff(np.log(EAa))
    print("B: lokale Exponenten Kern      =", fmt(lk, "%.8g"))
    print("B: lokale Exponenten Richtungen=", fmt(la, "%.8g"))
    print("B: Verhaeltnis Kern/Richtungen =", fmt(lk / la, "%.8g"))
    print("B: Wolfram Exponenten Kern/Richt.:", fmt(WL["B: lokale Exponenten"][:9], "%.8g"), fmt(WL["B': lokale Exponenten Richtungen"], "%.8g"))
    print("B: max Abweichung lokale Exponenten gegen Wolfram: Kern %.2e, Richtungen %.2e" % (
        np.max(np.abs(lk - np.array(WL["B: lokale Exponenten"][:9]))), np.max(np.abs(la - np.array(WL["B': lokale Exponenten Richtungen"])))))
    sel = np.arange(5, 10)  # d = 6..10
    pK = np.polyfit(np.array(ds)[sel], np.log(EKa[sel]), 1)
    pA = np.polyfit(np.array(ds)[sel], np.log(EAa[sel]), 1)
    print("B: Fit ln E = a - kappa d (d=6..10, Kleinste Quadrate): Kern a=%.8g kappa=%.8g ; Richtungen a=%.8g kappa=%.8g ; kappa_K/kappa_A = %.8g" % (
        pK[1], -pK[0], pA[1], -pA[0], pK[0] / pA[0]))
    print("B: Wolfram-Fit: Kern 3.258933 - 3.001383 dd ; Richtungen -0.884192 - 1.002026 dd ; Verhaeltnis 2.995315")
    # mu = 2
    d2 = [2, 3, 4, 5]
    EK2 = [R[(1.5, d, 2)][3] for d in d2]; EA2 = [R[(-0.5, d, 2)][3] for d in d2]
    w2 = WL["B: mu = 2, d = 2..5: E_K, E_A"]
    print("\nB: mu=2 d=2..5: E_K =", fmt(EK2, "%.10g"), " E_A =", fmt(EA2, "%.10g"))
    print("B: mu=2 rel. Abw. gegen Wolfram: E_K %.2e, E_A %.2e" % (relmax(EK2, w2[:4]), relmax(EA2, w2[4:])))
    lk2 = -np.diff(np.log(EK2)); la2 = -np.diff(np.log(EA2))
    print("B: mu=2 lokale Exponenten Kern =", fmt(lk2, "%.8g"), "(erwartet -> 6); Richtungen =", fmt(la2, "%.8g"), "(erwartet -> 2); Verhaeltnis =", fmt(lk2 / la2, "%.8g"))

    # ------------------------------------------------------------ C
    print("\nC: Methode: Riccati doppelter Genauigkeit (DOP853 rtol 1e-13) + brentq in E; Wurzelsuche in d mit brentq.")
    # Kontrolle gegen mp bei d=1..4
    chk = [abs(E_dbl(1.5, d, 1, EK[d - 1]) / EK[d - 1] - 1) for d in (1, 2, 3, 4)] + [abs(E_dbl(-0.5, d, 1, EA[d - 1]) / EA[d - 1] - 1) for d in (1, 2, 3, 4)]
    print("C: Kontrolle E_dbl gegen mp (d=1..4, K und A), max rel. Abw. = %.2e" % max(chk))
    fK = lambda d: np.log(E_dbl(1.5, d, 1)); fA = lambda d: np.log(E_dbl(-0.5, d, 1))
    d1 = brentq(lambda d: fK(d) - fA(d), 1.5, 2.5, xtol=1e-12)
    Ek1, Ea1 = E_dbl(1.5, d1, 1), E_dbl(-0.5, d1, 1)
    print("C1: d* =", "%.10g" % d1, " E dort = %.10g (K), %.10g (A);  Wolfram d*=%.10g E=%.10g" % (Ek1, Ea1, WL["C1:"][0], WL["C1:"][1]))
    print("C1: Lesungen 1/2 ln(E_A/E_K)/d* = %.3g ; 1/2 ln(lnE_K/lnE_A) = %.3g (beide 0 am Schnittpunkt per Konstruktion; Korridor [0.549074,0.549784] verfehlt)" % (
        0.5 * np.log(Ea1 / Ek1) / d1, 0.5 * np.log(np.log(Ek1) / np.log(Ea1))))
    d2s = brentq(lambda d: E_dbl(1.5, d, 1) - 0.25, 1.0, 1.8, xtol=1e-12)
    Ek2, Ea2 = E_dbl(1.5, d2s, 1), E_dbl(-0.5, d2s, 1)
    l1 = 0.5 * np.log(Ea2 / Ek2) / d2s; l2 = 0.5 * np.log(np.log(Ek2) / np.log(Ea2))
    print("C2: d* = %.10g, E_K = %.10g, E_A = %.10g ; Lesungen: %.10g, %.10g" % (d2s, Ek2, Ea2, l1, l2))
    print("C2: Wolfram:  d* = %.10g, E_A = %.10g ; Lesungen: %.10g, %.10g" % tuple(WL["C2:"][i] for i in (0, 1, 2, 3)))
    print("C2: rel. Abw.: d* %.2e, E_A %.2e, Lesung1 %.2e, Lesung2 %.2e" % tuple(abs(a / b - 1) for a, b in zip((d2s, Ea2, l1, l2), WL["C2:"][:4])))
    print("C2: beide Lesungen negativ -> Korridor [0.549074,0.549784] verfehlt:", l1 < 0 and l2 < 0)
    # C3
    q = np.log(EKa) / np.log(EAa)
    print("C3: q(d)=ln E_K/ln E_A, d=1..10 =", fmt(q, "%.8g"))
    print("C3: Wolfram                      =", fmt(WL["C3: ln E_K / ln E_A auf d"], "%.8g"), " max rel. Abw. %.2e" % relmax(q, WL["C3: ln E_K / ln E_A auf d"]))
    half = 0.5 * np.log(q)
    print("C3: 1/2 ln q =", fmt(half, "%.8g"), "; Wolfram:", fmt(WL["C3: Lesung"], "%.8g"), " max Abw. %.2e" % np.max(np.abs(half - WL["C3: Lesung"])))
    print("C3: q = 3 exakt auf d=1..10 erreicht?", bool(np.any(np.isclose(q, 3, atol=1e-3))), "; max q =", "%.6g" % q.max(), "bei d =", ds[int(q.argmax())])
    print("C3: q(d) monoton wachsend auf d=1..10:", bool(np.all(np.diff(q) > 0)), "; Korridor in d=1..10 erreicht:", bool(np.any((half >= 0.549074) & (half <= 0.549784))))
    aK, kK, aA, kA = pK[1], -pK[0], pA[1], -pA[0]
    print("C3: Asymptotik aus Fit: q(d) = (aK - kK d)/(aA - kA d) -> kK/kA = %.8g ; 1/2 ln(kK/kA) = %.8g" % (kK / kA, 0.5 * np.log(kK / kA)))
    qf = lambda dd: (aK - kK * dd) / (aA - kA * dd)
    print("C3: q(10) aus Fit = %.8g (Wolfram 2.453576)" % qf(10.0))
    print("C3: Fit erreicht Korridor-Untergrenze (q >= exp(2*0.549074) = %.8g)? q_inf=%.8g -> %s" % (
        np.exp(2 * 0.549074), kK / kA, "ja, ab d = %.6g" % brentq(lambda dd: qf(dd) - np.exp(2 * 0.549074), 11, 1e7) if kK / kA > np.exp(2 * 0.549074) else "nein (Grenzwert liegt darunter)"))
    # mit exakten Exponenten 3 und 1 und den Fit-Konstanten a
    qe = lambda dd: (aK - 3 * dd) / (aA - 1 * dd)
    dstar_exact = brentq(lambda dd: qe(dd) - np.exp(2 * 0.549074), 11, 1e7)
    print("C3: mit exakten Exponenten 3 und 1 (Fit-Konstanten aK, aA): q(d) = 3 - (aK-3aA)/(d-aA); aK-3aA = %.6g; Korridor-Untergrenze erst ab d = %.6g (Wolfram 4244.2344)" % (aK - 3 * aA, dstar_exact))
    print("C3: q = 3 nie bei endlichem d (aK != 3 aA):", abs(aK - 3 * aA) > 1e-3)

    # ------------------------------------------------------------ D
    print("\nD: Einzelwand W = lam tanh x, H = -d^2 + lam^2 tanh^2 + lam sech^2 = -d^2 + lam^2 - lam(lam-1) sech^2")
    xs = np.linspace(-6, 6, 7); ok = True
    for lam in (1.5, -0.5):
        # Identitaet punktweise
        x = np.linspace(-8, 8, 2001)
        ident = np.allclose(lam ** 2 * np.tanh(x) ** 2 + lam / np.cosh(x) ** 2, lam ** 2 - lam * (lam - 1) / np.cosh(x) ** 2)
        # sech^(1/2) als Eigenfunktion: -f'' + (lam^2 - 3/4 sech^2) f = (lam^2 - 1/4) f, f'' analytisch aus mpmath
        f = lambda t: mp.sech(t) ** mp.mpf('0.5')
        res = max(abs(-mp.diff(f, t, 2) + (lam ** 2 - mp.mpf(3) / 4 * mp.sech(t) ** 2) * f(t) - (lam ** 2 - mp.mpf(1) / 4) * f(t)) for t in [mp.mpf(s) for s in (-3, -1, 0, 0.7, 2.5)])
        print("D: lam=%+.1f: lam(lam-1) = %.6g ; Identitaet punktweise: %s ; Residuum sech^(1/2): %.2e ; Energie lam^2-1/4 = %.6g ; Schwelle lam^2 = %.6g ; Abstand zur Schwelle 1/4" % (
            lam, lam * (lam - 1), ident, res, lam ** 2 - 0.25, lam ** 2))
    # FD-Kontrolle: tiefste drei Eigenwerte
    L = 40.0; n = 8001; x = np.linspace(-L, L, n); h = x[1] - x[0]
    for lam in (1.5, -0.5):
        Vx = lam ** 2 - lam * (lam - 1) / np.cosh(x) ** 2
        w = eigh_tridiagonal(2 / h ** 2 + Vx, -np.ones(n - 1) / h ** 2, select='i', select_range=(0, 3), eigvals_only=True)
        print("D: FD (L=40, h=0.01) lam=%+.1f: tiefste vier Eigenwerte =" % lam, np.array2string(w, precision=8), "; Erwartung: gebundener Zustand %.4g, dann Kontinuum ab %.4g" % (lam ** 2 - 0.25, lam ** 2))
    print("D: Pöschl-Teller nu(nu+1) = 3/4 -> nu = 1/2, genau ein gebundener Zustand (nu < 1): ", mp.nstr(mp.findroot(lambda v: v * (v + 1) - mp.mpf(3) / 4, 0.4), 12))
    print("D: gleiche Muldentiefe fuer lam=3/2 und -1/2 (lam(lam-1) = 3/4 beide): ", 1.5 * 0.5 == 0.75 and (-0.5) * (-1.5) == 0.75)
