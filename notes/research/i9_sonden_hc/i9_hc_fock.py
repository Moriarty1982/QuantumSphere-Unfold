"""I9: compare the spectral HC of the lifted swap, lifted one-body
projectors, and the vacuum test. Number-conserving H512 extension."""
from hc_halo import I,K,T,D,B,P,s
b=K.T*B*K
assert b==s.Matrix([[0,1],[1,0]])
f=(I[:,2]+I[:,9])/s.sqrt(2)
V=s.sqrt(2)*(P*f).row_join((I-P)*f)
Y=K.T*T*D*V/2
print('normalized directions',Y,'swap in this basis',Y.T*b*Y)
assert Y.T*Y==s.eye(2) and (Y.T*b*Y)[0,0]==0
for n in range(13):
    U=s.eye(n+1)[:,::-1]
    even=(s.eye(n+1)+U)/2
    odd=s.eye(n+1)-even
    assert even.rank()==1+n//2 and odd.rank()==(n+1)//2
    assert even[0,0]==(1 if n==0 else s.Rational(1,2))
    if n<6: print('n, ranks HC+, HC-, vacuum, excited',n,even.rank(),odd.rank(),int(n==0),(n+1)*int(n>0))
a=s.symbols('A',positive=True)
p0=s.exp(-a)
pe=p0+(1-p0)/2
print('HC+, HC- at ln2',pe.subs(a,s.log(2)),(1-pe).subs(a,s.log(2)))
print('vacuum balance',s.solve(p0-(1-p0),a))
print('conditional target',15*s.log(2)/64,s.acos(s.sqrt(s.Rational(1,2)))/2,s.log(3)/2)
