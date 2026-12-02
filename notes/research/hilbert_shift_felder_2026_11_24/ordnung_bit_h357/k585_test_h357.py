"""k585: Test H357. Folgt die Ordnung der Neutrinomassen aus K, phi und den Baeumen? Modell k525 (Pfad relativ zum Repo)."""
import math, sys, os
import numpy as np
from scipy.optimize import brentq, fsolve
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as km
P0 = dict(km.P0); phi = P0["phi"]; K0 = 2 / 3


def spec(delta, K=K0):
    r = km.brannen(delta, K); m = np.sort(r ** 2)
    return m


def gap(delta, K=K0):
    """> 0: normal (enges Paar leicht), < 0: invertiert"""
    m = spec(delta, K)
    return (m[2] ** 2 - m[1] ** 2) - (m[1] ** 2 - m[0] ** 2)


print("== Teil A: Ordnung als Funktion von delta, K = 2/3 ==")
grid = np.linspace(0, 2 * math.pi, 72001)
g = np.array([gap(d) for d in grid])
roots = [brentq(gap, grid[i], grid[i + 1], xtol=1e-15) for i in range(len(grid) - 1) if g[i] * g[i + 1] < 0]
print("Grenzen delta* in [0, 2 pi) (Grad):", " ".join(f"{math.degrees(r):.5f}" for r in roots))
frac = float(np.mean(g > 0))
print(f"Anteil des Kreises mit normaler Ordnung: {frac:.5f}")
print("invertierte Bereiche (Grad):", [(round(math.degrees(roots[i]), 4), round(math.degrees(roots[i + 1]), 4))
                                       for i in range(len(roots) - 1) if gap((roots[i] + roots[i + 1]) / 2) < 0])
for name, d in (("Re-Baum pi/6", math.pi / 6), ("pi/6 - phi (Register)", math.pi / 6 - phi), ("pi/6 + phi", math.pi / 6 + phi),
                ("Im-Baum pi/12", math.pi / 12), ("pi/12 - phi", math.pi / 12 - phi), ("pi/12 + phi", math.pi / 12 + phi)):
    m = spec(d); R = (m[1] ** 2 - m[0] ** 2) / (m[2] ** 2 - m[0] ** 2)
    print(f"  {name:24s}: m/m3 = {m[0]/m[2]:.5f}, {m[1]/m[2]:.5f}, 1; R = {R:.6f}; {'normal' if gap(d) > 0 else 'invertiert'}")
near = min(roots, key=lambda r: abs(r - math.pi / 6))
print(f"naechste Grenze zum Re-Baum: {math.degrees(near):.5f} Grad; Abstand {abs(near - math.pi/6):.6f} rad = {abs(near - math.pi/6)/phi:.2f} phi")
near2 = min(roots, key=lambda r: abs(r - math.pi / 12))
print(f"naechste Grenze zum Im-Baum: {math.degrees(near2):.5f} Grad; Abstand {abs(near2 - math.pi/12)/phi:.2f} phi")
print("K-Bereich, in dem pi/6 - phi normal bleibt (K von 1/3 bis 1):")
Ks = np.linspace(1 / 3 + 1e-6, 1.0, 20001)
gk = np.array([gap(math.pi / 6 - phi, K) for K in Ks])
ch = [brentq(lambda K: gap(math.pi / 6 - phi, K), Ks[i], Ks[i + 1]) for i in range(len(Ks) - 1) if gk[i] * gk[i + 1] < 0]
print("   Wechsel bei K =", [round(c, 6) for c in ch], "; normal bei K = 2/3:", gap(math.pi / 6 - phi) > 0,
      "; normal am unteren Rand:", gk[0] > 0, "; am oberen Rand:", gk[-1] > 0)

