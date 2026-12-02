"""k575 (Test H348): Linie mit Energie mu und Spin s je Laenge in Einstein-Cartan; Zeitsprung gegen Ganghoehe der gekraeuselten Wand.
Vorab: Vorab_H348_EC_Linie_Schraube.md (Commit e101cb4). Einheiten G = c = hbar = 1 (l_P = 1), wo nicht anders gesagt.
Teil A (K-a): Riemann der Aussenmetrik, Zeitsprung, Komar-Drehimpuls je Laenge, Stokes/Cartan-Integral.
Teil B (K-b): Gleichsetzung Zeitsprung = Ganghoehe, Skala gegen Bestand.  Teil C (K-c): Zeitsprung je Compton-Laenge.
Aufruf: python k575_test_h348.py > k575_out.txt
"""
import itertools
import numpy as np
import sympy as sp

t, r, ph, z = sp.symbols("t r phi z", real=True)
a, mu = sp.symbols("a mu", real=True)
X = [t, r, ph, z]
al = 1 - 4 * mu
# ds^2 = -(dt + a dphi)^2 + dr^2 + al^2 r^2 dphi^2 + dz^2
g = sp.zeros(4)
g[0, 0] = -1; g[0, 2] = g[2, 0] = -a; g[2, 2] = -a**2 + al**2 * r**2; g[1, 1] = 1; g[3, 3] = 1
gi = sp.simplify(g.inv())
Gam = [[[sp.simplify(sum(gi[l, k] * (sp.diff(g[k, i], X[j]) + sp.diff(g[k, j], X[i]) - sp.diff(g[i, j], X[k])) for k in range(4)) / 2)
         for j in range(4)] for i in range(4)] for l in range(4)]
def riem(l, i, j, k):
    e = sp.diff(Gam[l][i][k], X[j]) - sp.diff(Gam[l][i][j], X[k])
    e += sum(Gam[l][j][m] * Gam[m][i][k] - Gam[l][k][m] * Gam[m][i][j] for m in range(4))
    return sp.simplify(e)
nz = [(l, i, j, k) for l, i, j, k in itertools.product(range(4), repeat=4) if j < k and riem(l, i, j, k) != 0]
print("== Teil A (K-a) ==")
print(f"  Riemann der Aussenmetrik: nichtverschwindende Komponenten = {len(nz)} (Nullrest symbolisch)")
print(f"  Umfang/(2 pi r) = {al} = 1 - 4 mu  -> Keil Delta = 2 pi (1 - al) = {sp.simplify(2*sp.pi*(1-al))} = 8 pi G mu / c^2")
# Zeitsprung: geschlossene raeumliche Schleife (r, z fest, phi 0..2pi) ist nur in t' = t + a phi geschlossen; Sprung in t:
print(f"  Zeitsprung je Umlauf: Delta t = integral a dphi = {sp.integrate(a, (ph, 0, 2*sp.pi))}")
# Komar-Drehimpuls je Laenge: J = (1/(16 pi)) * Fluss von nabla^mu xi^nu, xi = d_phi, Flaeche r = const, Einheitslaenge in z
xi_low = [g[m, 2] for m in range(4)]           # xi_mu
nab = sp.zeros(4)                               # nabla_mu xi_nu
for m_ in range(4):
    for n_ in range(4):
        nab[m_, n_] = sp.diff(xi_low[n_], X[m_]) - sum(Gam[l][m_][n_] * xi_low[l] for l in range(4))
