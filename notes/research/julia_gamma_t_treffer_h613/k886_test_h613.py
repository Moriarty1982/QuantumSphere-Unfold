"""H613 (k886): Ist der gamma_T-Treffer |mu|^(1/3) ~ 1/4 der Julia-Abbildung echt? T1 Genauigkeit, T2 Wurzel gamma*, T3 Nullmodell.
Aufruf: python3 k886_test_h613.py > k886_out.txt"""
import numpy as np, mpmath as mp
mp.mp.dps = 40
def p(*a): print(" ".join(str(x) for x in a))

def cycle_mu(g, start=None):
    c = mp.mpc(-1, g); F = lambda z: 1/mp.conj(z*z + c)
    z = mp.mpc(0.1, 0.1) if start is None else start
    for _ in range(400): z = F(z)
    def eq(x, y):
        z0 = mp.mpc(x, y); z1 = F(F(F(z0))) - z0; return [mp.re(z1), mp.im(z1)]
    x, y = mp.findroot(eq, (mp.re(z), mp.im(z)))
    z0 = mp.mpc(x, y); orb = [z0, F(z0), F(F(z0))]
    mu = mp.mpf(1)
    for zi in orb: mu *= 2*abs(zi)/abs(zi*zi + c)**2
    return mu, orb, abs(F(orb[2]) - z0)

gT = mp.log(2)/(mp.pi*mp.sqrt(3))
p("gamma_T = ln2/(pi*sqrt3) =", mp.nstr(gT, 30))
muT, orb, res = cycle_mu(gT)
p("T1 |mu(gamma_T)| =", mp.nstr(muT, 30), " Residuum", mp.nstr(res, 3))
p("T1 |mu|^(1/3) =", mp.nstr(muT**(mp.mpf(1)/3), 30), " Abstand zu 1/4:", mp.nstr(muT**(mp.mpf(1)/3) - mp.mpf(1)/4, 10))
p("T1 |mu| - 1/64 =", mp.nstr(muT - mp.mpf(1)/64, 10), " relativ", mp.nstr((muT - mp.mpf(1)/64)*64, 10))

f = lambda g: cycle_mu(g)[0] - mp.mpf(1)/64
gs = mp.findroot(f, gT)
p("T2 gamma* (|mu| = 1/64) =", mp.nstr(gs, 30), " Probe |mu|-1/64 =", mp.nstr(f(gs), 3))
p("T2 gamma* - gamma_T =", mp.nstr(gs - gT, 12), " relativ", mp.nstr((gs - gT)/gT, 10))
dmu = mp.diff(lambda g: cycle_mu(g)[0], gT)
p("T2 d|mu|/dgamma bei gamma_T =", mp.nstr(dmu, 12))
for nm, v in [("gamma_T", gT), ("gamma_M", mp.mpf("0.237533")), ("gamma_P", mp.mpf("0.274067"))]:
    p(f"T2 Abstand gamma* - {nm} = {mp.nstr(gs - v, 10)}")
b1 = abs(gs - gT) < mp.mpf("1e-12")
p("b1 (Identitaet) erfuellt:", b1)

# T3 Nullmodell
Z = [0.25, 0.5, 1.0]
def best(m):
    r = [m, m**(1/3), -np.log(m)/3, -np.log(m)]
    return min(abs(x - t) for x in r for t in Z)
dT = best(float(muT)); p("T3 kleinster Abstand bei gamma_T (12 Ablesungen):", f"{dT:.6e}")
mp.mp.dps = 20
rng = np.random.default_rng(613); N = 5000; hit = 0; fail = 0
for g in rng.uniform(0.05, 0.40, N):
    try:
        m, _, r = cycle_mu(mp.mpf(g))
        if r > 1e-8 or not (0 < m < 1): fail += 1; continue
        if best(float(m)) <= dT: hit += 1
    except Exception:
        fail += 1
p1 = hit/N; pg = 1 - (1 - p1)**3
p(f"T3 N={N}, Treffer {hit}, nicht konvergiert {fail}; p1 = {p1:.4f}; p_global (3 Bestandswerte) = {pg:.4f}")
p("b2 (p_global <= 0.01) erfuellt:", pg <= 0.01)
