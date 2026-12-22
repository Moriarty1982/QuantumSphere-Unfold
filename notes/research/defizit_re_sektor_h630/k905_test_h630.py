"""k905 (Test H630): welcher Versatz gehoert in den Re-Sektor. Vorab_H630_Defizit_Re_Sektor.md (Commit 9385b47).

Aufruf (beliebiger Ort): python3 k905_test_h630.py   (schreibt k905_out.txt neben dieses Skript und auf stdout)

Aus k525_modell (relativ importiert): P0, brannen, phi_from_masses, Cmat, E1, E2, solve_charged, mixing, full_model,
h227, START_D.  delta_from_masses (k426), R_NO, x_nu_of_R: wortgleich aus k903 uebernommen.  full_fit: wie
k903.full_delta, mit dem Versatz x als Argument.  Messwerte der Winkel: k729_strom_massenterm_h498.py Z. 29-31 (MEAS).
"""
import itertools
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, least_squares

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent / "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as M  # noqa: E402

OUT = []


def p(s=""):
    OUT.append(s)
    print(s)


try:
    mem = {l.split(":")[0]: int(l.split()[1]) for l in open("/proc/meminfo")}
    MEMTXT = f"MemAvailable {mem['MemAvailable'] / 1e6:.2f} GB"
except OSError:
    MEMTXT = "nicht ermittelbar (kein /proc/meminfo)"

# ------------------------------------------------------------------ Eingaben
POLE = np.array([0.51099895, 105.6583755, 1776.93])
POLE_E = np.array([0.00000000015, 0.0000023, 0.09])
MZ = np.array([0.486570161, 102.7181359, 1746.24])      # Xing-Zhang-Zhou 2008, wie k426_test_h213.py (H213c)
MZ_E = np.array([0.000000042, 0.0000092, 0.20])
DATA = {"D1": (7.537e-5, 0.097e-5, 2.511e-3, 0.0205e-3),  # NuFIT 6.1 mit SK, NO
        "D2": (7.537e-5, 0.097e-5, 2.521e-3, 0.022e-3)}   # ohne SK
MEAS = {"s12": (0.3036, 0.0064), "s13": (0.02248, 0.00056), "s23": (0.470, 0.017)}
SEED, NMC, NRAND = 630, 1_000_000, 2000
K0 = 2.0 / 3.0
MASSES = tuple(POLE)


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
        sp = s[list(pe)]
        mu = sp.mean()
        c = sum(sp[k] * np.exp(-2j * np.pi * k / 3) for k in range(3)) * 2 / 3 / mu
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


p("=" * 100)
p("k905 / H630: welcher Versatz gehoert in den Re-Sektor")
p("=" * 100)
p(f"freier Arbeitsspeicher vor dem Lauf: {MEMTXT}")

# ------------------------------------------------------------------ Varianten
X, SX = {}, {}
X["A"] = M.phi_from_masses(POLE[0], POLE[1], K0)
SX["A"] = num_sigma(lambda m: M.phi_from_masses(m[0], m[1], K0), POLE, POLE_E, (1000, 1000, 1))
X["C"] = x_C_of(X["A"])
SX["C"] = num_sigma(lambda m: x_C_of(M.phi_from_masses(m[0], m[1], K0), tuple(m)), POLE, POLE_E, (1000, 1000, 1))
X["S"], nit = selfcons(POLE)
SX["S"] = num_sigma(lambda m: selfcons(m)[0], POLE, POLE_E, (1000, 1000, 1))
X["Z"] = np.pi / 12 - delta_from_masses(MZ)[2]
SX["Z"] = num_sigma(lambda m: np.pi / 12 - delta_from_masses(m)[2], MZ, MZ_E, (1, 1, 1))
p("\nVersatz je Variante:")
for k in "ACSZ":
    p(f"x_{k} = {X[k]:.14f}   sigma = {SX[k]:.3e}")
