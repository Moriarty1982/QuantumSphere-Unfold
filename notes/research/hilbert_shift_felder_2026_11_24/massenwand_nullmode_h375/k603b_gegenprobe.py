# H375 / k603b: unabhaengige Gegenprobe (Python: numpy, sympy, mpmath, scipy) zu k603_massenwand.wl.
import numpy as np, sympy as sp, mpmath as mp
from scipy.integrate import solve_ivp, quad

def say(l, v): print(l, "=", v)

def conj(x): return [x[0]] + [-t for t in x[1:]]
def cd(x, y):
    if len(x) == 1: return [x[0]*y[0]]
    h = len(x)//2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    t1 = [p-q for p, q in zip(cd(a, c), cd(conj(d), b))]
    t2 = [p+q for p, q in zip(cd(d, a), cd(b, conj(c)))]
    return t1 + t2
def e(i): return [1 if k == i else 0 for k in range(16)]
def Lm(i): return sp.Matrix(16, 16, lambda r, c: cd(e(i), e(c))[r])
def Rm(i): return sp.Matrix(16, 16, lambda r, c: cd(e(c), e(i))[r])
L = {i: Lm(i) for i in range(8)}; R8 = Rm(8); L[8] = Lm(8)
id16 = sp.eye(16)
cc = sp.diag(*[1 if i in (0, 8) else 0 for i in range(16)]); aa = id16 - cc
J = -L[8]*R8; G = -sp.Rational(1, 2)*L[8] - R8
say("Kontrolle: J = +1 auf Kern, -1 auf Richtungen", [cc*J == cc, aa*J == -aa])
kI = [0, 8]; aI = [i for i in range(16) if i not in kI]
cands = [("1", id16), ("L(e8)", L[8]), ("R(e8)", R8), ("J", J), ("G", G)]
def fmt(ev):  # sorted eigenvalue set
    return sorted(set(ev), key=lambda z: (sp.re(z), sp.im(z)))
for n, M in cands:
    gm = L[8]*M
    ek = fmt(list(gm.extract(kI, kI).eigenvals().keys()))
    ea = fmt(list(gm.extract(aI, aI).eigenvals().keys()))
    say("A: M = %s: Eigenwerte von Gamma8 M auf Kern / auf Richtungen" % n, [ek, ea])
    say("A: M = %s: Gamma8 M vertauscht mit C?" % n, gm*cc == cc*gm)
say("A: Gamma8 G = 1/2 + J", L[8]*G == id16/2 + J)

# B: exakte Eigenraeume (Dimension), Kernanteil = dim(Eigenraum ∩ Kern)
def eigspaces(gm):
    out = []
    for lam, mult, vecs in gm.eigenvects():
        out.append((sp.simplify(lam), vecs))
    return out
for n, M in cands:
    gm = L[8]*M
    es = eigspaces(gm)
    res = []
    for sg in (1, -1):   # +1 Kink m = mu tanh, -1 Antikink; psi = cosh^(sg mu lam) v
        tot = 0; ker = 0
        for lam, vecs in es:
            if lam.is_real and sg*lam < 0:
                V = sp.Matrix.hstack(*vecs)
                tot += V.rank()
                ker += V.shape[1] - (aa*V).rank() if False else (V.rank() - (aa*V).rank())
        res.append([tot, ker])
    say("A/B: M = %s: normierbare Nullmoden {Kink (mu>0), Antikink}: Anzahl, davon im Kern" % n, res)

# symbolische Substitution fuer G
x, mu = sp.symbols('x mu', positive=True)
ok = []
for lam, vecs in eigspaces(L[8]*G):
    for v in vecs:
        psi = sp.cosh(x)**(mu*lam) * v
        r = L[8]*psi.diff(x) + mu*sp.tanh(x)*G*psi
        ok.append(all(sp.simplify(t.rewrite(sp.exp)) == 0 for t in r))
say("B: psi = cosh(x)^(mu lam) v loest Gamma8 psi' + mu tanh(x) G psi = 0 (alle Eigenvektoren; Anzahl)", [all(ok), len(ok)])

# B numerisch: Schiessen psi' = m(x) L8 G psi (L8^-1 = -L8), mu = 1, von 0 nach +-X
L8n = np.array(L[8].tolist(), dtype=float); Gn = np.array(G.tolist(), dtype=float)
Bm = L8n @ (L8n @ Gn)  # Gamma8 G
Bm = L8n @ Gn
assert np.allclose(np.linalg.inv(L8n), -L8n)
w, V = np.linalg.eig(Bm); w = w.real; V = V.real
# Eigenvektoren ggf. neu orthonormal je Eigenraum (nicht noetig, Test je Vektor)
def shoot(v0, sgn, X=30.0, mu_=1.0, kink=+1):
    f = lambda t, y: kink*mu_*np.tanh(sgn*t)*(Bm @ y)*sgn  # d/dt mit x = sgn*t
    s = solve_ivp(f, [0, X], v0, rtol=1e-11, atol=1e-14)
    return np.linalg.norm(s.y[:, -1])
cnt = {}
for kink, nm in ((+1, "Kink"), (-1, "Antikink")):
    dec = 0; dec_ker = 0
    for i in range(16):
        v0 = V[:, i]/np.linalg.norm(V[:, i])
        nR = shoot(v0, +1, kink=kink); nL = shoot(v0, -1, kink=kink)
        if nR < 1e-3 and nL < 1e-3: dec += 1
    # Dimension des beidseitig abfallenden Unterraums: Eigenraumzaehlung ueber Eigenwerte
    cnt[nm] = dec
