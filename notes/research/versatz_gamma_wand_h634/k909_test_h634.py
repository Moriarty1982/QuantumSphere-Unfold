"""k909 (Test H634): Ist der Versatz des Im-Sektors gleich gamma(1/2 ln 3)/6?  Vorab_H634_Versatz_Gamma_Wand.md.

Aufruf (beliebiger Ort): python3 -B k909_test_h634.py   (schreibt k909_out.txt neben dieses Skript und auf stdout)

Modellfunktionen aus k525_modell (relativ importiert): E1, E2, P0, phi_from_masses.  Formel H102 wie k224/k725.
Katalog fuer Teil c wie k725 (H494).  Nur Zahlen und PASS/FAIL nach Wortlaut, kein Urteil.
"""
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from mpmath import mp, mpf, mpc, matrix, pi, sqrt, log, exp, cos, sin, tanh, asin, cosh, atanh, findroot, expj, arg

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent / "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as M  # noqa: E402

mp.dps = 40
OUT = []


def P(*a):
    s = " ".join(str(x) for x in a)
    OUT.append(s)
    print(s)


def head(t):
    P("\n" + "=" * 100 + "\n" + t + "\n" + "=" * 100)


def f(x, n=12):
    return mp.nstr(x, n)


npass = nfail = 0


def chk(label, ok):
    global npass, nfail
    npass += bool(ok); nfail += (not ok)
    P(f"{'PASS' if ok else 'FAIL'}  {label}")


P("k909  Test H634: Versatz gleich gamma(1/2 ln 3)/6")
P("Speicher vor dem Lauf (free -m):")
P(subprocess.run(["free", "-m"], capture_output=True, text=True).stdout.rstrip())

# ------------------------------------------------------------------ Eingaben
ME, MMU, MTAU = mpf("0.51099895"), mpf("105.6583755"), mpf("1776.93")
SME, SMMU, SMTAU = mpf("0.00000000015"), mpf("0.0000023"), mpf("0.09")
Z3R = mpf("0.0395773407")
BZ, BS = mpf("0.5494056410"), mpf("0.549417509080936")
BW = log(3) / 2
ETA, KQ, SQ3, LN2, LN3 = BW, mpf(2) / 3, sqrt(3), log(2), log(3)
gT = LN2 / (pi * SQ3)


def gam(beta):
    return (1 + beta ** 2) / (1 - beta ** 2) * gT


gW, gZ, gS = gam(BW), gam(BZ), gam(BS)
xW, xZ, x9 = gW / 6, gZ / 6, pi / 12 - mpf(2) / 9
P(f"m_e = {ME} +- {SME}; m_mu = {MMU} +- {SMMU}; m_tau = {MTAU} +- {SMTAU} MeV (PDG, wie k525 INPUTS)")
P(f"gamma_T = {f(gT, 20)}")
P(f"gamma_W = {f(gW, 20)}")
P(f"gamma_Z = {f(gZ, 20)}  (beta_Z = {BZ})")
P(f"gamma_S = {f(gS, 20)}  (beta_S = {BS})")
P(f"x_W = {f(xW, 20)}")
P(f"x_Z = {f(xZ, 20)}")
P(f"x_9 = {f(x9, 20)}")


def ratios(r2, t):
    s = [1 + 2 * sqrt(r2) * cos(t + 2 * pi * i / 3) for i in range(3)]
    m = sorted(x ** 2 for x in s)
    return [x / m[1] for x in m]


def emu(mm):
    """theta aus m_e/m_mu bei K = 2/3 (r^2 = 1/2)."""
    return findroot(lambda t: ratios(mpf(1) / 2, t)[0] - mm[0] / mm[1], mpf("0.2222"), tol=mpf("1e-35"))


VALS, ERRS = [ME, MMU, MTAU], [SME, SMMU, SMTAU]


def lin_sigma(fun, scale):
    parts = []
    for i in range(3):
        h = [mpf(0)] * 3; h[i] = ERRS[i] * scale[i]
        parts.append((fun([v + d for v, d in zip(VALS, h)]) - fun([v - d for v, d in zip(VALS, h)])) / (2 * scale[i]))
    return sqrt(sum(p * p for p in parts))


def sig_ratio(a, sa, b, sb):
    return a / b * sqrt((sa / a) ** 2 + (sb / b) ** 2)


MEASR = {"mue": (MMU / ME, sig_ratio(MMU, SMMU, ME, SME)),
         "taue": (MTAU / ME, sig_ratio(MTAU, SMTAU, ME, SME)),
         "taumu": (MTAU / MMU, sig_ratio(MTAU, SMTAU, MMU, SMMU))}
