# H373 / k601b: unabhaengige Gegenprobe zu k601_zaehlregel.wl in Python (mpmath, 30 Stellen). Aufruf: python3 k601b_gegenprobe.py
from mpmath import mp, mpf, sqrt, findroot, tanh, tan, atanh, log, lambertw, nstr
mp.dps = 30
KM = 400

def say(l, v): print(l, "=", v)

def area(c, km=KM):
    return [sqrt((mpf(k) * (k + 2) + c) / (3 + c)) for k in range(1, km + 1)]

def gam(c, km=KM):
    a = area(mpf(c), km)
    return findroot(lambda x: sum(mpf(2) ** (1 - x * ak) for ak in a) - 1, mpf("1.9"), tol=mpf(10) ** -28)

def betaB(g): return sqrt((g - 1) / (g + 1))
def eta(g): return atanh(1 / g)
def rho(q2, p):
    if q2 > 0: return tanh(sqrt(q2) * p) / sqrt(q2)
    if q2 == 0: return p
    return tan(sqrt(-q2) * p) / sqrt(-q2)
def delta(c, km=KM):
    c = mpf(c); g = gam(c, km)
    return rho(c, eta(g)) - betaB(g)
def root(lo, hi, km=KM):
    # Bisektion, dann Sekanten-Verfeinerung (c bleibt mpf)
    lo, hi = mpf(lo), mpf(hi); flo = delta(lo, km)
    for _ in range(40):
        m = (lo + hi) / 2; fm = delta(m, km)
        if (fm > 0) == (flo > 0): lo, flo = m, fm
        else: hi = m
    return findroot(lambda c: delta(c, km), (lo + hi) / 2, tol=mpf(10) ** -25)

def f(x, n=12): return nstr(x, n)
korr = (mpf("0.549074"), mpf("0.549784"))
g0, g1 = gam(0), gam(1)
say("A: gamma(0) (Casimir), beta_B(0)", [f(g0), f(betaB(g0))])
say("A: gamma(1) (glatt), beta_B(1)", [f(g1), f(betaB(g1))])
rows = []
for i in range(-4, 9):
    c = mpf(i) / 4; g = gam(c)
    rows.append([f(x, 8) for x in (c, g, betaB(g), eta(g), rho(c, eta(g)), rho(c, eta(g)) - betaB(g))])
say("B: Gitter {c, gamma, beta_B, eta, rho, Delta = rho - beta_B}", rows)
grid = [(mpf(i) / 20 - 1, delta(mpf(i) / 20 - 1)) for i in range(0, 61)]
sc = [(grid[i][0], grid[i + 1][0]) for i in range(60) if (grid[i][1] > 0) != (grid[i + 1][1] > 0)]
say("B: Vorzeichenwechsel von Delta auf dem Gitter (Schrittweite 1/20)", [[f(a, 6), f(b, 6)] for a, b in sc])
roots = [root(a, b) for a, b in sc]
say("B: Nullstellen c*", [f(r) for r in roots])
say("C: gemischte Lesart: beta_B(0), rho(q2 = 0, eta(1)) = eta(1), (1/2) ln 3, Differenz",
    [f(x) for x in (betaB(g0), rho(0, eta(g1)), log(3) / 2, betaB(g0) - rho(0, eta(g1)))])
say("C: einheitlich c = 0: rho(0, eta(0)) = eta(0), -ln beta_B(0), beta_B(0)",
    [f(x) for x in (rho(0, eta(g0)), -log(betaB(g0)), betaB(g0))])
say("C: einheitlich c = 1: rho(1, eta(1)) = 1/gamma(1), beta_B(1)", [f(x) for x in (rho(1, eta(g1)), betaB(g1))])
say("D: je c*: {c*, beta_B(c*), im Korridor?, Abstand zu 0, 1/4, 1}",
    [[f(r, 10), f(betaB(gam(r)), 10), bool(korr[0] <= betaB(gam(r)) <= korr[1]), f(r, 10), f(r - mpf(1) / 4, 10), f(r - 1, 10)] for r in roots])
# Zusatz: Identitaet eta(gamma) = -ln beta_B(gamma)
# analytisch: beta^2 = (g-1)/(g+1) => -ln beta = (1/2) ln((g+1)/(g-1)) = artanh(1/g)
mx = max(abs(eta(x) + log(betaB(x))) for x in [mpf("1.01") + mpf(i) / 7 for i in range(60)])
say("Z: max |eta(g) + ln beta_B(g)| ueber 60 Werte g in (1.01, 9.6)", nstr(mx, 5))
b = findroot(lambda x: -log(x) - x, mpf("0.5"))
say("Z: Loesung von -ln b = b, W(1)", [f(b, 20), f(lambertw(1).real, 20)])
for km in (200, 400, 800):
    a, b2 = sc[0]
    r = root(a, b2, km)
    say("Z: Abschneidung k<=%d: c*, beta_B(c*)" % km, [f(r, 12), f(betaB(gam(r, km)), 12)])
