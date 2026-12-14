"""Run python shear.py. k820 convention. a is total shear."""
import sympy as sp
import numpy as np
from qiskit.quantum_info import Statevector, Operator
from math import sqrt,pi,exp,sin,atan
a,t=sp.symbols('a t',real=True)
I=sp.eye(2)
j=sp.diag(1,-1)
i=sp.Matrix([[0,1],[-1,0]])
k=j*i
def ip(x,y): return sp.trace(x.T*y)/2
def prob(v,g):
    return sp.factor((1+ip(v,g*v)/ip(v,v))/2)
for s in (1,-1):
    u=j+s*i
    M=I+a*u
    assert u*u==sp.zeros(2) and (I+t*u)**98==I+98*t*u
    assert M.det()==1 and sp.expand(sp.trace(M.T*M))==2+4*a*a
    v=sp.Matrix([1,-s])
    w=sp.Matrix([1,s])
    assert M*v==v and M*w==w+2*a*v
    print('s',s,'opposite p(j+), p(k+)',prob(M*w,j),prob(M*w,k))
    for label,g in [('D1',j),('D3',k)]:
        Q=sp.Matrix(2,2,lambda r,c:ip([I,g][r],M*[I,g][c]))
        leakage=sp.Matrix(2,2,lambda r,c:ip(M*[I,g][r],M*[I,g][c]))-Q.T*Q
        print(label,'compression',Q,'leakage Gram',sp.simplify(leakage),'p(full,1)',prob(M,g))
        assert not sp.simplify(leakage)==sp.zeros(2)
        for beta in [.549405641,.549417509080936]:
            b=98*2*pi*(1/sqrt(3)-exp(-beta))
            matrix=np.array(M.subs(a,b),float)
            def p(x,G):
                return (1+Statevector(x.flatten()/np.linalg.norm(x)).expectation_value(Operator(G)).real)/2
            val=p(matrix,np.kron(np.array(g,float),np.eye(2)))
            assert abs(val-float(prob(M,g).subs(a,b)))<1e-13
            assert abs(p(matrix@np.array(w,float),np.array(k,float))-float(prob(M*w,k).subs(a,b)))<1e-13
            if s==1: print(beta,'full',val,'opposite k+',1/(1+4*b*b),'opposite j+',.5+2*b/(1+4*b*b),'tilt',atan(2*b),'target',(.5-.5*sin(b)))