say("B numerisch (Schiessen, mu=1, M=G): beidseitig abfallende Eigenvektoren der Basis {Kink, Antikink}", [cnt["Kink"], cnt["Antikink"]])
# Kernanteil: Projektion C-Raum; Erwartung aus Eigenwerten
tol = 1e-9
nk = int(np.sum(w < -tol)); na = int(np.sum(w > tol))
kern_in = [int(np.sum(np.abs(w[i]-1.5) < 1e-9)) for i in range(0)]
say("B numerisch: Eigenwerte von Gamma8 G (sortiert, gerundet)", [round(float(t), 9) for t in sorted(w)])
say("B numerisch: Zahl lam<0 (Kink-normierbar), lam>0 (Antikink)", [nk, na])
# Kernmoden numerisch: Kernvektoren e0,e8 sind Eigenvektoren mit lam=3/2?
ek = [np.linalg.norm(Bm[:, k]*1.0 - 1.5*np.eye(16)[:, k]) for k in (0, 8)]
say("B numerisch: Gamma8 G e_k = 3/2 e_k fuer k in Kern (Residuen)", [float(t) for t in ek])
# Finite-Differenzen: Operator D psi = psi' - m Bm psi auf Gitter, kleinste Singulaerwerte (Zentraldifferenz, Dirichlet an Raendern)
Nx, X = 241, 12.0
xs = np.linspace(-X, X, Nx); hh = xs[1]-xs[0]
def fd_nullcount(kink):
    # Gestaffelte Differenzen (Mittelpunktsregel), Knoten j=0..Nx-1 ohne Randbedingung, Gleichungen auf Mittelpunkten:
    # (psi_{j+1}-psi_j)/h - kink*tanh(x_{j+1/2}) Bm (psi_j+psi_{j+1})/2 = 0. Nullraum (Dim 16 = alle Loesungen); danach
    # Randamplitude relativ zur Gesamtnorm: normierbare Moden = die mit verschwindender Randamplitude.
    n = Nx-1; I16 = np.eye(16)
    D = np.zeros((16*n, 16*Nx))
    for j in range(n):
        m_ = kink*np.tanh(0.5*(xs[j]+xs[j+1]))
        D[16*j:16*j+16, 16*j:16*j+16] = -I16/hh - 0.5*m_*Bm
        D[16*j:16*j+16, 16*(j+1):16*(j+1)+16] = I16/hh - 0.5*m_*Bm
    U, S, Vt = np.linalg.svd(D)
    Q = Vt[-16:].T                      # Nullraum (16 Spalten), orthonormal
    ns = int(np.sum(S < 1e-6)) if S.size == 16*Nx else None
    Bd = np.vstack([Q[:16], Q[-16:]])   # Randwerte
    sb = np.linalg.svd(Bd, compute_uv=False)
    return int(np.sum(sb < 0.1)), sb, S[-1]
nK, sbK, sminK = fd_nullcount(+1); nA, sbA, sminA = fd_nullcount(-1)
say("B numerisch (Finite Differenzen, gestaffelt, N=241, X=12): Randamplituden-Singulaerwerte Kink (aufsteigend)", [round(float(t), 4) for t in sorted(sbK)])
say("B numerisch (Finite Differenzen): normierbare Moden (Randamplitude < 0.1) {Kink, Antikink}", [nK, nA])

# Profil Erf
mp.mp.dps = 30
intErf = lambda t: t*mp.erf(t) + (mp.e**(-t*t)-1)/mp.sqrt(mp.pi)
chk = mp.quad(lambda t: mp.diff(intErf, t) - mp.erf(t), [0.3, 1.7])
nrm = lambda lam: mp.quad(lambda t: mp.e**(2*lam*intErf(t)), [-mp.inf, -5, 0, 5, mp.inf])
big = [float(mp.e**(2*1.5*intErf(t))) for t in (5, 10, 20)]
say("B: Profil mu Erf(x), mu = 1: Normquadrat fuer lam = 3/2 (Kern, Integrand bei x=5,10,20 -> divergent), -1/2 (Richtungen)",
    [("divergent", big), mp.nstr(nrm(-mp.mpf(1)/2), 16)])
say("B: Kontrolle d/dx intErf = Erf", mp.nstr(chk, 5))

# C
say("C: Abklingraten fuer G: Kern 3/2, Richtungen 1/2; Verhaeltnis, eta = (1/2) ln(Verhaeltnis)", [sp.Rational(3, 2)/sp.Rational(1, 2), sp.log(3)/2, sp.N(sp.log(3)/2, 12)])
say("C: C Gamma_a C = 0 fuer alle a = 1..7", all(cc*L[a]*cc == sp.zeros(16) for a in range(1, 8)))
say("C: Quer-Gamma_a vertauscht mit Gamma8 G (also mit 1/2 + J)? (a = 1..7)", [L[a]*(L[8]*G) == (L[8]*G)*L[a] for a in range(1, 8)])
say("C: Quer-Gamma_a antivertauscht mit J? (a = 1..7)", [L[a]*J == -J*L[a] for a in range(1, 8)])
