import math,numpy as np
from math import log,atanh,tanh
def calc(t,N=600,detail=False):
 u=atanh(t); v=tanh(3*u)
 K=np.array([1.]);D=K.copy()
 def step(A,p):
  return np.r_[0.,A]*p+np.r_[A,0.]*(1-p)
 def lc(x):return np.logaddexp(x,-x)-log(2)
 h=[]; alive=[]; 
 for n in range(1,N+1):
  K=step(K,(1+v)/2);D=step(D,(1+t)/2)
  x=abs(np.arange(-n,n+1,2))*u
  ell=lc(3*x)-lc(x)-n*log(1+4*math.sinh(u)**2)-log(7)
  kill=ell>0
  pp=(K[kill].sum()+7*D[kill].sum())/8
  if pp: h.append((n,pp))
  K[kill]=0;D[kill]=0
  if n in [10,20,50,100,200,600]:alive.append((n,1-(K.sum()+7*D.sum())/8,K.sum()/4))
 prob=sum(p for n,p in h)
 if detail:print('early',h[:6],'bounds',alive)
 print('t %.12f n %d P %.12f rem %.2g mean %.8f'%(t,h[0][0],prob,K.sum()/4,sum(n*p for n,p in h)/prob))

 return h[0][0],prob
b=.549405641
for x in [b,.549306144334,.549417509081]:
 for d in [2*atanh(x),2*atanh(x)/3]:
  calc(tanh(d),N=1000,detail=x==b)
for t in [.5,.8]:calc(t,N=1000)

from fractions import Fraction as F

from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
import numpy as np
for t in [F(1,2),F('0.549405641'),F(1,3)]:
 v=(3*t+t**3)/(1+3*t**2)
 def triple(t):
  p=(1+t)/2
  return p.numerator,p.denominator-p.numerator,p.denominator
 a,b,c=triple(v);d,e,f=triple(t)
 l=0;m=1;N=250;pk=pd=0;events=[]
 for n in range(1,N+1):
  j=n-l
  k=(a**j*b**l+a**l*b**j)
  h=(d**j*e**l+d**l*e**j)
  pk*=c;pd*=f
  if k*f**n>7*h*c**n:
   pk+=m*k;pd+=m*h
   events.append((n,m))
   l+=1
  # update live counts by dynamic programming
  if n==1: counts=[1]
  counts=[x+y for x,y in zip(counts+[0],[0]+counts)]
  if events and events[-1][0]==n:counts[l-1]=counts[n-l+1]=0
  m=counts[l]
 p=(F(pk,c**N)+7*F(pd,f**N))/8
 tail=(1-F(pk,c**N))/4
 print(t,events[:3],float(p),float(tail))
 def dist(t):
  qc=QuantumCircuit(10);qc.h(0)
  alpha=np.arccos(float(t))
  for j in range(1,10):
   qc.ry(alpha,j);qc.cry(np.pi-2*alpha,0,j)
  return Statevector.from_instruction(qc).probabilities().reshape(-1,2).sum(axis=1)
 K,D=dist(v),dist(-t)
 first=np.zeros(10)
 for i in range(512):
  for j in range(1,10):
   mask=slice(i%(2**j),None,2**j)
   if K[mask].sum()>7*D[mask].sum():
    first[j]+=(K[i]+7*D[i])/8;break
 print('qiskit',first)
 n0,prob=calc(float(t))
 assert events[0][0]==n0==np.argmax(first)
 assert float(p)-1e-12<=prob<=float(p+tail)+1e-12

# Repeated + outcome, normalized only at the end.
for divisor,expected in [(1,25),(3,7)]:
 u=2*atanh(.549405641)/divisor
 weights=[]
 for a in [3*u,-u]:
  qc=QuantumCircuit(2)
  angle=np.arccos(np.tanh(a))
  qc.ry(angle,1);qc.cry(np.pi-2*angle,0,1)
  h=QuantumCircuit(2);h.h(0);v=Statevector.from_instruction(h)
  probs=[]
  for n in range(25):
   z=v.evolve(qc).data.copy();z[2:]=0;v=Statevector(z);probs.append(np.vdot(z,z).real)
  weights.append(np.array(probs))
 K,D=weights;w=K/(K+7*D);j=np.where(w>.5)[0][0]
 assert j+1==expected==calc(tanh(u))[0]
 print('M step',divisor,j+1,w[j-1:j+1])
print('PASS')

# All-alike records maximize the likelihood ratio at fixed n.
import sympy as s
t=s.symbols('t')
for n in range(6,10):
 poly=s.Poly((1+t)**(3*n)+(1-t)**(3*n)-7*(1+3*t*t)**n*((1+t)**n+(1-t)**n),t)
 roots=[(float(a),float(b)) for (a,b),m in poly.intervals(eps=s.Rational(1,10**11)) if 0<a<1]
 assert len(roots)==(0 if n==6 else 2)
 print(n,roots)
