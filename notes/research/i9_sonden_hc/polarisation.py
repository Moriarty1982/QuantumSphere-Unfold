"""Erkundung: H512 and two explicit comparison couplings, not fitted."""
from quaternion import T,D,B,P,Q,I,R,s,checks
assert checks == {(4,2,1,1):84}
L=B*R
for label,g in [('T',T),('D',D)]:
    print(label,'rank commutator with complex structure',((g*L-L*g)*Q).rank())
    for port in (P,I-P):
        C=(I-port)*g*port*Q
        print(label,'cross rank',C.rank(),'cross squared', (C.T*C).eigenvals())
        assert C.T*C == (8 if label=='T' else 1)*port*Q
# Shared coordinate q, stiffness c>0. Eliminate q exactly.
q,g,c,m=s.symbols('q g c m',real=True)
energy=c*q**2/2-g*q*m
minimum=s.factor(energy.subs(q,g*m/c))
print("stationary interaction (c positive)",minimum)
print("k multiplicities max/min absolute total polarization, gap in g^2/c, extreme leakage rank")
for k in range(2,21):
    # total B eigenvalue k-2r; antiparallel channel for two probes is tested below
    gains=[(k-2*r)**2 for r in range(k+1)]
    gap=s.Rational(gains[0]-gains[1],2)
    assert gains.count(max(gains))==2 and gap==2*(k-1)
    flip=s.zeros(k+1)
    for r in range(k):
        flip[r,r+1]=flip[r+1,r]=s.sqrt((k-r)*(r+1))
    print(k,gains.count(max(gains)),gains.count(min(gains)),gap,flip[1:k,[0,k]].rank())
for sign in [1,-1]:
    print("two probes relative coupling sign",sign,"energies ++,+-,--",[-(1+sign)**2/2,-(1-sign)**2/2,-(1+sign)**2/2])
