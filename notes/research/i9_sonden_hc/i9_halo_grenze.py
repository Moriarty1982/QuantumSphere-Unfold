"""I9: contact ranks are not decay rates. Gaussian records are an extra model."""
from hc_halo import s,I,K,T,D,P,Q
for A,C in [(P,I-P),(I-P,P)]:
    print('port, core contact, core via T, dark port, D transfer on dark',
          A.rank(),(K.T*A).rank(),(K.T*T*A).rank(),(A*Q).rank(),(C*D*A*Q).rank())
    assert (K.T*A).rank()==1 and (C*D*A*Q).rank()==6
N=s.symbols('N',positive=True)
# Coherent halo records, real aligned overlaps, squared distances between
# conditional record amplitudes within each port. Equal branch weights.
for label,a,b in [('common record',0,0),('partner only',0,N),('leakage',N/10000,N),('saturation',0,N/(1+N))]:
    r=(s.exp(-a/2)+s.exp(-b/2))/2
    print(label,s.limit(r,N,s.oo))