for k, (v, s) in MEASR.items():
    P(f"Messwert m_{k}: {f(v, 14)} +- {f(s, 5)}")

# ------------------------------------------------------------------ Teil a
head("Teil a: K = 2/3, G1 = Versatz aus m_e/m_mu")
G1f = lambda mm: pi / 12 - emu(mm)
G1 = G1f(VALS)
s1 = lin_sigma(G1f, (1000, 1000, 1))
z1 = (G1 - xW) / s1
P(f"G1 = {f(G1, 16)}")
P(f"G1 - Z3(0.0395773407) = {f(G1 - Z3R, 4)};  k525.phi_from_masses: {M.phi_from_masses(float(ME), float(MMU), 2.0 / 3.0):.14f}")
P(f"sigma1 = {f(s1, 10)}")
P(f"G1 - x_W = {f(G1 - xW, 10)}")
P(f"z1 = {f(z1, 12)}")
P(f"Zusatz: z1 mit dem gerundeten Z3 statt G1: {f((Z3R - xW) / s1, 12)}")


def brannen_ratios(x):
    """Massen aus der ungestoerten Form bei K = 2/3: m_k ~ (1 + sqrt2 cos(pi/12 - x + 2 pi k/3))^2."""
    s = [1 + sqrt(2) * cos(pi / 12 - x + 2 * pi * k / 3) for k in range(3)]
    m = sorted(v * v for v in s)
    return {"mue": m[1] / m[0], "taue": m[2] / m[0], "taumu": m[2] / m[1]}


POINTS = [("Z3", G1), ("xW", xW), ("xZ", xZ), ("x9", x9)]
P(f"\n{'x':4s} {'Verhaeltnis':7s} {'Vorhersage':>18s} {'z':>14s} {'rel. Abw.':>12s}")
za = {}
for n, x in POINTS:
    r = brannen_ratios(x)
    for k in ("mue", "taue", "taumu"):
        z = (r[k] - MEASR[k][0]) / MEASR[k][1]
        za[(n, k)] = z
        P(f"{n:4s} {k:7s} {f(r[k], 14):>18s} {f(z, 7):>14s} {f(r[k] / MEASR[k][0] - 1, 5):>12s}")
for n, x in POINTS:
    r = brannen_ratios(x)
    for k in ("mue", "taue", "taumu"):
        P(f"a_{n}_{k} = {f(r[k], 16)}")
        P(f"za_{n}_{k} = {f(za[(n, k)], 12)}")

# ------------------------------------------------------------------ Teil b
head("Teil b: freies r^2, G2 aus allen drei Massen (nicht blind, kein Kriterium)")


def fit3(mm):
    s = [sqrt(x) for x in mm]
    sk = [s[2], s[0], s[1]]
    mu = sum(sk) / 3
    c = sum(sk[k] * expj(-2 * mpi_ * k / 3) for k in range(3)) / 3 / mu
    return arg(c), abs(c) ** 2


mpi_ = pi
G2f = lambda mm: pi / 12 - fit3(mm)[0]
G2 = G2f(VALS)
s2 = lin_sigma(G2f, (1, 1, 1))
z2 = (G2 - xW) / s2
r2f = fit3(VALS)[1]
P(f"G2 = {f(G2, 16)}   (r^2 = {f(r2f, 14)}, K - 2/3 = {f((1 + 2 * r2f) / 3 - KQ, 6)})")
P(f"sigma2 = {f(s2, 10)}")
P(f"z2 = {f(z2, 12)}")


def mtau_h102(gg):
    t = (pi / 4 - gg / 2) / 3
    r2 = findroot(lambda r: ratios(r, t)[0] - ME / MMU, mpf("0.5"), tol=mpf("1e-35"))
    return ratios(r2, t)[2] * MMU, r2


mtW, r2W = mtau_h102(gW)
P(f"mtau_W = {f(mtW, 15)}")
P(f"z_mtau_W = {f((mtW - MTAU) / SMTAU, 12)}")
KW = (1 + 2 * r2W) / 3
P(f"r2_H102_W = {f(r2W, 15)}")
P(f"dK_H102_W = {f(KW - KQ, 10)}   (K - 2/3 der H102-Loesung mit gamma_W; m_e/m_mu exakt)")

