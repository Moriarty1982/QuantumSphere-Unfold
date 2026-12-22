"""k908 (Test H633): Woher kommt die Bindung von Phi_e an gamma_M (H102)?  Vorab_H633_Bindung_Phi_e.md (Commit eadd117).

Aufruf (beliebiger Ort): python3 -B k908_test_h633.py   (schreibt k908_out.txt neben dieses Skript und auf stdout)

Modellfunktionen aus k525_modell (relativ importiert): P0, Cmat, E1, E2, phi_from_masses, START_D.  pert, full_fit,
x_C_of, selfcons, num_sigma: woertlich aus k905_test_h630.py (k905 wird nicht importiert, weil es beim Import laeuft
und k905_out.txt neu schreibt).  Formel H102 wie k224/k725.  Nur Zahlen und PASS/FAIL nach Wortlaut, kein Urteil.
"""
import itertools
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
import sympy as sp
from mpmath import mp, mpf, pi as mpi, sqrt as msqrt, log as mlog, cos as mcos, exp as mexp, atanh as matanh, cosh as mcosh, findroot, expj, arg as marg, nsum
from scipy.optimize import least_squares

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


npass = nfail = 0


def chk(label, ok):
    global npass, nfail
    npass += bool(ok); nfail += (not ok)
    P(f"{'PASS' if ok else 'FAIL'}  {label}")


P("k908  Test H633: Bindung von Phi_e an gamma_M")
P("Speicher vor dem Lauf (free -m):")
P(subprocess.run(["free", "-m"], capture_output=True, text=True).stdout.rstrip())

# ------------------------------------------------------------------ Eingaben
ME, MMU, MTAU = mpf("0.51099895"), mpf("105.6583755"), mpf("1776.93")
SME, SMMU, SMTAU = mpf("0.00000000015"), mpf("0.0000023"), mpf("0.09")   # wie k525/k905
Z3 = mpf("0.0395773407")
SPHI = {"7.8e-7": mpf("7.8e-7"), "1.6e-6": mpf("1.6e-6")}               # H494 (k725), H158d bzw. v5-r03
BZ = mpf("0.5494056410")
P(f"m_e = {ME} +- {SME}; m_mu = {MMU} +- {SMMU}; m_tau = {MTAU} +- {SMTAU} MeV (PDG, wie k525_modell INPUTS / k905)")
P(f"Z3 = {Z3}; sigma_phi (H494/k725) = 7.8e-7 (H158d, r73, k525) und 1.6e-6 (v5-r03)")

gT = mlog(2) / (mpi * msqrt(3))
gL_count = findroot(lambda g: sum(2 ** (1 - g * msqrt(mpf(k) * (k + 2) / 3)) for k in range(1, 1501)) - 1, mpf("1.86"))
gL_Z = (1 + BZ ** 2) / (1 - BZ ** 2)
BW = mlog(3) / 2
gam = {"Z": gL_Z * gT, "W": (1 + BW ** 2) / (1 - BW ** 2) * gT}
P(f"gamma_T = {mp.nstr(gT, 20)}")
P(f"beta_Z = {BZ} (Bestandswert, Wurzel der Zaehlgleichung); Gegenprobe Zaehlgleichung sum_k 2^(1-gamma c_k) = 1 (k <= 1500): gamma_L = {mp.nstr(gL_count, 15)} gegen gamma_L(beta_Z) = {mp.nstr(gL_Z, 15)}")
P(f"beta_W = ln3/2 = {mp.nstr(BW, 20)}")

# ------------------------------------------------------------------ Teil a
head("Teil a: Identitaet, x_gamma, gamma*, m_tau-Zuege")
g, th = sp.symbols("g theta", real=True)
sol = sp.solve(sp.Eq(3 * th, sp.pi / 4 - g / 2), th)
res1 = sp.simplify(sol[0] - (sp.pi / 12 - g / 6))
res2 = sp.simplify((sp.pi / 12 - sol[0]) - g / 6)
P(f"sympy: theta_e aus 3 theta_e = pi/4 - g/2 ist {sol[0]}; theta_e - (pi/12 - g/6) = {res1}; (pi/12 - theta_e) - g/6 = {res2}")
xg = {k: v / 6 for k, v in gam.items()}
for k in "ZW":
    P(f"gamma_{k} = {mp.nstr(gam[k], 20)}")
    P(f"x_gamma_{k} = {mp.nstr(xg[k], 20)}")
