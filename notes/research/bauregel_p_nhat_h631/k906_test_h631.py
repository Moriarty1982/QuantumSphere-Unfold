"""k906 (Test H631): legt die Bauregel von P fest, welche Zahl N-hat traegt?  Vorab_H631_Bauregel_P_Nhat.md.

Aufruf (beliebiger Ort): python3 -B k906_test_h631.py   (schreibt k906_out.txt neben dieses Skript und auf stdout)

Aus k525_modell (relativ importiert): P0, brannen, phi_from_masses, Cmat, E1, E2, Nhat, mixing, full_model, START_D.
L(o) (Zuordnung Z01) aus k475 (H258) wie in k681 (H451) eingebunden.  pert, full_fit, x_C_of, delta_from_masses,
num_sigma, selfcons, R_NO, x_nu_of_R: woertlich aus k905_test_h630.py (k905 selbst wird nicht importiert, weil es beim
Import laeuft und k905_out.txt neu schreibt).
"""
import contextlib
import io
import itertools
import math
import os
import sys
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.optimize import brentq, least_squares, minimize_scalar

HERE = Path(__file__).resolve().parent
RES_DIR = HERE.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(RES_DIR / "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as M  # noqa: E402

OUT = []


def p(s=""):
    OUT.append(s)
    print(s)


npass = nfail = 0


def chk(label, ok):
    global npass, nfail
    npass += bool(ok); nfail += (not ok)
    p(f"{'PASS' if ok else 'FAIL'}  {label}")


try:
    mem = {l.split(":")[0]: int(l.split()[1]) for l in open("/proc/meminfo")}
    MEMTXT = f"MemAvailable {mem['MemAvailable'] / 1e6:.2f} GB"
except OSError:
    MEMTXT = "nicht ermittelbar (kein /proc/meminfo)"

# ------------------------------------------------------------------ Eingaben (wie k905)
POLE = np.array([0.51099895, 105.6583755, 1776.93])
POLE_E = np.array([0.00000000015, 0.0000023, 0.09])
MZ = np.array([0.486570161, 102.7181359, 1746.24])
MZ_E = np.array([0.000000042, 0.0000092, 0.20])
D21, S21, D31, S31 = 7.537e-5, 0.097e-5, 2.511e-3, 0.0205e-3     # D1: NuFIT 6.1 mit SK, NO
MEAS = {"s12": (0.3036, 0.0064), "s13": (0.02248, 0.00056), "s23": (0.470, 0.017)}
SEED, NMC = 630, 1_000_000
K0 = 2.0 / 3.0
MASSES = tuple(POLE)
X_H496 = 0.0413848167                                             # k727_out.txt Z. 225 (H496)


# ------------------------------------------------------------------ woertlich aus k905
def R_NO(d, K=K0):
    w = math.sqrt(2) if K == K0 else M.weight(K)
    m = np.sort((1 + w * np.cos(d + 2 * np.pi * np.arange(3) / 3)) ** 2)
    return (m[1] ** 2 - m[0] ** 2) / (m[2] ** 2 - m[0] ** 2)


def x_nu_of_R(R, K=K0):
    dn = brentq(lambda d: R_NO(d, K) - R, np.pi / 12 + 1e-9, np.pi / 6, xtol=1e-15, rtol=1e-15)
    return np.pi / 6 - dn


def delta_from_masses(m):
    s = np.sqrt(m)
    best = None
    for pe in itertools.permutations(range(3)):
        sp_ = s[list(pe)]
        mu = sp_.mean()
        c = sum(sp_[k] * np.exp(-2j * np.pi * k / 3) for k in range(3)) * 2 / 3 / mu
        a, d = abs(c), np.angle(c) % (2 * np.pi)
        if best is None or abs(d - 0.2222) < abs(best[2] - 0.2222):
            best = (pe, a, d, mu)
    return best


def pert(x):
    kap = M.P0["lam"] * 6 * math.sqrt(2 / 3) * math.sin(x / 2)
    a = math.radians(-M.P0["a0"]) - x / 2
    return kap * (math.cos(a) * M.E1 + math.sin(a) * M.E2), kap, a


def full_fit(x, masses=MASSES):
    P = pert(x)[0]
    sq = np.sqrt(np.array(masses)); tgt = sq / sq[2]
    f = lambda q: np.sort(abs(np.linalg.eigvalsh(M.Cmat(q[0], q[1]) + P)))
    res = lambda q: (f(q)[:2] / f(q)[2] - tgt[:2]) / tgt[:2]
    r = least_squares(res, [1.0, M.START_D], xtol=1e-15, ftol=1e-15, gtol=1e-15)
    assert np.max(abs(r.fun)) < 1e-9
    return r.x[0], r.x[1]


def x_C_of(x, masses=MASSES):
    return np.pi / 12 - (full_fit(x, masses)[1] - 2 * np.pi / 3)


def num_sigma(fun, val, err, scale):
    g = []
    for i in range(3):
        h = np.zeros(3); h[i] = err[i] * scale[i]
        g.append((fun(val + h) - fun(val - h)) / (2 * scale[i]))
    return math.sqrt(sum(v * v for v in g))


def selfcons(masses):
    x = M.phi_from_masses(masses[0], masses[1], K0)
    for it in range(60):
        xn = x_C_of(x, tuple(masses))
        if abs(xn - x) < 1e-13:
            return xn, it + 1
        x = xn
    raise RuntimeError("Selbstkonsistenz konvergiert nicht")


def F(x):
    """x -> x_C(x), mod 2 pi/3 auf (-pi/3, pi/3] zurueckgefuehrt."""
    v = x_C_of(x)
    return (v + np.pi / 3) % (2 * np.pi / 3) - np.pi / 3


p("=" * 100)
p("k906 / H631: Bauregel von P und N-hat")
p("=" * 100)
p(f"freier Arbeitsspeicher vor dem Lauf: {MEMTXT} (free -m vor dem ersten Lauf: 15709 MB verfuegbar)")
xA = M.phi_from_masses(POLE[0], POLE[1], K0)
xC = x_C_of(xA)
p(f"x_A = {xA:.14f}\nx_C = {xC:.14f}")

# ------------------------------------------------------------------ Teil a
p("\n" + "=" * 100)
p("Teil a: Bauregel R_P: P = lam L(Delta o(x)), Delta o = o(pi/6 - x) - o(pi/6), lam = 2/3, ||L u||_F = 2")
p("=" * 100)
x = sp.symbols("x", real=True)
ov = lambda d: sp.Matrix([sp.cos(d + 2 * sp.pi * k / 3) for k in range(3)])
do = ov(sp.pi / 6 - x) - ov(sp.pi / 6)


def red(e):
    return sp.simplify(sp.trigsimp(sp.expand(sp.expand_trig(e))))


# a1
n2 = red(sum(v ** 2 for v in do) - 6 * sp.sin(x / 2) ** 2)
res_vec = [red(v) for v in (do - 2 * sp.sin(x / 2) * ov(sp.pi / 6 - x / 2 - sp.pi / 2))]
p(f"a1 exakt (sympy): ||Delta o||^2 - 6 sin^2(x/2) = {n2}")
p(f"a1 exakt: Delta o - 2 sin(x/2) o(-pi/3 - x/2) = {res_vec}   (also ||Delta o|| = sqrt6 |sin(x/2)|; Phase dreht mit -x/2)")
p(f"a1 exakt: Summe der Komponenten von Delta o = {red(sum(do))}  (Ebene senkrecht zu (1,1,1))")

# L aus k475 (Zuordnung Z01), exakt rekonstruiert und gegen den importierten Code geprueft
K475 = RES_DIR / "hilbert_shift_felder_2026_11_24" / "kopien_freiheitsgrad_h258" / "k475_test_h258.py"
ns = {"__name__": "k475_import", "__file__": str(K475)}
cwd = os.getcwd(); os.chdir(K475.parent)
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(K475, encoding="utf-8").read(), ns)
os.chdir(cwd)
row = [r for r in ns["rows"] if r][1]
assert row["n"] == 1


