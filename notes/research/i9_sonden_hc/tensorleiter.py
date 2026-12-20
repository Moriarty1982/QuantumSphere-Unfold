"""Erkundung: symmetrische Potenzen der 84 Traeger, k = 2j."""
import sympy as sp
from quaternion import B, Q, X, R, S, checks

assert checks == {(4,2,1,1):84}
# Unnormalized complex structure on the dark space; preserves every rest.
L = B*R
assert L.T == -L and L*L == -28*Q
assert all(L*g == g*L for g in (B,X,R,S))
assert L*B == R
print("Complex structure BR/sqrt(28) commutes with B and all three generators.")
print("k j Casimir dim global+ global- factor+ both_pure extremal")
for k in range(1,21):
    j = sp.Rational(k,2)
    unit = sp.eye(k+1)
    # unnormalized monomials x^(k-r)y^r
    Jz = sp.diag(*(j-r for r in range(k+1)))
    up = sp.zeros(k+1)
    down = sp.zeros(k+1)
    for r in range(1,k+1):
        up[r-1,r] = r
        down[r,r-1] = k-r+1
    assert Jz**2+(up*down+down*up)/2 == j*(j+1)*unit
    assert up*down-down*up == 2*Jz
    involution = sp.diag(*[(-1)**r for r in range(k+1)])
    plus = (unit+involution)/2
    minus = unit-plus
    pure_plus = unit[:,0]*unit[0,:]
    pure_minus = unit[:,k]*unit[k,:]
    extremal = pure_plus+pure_minus
    assert (Jz**2-j*j*unit)*extremal == sp.zeros(k+1)
    assert (Jz**2-j*j*unit).rank()==k-1
    assert plus.rank()==k//2+1 and minus.rank()==(k+1)//2
    print(k,j,j*(j+1),k+1,plus.rank(),minus.rank(),pure_plus.rank(),extremal.rank(),k+1-(Jz**2-j*j*unit).rank())
