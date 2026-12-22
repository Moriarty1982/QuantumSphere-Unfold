"""k911 (Test H636): Gleichung fuer den Versatz aus zulaessigen winkelabhaengigen Termen.  Vorab_H636_Gleichung_Versatz.md.

Aufruf (beliebiger Ort): python3 -B k911_test_h636.py
Schreibt neben das Skript: k911_out.txt, k911_qstar.csv, k911_punkte.png.
"""
import csv
import itertools
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent / "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as M  # noqa: E402

OUT = []


def p(s=""):
    OUT.append(s)
    print(s)


def val(name, v):
    p(f"{name} = {v:.15e}")


PI = math.pi
ME, MMU = 0.51099895, 105.6583755
SME, SMMU = 0.00000000015, 0.0000023
K0 = 2.0 / 3.0
MU_E = MMU / ME

mem = {l.split(":")[0]: int(l.split()[1]) for l in open("/proc/meminfo")}
p("=" * 100)
p("k911 / H636: Gleichung fuer den Versatz")
p("=" * 100)
p(f"freier Arbeitsspeicher beim Start: MemAvailable {mem['MemAvailable'] / 1e6:.2f} GB")


# =================================================================== Modellfamilie
def kappa(x):
    return 4 * math.sqrt(2 / 3) * math.sin(x / 2)


def rho_of(x):
    return math.sqrt(1 - kappa(x) ** 2 / 3)


def Pm(x):
    a = -PI / 6 - x / 2
    return kappa(x) * (math.cos(a) * M.E1 + math.sin(a) * M.E2)


def Mmat(x, xk=None):
    """M = Cmat(rho(x), pi/12 - xk + 2 pi/3) + P(x); xk = x in der Familie."""
    xk = x if xk is None else xk
    return M.Cmat(rho_of(x), PI / 12 - xk + 2 * PI / 3) + Pm(x)


def ratio10(x, xk=None):
    l = M.eig_sorted(Mmat(x, xk))[0]
    return (l[1] / l[0]) ** 2


def x_A_of(me, mmu):
    return M.phi_from_masses(me, mmu, K0)


def solve_bracket(f):
    g = np.linspace(0.030, 0.050, 41)
    v = [f(t) for t in g]
    br = [(g[i], g[i + 1]) for i in range(40) if v[i] * v[i + 1] < 0]
    assert len(br) == 1, br
    return brentq(f, *br[0], xtol=1e-15, rtol=8.9e-16)


def x_C_of(me, mmu):
    xa = x_A_of(me, mmu)
    return solve_bracket(lambda t: ratio10(xa, t) / (mmu / me) - 1)


def x_S_of(me, mmu):
    return solve_bracket(lambda t: ratio10(t) / (mmu / me) - 1)


p("\n" + "=" * 100)
p("K0: Zielwerte Klasse I (nur m_mu/m_e) mit sigma aus m_e, m_mu (+-1 sigma, quadratisch)")
p("=" * 100)
TN = ("xA", "xC", "xS")
T, S = {}, {}
for n, f in (("xA", x_A_of), ("xC", x_C_of), ("xS", x_S_of)):
    T[n] = f(ME, MMU)
    de = (f(ME + SME, MMU) - f(ME - SME, MMU)) / 2
    dm = (f(ME, MMU + SMMU) - f(ME, MMU - SMMU)) / 2
    S[n] = math.hypot(de, dm)
EXP = {"xA": 0.03957734070128, "xC": 0.041232286515, "xS": 0.0413878}
for n in TN:
    p(f"{n}: {T[n]:.14f} +- {S[n]:.4e}   erwartet {EXP[n]}   Differenz {T[n] - EXP[n]:+.3e}")
for n in TN:
    val(f"Z_{n}", T[n])
for n in TN:
    val(f"SIG_{n}", S[n])
p("Klasse II (ohne Z2, drei Massen; nur zitiert aus der Vorab-Notiz): 0,03957462589512; 0,04122956198630; 0,04138481673048")
for n, xx in (("xC", T["xC"]), ("xS", T["xS"])):
    ev = M.eig_sorted(Mmat(T["xA"] if n == "xC" else xx, xx))[0]
    p(f"Eigenwerte von M bei {n} (nach Betrag): {ev}")


def pct(x, t):
    return 100 * abs(x - t) / t


def dist_line(x):
    return "; ".join(f"{n}: {abs(x - T[n]) / S[n]:.4g} sigma, {pct(x, T[n]):.3f} %" for n in TN)


# =================================================================== Liste L
# (Name, 'cos'|'sin', k, c als Vielfaches von pi/12):  U = fn(k x + c pi/12)
LDEF = [
    ("cos x", "cos", 1, 0), ("sin x", "sin", 1, 0), ("cos(x+pi/4)", "cos", 1, 3), ("sin(x+pi/4)", "sin", 1, 3),
    ("cos(pi/12-x)", "cos", -1, 1), ("sin(pi/12-x)", "sin", -1, 1), ("cos(pi/6-x)", "cos", -1, 2), ("sin(pi/6-x)", "sin", -1, 2),
    ("cos 2x", "cos", 2, 0), ("sin 2x", "sin", 2, 0), ("cos(pi/6-2x)", "cos", -2, 2), ("sin(pi/6-2x)", "sin", -2, 2),
    ("cos(pi/3-2x)", "cos", -2, 4), ("sin(pi/3-2x)", "sin", -2, 4),
    ("cos(pi/4-3x)", "cos", -3, 3), ("sin(pi/4-3x)", "sin", -3, 3), ("sin 3x", "sin", 3, 0), ("cos 3x", "cos", 3, 0),
    ("sin 6x", "sin", 6, 0), ("cos 6x", "cos", 6, 0), ("sin 12x", "sin", 12, 0), ("cos 12x", "cos", 12, 0),
]
assert len(LDEF) == 22
LN = [l[0] for l in LDEF]