p(f"V_S: Fixpunkt x' = pi/12 - (delta_e(x) - 2pi/3), Start x_A, {nit} Schritte (H496 k727: 0,0413848167)")
p("V_Z: laufende Massen bei M_Z (MeV) 0.486570161, 102.7181359, 1746.24 (Xing-Zhang-Zhou 2008, k426_test_h213.py Z. MZ)")

# ------------------------------------------------------------------ Daten / MC
rng = np.random.default_rng(SEED)
Z21 = rng.standard_normal(NMC); Z31 = rng.standard_normal(NMC)
NU = {}
for name, (d21, s21, d31, s31) in DATA.items():
    R = d21 / d31
    sR = R * math.hypot(s21 / d21, s31 / d31)
    xn = x_nu_of_R(R)
    lin = (x_nu_of_R(R - sR) - x_nu_of_R(R + sR)) / 2
    Rs = (d21 + s21 * Z21) / (d31 + s31 * Z31)
    grid = np.linspace(Rs.min() * 0.999, Rs.max() * 1.001, 4001)
    xs = np.interp(Rs, grid, np.array([x_nu_of_R(r) for r in grid]))
    q16, q84 = np.percentile(xs, [15.865525, 84.134475])
    NU[name] = dict(R=R, sR=sR, x=xn, lin=lin, mc=(q84 - q16) / 2, d31=d31)
    p(f"\n{name}: R = {R:.14f}, sigma_R = {sR:.14f}, x_nu = {xn:.14f}, sigma_x lin = {lin:.10f}, sigma_x MC(Saat {SEED}) = {(q84 - q16) / 2:.10f}")


def z_of(name, k, sig="mc"):
    n = NU[name]
    return (n["x"] - X[k]) / math.hypot(n[sig], SX[k])


npass = nfail = 0


def chk(label, ok):
    global npass, nfail
    npass += bool(ok); nfail += (not ok)
    p(f"{'PASS' if ok else 'FAIL'}  {label}")


# ------------------------------------------------------------------ a
p("\n" + "=" * 100)
p("Teil a: R, z_R, Massen.  z_R = (x_nu - x_V)/hypot(sigma_x, sigma_xV) wie k903 (x-Raum; positiv = R_V > R_obs);")
p("zR_R = (R_V - R_obs)/sigma_R (R-Raum, nur berichtet)")
p("=" * 100)
RES = {}
for k in "ACSZ":
    row = dict(R=R_NO(np.pi / 6 - X[k]))
    pp = dict(M.P0); pp["phi"] = X[k]
    h = M.h227(pp)                                          # dm31 = 2.511e-3 (D1), Mischungsdaten 0.307/0.022 wie Register
    row.update(h)
    assert abs(h["R"] - row["R"]) < 1e-12
    RES[k] = row
    p(f"\nV_{k}: R_{k} = {row['R']:.14f}")
    for name in DATA:
        zm, zl, zr = z_of(name, k), z_of(name, k, "lin"), (row["R"] - NU[name]["R"]) / NU[name]["sR"]
        row[name] = (zm, zl, zr)
        p(f"zR_{k}_{name} = {zm:.10f}   linear: {zl:.10f}   R-Raum: {zr:.10f}")
    p(f"m1_{k} = {h['m1']:.12f} meV\nm2_{k} = {h['m2']:.12f} meV\nm3_{k} = {h['m3']:.12f} meV")
    p(f"sum_{k} = {h['sum']:.12f} meV\nmbeta_{k} = {h['mbeta']:.12f} meV   (Mischungsdaten 0.307/0.022 wie Register H227; Ordnung {h['ordering']})")
