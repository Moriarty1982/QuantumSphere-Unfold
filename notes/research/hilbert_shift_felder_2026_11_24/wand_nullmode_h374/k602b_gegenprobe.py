"""H374 / k602b: unabhaengige Gegenprobe (Python: sympy + mpmath + numpy) zu k602_nullmode.wl."""
import sympy as sp, mpmath as mp, numpy as np
mp.mp.dps = 30

def say(l, v): print(f"{l} = {v}")

x, lam, s, om = sp.symbols('x lam s om', positive=True)
say("PY", f"sympy {sp.__version__}, mpmath {mp.__version__}, numpy {np.__version__}")

# A. phi^4
p = sp.symbols('p', real=True)
V = lam*(p**2-1)**2
w = 1/sp.sqrt(2*lam)
phiK = sp.tanh(x/w)
# sqrt(2V(phiK)) = sqrt(2 lam) (1 - tanh^2) = sqrt(2 lam) sech^2
bps_ok = sp.simplify((sp.diff(phiK, x) - sp.sqrt(2*lam)*(1-phiK**2)).rewrite(sp.exp)) == 0
say("A: BPS phi' = Sqrt[2V] erfuellt", bps_ok)
Vpp = sp.diff(V, p, 2)
m2 = sp.simplify(Vpp.subs(p, 1))
say("A: m^2 = V''(1)", m2)
Ueff = Vpp.subs(p, phiK)
fl = lambda f: -sp.diff(f, x, 2) + Ueff*f
z0 = sp.sech(x/w)**2; z1 = sp.sech(x/w)*sp.tanh(x/w)
r0 = sp.simplify((fl(z0)/z0).rewrite(sp.exp))
r1 = sp.simplify((fl(z1)/z1/m2).rewrite(sp.exp))
say("A: Nullmode sech^2: Eigenwert", r0)
say("A: Formmode sech tanh: Eigenwert / m^2", r1)
say("A: Nullmode proportional phiK'", sp.simplify((sp.diff(phiK, x)/z0).rewrite(sp.exp)))
say("A: Potential an Unendlich / m^2 (Kontinuumsgrenze)", sp.limit(sp.simplify(Ueff/m2), x, sp.oo))

# numerisch: Poeschl-Teller, w = 1 (lam = 1/2): U = m2 (1 - 3/2 sech^2(x)), m2 = 4
lam0 = sp.Rational(1, 2)
m2n = float(m2.subs(lam, lam0))
N, L = 3000, 30.0
xs = np.linspace(-L, L, N); h = xs[1]-xs[0]
U = m2n*(1 - 1.5/np.cosh(xs)**2)
H = np.diag(2/h**2 + U) + np.diag(-np.ones(N-1)/h**2, 1) + np.diag(-np.ones(N-1)/h**2, -1)
ev = np.linalg.eigvalsh(H)
bound = ev[ev < m2n - 1e-3]
print("A-num: Eigenwerte unterhalb m^2 =", np.round(bound, 5), " Anzahl", len(bound), " erwartet 0 und", 0.75*m2n)
say("A-num: genau zwei gebundene Zustaende 0 und 3/4 m^2", len(bound) == 2 and abs(bound[0]) < 1e-3 and abs(bound[1]-0.75*m2n) < 1e-3)

# B. Dreiteilung
gN = sp.Matrix([[0, 1], [0, 0]]); gF = sp.Matrix([[0, 1], [-om**2, 0]]); gS = sp.Matrix([[0, 1], [1, 0]])
say("B: Lage X: Erzeuger in (X, Xdot) quadriert", (gN*gN).tolist())
say("B: Formmode: Erzeuger quadriert (omega^2 = 3/4 m^2)", (gF*gF).tolist())
a, b = sp.cosh(s), sp.sinh(s)
ok = sp.simplify(sp.diff(b/a, s) - (1-(b/a)**2)) == 0 and gS*gS == sp.eye(2)
say("B: Profil: (a,b)' = gSpiegel.(a,b) => phi = b/a erfuellt phi' = 1 - phi^2", ok)
say("B: Fluesse: exp(s gNull) linear, exp(s gSpiegel) cosh/sinh",
    [sp.simplify((s*gN).exp()).tolist(), (s*gS).exp().applyfunc(lambda e: sp.simplify(e.rewrite(sp.exp))).tolist()])