def dU(i, x):
    _, fn, k, c = LDEF[i]
    a = k * np.asarray(x) + c * PI / 12
    return -k * np.sin(a) if fn == "cos" else k * np.cos(a)


# =================================================================== Teil a
p("\n" + "=" * 100)
p("Teil a (exakt): Nullstellen und stationaere Punkte der 22 Terme in [0, pi/12] (x als Vielfaches von pi)")
p("=" * 100)
from fractions import Fraction  # noqa: E402

allpts = set()
for name, fn, k, c in LDEF:
    zs, st = [], []
    for j in range(-60, 61):           # Argument = j * pi/2
        x = Fraction(Fraction(j, 2) - Fraction(c, 12), k)   # in Einheiten pi
        if 0 <= x <= Fraction(1, 12):
            zero = (j % 2 == 1) if fn == "cos" else (j % 2 == 0)
            (zs if zero else st).append(x)
    zs, st = sorted(set(zs)), sorted(set(st))
    allpts.update(zs); allpts.update(st)
    p(f"{name:14s} Nullstellen: {[str(v) + ' pi' for v in zs] or '-'}   stationaer: {[str(v) + ' pi' for v in st] or '-'}")
p(f"Menge aller Punkte: {[str(v) + ' pi' for v in sorted(allpts)]}")
for i, v in enumerate(sorted(allpts)):
    val(f"A_punkt{i + 1}", float(v) * PI)
hit_a = []
for n in TN:
    near = min(allpts, key=lambda v: abs(float(v) * PI - T[n]))
    d = abs(float(near) * PI - T[n])
    p(f"naechster Punkt zu {n}: {near} pi = {float(near) * PI:.14f}: {d / S[n]:.6g} sigma, {pct(float(near) * PI, T[n]):.4f} %")
    hit_a.append(d <= 3 * S[n])
p(f"Kriterium a erfuellt: {any(hit_a)}")
p(f"pi/72 = {PI / 72:.14f} in der Menge der Punkte aus L: {Fraction(1, 72) in allpts}")
for n in TN:
    p(f"pi/72 gegen {n}: {100 * (PI / 72 - T[n]) / T[n]:+.3f} %  ({abs(PI / 72 - T[n]) / S[n]:.4g} sigma)")
grid = sorted({Fraction(j, 12 * k) for k in (1, 2, 3, 6, 12) for j in range(0, k + 1)})
p("Gitter pi j/(12 n), n in {1,2,3,6,12} (Phasen in Schritten von pi/12): naechster Punkt je Ziel: " +
  "; ".join(f"{n}: {min(grid, key=lambda v: abs(float(v) * PI - T[n]))} pi" for n in TN))


# =================================================================== Teil b
p("\n" + "=" * 100)
p("Teil b (volles Modell): Funktionale g1..g10 auf 0 < x < pi/12, Raster 1e-4, h = 1e-6, Verfeinerung xtol 1e-12")
p("=" * 100)


def model(x):
    Mm = Mmat(x)
    lam, Ue = M.eig_sorted(Mm)
    N = M.Nhat(PI / 6 - x, 1, K0)
    nu, Un = M.eig_sorted(N)
    V = Ue.conj().T @ Un
    P2 = abs(V) ** 2
    s13 = P2[0, 2]; s12 = P2[0, 1] / (1 - s13); s23 = P2[1, 2] / (1 - s13)
    J = np.imag(V[0, 0] * V[1, 1] * np.conj(V[0, 1]) * np.conj(V[1, 0]))
    den = math.sqrt(max(s12 * (1 - s12) * s23 * (1 - s23) * s13, 0.0)) * (1 - s13)
    sind = J / den if den > 0 else float("nan")
    c12, c23 = math.sqrt(1 - s12), math.sqrt(1 - s23)
    den2 = 2 * math.sqrt(max(s12 * c12 ** 2 * s23 * c23 ** 2 * s13, 0.0))
    cosd = (P2[1, 0] - s12 * c23 ** 2 - c12 ** 2 * s23 * s13) / den2 if den2 > 0 else float("nan")
    al = np.abs(lam)
    m2 = np.sort(nu ** 2)
    g = [s12, s13, s23, sind, J, al[0] / al.mean(), float(np.real(np.linalg.det(Mm))) / (float(np.real(np.trace(Mm))) / 3) ** 3,
         (1 + rho_of(x) ** 2) / 3, (lam[2] / lam[1]) ** 2, (m2[1] - m2[0]) / (m2[2] - m2[0])]
    return np.array(g, float), cosd, lam, nu, Ue, Un


GN = ["g1 sin2th12", "g2 sin2th13", "g3 sin2th23", "g4 sin dCP", "g5 Jarlskog", "g6 lam0/lamquer", "g7 detM/(TrM/3)^3",
      "g8 (1+rho2)/3", "g9 (lam2/lam1)^2", "g10 dm21/dm31"]

