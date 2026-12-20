"""H512 formal one-sided extension. No halo bath postulated in H512."""
from hc_halo import s,I,T,D,P,Q,K
R=I-P
assert P*D*P==R*D*R==s.zeros(16)
assert D*D==I-K*K.T and D*D*Q==Q
for X,Y in [(P,R),(R,P)]:
    A=Y*D*X
    assert A.T*A==X*D**2
    print('rank full, Q, core',A.rank(),(A*Q).rank(),(A*K).rank())
t=s.symbols('t',positive=True)
phi=1/(8*t**2)
assert phi.diff(t)==-1/(4*t**3)
assert (s.I*T/s.sqrt(15))**2==I
# Incoming asymptotic vector v in Q and HC+. Full solution differs
# from exp(i phi D)v by <= t in norm (bounded interaction picture).
for n in (10,10000):
    for offset in (0,s.pi/2):
        a=n*s.pi+offset
        print('t',float(1/s.sqrt(8*a)),'leading partner probability',s.sin(a)**2)
# Additional uniform phase average of D evolution on Q
assert (D*P*Q*D)==R*Q
assert (P*Q+D*P*Q*D)/2==Q/2
print('uniform phase average of P Q = Q/2')
