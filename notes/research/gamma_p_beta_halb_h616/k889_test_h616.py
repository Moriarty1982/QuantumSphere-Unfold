"""H616 (k889): Ist gamma_P ~ beta_sym/2 mehr als Zufall (Vorab 52b7438e)."""
import itertools, numpy as np, mpmath as mp
mp.mp.dps = 40
a = lambda n: mp.sqrt(mp.mpf(n) / 2 * (mp.mpf(n) / 2 + 1))
r = [mp.power(2, -a(n) / a(1)) for n in range(1, 400)]
def D(g): return mp.findroot(lambda x: mp.fsum(g(n) * r[n - 1] ** x for n in range(1, 400)) - 1, 2)
DM = D(lambda n: 2); DP = D(lambda n: n + 1)
gT = mp.log(2) / (mp.pi * mp.sqrt(3)); gM = DM * gT; gP = DP * gT
bsym = mp.sqrt((DM - 1) / (DM + 1)); hl3 = mp.log(3) / 2
print(f"gamma_T = {mp.nstr(gT, 30)}\ngamma_M = {mp.nstr(gM, 30)}\ngamma_P = {mp.nstr(gP, 30)}")
print(f"D_M = gamma_L = {mp.nstr(DM, 30)}\nD_P = {mp.nstr(DP, 30)}\nbeta_sym = {mp.nstr(bsym, 30)}")
r0 = abs(2 * gP / bsym - 1); r1 = abs(2 * gM / (mp.sqrt(3) * gP) - 1)
print(f"a: r0 = |2 gP/beta - 1| = {mp.nstr(r0, 12)};  r1 = |2 gM/(sqrt3 gP) - 1| = {mp.nstr(r1, 12)}")
res = []
def chk(s, ok): res.append(ok); print(("PASS " if ok else "FAIL ") + s)
chk("a: keine Identitaet (r0, r1 > 1e-9)", r0 > 1e-9 and r1 > 1e-9)
r0 = float(r0) * (1 + 1e-9); r1 = float(r1)  # Rand: der Treffer selbst zaehlt mit
s2, s3 = np.sqrt(2), np.sqrt(3)
F = np.array([1, 2, 3, 4, .5, 1/3, .25, 2/3, 1.5, .75, 4/3, s2, s3, 1/s2, 1/s3, s3/2, 2/s3])
names = ["gT", "gM", "gP", "beta", "gL", "hl3", "DP"]
K = np.array([float(x) for x in (gT, gM, gP, bsym, DM, hl3, DP)])
def dists(K):
    x = K[:, None, None]; y = K[None, :, None]
    d = np.abs(x / (F[None, None, :] * y) - 1)
    m = ~np.eye(len(K), dtype=bool)
    d = d[m].ravel()  # alle geordneten Paare x != y, alle Faktoren
    return d[d > 1e-12]  # Abweichung von der Vorab-Notiz: exakte Definitions-Identitaeten (gM = D_M gT, gP = D_P gT) ausgenommen
def N(K, rr): return int(np.sum(dists(K) <= rr))
Nr = N(K, r0); print(f"b1: N_real(r0) = {Nr} (geordnete Paare x Faktoren mit Abstand <= r0)")
lst = []
for i in range(7):
    for j in range(7):
        if i != j:
            for f in F:
                v = abs(K[i] / (f * K[j]) - 1)
                if 1e-12 < v <= r0: lst.append((v, names[i], f, names[j]))
for v, x, f, y in sorted(lst): print(f"   {x}/({f:.4f}*{y}) Abstand {v:.3e}")
ex = [(names[i], f, names[j]) for i in range(7) for j in range(7) if i != j for f in F if abs(K[i]/(f*K[j]) - 1) <= 1e-12]
print(f"   ausgenommen (exakt per Definition): {ex}")
rng = np.random.default_rng(616)
null = [N(np.exp(rng.uniform(np.log(.1), np.log(3), 7)), r0) for _ in range(2000)]
p0 = np.mean(np.array(null) >= Nr); print(f"b1: Nullmodell Mittel N = {np.mean(null):.3f}, p0 = {p0:.4f}")
chk("b1: p0 <= 0,01", p0 <= 0.01)
# b2 gezielt: (gP oder DP) gegen (beta, gM, gL)
def hit(gp):
    dp = gp / float(gT); best = 1
    for u in (gp, dp):
        for v in (float(bsym), float(gM), float(DM)):
            best = min(best, np.min(np.abs(u / (F * v) - 1)))
    return best
b_real = hit(float(gP)); print(f"b2: kleinster Abstand real {b_real:.3e}")
rnd = np.exp(rng.uniform(np.log(.1), np.log(1), 2000))
p2 = np.mean([hit(x) <= r0 for x in rnd]); print(f"b2: p2 = {p2:.4f}")
chk("b2: p2 <= 0,01", p2 <= 0.01)
print(f"Summe: {sum(res)} PASS, {len(res)-sum(res)} FAIL")