xs = np.arange(1, int(math.floor((PI / 12) / 1e-4)) + 1) * 1e-4
xs = xs[xs < PI / 12]
data = [model(float(t)) for t in xs]
G = np.array([d[0] for d in data]); COSD = np.array([d[1] for d in data])
LAM = np.array([d[2] for d in data]); NU = np.array([d[3] for d in data])
p(f"Rasterpunkte: {len(xs)} von {xs[0]:.4f} bis {xs[-1]:.4f}; NaN in g: {int(np.isnan(G).sum())}")

# Astwechsel / Umsortierung
ovm = np.array([min(abs(np.vdot(data[i][4][:, k], data[i + 1][4][:, k])) for k in range(3)) for i in range(len(xs) - 1)])
ovn = np.array([min(abs(np.vdot(data[i][5][:, k], data[i + 1][5][:, k])) for k in range(3)) for i in range(len(xs) - 1)])
p(f"Eigenvektor-Ueberlapp Nachbarpunkte, Minimum: M {ovm.min():.6f}, N-hat {ovn.min():.6f}")
for lab, ov in (("M", ovm), ("N-hat", ovn)):
    for i in np.where(ov < 0.9)[0]:
        p(f"SPRUNG (Umsortierung {lab}) zwischen x = {xs[i]:.4f} und {xs[i + 1]:.4f}: Ueberlapp {ov[i]:.4f}")
p(f"Eigenwerte M: min ueber Raster = {LAM.min(axis=0)}, Zahl negativer Eigenwerte (Punkte): {int((LAM < 0).any(axis=1).sum())}")
p(f"  kleinste Luecke der Betraege |lam| (M): {np.min(np.diff(np.abs(LAM), axis=1)):.6f}; (N-hat): {np.min(np.diff(np.abs(NU), axis=1)):.6f}")
p(f"  g6: max |Mittel der Betraege - Tr M/3| = {np.abs(np.abs(LAM).mean(axis=1) - LAM.mean(axis=1)).max():.2e}")
neg = np.where((LAM < 0).any(axis=1))[0]
if len(neg):
    p(f"  negative Eigenwerte von M fuer x in [{xs[neg[0]]:.4f}, {xs[neg[-1]]:.4f}]")


def b2_of(x):
    l = M.brannen(PI / 6 - x, K0); l = l[np.argsort(abs(l))]
    return ((l[1] - l[2]) ** 2 - (l[0] - 1) ** 2) / 8


b2v = np.array([b2_of(float(t)) for t in xs])
p(f"N-hat: min b^2 auf dem Raster = {b2v.min():.3e} (negativ = geklippt: {bool((b2v < 0).any())})")


def Rno(x):
    m = np.sort(M.brannen(PI / 6 - x, K0) ** 2)
    return (m[1] - m[0]) / (m[2] - m[0])


p(f"g10 aus N-hat gegen R_NO aus den Brannen-Werten (k905): max |Rest| = {max(abs(G[i, 9] - Rno(float(t))) for i, t in enumerate(xs)):.2e}")
for j in range(10):
    d = np.abs(np.diff(G[:, j]))
    for i in range(1, len(d) - 1):
        if d[i] > 1e-6 and d[i] > 10 * max(d[i - 1], d[i + 1]) + 1e-9:
            p(f"SPRUNG (Wert) {GN[j]} zwischen x = {xs[i]:.4f} und {xs[i + 1]:.4f}: Delta {d[i]:.3e}")
jumpidx = set(np.where((ovm < 0.9) | (ovn < 0.9))[0].tolist())

H = 1e-6
DG = np.array([(model(float(t) + H)[0] - model(float(t) - H)[0]) / (2 * H) for t in xs])
points = []   # (j, x, Art, Wert, Kruemmung)


def refine(f, a, b):
    return brentq(f, a, b, xtol=1e-12, rtol=8.9e-16)


def curv(j, x, h=1e-4):
    return (model(x + h)[0][j] - 2 * model(x)[0][j] + model(x - h)[0][j]) / h ** 2


for j in range(10):
    D = DG[:, j]
    p(f"{GN[j]:20s} Wertebereich [{G[:, j].min():.8f}, {G[:, j].max():.8f}], |g'| in [{np.abs(D).min():.3e}, {np.abs(D).max():.3e}]")
    for i in range(len(xs) - 1):
        if D[i] == 0 or D[i] * D[i + 1] < 0:
            if i in jumpidx:
                p(f"   Vorzeichenwechsel von g' an Sprungstelle x = {xs[i]:.4f}: nicht gezaehlt")
                continue
            f = lambda t: (model(t + H)[0][j] - model(t - H)[0][j]) / (2 * H)
            r = refine(f, float(xs[i]), float(xs[i + 1])) if D[i] != 0 else float(xs[i])
            c2 = curv(j, r)
            points.append((j, r, "Maximum" if c2 < 0 else "Minimum", model(r)[0][j], c2))

# Schnitte
cuts = [(2, "Schnitt g3 = 1/2", G[:, 2] - 0.5, lambda t: model(t)[0][2] - 0.5),
        (0, "Schnitt g1 = 1/3", G[:, 0] - 1 / 3, lambda t: model(t)[0][0] - 1 / 3),
        (3, "Schnitt |g4| = 1 (cos dCP = 0)", COSD, lambda t: model(t)[1]),
        (4, "Schnitt g5 = 0", G[:, 4], lambda t: model(t)[0][4])]
