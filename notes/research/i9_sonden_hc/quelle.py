"""Erkundung: Quellvergleich OP5 H512 und Wand k804."""
from hc_halo import B,T,D,Q,s
t=s.symbols('t',positive=True)
L=s.zeros(16)
for a in range(16):
    L[a^8,a]=T[a^8,a]
G=L*Q/2
assert (B*G-G*B)==D*Q
H=s.I*T/s.sqrt(15)+D/(4*t**3)
F=s.I*(H*B-B*H)*Q
A=D*Q
alpha=s.simplify(s.trace(A*F)/s.trace(A*A))
residual=s.simplify(s.trace((F-alpha*A)**2)/s.trace(A*A))
print('G current = D on Q; full current coefficient along D:',alpha)
print('mean squared orthogonal remainder:',residual)
assert residual.is_positive
q,x,eps,om,m,d,g=s.symbols('q x eps omega M d g',real=True)
V=(om**2*q**2+m**2*x**2)/2+eps*x*q
print('k804 wall force:',-V.diff(q),'mixed derivative d,q:',V.diff(d,q))
print('fixed x wall minimum correction:',s.factor(V.subs(q,-eps*x/om**2)-V.subs(q,0)))
print('extra coupling -g*x*d, static correction relative to eps=0:',
      s.factor(-g**2*d**2/(2*(m**2-eps**2/om**2))+g**2*d**2/(2*m**2)))
