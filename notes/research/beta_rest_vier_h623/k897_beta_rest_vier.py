"""H623 (k897): beta_sym - 1/2 gegen 4 x Rest. Vorab-Notiz Vorab_H623_Beta_Rest_Vier.md."""
from fractions import Fraction
import mpmath as mp
import numpy as np

mp.mp.dps = 30
beta_sym = mp.mpf("0.549405640974529")
phi, s_phi = mp.mpf("0.0395773407"), mp.mpf("7.8e-7")
phi1 = 3 * mp.acos(1 - 1 / mp.sqrt(2)) - mp.pi
rest = 3 * phi - (mp.pi / 4 - phi1)
s_rest = 3 * s_phi
R0 = phi1 - mp.mpf(2) / 3
A_lo, A_hi = mp.mpf("0.549070"), mp.mpf("0.549780")
s_beta = (A_hi - A_lo) / 4
print(f"phi1 = {mp.nstr(phi1, 15)}; Rest = {mp.nstr(rest, 12)} +- {mp.nstr(s_rest, 2)}; R0 = phi1 - 2/3 = {mp.nstr(R0, 15)}")
R = (beta_sym - mp.mpf(1) / 2) / rest
print(f"R = (beta_sym - 1/2)/Rest = {mp.nstr(R, 10)} +- {mp.nstr(R * s_rest / rest, 2)} (nur aus phi)")
eps = abs(R / 4 - 1)
print(f"eps = |R/4 - 1| = {mp.nstr(eps, 6)}")

# a1
d = (beta_sym - mp.mpf(1) / 2) - 4 * rest
sig = 4 * s_rest
print(f"\na1: (beta_sym-1/2) - 4 Rest = {mp.nstr(d, 6)}; Unsicherheit 4 sigma(Rest) = {mp.nstr(sig, 3)}; Abstand = {mp.nstr(abs(d)/sig, 4)} sigma")
a1 = abs(d) <= 2 * sig
print("a1 erfuellt" if a1 else "a1 NICHT erfuellt")
# a2
b4 = mp.mpf(1) / 2 + 4 * rest
a2 = A_lo <= b4 <= A_hi
print(f"a2: beta_4 = 1/2 + 4 Rest = {mp.nstr(b4, 12)} +- {mp.nstr(sig, 2)}; Fenster A [{A_lo}, {A_hi}] -> {'im Fenster' if a2 else 'ausserhalb'}")
# a3
b40 = mp.mpf(1) / 2 + 4 * R0
for name, v in [("beta_sym", beta_sym), ("1/2 ln 3", mp.log(3) / 2), ("beta_S", mp.mpf("0.549417509080936"))]:
    print(f"a3: beta_4(R0) = {mp.nstr(b40, 12)}; - {name} = {mp.nstr(b40 - v, 4)} = {mp.nstr((b40 - v)/s_beta, 3)} sigma_beta")
print(f"   sigma_beta (aus Fenster A, halbe Breite = 2 sigma) = {mp.nstr(s_beta, 3)}")

# b: Nullmodell
def simple_set(qmax):
    S = set()
    for q in range(1, qmax + 1):
        for p in range(q, 12 * q + 1):
            S.add(Fraction(p, q))
    return sorted(S)

def measure(S, e):
    iv = sorted((max(1.0, float(s) * (1 - e)), min(12.0, float(s) * (1 + e))) for s in S)
    tot, cur = 0.0, None
    for lo, hi in iv:
        if hi <= lo:
            continue
        if cur and lo <= cur[1]:
            cur = (cur[0], max(cur[1], hi))
        else:
            if cur:
                tot += np.log(cur[1] / cur[0])
            cur = (lo, hi)
    tot += np.log(cur[1] / cur[0])
    return tot / np.log(12.0)

e = float(eps)
L = 5
rng = np.random.default_rng(623)
r = np.exp(rng.uniform(0, np.log(12), 1_000_000))
print(f"\nb: eps = {e:.6g}, L = {L} Paare")
res = {}
for name, qmax in [("N1 (q<=4)", 4), ("N2 (ganz)", 1)]:
    S = simple_set(qmax)
    p1 = measure(S, e)
    Sa = np.array([float(s) for s in S])
    mc = np.mean(np.min(np.abs(r[:, None] / Sa[None, :] - 1), axis=1) <= e) if len(Sa) < 200 else None
    if mc is None:
        hit = np.zeros(r.size, bool)
        for s in Sa:
            hit |= np.abs(r / s - 1) <= e
        mc = hit.mean()
    pg = 1 - (1 - p1) ** L
    res[name] = pg
    print(f"  {name}: |S| = {len(S)}, p1 exakt = {p1:.5f}, p1 MC = {mc:.5f}, p_global = {pg:.4f}")
b = res["N1 (q<=4)"] <= 0.01
print("b erfuellt (p_global(N1) <= 0,01)" if b else "b NICHT erfuellt (p_global(N1) > 0,01)")