p("")
chk(f"a: V_A |z_R(D1)| = {abs(RES['A']['D1'][0]):.4f} gegen 1,78 (+-0,02)", abs(abs(RES['A']['D1'][0]) - 1.78) <= 0.02)
chk(f"a: V_C |z_R(D1)| = {abs(RES['C']['D1'][0]):.4f} gegen 1,00 (+-0,02)", abs(abs(RES['C']['D1'][0]) - 1.00) <= 0.02)
p(f"a, Zusatz: alle Varianten mehr als 3 sigma neben D1 oder D2: {all(abs(RES[k][n][0]) > 3 for k in 'ACSZ' for n in DATA)}")

# ------------------------------------------------------------------ b
p("\n" + "=" * 100)
p("Teil b: Mischung des vollen Modells.  b1: N-hat mit x_V, P mit x_A.  b2: x_V in P und N-hat (rho, delta_e neu).")
p("Geladener Fit immer an die Polmassen (Bestandscode).  Messwerte: s12 0.3036(64) JUNO 2026, s13 0.02248(56) NuFIT 6.1,")
p("s23 0.470(17) (k729_strom_massenterm_h498.py Z. 29-31).  chi2 = z_R(D1,MC)^2 + Summe der drei Zugquadrate.")
p("=" * 100)
MIX = {}
PA = pert(X["A"])[0]
for k in "ACSZ":
    for f in ("b1", "b2"):
        if f == "b1":
            o = M.mixing(PA, X[k], MASSES, K0, 1)
            rho, de = full_fit(X["A"])
        else:
            pp = dict(M.P0); pp["phi"] = X[k]
            o = M.full_model(pp)
            rho, de = full_fit(X[k])
        pulls = {q: (o[q] - MEAS[q][0]) / MEAS[q][1] for q in MEAS}
        zR = RES[k]["D1"][0]
        chi = zR ** 2 + sum(v * v for v in pulls.values())
        MIX[(k, f)] = dict(o=o, pulls=pulls, chi=chi, zR=zR)
        p(f"\nV_{k}/{f}: rho = {rho:.10f}, delta_e = {math.degrees(de):.7f} Grad")
        p(f"s12_{k}{f} = {o['s12']:.12f}\ns13_{k}{f} = {o['s13']:.12f}\ns23_{k}{f} = {o['s23']:.12f}\ndcp_{k}{f} = {o['dcp']:.10f}")
        p(f"  Zuege: z_R {zR:+.4f}, s12 {pulls['s12']:+.4f}, s13 {pulls['s13']:+.4f}, s23 {pulls['s23']:+.4f}")
        p(f"chi2_{k}{f} = {chi:.10f}")
p("\nTabelle (z_R, z12, z13, z23, chi2, |delta_CP| Grad):")
for (k, f), m in MIX.items():
    d = m["o"]["dcp"]
    p(f"  V_{k}/{f}: {m['zR']:+7.3f} {m['pulls']['s12']:+7.3f} {m['pulls']['s13']:+7.3f} {m['pulls']['s23']:+7.3f}  chi2 {m['chi']:8.4f}   dCP {min(d, 360 - d):.3f}")
order = sorted(MIX, key=lambda t: MIX[t]["chi"])
best = order[0]
nxt_other = min(MIX[t]["chi"] for t in MIX if t[0] != best[0])
p(f"\nkleinstes chi2: V_{best[0]}/{best[1]} = {MIX[best]['chi']:.4f}; naechstes chi2 einer anderen Variante (beliebige Fassung): {nxt_other:.4f}; Abstand {nxt_other - MIX[best]['chi']:.4f}")
for f in ("b1", "b2"):
    s = sorted((MIX[(k, f)]["chi"], k) for k in "ACSZ")
    p(f"nur innerhalb {f}: kleinstes V_{s[0][1]} = {s[0][0]:.4f}, naechstes V_{s[1][1]} = {s[1][0]:.4f}, Abstand {s[1][0] - s[0][0]:.4f}")
win = []
for (k, f), m in MIX.items():
    gap = min(MIX[t]["chi"] for t in MIX if t[0] != k) - m["chi"]
    allz = max(abs(m["zR"]), *(abs(v) for v in m["pulls"].values()))
    if gap >= 4 and allz <= 2:
        win.append((k, f))