def L_sym(o):
    o0, o1, o2 = o
    s = (o0 + o1 - 2 * o2)
    j01 = -sp.sqrt(2) / 3 * s
    j12 = (o0 - o1) / sp.sqrt(2) + s / sp.sqrt(18)
    j02 = -(o0 - o1) / sp.sqrt(2) + s / sp.sqrt(18)
    I = sp.I
    return sp.Matrix([[0, I * j01, I * j02], [-I * j01, 0, I * j12], [-I * j02, -I * j12, 0]])


rest_L = max(np.abs(np.array(L_sym(list(e)).evalf(), complex) - row["toP"](np.array(e, float))).max()
             for e in ([1, 0, 0], [0, 1, 0], [0, 0, 1]))
p(f"L(o) (Z01): j01 = -(sqrt2/3)(o0+o1-2 o2), j12,j02 = +-(o0-o1)/sqrt2 + (o0+o1-2 o2)/sqrt18; max |Rest| gegen k475 toP: {rest_L:.1e}")

s2, s3 = sp.sqrt(2), sp.sqrt(3)
I = sp.I
E1s = sp.Matrix([[0, -I, 0], [I, 0, I], [0, -I, 0]]) / 2
E2s = I * sp.Matrix([[0, 1, 0], [-1, 0, 1], [0, -1, 0]]) / (2 * s3) - I * sp.Matrix([[0, 0, 1], [0, 0, 0], [-1, 0, 0]]) / s3
rest_E = max(np.abs(np.array(E1s.evalf(), complex) - M.E1).max(), np.abs(np.array(E2s.evalf(), complex) - M.E2).max())
p(f"E1, E2 (exakt nachgeschrieben) gegen k525: max |Rest| = {rest_E:.1e}")
kap_s = sp.Rational(2, 3) * 6 * sp.sqrt(sp.Rational(2, 3)) * sp.sin(x / 2)
a_s = -sp.pi / 6 - x / 2
P525 = kap_s * (sp.cos(a_s) * E1s + sp.sin(a_s) * E2s)
PL = sp.Rational(2, 3) * L_sym(list(do))
diff = (PL - P525).applyfunc(red)
p(f"symbolisch: (2/3) L(Delta o(x)) - P_k525(x) = {diff.tolist()}")
grid_x = [1e-3, xA, 0.1, 0.2, 0.7, 1.9, -0.4]
dmax = 0.0
for xx in grid_x:
    A = (2 / 3) * row["toP"](M.brannen(0, K0) * 0 + np.cos(np.pi / 6 - xx + 2 * np.pi * np.arange(3) / 3) - np.cos(np.pi / 6 + 2 * np.pi * np.arange(3) / 3))
    B = pert(xx)[0]
    Bf = M.P0["lam"] * 6 * math.sqrt(2 / 3) * math.sin(xx / 2) * (math.cos(math.radians(-30) - xx / 2) * M.E1 + math.sin(math.radians(-30) - xx / 2) * M.E2)
    dmax = max(dmax, np.abs(A - B).max(), np.abs(B - Bf).max())
