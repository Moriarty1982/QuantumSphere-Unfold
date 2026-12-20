"""Common singular H512 transport. Alternative observables only."""
from hc_halo import s,B,D,I
x=s.symbols('x',real=True)
W=s.diag(*[s.exp(s.I*x*d) for d in D.diagonal()])
assert s.simplify(W.H*D*W-D)==s.zeros(16)
assert s.simplify(W.T*B*W-B)==s.zeros(16)
C16=s.diag(*([1]*8+[-1]*8))
assert s.simplify(W.T*(B*C16)*W-B*C16)==s.zeros(16)
for R in (s.eye(2),s.Matrix([[1,-1],[1,1]])/s.sqrt(2)):
    U=W*I[:,[1,9]]*R
    assert s.simplify(U.H*U)==s.eye(2)
    assert s.simplify((U.H*D*U).trace())==0
    print('OP5 J=0, wedge',s.simplify(U[[1,9],:].det()))
    for name,F in [('transpose',I),('C16',C16),('HC',B),('HC C16',B*C16)]:
        z=(U.T*F*U)[0,1]
        power=s.trigsimp(s.expand_complex(z*s.conjugate(z)))
        print(name,power,s.integrate(power,(x,0,s.pi))/s.pi)
