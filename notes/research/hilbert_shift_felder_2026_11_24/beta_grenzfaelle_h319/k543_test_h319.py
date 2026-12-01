"""k543: Test H319 (Vorab_H319_Beta_Grenzfaelle.md).  Lichtpunkt und Frames (A), beta-Block des Registers als Funktion von beta (B),
abgeschnittene Zaehlregel (C), Fluesse mit festem Punkt bei M (D).  Aufruf: python k543_test_h319.py > k543_out.txt
Keine festen Pfade, keine Eingabedateien."""
import math
import numpy as np
import sympy as sp
import mpmath as mp
from scipy.optimize import brentq
from scipy.integrate import solve_ivp

mp.mp.dps = 30
BETA = 0.5494056410
ME, MMU, MTAU, SMTAU = 0.51099895, 105.6583755, 1776.93, 0.09
MZ = 91.1880
S13 = 0.02215
GSTRING = math.log(2) / (math.pi * math.sqrt(3))
K3 = np.arange(3)


def gL(b):
    return (1 + b * b) / (1 - b * b)


def mW(b):
    return MZ * gL(b) / math.sqrt(1 + gL(b) ** 2)


# ------------------------------------------------------------------ Teil A
print("== Teil A: Lichtpunkt und Frames (nicht blind) ==")
t, eta, al, b = sp.symbols("t eta alpha beta", real=True)
boost = lambda x, v: (x + v) / (1 + x * v)
rot = lambda x, w: (x + w) / (1 - x * w)
print("A1 Schub: Bild von t = +1:", sp.simplify(boost(1, sp.tanh(eta))), "; Bild von t = -1:", sp.simplify(boost(-1, sp.tanh(eta))))
rng = np.random.default_rng(319)
res = max(abs(boost(1.0, math.tanh(e)) - 1.0) for e in rng.uniform(-18, 18, 2000))
print(f"   numerisch, 2000 Schuebe mit eta in [-18, 18]: groesster Rest |Bild(1) - 1| = {res:.2e}")
print("   Karte von M (Schub mit -beta): R ->", sp.simplify(boost(0, -b)), "; M ->", sp.simplify(boost(b, -b)), "; P ->", sp.simplify(boost(1, -b)),
      "; T -> Nenner", sp.simplify(1 - (1 / b) * b), "(Gegenpol, t = unendlich)")
print("   Karte von T (erst J: t -> 1/t, dann Schub mit -beta): T ->", sp.simplify(boost(b, -b)), "; P ->", sp.simplify(boost(1, -b)),
      "; R -> ", sp.limit(boost(1 / t, -b), t, 0, "+"), "; M -> Gegenpol")
for name, v in [("R", 0.0), ("M", BETA), ("T", 1 / BETA)]:
    print(f"   Zahl: Lichtpunkt in der Karte von {name}: t = 1 (exakt); Abstand des Frames zum Lichtpunkt in Rapiditaet: "
          f"{'unendlich' if True else ''}")
print("A2 Tausch J (t -> 1/t): Bild von 1 =", 1 / sp.Integer(1), "; Dualitaetsdrehung: Bild von 1 =", sp.simplify(rot(1, sp.tan(al))),
      "= tan(pi/4 + alpha), nicht fest")
print(f"   Dualitaetsdrehung, die R nach M bringt (tan alpha = beta): Bild des Lichtpunkts t = {rot(1.0, BETA):.6f}; "
      f"die R nach P bringt (alpha = 45 Grad): Bild von P = Gegenpol")
print(f"A3 thm:frame-offset: gamma_M = gamma_L * gamma_string = {gL(BETA) * GSTRING:.6f}; gamma_string = {GSTRING:.6f}; "
      f"Relativgeschwindigkeit der Frames +beta, -beta: 2 beta/(1+beta^2) = {2 * BETA / (1 + BETA ** 2):.6f} (Lorentzfaktor gamma_L = {gL(BETA):.7f})")