nab_up = sp.simplify(gi * nab * gi.T)           # nabla^mu xi^nu
sqrtg = sp.sqrt(sp.simplify(-g.det()))
# Komar: J = 1/(16 pi) * integral sqrt(-g) * (nabla^t xi^r - nabla^r xi^t) dphi dz  (Vorzeichenkonvention: J > 0 fuer a > 0 festgestellt)
flux = sp.simplify(sqrtg * (nab_up[1, 0] - nab_up[0, 1]))
Jk = sp.simplify(sp.integrate(flux, (ph, 0, 2 * sp.pi)) / (16 * sp.pi))
print(f"  Komar-Drehimpuls je Laenge (|J|): {sp.simplify(sp.Abs(Jk))}  -> a = 4 J (G = c = 1), Zeitsprung = 8 pi J")
# Stokes/Cartan: e^0 = dt + a(r) dphi innen, Kruemmung von e^0 ganz als Torsion: T^0 = d e^0 = a'(r) dr ^ dphi = kappa S^0, kappa = 8 pi
rr, sig = sp.symbols("rr sigma0", positive=True)
R0 = sp.symbols("R0", positive=True)
sigma = sig * sp.exp(-rr**2 / R0**2)            # Spindichte je Flaeche (Flaechenform S^0 = sigma r dr dphi)
s_tot = sp.integrate(sigma * 2 * sp.pi * rr, (rr, 0, sp.oo))
a_inf = sp.integrate(8 * sp.pi * sigma * rr, (rr, 0, sp.oo))   # a'(r) = kappa sigma r
print(f"  Stokes: s = {sp.simplify(s_tot)}, a(inf) = {sp.simplify(a_inf)}, a/s = {sp.simplify(a_inf/s_tot)}  (= 4 G/c^3, also J = s)")
print("  Zeitsprung c Delta t = 2 pi a = 8 pi G s / c^3 (Burgers-Vektor in Zeitrichtung)")

print("\n== Teil B (K-b): Gleichsetzung Zeitsprung = Ganghoehe ==")
L = sp.symbols("L", positive=True)
sol = sp.solve(sp.Eq(4 * sp.pi * (1 / L), L), L)   # c Delta t = 4 pi l_P^2 n, n = 1/L
Lsol = sol[0]
print(f"  Fermion-Linie s = n hbar/2: c Delta t = 4 pi l_P^2 n; n = 1/L, c Delta t = L  =>  L = {Lsol} l_P = {float(Lsol):.6f} l_P")
mP = 1.220890e19  # GeV
for name, fak in (("Ganghoehe pi/m (H283)", sp.pi), ("volle Spinordrehung 2 pi/m", 2 * sp.pi)):
    mv = float(fak / Lsol)
    print(f"  {name:30s}: m = {sp.nsimplify(fak/Lsol)} m_P = {mv:.6f} m_P = {mv*mP:.4e} GeV")
best = {"m_e": 0.51099895e-3, "m_mu": 0.1056583755, "m_tau": 1.77686, "m_W": 80.3692, "v": 246.21965,
        "M_Pl (12.209e18)": mP, "reduz. M_Pl (2.435e18)": 2.435e18, "Lambda^(1/4) (2.24e-12)": 2.24e-12}
for fak in (np.pi, 2 * np.pi):
    mv = fak / float(Lsol) * mP
    print(f"  m = {mv:.4e} GeV: " + "; ".join(f"{k} Faktor {mv/v:.3e}" for k, v in best.items()))
print("  Treffer (Faktor < 10) ausser Planck: " + str([k for k, v in best.items() if "Pl" not in k and any(0.1 < f/float(Lsol)*mP/v < 10 for f in (np.pi, 2*np.pi))]))

print("\n== Teil C (K-c): eine Fermion je reduzierter Compton-Laenge ==")
for k in ("m_e", "m_mu", "m_tau"):
    x = best[k] / mP
    print(f"  {k:6s}: c Delta t / lambda_C = 4 pi (m/m_P)^2 = {4*np.pi*x**2:.4e}")
print("  Wand (H280/H283): Ganghoehe * m = pi bei K = 2, invariant unter Umskalierung; EC-Linie: c Delta t * n = 4 pi (l_P n)^2,")
print("  haengt an l_P (eigene Dimension). Kein Parameter der Linie ist dimensionslos 2; K = 2 folgt nicht.")