p(f"numerisch ((2/3) toP(Delta o) aus k475 gegen P aus k525/k905), x = {[round(v, 6) for v in grid_x]}: max |Rest| = {dmax:.1e}")
kres = red(sp.Rational(2, 3) * 2 * sp.sqrt(6) * sp.sin(x / 2) - kap_s)
p(f"kappa(x) - lam*2*||Delta o|| = {kres}   (c_N = 2: ||L u||_F = 2, lam = 2/3; kappa = 4 sqrt(2/3) sin(x/2))")
a1 = n2 == 0 and all(v == 0 for v in res_vec) and kres == 0 and diff == sp.zeros(3) and dmax < 1e-12
p("Festlegungen, die dabei eingehen (Konvention, nicht Folge): Zuordnung Z01 (Kopie<->Kante, H263/H264), Vorzeichen lam = +2/3")
p("(s = +1, Bit SA), Basis E1/E2 und a0 = 30 Grad (= Bild von Delta o bei x->0 unter Z01), edge = -1 (Drehsinn -x/2).")
p("Zum Vergleich Z11/edge = +1 (k525): a = -30 Grad + x/2 ist eine andere Zuordnung; die x-Abhaengigkeit geht auch dort nur ueber Delta o.")

# a2
def Nhat_of_o(o, sb=1):
    l = 1 + math.sqrt(2) * o
    idx = np.argsort(abs(l))
    kmin, ka, kb = idx
    c = math.sqrt(2) * o[kmin]
    b2 = ((o[ka] - o[kb]) ** 2 - o[kmin] ** 2) / 4
    b = sb * math.sqrt(max(b2, 0.0))
    return np.array([[1, b, c], [b, 1, -b], [c, -b, 1]]), kmin, b2