gstar = 6 * Z3
P(f"gstar_Z3 = {mp.nstr(gstar, 15)}")


def ratios(r2, t):
    s = [1 + 2 * msqrt(r2) * mcos(t + 2 * mpi * i / 3) for i in range(3)]
    m = sorted(x ** 2 for x in s)
    return [x / m[1] for x in m]


def mtau_h102(gg):
    t = (mpi / 4 - gg / 2) / 3
    r2 = findroot(lambda r: ratios(r, t)[0] - ME / MMU, mpf("0.5"), tol=mpf("1e-35"))
    return ratios(r2, t)[2] * MMU, r2


mt = {}
for k in "ZW":
    mt[k], r2 = mtau_h102(gam[k])
    z = (mt[k] - MTAU) / SMTAU
    P(f"mtau_{k} = {mp.nstr(mt[k], 15)}")
    P(f"z_mtau_{k} = {mp.nstr(z, 12)}   (r^2 = {mp.nstr(r2, 12)})")
a_ok = res1 == 0 and res2 == 0 and abs((mt["Z"] - MTAU) / SMTAU - mpf("2.27")) < mpf("0.005") and abs((mt["W"] - MTAU) / SMTAU - mpf("0.75")) < mpf("0.005")

# ------------------------------------------------------------------ Teil b
head("Teil b: die Groessen am Datenpunkt")


def phase_fit(m):
    """Brannen-Zerlegung dreier Massen: sqrt(m_k) = mu (1 + 2 r cos(theta + 2 pi k/3)); exakt (Fourier), r^2 frei.
    Zuordnung tau: k=0, e: k=1, mu: k=2 (theta ~ 0,222)."""
    s = [msqrt(x) for x in m]
    sk = [s[2], s[0], s[1]]           # k = 0 (tau), 1 (e), 2 (mu)
    mu = sum(sk) / 3
    c = sum(sk[k] * expj(-2 * mpi * k / 3) for k in range(3)) / 3 / mu     # r e^{i theta}
    return marg(c), abs(c) ** 2


def lin_sigma(fun, scale=(1, 1, 1)):
    vals, errs, parts = [ME, MMU, MTAU], [SME, SMMU, SMTAU], []
    for i in range(3):
        h = [mpf(0)] * 3; h[i] = errs[i] * scale[i]
        parts.append((fun([v + d for v, d in zip(vals, h)]) - fun([v - d for v, d in zip(vals, h)])) / (2 * scale[i]))
    return msqrt(sum(p * p for p in parts)), parts


def L1f(m):
    return mpi / 12 - phase_fit(m)[0]


L1 = L1f([ME, MMU, MTAU])
th1, r2_1 = phase_fit([ME, MMU, MTAU])
sL1, parts1 = lin_sigma(L1f)
P(f"L1: freie Brannen-Form an alle drei Massen: theta = {mp.nstr(th1, 15)}, r^2 = {mp.nstr(r2_1, 12)}, K = {mp.nstr((1 + 2 * r2_1) / 3, 15)}")
P(f"L1 = {mp.nstr(L1, 15)}")
P(f"sL1 = {mp.nstr(sL1, 8)}   (Anteile m_e, m_mu, m_tau: {[mp.nstr(abs(p), 4) for p in parts1]})")


def L2_emu(m):
    t = findroot(lambda t: ratios(mpf(1) / 2, t)[0] - m[0] / m[1], mpf("0.2222"), tol=mpf("1e-35"))
    return mpi / 12 - t


def L2_taumu(m):
    t = findroot(lambda t: ratios(mpf(1) / 2, t)[2] - m[2] / m[1], mpf("0.2222"), tol=mpf("1e-35"))
    return mpi / 12 - t