for j, art, v, f in cuts:
    n = 0
    for i in range(len(xs) - 1):
        if v[i] == 0 or v[i] * v[i + 1] < 0:
            if i in jumpidx:
                p(f"   {art}: Vorzeichenwechsel an Sprungstelle x = {xs[i]:.4f}: nicht gezaehlt")
                continue
            r = refine(f, float(xs[i]), float(xs[i + 1])) if v[i] != 0 else float(xs[i])
            points.append((j, r, art, model(r)[0][j], float("nan"))); n += 1
    p(f"{art}: {n} Punkt(e); Abstand auf dem Raster min |v| = {np.abs(v).min():.3e}")
p(f"Schnitt g2 = 0: min g2 auf dem Raster = {G[:, 1].min():.3e}; stationaere Punkte mit g2 < 1e-12: "
  f"{sum(1 for q in points if q[0] == 1 and q[3] < 1e-12)}")
p(f"max |g4| auf dem Raster: {np.abs(G[:, 3]).max():.12f}; min |cos dCP|: {np.nanmin(np.abs(COSD)):.3e}")

p(f"\nAusgezeichnete Punkte ({len(points)}):")
streng = grob = False
cnt = {}
for j, x, art, v, c2 in sorted(points, key=lambda q: (q[0], q[1])):
    cnt[j] = cnt.get(j, 0) + 1
    s = any(abs(x - T[n]) <= 3 * S[n] for n in TN)
    g_ = any(pct(x, T[n]) <= 1 for n in TN)
    streng |= s; grob |= g_
    p(f"  {GN[j]:20s} {art:32s} x = {x:.12f} ({math.degrees(x):.5f} Grad), g = {v:.10g}, g'' = {c2:.4g}; {dist_line(x)}; streng {s}, grob {g_}")
    val(f"B_g{j + 1}_{cnt[j]}", x)
for j in range(10):
    if j not in cnt:
        p(f"  {GN[j]:20s} kein ausgezeichneter Punkt")
p(f"Kriterium b (streng, 3 sigma): {streng};  grob (1 %): {grob}")
p("\nRandpruefung (Zusatz; das Raster 1e-4 ... 0,2617 laesst die Randstreifen (0; 1e-4) und (0,2617; pi/12) aus):")
for lab, a_, b_ in (("links", 1e-7, 1e-4), ("rechts", float(xs[-1]), PI / 12 - 1e-7)):
    fine = np.linspace(a_, b_, 201)
    dd = [model(float(t)) for t in fine]
    gg = np.array([d[0] for d in dd]); cd = np.array([d[1] for d in dd])
    st = [GN[j] for j in range(10) if np.any(np.diff(gg[:, j])[1:] * np.diff(gg[:, j])[:-1] < 0) and np.ptp(gg[:, j]) > 1e-9]
    cu = [n for n, v in (("g3-1/2", gg[:, 2] - 0.5), ("g1-1/3", gg[:, 0] - 1 / 3), ("cos dCP", cd), ("g5", gg[:, 4])) if np.any(v[1:] * v[:-1] < 0)]
    p(f"  {lab} [{a_:.7f}; {b_:.7f}]: Richtungswechsel: {st or 'keine'}; Vorzeichenwechsel der Schnitte: {cu or 'keine'}")
    for k in (0, -1):
        p(f"     x = {fine[k]:.7f}: g1 - 1/3 = {gg[k, 0] - 1 / 3:+.3e}, g3 - 1/2 = {gg[k, 2] - 0.5:+.3e}, g2 = {gg[k, 1]:.3e}, g5 = {gg[k, 4]:.3e}, cos dCP = {cd[k]:+.3e}")
p(f"\nKontrolle: (lam1/lam0)^2(x_S) / (m_mu/m_e) - 1 = {ratio10(T['xS']) / MU_E - 1:+.3e}")
p("Werte der g an den drei Zielen:")
for n in TN:
    g = model(T[n])[0]
    for j in range(10):
        val(f"G_{n}_g{j + 1}", g[j])


# =================================================================== Katalog
p("\n" + "=" * 100)
p("Katalog der Bestandszahlen")
p("=" * 100)
BETAS = [("bsym", 0.549405640974529), ("ln3/2", 0.5 * math.log(3)), ("bS", 0.549417509080936)]
gT = math.log(2) / (PI * math.sqrt(3))
gP = 0.274066858232830
tau0 = 2 * math.atan(3 / math.sqrt(2))
ATOMS = []
for bn, b in BETAS:
    gl = (1 + b * b) / (1 - b * b)
    ATOMS += [(bn, b), (f"artanh({bn})", math.atanh(b)), (f"arctan({bn})", math.atan(b)), (f"gamL({bn})", gl),
              (f"gam({bn})", 1 / math.sqrt(1 - b * b)), (f"gT*gamL({bn})", gT * gl)]
ATOMS += [("gT", gT), ("gP", gP), ("tau0", tau0), ("tau0/2pi", tau0 / (2 * PI)), ("pi", PI), ("ln2", math.log(2)),
          ("ln3", math.log(3)), ("sqrt2", math.sqrt(2)), ("sqrt3", math.sqrt(3)), ("(2-sqrt3)", 2 - math.sqrt(3)),
          ("(sqrt2-1)", math.sqrt(2) - 1), ("cos(pi/12)", math.cos(PI / 12)), ("sin(pi/12)", math.sin(PI / 12)),
          ("cos(pi/8)", math.cos(PI / 8)), ("sin(pi/8)", math.sin(PI / 8))]
