"""Erkundung: reelle H480-Operatoren in Algebra-Reihenfolge und lokale Drehrate."""
import sympy as s
I = s.eye(16)
K = s.diag(1,*([0]*7),1,*([0]*7))
kap = s.diag(1,*([-1]*15))
C = s.diag(*([1]*8+[-1]*8))
L = s.zeros(16)
R = s.zeros(16)
for a in range(16):
    R[a^8,a] = C[a,a]
    L[a^8,a] = C[a,a]*(1 if a in (0,8) else -1)
B = L*C
G = -L/2-R
assert B**2==I and B.T==B and G.T==-G
assert kap*G*kap==(I-2*K)*G and B*G*B==-G
for name,U in [('side',kap),('HC exchange',B),('quarter turn',L),('side then HC',B*kap)]:
    for label,Q in [('core',K),('directions',I-K)]:
        def parity(A):
            return next((e for e in [1,-1] if (U.T*A*U-e*A)*Q==s.zeros(16)),None)
        print(name,label,'G parity',parity(G),'B parity',parity(B),'normal times G',-parity(G))
for sign in [1,-1]:
    P=(I+sign*B)/2
    assert P*G*P==s.zeros(16)
    print("port",sign,"rank G within port", (P*G*P).rank(),"rank to opposite",((I-P)*G*P).rank())
t=s.symbols('t', real=True)
a=s.Matrix([s.cos(t),s.sin(t)])
for name,b in [('same',a),('exchange',s.Matrix([a[1],a[0]]))]:
    print(name,'outer and inner local signed rates',s.trigsimp(a.row_join(a.diff(t)).det()),-s.trigsimp(b.row_join(b.diff(t)).det()))
