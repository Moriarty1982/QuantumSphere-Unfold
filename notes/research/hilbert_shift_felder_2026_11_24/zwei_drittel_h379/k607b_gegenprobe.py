# k607b: unabhaengige Python-Gegenprobe zu H379 (sympy/numpy)
import numpy as np, sympy as sp
rng = np.random.default_rng(379)
r, dl = sp.symbols('r delta', real=True)

print("=== A1: Ebene d=2, N=3..8 ===")
import mpmath as mp
mp.mp.dps = 40
for N in range(3, 9):
    lam_ = sp.Rational(2, N)
    if N <= 6:   # exakt symbolisch (Winkel rational-trigonometrisch einfach)
        w = [sp.Matrix([sp.cos(2*sp.pi*k/N), sp.sin(2*sp.pi*k/N)]) for k in range(N)]
        F = sp.zeros(2, 2)
        for v in w: F += v*v.T
        F = F.applyfunc(sp.simplify)
        u = sp.Matrix([sp.cos(dl), sp.sin(dl)])
        s = [1 + r*(v.T*u)[0] for v in w]
        S1 = sp.simplify(sum(s)); S2 = sp.simplify(sp.expand(sum(x**2 for x in s)))
        K = sp.simplify(S2/S1**2)
        mean = S1/N
        t2 = sp.simplify(sum((x-mean)**2 for x in s)/(N*mean**2))
        print(f"N={N} [symbolisch]: Rahmen={F.tolist()} (erwartet {sp.Rational(N,2)}*1), lambda=d/N={lam_}")
        print(f"   K(r,delta)={K}   tan^2theta={t2}   (delta-frei: {not K.has(dl) and not t2.has(dl)})")
        for rr in sp.solve(sp.Eq(t2, 1), r):
            if rr.is_positive:
                print(f"   tan theta=1: r={rr}, K={sp.simplify(K.subs(r, rr))}, K-lambda={sp.simplify(K.subs(r, rr)-lam_)}")
    else:        # N=7,8: sympy-Vereinfachung der Trigonometrie unhandlich -> 40-stellig numerisch
        print(f"N={N} [mpmath, 40 Stellen]: lambda=d/N={lam_}")
        W = [(mp.cos(2*mp.pi*k/N), mp.sin(2*mp.pi*k/N)) for k in range(N)]
        Fxx = sum(a*a for a, b in W); Fxy = sum(a*b for a, b in W); Fyy = sum(b*b for a, b in W)
        print(f"   Rahmen: xx-N/2={mp.nstr(Fxx-mp.mpf(N)/2,5)}, xy={mp.nstr(Fxy,5)}, yy-N/2={mp.nstr(Fyy-mp.mpf(N)/2,5)}")
    def Kt2(rv, dv):
        W = [(mp.cos(2*mp.pi*k/N), mp.sin(2*mp.pi*k/N)) for k in range(N)]
        s = [1 + rv*(a*mp.cos(dv) + b*mp.sin(dv)) for a, b in W]
        S1 = sum(s); S2 = sum(x*x for x in s); m = S1/N
        return S2/S1**2, sum((x-m)**2 for x in s)/(N*m*m)
    for dv in [mp.mpf('0.1'), mp.mpf('0.7'), mp.mpf('2.3')]:
        Kn, tn = Kt2(mp.mpf('0.9'), dv)
        print(f"   delta={mp.nstr(dv,3)}: K(r=0.9)={mp.nstr(Kn,15)}  (1+r^2/2)/N={mp.nstr((1+mp.mpf('0.81')/2)/N,15)}  tan2={mp.nstr(tn,15)}  r^2/2={mp.nstr(mp.mpf('0.81')/2,15)}")
    Kn, tn = Kt2(mp.sqrt(2), mp.mpf('1.234'))
    print(f"   r=sqrt2 (delta=1.234): tan2={mp.nstr(tn,20)}, K={mp.nstr(Kn,20)}, 2/N={mp.nstr(mp.mpf(2)/N,20)}, K-lambda={mp.nstr(Kn-mp.mpf(2)/N,5)}")

print("\n=== A2: reguläres Simplex N=d+1 in R^d ===")
def simplex(d):
    N = d+1
    E = np.eye(N) - 1.0/N               # Ecken minus Schwerpunkt in R^N
    U, S, Vt = np.linalg.svd(E)
    B = Vt[:d].T                        # Orthonormalbasis der Hyperebene (N x d)
    W = E @ B                           # N x d
    return W/np.linalg.norm(W, axis=1, keepdims=True)