assert len(ATOMS) == 33
SIGNED = [(n, v) for n, v in ATOMS] + [(f"({n})^-1", 1 / v) for n, v in ATOMS]


def ratios(n):
    out = {}
    for a in range(1, n + 1):
        for b in range(1, n + 1):
            f = Fraction(a, b)
            out[f] = f
    return [(str(f), float(f)) for f in sorted(out)]


def times(label, v, rs):
    return [(f"{label}*{rl}", v * rv) for rl, rv in rs]


R36, R6, R12, R4 = ratios(36), ratios(6), ratios(12), ratios(4)
raw0 = list(R36)
raw1 = [e for n, v in SIGNED for e in times(n, v, R6)]
raw2 = [e for n, v in SIGNED for e in times(n, v, R12)]
for (n1, v1), (n2, v2) in itertools.combinations_with_replacement(SIGNED, 2):
    raw2 += times(f"{n1}*{n2}", v1 * v2, R4)
for n, v in ATOMS:
    raw2 += times(f"({n})^2", v * v, R4) + times(f"sqrt({n})", math.sqrt(v), R4)


def dedup(entries, excl):
    """sortiert, relativ 1e-12 doppelte entfernt, excl = bereits belegte Werte (sortiert)."""
    ent = sorted(entries, key=lambda e: e[1])
    vals, names = [], []
    for n, v in ent:
        if vals and abs(v - vals[-1]) <= 1e-12 * abs(v):
            continue
        if len(excl):
            i = np.searchsorted(excl, v)
            if any(0 <= k < len(excl) and abs(excl[k] - v) <= 1e-12 * abs(v) for k in (i - 1, i)):
                continue
        vals.append(v); names.append(n)
    return np.array(vals), names


CAT = {}
CAT["T0"] = dedup(raw0, np.array([]))
CAT["T1"] = dedup(raw1, CAT["T0"][0])
CAT["T2"] = dedup(raw2, np.sort(np.concatenate([CAT["T0"][0], CAT["T1"][0]])))
CAT["T01"] = dedup([(n, v) for k in ("T0", "T1") for n, v in zip(CAT[k][1], CAT[k][0])], np.array([]))
for k in ("T0", "T1", "T2"):
    p(f"{k}: {len(CAT[k][0])} Zahlen (roh {len({'T0': raw0, 'T1': raw1, 'T2': raw2}[k])})")
STAGES = ("T0", "T1", "T2", "T01")


def nearest(cat, a):
    """Index der naechsten Katalogzahl zu |q| = a (Array)."""
    i = np.clip(np.searchsorted(cat, a), 1, len(cat) - 1)
    return np.where(np.abs(cat[i - 1] - a) <= np.abs(cat[i] - a), i - 1, i)


def count_within(cat, lo, hi):
    return np.searchsorted(cat, hi, "right") - np.searchsorted(cat, lo, "left")


rng = np.random.default_rng(636)
ZT = rng.uniform(0.035, 0.045, 2000)
SZ = S["xA"]


def evaluate(label, fun, names, csvrows=None, prefix=None):
    """fun(x-Array) -> Matrix (n_Groessen, len(x)) der Verhaeltnisse q; fuer echte und Zufallsziele."""
    xr = np.array([T[n] for n in TN]); sr = np.array([S[n] for n in TN])
    q = fun(xr); sq = np.abs(fun(xr + sr) - fun(xr - sr)) / 2
    qz = fun(ZT); sqz = np.abs(fun(ZT + SZ) - fun(ZT - SZ)) / 2
    p(f"[{label}] {len(names)} Verhaeltnisse; sigma_q = 0 (x-unabhaengig): {[names[i] for i in np.where(sq.max(axis=1) <= 1e-13 * np.abs(q[:, 0]))[0]]}; "
      f"kleinstes sigma_q/|q| (echt): {np.min(sq / np.abs(q)):.3e}")
    res = {}
    for st in STAGES:
        cat, cn = CAT[st]
        a = np.abs(q)
        hits = count_within(cat, a - 3 * sq, a + 3 * sq)
        az = np.abs(qz)
        hz = count_within(cat, az - 3 * sqz, az + 3 * sqz)
        anyz = (hz > 0).any(axis=0)
        pv = anyz.mean()
        pf = 1 - (1 - pv) ** 3
        real_pairs = (hits > 0).sum(axis=0); real_match = hits.sum(axis=0)
        p(f"[{label}] {st}: strenge Treffer (Paare/Zuordnungen) " +
          ", ".join(f"{n}: {real_pairs[k]}/{real_match[k]}" for k, n in enumerate(TN)) +
          f"; Zufall: p = {pv:.4f}, p_fam = {pf:.4f}, mittlere Zahl Zuordnungen = {hz.sum(axis=0).mean():.4f}")
        for i, k in zip(*np.nonzero(hits)):
            idx = np.arange(np.searchsorted(cat, a[i, k] - 3 * sq[i, k], "left"), np.searchsorted(cat, a[i, k] + 3 * sq[i, k], "right"))
            for m in idx:
                p(f"   TREFFER {st}: {names[i]} bei {TN[k]}: q = {q[i, k]:+.14f} ~ {cn[m]} = {cat[m]:.14f}, {(a[i, k] - cat[m]) / sq[i, k]:+.3f} sigma_q")
        c1 = count_within(cat, a * 0.99, a * 1.01).sum(axis=0)
        c1z = count_within(cat, az * 0.99, az * 1.01).sum(axis=0).mean()
        p(f"[{label}] {st}: grob 1 %: " + ", ".join(f"{n}: {c1[k]}" for k, n in enumerate(TN)) + f"; Erwartung (Zufallsziele): {c1z:.1f}")
        res[st] = (real_pairs, pf)
    for st in ("T0", "T1"):
        cat, cn = CAT[st]
        a = np.abs(q)
        m = nearest(cat, a)
        d = np.abs(a - cat[m]) / sq
        order = np.argsort(d, axis=None)[:10]
        p(f"[{label}] zehn naechste Kandidaten {st}:")
        for o in order:
            i, k = np.unravel_index(o, d.shape)
            p(f"   {names[i]} | {TN[k]} | q = {q[i, k]:+.12f} | {cn[m[i, k]]} = {cat[m[i, k]]:.12f} | {d[i, k]:.4g} sigma_q (rel {abs(a[i, k] - cat[m[i, k]]) / a[i, k]:.2e})")
    if csvrows is not None:
        for i, nm in enumerate(names):
            for k, n in enumerate(TN):
                row = [prefix, nm, n, f"{q[i, k]:.15e}", f"{sq[i, k]:.6e}"]
                for st in ("T0", "T1"):
                    cat, cn = CAT[st]
                    mm = nearest(cat, np.array(abs(q[i, k])))
                    row += [cn[mm], f"{cat[mm]:.15e}", f"{abs(abs(q[i, k]) - cat[mm]) / sq[i, k]:.6g}"]
                csvrows.append(row)
    return q, sq