nmax, kset, b2min = 0.0, set(), 9.0
for xx in np.linspace(0, 0.2, 401):
    N1, km, b2 = Nhat_of_o(np.cos(np.pi / 6 - xx + 2 * np.pi * np.arange(3) / 3))
    nmax = max(nmax, np.abs(N1 - M.Nhat(math.pi / 6 - xx, 1, K0)).max()); kset.add(int(km)); b2min = min(b2min, b2)
o_s = ov(sp.pi / 6 - x)
l_s = [1 + s2 * o_s[k] for k in range(3)]
c_res = red((l_s[1] - 1) - s2 * o_s[1])
b_res = red(((l_s[2] - l_s[0]) ** 2 - (l_s[1] - 1) ** 2) / 8 - ((o_s[2] - o_s[0]) ** 2 - o_s[1] ** 2) / 4)
p(f"\na2: c - sqrt2 o_1 = {c_res}; b^2 - ((o_2 - o_0)^2 - o_1^2)/4 = {b_res}; N-hat aus o(pi/6 - x) gegen k525.Nhat, x in [0; 0,2] (401 Punkte): max |Rest| = {nmax:.1e}")
p(f"a2: Kopie mit kleinstem |l| auf dem Intervall: {sorted(kset)} (also k = 1); min b^2 = {b2min:.3e} (Randwert b = 0 am Baum x = 0, sonst > 0)")
a2 = c_res == 0 and b_res == 0 and nmax < 1e-12 and kset == {1} and b2min > -1e-15
p("a2: N-hat = N[o_nu], P = P[o_nu - o_Baum] mit o_nu = o(pi/6 - x).  Dass es DASSELBE o_nu ist, steht in der Bauregel selbst")
p("(H451: Delta o = o(delta_Vak) - o_Baum, delta_Vak = pi/6 - x) und in N-hat(pi/6 - x) (k525); es ist nicht aus etwas Weiterem hergeleitet.")

# a3
PA, PC = pert(xA)[0], pert(xC)[0]
rel = np.linalg.norm(PA - PC) / np.linalg.norm(PA)
ang = math.acos(min(1.0, np.real(np.vdot(PA, PC)) / (np.linalg.norm(PA) * np.linalg.norm(PC))))
p(f"\na3: ||P(x_A) - P(x_C)||_F / ||P(x_A)||_F = {rel:.14f}")
p(f"a3: Winkel zwischen P(x_A) und P(x_C) = {ang:.14f} rad = {math.degrees(ang):.10f} Grad  ((x_C - x_A)/2 = {(xC - xA) / 2:.14f})")
p(f"a3: Betraege: kappa(x_A) = {pert(xA)[1]:.14f}, kappa(x_C) = {pert(xC)[1]:.14f}, Verhaeltnis - 1 = {pert(xC)[1] / pert(xA)[1] - 1:.10f}")

# ------------------------------------------------------------------ Teil b
p("\n" + "=" * 100)
p("Teil b: F(x) = x_C(x), Raster [0; 0,2], Schritt 0,0005; Nullstellen von F(x) - x")
p("=" * 100)
xs = np.arange(401) * 0.0005
Fs, fails = [], []
for xx in xs:
    try:
        Fs.append(F(float(xx)))
    except AssertionError:
        Fs.append(np.nan); fails.append(float(xx))
