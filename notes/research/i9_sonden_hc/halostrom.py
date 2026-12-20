"""Erkundung. HC-Strom des G-Flusses und bedingte statische Haloantwort."""
from hc_halo import B, T, D, Q, I, s
# Left e8 is the opposite-pair edge of T. On shell R8=-L8.
L8 = s.zeros(16)
for a in range(16):
    L8[a^8,a] = T[a^8,a]
G = L8*Q/2
assert G.T==-G and G*Q==Q*G
current = B*G-G*B
assert current==D*Q
assert current**2==Q and B*current==-current*B
assert G.T*G==Q/4
print("G branch: d<B>/dt = <D> on dark space, current squared = I, G^T G = I/4")
# H512 uses i*T/sqrt(15) + D/(4*t^3) instead. External complex amplitudes.
h=s.symbols('h', real=True)
H=s.I*T/s.sqrt(15)+h*D
flow=s.I*(H*B-B*H)*Q
assert (flow*B+B*flow)==s.zeros(16)
print("H512 current anticommutes with B")
# In HC basis B=Z, D=X. Static energy in units g^2/(2c), c>0.
print("k ground_rank overlap_rank HC_pair_mean same_HC_pair_probability")
for k in range(2,21):
    # normalized Dicke basis indexed by number of minus signs
    A=s.zeros(k+1)
    for r in range(k):
        A[r,r+1]=A[r+1,r]=s.sqrt((k-r)*(r+1))
    v=s.Matrix([s.sqrt(s.binomial(k,r)) for r in range(k+1)])/s.sqrt(2**k)
    w=s.Matrix([(-1)**r*v[r] for r in range(k+1)])
    assert A*v==k*v and A*w==-k*w
    rank=k+1-(A**2-k*k*s.eye(k+1)).rank()
    assert rank==2
    hc=s.eye(k+1)[:,[0,k]]
    shared=4-hc.row_join(v).row_join(w).rank()
    zz=s.diag(*[s.Rational((k-2*r)**2-k,k*(k-1)) for r in range(k+1)])
    pair=(v.T*zz*v)[0]
    assert pair==0
    assert (v.T*hc*hc.T*v)[0]==s.Rational(2,2**k)
    print(k,rank,shared,pair,(1+pair)/2)