# =================================================================== Teil c
p("\n" + "=" * 100)
p("Teil c: q*_ij = -U_i'(T)/U_j'(T), 231 Paare; c2: 36 Verhaeltnisse der neun Groessen")
p("=" * 100)
PAIRS = list(itertools.combinations(range(22), 2))
assert len(PAIRS) == 231
skip = [(i, j) for i, j in PAIRS if min(abs(dU(j, T[n])) for n in TN) < 1e-12]
p(f"uebersprungene Paare (|U_j'| < 1e-12): {[(LN[i], LN[j]) for i, j in skip]}")
USE = [pr for pr in PAIRS if pr not in skip]


def qfun(x):
    D = np.array([dU(i, x) for i in range(22)])
    return np.array([-D[i] / D[j] for i, j in USE])


csvrows = []
pnames = [f"({LN[i]}, {LN[j]})" for i, j in USE]
q, sq = evaluate("c", qfun, pnames, csvrows, "c")
for m, (i, j) in enumerate(USE):
    for k, n in enumerate(TN):
        val(f"Q_{n}_{i + 1:02d}_{j + 1:02d}", q[m, k])
p("\nKontrollen (nicht blind):")
for a_, b_, exp in (("cos 2x", "sin 2x", 0.0793204104), ("cos 2x", "cos(pi/4-3x)", 0.0852479)):
    m = USE.index((LN.index(a_), LN.index(b_)))
    p(f"  ({a_}, {b_}): |q*(x_A)| = {abs(q[m, 0]):.10f}, erwartet {exp}")
p("\nSechs benannte Paare, q* an allen drei Zielen:")
for a_, b_ in (("cos 2x", "sin 2x"), ("cos 2x", "cos(pi/4-3x)"), ("cos 2x", "sin 3x"), ("cos 2x", "sin 6x"), ("cos(pi/4-3x)", "sin 3x"), ("sin 6x", "cos 6x")):
    i, j = LN.index(a_), LN.index(b_)
    m = USE.index((i, j) if i < j else (j, i))
    qq = q[m] if i < j else 1 / q[m]
    p(f"  ({a_}, {b_}): " + ", ".join(f"{n}: {qq[k]:+.12f} +- {sq[m, k] if i < j else sq[m, k] / q[m, k] ** 2:.2e}" for k, n in enumerate(TN)))


def nine(x):
    x = np.asarray(x, float)
    kap = 4 * math.sqrt(2 / 3) * np.sin(x / 2)
    g6 = []
    for t in x:
        al = np.abs(M.eig_sorted(Mmat(float(t)))[0]); g6.append(al[0] / al.mean())
    return np.array([x, kap, 1 - np.sqrt(1 - kap ** 2 / 3), 1 - np.cos(x) + np.sin(x), np.array(g6), np.tan(2 * x), np.tan(3 * x),
                     np.sin(3 * x), np.sin(6 * x)])


NINE = ["x", "kappa", "1-rho", "1-cos x+sin x", "g6", "tan 2x", "tan 3x", "sin 3x", "sin 6x"]
RP = list(itertools.combinations(range(9), 2))


def rfun(x):
    Y = nine(x)
    return np.array([Y[i] / Y[j] for i, j in RP])


p("")
qc2, sqc2 = evaluate("c2", rfun, [f"{NINE[i]} / {NINE[j]}" for i, j in RP], csvrows, "c2")
for m, (i, j) in enumerate(RP):
    for k, n in enumerate(TN):
        val(f"R_{n}_{i + 1}_{j + 1}", qc2[m, k])