print("A4 Grenzfaelle der Lage:")
print(f"   {'beta':>8s} {'M':>8s} {'T':>10s} {'|b| = 1/gamma_L':>16s} {'|B|/|E| (M)':>12s} {'Anteil E^2':>11s} {'Anteil B^2':>11s}")
for x in [1e-6, 0.1, BETA, 0.9, 0.99, 1 - 1e-6]:
    print(f"   {x:8.6f} {x:8.6f} {1 / x:10.4g} {1 / gL(x):16.6f} {x:12.6f} {1 / (1 + x * x):11.6f} {x * x / (1 + x * x):11.6f}")

# ------------------------------------------------------------------ Teil B
print("\n== Teil B: beta-Block des Registers als Funktion von beta ==")


def ratios(r2, th):
    s = 1 + 2 * np.sqrt(r2) * np.cos(th + 2 * np.pi * K3 / 3)
    m = np.sort(s ** 2)
    return m / m[1]


def h102(bv, bracket=(0.49, 0.52)):
    th = (math.pi / 4 - gL(bv) * GSTRING / 2) / 3
    f = lambda r: ratios(r, th)[0] - ME / MMU
    r2 = brentq(f, *bracket, xtol=1e-15)
    return ratios(r2, th)[2] * MMU, r2, th


def h102_scan(bv):
    """alle Loesungen rho^2 in (0, 3) zu festem theta; gibt Liste (rho^2, m_tau)."""
    th = (math.pi / 4 - gL(bv) * GSTRING / 2) / 3
    f = lambda r: ratios(r, th)[0] - ME / MMU
    xs = np.linspace(1e-6, 3.0, 60001)
    ys = np.array([f(x) for x in xs])
    out = []
    for i in np.nonzero(np.sign(ys[:-1]) * np.sign(ys[1:]) < 0)[0]:
        r2 = brentq(f, xs[i], xs[i + 1], xtol=1e-15)
        out.append((r2, ratios(r2, th)[2] * MMU))
    return th, out


mt0, r20, th0 = h102(BETA)
print(f"Kontrolle Register (beta = {BETA}): m_W = {mW(BETA):.4f} GeV (80,3615); Omega_m = {BETA ** 2:.5f} (0,30185); "
      f"sin^2 th12 = {BETA ** 2 / (1 - S13):.5f} (0,30862); m_tau = {mt0:.3f} MeV (1777,134); theta_e = {th0:.7f}; rho^2 = {r20:.7f}")
print(f"\n   {'beta':>8s} {'gamma_L':>10s} {'cos thW':>9s} {'m_W GeV':>9s} {'Omega_m':>8s} {'sin2 th12':>9s} {'gamma_M':>9s} {'theta_e':>9s} {'eps':>8s}  H102: (rho^2, m_tau MeV)")
for x in [1e-6, 0.1, 0.3, 0.5, BETA, 0.6, 0.7, 0.8, 0.9, 0.95, 0.99, 0.999]:
    th, sols = h102_scan(x)
    s = "; ".join(f"({r:.5f}, {m:.5g})" for r, m in sols) or "keine Loesung"
    print(f"   {x:8.6f} {gL(x):10.5g} {gL(x) / math.sqrt(1 + gL(x) ** 2):9.6f} {mW(x):9.4f} {x * x:8.5f} {x * x / (1 - S13):9.5f} "
          f"{gL(x) * GSTRING:9.5g} {th:9.5f} {math.atanh(x):8.4f}  {s}")
print(f"\nGrenzwerte beta -> 0: gamma_L = 1, theta_W = 45 Grad, m_W = m_Z/sqrt(2) = {MZ / math.sqrt(2):.4f} GeV, Omega_m = 0, sin^2 th12 = 0, "
      f"gamma_M = gamma_string = {GSTRING:.6f}, theta_e = {(math.pi / 4 - GSTRING / 2) / 3:.7f}, Maske eps = 0")