# ------------------------------------------------------------------ Teil c
head("Teil c: Katalog (H494) + gamma_L(beta) gamma_T, x = gamma/6")
Q = [(mpf(1), "1"), (mpf(1) / 2, "1/2"), (mpf(2), "2"), (mpf(1) / 3, "1/3"), (mpf(3), "3"), (mpf(1) / 4, "1/4"),
     (mpf(4), "4"), (mpf(1) / 6, "1/6"), (mpf(6), "6"), (mpf(2) / 3, "2/3"), (mpf(3) / 2, "3/2")]
X = [(ETA, "eta"), (tanh(ETA), "tanh eta"), (exp(-2 * ETA), "e^-2eta"), (asin(tanh(ETA)), "arcsin(tanh eta)"), (ETA ** 2, "eta^2"),
     (ETA / pi, "eta/pi"), (LN2, "ln2"), (LN2 / pi, "ln2/pi"), (LN3 / pi, "ln3/pi"), (LN3 / (pi * SQ3), "ln3/(pi sqrt3)"),
     (LN2 / (pi * SQ3), "ln2/(pi sqrt3)"), (KQ, "K")]
P("q (11): " + ", ".join(n for _, n in Q))
P("X (12, eta = 1/2 ln 3, K = 2/3): " + ", ".join(f"{n} = {f(v, 8)}" for v, n in X))
trials = []
for q, qn in Q:
    for x, xn in X:
        trials.append((q * x, f"{qn}*{xn}"))
        trials.append((pi / 2 - 2 * q * x, f"pi/2 - 2*{qn}*{xn}"))
P(f"Versuche H494: {len(trials)}")
trials += [(gZ, "gamma_L(beta_Z) gamma_T"), (gW, "gamma_L(1/2 ln 3) gamma_T"), (gS, "gamma_L(beta_S) gamma_T")]
P(f"Versuche mit den drei Zusaetzen: {len(trials)}")
cand = []                                              # (x, [Namen]), doppelte Werte einmal
for g, n in sorted(trials, key=lambda t: t[0]):
    x = g / 6
    if cand and abs(x - cand[-1][0]) < mpf("1e-25"):
        cand[-1][1].append(n)
    else:
        cand.append((x, [n]))
P(f"verschiedene Werte: {len(cand)}")
P(f"verschiedene Werte in [0.035; 0.045]: {sum(1 for x, _ in cand if mpf('0.035') <= x <= mpf('0.045'))}")
bysort = sorted(cand, key=lambda c: abs(c[0] - G1))
P("\nDie 15 naechsten an Z3 (G1):")
P(f"{'#':>3s} {'x = gamma/6':>20s} {'x - Z3':>13s}  Name(n)")
for i, (x, ns) in enumerate(bysort[:15], 1):
    P(f"{i:3d} {f(x, 16):>20s} {f(x - G1, 5):>13s}  {' ; '.join(ns)}")
xf = np.array([float(c[0]) for c in cand])
rng = np.random.default_rng(634)
targets = rng.uniform(0.035, 0.045, 20000)


def count_stats(label, ziel):
    w = abs(xW - ziel)
    inwin = [c for c in cand if abs(c[0] - ziel) <= w * (1 + mpf("1e-25"))]
    N = len(inwin)
    nearest = min(cand, key=lambda c: abs(c[0] - ziel))
    wf = float(w)
    cnt = np.array([int(np.sum(np.abs(xf - t) <= wf)) for t in targets])
    pv = float(np.mean(cnt >= 1))
    P(f"\n[{label}] Fenster w = {f(w, 10)}")
    P(f"w_{label} = {f(w, 12)}")
    P(f"N_{label} = {N}")
    for x, ns in inwin:
        P(f"    im Fenster: {f(x, 16)}  |x - Ziel| = {f(abs(x - ziel), 5)}  {' ; '.join(ns)}")
    P(f"naechster Kandidat: {f(nearest[0], 16)}  {' ; '.join(nearest[1])};  ist x_W: {abs(nearest[0] - xW) < mpf('1e-25')}")
    P(f"p_{label} = {pv:.6f}   (Nullmodell 20000, default_rng(634); mittlere Trefferzahl {cnt.mean():.6f})")
    ps = 2 * wf / 0.01
    args = ["chance", "--p-single", repr(ps), "--trials", str(len(cand))]
    r = subprocess.run([sys.executable, "-B", str(HERE.parents[2] / "tools" / "krypto" / "krypto_scan.py")] + args, capture_output=True, text=True)
    P("Aufruf: python tools/krypto/krypto_scan.py " + " ".join(args) + f"   (p_single = 2w/0,01, trials = verschiedene Werte)  Rueckgabewert {r.returncode}")
    P((r.stdout + r.stderr).rstrip())
    return N, pv, abs(nearest[0] - xW) < mpf("1e-25")