Fs = np.array(Fs)
g = Fs - xs
p(f"Fit-Fehlschlaege: {len(fails)} {fails[:20]}")
p(f"F(0) = {Fs[0]:.14f}; F(0,1) = {Fs[200]:.14f}; F(0,2) = {Fs[400]:.14f}; max |F(x_i+1) - F(x_i)| = {np.nanmax(np.abs(np.diff(Fs))):.3e}")
p(f"F - x: min {np.nanmin(g):.6f}, max {np.nanmax(g):.6f}; F monoton steigend auf dem Raster: {bool(np.all(np.diff(Fs) >= -1e-12))}")
roots = []
for i in range(400):
    if np.isnan(g[i]) or np.isnan(g[i + 1]):
        continue
    if g[i] == 0:
        roots.append(float(xs[i]))
    elif g[i] * g[i + 1] < 0:
        roots.append(brentq(lambda t: F(t) - t, xs[i], xs[i + 1], xtol=1e-12, rtol=1e-15))
p(f"Vorzeichenwechsel: {len(roots)}")
h = 1e-5
dF = lambda t: (F(t + h) - F(t - h)) / (2 * h)
for i, r in enumerate(roots):
    p(f"Fixpunkt {i + 1}: x_S = {r:.14f}   F(x_S) - x_S = {F(r) - r:+.2e}   Fp = {dF(r):.12f}  (zentrale Differenz h = {h})")
xS = roots[0]
FA = F(xA)
p(f"F(x_A) = {FA:.14f} (= x_C); Fp(x_A) = {dF(xA):.12f}")
p(f"x_S - x_A = {xS - xA:+.14f};  x_S - 0,0413848167 (H496 k727) = {xS - X_H496:+.3e}")
b1 = len(roots) == 1 and not fails
b2 = abs(dF(xS)) < 1
m_A, m_H = abs(xS - xA) < 1e-8, abs(xS - X_H496) < 1e-8
b3 = m_A or m_H
p(f"Uebereinstimmung auf 1e-8: mit x_A: {m_A}; mit der H496-Zahl: {m_H} (diese ist selbst als dieser Fixpunkt definiert: k727, nicht blind)")

# Zusatz: geschlossene Form
# stetiger Ast (Fortsetzung vom Nachbarpunkt)
def cont_branch(masses):
    sq = np.sqrt(np.array(masses)); tgt = sq / sq[2]
    q = np.array([1.0, M.START_D]); out, neg = [], 0
    for xx in xs:
        P = pert(float(xx))[0]
        f = lambda q: np.sort(abs(np.linalg.eigvalsh(M.Cmat(q[0], q[1]) + P)))
        res = lambda q: (f(q)[:2] / f(q)[2] - tgt[:2]) / tgt[:2]
        r_ = least_squares(res, q, xtol=1e-15, ftol=1e-15, gtol=1e-15)
        assert np.max(abs(r_.fun)) < 1e-9
        q = r_.x
        neg += int(np.linalg.eigvalsh(M.Cmat(q[0], q[1]) + P).min() < 0)
        out.append(np.pi / 12 - (q[1] - 2 * np.pi / 3))
    return np.array(out), neg


jump = np.where(np.abs(np.diff(Fs)) > 2e-3)[0]
p("\nZusatz (Befund beim Lauf, nicht in der Vorab-Notiz): der Fit wie in k905 (fester Start [1, START_D]) wechselt den Ast:")
for j in jump:
    for t in (xs[j], xs[j + 1]):
        rho_, de_ = full_fit(float(t))
        ev = np.linalg.eigvalsh(M.Cmat(rho_, de_) + pert(float(t))[0])
        p(f"  x = {t:.4f}: F = {F(float(t)):.10f}, rho = {rho_:.8f}, Eigenwerte M = {ev}")