for d in range(2, 6):
    N = d+1
    W = simplex(d)
    F = W.T @ W
    print(f"d={d}, N={N}: |F-(N/d)1|max={np.abs(F-(N/d)*np.eye(d)).max():.2e}, sum w={np.abs(W.sum(0)).max():.2e}, lambda=d/N={d/N:.12f}")
    for t in range(3):
        u = rng.normal(size=d); u /= np.linalg.norm(u)
        def Kt(rv):
            s = 1 + rv*(W@u); return (s**2).sum()/s.sum()**2, ((s-s.mean())**2).sum()/(N*s.mean()**2)
        r45 = np.sqrt(d)   # aus tan^2 = r^2/d
        K1, t1 = Kt(r45)
        K2, t2 = Kt(0.37)
        print(f"   u#{t}: r=0.37: K={K2:.12f}, tan2={t2:.12f} (r^2/d={0.37**2/d:.12f}, (1+r^2/d)/N={(1+0.37**2/d)/N:.12f}); r45={r45:.6f}: tan2={t1:.12f}, K={K1:.12f}, K-lam={K1-d/N:.3e}")
    rs_ = sp.symbols('rs', positive=True)
    print(f"   symbolisch: K=(1+r^2/d)/N -> bei r^2=d: K={sp.Rational(2,N)}, lambda={sp.Rational(d,N)}, K-lambda={sp.Rational(2,N)-sp.Rational(d,N)}")

print("\n=== B1: reelle Fourierbasis (N=3) ===")
f = [np.array([1, np.sqrt(2)*np.cos(2*np.pi*k/3), np.sqrt(2)*np.sin(2*np.pi*k/3)])/np.sqrt(3) for k in range(3)]
G = np.array([[a@b for b in f] for a in f])
print("Gram(f_k) =\n", np.round(G, 14), " max|G-1|=", np.abs(G-np.eye(3)).max())
e0 = np.ones(3)/np.sqrt(3)
# f_k sind in Fourier-Koordinaten (Singulett, Dublett_cos, Dublett_sin) angegeben: Singulett = 1. Komponente
for k in range(3):
    print(f"f_{k} (Fourier-Koordinaten): Singulettanteil = {f[k][0]**2:.12f}, Dublettanteil = {f[k][1]**2+f[k][2]**2:.12f}")
print("(Zur Orientierung: Projektion der f_k-Koordinatenvektoren auf (1,1,1)/sqrt3 ist NICHT die Singulettrichtung und wird nicht verwendet.)")
for x in [0.0, 0.3, 0.9, 1.7, 2.9]:
    s = np.array([1 + np.sqrt(2)*np.cos(x + 2*np.pi*k/3) for k in range(3)])
    nrm2 = s@s
    kern = (s@e0)**2
    print(f"x={x}: |s|^2={nrm2:.10f}, Kernanteil={kern/nrm2:.10f}, Dublettanteil={(nrm2-kern)/nrm2:.10f}, K=Σs²/(Σs)²={nrm2/s.sum()**2:.10f}, tan2theta={(nrm2-kern)/kern:.10f}")

print("\n=== B2: K = lambda  <=>  cos^2 theta = 1/d (symbolisch) ===")
d, N, th = sp.symbols('d N theta', positive=True)
Kf = 1/(N*sp.cos(th)**2)
lam = d/N
sol = sp.solve(sp.Eq(Kf, lam), sp.cos(th)**2)
print("K=1/(N cos^2 th), lambda=d/N; Loesung fuer cos^2 th:", sol)
print("tan^2 th bei K=lambda:", sp.simplify(1/sol[0]-1))
print("Check d=2: cos^2 =", sol[0].subs(d, 2), " -> theta=45 Grad; d=3:", sol[0].subs(d, 3), ", tan^2=", sp.simplify(1/sol[0]-1).subs(d, 3))
print("Check: K(theta=45)=", sp.simplify(Kf.subs(th, sp.pi/4)), " fuer d=2: lambda-K =", sp.simplify((lam-Kf.subs(th, sp.pi/4)).subs(d, 2)))

print("\n=== C ===")
z = (0.7083 - 0.66666446)/np.sqrt(0.0561**2 + 0.00000508**2)
print("(0.7083-0.66666446)/sqrt(0.0561^2+0.00000508^2) =", z)
