"""I9: test identification of total coherent amplitude with singular frequency.
Same normalized alternative inputs and inward windows as i9_fock.py.
"""
from hc_halo import s,I,K,T,D,P
g,c,t=s.symbols('g c t',positive=True)
M=T/s.sqrt(15)
H=s.I*M+g*D/t**3
assert H.H==H and K.T*D==s.zeros(2,16)
assert D.trace()==0 and D.rank()==14
f=(I[:,2]+I[:,9])/s.sqrt(2)
V=s.sqrt(2)*(P*f).row_join((I-P)*f)
Y=K.T*M*D*V
assert Y.T*Y==4*s.eye(2)/15
delta=Y[:,0]-Y[:,1]
# From Z' = M Z - i g D Z/t^3 the endpoint coefficient is 1/g.
A=c*g/t**3
exponent=s.simplify(A**2*t**6*delta.dot(delta)/(2*g**2))
assert exponent==4*c**2/15
print('exponent if sqrt(N)=c*g/|t|^3',exponent)
r=s.exp(-exponent.subs(c,1))
print('direct r, effective degrees, eta',*[s.N(q,12) for q in (r,s.acos(s.sqrt(r))*90/s.pi,s.atanh(r))])
fit=s.solve(exponent-s.log(2),c)[0]
print('required c',fit,s.N(fit,12),'required amplitude coefficient',s.N(fit/4,12))
print('direct N*t^6',s.Rational(1,16),'required',s.simplify(fit**2/16))