L2 = L2_emu([ME, MMU, MTAU])
sL2, parts2 = lin_sigma(L2_emu, (1000, 1000, 1))
P(f"L2 (massgeblich): r^2 = 1/2, theta aus m_e/m_mu (Definition von Z3, k525 phi_from_masses): L2 = {mp.nstr(L2, 15)}")
P(f"L2 = {mp.nstr(L2, 15)}")
P(f"sL2 = {mp.nstr(sL2, 8)}")
pred_tau = ratios(mpf(1) / 2, mpi / 12 - L2)[2] * MMU
P(f"  Abweichung des anderen Verhaeltnisses: m_tau(L2) = {mp.nstr(pred_tau, 12)} MeV, gegen Messwert {mp.nstr((pred_tau - MTAU) / SMTAU, 5)} sigma(m_tau)")
P(f"  Kontrolle k525.phi_from_masses: {M.phi_from_masses(float(ME), float(MMU), 2.0 / 3.0):.14f}; Abstand zu Z3: {mp.nstr(L2 - Z3, 4)}")
L2b = L2_taumu([ME, MMU, MTAU])
sL2b, _ = lin_sigma(L2_taumu, (1000, 1000, 1))
pred_emu = ratios(mpf(1) / 2, mpi / 12 - L2b)[0]
semu = (ME / MMU) * msqrt((SME / ME) ** 2 + (SMMU / MMU) ** 2)
P(f"L2b (Variante, nur m_tau/m_mu): {mp.nstr(L2b, 15)} +- {mp.nstr(sL2b, 6)}; m_e/m_mu weicht dann um {mp.nstr((pred_emu - ME / MMU) / semu, 6)} sigma ab")


def chi_res(t):
    r = ratios(mpf(1) / 2, t)
    stm = (MTAU / MMU) * msqrt((SMTAU / MTAU) ** 2 + (SMMU / MMU) ** 2)
    return ((r[0] - ME / MMU) / semu) ** 2 + ((r[2] - MTAU / MMU) / stm) ** 2


t_c = findroot(lambda t: mp.diff(chi_res, t), mpi / 12 - L2, tol=mpf("1e-30"))
P(f"L2c (Variante, gewichtete kleinste Quadrate beider Verhaeltnisse): {mp.nstr(mpi / 12 - t_c, 15)}  (chi2 = {mp.nstr(chi_res(t_c), 5)}; Abstand zu L2: {mp.nstr(mpi / 12 - t_c - L2, 3)})")

# L3 / L4: volles Modell (Code wie k905)
POLE = np.array([float(ME), float(MMU), float(MTAU)])
POLE_E = np.array([float(SME), float(SMMU), float(SMTAU)])
K0 = 2.0 / 3.0


def pert(x):
    kap = M.P0["lam"] * 6 * math.sqrt(2 / 3) * math.sin(x / 2)
    a = math.radians(-M.P0["a0"]) - x / 2
    return kap * (math.cos(a) * M.E1 + math.sin(a) * M.E2), kap, a


def full_fit(x, masses):
    Pm = pert(x)[0]
    sq = np.sqrt(np.array(masses)); tgt = sq / sq[2]
    f = lambda q: np.sort(abs(np.linalg.eigvalsh(M.Cmat(q[0], q[1]) + Pm)))
    res = lambda q: (f(q)[:2] / f(q)[2] - tgt[:2]) / tgt[:2]
    r = least_squares(res, [1.0, M.START_D], xtol=1e-15, ftol=1e-15, gtol=1e-15)
    assert np.max(abs(r.fun)) < 1e-9
    return r.x[0], r.x[1]


def x_C_of(x, masses):
    return np.pi / 12 - (full_fit(x, masses)[1] - 2 * np.pi / 3)


def num_sigma(fun, val, err, scale):
    g_ = []
    for i in range(3):
        h = np.zeros(3); h[i] = err[i] * scale[i]
        g_.append((fun(val + h) - fun(val - h)) / (2 * scale[i]))
    return math.sqrt(sum(v * v for v in g_))


def selfcons(masses):
    x = M.phi_from_masses(masses[0], masses[1], K0)
    for it in range(60):
        xn = x_C_of(x, tuple(masses))
        if abs(xn - x) < 1e-13:
            return xn
        x = xn
    raise RuntimeError("Selbstkonsistenz konvergiert nicht")


