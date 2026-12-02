"""k574 (Test H347): Rueckwaerts-Test. Messgroessen einsetzen, Seed und Bits bestimmen, Kontrollgroessen getrennt pruefen.
Vorab: Vorab_H347_Rueckwaerts_Seed.md (Commit 146dd88). Rechenmodell: k525_modell.py (unveraendert importiert).
Aufruf aus diesem Ordner: python k574_test_h347.py > k574_out.txt
"""
import itertools
import math
import os
import sys
import warnings

import numpy as np
from scipy.optimize import least_squares, brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as km  # noqa: E402

P0 = dict(km.P0)
# Messwerte aus dem Bestand (Vorab-Notiz)
MW, SMW = 80.3625, math.hypot(0.0077, 0.0018)
S12, SS12 = 0.3036, 0.0064
S13, SS13 = 0.02248, 0.00056
S23, SS23U, SS23D = 0.470, 0.017, 0.014
DM21, SDM21 = 7.537e-5, 0.097e-5
DM31, SDM31 = 2.511e-3, 0.0205e-3
OM, SOM = 0.2975, 0.0086
DCP, SDU, SDD = 212.0, 26.0, 41.0
LN3H = 0.5 * math.log(3)


def beta_from_mw(mw, mz):
    gl = mw / math.sqrt(mz * mz - mw * mw)
    return math.sqrt((gl - 1) / (gl + 1))


def koide(me, mmu, mtau):
    m = np.array([me, mmu, mtau])
    return float(m.sum() / np.sqrt(m).sum() ** 2)


def jac(f, x, rel=1e-6):
    x = np.array(x, float); f0 = np.atleast_1d(f(x)); J = np.zeros((len(f0), len(x)))
    for i in range(len(x)):
        h = abs(x[i]) * rel if x[i] != 0 else rel
        xp = x.copy(); xp[i] += h; xm = x.copy(); xm[i] -= h
        J[:, i] = (np.atleast_1d(f(xp)) - np.atleast_1d(f(xm))) / (2 * h)
    return f0, J


print("== Kontrolle: Modell k525 am Registerpunkt ==")
f0 = km.full_model(P0)
print(f"sin2 th12 = {f0['s12']:.5f}, sin2 th13 = {f0['s13']:.5f}, sin2 th23 = {f0['s23']:.5f}, delta_CP = {f0['dcp']:.2f} Grad (Register 0,30405; 0,02180; 0,49449; 101,5)")

# ---------------------------------------------------------------- Teil A
print("\n== Teil A: stetiger Seed, rueckwaerts bestimmt ==")
b_back = beta_from_mw(MW, P0["mZ"])
_, Jb = jac(lambda v: beta_from_mw(v[0], v[1]), [MW, P0["mZ"]])
sb_back = math.hypot(Jb[0, 0] * SMW, Jb[0, 1] * km.INPUTS["mZ"][2])
print(f"beta aus m_W = {MW} +- {SMW:.4f}: {b_back:.7f} +- {sb_back:.7f}; Zaehlpostulat {P0['beta']:.7f}: {(b_back - P0['beta']) / sb_back:+.2f} sigma; "
      f"1/2 ln 3 = {LN3H:.7f}: {(b_back - LN3H) / sb_back:+.2f} sigma")
K_back = koide(P0["me"], P0["mmu"], P0["mtau"])
_, JK = jac(lambda v: koide(*v), [P0["me"], P0["mmu"], P0["mtau"]])
sK = float(np.sqrt(sum((JK[0, i] * km.INPUTS[n][2]) ** 2 for i, n in enumerate(("me", "mmu", "mtau")))))
print(f"K aus (m_e, m_mu, m_tau): {K_back:.8f} +- {sK:.8f}; gesetzt 2/3: {(K_back - 2 / 3) / sK:+.2f} sigma")
phi_back = km.phi_from_masses(P0["me"], P0["mmu"], K_back)
_, Jp = jac(lambda v: km.phi_from_masses(P0["me"], P0["mmu"], v[0]), [K_back], rel=1e-7)
sphi = abs(Jp[0, 0]) * sK
print(f"phi aus m_e/m_mu bei diesem K: {phi_back:.7f} +- {sphi:.7f} (Register: phi = {P0['phi']:.7f} bei K = 2/3; Unterschied {phi_back - P0['phi']:+.2e})")
pb = dict(P0); pb["beta"] = b_back; pb["K"] = K_back; pb["phi"] = phi_back


def angles_of(lam, a0, p=pb, **bits):
    q = dict(p); q["lam"] = lam; q["a0"] = a0
    return km.full_model(q, **bits)


