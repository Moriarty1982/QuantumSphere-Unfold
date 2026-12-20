"""H349 and H480 represented on the same core plane, passive Fock lift.
The coherent two-path readout is an extra assumption."""
import sympy as s
for n in range(13):
    I=s.eye(n+1)
    K=s.diag(*[(-1)**m for m in range(n+1)])
    B=I[:,::-1]
    J=B*K
    C=K*B*K
    parity=(-1)**n*I
    assert J**2==parity and K*J*K==J.T
    assert B*C==C*B==parity
    for sign in [1,-1]:
        assert (B+sign*C).T*(B+sign*C)/4==(I+sign*parity)/2
    if n<5: print('n, ranks HC+ inside/outside, joint even/odd',n,(I+B).rank(),(I+C).rank(),(I+parity).rank(),(I-parity).rank())
A=s.symbols('A',positive=True)
n=s.symbols('n',integer=True,nonnegative=True)
r=s.simplify(s.summation((-1)**n*s.exp(-A)*A**n/s.factorial(n),(n,0,s.oo)))
assert r==s.exp(-2*A)
print('coherent total parity',r)
for a in [s.log(2)/2,s.log(2)]:
    z=r.subs(A,a)
    print('A',a,'x',15*a/64,'r',z,'ports',(1+z)/2,(1-z)/2,'eta',s.log((1+z)/(1-z))/2,'single HC',s.exp(-a))