# C. Zaehlung
km = 400
korr = (mp.mpf('0.549074'), mp.mpf('0.549784'))
def gam(afun, g0):
    avals = [afun(k) for k in range(1, km+1)]
    return mp.findroot(lambda g: mp.fsum([mp.power(2, 1-g*av) for av in avals]) - 1, g0)
gs = gam(lambda k: mp.mpf(k+1)/2, 1.9)
gc = gam(lambda k: mp.sqrt(mp.mpf(k)*(k+2)/3), 1.9)
for g in (gs, gc):
    ph = 1/g; X = mp.atanh(ph)
    say("C: Zaehlung gamma = " + mp.nstr(g, 8) + ": phi* = 1/gamma, Lage X*/w = artanh(phi*), im Korridor?",
        [mp.nstr(ph, 10), mp.nstr(X, 10), korr[0] <= X <= korr[1]])
say("C: Lage bei phi* = 1/2 exakt", mp.almosteq(mp.atanh(mp.mpf(1)/2), mp.log(3)/2, 1e-28) and sp.simplify(sp.atanh(sp.Rational(1, 2)).rewrite(sp.log) - sp.log(3)/2) == 0)
say("C (nicht blind): omega_Form/m = Sqrt[3]/2 = Sech[(1/2) ln 3]", mp.almosteq(mp.sqrt(3)/2, mp.sech(mp.log(3)/2), 1e-28) and sp.simplify(sp.sqrt(3)/2 - sp.sech(sp.log(3)/2).rewrite(sp.exp)) == 0)

# D. Sinus-Gordon
phiSG = 4*sp.atan(sp.exp(x))
res = sp.simplify(sp.diff(phiSG, x, 2) - sp.sin(phiSG))
samples = [abs(mp.mpf(sp.N(sp.diff(phiSG, x, 2).subs(x, t) - sp.sin(phiSG).subs(x, t), 30))) for t in range(-3, 4)]
say("D: SG-Kink erfuellt phi'' = sin phi (Rest an 7 Stellen, und FullSimplify)", [mp.nstr(max(samples), 3), res])
cosK = sp.simplify((sp.cos(phiSG)).rewrite(sp.exp))
dphi = sp.diff(phiSG, x)
ev0 = sp.simplify((-sp.diff(dphi, x, 2) + sp.cos(phiSG)*dphi)/dphi)
say("D: SG-Nullmode phi': Eigenwert", ev0)
# exakt: u = e^x, cos(4 atan u) = Re((1+iu)^4/(1+u^2)^2) rational in u
u = sp.symbols('u', positive=True)
cosu = sp.re(sp.expand((1+sp.I*u)**4))/(1+u**2)**2
sech2u = 4*u**2/(1+u**2)**2
pot_exact = sp.simplify(cosu - (1-2*sech2u)) == 0
pot_num = max(abs(float(sp.N(sp.cos(phiSG).subs(x, t) - (1-2*sp.sech(t)**2)))) for t in np.linspace(-4, 4, 17)) < 1e-12
say("D: SG-Potential 1 - 2 sech^2 (eine gebundene Mode, keine Formmode)", pot_exact and pot_num)
fSG = phiSG/sp.pi - 1
xh = sp.solve(sp.Eq(4*sp.atan(sp.exp(x)), sp.Rational(3, 2)*sp.pi), x)  # f=1/2 -> phi = 3pi/2
xh = xh[0]
slope = sp.diff(fSG, x).subs(x, 0)
vals = [mp.mpf(sp.N(xh, 30)), mp.mpf(sp.N(xh*slope, 30))]
say("D: SG Lage bei f = 1/2 (eigene Einheit), mit Anschluss Steigung 1 in der Mitte", [mp.nstr(v, 10) for v in vals])
say("D: im Korridor?", [korr[0] <= v <= korr[1] for v in vals])
# numerisch SG: U = 1 - 2 sech^2
U = 1 - 2/np.cosh(xs)**2
H = np.diag(2/h**2 + U) + np.diag(-np.ones(N-1)/h**2, 1) + np.diag(-np.ones(N-1)/h**2, -1)
ev = np.linalg.eigvalsh(H); bound = ev[ev < 1 - 1e-3]
print("D-num: Eigenwerte unterhalb 1 =", np.round(bound, 5), " Anzahl", len(bound))
say("D-num: genau ein gebundener Zustand (0) unter 1", len(bound) == 1 and abs(bound[0]) < 1e-3)
