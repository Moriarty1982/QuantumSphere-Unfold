import sympy as sp
from math import atan,sin
a=sp.symbols('a',real=True)
I=sp.eye(2)
j=sp.diag(1,-1)
i=sp.Matrix([[0,1],[-1,0]])
# Post hoc: polar rotation, positive factor and H579 comparison.
for s in (1,-1):
    M=I+a*(j+s*i)
    Q=(I+s*a*i)/sp.sqrt(1+a*a)
    P=sp.simplify(Q.T*M)
    assert Q.T*Q==I or sp.simplify(Q.T*Q)==I
    assert P==P.T and sp.simplify(P.det())==1 and sp.simplify(sp.trace(P)-2*sp.sqrt(1+a*a))==0
    assert sp.simplify(Q*P-M)==sp.zeros(2)
for b in [.03536977031292,.03958848376825]:
    print('a, polar angle magnitude, residual, opposite leakage, H579',b,atan(b),atan(b)-.0395773,4*b*b/(1+4*b*b),sin(2*.0395773)**2)