def solve_lam_a0(t12, t13, p=pb, start=(2 / 3, 30.0), **bits):
    def res(v):
        o = angles_of(v[0], v[1], p, **bits)
        return [(o["s12"] - t12) / SS12, (o["s13"] - t13) / SS13]
    r = least_squares(res, start, xtol=1e-14, ftol=1e-14, gtol=1e-14)
    return r.x, float(np.max(np.abs(r.fun)))


(lam_b, a0_b), rr = solve_lam_a0(S12, S13)
print(f"lambda, a0 exakt aus (sin2 th12, sin2 th13) bei den Bits des Registers: lambda = {lam_b:.6f}, a0 = {a0_b:.4f} Grad (Rest {rr:.1e})")
_, Jla = jac(lambda v: solve_lam_a0(v[0], v[1], start=(lam_b, a0_b))[0], [S12, S13], rel=1e-4)
cov_la = Jla @ np.diag([SS12 ** 2, SS13 ** 2]) @ Jla.T
s_lam, s_a0 = math.sqrt(cov_la[0, 0]), math.sqrt(cov_la[1, 1])
print(f"   Fehler: lambda +- {s_lam:.6f}, a0 +- {s_a0:.4f} Grad, Korrelation {cov_la[0, 1] / (s_lam * s_a0):+.3f}")
print(f"   Abstand zu den Setzungen: lambda = 2/3: {(lam_b - 2 / 3) / s_lam:+.2f} sigma; a0 = 30 Grad: {(a0_b - 30) / s_a0:+.2f} sigma")
d = np.array([lam_b - 2 / 3, a0_b - 30.0]); chi2_la = float(d @ np.linalg.inv(cov_la) @ d)
print(f"   gemeinsam (2 Freiheitsgrade): chi2 = {chi2_la:.3f}")
h = km.h227(pb)
Mscale = math.sqrt(DM31 / 1.0) if False else None
print(f"Skala aus Delta m2_31 = {DM31}: m1, m2, m3 = {h['m1']:.4f}, {h['m2']:.4f}, {h['m3']:.3f} meV; Summe {h['sum']:.3f} meV; Ordnung {h['ordering']}")

# ---------------------------------------------------------------- Teil B
print("\n== Teil B: Bits ==")
print("Bei den gesetzten lambda = 2/3, a0 = 30 Grad (rueckwaerts bestimmte beta, K, phi): chi2 gegen (sin2 th12, sin2 th13); sin2 th23 nur mitgeschrieben")
print(f"{'s':>3s} {'s_b':>4s} {'Kante':>6s} {'Ebene':>6s} | {'s12':>8s} {'s13':>8s} {'s23':>8s} {'dCP':>7s} | {'chi2':>9s} | exakt mit freien lambda, a0?")
tab = []
for s, sb, edge, plane in itertools.product((1, -1), (1, -1), (-1, 1), (True, False)):
    bits = dict(s=s, sb=sb, edge=edge, plane=plane)
    try:
        o = angles_of(2 / 3, 30.0, **bits)
        chi = ((o["s12"] - S12) / SS12) ** 2 + ((o["s13"] - S13) / SS13) ** 2
    except Exception as ex:  # noqa: BLE001
        o = None; chi = float("nan")
    # freie lambda, a0
    best = None
    for st in ((2 / 3, 30.0), (0.5, 0.0), (1.0, 60.0), (0.7, -30.0), (0.3, 120.0), (1.2, 200.0)):
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                x, r = solve_lam_a0(S12, S13, start=st, **bits)
        except Exception:  # noqa: BLE001
            continue
        if best is None or r < best[1]:
            best = (x, r)
    if best is not None and best[1] < 1e-6:
        ob = angles_of(best[0][0], best[0][1], **bits)
        free = f"ja: lambda = {best[0][0]:+.4f}, a0 = {best[0][1] % 360 if plane else float('nan'):7.2f}; s23 = {ob['s23']:.4f}, dCP = {ob['dcp']:.1f}"
    else:
        free = f"nein (bester Rest {best[1]:.2f} sigma)" if best is not None else "nein (keine Loesung)"
    tab.append((bits, chi, free))
    reg = " <- Register" if (s, sb, edge, plane) == (1, 1, -1, True) else ""
    if o is None:
        print(f"{s:+3d} {sb:+4d} {edge:+6d} {str(plane):>6s} | Massenanpassung gescheitert | {free}{reg}")
    else:
        print(f"{s:+3d} {sb:+4d} {edge:+6d} {str(plane):>6s} | {o['s12']:8.5f} {o['s13']:8.5f} {o['s23']:8.5f} {o['dcp']:7.2f} | {chi:9.2f} | {free}{reg}")
