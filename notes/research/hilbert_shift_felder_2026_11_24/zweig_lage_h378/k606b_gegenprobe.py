# k606b (H378): unabhaengige Python-Gegenprobe. Aufruf: python3 k606b_gegenprobe.py > k606b_out.txt
import itertools
from collections import Counter
import numpy as np

def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
def basis(i): v = np.zeros(16); v[i] = 1.0; return v
TT = np.array([[mul_rek(basis(i), basis(j)) for j in range(16)] for i in range(16)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
rng = np.random.default_rng(606)
for _ in range(10):
    x, y = rng.normal(size=16), rng.normal(size=16); assert np.allclose(mul(x, y), mul_rek(x, y))
E8 = basis(8); e = [basis(i) for i in range(16)]
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
Lm = np.array([mul(E8, basis(i)) for i in range(16)]).T
Rm = np.array([mul(basis(i), E8) for i in range(16)]).T
Gm = -0.5 * Lm - Rm
I2 = 2 * Gm
def com(a, b): return mul(a, b) - mul(b, a)
def idx(v): k = int(np.argmax(np.abs(v))); return k, int(np.sign(v[k]))

# so(3)-Strukturkonstanten wie k512
n = 3
edges = [(a, b) for a in range(n) for b in range(a + 1, n)]
J = []
for a, b in edges:
    M = np.zeros((n, n), complex); M[a, b] = 1j; M[b, a] = -1j; J.append(M)
CF = {}
for x in range(3):
    for y in range(3):
        if x == y: continue
        Cm = J[x] @ J[y] - J[y] @ J[x]
        coef = [np.real(np.trace((1j * J[g]).conj().T @ Cm)) / 2.0 for g in range(3)]
        assert np.allclose(sum(c * 1j * J[g] for g, c in enumerate(coef)), Cm)
        CF[(x, y)] = coef

def sl_rest(U):
    """sigma*lambda = (L.R)/(R.R) (R ohne sigma), Rest^2 = 1 - (L.R)^2/(|L|^2|R|^2)"""
    Y = [0.5 * com(U[a], U[b]) for (a, b) in edges]
    Ls, Rs = [], []
    for (x, y), coef in CF.items():
        Ls.append(com(Y[x], Y[y])); Rs.append(sum(c * (I2 @ Y[g]) for g, c in enumerate(coef)))
    Ls, Rs = np.array(Ls).ravel(), np.array(Rs).ravel()
    lr = Ls @ Rs
    return float(lr / (Rs @ Rs)), float(1 - lr**2 / ((Ls @ Ls) * (Rs @ Rs)))

def fields(delta, trip, pi=(0, 1, 2)): return [u(2 * np.pi * pi[k] / 3 - delta, trip[k]) for k in range(3)]

LINES = sorted({tuple(sorted((a, b, idx(mul(e[a], e[b]))[0]))) for a in range(1, 8) for b in range(1, 8) if a != b})
NONCOL = [t for t in itertools.combinations(range(1, 8), 3) if t not in LINES]
def cases(trips):
    for t in trips:
        for perm in itertools.permutations(t):
            for sg in itertools.product((1, -1), repeat=3):
                yield tuple(s * e[i] for s, i in zip(sg, perm))
CN = list(cases(NONCOL)); CG = list(cases(LINES))
print(f"Lagen: {len(LINES)} Geraden; N: {len(NONCOL)} Tripel -> {len(CN)} Konfigurationen; G: {len(LINES)} Tripel -> {len(CG)} Konfigurationen")
PHI = 0.0395773407

def sg(x): return 1 if x > 0 else -1

print("\n=== A: Tally von sigma*lambda und Rest^2 je Lage, alle Konfigurationen ===")
branches = {"pi/12 - phi": np.pi/12 - PHI, "pi/6 - phi": np.pi/6 - PHI, "pi/6 + phi": np.pi/6 + PHI}
# Reihenfolge wie Auftrag: pi/12-phi, pi/6-phi, pi/6+phi
for name, d in branches.items():
    exp = 2 * np.sin(6 * d)
    print(f"\ndelta = {name} = {d:.10f}; 2 sin 6 delta = {exp:+.10f}; cos^2 6 delta = {np.cos(6*d)**2:.10f}")
    for lab, CS, l in (("N", CN, +1), ("G", CG, -1)):
        cs, cr = Counter(), Counter(); dev = 0.0; devr = 0.0
        for trip in CS:
            s, r = sl_rest(fields(d, trip))
            cs[round(s, 7)] += 1; cr[round(r, 7)] += 1
            dev = max(dev, abs(s - l * exp)); devr = max(devr, abs(r - np.cos(6*d)**2))
        print(f"  Lage {lab} ({len(CS)} Konf.): sigma*lambda-Tally {dict(cs)}; Rest^2-Tally {dict(cr)}")
        print(f"     max|sigma*lambda - ({l:+d})*2 sin 6d| = {dev:.2e}; max|Rest^2 - cos^2 6d| = {devr:.2e}")

print("\n=== B: Regel sigma_Re = sigma_Im (lambda>0), direkt aus der Maschine ===")
import random
random.seed(606)
subN = [CN[0], CN[500], CN[1343]] + random.sample(CN, 5)
subG = [CG[0], CG[100], CG[335]] + random.sample(CG, 5)
phis = list(np.linspace(0.01, 0.06, 6)) + list(np.linspace(-0.06, -0.01, 6))
for lab, sub in (("N", subN), ("G", subG)):
    for rng_name, ps in (("phi in [0.01,0.06]", [p for p in phis if p > 0]), ("phi in [-0.06,-0.01]", [p for p in phis if p < 0])):
        res = {"pi/6 - phi": Counter(), "pi/6 + phi": Counter()}
        for trip in sub:
            for p in ps:
                sIm = sg(sl_rest(fields(np.pi/12 - p, trip))[0])
                for bn, dRe in (("pi/6 - phi", np.pi/6 - p), ("pi/6 + phi", np.pi/6 + p)):
                    sRe = sg(sl_rest(fields(dRe, trip))[0])
                    res[bn][(sRe == sIm)] += 1
        print(f"  Lage {lab}, {rng_name}: {len(sub)} Konf. x {len(ps)} phi-Werte; Regel erfuellt (True/False Zaehlung): " +
              "; ".join(f"{k}: {dict(v)}" for k, v in res.items()))

print("\n=== C: Gitter delta = (j+1/2) pi/720, j=0..1439 ===")
def b2f(d):
    l = np.array([1 + np.sqrt(2) * np.cos(d + 2 * np.pi * k / 3) for k in range(3)])
    l = l[np.argsort(abs(l))]; c = l[0] - 1
    return ((l[1] - l[2])**2 - c**2) / 8
J_ = np.arange(1440); ds = (J_ + 0.5) * np.pi / 720
b2 = np.array([b2f(d) for d in ds]); s6 = np.sin(6 * ds)
A = (s6 > 0) == (b2 >= 0)
print(f"  Anteil (sin6d>0)==(b2>=0): {A.sum()}/1440 = {A.mean():.6f}")
print(f"  Anteil b2>=0: {(b2>=0).sum()}/1440 = {(b2>=0).mean():.6f}; Anteil sin6d>0: {(s6>0).sum()}/1440 = {(s6>0).mean():.6f}")
# gerade in delta: b2(2pi - d) == b2(d); Gitter ist symmetrisch j -> 1439-j
rev = b2[::-1]
print(f"  b2 gerade in delta (b2(2pi-d)=b2(d) auf Gitter): max Abweichung {np.abs(b2 - rev).max():.2e}; sin6d ungerade: max|s(d)+s(2pi-d)| = {np.abs(s6 + s6[::-1]).max():.2e}")
m = ds <= np.pi / 3
print(f"  Uebereinstimmung auf [0,60 Grad]: {A[m].sum()}/{m.sum()} = {A[m].mean():.6f}")
for lab, mask in (("[60,120)", (ds > np.pi/3) & (ds <= 2*np.pi/3)), ("[0,180]", ds <= np.pi), ("(180,360)", ds > np.pi)):
    print(f"  Uebereinstimmung auf {lab} Grad: {A[mask].sum()}/{mask.sum()} = {A[mask].mean():.6f}")
# Randpunkte der Intervalle mit b2>=0 (zyklisch), Bisektion
pos = b2 >= 0
def bis(a, b):
    fa = b2f(a) >= 0
    for _ in range(80):
        mdl = (a + b) / 2
        if (b2f(mdl) >= 0) == fa: a = mdl
        else: b = mdl
    return (a + b) / 2
edgesC = []
for j in range(1440):
    k = (j + 1) % 1440
    if pos[j] != pos[k]:
        a = ds[j]; b = ds[k] if k > j else ds[k] + 2 * np.pi
        r = bis(a, b) % (2 * np.pi)
        edgesC.append((np.degrees(r), "b2>=0 beginnt" if pos[k] else "b2>=0 endet"))
print("  Randpunkte (Grad, Bisektion; Uebergang):")
for r, t in edgesC: print(f"    {r:.6f}  {t}")
print(f"  Zum Vergleich: b2 an delta=0: {b2f(0.0):.6f}; an 30 Grad: {b2f(np.pi/6):.6e}; an 60 Grad: {b2f(np.pi/3):.6e}; an 90 Grad: {b2f(np.pi/2):.6f}")

print("\n=== D: sigma*lambda bei delta = pi/6 - phi fuer alle 6 Bijektionen ===")
dD = np.pi/6 - PHI
tN, tG = CN[0], CG[0]
print(f"  Konfig N: {[idx(v) for v in tN]}; Konfig G: {[idx(v) for v in tG]}; 2 sin 6d = {2*np.sin(6*dD):+.10f}")
for pi in itertools.permutations(range(3)):
    sN, rN = sl_rest(fields(dD, tN, pi)); sGv, rG = sl_rest(fields(dD, tG, pi))
    print(f"  pi = {pi}: (N) sigma*lambda = {sN:+.8f}, Rest^2 = {rN:.8f};  (G) sigma*lambda = {sGv:+.8f}, Rest^2 = {rG:.8f}")
print("Ende k606b.")