p("  Jenseits des Sprungs ist der kleinste Eigenwert negativ (Fit an Betraege: anderes Vorzeichen von sqrt m_e, anderer Ast).")
Fc, neg = cont_branch(MASSES)
gc = Fc - xs
nsc = int(np.sum(gc[1:] * gc[:-1] < 0))
p(f"  Stetiger Ast (Start = Loesung am Nachbarpunkt): Punkte mit negativem Eigenwert {neg}; F(0,1) = {Fc[200]:.14f}, F(0,17) = {Fc[340]:.14f}, F(0,2) = {Fc[400]:.14f};")
p(f"  monoton steigend: {bool(np.all(np.diff(Fc) > 0))}; Vorzeichenwechsel von F - x: {nsc}; max |F_stetig - F_k905| bis zum Sprung: {np.abs(Fc - Fs)[:jump[0] + 1].max() if len(jump) else np.abs(Fc - Fs).max():.1e}")

p("\nZusatz (nachtraeglich, kein Kriterium): F(x) - x_A gegen kappa(x); Fit alpha kappa^2 + beta kappa^4 (kleinste Quadrate, 401 Punkte)")
mtK = M.koide_tau(M.P0)
kap = np.array([pert(float(t))[1] for t in xs])
Fseed = cont_branch((POLE[0], POLE[1], mtK))[0]
p("  (auf dem stetigen Ast)")
for lab, Fv in (("Polmassen", Fc), (f"Seed-Massen m_tau = {mtK:.6f} (K = 2/3)", Fseed)):
    y = Fv - xA
    A = np.vstack([kap ** 2, kap ** 4]).T
    co = np.linalg.lstsq(A, y, rcond=None)[0]; rs = y - A @ co
    A3 = np.vstack([kap ** 0, kap ** 2, kap ** 4]).T
    co3 = np.linalg.lstsq(A3, y, rcond=None)[0]; rs3 = y - A3 @ co3
    p(f"  {lab}: F(0) - x_A = {Fv[0] - xA:+.6e}; alpha = {co[0]:.10f}, beta = {co[1]:.10f}, max |Rest| = {np.abs(rs).max():.3e}, RMS = {np.sqrt((rs ** 2).mean()):.3e}")
    p(f"     mit freiem Absolutglied gamma: gamma = {co3[0]:+.6e}, alpha = {co3[1]:.10f}, beta = {co3[2]:.10f}, max |Rest| = {np.abs(rs3).max():.3e}")

# exakte implizite Form ueber Spur und Determinante
rho_s, d_s, k_s, a_sym = sp.symbols("rho delta kappa a", real=True)
T = sp.Matrix([[0, 0, 1], [-1, 0, 0], [0, -1, 0]])
C = sp.eye(3) + rho_s / s2 * (sp.exp(I * d_s) * T + sp.exp(-I * d_s) * T * T)
Mm = C + k_s * (sp.cos(a_sym) * E1s + sp.sin(a_sym) * E2s)
tr2 = sp.simplify((Mm * Mm).trace() - (3 + 3 * rho_s ** 2 + k_s ** 2))
det = sp.simplify(sp.expand(Mm.det().rewrite(sp.cos)))
det0 = sp.simplify(sp.expand(C.det().rewrite(sp.cos)))
dP = sp.simplify(sp.expand(sp.expand_trig(det - det0)))
p(f"  tr M^2 - (3 + 3 rho^2 + kappa^2) = {tr2}")
p(f"  det C = {det0}")
p(f"  det(C + P) - det C = {sp.factor_terms(dP)}")
fdet = sp.lambdify((rho_s, d_s, k_s, a_sym), det, "numpy")
r = np.sqrt(POLE); r = 3 * r / r.sum()
mx = 0.0
for t in (0.0, xA, xS, 0.1, 0.16, 0.2):
    k_, a_ = pert(t)[1], pert(t)[2]
    rho_c = math.sqrt(((r ** 2).sum() - 3 - k_ ** 2) / 3)
    d_c = brentq(lambda d: np.real(fdet(rho_c, d, k_, a_)) - r.prod(), 125 * np.pi / 180, 140 * np.pi / 180, xtol=1e-15)
    j_ = int(round(t / 5e-4))
    ref_F = F(t) if abs(j_ * 5e-4 - t) > 1e-9 else Fc[j_]
    mx = max(mx, abs(np.pi / 12 - (d_c - 2 * np.pi / 3) - ref_F))