chis = sorted((c, i) for i, (_, c, _) in enumerate(tab) if c == c)
print(f"kleinstes chi2: {chis[0][0]:.2f} bei {tab[chis[0][1]][0]}; zweitkleinstes: {chis[1][0]:.2f} bei {tab[chis[1][1]][0]}")
for name, vals in (("s", (1, -1)), ("sb", (1, -1)), ("edge", (-1, 1)), ("plane", (True, False))):
    other = [c for b, c, _ in tab if b[name] != vals[0] and c == c]
    same = [c for b, c, _ in tab if b[name] == vals[0] and c == c]
    exact_other = [f for b, _, f in tab if b[name] != vals[0] and f.startswith("ja")]
    print(f"Bit {name}: kleinstes chi2 mit Registerwert {min(same):.2f}, mit dem anderen Wert {min(other):.2f} (Delta {min(other) - min(same):+.2f}); "
          f"Kombinationen mit dem anderen Wert, die beide Winkel exakt treffen: {len(exact_other)}")
print("Zweig-Bit (Spiegel delta -> -delta), Abstand zu delta_CP = 212 +26/-41 (asymmetrisch, als Gauss genaehert):")
for dc in (f0["dcp"], 360 - f0["dcp"]):
    sig = SDU if dc > DCP else SDD
    print(f"   delta = {dc:.1f} Grad: {(dc - DCP) / sig:+.2f} sigma, sin delta {'< 0' if math.sin(math.radians(dc)) < 0 else '> 0'}")

# ---------------------------------------------------------------- Teil C
print("\n== Teil C: Materie-Frame als Maske D = exp(eps W_l), W_l = diag(0, 0, -3) ==")
WL = np.array([0.0, 0.0, -3.0])
EPS_M = math.atanh(P0["beta"])


def masked_model(eps, variant, p=pb, start=None):
    x = p["phi"]
    kap = p["lam"] * 6 * math.sqrt(2 / 3) * math.sin(x / 2)
    a = math.radians(-p["a0"]) - x / 2
    P = kap * (math.cos(a) * km.E1 + math.sin(a) * km.E2)
    D = np.diag(np.exp(eps * WL))
    sq = np.sqrt(np.array([p["me"], p["mmu"], p["mtau"]])); tgt = sq / sq[2]
    f = lambda q: np.sort(abs(np.linalg.eigvalsh(D @ (km.Cmat(q[0], q[1]) + P) @ D)))
    res = lambda q: (f(q)[:2] / f(q)[2] - tgt[:2]) / tgt[:2]
    r = least_squares(res, start if start is not None else [1.0, km.START_D], xtol=1e-15, ftol=1e-15, gtol=1e-15)
    if np.max(abs(r.fun)) > 1e-8:
        raise RuntimeError("Massenanpassung gescheitert")
    Ue = km.eig_sorted(D @ (km.Cmat(r.x[0], r.x[1]) + P) @ D)[1]
    Nn = km.Nhat(math.pi / 6 - x, 1, p["K"])
    if variant == "B":
        Nn = D @ Nn @ D
    Un = km.eig_sorted(Nn)[1]
    return km.angles(Ue.conj().T @ Un), r.x