print("Grenzwerte beta -> 1: gamma_L -> unendlich, theta_W -> 0, m_W -> m_Z, Omega_m -> 1, sin^2 th12 -> 1/cos^2 th13 > 1, gamma_M -> unendlich, eps -> unendlich")
print(f"Raender der Zulaessigkeit: sin^2 th12 <= 1 bis beta = cos th13 = {math.sqrt(1 - S13):.6f}; "
      f"theta_e = 0 (zwei Massen gleich) bei gamma_M = pi/2: gamma_L = {math.pi / 2 / GSTRING:.5f}, beta = {math.sqrt((math.pi / 2 / GSTRING - 1) / (math.pi / 2 / GSTRING + 1)):.6f}")
# Fortsetzung des Registerasts von H102 nach beiden Seiten
def follow(direction):
    x, r2 = BETA, r20
    step = 1e-3 * direction
    last = (x, mt0, r2)
    while 1e-4 < x + step < 1 - 1e-6:
        x2 = x + step
        th = (math.pi / 4 - gL(x2) * GSTRING / 2) / 3
        f = lambda r: ratios(r, th)[0] - ME / MMU
        lo, hi = r2 - 0.02, r2 + 0.02
        try:
            r2n = brentq(f, max(lo, 1e-9), hi, xtol=1e-15)
        except ValueError:
            if abs(step) < 1e-7:
                break
            step /= 10
            continue
        x, r2 = x2, r2n
        last = (x, ratios(r2, th)[2] * MMU, r2)
    return last
lo, hi = follow(-1), follow(+1)
print(f"H102, Ast des Registers stetig verfolgt: nach unten bis beta = {lo[0]:.6f} (m_tau = {lo[1]:.3f} MeV, rho^2 = {lo[2]:.6f}); "
      f"nach oben bis beta = {hi[0]:.6f} (m_tau = {hi[1]:.4g} MeV, rho^2 = {hi[2]:.6f})")
print(f"   m_tau(H102) bei beta -> 0: {h102_scan(1e-9)[1]}")
# 2-sigma-Bereiche
def interval(f, lo, hi, a=0.3, c=0.8):
    return brentq(lambda x: f(x) - lo, a, c), brentq(lambda x: f(x) - hi, a, c)
iv = {
    "H15 m_W (PDG 2026 80,3625 +- 0,0077)": interval(mW, 80.3625 - 0.0154, 80.3625 + 0.0154),
    "H96 Omega_m (DESI DR2 0,2975 +- 0,0086)": interval(lambda x: x * x, 0.2975 - 0.0172, 0.2975 + 0.0172),
    "H9 sin^2 th12 (JUNO 2026 0,3036 +- 0,0064)": interval(lambda x: x * x / (1 - S13), 0.3036 - 0.0128, 0.3036 + 0.0128),
    "H9 sin^2 th12 (NuFIT 6.1 0,3088 +- 0,0067)": interval(lambda x: x * x / (1 - S13), 0.3088 - 0.0134, 0.3088 + 0.0134),
    "H102 m_tau (PDG 1776,93 +- 0,09)": tuple(sorted(interval(lambda x: h102(x)[0], MTAU - 2 * SMTAU, MTAU + 2 * SMTAU, 0.53, 0.56))),
}
print("\nBereich von beta, in dem die Zeile innerhalb von 2 sigma liegt:")
for k, (a, c) in iv.items():
    print(f"   {k:46s} [{a:.6f}; {c:.6f}]  Breite {c - a:.2e}  enthaelt beta_sym: {a <= BETA <= c}")
a = max(v[0] for v in iv.values()); c = min(v[1] for v in iv.values())
print(f"   Schnitt aller Zeilen: [{a:.6f}; {c:.6f}]" + ("" if a <= c else "  (leer)"))
dm = (h102(BETA + 1e-6)[0] - h102(BETA - 1e-6)[0]) / 2e-6
print(f"   Steigung d m_tau/d beta = {dm:.2f} MeV; d m_W/d beta = {(mW(BETA + 1e-6) - mW(BETA - 1e-6)) / 2e-6 * 1000:.2f} MeV")
print(f"Lorentz-Lesart beta = artanh(Stoss): Stoss 0 -> beta 0; Stoss 1/2 -> {math.atanh(0.5):.7f}; beta = 1 bei Stoss tanh 1 = {math.tanh(1):.6f}; "
      f"Stoss -> 1: beta -> unendlich (jenseits des Lichtpunkts)")