NG1, pG1, nearG1 = count_stats("G1", G1)
NG2, pG2, nearG2 = count_stats("G2", G2)

# ------------------------------------------------------------------ Teil d
head("Teil d: volles Modell M = C + P mit einer Zahl x")
P("P(x) = kappa(x) (cos a E1 + sin a E2), kappa = lam 6 sqrt(2/3) sin(x/2), lam = 2/3, a = -30 Grad - x/2 (k525.full_model Z. 174-180, k906 pert Z. 89-92, s = +1, edge = -1)")
P("C(rho, delta) = 1 + rho/sqrt2 (e^{i delta} T + e^{-i delta} T^2) (k525.Cmat); delta = pi/12 - x + 2 pi/3 (x als Kernphase, Umkehrung von x_C = pi/12 - (delta_e - 2 pi/3), k906 Z. 111-112)")
P("Variante V_M (K = 2/3 auf der vollen Matrix M, Lesart (L) aus H496): rho^2 = 1 - kappa^2/3.  Variante V_C (K = 2/3 auf dem Kern C): rho = 1.")
P("Masse m_k = (Eigenwert)^2, geordnet nach Betrag; Skala an m_tau.")
s2_, s3_, I = sqrt(2), SQ3, mpc(0, 1)
T = matrix([[0, 0, 1], [-1, 0, 0], [0, -1, 0]])
T2 = T * T


def E(i, j):
    m = matrix(3, 3); m[i, j] = 1; return m


K2m = I * (-E(0, 1) + E(1, 0) + E(1, 2) - E(2, 1)) * (1 / s2_)
E1m = K2m * (1 / s2_)
E2m = (E(0, 1) - E(1, 0) + E(1, 2) - E(2, 1)) * (I / (2 * s3_)) - (E(0, 2) - E(2, 0)) * (I / s3_)
chkE = max(abs(complex(E1m[i, j]) - M.E1[i, j]) + abs(complex(E2m[i, j]) - M.E2[i, j]) for i in range(3) for j in range(3))
P(f"Gegen k525.E1, E2: max |Rest| = {chkE:.1e}")


def kappa(x):
    return KQ * 6 * sqrt(KQ) * sin(x / 2)


def model(x, variant):
    k = kappa(x)
    a = -pi / 6 - x / 2
    rho = sqrt(1 - k ** 2 / 3) if variant == "VM" else mpf(1)
    d = pi / 12 - x + 2 * pi / 3
    mat = matrix(3, 3)
    for i in range(3):
        for j in range(3):
            mat[i, j] = (1 if i == j else 0) + rho / s2_ * (expj(d) * T[i, j] + expj(-d) * T2[i, j]) + k * (cos(a) * E1m[i, j] + sin(a) * E2m[i, j])
    ev = mp.eighe(mat, eigvals_only=True)
    ev = sorted([ev[i] for i in range(3)], key=abs)
    m = [v * v for v in ev]
    tr = sum(ev)
    return {"mue": m[1] / m[0], "taumu": m[2] / m[1], "ev": ev, "rho": rho, "K": sum(m) / tr ** 2, "me": MTAU * m[0] / m[2], "mmu": MTAU * m[1] / m[2]}


