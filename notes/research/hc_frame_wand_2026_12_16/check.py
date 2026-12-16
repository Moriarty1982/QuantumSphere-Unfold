"""Exact replay of the r66 boost and H552 comparison. Python 3 + SymPy."""
import sympy as s

# 0 < r = exp(-epsilon) < 1. The identities also extend to r = 1.
r = s.symbols('r', positive=True)
beta = (1-r**2)/(1+r**2)
h = 2*r/(1+r**2)
X = s.Matrix([[0, 1], [1, 0]])
Z = s.diag(1, -1)
I = s.eye(2)
J = X*Z
B = ((1+r)*I - (1-r)*(h*X-beta*Z))/(2*s.sqrt(r))
K = s.Matrix([h, beta])
S = s.Matrix([0, 1])

def check_zero(M):
    assert M.applyfunc(s.simplify) == s.zeros(*M.shape)

def limit(M):
    return M.applyfunc(lambda x: s.limit(x, r, 0, dir='+'))

assert s.simplify(B.det()-1) == 0
Y = B*K.row_join(S)
check_zero(Y.T*Y-h*I)
T = Y/s.sqrt(h)
p, q = T[:, 0], T[:, 1]
O = s.Matrix([[1, -1], [1, 1]])/s.sqrt(2)
W = O*T.T
check_zero(W*W.T-I)
assert s.simplify(W.det()-1) == 0
# T rotates by asin(beta)/2 on the specified branch.
check_zero(T-s.Matrix([[1+r, r-1], [1-r, 1+r]])/s.sqrt(2*(1+r**2)))
check_zero(limit(W)-I)
print('PASS: Gram matrix, orientation and angle')

for sign, M in [(1, -2*q*p.T), (-1, -2*p*q.T)]:
    U = Z-sign*J
    check_zero(M*M)
    assert s.simplify(M.det()) == 0
    assert s.simplify(s.trace(M.T*M)-4) == 0  # nonzero, rank one
    check_zero(W*M*W.T-U)
    check_zero(limit(M)-U)
    print('PASS: sign', sign, 'target', U)

# Similarity alone preserves the square. Extra scaling depends on the axis.
for H, target in [(Z, s.zeros(2)), (X, s.Matrix([[0, 2], [0, 0]])),
                  (-s.I*J, s.Matrix([[0, 2*s.I], [0, 0]]))]:
    A = (B*H*B.inv()).applyfunc(s.factor)
    check_zero(A*A-I)
    check_zero(limit(h*A)-target)
print('PASS: similarity and three scaled limits')
b0 = s.Rational(549405641, 10**9)
print('angle in degrees:', s.N(45-90*s.asin(b0)/s.pi, 14))