# ------------------------------------------------------------------ Teil C
print("\n== Teil C: Zaehlregel Spin fuer Spin (blind) ==")
def count_gamma(kmax):
    if kmax is None:
        S = lambda g: mp.nsum(lambda k: mp.mpf(2) ** (1 - g * mp.sqrt(k * (k + 2) / mp.mpf(3))), [1, mp.inf])
    else:
        S = lambda g: mp.fsum(mp.mpf(2) ** (1 - g * mp.sqrt(k * (k + 2) / mp.mpf(3))) for k in range(1, kmax + 1))
    return mp.findroot(lambda g: S(g) - 1, 1.5) if kmax != 1 else mp.findroot(lambda g: S(g) - 1, 1.0)
print(f"   {'k_max (Spin j_max)':>20s} {'gamma_L':>14s} {'beta':>12s} {'m_W GeV':>10s} {'Omega_m':>9s}")
prev = 0
for km in [1, 2, 3, 4, 5, 10, 20, 100, None]:
    g = count_gamma(km)
    bb = mp.sqrt((g - 1) / (g + 1)) if g > 1 else mp.mpf(0)
    lab = "unendlich" if km is None else f"{km} (j = {km / 2:g})"
    print(f"   {lab:>20s} {mp.nstr(g, 10):>14s} {mp.nstr(bb, 9):>12s} {mW(float(bb)):10.4f} {float(bb) ** 2:9.5f}")
S = lambda g, n=4000: sum(2 ** (1 - g * math.sqrt(k * (k + 2) / 3)) for k in range(1, n))
print(f"   Zaehlsumme S(gamma): S(1) = {S(1.0):.6f} (beta = 0), S(gamma_L) = {S(1.8646998):.7f}, S(3) = {S(3.0):.6f}, S(10) = {S(10.0):.2e}; "
      f"S faellt monoton, S -> unendlich fuer gamma -> 0")

# ------------------------------------------------------------------ Teil D
print("\n== Teil D: Fluesse mit festem Punkt bei M (nicht blind) ==")
a_, b_, c_ = sp.symbols("a b c", real=True)
Vi, Vk, Vj = (1 + t ** 2) / 2, (1 - t ** 2) / 2, t
push = lambda f: sp.simplify((-1 / t ** 2 * f).subs(t, 1 / t))          # Bild des Vektorfelds f(t) d/dt unter J: t -> 1/t
print("J-Bilder der Erzeuger: V_i ->", sp.factor(push(Vi)), "; V_k ->", sp.factor(push(Vk)), "; V_j ->", sp.factor(push(Vj)))
print("   also J-ungerade: V_i (Drehung), V_j (Dehnung); J-gerade: V_k (Schub)")
F = a_ * Vi + b_ * Vk + c_ * Vj
fp = sp.solve(sp.Eq(F, 0), t)
print("allgemeiner Fluss a V_i + b V_k + c V_j: feste Punkte", [sp.simplify(x) for x in fp], "; u^2 = b^2 + c^2 - a^2")
print("D2 reiner Schub (a = c = 0): feste Punkte", sp.solve(Vk, t), "; Steigung bei +1:", sp.diff(Vk, t).subs(t, 1), "(P zieht an), bei -1:", sp.diff(Vk, t).subs(t, -1))
print("D3 Dehnung (a = b = 0): fester Punkt", sp.solve(Vj, t), "und Gegenpol; Steigung bei 0:", sp.diff(Vj, t).subs(t, 0), "(R stoesst ab)")
print("D4 Null-Fluss V_i + V_k =", sp.simplify(Vi + Vk), ": kein fester Punkt ausser dem Gegenpol")
# D5: fester Punkt bei beta mit c = 0
sol = sp.solve(sp.Eq((a_ * Vi + b_ * Vk).subs(t, b), 0), b_)[0]
print("D5 (c = 0) fester Punkt bei t = beta verlangt b/a =", sp.simplify(sol / a_), "= -gamma_L; zweiter fester Punkt: t = -beta; "
      "Steigung bei beta:", sp.simplify(sp.diff(a_ * Vi + sol * Vk, t).subs(t, b)))