def L3f(m):
    return x_C_of(M.phi_from_masses(m[0], m[1], K0), tuple(m))


def M_eig(m):
    x = M.phi_from_masses(m[0], m[1], K0)
    rho, de = full_fit(x, tuple(m))
    ev = np.linalg.eigvalsh(M.Cmat(rho, de) + pert(x)[0])
    return ev, rho, de


def phase_K(ev):
    r = np.array(ev, float)
    Kk = (r ** 2).sum() / r.sum() ** 2
    best = None
    for pe in itertools.permutations(range(3)):
        s_ = r[list(pe)]
        c = sum(s_[k] * np.exp(-2j * np.pi * k / 3) for k in range(3)) * 2 / 3 / s_.mean()
        a, d = abs(c), np.angle(c) % (2 * np.pi)
        if best is None or abs(d - 0.2222) < abs(best[1] - 0.2222):
            best = (a, d)
    return Kk, best[1], best[0]


L3 = mpf(float(L3f(POLE)))
sL3 = mpf(num_sigma(L3f, POLE, POLE_E, (1000, 1000, 1)))
rho3, de3 = full_fit(M.phi_from_masses(POLE[0], POLE[1], K0), tuple(POLE))
P(f"L3: Phase des Kerns C (P mit x = x_A = Z3; rho = {rho3:.10f}, delta_e = {de3:.12f})")
P(f"L3 = {mp.nstr(L3, 13)}   (Soll 0,0412295620)")
P(f"sL3 = {mp.nstr(sL3, 8)}")
xS = selfcons(POLE)
sxS = num_sigma(selfcons, POLE, POLE_E, (1000, 1000, 1))
P(f"L3S (Variante, P selbstkonsistent mit x_C, wie k905 V_S): {xS:.12f} +- {sxS:.4e}")
for k in "ZW":
    P(f"L3g_{k} (Variante, P mit x = gamma_{k}/6 gebaut): {x_C_of(float(xg[k]), tuple(POLE)):.12f}")

ev, rhoM, deM = M_eig(POLE)
KM, dM, aM = phase_K(ev)
L4 = mpf(float(np.pi / 12 - dM))
sL4 = mpf(num_sigma(lambda m: np.pi / 12 - phase_K(M_eig(m)[0])[1], POLE, POLE_E, (1000, 1000, 1)))
P(f"L4: Phase der vollen Matrix M = C + P: Eigenwerte {ev}; alle positiv: {bool(np.all(ev > 0))}; K_M = {KM:.14f}; Amplitude {aM:.10f}")
P(f"L4 = {mp.nstr(L4, 13)}")
P(f"sL4 = {mp.nstr(sL4, 8)}")
P(f"L4 - L1 = {mp.nstr(L4 - L1, 4)}; K_M - K(L1) = {KM - float((1 + 2 * r2_1) / 3):+.2e}")
P("  Die Eigenwerte von M sind durch den Fit proportional zu den gemessenen sqrt(m); Phase und K von M sind damit per Konstruktion die der freien Brannen-Form (L4 == L1).")

Q = {"L1": (L1, sL1), "L2": (L2, sL2), "L3": (L3, sL3), "L4": (L4, sL4)}
head("Teil b: Zuege z = (Groesse - x_gamma)/sigma; massgeblich ist das groessere sigma")
P(f"{'Lesart':6s} {'Groesse':>17s} {'sigma_lin':>11s} {'sigma massg.':>13s} {'z_Z':>10s} {'z_W':>10s}   z bei sigma_lin | 7.8e-7 | 1.6e-6 (Z; W)")
Z = {}
for n, (v, sl) in Q.items():
    sm = max(sl, *SPHI.values())
    for k in "ZW":
        Z[(n, k)] = (v - xg[k]) / sm
    P(f"{n:6s} {mp.nstr(v, 13):>17s} {mp.nstr(sl, 4):>11s} {mp.nstr(sm, 4):>13s} {mp.nstr(Z[(n, 'Z')], 6):>10s} {mp.nstr(Z[(n, 'W')], 6):>10s}   " +
      "; ".join(" | ".join(mp.nstr((v - xg[k]) / s, 5) for s in (sl, SPHI['7.8e-7'], SPHI['1.6e-6'])) for k in "ZW"))