zd, xm = {}, {}
for v in ("VM", "VC"):
    P(f"\n--- {v} ---")
    P(f"{'x':4s} {'rho':>14s} {'K(M)-2/3':>11s} {'m_mu/m_e':>18s} {'z':>12s} {'rel.':>11s} {'m_tau/m_mu':>16s} {'z':>12s} {'rel.':>11s}")
    for n, x in POINTS:
        r = model(x, v)
        z = {k: (r[k] - MEASR[k][0]) / MEASR[k][1] for k in ("mue", "taumu")}
        zd[(v, n)] = z
        P(f"{n:4s} {f(r['rho'], 11):>14s} {f(r['K'] - KQ, 4):>11s} {f(r['mue'], 13):>18s} {f(z['mue'], 6):>12s} {f(r['mue'] / MEASR['mue'][0] - 1, 4):>11s} "
          f"{f(r['taumu'], 11):>16s} {f(z['taumu'], 6):>12s} {f(r['taumu'] / MEASR['taumu'][0] - 1, 4):>11s}")
        P(f"     Eigenwerte: {[f(e, 8) for e in r['ev']]}; m_e = {f(r['me'], 9)} MeV, m_mu = {f(r['mmu'], 10)} MeV (Skala m_tau)")
    for n, x in POINTS:
        r = model(x, v)
        for k in ("mue", "taumu"):
            P(f"d_{v}_{n}_{k} = {f(r[k], 16)}")
            P(f"zd_{v}_{n}_{k} = {f(zd[(v, n)][k], 12)}")
    # x_M: m_mu/m_e genau; alle Nullstellen auf [0, 0.2]
    g = lambda x: model(x, v)["mue"] - MEASR["mue"][0]
    grid = [mpf(i) / 2000 for i in range(401)]
    with mp.workdps(20):
        gv = [g(x) for x in grid]
    br = [(grid[i], grid[i + 1]) for i in range(400) if (gv[i] < 0) != (gv[i + 1] < 0)]
    roots = [findroot(g, b, solver="anderson", tol=mpf("1e-30"), maxsteps=200) for b in br]
    P(f"Loesungen m_mu/m_e = Messwert auf [0; 0,2] (Raster 0,0005): {[f(r_, 14) for r_ in roots]}")
    r0 = min(roots, key=lambda r_: abs(r_ - G1))
    h = mpf("1e-10")
    der = (model(r0 + h, v)["mue"] - model(r0 - h, v)["mue"]) / (2 * h)
    sx = MEASR["mue"][1] / abs(der)
    rr = model(r0, v)
    xm[v] = r0
    P(f"xM_{v} = {f(r0, 16)}")
    P(f"sxM_{v} = {f(sx, 8)}")
    P(f"xM_{v} - x_W = {f(r0 - xW, 10)}  ({f((r0 - xW) / sx, 8)} sigma);  xM_{v} - Z3 = {f(r0 - G1, 10)}  ({f((r0 - G1) / sx, 8)} sigma)")
    P(f"bei xM_{v}: m_tau/m_mu = {f(rr['taumu'], 12)}, z = {f((rr['taumu'] - MEASR['taumu'][0]) / MEASR['taumu'][1], 8)}; Eigenwerte {[f(e, 8) for e in rr['ev']]}")
P("\nRandbemerkung (Variante V_0, H496 Punkt 2/4): waehlt man delta_e als Loesung der Kubik rho^3 cos 3d + (kappa^2 rho/2) cos d = cos 3(pi/12 - x),")
P("ist das Spektrum von M gleich dem der ungestoerten Form; P faellt aus dem Spektrum. Dann sind die Verhaeltnisse von Teil d die von Teil a.")
x0 = xW
k = kappa(x0); rho = sqrt(1 - k ** 2 / 3); th = pi / 12 - x0
d0 = findroot(lambda d: rho ** 3 * cos(3 * d) + k ** 2 * rho / 2 * cos(d) - cos(3 * th), th + 2 * pi / 3)
a = -pi / 6 - x0 / 2
mat = matrix(3, 3)
for i in range(3):
    for j in range(3):
        mat[i, j] = (1 if i == j else 0) + rho / s2_ * (expj(d0) * T[i, j] + expj(-d0) * T2[i, j]) + k * (cos(a) * E1m[i, j] + sin(a) * E2m[i, j])
ev = sorted([v_ for v_ in mp.eighe(mat, eigvals_only=True)], key=abs)
P(f"Kontrolle V_0 bei x_W: delta_e = {f(d0, 14)}; m_mu/m_e = {f((ev[1] / ev[0]) ** 2, 16)} (Teil a: {f(brannen_ratios(xW)['mue'], 16)})")

# ------------------------------------------------------------------ PASS/FAIL
head("PASS/FAIL nach Wortlaut der Vorab-Notiz (kein Urteil)")
chk(f"a: |z1| <= 2 (z1 = {f(z1, 8)})", abs(z1) <= 2)
chk(f"c: x_W naechster Kandidat an Z3 ({nearG1}) und p <= 0,01 (p = {pG1:.6f})", nearG1 and pG1 <= 0.01)
for v in ("VM", "VC"):
    chk(f"d ({v}): mit x_W beide Verhaeltnisse |z| <= 2 (z = {f(zd[(v, 'xW')]['mue'], 6)}, {f(zd[(v, 'xW')]['taumu'], 6)})",
        all(abs(zd[(v, 'xW')][k]) <= 2 for k in ("mue", "taumu")))
P("b: berichtet, kein Kriterium.  e: siehe k909_bestand.txt (hier nicht gerechnet).")
P(f"Bilanz: {npass} PASS, {nfail} FAIL")
(HERE / "k909_out.txt").write_text("\n".join(OUT) + "\n", encoding="utf-8")