print("\n== Teil B: Eigenwerte von Nhat gegen Brannen-Wurzeln ==")
worst = 0.0
for sb in (1, -1):
    for d in (math.pi / 6 - phi, math.pi / 6 + phi, math.pi / 6, math.pi / 12 - phi, 0.3, 0.9, 1.3):
        for K in (2 / 3, 0.6, 0.7):
            l = km.brannen(d, K); l = l[np.argsort(abs(l))]
            b2 = ((l[1] - l[2]) ** 2 - (l[0] - 1) ** 2) / 8
            v, _ = km.eig_sorted(km.Nhat(d, sb, K))
            res = float(np.max(np.abs(np.sort(v) - np.sort(l))))
            if b2 >= 0:
                worst = max(worst, res)
            if (d in (math.pi / 6 - phi, 0.9)) and K == 2 / 3:
                print(f"  s_b = {sb:+d}, delta = {d:.6f}, K = 2/3: b^2 = {b2:+.6f}; Eigenwerte {np.round(v, 8)}; Wurzeln {np.round(l, 8)}; Rest {res:.1e}")
print(f"groesster Rest ueber alle Faelle mit b^2 >= 0: {worst:.1e}")
dd = np.linspace(0, 2 * math.pi, 3601)
ok = [((lambda l: ((l[1] - l[2]) ** 2 - (l[0] - 1) ** 2) / 8)(sorted(km.brannen(d, K0), key=abs))) >= 0 for d in dd]
print(f"Anteil des Kreises mit b^2 >= 0 (Nhat reell baubar) bei K = 2/3: {np.mean(ok):.4f}")

print("\n== Teil C: physikalische Ordnung in den Faellen, die die Winkel treffen ==")
lam_b, a0_b = 0.7082670867, 28.3329325258     # aus k574 (H347), bei K, phi des Registers neu geloest


def col_info(p, **bits):
    """PMNS-Betraege und Zuordnung wie in km.full_model, hier offen nachgebaut."""
    out = km.mixing(p, **bits) if hasattr(km, "mixing") else None
    return out


def U_abs2(lam, a0, s, sb, edge, plane=True):
    q = dict(P0); q["lam"] = lam; q["a0"] = a0
    r = km.full_model(q, s=s, sb=sb, edge=edge, plane=plane)
    return r


def fit(s, sb, edge, start):
    def f(v):
        r = U_abs2(v[0], v[1], s, sb, edge)
        return [r["s12"] - 0.3036, r["s13"] - 0.02248]
    sol, info, ier, _ = fsolve(f, start, full_output=True, xtol=1e-12)
    return sol, float(np.max(np.abs(info["fvec"])))


xdeg = math.degrees(phi)
cases = [("Registerpunkt (lambda 2/3, a0 30)", (2 / 3, 30.0, 1, 1, -1))]
for s in (1, -1):
    for sb in (1, -1):
        for edge in (1, -1):
            lam0 = lam_b * s
            a_base = a0_b if edge == -1 else a0_b + xdeg
            a0s = a_base if sb == 1 else -180.0 - a0_b - xdeg + (xdeg if edge == 1 else 0.0)
            sol, res = fit(s, sb, edge, [lam0, a0s])
            cases.append((f"s={s:+d} s_b={sb:+d} Kante={edge:+d} (lambda {sol[0]:+.4f}, a0 {sol[1] % 360:7.2f}, Rest {res:.0e})", (sol[0], sol[1], s, sb, edge)))
allok = True
mnu = spec(math.pi / 6 - phi)
for name, (lam, a0, s, sb, edge) in cases:
    r = U_abs2(lam, a0, s, sb, edge)
    ue = np.array([(1 - r["s12"]) * (1 - r["s13"]), r["s12"] * (1 - r["s13"]), r["s13"]])
    k_small = int(np.argmin(ue))
    ok = (k_small == 2) and gap(math.pi / 6 - phi) > 0
    allok &= ok
    print(f"  {name}: |U_e|^2 = {np.round(ue, 4)} zu Massen m/m3 = {np.round(mnu / mnu[2], 4)}; kleinster Elektron-Anteil bei Masse Nr. {k_small + 1}; delta_CP = {r.get('dcp', float('nan')):.1f}; {'ok' if ok else 'NICHT ok'}")
print("alle Faelle: kleinster Elektron-Anteil bei der groessten Masse und enges Paar leicht:", allok)
