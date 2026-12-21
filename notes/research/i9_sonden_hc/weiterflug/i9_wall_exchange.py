"""I9 local exploration at 32a6bf22. From root: python -B notes/research/i9_sonden_hc/weiterflug/i9_wall_exchange.py"""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
 from i9_hc_parity import *
c,h=s.symbols('c h',real=True)
phase=c*s.eye(4)+s.I*h*d
A=a*E*phase;B=b*E*phase
X=k(A,B);Y=k(B,A)
Cp=(X+Y)/s.sqrt(2);Cm=(X-Y)/s.sqrt(2)
P=(light+rotated)/s.sqrt(2);N=(light-rotated)/s.sqrt(2)
H=-k(u,u)
R=(e-H+H**2)/3
out=s.eye(4)
g=(out[:,0]-out[:,3])/s.sqrt(2)
t=(out[:,0]+out[:,3])/s.sqrt(2)
m=(out[:,1]-out[:,2])/s.sqrt(2)
J=(bell(v1,w1)-bell(v2,w2))/s.sqrt(2)
z=(c*c-h*h)/4
def check(M):assert M.applyfunc(s.expand)==s.zeros(*M.shape)
check(Cp*sym*odd+z*g*N.T-s.I*2*c*h/4*t*J.T)
check(Cm*sym*odd-z*m*P.T)
check(Cp*sym*odd*R)
check(Cp*k(f,f)+(c+s.I*h)**2*g/8)
assert R*N==s.zeros(16,1) and R*P==P
assert s.simplify(expect(N,H))==s.S.Half
for state in [N,P]:
 assert state.reshape(4,4).rank()==4
 assert state.reshape(4,4)*state.reshape(4,4).H==s.eye(4)/4
for contact in [k(A,A),k(B,B)]:
 check((contact*light).H*contact*rotated)
for contact in [X,Y]:
 check((contact*light).H*contact*rotated)
 check((contact*P).H*contact*P-(contact*N).H*contact*N)
assert (X*k(f,f)).reshape(2,2).det().expand()==0
assert g.reshape(2,2)*g.reshape(2,2).H==s.eye(2)/2
print('single contacts give product from f x f; symmetric coherent sum gives core Bell')
print('symmetric odd inputs: K+ = -cos(2x)/4 |g><N| + i sin(2x)/4 |t><J|')
print('K- = cos(2x)/4 |m><P|')
# Reverse map without input parity restriction.
diag=sum((k(v,v) for v in [v1,v2,w1,w2]),s.zeros(16,1))/2
assert R*diag==diag
check(Cp.H*g+z*N-s.I*2*c*h/4*diag)
x=s.symbols('x',real=True)
assert s.integrate(s.cos(2*x)**2,(x,0,s.pi))/s.pi==s.S.Half
print('reverse coupling from g: -cos(2x) N + i sin(2x) diag, scaled by 1/4')
print('mean reverse -1 weight without parity filter 1/2, with odd filter 0')
print('PASS')

l,r=s.symbols('l r',real=True)
P2=l*s.eye(4)+s.I*r*d
Cp2=(k(a*E*phase,b*E*P2)+k(b*E*phase,a*E*P2))/s.sqrt(2)
check(Cp2.H*g+(c*l-h*r)*N/4-s.I*(c*r+h*l)*diag/4)
print('general phases: sum x+y, exact N for y=-x with fixed arm phases')
print('all checks passed')
Hopp=-k(u,u.T)
assert Hopp*N==-N and (N.T*k(u,u)*N)[0]==-s.S.Half
print('opposite H571 steps put N entirely at -1; same signed steps give +1/2 for H=-U times U')
