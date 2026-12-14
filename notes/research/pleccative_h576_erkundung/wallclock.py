"""Run python wallclock.py. H551, H563, H590, Kernspeicher.md."""
from math import lcm
import mpmath as mp
import sympy as sp
mp.mp.dps=55
pi=mp.pi
c=-mp.atan(3/mp.sqrt(2))/pi
assert sp.expand_trig(sp.cos(2*sp.atan(3/sp.sqrt(2)))).simplify()==-sp.Rational(7,11)
I=sp.eye(2)
J=sp.Matrix([[0,-1],[1,0]])
for k in range(1,9):
    for sign in (-1,1):
        T=(-1)**k*sign*J
        assert T**2==-I and T**4==I and T**98==-I and T**196==I
print('one lap per edge: joint first returns ray/vector',lcm(98,2),lcm(98,4))
for n in (1,2,4,98,196):
    print('laps, distance to whole cell',n,mp.nstr(abs(n*c-mp.nint(n*c)),13))
def show(*xs): print(*(mp.nstr(x,13) for x in xs))
for label,b in [('register',mp.mpf('0.5494056410')),('wall',2/(4+c))]:
    w=2*pi*(1/mp.sqrt(3)-mp.exp(-b))
    print(label,'beta, omega, 98omega, p+')
    show(b,w,98*w,(1-mp.sin(98*w))/2)
    for name,length in [('cell',pi),('wall L(4,+)',pi*(4+c)),('wall L(4,-)',pi*(4-c))]:
        for m in (1,2,4,98):
            total=m*length
            residual=total-98*w
            ray=abs(residual/(2*pi)-mp.nint(residual/(2*pi)))
            assert ray>mp.mpf('1e-8')
            print(name,m,'time/edge, mismatch (ray turns), p+')
            show(total/98,ray,(1-mp.sin(total))/2)
    print('required conversion per length 98omega/L(4,+)')
    show(98*w/(pi*(4+c)))
    for m in (1,2,4,98):
        assert abs(mp.sin(m*pi))<mp.mpf('1e-50')
print('OK')

# Post hoc: all assignments of the two branches to a 98-edge tour.
def distance(a): return abs(a-mp.nint(a))
for b in (mp.mpf('0.5494056410'),2/(4+c)):
    w=2*pi*(1/mp.sqrt(3)-mp.exp(-b))
    rows=[]
    for plus in range(99):
        h=2*plus-98
        cells=98*4+h*c
        assert (distance(cells)<mp.mpf('1e-45'))==(h==0)
        rows.append((distance(cells/2-98*w/(2*pi)),plus))
    print('post hoc: min mismatch in turns, number plus (no closure required)',mp.nstr(min(rows)[0],13),min(rows)[1])
    print('balanced: cells 392, p+ 0.5, mismatch in turns',mp.nstr(rows[49][0],13))
    assert min(rows)[0]>mp.mpf('1e-8')
