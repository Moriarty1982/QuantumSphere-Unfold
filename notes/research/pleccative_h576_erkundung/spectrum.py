from pathlib import Path
import mpmath as m
exec(Path('sectors.py').read_text(encoding='utf-8-sig').split('def off(')[0])
assert H**2==-S-9*(I-S)
k,z=sp.symbols('k z')
j=sp.diag(1,-1)
i=sp.Matrix([[0,-1],[1,0]])
u=j+k*i/2
assert u**2==(1-k**2/4)*sp.eye(2)
assert u.subs(k,2).rank()==1
print('G squared on directions/core: -1/4, -9/4')
print('wall charpoly',u.charpoly(z).as_expr(),'rank at 2',u.subs(k,2).rank())
m.mp.dps=50
pi=m.pi
c=-m.atan(3/m.sqrt(2))/pi
b0=m.log(3)/2
bs=2/(4+c)
a0=m.sqrt(1-(b0/bs)**2)
for b in (b0,m.mpf('.5494056410'),bs):
    w=2*pi*(1/m.sqrt(3)-m.exp(-b))
    tau=(2*pi/bs)/m.sinh(2*m.atanh(b))
    a=m.sqrt(1-(b/bs)**2)
    assert a>=0
    print('beta, fixed K seam residual, forced K, positive eigenvalue, abs shift * tau, Omega')
    print(*(m.nstr(x,13) for x in [b,4*pi*(1/b-1/bs),2*b/bs,a,(a0-a)*tau,w]))