chk(f"b: eine Variante/Fassung mit chi2 um >= 4 unter jeder anderen Variante und alle vier |Zug| <= 2 (Treffer: {win})", bool(win))
p("Kontrolle V_A/b1 gegen Register (0.30405 / 0.49449 / 0.02180 / 101.5):")
o = MIX[("A", "b1")]["o"]
chk(f"b-Kontrolle: {o['s12']:.5f} / {o['s23']:.5f} / {o['s13']:.5f} / {min(o['dcp'], 360 - o['dcp']):.1f}",
    abs(o["s12"] - 0.30405) < 6e-6 and abs(o["s23"] - 0.49449) < 6e-6 and abs(o["s13"] - 0.02180) < 6e-6
    and abs(min(o["dcp"], 360 - o["dcp"]) - 101.5) < 0.05)
p("Zusatz (nicht in der Vorab-Notiz, kein Kriterium): Differenzen der chi2 bleiben bei s23-Messwert 0.561 (ohne SK, +0,012/-0,015; Vorab_H42):")
for (k, f), m in MIX.items():
    z = (m["o"]["s23"] - 0.561) / (0.015)
    p(f"  V_{k}/{f}: z23' = {z:+.3f}, chi2' = {m['chi'] - m['pulls']['s23'] ** 2 + z * z:.4f}")

# ------------------------------------------------------------------ c
p("\n" + "=" * 100)
p("Teil c: eigene Stoerung im Re-Sektor.  M_nu = C(rho_nu, pi/6 - x_A) + s kappa (cos a E1 + sin a E2), a = -a0' - x_A/2,")
p("kappa = lambda 6 sqrt(2/3) sin(x_A/2).  Eigenwerte r_i = vorzeichenbehaftete Wurzeln, m_i ~ r_i^2, Ordnung nach m.")
p("=" * 100)
xa = X["A"]
kapn = pert(xa)[1]
rho_k = math.sqrt(1 - kapn ** 2 / 3)
p(f"kappa_nu = {kapn:.14f}\nrho_nu(kappa) = {rho_k:.14f}")


def spec(rho, s, kap, a):
    Mn = M.Cmat(rho, np.pi / 6 - xa) + s * kap * (math.cos(a) * M.E1 + math.sin(a) * M.E2)
    r = np.linalg.eigvalsh(Mn)
    r = r[np.argsort(r * r)]
    m = r * r
    return r, (m[1] ** 2 - m[0] ** 2) / (m[2] ** 2 - m[0] ** 2)


assert abs(spec(1, 1, 0, 0)[1] - R_NO(np.pi / 6 - xa)) < 1e-12
window = {}
for name in DATA:
    n = NU[name]
    s = math.hypot(n["mc"], SX["A"])
    window[name] = tuple(sorted((R_NO(np.pi / 6 - (n["x"] - s)), R_NO(np.pi / 6 - (n["x"] + s)))))
    p(f"|z_R({name})| <= 1  <=>  R in [{window[name][0]:.10f}, {window[name][1]:.10f}]")


def zz(R, name):
    n = NU[name]
    try:
        x = x_nu_of_R(R)
    except ValueError:
        return float("nan"), float("nan"), (R - n["R"]) / n["sR"]
    return x, (n["x"] - x) / math.hypot(n["mc"], SX["A"]), (R - n["R"]) / n["sR"]


