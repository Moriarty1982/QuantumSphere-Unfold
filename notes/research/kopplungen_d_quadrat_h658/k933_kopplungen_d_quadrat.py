#!/usr/bin/env python3
"""k933 (H658): Zahlentreffer alpha_em : alpha_2 : alpha_s ~ 1 : 4 : 16, Teile A, B, C, E der Vorab-Notiz.

Aufruf: python k933_kopplungen_d_quadrat.py > k933_out.txt
"""
import math

import numpy as np

MZ, MW, dMW = 91.1879, 80.3625, 0.0077
S2, dS2 = 0.23122, 0.00006          # MS-bar
S2OS, dS2OS = 0.22342, 0.00009      # on-shell
AS, dAS = 0.1177, 0.0009
AINV, dAINV = 127.930, 0.008
BETA = 0.5494056
GAMMA_L = (1 + BETA**2) / (1 - BETA**2)

B1 = np.array([41 / 10, -19 / 6, -7.0])
B2 = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12.0], [11 / 10, 9 / 2, -26.0]])


def start(s2=S2, a_s=AS, ainv=AINV):
    """inverse Kopplungen (alpha_1 GUT-normiert, alpha_2, alpha_3) bei M_Z"""
    a = 1 / ainv
    aY, a2 = a / (1 - s2), a / s2
    return np.array([1 / (5 / 3 * aY), 1 / a2, 1 / a_s])


def rhs(inv, loops):
    d = -B1 / (2 * math.pi)
    if loops == 2:
        d = d - B2 @ (1 / inv) / (8 * math.pi**2)
    return d


def run(inv0, t, loops, h=0.01):
    """inverse Kopplungen bei ln(mu/MZ) = t (RK4)"""
    n = max(1, int(math.ceil(abs(t) / h)))
    dt = t / n
    y = inv0.copy()
    for _ in range(n):
        k1 = rhs(y, loops)
        k2 = rhs(y + dt / 2 * k1, loops)
        k3 = rhs(y + dt / 2 * k2, loops)
        k4 = rhs(y + dt * k3, loops)
        y = y + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return y


def ratios(inv):
    i1, i2, i3 = inv
    iem = 5 / 3 * i1 + i2
    return iem / i2, i2 / i3, iem / i3   # a2/aem, as/a2, as/aem


def solve(inv0, which, target, loops, lo=-3.0, hi=math.log(1e19 / MZ), h=0.01):
    f = lambda t: ratios(run(inv0, t, loops, h))[which] - target
    a, b = lo, hi
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        return None
    for _ in range(60):
        m = (a + b) / 2
        fm = f(m)
        if fa * fm <= 0:
            b, fb = m, fm
        else:
            a, fa = m, fm
    return (a + b) / 2


out = []
P = out.append
P("# k933 (H658): Zahlentreffer 1 : 4 : 16 der Kopplungen")
inv0 = start()
P(f"kontrolle_alpha_em_inv_rest = {abs(5 / 3 * inv0[0] + inv0[1] - AINV):.2e}")
P(f"eingabe_alpha_2_MZ = {1 / inv0[1]:.6f}")
P(f"eingabe_alpha_Y_MZ = {3 / (5 * inv0[0]):.6f}")

# --- Teil A
r = ratios(inv0)
dr1 = dS2 / S2**2
dr2 = r[1] * math.hypot(dAS / AS, math.hypot(dS2 / S2, dAINV / AINV))
dr3 = r[2] * math.hypot(dAS / AS, dAINV / AINV)
for nm, val, dv, tg in (("r1", r[0], dr1, 4), ("r2", r[1], dr2, 4), ("r3", r[2], dr3, 16)):
    P(f"a_{nm} = {val:.5f}")
    P(f"a_{nm}_fehler = {dv:.5f}")
    P(f"a_{nm}_abstand_sigma = {(val - tg) / dv:.1f}")
logs = np.log([1 / AINV, 1 / inv0[1], AS]) - 2 * np.log([2, 4, 8])
P(f"a_rest_d2_ln = {np.max(np.abs(logs - logs.mean())):.4f}")
P(f"a_c = {math.exp(logs.mean()):.6f}")