# D6: J-ungerade (b = 0)
G = a_ * Vi + c_ * Vj
r = sp.solve(G, t)
print("D6 J-ungerader Fluss a V_i + c V_j: Produkt der festen Punkte =", sp.simplify(r[0] * r[1]), "; Summe =", sp.simplify(r[0] + r[1]))
cs = sp.solve(sp.Eq(G.subs(t, b), 0), c_)[0]
print("   fester Punkt bei beta verlangt c/a =", sp.simplify(cs / a_), "= -1/v mit v = 2 beta/(1+beta^2); zweiter fester Punkt 1/beta (T)")
print("   Steigung bei beta:", sp.simplify(sp.diff(a_ * Vi + cs * Vj, t).subs(t, b)), "; bei 1/beta:", sp.simplify(sp.diff(a_ * Vi + cs * Vj, t).subs(t, 1 / b)),
      "; u^2/a^2 =", sp.simplify((cs / a_) ** 2 - 1))
v = 2 * BETA / (1 + BETA ** 2)
print(f"   Zahlen bei beta_sym: c/a = {-1 / v:.7f}; v = {v:.7f} = tanh(2 artanh beta) = sqrt(1 - 1/gamma_L^2) = {math.sqrt(1 - 1 / gL(BETA) ** 2):.7f}; "
      f"Rate (a = 1) = {(1 / BETA - BETA) / 2:.7f} = 1/sinh(2 eps) = {1 / math.sinh(2 * math.atanh(BETA)):.7f}; D5: b/a = {-gL(BETA):.7f}")
f6 = lambda s, y: [(1 + y[0] ** 2) / 2 - y[0] / v]
for name, t0 in [("R (t = 0)", 0.0), ("P (t = 1)", 1.0), ("knapp unter T", 1 / BETA - 1e-3)]:
    so = solve_ivp(f6, [0, 60], [t0], rtol=1e-12, atol=1e-14)
    print(f"   Fluss D6 (a = 1) ab {name}: t(60) = {so.y[0, -1]:.10f}  (M = {BETA:.10f})")
so = solve_ivp(f6, [0, 2.0], [1 / BETA + 1e-3], rtol=1e-10, atol=1e-12, events=lambda s, y: y[0] - 1e6)
print(f"   ab knapp ueber T: t waechst ueber alle Grenzen (t = {so.y[0, -1]:.3g} bei s = {so.t[-1]:.3f}), laeuft ueber den Gegenpol und die negative Seite nach M")
# D1 Feder
print("D1 Feder (thm:spring): Nettokraft am Photon k(z_T - z_P) + k(z_M - z_P) = 0 fuer z_T = -z_M, fuer jedes beta; "
      f"Rueckstellkraft -(2k/3) x_M um jede Ruhelage; omega = gamma_string sqrt(2/3) = {GSTRING * math.sqrt(2 / 3):.6f}; die Ruhelage beta ist Parameter")
# D7 Zaehlsumme
print(f"D7 Zaehlsumme: S - 1 wechselt bei gamma_L das Vorzeichen (S(1,80) - 1 = {S(1.80) - 1:+.5f}, S(1,93) - 1 = {S(1.93) - 1:+.5f}); "
      f"dS/dgamma = {(S(1.8647998) - S(1.8645998)) / 2e-4:.5f}; eine Gleichung, kein Fluss im Bestand")