Cres, hits = {}, []
i = 0
for a0 in (30, 60):
    for s in (1, -1):
        for rl, rho in (("rho1", 1.0), ("rhok", rho_k)):
            i += 1
            r, R = spec(rho, s, kapn, math.radians(-a0) - xa / 2)
            x, z, zr = zz(R, "D1")
            _, z2, zr2 = zz(R, "D2")
            Cres[i] = dict(R=R, x=x, z=z)
            inw = window["D1"][0] <= R <= window["D1"][1]
            p(f"\nc{i}: a0' = {a0}, s = {s:+d}, {rl}: Wurzeln (nach m geordnet) {r[0]:+.10f} {r[1]:+.10f} {r[2]:+.10f}; m2-m1 < m3-m2 (m^2): {R < 0.5}")
            p(f"R_c{i} = {R:.14f}")
            p(f"  x_nu wirksam = {x:.10f}; z_R(D1) = {z:+.4f} (R-Raum {zr:+.4f}); z_R(D2) = {z2:+.4f} (R-Raum {zr2:+.4f}); |z_R(D1)| <= 1: {inw}")
            if inw:
                hits.append(i)
p("")
chk(f"c: mindestens eine der 8 Varianten mit |z_R(D1)| <= 1 (Treffer: {['c%d' % h for h in hits]})", bool(hits))

p("\nZufallskontrolle: 2000 Stoerungen, a0' gleichverteilt [0,360), Staerke kappa*u, u gleichverteilt [0,2], Saat 630, s = +1")
p("(s = -1 ist a0' + 180).  rho ist in der Vorab-Notiz fuer die Kontrolle nicht festgelegt: drei Fassungen.")
rg = np.random.default_rng(SEED)
A0 = rg.uniform(0, 360, NRAND); U = rg.uniform(0, 2, NRAND); CH = rg.integers(0, 2, NRAND)
fr = {}
for lab in ("rho=1", "rho aus kappa*u", "rho zufaellig 1 oder aus kappa*u"):
    c1 = c2 = cr = 0
    for a0, u, ch in zip(A0, U, CH):
        k_ = kapn * u
        rk = math.sqrt(1 - k_ ** 2 / 3)
        rho = 1.0 if lab == "rho=1" else rk if lab == "rho aus kappa*u" else (rk if ch else 1.0)
        R = spec(rho, 1, k_, math.radians(-a0) - xa / 2)[1]
        c1 += window["D1"][0] <= R <= window["D1"][1]
        c2 += window["D2"][0] <= R <= window["D2"][1]
        cr += abs(R - NU["D1"]["R"]) <= NU["D1"]["sR"]
    fr[lab] = c1 / NRAND
    p(f"  {lab:34s}: Anteil |z_R(D1)| <= 1: {c1 / NRAND:.4f}; D2: {c2 / NRAND:.4f}; D1 im R-Raum: {cr / NRAND:.4f}")
p(f"c als Befund (Treffer und Anteil < 0,05): {bool(hits) and max(fr.values()) < 0.05}  (Anteile {[round(float(v), 4) for v in fr.values()]})")

p("\nNachtraeglich bemerkt (nicht in der Vorab-Notiz): das Spektrum haengt nicht von a ab (also nicht von a0' und s).")
for rl, rho in (("rho1", 1.0), ("rhok", rho_k)):
    dets, Rs_ = [], []
    for t in np.radians(np.arange(0, 360, 5)):
        dets.append(np.linalg.det(M.Cmat(rho, np.pi / 6 - xa) + kapn * (math.cos(t) * M.E1 + math.sin(t) * M.E2)).real)
        Rs_.append(spec(rho, 1, kapn, t)[1])
    p(f"  {rl}: a = 0..355 Grad (72 Werte): Spannweite det = {max(dets) - min(dets):.2e}, Spannweite R = {max(Rs_) - min(Rs_):.2e}")
p("  Die 8 Varianten sind damit nur 2 verschiedene Spektren; die Zufallskontrolle haengt nur an u (und der rho-Fassung).")
for rl in ("rho=1", "rho aus kappa*u"):
    us = np.linspace(0, 2, 200001)[::100]
    inn = [u for u in us if window["D1"][0] <= spec(1.0 if rl == "rho=1" else math.sqrt(1 - (kapn * u) ** 2 / 3), 1, kapn * u, 0.0)[1] <= window["D1"][1]]
    p(f"  {rl}: |z_R(D1)| <= 1 fuer u in [{min(inn):.3f}, {max(inn):.3f}] (Raster 0,001)" if inn else f"  {rl}: kein u in [0, 2]")

