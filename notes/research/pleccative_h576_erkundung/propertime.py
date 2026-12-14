"""Run python propertime.py; H550, H582 and the conditional OP5 test clock."""
from pathlib import Path
import mpmath as mp
exec(Path('sectors.py').read_text(encoding='utf-8-sig').split('def off(')[0])
assert C*H*C==-H and C*R*C==-R and C*A*C==D
E=sp.eye(16)
Z=sp.diag(1,-1)
def F(x): return x.row_join(R*x)
for sector in (A,D):
    for x in sector.columnspace():
        assert C*F(x)==F(C*x)*Z
        assert H*F(x)==F(x)*sp.Matrix([[0,1],[-1,0]])
print('C H C=-H and C F_x=F_(Cx) Z verified')
mp.mp.dps=55
pi=mp.pi
c=-mp.atan(3/mp.sqrt(2))/pi
L=pi*(4+c)
bs=2/(4+c)
def out(*args): print(*(mp.nstr(x,14) for x in args))
out('L+, L-, beta+, beta-',L,pi*(4-c),bs,2/(4-c))
out('directed cell shifts: same ring backtrack, branch pair both forward',49*((4+c)-(4+c)),49*((4+c)+(4-c)))
for name,b in [('register',mp.mpf('.5494056410')),('wall',bs)]:
    w=2*pi*(1/mp.sqrt(3)-mp.exp(-b))
    out(name,'Omega, 98Omega, target p',w,98*w,(1-mp.sin(98*w))/2)
    for multiplier in [2,1]:
        eta=multiplier*mp.atanh(b)
        v=mp.tanh(eta)
        dt=L/v
        tau=dt/mp.cosh(eta)
        assert abs(tau-L/mp.sinh(eta))<mp.mpf('1e-49')
        assert abs(dt**2-L**2-tau**2)<mp.mpf('1e-48')
        if name=='wall' and multiplier==2:
            assert abs(tau-pi*(1/b**2-1))<mp.mpf('1e-49')
        out('rapidity multiplier',multiplier,'speed, dt, tau',v,dt,tau)
        for laps in (1,98):
            total=laps*tau
            q=(total-98*w)/(2*pi)
            assert abs(q-mp.nint(q))>mp.mpf('1e-8')
            out('laps',laps,'p+, ray mismatch in turns, fitted rate (zero wraps)',(1-mp.sin(total))/2,abs(q-mp.nint(q)),98*w/total)
print('OK')
# Post hoc: subtract the isometric clock at fixed L; also rescale L with beta.
b0=mp.log(3)/2
for b in (mp.mpf('.5494056410'),bs):
    w=2*pi*(1/mp.sqrt(3)-mp.exp(-b))
    for scale in (False,True):
        def clock(z):
            return (2*pi/z if scale else L)/mp.sinh(2*mp.atanh(z))
        delta=clock(b0)-clock(b)
        slope=(2*pi/b0**3 if scale else L*(1+1/b0**2)/2)
        out('beta, rescale, positive difference, ratio Omega, slope ratio',b,int(scale),delta,delta/w,slope/(2*pi/mp.sqrt(3)))
        assert delta> w