c_ = sp.symbols("c")
cubic = sp.expand((det - det0).subs(a_sym, 0) * 0 + det0.subs(sp.cos(3 * d_s), 4 * c_ ** 3 - 3 * c_) + k_s ** 2 * (s2 * rho_s * c_ - 2) / 4)
p(f"  Damit ist cos(delta_e) = c Wurzel der kubischen Gleichung {cubic} = r0 r1 r2 (unabhaengig von a),")
p("  mit rho aus der Spur; F(x) = pi/12 - (arccos c - 2 pi/3) ist geschlossen (implizit/trigonometrisch) eine Funktion von kappa(x) allein.")
p(f"  F aus rho^2 = (sum r^2 - 3 - kappa^2)/3 und det(C+P) = r0 r1 r2 (r = 3 sqrt m / sum sqrt m), x in (0, x_A, x_S, 0.1, 0.16, 0.2): max |Rest| gegen Fit-F (stetiger Ast) = {mx:.1e}")

# ------------------------------------------------------------------ Teil c
p("\n" + "=" * 100)
p("Teil c: Ein-Zahl-Fassungen (b2: derselbe x in P und N-hat, rho, delta_e neu).  chi2 = z_R(D1,MC)^2 + 3 Zugquadrate")
p("=" * 100)
X, SX = {"A": xA, "C": xC}, {}
SX["A"] = num_sigma(lambda m: M.phi_from_masses(m[0], m[1], K0), POLE, POLE_E, (1000, 1000, 1))
SX["C"] = num_sigma(lambda m: x_C_of(M.phi_from_masses(m[0], m[1], K0), tuple(m)), POLE, POLE_E, (1000, 1000, 1))
X["S"], _ = selfcons(POLE)
SX["S"] = num_sigma(lambda m: selfcons(m)[0], POLE, POLE_E, (1000, 1000, 1))
X["Z"] = np.pi / 12 - delta_from_masses(MZ)[2]
SX["Z"] = num_sigma(lambda m: np.pi / 12 - delta_from_masses(m)[2], MZ, MZ_E, (1, 1, 1))
rng = np.random.default_rng(SEED)
Z21 = rng.standard_normal(NMC); Z31 = rng.standard_normal(NMC)
R = D21 / D31
xnu = x_nu_of_R(R)
Rs = (D21 + S21 * Z21) / (D31 + S31 * Z31)
gr = np.linspace(Rs.min() * 0.999, Rs.max() * 1.001, 4001)
xq = np.interp(Rs, gr, np.array([x_nu_of_R(v) for v in gr]))
q16, q84 = np.percentile(xq, [15.865525, 84.134475])
mc = (q84 - q16) / 2
p(f"x_nu(D1) = {xnu:.14f}; sigma_x MC = {mc:.14f}")


def chi2(t, sx=0.0):
    pp = dict(M.P0); pp["phi"] = t
    o = M.full_model(pp)
    zR = (xnu - t) / math.hypot(mc, sx)
    pulls = {q: (o[q] - MEAS[q][0]) / MEAS[q][1] for q in MEAS}
    return zR ** 2 + sum(v * v for v in pulls.values()), zR, pulls


ref = {}
for line in (RES_DIR / "defizit_re_sektor_h630" / "k905_out.txt").read_text(encoding="utf-8").splitlines():
    if line.startswith("chi2_") and "b2 =" in line:
        ref[line[5]] = float(line.split("=")[1])