# ------------------------------------------------------------------ d
p("\n" + "=" * 100)
p("Teil d (Zusatz, kein Urteil): JUNO-Ziele dm21 0,3 %, dm31 0,2 % (wie H628, nicht am Original geprueft), D1")
p("=" * 100)
sRf = NU["D1"]["R"] * math.hypot(0.003, 0.002)
p(f"sigma_R_future = {sRf:.14f}")
for i_, j_ in itertools.combinations("ACSZ", 2):
    a, b = RES[i_], RES[j_]
    p(f"V_{i_} - V_{j_}: |dR|/sigma_R(Zukunft) = {abs(a['R'] - b['R']) / sRf:.4f}; |dR|/sigma_R(heute) = {abs(a['R'] - b['R']) / NU['D1']['sR']:.4f}; "
      f"d(Sigma m) = {a['sum'] - b['sum']:+.6f} meV; d(m_beta) = {a['mbeta'] - b['mbeta']:+.6f} meV")
for k in "ACSZ":
    p(f"V_{k} gegen heutigen D1-Zentralwert in sigma_R(Zukunft): {(RES[k]['R'] - NU['D1']['R']) / sRf:+.4f}")

# ------------------------------------------------------------------ e (Rechenteil)
p("\n" + "=" * 100)
p("Teil e (Rechnung): K und Brannen-Phase der Eigenwerte von M = C + P gegen die von C allein (V_A, P mit x_A)")
p("=" * 100)


def phase_K(ev):
    r = np.array(ev, float)
    Kk = (r ** 2).sum() / r.sum() ** 2
    best = None
    for pe in itertools.permutations(range(3)):
        sp = r[list(pe)]
        c = sum(sp[k] * np.exp(-2j * np.pi * k / 3) for k in range(3)) * 2 / 3 / sp.mean()
        a, d = abs(c), np.angle(c) % (2 * np.pi)
        if best is None or abs(d - 0.2222) < abs(best[1] - 0.2222):
            best = (a, d)
    return Kk, best[1], best[0]


mtK = M.koide_tau(M.P0)
for lab, ms in (("gemessene Polmassen", MASSES), ("Koide-Seed-Massen (m_tau aus K=2/3)", (POLE[0], POLE[1], mtK))):
    rho, de = full_fit(X["A"], ms)
    P = pert(X["A"])[0]
    evM = np.linalg.eigvalsh(M.Cmat(rho, de) + P)
    evC = np.linalg.eigvalsh(M.Cmat(rho, de))
    KM, dM, aM = phase_K(evM)
    KC, dC, aC = phase_K(evC)
    tag = "pole" if ms == MASSES else "seed"
    p(f"\n{lab}: m_tau = {ms[2]:.6f} MeV; rho = {rho:.10f}; Eigenwerte M {evM}; Eigenwerte C {evC}")
    p(f"  M: K_M_{tag} = {KM:.14f} (K - 2/3 = {KM - K0:+.3e}), Amplitude a = {aM:.10f}, delta = {dM:.12f}, x_M_{tag} = {np.pi / 12 - dM:.12f}")
    p(f"  C: K_C_{tag} = {KC:.14f} (K - 2/3 = {KC - K0:+.3e}), Amplitude a = {aC:.10f}, x_C_{tag} = {np.pi / 12 - (de - 2 * np.pi / 3):.12f}, Phase der Eigenwerte {dC:.12f} -> pi/12 - = {np.pi / 12 - dC:.12f}")

p(f"\nBilanz: {npass} PASS, {nfail} FAIL")
(HERE / "k905_out.txt").write_text("\n".join(OUT) + "\n", encoding="utf-8")
