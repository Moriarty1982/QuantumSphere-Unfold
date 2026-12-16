"""Exact exploratory replay. Python 3 + SymPy, no input files."""
import sympy as s

def product(i, j, n=16):
    # Signed basis product by Cayley-Dickson recursion (k840).
    if n == 1:
        return 1, 0
    m = n//2
    u, v = i%m, j%m
    sign, k = product(v,u,m) if j>=m else product(u,v,m)
    if i>=m:
        sign *= (1 if v==0 else -1)*(-1 if j>=m else 1)
    return sign, k + m*((i>=m) != (j>=m))

E = s.eye(16)
def col(i,j):
    sign,k = product(i,j)
    return sign*E[:,k]

F = [s.Matrix.hstack(*(col(i,j) for j in range(16))) for i in range(16)]
R = s.Matrix.hstack(*(col(i,8) for i in range(16)))
C = s.diag(*([1]*8+[-1]*8))
B,X,L = F[8]*C,R*C,F[8].T*R
P = E[:,[0,8]]
a,b,c,x,y = s.symbols('a b c x y')
assert s.expand((1+x*x-y*y)**2+4*x*x*y*y-4*x*x-(1-x*x-y*y)**2)==0
assert [s.trace(R.T*f) for f in F[1:9]] == [0]*7+[-12]
for q in (1,-1):
    v = (E[:,0]+q*E[:,8])/s.sqrt(2)
    assert B*v==X*v==q*v and L*v==v
    H = 4*(a*(E-q*B)+b*(E-q*X)+c*(E-L))
    N = R*H
    assert (N*N+32*(a+c)*(b+c)*(E-L)).expand()==s.zeros(16)
    for w in [(1,0,0),(0,1,0),(0,0,1),(1,1,1)]:
        M = N.subs(dict(zip((a,b,c),w)))
        print(q,w,'rank N, N^2:',M.rank(),(M*M).rank())
for j in range(1,8):
    T = F[j]*F[8]
    assert T*P==F[j+8]*P==R*F[j]*P
    assert T.T*T==E and B*T==T*B and (R*T-T*R).rank()==12
    for q in (1,-1):
        M = 4*R*(E-q*B)
        assert M*T*P==T*M*P and (T*M-M*T).rank()==6
    for k in range(1,9):
        assert T*F[k]*T.T==(-1 if k in (j,8) else 1)*F[k]
print('PASS: weighted square, 7 transports, 56 covariance checks')

# Separate H600 ansatz, real coordinates (Re+, Im+, Re-, Im-).
O = s.eye(64)
Om = s.kronecker_product(s.eye(2),s.Matrix([[0,1],[-1,0]]),E)
for g, expected in [(B,(32,0)),(X,(40,16))]:
    V = s.kronecker_product(s.Matrix([[0,1],[1,0]]),s.diag(1,-1),g)
    U = Om*(O-V)
    assert U.rank()==32 and U**2==s.zeros(64)
    ranks = []
    for k in range(1,9):
        D = s.diag(F[k],F[k],-F[k],-F[k])
        ranks.append((D*U-U*D).rank())
        if k==1:
            W = (D+U)**2+O
            assert (W.rank(),(W*W).rank()) == expected
    assert ranks == ([0]*8 if g==B else [16]*7+[0])
    print('H600 commutator ranks:',ranks,'e1 ranks:',expected)