for n in Q:
    for k in "ZW":
        P(f"z_{n}_{k} = {mp.nstr(Z[(n, k)], 12)}")
P("Varianten (kein Kriterium), sigma massgeblich = max(linear, 1.6e-6):")
for n, v, sl in (("L2b", L2b, sL2b), ("L3S", mpf(float(xS)), mpf(sxS))):
    sm = max(sl, *SPHI.values())
    P(f"  {n}: z_Z = {mp.nstr((v - xg['Z']) / sm, 6)}, z_W = {mp.nstr((v - xg['W']) / sm, 6)}  (sigma {mp.nstr(sm, 4)})")

# ------------------------------------------------------------------ Teil c
head("Teil c: Nullmodell, 20000 Zielwerte gleichverteilt in [0,035; 0,045], default_rng(633)")
rng = np.random.default_rng(633)
xr = rng.uniform(0.035, 0.045, 20000)
hit = np.zeros(20000, bool)
cover = []
for n, (v, sl) in Q.items():
    sm = float(max(sl, *SPHI.values()))
    h = np.abs(float(v) - xr) / sm <= 2
    hit |= h
    cover.append((float(v) - 2 * sm, float(v) + 2 * sm))
    P(f"  {n}: Anteil {h.mean():.5f}")
pval = hit.mean()
cover.sort()
tot, end = 0.0, -1.0
for lo, hi in cover:
    lo, hi = max(lo, 0.035), min(hi, 0.045)
    if hi > end:
        tot += hi - max(lo, end); end = hi
frac = tot / 0.01
P(f"p_c = {pval:.6f}")
P(f"abdeckung_c = {frac:.6f}   (Vereinigung der vier 2-sigma-Intervalle / 0,01; Grenze fuer 'nicht entscheidbar' 0,05)")

# ------------------------------------------------------------------ Teil e
head("Teil e (rueckwaerts bestimmt, kein Kriterium)")
for n, (v, sl) in Q.items():
    sm = max(sl, *SPHI.values())
    fstar, sf = v / gam["Z"], sm / gam["Z"]
    gs, sg = 6 * v, 6 * sm
    P(f"fstar_{n} = {mp.nstr(fstar, 13)}")
    P(f"sfstar_{n} = {mp.nstr(sf, 5)}")
    P(f"gstar_{n} = {mp.nstr(gs, 13)}")
    P(f"sgstar_{n} = {mp.nstr(sg, 5)}")
    P(f"  {n}: (f* - 1/6)/sf = {mp.nstr((fstar - mpf(1) / 6) / sf, 6)}; (gamma* - gamma_Z)/sg = {mp.nstr((gs - gam['Z']) / sg, 6)}; (gamma* - gamma_W)/sg = {mp.nstr((gs - gam['W']) / sg, 6)}")

# ------------------------------------------------------------------ PASS/FAIL
head("PASS/FAIL nach Wortlaut der Vorab-Notiz (kein Urteil)")
chk("a: Identitaet exakt (sympy) und m_tau-Zuege +2,27 sigma / +0,75 sigma reproduziert", a_ok)
bZ = [n for n in Q if abs(Z[(n, "Z")]) <= 2]
bW = [n for n in Q if abs(Z[(n, "W")]) <= 2]
chk(f"b: eine Lesart mit |z| <= 2 beim Zaehlwert gamma_Z (Treffer: {bZ}; nur mit gamma_W/E4: {bW})", bool(bZ))
if frac >= 0.05:
    P(f"c: nicht entscheidbar (Abdeckung {frac:.4f} >= 0,05)")
else:
    chk(f"c: b erfuellt ({bool(bZ)}) und p = {pval:.4f} <= 0,05", bool(bZ) and pval <= 0.05)
P("Teil d: siehe k908_bestand.txt (hier nicht gerechnet).")
P(f"Bilanz: {npass} PASS, {nfail} FAIL")
(HERE / "k908_out.txt").write_text("\n".join(OUT) + "\n", encoding="utf-8")