CHI, ZR, dev = {}, {}, 0.0
for k, lab in zip("ACSZ", ("x_A", "x_C", "x_S", "x_MZ")):
    CHI[k], ZR[k], pulls = chi2(X[k], SX[k])
    dev = max(dev, abs(CHI[k] - ref[k]))
    p(f"V_{k} ({lab} = {X[k]:.14f}): z_R = {ZR[k]:+.6f}, z12 = {pulls['s12']:+.4f}, z13 = {pulls['s13']:+.4f}, z23 = {pulls['s23']:+.4f}")
    p(f"chi2_{k}b2 = {CHI[k]:.10f}   zR_{k} = {ZR[k]:.10f}   (k905: {ref[k]:.10f})")
best, worst = min(CHI, key=CHI.get), max(CHI, key=CHI.get)
gap = CHI[worst] - CHI[best]
p(f"Abgleich mit k905_out.txt: max |Differenz| = {dev:.1e}")
p(f"beste V_{best} ({CHI[best]:.4f}, |z_R| = {abs(ZR[best]):.4f}), schlechteste V_{worst} ({CHI[worst]:.4f}), Abstand {gap:.4f}")

p("\nZusatz, RUECKWAERTS BESTIMMT: chi2(x) der Ein-Zahl-Fassung auf [0,035; 0,048], Schritt 0,00025 (sigma_xV = 0)")
sg = 0.035 + 0.00025 * np.arange(53)
sv = [chi2(float(t))[0] for t in sg]
for t, v in zip(sg, sv):
    p(f"  x = {t:.5f}  chi2 = {v:.6f}")
i0 = int(np.argmin(sv))
m = minimize_scalar(lambda t: chi2(t)[0], bounds=(sg[max(i0 - 1, 0)], sg[min(i0 + 1, 52)]), method="bounded", options={"xatol": 1e-9})
xst, cmin = float(m.x), float(m.fun)
lo = brentq(lambda t: chi2(t)[0] - cmin - 1, 0.035, xst)
hi = brentq(lambda t: chi2(t)[0] - cmin - 1, xst, 0.048)
p(f"x* = {xst:.10f} (rueckwaerts bestimmt), chi2_min = {cmin:.6f}, 1-sigma (Delta chi2 = 1): [{lo:.10f}, {hi:.10f}]  = x* {lo - xst:+.6f} {hi - xst:+.6f}")
_, zz, pl = chi2(xst)
p(f"   bei x*: z_R = {zz:+.4f}, z12 = {pl['s12']:+.4f}, z13 = {pl['s13']:+.4f}, z23 = {pl['s23']:+.4f}")
for k in "ACSZ":
    p(f"   x_{k}: innerhalb 1 sigma von x*: {lo <= X[k] <= hi}; chi2(x_{k}) - chi2_min = {chi2(X[k])[0] - cmin:.4f}")

# ------------------------------------------------------------------ Kriterien
p("\n" + "=" * 100)
p("Kriterien nach Wortlaut der Vorab-Notiz")
p("=" * 100)
chk("a1: ||Delta o|| = sqrt6 sin(x/2), kappa(x) wie k525 bis auf die Normierung, Richtung = a(x) bis auf edge, s, a0 (exakt; Wolfram siehe k906b)", a1)
chk("a2: Eintraege von N-hat(pi/6 - x) sind Funktionen desselben Vektors o(pi/6 - x) (exakt)", a2)
chk(f"b1: genau ein Fixpunkt in [0; 0,2] ({len(roots)})", b1)
chk(f"b2: |F'(x_S)| < 1 ({abs(dF(xS)):.6f})", b2)
chk(f"b3: x_S auf 1e-8 gleich einer Bestandszahl ohne Neutrino-Daten (x_A: {m_A}; H496 0,0413848167: {m_H}; letzteres nur Bestaetigung von H630 V_S, nicht blind)", b3)
chk(f"c: Abstand beste/schlechteste >= 4 ({gap:.4f}) und beste |z_R| <= 2 ({abs(ZR[best]):.4f})", gap >= 4 and abs(ZR[best]) <= 2)
p("Teil d: siehe k906_bestand.txt (Textsuche, hier nicht bewertet).")
p(f"\nBilanz: {npass} PASS, {nfail} FAIL")
(HERE / "k906_out.txt").write_text("\n".join(OUT) + "\n", encoding="utf-8")
