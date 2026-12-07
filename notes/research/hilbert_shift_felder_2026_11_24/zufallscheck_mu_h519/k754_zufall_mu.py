"""k754: Zufallscheck zu mu ~ 3/4 (SdS, T_b/T_c = gamma_L). Diagnostisch, nicht blind."""
import numpy as np
from fractions import Fraction
from mpmath import mp, mpf, sqrt, cos, acos, pi, findroot, log, atanh
mp.dps = 50
gM = findroot(lambda x: sum(2 * mp.e**(-x * sqrt(mpf(n) / 2 * (mpf(n) / 2 + 1))) for n in range(1, 4000)) - 1, mpf('1.49')) / (2 * pi)
gT = log(2) / (pi * sqrt(3)); gL = gM / gT
print("gamma_L =", mp.nstr(gL, 12))

# SdS, Lambda = 3: r^3 - r + 2M = 0, M = mu/(3 sqrt 3); geschlossen: r = (2/sqrt3) cos((acos(-mu) -/+ 2 pi k)/3)
def hor(mu):
    a = acos(-mu)
    rc = 2 / sqrt(3) * cos(a / 3); rb = 2 / sqrt(3) * cos((a - 2 * pi) / 3) if False else 2 / sqrt(3) * cos((a + 4 * pi) / 3)
    return rb, rc
def ratios(mu):
    M = mu / (3 * sqrt(3)); rb, rc = hor(mu)
    Tb = abs(2 * M / rb**2 - 2 * rb); Tc = abs(2 * M / rc**2 - 2 * rc)
    return (rc / rb)**2, Tb / Tc, rb / rc
muA = findroot(lambda m: ratios(m)[0] - gL, (mpf('0.9'), mpf('0.99')), solver='anderson')
muT = findroot(lambda m: ratios(m)[1] - gL, (mpf('0.7'), mpf('0.8')), solver='anderson')
d = abs(muT - mpf(3) / 4) / (mpf(3) / 4)
print("mu_A =", mp.nstr(muA, 12), " mu_T =", mp.nstr(muT, 12), " rel. Abstand zu 3/4: d =", mp.nstr(d, 6))

print("\n== Exakt: T_b/T_c bei mu = 3/4")
t34 = ratios(mpf(3) / 4)[1]
print("T_b/T_c(3/4) =", mp.nstr(t34, 15), "  gamma_L =", mp.nstr(gL, 15), "  rel. Differenz =", mp.nstr((t34 - gL) / gL, 6))
b = lambda g: sqrt((g - 1) / (g + 1))          # gamma_L = (1+b^2)/(1-b^2)
bR, b34, bL = b(gL), b(t34), log(3) / 2
print("beta: Register", mp.nstr(bR, 10), " mu=3/4:", mp.nstr(b34, 10), " (1/2)ln3:", mp.nstr(bL, 10))
mev = mpf('4.318') / (bR - bL)                 # MeV je beta (H491)
print("m_W-Verschiebung gegen Register: mu=3/4", mp.nstr((b34 - bR) * mev, 4), "MeV;  (1/2)ln3", mp.nstr((bL - bR) * mev, 4), "MeV")

print("\n== Nullmodell: gamma_L -> g gleichverteilt in [1.5, 2.5], 200000 Zuege, Seed 754")
def hor_np(mu):
    a = np.arccos(-mu); return 2 / np.sqrt(3) * np.cos((a + 4 * np.pi) / 3), 2 / np.sqrt(3) * np.cos(a / 3)
def rat_np(mu):
    M = mu / (3 * np.sqrt(3)); rb, rc = hor_np(mu)
    return (rc / rb)**2, np.abs(2 * M / rb**2 - 2 * rb) / np.abs(2 * M / rc**2 - 2 * rc), rb / rc
grid = np.linspace(1e-6, 1 - 1e-9, 2_000_001); A, T, R = rat_np(grid)      # A, T fallen monoton in mu
rng = np.random.default_rng(754); g = rng.uniform(1.5, 2.5, 200_000)
mA = np.interp(g, A[::-1], grid[::-1]); mT = np.interp(g, T[::-1], grid[::-1])
chk = (float(muA) - np.interp(float(gL), A[::-1], grid[::-1]), float(muT) - np.interp(float(gL), T[::-1], grid[::-1]))
print("Kontrolle Interpolation gegen Wurzeln:", chk)
AT, TA, RA, RT = rat_np(mA)[1], rat_np(mT)[0], rat_np(mA)[2], rat_np(mT)[2]
G2 = [mA, mT]; G8 = [mA, mT, mA**2, mT**2, RA, RT, AT, TA]
dd = float(d)
def targets(Q):
    return np.array(sorted({float(Fraction(p, q)) for q in range(1, Q + 1) for p in range(1, 10 * q + 1)}))
def hits(vals, Q):
    t = targets(Q); h = np.zeros(len(g), dtype=int)
    for v in vals:
        i = np.clip(np.searchsorted(t, v), 1, len(t) - 1)
        near = np.where(np.abs(v - t[i - 1]) < np.abs(v - t[i]), t[i - 1], t[i])
        h += (np.abs(v - near) / near <= dd)
    return h
res = {}
for name, vals in (("G2", G2), ("G8", G8)):
    for Q in (4, 6, 10):
        h = hits(vals, Q); res[(name, Q)] = (h.mean(), (h > 0).mean())
        print(f"{name}, q <= {Q:2d}: erwartete Treffer = {h.mean():.5f}   P(>=1) = {(h > 0).mean():.5f}")
print("Beobachtet am echten gamma_L:")
obs = {"mu_A": muA, "mu_T": muT, "mu_A^2": muA**2, "mu_T^2": muT**2, "rb/rc(A)": ratios(muA)[2], "rb/rc(T)": ratios(muT)[2], "T(mu_A)": ratios(muA)[1], "A(mu_T)": ratios(muT)[0]}
for k, v in obs.items():
    for Q in (4, 10):
        t = targets(Q); n = t[np.argmin(np.abs(t - float(v)))]
        print(f"  {k:9s} = {float(v):.7f}  naechster Bruch q<={Q:2d}: {Fraction(n).limit_denominator(Q)}  rel. Abstand {abs(float(v) - n) / n:.2e}")

print("\n== Look-elsewhere ueber H519 (178 gedruckte Zahlen), p je Groesse aus G2")
for Q in (4, 6, 10):
    p1 = res[("G2", Q)][0] / 2
    print(f"q <= {Q:2d}: p_single = {p1:.6f}   erwartet bei 178 = {178 * p1:.4f}   Sidak = {1 - (1 - p1)**178:.4f}")
