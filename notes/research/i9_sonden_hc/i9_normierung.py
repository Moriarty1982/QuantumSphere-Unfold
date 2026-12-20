import sympy as s
N,g=s.symbols('N g', positive=True)
J=s.Matrix([[0,1],[1,0]])
C=(s.eye(2)+J)/2
v=s.Matrix([1,0])
assert C*C==C and C*(s.sqrt(N)*v)==s.sqrt(N)*(C*v)
r=s.exp(-2*N*s.sin(2*g/s.sqrt(N))**2)
L=s.limit(r,N,s.oo)
assert L==s.exp(-8*g**2)
print('limit',L)
for x in [s.pi/8,s.sqrt(s.log(2)/8)]:
    z=L.subs(g,x)
    print('g deg',s.N(x*180/s.pi),'r',s.N(z),'eta',s.N(s.atanh(z)))
    print('N=10,100,10^6',*[s.N(r.subs({g:x,N:n})) for n in (10,100,10**6)])