with open(HERE / "k911_qstar.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["teil", "terme", "ziel", "q", "sigma_q", "T0_ausdruck", "T0_wert", "T0_abstand_sigma_q", "T1_ausdruck", "T1_wert", "T1_abstand_sigma_q"])
    w.writerows(csvrows)


# =================================================================== Teil d
p("\n" + "=" * 100)
p("Teil d (Ergaenzung, kein Kriterium): d1 ganzzahlige Relationen (Hoehe <= 12), d2 g(T) gegen den Katalog")
p("=" * 100)
GF = [("x", lambda x: x), ("2 sin(x/2)", lambda x: 2 * np.sin(x / 2)), ("tan x", np.tan), ("tan 2x", lambda x: np.tan(2 * x)),
      ("tan 3x", lambda x: np.tan(3 * x)), ("tan 6x", lambda x: np.tan(6 * x)), ("1-cos x+sin x", lambda x: 1 - np.cos(x) + np.sin(x))]
beta = 0.549405640974529
alpha, eps = math.atan(beta), math.atanh(beta)
gM = (1 + beta ** 2) / (1 - beta ** 2) * gT
BASES = [("{1,pi}", ["1", "pi"], [1, PI]), ("{1,pi,ln2,ln3}", ["1", "pi", "ln2", "ln3"], [1, PI, math.log(2), math.log(3)]),
         ("{1,r2,r3,r6}", ["1", "r2", "r3", "r6"], [1, math.sqrt(2), math.sqrt(3), math.sqrt(6)]),
         ("{1,b,b^2}", ["1", "b", "b^2"], [1, beta, beta ** 2]),
         ("{1,al,eps,tau0}", ["1", "al", "eps", "tau0"], [1, alpha, eps, tau0]),
         ("{1,gT,gM,gP}", ["1", "gT", "gM", "gP"], [1, gT, gM, gP]), ("{1,pi,al,tau0}", ["1", "pi", "al", "tau0"], [1, PI, alpha, tau0])]
p(f"beta = {beta}, alpha = {alpha:.15f}, eps = {eps:.15f}, gM = {gM:.15f}, gT = {gT:.15f}, gP = {gP}")
allx = np.concatenate([[T[n] for n in TN], ZT])
vals_g = [f(allx) for _, f in GF]
lo, hi = min(v.min() for v in vals_g) - 1e-3, max(v.max() for v in vals_g) + 1e-3
p(f"Wertebereich der g: [{lo:.4f}, {hi:.4f}]")
HMIN = {}
rand_min = 99
rand_min_where = None
rel_found = []
rng_a = np.arange(-12, 13)
for bname, blab, bv in BASES:
    n = len(bv)
    grids = np.meshgrid(*([rng_a] * n), indexing="ij")
    coef = np.stack([g.ravel() for g in grids], axis=1).astype(np.int8)
    del grids
    s = coef.astype(np.float64) @ np.array(bv, float)
    hc = np.abs(coef).max(axis=1)
    V, Hh, A0, IDX = [], [], [], []
    for a0 in range(1, 13):
        v = -s / a0
        m = np.where((v >= lo) & (v <= hi))[0]
        V.append(v[m]); Hh.append(np.maximum(hc[m], a0).astype(np.int8)); A0.append(np.full(len(m), a0, np.int8)); IDX.append(m.astype(np.int32))
    V, Hh, A0, IDX = map(np.concatenate, (V, Hh, A0, IDX))
    o = np.argsort(V, kind="stable"); V, Hh, A0, IDX = V[o], Hh[o], A0[o], IDX[o]
    p(f"{bname}: {len(V)} Werte im Bereich")
    for gi, (gname, f) in enumerate(GF):
        xr = np.array([T[t] for t in TN]); sr = np.array([S[t] for t in TN])
        for xv, sv, labels in ((xr, sr, TN), (ZT, np.full(2000, SZ), None)):
            gv = f(xv); sg = np.abs(f(xv + sv) - f(xv - sv)) / 2
            L_ = np.searchsorted(V, gv - 3 * sg, "left"); R_ = np.searchsorted(V, gv + 3 * sg, "right")
            for k in np.where(R_ > L_)[0]:
                w = L_[k] + int(np.argmin(Hh[L_[k]:R_[k]]))
                h = int(Hh[w])
                if labels is None:
                    if h < rand_min:
                        rand_min, rand_min_where = h, (gname, bname, float(xv[k]))
                    HMIN.setdefault(("zufall", gname, bname), []).append(h)
                else:
                    a = coef[IDX[w]]
                    a0 = int(A0[w])
                    rel = f"{a0}*g + " + " + ".join(f"({int(c)})*{l}" for c, l in zip(a, blab)) + " = 0"
                    HMIN[(labels[k], gname, bname)] = h
                    rel_found.append((h, labels[k], gname, bname, rel, float((V[w] - gv[k]) / sg[k])))
    del coef, s, hc, V, Hh, A0, IDX
p("\nh_min je (Ziel, g, Basis); '-' = keine Relation mit Hoehe <= 12 innerhalb 3 sigma")
for tn in TN:
    p(f"  Ziel {tn}:  " + " | ".join(b[0] for b in BASES))
    for gname, _ in GF:
        p(f"    {gname:14s} " + " | ".join(str(HMIN.get((tn, gname, b[0]), "-")) for b in BASES))
p("Zufallsziele: Zahl der Ziele (von 2000) mit Relation und kleinste Hoehe je (g, Basis):")
for b in BASES:
    p(f"  {b[0]:18s} " + "; ".join(f"{g}: {len(HMIN.get(('zufall', g, b[0]), []))}/{min(HMIN.get(('zufall', g, b[0]), [0])) if HMIN.get(('zufall', g, b[0])) else '-'}" for g, _ in GF))
p(f"Minimum h ueber alle Zufallsziele und Kombinationen: {rand_min} bei {rand_min_where}")
real_min = min([r[0] for r in rel_found], default=None)
p(f"Minimum h ueber die echten Ziele: {real_min};  auffaellig (echt < alle Zufallsziele): {real_min is not None and real_min < rand_min}")
p("gefundene Relationen der echten Ziele (kleinste Hoehe je Kombination):")
for r in sorted(rel_found):
    p(f"  h = {r[0]:2d} | {r[1]} | g = {r[2]} | {r[3]} | {r[4]} | Rest {r[5]:+.3f} sigma")

p("\nd2: g(T) direkt gegen T0, T1, T2")


def gfun(x):
    x = np.asarray(x, float)
    return np.array([f(x) for _, f in GF])


evaluate("d2", gfun, [g for g, _ in GF])
for gi, (gname, f) in enumerate(GF):
    for n in TN:
        val(f"D_{n}_{gi + 1}", float(f(T[n])))


# =================================================================== Bild
import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

plt.rcParams.update({"font.size": 9})
SHORT = ["g1 sin²θ₁₂", "g2 sin²θ₁₃", "g3 sin²θ₂₃", "g4 sin δ", "g5 Jarlskog", "g6 λ₀/λ̄", "g7 det M", "g8 (1+ρ²)/3",
         "g9 (λ₂/λ₁)²", "g10 Δm²-Verh."]
COL = {"xA": "#0072B2", "xC": "#D55E00", "xS": "#009E73"}
LS = {"xA": "-", "xC": "-", "xS": "-"}
fig, (ax, bx) = plt.subplots(2, 1, figsize=(6, 4.5), dpi=300, gridspec_kw=dict(height_ratios=[1.6, 1.0]), layout="constrained")


def decorate(a, lo_, hi_):
    for d in (0.0, 7.5, 15.0):
        a.axvline(d, color="0.6", lw=0.7, zorder=1)
    a.axvline(2.5, color="0.35", lw=0.9, ls="--", zorder=1)
    for n in TN:
        a.axvline(math.degrees(T[n]), color=COL[n], lw=1.1, ls=LS[n], zorder=2)
    for j, x, art, v, c2 in points:
        d = math.degrees(x)
        if lo_ <= d <= hi_:
            mk = "o" if art in ("Maximum", "Minimum") else "D"
            a.plot(d, 9 - j, mk, ms=4.5 if mk == "o" else 8, color="black", mfc="black" if mk == "o" else "none", zorder=3)
    a.set_xlim(lo_, hi_)


decorate(ax, -0.3, 15.3)
ax.set_yticks(range(10)); ax.set_yticklabels(SHORT[::-1]); ax.set_ylim(-0.7, 9.7)
ax.set_title("Ausgezeichnete Punkte der Terme und gemessener Versatz", fontsize=10)
ax.set_xlabel("x (Grad)")
decorate(bx, 2.0, 2.7)
bx.set_yticks(range(10)); bx.set_ylim(-0.7, 9.7); bx.set_yticklabels([])
bx.set_yticks([]); bx.set_xlabel("x (Grad), Ausschnitt 2,0° bis 2,7°")
for n, lab, yy, ha, off in (("xA", "x_A", 7.6, "right", -0.006), ("xC", "x_C", 4.4, "right", -0.006), ("xS", "x_S", 1.2, "left", 0.006)):
    d = math.degrees(T[n])
    txt = f"$x_{n[1]}$ = {d:.4f}°".replace(".", ",")
    if n == "xC":      # zwischen x_A und x_S ist kein Platz: Text links, Zeiger zur Linie
        bx.annotate(txt, (d, yy), xytext=(2.14, yy), color=COL[n], ha="center", va="center", fontsize=9,
                    arrowprops=dict(arrowstyle="->", color=COL[n], lw=0.8, shrinkB=0))
    else:
        bx.text(d + off, yy, txt, color=COL[n], ha=ha, va="center", fontsize=9)
bx.text(2.494, 8.3, "π/72 = 2,5°", ha="right", va="center", fontsize=9, color="0.2")
for d, v in [(math.degrees(x), 9 - j) for j, x, art, _, _ in points if 2.0 <= math.degrees(x) <= 2.7]:
    bx.annotate(SHORT[9 - v], (d, v), xytext=(4, 0), textcoords="offset points", va="center", fontsize=9)
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402

bx.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.1f}".replace(".", ",")))

hand = [Line2D([], [], color=COL[n], lw=1.2, label=f"$x_{n[1]}$") for n in TN]
hand += [Line2D([], [], color="0.6", lw=0.8, label="0°, 7,5°, 15° (Terme)"), Line2D([], [], color="0.35", ls="--", label="π/72"),
         Line2D([], [], color="black", marker="o", ls="", ms=4.5, label="stationär"),
         Line2D([], [], color="black", marker="D", ls="", ms=4.5, label="Schnitt", mfc="none")]
fig.legend(handles=hand, loc="outside lower center", ncol=4, fontsize=9, frameon=False)
fig.savefig(HERE / "k911_punkte.png", dpi=300)

(HERE / "k911_out.txt").write_text("\n".join(OUT) + "\n", encoding="utf-8")
