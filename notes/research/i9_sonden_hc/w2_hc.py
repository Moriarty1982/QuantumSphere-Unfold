"""Erkundung: W2-Summe, HC-Paritaet und separate Vektorquellen."""
from hc_halo import B,D,Q,s
assert B*Q*B==Q and B*D*Q*B==-D*Q
print("HC parity on Q: total +1, selector -1")
y,p,m,a,b,c,r=s.symbols("y p m a b c r",real=True)
exchange=s.Matrix([[0,1],[1,0]])
sigma=s.diag(1,-1)
W=y*s.eye(2)
projector=(s.eye(2)+exchange)/2
rho=s.diag(p,m)
assert exchange*W*exchange==W
assert projector*sigma*projector==s.zeros(2)
print("HC plus/minus yields for incoherent occupations",
      [s.trace(P*rho) for P in [projector,s.eye(2)-projector]])
for occ in [(1,0),(0,1)]:
    print("occupations, scalar weight, target",occ,s.trace(W*s.diag(*occ)),s.trace(sigma*s.diag(*occ)))
print("axis reversal after sum: contrast",s.expand((a-b)*y*(p+m)))
print("sector weights needed",s.solve([a*y-c,b*y+c],(a,b)))
charges=s.Matrix([2,-1,0,-3])/3
weak=s.Matrix([1,-1,1,-1])/2
bl=s.Matrix([1,1,-3,-3])/3
neutral=weak/2-r*charges
assert ((2-4*r)*charges-4*neutral-bl).applyfunc(s.expand)==s.zeros(4,1)
print("B-L reconstructed from two independent vector sources: exact")
