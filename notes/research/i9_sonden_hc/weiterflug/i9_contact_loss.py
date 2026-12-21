"""I9 local exploration. M-frame geometric example in c=1 units, separate H512 time.
From the repository root run python -B notes/research/i9_sonden_hc/weiterflug/i9_contact_loss.py.
"""
import contextlib
import io
import sympy as s

with contextlib.redirect_stdout(io.StringIO()):
    from i9_full_detector import A, C, K, I, T, D, halves, array
    from i9_halo_frame import W
    from i9_hc_switch import m0, m1


def packets():
    # Two equal-radius uniform balls move relative to one another at speed v.
    # Cross sections perpendicular to the line of centers give two spherical caps.
    a, d, z, v, u = s.symbols('a d z v u', positive=True)
    vol = 4*s.pi*a**3/3
    overlap = 2*s.integrate(s.pi*(a*a-z*z), (z,d/2,a))
    assert s.simplify(overlap-s.pi*(4*a+d)*(2*a-d)**2/12)==0
    print("spatial overlap for 0 <= d <= 2a:", s.factor(overlap))
    half = s.integrate(overlap, (d,0,2*a))/v
    assert s.simplify(half-s.pi*a**4/v)==0
    strength = s.factor(2*half/vol**2)
    assert strength==9/(8*s.pi*a*a*v)
    print("integral of overlap of unit-density-integral packets:", strength)
    # t_exit=2a/v, u=t/t_exit in [0,1]. Negative times by reflection.
    frac = s.simplify((half+s.integrate(overlap,(d,0,2*a*u))/v)/(2*half))
    assert frac.subs(u,0)==s.S.Half and frac.subs(u,1)==1
    assert s.simplify(s.diff(frac,u)-2*(1-u)**2*(u+2)/3)==0
    print("outgoing fraction accumulated since entry:", frac)
    print("fractions at midpoint, halfway out, exit:",
          [frac.subs(u,val) for val in (0,s.S.Half,1)])
    c, b = s.symbols('cosine speed',real=True)
    # j_K=(1,k), j_1,2=(1,+-b n), k.n=c, positive normalized time components.
    factors = [1-sgn*b*c for sgn in (1,-1)]
    assert sum(factors)==2
    print("W1 current factors, sum:",factors,sum(factors))
    alpha = s.acos(s.sqrt(s.S.Half))/2
    assert alpha==s.pi/8 and s.atanh(s.S.Half).rewrite(s.log).simplify()==s.log(3)/2
    print("conditional model A, principal angle and rapidity:", alpha,s.log(3)/2)


def internal():
    Z = K*K.T
    assert D*K==s.zeros(16,2)
    F = (I-Z)*T*K/s.sqrt(15)
    assert F.T*F==s.eye(2)*s.Rational(14,15)
    print("H512 core-to-shell Gram:",F.T*F)
    print("core probability bound at |t|=1:", s.N(s.cos(s.sqrt(s.Rational(14,15)))**2,12))
    t = s.symbols("t",real=True,nonzero=True)
    for wall,idx in ((A,0),(C,1)):
        invisible = W[:,idx]
        assert K.T*wall*invisible==s.zeros(2,1)
        out = K.T*wall*(T/s.sqrt(15)-s.I*D/(4*t**3))*invisible
        square = s.simplify((out.H*out)[0])
        assert s.simplify(square-1/s.Integer(30)-1/(64*t**6))==0
        print("initially invisible W column", idx,"contact derivative squared:", square)
    for x in (m0,m1):
        assert x*x.H==x.H*x==s.eye(2)/2
    assert s.trace(m0.H*m1)==s.S.Half
    # K is an internal two-mode subspace. This population is not a spatial density.
    import numpy as np
    k=array(K)
    print("eps, |t|, core population for each arm, pair overlap")
    for eps in (.00625,.003125):
        for time,up,um in halves(eps,[.1,.25,.5,1.]):
            u,v=up@k,um@k
            x,y=[u@array(m)@v.T for m in (m0,m1)]
            r=abs(np.vdot(x,y))
            core=[np.linalg.norm(k.T@f)**2/2 for f in (u,v)]
            assert min(core)>=np.cos(np.sqrt(14/15)*time)**2-1e-8
            assert abs(r-.5)<1e-8
            print(eps,time,*[round(float(z),9) for z in (*core,r)])


if __name__=="__main__":
    packets()
    internal()
    print("PASS")
