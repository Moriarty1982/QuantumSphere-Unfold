"""k903 (Test H628): gleiches Defizit bei delta_e und delta_nu. Vorab_H628_Gleiches_Defizit_Phasen.md.

Aufruf (beliebiger Ort): python3 k903_test_h628.py   (schreibt k903_out.txt neben dieses Skript und auf stdout)

Wiederverwendet: k525_modell (brannen, phi_from_masses, Cmat, E1, E2, solve_charged, P0, START_D) und
k426 (R_NO, x_nu_of_R, delta_from_masses; wortgleich uebernommen, weil k426 beim Import seinen ganzen Lauf ausfuehrt).
Sigma-Abstaende: massgeblich (q_cand - q_obs)/sigma_q mit sigma_q aus dem Monte Carlo (halbe 16-84-Breite, mit
Fehler von x); daneben berichtet: linear (halbe Breite x(R -+ sigma_R)) und im R-Raum (R(q_cand x) - R_obs)/sigma_R.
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


# ------------------------------------------------------------------ Eingaben
POLE = np.array([0.51099895, 105.6583755, 1776.93])
POLE_E = np.array([0.00000000015, 0.0000023, 0.09])
DATA = {  # Name: (dm21, s21, dm31, s31)
    "D1": (7.537e-5, 0.097e-5, 2.511e-3, 0.0205e-3),  # NuFIT 6.1 mit SK, NO (H99b, k426)
    "D2": (7.537e-5, 0.097e-5, 2.521e-3, 0.022e-3),   # NuFIT 6.1, IC23 ohne SK (H99-Nachtrag)
    "D3": (7.50e-5, 0.12e-5, 2.511e-3, 0.0205e-3),    # JUNO dm21
}
SEED, NMC, NRAND = 628, 1_000_000, 20_000
K0 = 2.0 / 3.0


# ------------------------------------------------------------------ k426 (wortgleich, K-abhaengig erweitert)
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


# ------------------------------------------------------------------ volles Modell (wie k525.full_model)
def full_delta(masses):
    x = M.P0["phi"]
    kap = M.P0["lam"] * 6 * math.sqrt(2 / 3) * math.sin(x / 2)
    a = math.radians(-M.P0["a0"]) - x / 2                      # edge = -1, s = +1, Ebene
    P = kap * (math.cos(a) * M.E1 + math.sin(a) * M.E2)
    sq = np.sqrt(np.array(masses)); tgt = sq / sq[2]
    f = lambda q: np.sort(abs(np.linalg.eigvalsh(M.Cmat(q[0], q[1]) + P)))
    res = lambda q: (f(q)[:2] / f(q)[2] - tgt[:2]) / tgt[:2]
    r = least_squares(res, [1.0, M.START_D], xtol=1e-15, ftol=1e-15, gtol=1e-15)
    rho_ref, _ = M.solve_charged(P, masses, M.START_D)
    assert abs(rho_ref - r.x[0]) < 1e-12 and np.max(abs(r.fun)) < 1e-9
    return r.x[0], r.x[1]


def x_of(kind, masses):
    if kind == "A":
        return M.phi_from_masses(masses[0], masses[1], K0)
    if kind == "B":
        return np.pi / 12 - delta_from_masses(masses)[2]
    return np.pi / 12 - (full_delta(tuple(masses))[1] - 2 * np.pi / 3)


def x_sigma(kind):
    g = []
    for i in range(3):
        h = np.zeros(3); h[i] = POLE_E[i]
        if kind == "B":
            g.append((x_of(kind, POLE + h) - x_of(kind, POLE - h)) / 2)
        else:                                                    # A, C: groessere Schritte gegen Loeser-Rauschen
            s = 1000.0 if i < 2 else 1.0
            g.append((x_of(kind, POLE + s * h) - x_of(kind, POLE - s * h)) / (2 * s))
    return math.sqrt(sum(v * v for v in g))


p("=" * 90)
p("k903 / H628: gleiches Defizit bei delta_e und delta_nu")
p("=" * 90)
X = {k: x_of(k, POLE) for k in "ABC"}
SX = {k: x_sigma(k) for k in "ABC"}
rho_f, d_f = full_delta(tuple(POLE))
p(f"volles Modell: rho = {rho_f:.10f}, delta_e = {math.degrees(d_f):.7f} Grad")
p(f"delta_e_deg = {math.degrees(d_f):.11f}")
p("\n--- Teil a: Defizite der geladenen Leptonen ---")
for k in "ABC":
    p(f"x_{k} = {X[k]:.14f}")
    p(f"sigma_x_{k} = {SX[k]:.6e}")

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
    q16, q50, q84 = np.percentile(xs, [15.865525, 50, 84.134475])
    NU[name] = dict(R=R, sR=sR, x=xn, lin=lin, mc=(q84 - q16) / 2, q16=q16, q50=q50, q84=q84, xs=xs)
    p(f"\n{name}: dm21 = {d21:.4e} ({s21:.3e}), dm31 = {d31:.4e} ({s31:.3e})")
    p(f"R_{name} = {R:.14f}")
    p(f"sigma_R_{name} = {sR:.14f}")
    p(f"x_nu_{name} = {xn:.14f}")
    p(f"sigma_x_nu_lin_{name} = {lin:.14f}")
    p(f"sigma_x_nu_mc_{name} = {(q84 - q16) / 2:.14f}")
    p(f"  MC: Median {q50:.8f}, 16 % {q16:.8f}, 84 % {q84:.8f} (-{q50 - q16:.8f} / +{q84 - q50:.8f})")
p("\nD2-Fundstelle: notes/research/predictions/Ergebnis_H99_Neutrino_Phase_Bogenrand.md, 'Nachtrag H99b' (Spalte 'IC23 without SK")
p("  atmospheric data', dm31 = 2,521 +0,026/-0,018) und predictions/k221_out.txt ('Spalte IC23 (2.521e-3, 0.022e-3) -> +2.03 sigma').")
p("  dm21 der Spalte ohne SK steht dort nicht getrennt; 7.537e-5 (0.097e-5) wie D1 reproduziert die +2.03 sigma.")
_R = 7.537e-5 / 2.521e-3
p(f"  Probe: (0.030839 - R)/sigma_R = {(0.030839 - _R) / (_R * math.hypot(0.097 / 7.537, 0.022 / 2.521)):+.4f} sigma")
_a = DATA["D1"]
_R = _a[0] / _a[2]
_s = _R * math.hypot(_a[1] / _a[0], 0.021e-3 / _a[2])
p(f"Empfindlichkeit: D1 mit sigma_dm31 = 0,021 statt 0,0205: sigma_x_nu_lin = {(x_nu_of_R(_R - _s) - x_nu_of_R(_R + _s)) / 2:.8f}")

# ------------------------------------------------------------------ Kandidaten
beta = M.P0["beta"]
eta = math.atanh(beta)
CAND = [
    ("1", 1.0), ("2", 2.0), ("x_C/x_A", X["C"] / X["A"]),
    ("cosh eta", math.cosh(eta)), ("1/cosh eta", 1 / math.cosh(eta)),
    ("gamma_L", M.gamma_L(beta)), ("1/gamma_L", 1 / M.gamma_L(beta)),
    ("e^eta", math.exp(eta)), ("e^-eta", math.exp(-eta)),
    ("cosh^2 eta", 1 / (1 - beta ** 2)), ("1+beta^2", 1 + beta ** 2),
    ("3/2", 1.5), ("3", 3.0), ("sqrt2", math.sqrt(2)), ("sqrt3", math.sqrt(3)), ("2/sqrt3", 2 / math.sqrt(3)),
]
assert len(CAND) == 16
QC = np.array([v for _, v in CAND])
p(f"\nbeta_sym = {beta:.10f}, eta = artanh beta_sym = {eta:.12f}")

lists = np.exp(np.random.default_rng(SEED).uniform(math.log(0.5), math.log(3.0), size=(NRAND, 16)))
p("\n--- q_obs, Ausschluss q = 1 / q = 2, Teil b ---")
SUMM = []
for name in DATA:
    n = NU[name]
    for k in "ABC":
        tag = f"{name}_x{k}"
        x, sx = X[k], SX[k]
        q = n["x"] / x
        smc = q * math.hypot(n["mc"] / n["x"], sx / x)
        slin = q * math.hypot(n["lin"] / n["x"], sx / x)
        d = (QC - q) / smc
        dl = (QC - q) / slin
        dR = np.array([(n["R"] - R_NO(np.pi / 6 - c * x)) / n["sR"] if c * x < np.pi / 12 else np.nan for c in QC])
        p(f"\n### {tag}")
        p(f"q_obs_{tag} = {q:.14f}")
        p(f"sigma_q_mc_{tag} = {smc:.14f}")
        p(f"sigma_q_lin_{tag} = {slin:.14f}")
        for qq in (1, 2):
            zmc = (n["x"] - qq * x) / math.hypot(n["mc"], qq * sx)
            zl = (n["x"] - qq * x) / math.hypot(n["lin"], qq * sx)
            zR = (n["R"] - R_NO(np.pi / 6 - qq * x)) / n["sR"]
            frac = float(np.mean(n["xs"] <= qq * x))
            tail = frac if zl > 0 else 1 - frac
            p(f"excl_q{qq}_{tag}: (x_nu - {qq} x)/sigma_mc = {zmc:+.4f}; linear {zl:+.4f}; R-Raum {zR:+.4f}; "
              f"MC-Anteil jenseits {qq}x = {tail:.6f}")
        p(f"  {'Nr':>2} {'Kandidat':<11} {'Wert':>14} {'sig(MC)':>10} {'sig(lin)':>10} {'sig(R)':>10}   (sig MC/lin: (q_c-q_obs)/sigma_q; R: (R_obs-R(q_c x))/sigma_R)")
        for i, (nm, v) in enumerate(CAND, 1):
            p(f"  {i:>2} {nm:<11} {v:14.10f} {d[i-1]:+10.4f} {dl[i-1]:+10.4f} {dR[i-1]:+10.4f}" + ("   TREFFER<=1" if abs(d[i - 1]) <= 1 else ""))
        hits = [CAND[i][0] for i in range(16) if abs(d[i]) <= 1]
        hl = [CAND[i][0] for i in range(16) if abs(dl[i]) <= 1]
        hR = [CAND[i][0] for i in range(16) if abs(dR[i]) <= 1]
        rh = (np.abs(lists - q) <= smc).sum(axis=1)
        frac = float(np.mean(rh >= len(hits)))
        frac_l = float(np.mean((np.abs(lists - q) <= slin).sum(axis=1) >= len(hl)))
        p(f"hits_{tag} = {len(hits)}")
        p(f"  Treffer (MC): {hits}; linear: {hl}; R-Raum: {hR}")
        p(f"rand_frac_{tag} = {frac:.5f}   (linear-sigma: {frac_l:.5f}; Mittel Treffer je Zufallsliste {rh.mean():.4f}; "
          f"Anteil >=1 Treffer {np.mean(rh >= 1):.5f})")
        SUMM.append((tag, hits, frac, (n["x"] - x) / math.hypot(n["mc"], sx)))
        if tag == "D1_xA":
            p(f"excl_q1_lin = {(n['x'] - x) / math.hypot(n['lin'], sx):.13f}")
            p(f"excl_q2_lin = {(n['x'] - 2 * x) / math.hypot(n['lin'], 2 * sx):.13f}")
            for i in range(16):
                p(f"qc{i+1:02d} = {QC[i]:.14f}")
                p(f"siglin{i+1:02d} = {dl[i]:.12f}")
            ZL = dl

# ------------------------------------------------------------------ Teil d
p("\n--- Teil d: Genauigkeit (D1, Nenner x_A) ---")
n, x = NU["D1"], X["A"]
q = n["x"] / x
rel = math.hypot(0.003, 0.002)
sRf = n["R"] * rel
sxf = (x_nu_of_R(n["R"] - sRf) - x_nu_of_R(n["R"] + sRf)) / 2
sqf = math.hypot(sxf / x, q * SX["A"] / x)
h = 1e-6
dxdR = (x_nu_of_R(n["R"] + h) - x_nu_of_R(n["R"] - h)) / (2 * h)
p(f"rel_sigma_R_future = {rel:.14f}")
p(f"sigma_q_future = {sqf:.14f}")
p(f"dx_nu_dR = {dxdR:.12f}")
p(f"dev_q1_future = {(q - 1) / sqf:.12f}   (heutiger Zentralwert gegen q = 1)")
p(f"  {'Nr':>2} {'Kandidat':<11} {'|q_c-1|/sigma_q(Zukunft)':>26} {'noetige rel. sigma_R fuer 3 sigma':>36}")
for i, (nm, v) in enumerate(CAND, 1):
    if i == 1:
        continue
    need = abs(v - 1) / 3 * x / (abs(dxdR) * n["R"])
    p(f"  {i:>2} {nm:<11} {abs(v - 1) / sqf:26.4f} {need:36.6%}")
j = min(range(1, 16), key=lambda i: abs(QC[i] - 1))
need = abs(QC[j] - 1) / 3 * x / (abs(dxdR) * n["R"])
p(f"naechster Kandidat zu q = 1: {CAND[j][0]}")
p(f"sep_nearest_future = {abs(QC[j] - 1) / sqf:.12f}")
p(f"need_relR_3sigma = {need:.14f}")
hk = 1e-5
dxdK = (x_nu_of_R(n["R"], K0 + hk) - x_nu_of_R(n["R"], K0 - hk)) / (2 * hk)
p(f"\ndx_nu_dK = {dxdK:.10f}   (bei festem R_D1)")
p(f"DeltaK_lin = {-(n['x'] - x) / dxdK:.14f}")
Ks = brentq(lambda K: R_NO(np.pi / 6 - x, K) - n["R"], K0 - 0.02, K0 + 0.02, xtol=1e-16, rtol=1e-15)
p(f"DeltaK_exact = {Ks - K0:.14f}   (K mit x_nu = x_A bei R_D1: {Ks:.12f})")

# ------------------------------------------------------------------ Zusatz: Grenzfall (nicht in der Vorab-Notiz)
p("\n--- Zusatz (nicht in der Vorab-Notiz): Grenzfall x_C/x_A mit D1 / Nenner x_A an der 1-sigma-Kante ---")
n, x = NU["D1"], X["A"]
q = n["x"] / x
for lab, s_nu in (("MC Saat 628 (massgeblich)", n["mc"]), ("linear", n["lin"])):
    dd = (X["C"] / x - q) / (q * math.hypot(s_nu / n["x"], SX["A"] / x))
    p(f"{lab}: |d_03| = {abs(dd):.8f}  -> {'<= 1 (Treffer)' if abs(dd) <= 1 else '> 1 (kein Treffer)'}")
cnt = 0
for seed in range(1, 41):
    r = np.random.default_rng(seed)
    Rs = (DATA["D1"][0] + DATA["D1"][1] * r.standard_normal(NMC)) / (DATA["D1"][2] + DATA["D1"][3] * r.standard_normal(NMC))
    grid = np.linspace(Rs.min() * 0.999, Rs.max() * 1.001, 4001)
    xs = np.interp(Rs, grid, np.array([x_nu_of_R(v) for v in grid]))
    a, b = np.percentile(xs, [15.865525, 84.134475])
    cnt += abs(X["C"] - n["x"]) <= (b - a) / 2
p(f"MC mit den Saaten 1..40: x_C/x_A innerhalb 1 sigma in {cnt} von 40 Faellen")

# ------------------------------------------------------------------ Kontrollen
p("\n--- PASS/FAIL Kriterium a (Kontrolle) ---")
npass = nfail = 0


def chk(label, ok):
    global npass, nfail
    npass += bool(ok); nfail += (not ok)
    p(f"{'PASS' if ok else 'FAIL'}  {label}")


n = NU["D1"]
chk(f"x_A = {X['A']:.10f} gegen phi = 0.0395773407 (1e-8)", abs(X["A"] - 0.0395773407) <= 1e-8)
chk(f"x_B = {X['B']:.10f} gegen H213 0.03957463 (1e-8)", abs(X["B"] - 0.03957463) <= 1e-8)
chk(f"x_nu(D1) = {n['x']:.8f} gegen H213 0.043359 (2e-5)", abs(n["x"] - 0.043359) <= 2e-5)
chk(f"sigma x_nu lin = {n['lin']:.6f} gegen H213 0.002128 (2e-5)", abs(n["lin"] - 0.002128) <= 2e-5)
chk(f"delta_e volles Modell = {math.degrees(d_f):.4f} gegen 132.6377 Grad (5e-5)", abs(math.degrees(d_f) - 132.6377) <= 5e-5)
z1 = (n["x"] - X["A"]) / math.hypot(n["mc"], SX["A"])
z2 = (n["x"] - 2 * X["A"]) / math.hypot(n["mc"], 2 * SX["A"])
chk(f"q = 1 mit D1 bei {abs(z1):.3f} sigma (1,5 bis 2,1)", 1.5 <= abs(z1) <= 2.1)
chk(f"q = 2 mit D1 bei {abs(z2):.3f} sigma (> 10)", abs(z2) > 10)
p(f"Bilanz: {npass} PASS, {nfail} FAIL")
p("\n--- Kriterium b: Fakten ---")
for tag, hits, frac, zq1 in SUMM:
    ne1 = [h_ for h_ in hits if h_ != "1"]
    p(f"b {tag}: Kandidaten q != 1 innerhalb 1 sigma: {len(ne1)} {ne1}; q = 1 bei {abs(zq1):.3f} sigma (Schwelle > 3); "
      f"Zufallsanteil >= {len(hits)} Treffer: {frac:.4f} (Schwelle <= 0.05)")

(HERE / "k903_out.txt").write_text("\n".join(OUT) + "\n", encoding="utf-8")
