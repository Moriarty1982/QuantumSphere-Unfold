# H372 / k600b: unabhaengige Python-Gegenprobe (sympy/numpy) zu k600_wand.wl
import itertools, math
import numpy as np, sympy as sp

def say(l, v): print(l, "=", v)
say("PY", "sympy " + sp.__version__ + ", numpy " + np.__version__)

# A
x1, x2, x3, x4 = X = sp.symbols('x1:5', real=True)
lam = sp.symbols('lam')
r = sp.sqrt(sum(v**2 for v in X))
lap4 = lambda f: sum(sp.diff(f, v, 2) for v in X)
ytest = [(0, sp.Integer(1)), (1, x1), (2, x1*x2), (2, x1**2 - x2**2), (3, x1*x2*x3), (3, x1**3 - 3*x1*x2**2)]
res = []
for k, y in ytest:
    assert sp.Poly(y, *X).total_degree() == k and sp.simplify(lap4(y)) == 0
    g = r**lam * y / r**k
    lhs = sp.simplify(r**3 * lap4(g/r) / g)
    res.append((k, sp.simplify(lhs - (lam**2 - 1 - k*(k+2)))))
say("A: r^3 Lap4(r^-1 g)/g - (lam^2 - 1 - k(k+2)) fuer g = e^{lam tau} Y_k (k, Rest)", res)
al = sp.symbols('al')
say("A: Exponenten alpha von r^alpha (Lap4 + 1/r^2) (Indexgleichung alpha(alpha+2)+1=0)",
    sp.roots(sp.Poly(al*(al+2)+1, al)))
chk = sp.simplify((lap4(r**al) + r**al/r**2) / r**(al-2))
say("A: (Lap4 + 1/r^2) r^alpha / r^(alpha-2) (Rechnung unabhaengig, x1=1,x2=2,x3=3,x4=5)", sp.factor(sp.simplify(chk.subs({x1:1,x2:2,x3:3,x4:5}))))
say("A: Hardy-Konstante (d-2)^2/4 bei d = 4", sp.Rational((4-2)**2, 4))
f = sp.log(r)/r
say("A: Jordan-Loesung r^-1 ln r loest (Lap4 + 1/r^2)", sp.simplify(lap4(f) + f/r**2))

# B
def rho(q2, p):
    q2 = float(q2)
    if q2 > 0: return math.tanh(math.sqrt(q2)*p)/math.sqrt(q2)
    if q2 == 0: return p
    return math.tan(math.sqrt(-q2)*p)/math.sqrt(-q2)
p0 = math.log(3)/2; korr = (-0.00864015, 0.00420394)
say("B: rho bei tau = 1/2 ln 3 fuer c = 0, 1, 9/4 (k = 0)", [rho(0, p0), rho(1, p0), rho(2.25, p0)])
say("B: Korridor-Grenzen rho(q2 = -0.00864015), rho(q2 = +0.00420394)", [rho(korr[0], p0), rho(korr[1], p0)])
say("B: c im Korridor? (c = 0, 1, 9/4)", [korr[0] <= c <= korr[1] for c in (0, 1, 2.25)])

# C
cc, kk = sp.symbols('cc kk')
sol = sp.solve([sp.Eq(kk*(kk+2)+cc, (kk+1)**2)], cc, dict=True)
say("C: c mit k(k+2) + c = (k+1)^2 fuer alle k", sol)
say("C: c mit Null bei k = 0", sp.solve(sp.Eq(0*2+cc, 0), cc))
say("C: c mit Null bei irgendeinem k = 0..4", [(k, -k*(k+2)) for k in range(5)])
say("C: Raten lam^2 der Kernmoden k = 0..4 fuer c = 0 und c = 1",
    [[k*(k+2) for k in range(5)], [k*(k+2)+1 for k in range(5)]])

# D
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def cd(x, y):
    if len(x) == 1: return x*y
    h = len(x)//2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([cd(a, c) - cd(conj(d), b), cd(d, a) + cd(b, conj(c))])
E = np.eye(16)
Lm = [np.array([cd(E[i], E[j]) for j in range(16)]).T for i in range(16)]
Ck = np.diag([1.0 if i in (0, 8) else 0.0 for i in range(16)])
def spin(k):
    s = k/2; ms = [s - m for m in range(k+1)]
    jz = np.diag(ms).astype(complex)
    jp = np.zeros((k+1, k+1), complex)
    for j in range(1, k+1): jp[j-1, j] = math.sqrt(s*(s+1) - ms[j]*(ms[j]+1))
    return [(jp + jp.conj().T)/2, (jp - jp.conj().T)/(2j), jz]
def Mgen(t, k):
    J = spin(k)
    H = sum(np.kron(1j*Lm[t[a]], 2*J[a]) for a in range(3))
    return np.kron(Lm[8], np.eye(k+1)) @ H
say("D: Cayley-Dickson Kontrolle: e_i^2 = -1 (i=1..15), L(e8)^2 = -1",
    all(np.allclose(Lm[i]@Lm[i], -np.eye(16)) for i in range(1, 16)))
say("D: L(e8)^2 = -1", np.allclose(Lm[8]@Lm[8], -np.eye(16)))
say("D: k = 0: M = 0 (kein nilpotenter Erzeuger)", np.abs(Mgen([1, 2, 3], 0)).max() == 0)
def uni(v): 
    out = []
    for z in sorted(v):
        z = round(z, 6) + 0.0
        if not out or abs(out[-1]-z) > 1e-6: out.append(z)
    return out
ok = True; allres = []
for t in itertools.combinations(range(1, 8), 3):
    for k in (0, 1, 2, 3):
        M = Mgen(list(t), k)
        if k == 0:
            good = np.abs(M).max() == 0
        else:
            ev = np.linalg.eigvals(M)
            evr = uni(ev.real) if np.abs(ev.imag).max() < 1e-8 else None
            ck = np.kron(Ck, np.eye(k+1)); cm2 = ck@M@M@ck
            cev = uni(np.linalg.eigvalsh((cm2+cm2.conj().T)/2))
            nonnil = np.abs(np.linalg.matrix_power(M, 16*(k+1))).max() > 1e-6 and np.abs(M).max() > 0
            good = (evr == uni([-(k+2), -k, k, k+2]) and cev == uni([0, k*(k+2)]) and nonnil)
            if list(t) in ([1,2,3],[1,2,4]):
                say("D: Tripel %s, k = %d: Eigenwerte von M (Raten), Eigenwerte von C M^2 C" % (list(t), k, ), [[float(a) for a in evr], [float(a) for a in cev]])
                say("D: Nilpotenz: M nilpotent ungleich null, Tripel %s k = %d?" % (list(t), k), not nonnil)
        allres.append((t, k, good)); ok &= bool(good)
say("D: alle 35 Tripel x k = 0..3 stimmen mit {+-k, +-(k+2)}, {0, k(k+2)}, nicht nilpotent ueberein", ok)
say("D: Anzahl Tripel, Anzahl Faelle gut", (len(set(a for a, _, _ in allres)), int(sum(g for _, _, g in allres)), len(allres)))
