"""Erkundung H349: gemeinsame und gegenlaeufige Transporte, reelle Moden."""
import sympy as s

J = s.Matrix([[0, -1], [1, 0]])
B = s.Matrix([[0, 1], [1, 0]])
x, y = s.symbols("x y", real=True)
a = s.Matrix([x, y])
b = B*a

def readout(u, v):
    return s.Matrix([u.dot(v), u.row_join(v).det()])

assert J**2 == -s.eye(2) and B**2 == s.eye(2)
assert B*J == J.inv()*B
for n in range(5):
    u = J**n*a
    assert J**(-n)*b == B*u
    assert readout(u, J**n*b) == readout(a, b)
    assert readout(u, J**(-n)*b) == (-1)**n*readout(a, b)
    print(n, "field", tuple(u), "same", tuple(readout(u,J**n*b)), "opposite", tuple(readout(u,B*u)))

print("k, J phase, rank of HC-even and HC-odd parts, circle eigenvalue, Casimir")
for k in range(1, 13):
    R = J**k
    S = R*s.diag(1,-1)
    assert R**2 == (-1)**k*s.eye(2)
    assert J**(k+4) == R and J**(k+4)*s.diag(1,-1) == S
    j = s.Rational(k,2)
    print(k,s.I**k,(s.eye(2)+S).rank(),(s.eye(2)-S).rank(),k*k,j*(j+1))