# --- Teil B
res = {}
for which, tg, nm in ((0, 4, "mu1"), (1, 4, "mu2"), (2, 16, "mu3")):
    for loops in (1, 2):
        t = solve(inv0, which, tg, loops)
        res[(nm, loops)] = t
        P(f"b_{nm}_{loops}schleife_GeV = {MZ * math.exp(t):.4g}")
        P(f"b_{nm}_{loops}schleife_ln = {t:.4f}")
    # Messfehler (2 Schleifen): Eingaben einzeln um 1 sigma
    t0 = res[(nm, 2)]
    var = 0.0
    for kw in (dict(s2=S2 + dS2), dict(a_s=AS + dAS), dict(ainv=AINV + dAINV)):
        var += (solve(start(**kw), which, tg, 2) - t0) ** 2
    res[(nm, "sig")] = math.sqrt(var)
    P(f"b_{nm}_messfehler_ln = {math.sqrt(var):.4f}")
t1, t2 = res[("mu1", 2)], res[("mu2", 2)]
band = 2 * math.hypot(res[("mu1", "sig")], res[("mu2", "sig")]) + abs(res[("mu1", 2)] - res[("mu1", 1)]) + abs(res[("mu2", 2)] - res[("mu2", 1)])
P(f"b_abstand_mu1_mu2_ln = {abs(t1 - t2):.4f}")
P(f"b_band_ln = {band:.4f}")
P(f"b_mu2_unter_MZ = {int(t2 < 0)}")
# halbe Schrittweite
P(f"kontrolle_schrittweite_mu1_rel = {abs(solve(inv0, 0, 4, 2, h=0.005) - t1) / abs(t1):.2e}")
# bester gemeinsamer Punkt oberhalb MZ
ts = np.linspace(0, math.log(1e19 / MZ), 2000)
best = (math.inf, 0.0)
for t in ts:
    rr = ratios(run(inv0, t, 2, h=0.05))
    v = max(abs(math.log(rr[0] / 4)), abs(math.log(rr[1] / 4)))
    if v < best[0]:
        best = (v, t)
P(f"b_bester_gemeinsamer_rest_ln = {best[0]:.4f}")
P(f"b_bester_gemeinsamer_ort_GeV = {MZ * math.exp(best[1]):.4g}")
a_erf = (t1 >= 0) and (t2 >= 0) and abs(t1 - t2) <= band
P(f"a_erfuellt = {int(a_erf)}")
# Kontrolle gegen H657 (1 TeV, eine Schleife)
r1tev = ratios(run(inv0, math.log(1e3 / MZ), 1))
P(f"kontrolle_1TeV_1schleife: r1 = {r1tev[0]:.4f}, r2 = {r1tev[1]:.4f}")

# --- Teil C
mw_pred = MZ * math.sqrt(3) / 2
P(f"c_mW_aus_einviertel = {mw_pred:.4f}")
P(f"c_mW_abstand_sigma = {(mw_pred - MW) / dMW:.1f}")
P(f"c_cot_einviertel = {math.sqrt(3):.6f}")
P(f"c_gamma_L = {GAMMA_L:.6f}")
P(f"c_sin2_aus_gamma_L = {1 / (1 + GAMMA_L**2):.6f}")
P(f"c_sin2_onshell_abstand_einviertel_sigma = {(0.25 - S2OS) / dS2OS:.1f}")
P(f"c_sin2_msbar_abstand_einviertel_sigma = {(0.25 - S2) / dS2:.1f}")
c_erf = abs(mw_pred - MW) <= 2 * dMW
P(f"c_erfuellt = {int(c_erf)}")

# --- Teil E
for nm, a3rd in (("alpha_Y", 3 / (5 * inv0[0])), ("alpha_1_GUT", 1 / inv0[0])):
    lg = np.log([a3rd, 1 / inv0[1], AS]) - 2 * np.log([2, 4, 8])
    P(f"e_rest_d2_mit_{nm}_ln = {np.max(np.abs(lg - lg.mean())):.4f}")
print("\n".join(out))