chk, _ = masked_model(0.0, "A"); print(f"Kontrolle eps = 0: s12 = {chk['s12']:.5f}, s13 = {chk['s13']:.5f}, s23 = {chk['s23']:.5f} (wie das volle Modell)")
for variant in ("A", "B"):
    print(f"Variante {variant} ({'nur geladene Leptonen' if variant == 'A' else 'geladene Leptonen und Neutrinos'}), gesetzte lambda, a0:")
    grid = np.round(np.concatenate([np.arange(0, -0.1001, -0.005)[::-1], np.arange(0.005, 0.7001, 0.005)]), 4)
    res_g = {}
    for direction in (grid[grid >= 0], grid[grid <= 0][::-1]):
        st = None
        for e in direction:
            try:
                o, st = masked_model(float(e), variant, start=st)
                res_g[float(e)] = (((o["s12"] - S12) / SS12) ** 2 + ((o["s13"] - S13) / SS13) ** 2, o)
            except Exception:  # noqa: BLE001
                st = None
    es = sorted(res_g); cs = np.array([res_g[e][0] for e in es])
    i0 = int(np.argmin(cs)); e_best = es[i0]
    # Verfeinerung
    def chi_e(e):
        o, _ = masked_model(e, variant); return ((o["s12"] - S12) / SS12) ** 2 + ((o["s13"] - S13) / SS13) ** 2
    from scipy.optimize import minimize_scalar
    lo, hi = es[max(i0 - 2, 0)], es[min(i0 + 2, len(es) - 1)]
    mr = minimize_scalar(chi_e, bounds=(lo, hi), method="bounded", options={"xatol": 1e-9})
    e_hat, c_min = mr.x, mr.fun
    hh = 2e-3; curv = (chi_e(e_hat + hh) - 2 * c_min + chi_e(e_hat - hh)) / hh ** 2
    sig_e = math.sqrt(2 / curv) if curv > 0 else float("nan")
    o_hat, _ = masked_model(e_hat, variant)
    print(f"   Bereich mit Massenanpassung: eps von {es[0]:+.3f} bis {es[-1]:+.3f} ({len(es)} von {len(grid)} Rasterpunkten)")
    print(f"   rueckwaerts: eps = {e_hat:+.5f} +- {sig_e:.5f} (chi2_min = {c_min:.3f}); dort s12 = {o_hat['s12']:.5f}, s13 = {o_hat['s13']:.5f}, s23 = {o_hat['s23']:.5f}, dCP = {o_hat['dcp']:.1f}")
    print(f"   eps = 0: chi2 = {res_g[0.0][0]:.3f} (Abstand {abs(e_hat) / sig_e:.2f} sigma)")
    if any(abs(e - round(EPS_M / 0.005) * 0.005) < 1e-9 for e in es):
        cm = chi_e(EPS_M); om = masked_model(EPS_M, variant)[0]
        print(f"   eps = artanh beta_sym = {EPS_M:.4f}: chi2 = {cm:.1f} (s12 = {om['s12']:.4f}, s13 = {om['s13']:.4f}, s23 = {om['s23']:.4f}); Abstand {abs(EPS_M - e_hat) / sig_e:.0f} sigma (linear), sqrt(Delta chi2) = {math.sqrt(cm - c_min):.1f}")
    else:
        print(f"   eps = artanh beta_sym = {EPS_M:.4f}: keine Massenanpassung auf diesem Zweig")
    for e in (0.05, 0.1, 0.2, 0.4):
        if e in res_g:
            print(f"      eps = {e:.2f}: chi2 = {res_g[e][0]:9.1f}, s12 = {res_g[e][1]['s12']:.4f}, s13 = {res_g[e][1]['s13']:.4f}, s23 = {res_g[e][1]['s23']:.4f}")

# ---------------------------------------------------------------- Teil D
print("\n== Teil D: Kontrollgroessen (beim Rueckrechnen nicht benutzt) ==")
om_b = b_back ** 2; som_b = 2 * b_back * sb_back
print(f"Omega_m = beta^2 = {om_b:.5f} +- {som_b:.5f} (Seed) gegen {OM} +- {SOM}: {(om_b - OM) / math.hypot(SOM, som_b):+.2f} sigma")
o_b = angles_of(lam_b, a0_b)
_, J23 = jac(lambda v: angles_of(*solve_lam_a0(v[0], v[1], start=(lam_b, a0_b))[0])["s23"], [S12, S13], rel=1e-4)
s23_err = math.hypot(J23[0, 0] * SS12, J23[0, 1] * SS13)
sig23 = SS23U if o_b["s23"] > S23 else SS23D
print(f"sin2 th23 aus dem rueckwaerts bestimmten Seed: {o_b['s23']:.5f} +- {s23_err:.5f} gegen {S23} +{SS23U}/-{SS23D}: {(o_b['s23'] - S23) / math.hypot(sig23, s23_err):+.2f} sigma")
print(f"   dazu (nicht als Kontrolle gezaehlt): delta_CP = {o_b['dcp']:.2f} bzw. {360 - o_b['dcp']:.2f} Grad; |U_e1|^2 = {o_b['Ue1']:.5f}")
R_mod = h["R"]; _, JR = jac(lambda v: km.h227(dict(pb, phi=v[0]))["R"], [phi_back], rel=1e-6)
R_dat = DM21 / DM31; sR = R_dat * math.hypot(SDM21 / DM21, SDM31 / DM31)
print(f"Delta m2_21 / Delta m2_31 aus dem Seed (H227, phi): {R_mod:.6f} +- {abs(JR[0, 0]) * sphi:.1e} gegen {R_dat:.6f} +- {sR:.6f}: {(R_mod - R_dat) / sR:+.2f} sigma")
print(f"   dasselbe als Delta m2_21 = {R_mod * DM31:.4e} eV^2 gegen {DM21:.4e} +- {SDM21:.1e}")
print("J_CKM: Zweig-Bit aus delta_CP (sin delta < 0 bevorzugt) zusammen mit S1 (H125: J_CKM > 0 <=> sin delta_PMNS < 0) gibt J_CKM > 0; gemessen: > 0. Quote 1/2, haengt an S1.")
print(f"Zum Vergleich am Registerpunkt (nichts rueckwaerts): sin2 th23 = {f0['s23']:.5f}: {(f0['s23'] - S23) / SS23U:+.2f} sigma")
