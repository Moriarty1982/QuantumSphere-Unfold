from math import acos,atan,cos,exp,log,sqrt,tan,degrees,radians
import numpy as np
from qiskit.quantum_info import Statevector, Operator
b=.5494056410
t=acos(1/sqrt(3))
h=log(3)/2
print("iso, complement, rad",degrees(t),90-degrees(t),t)
for label,val in [('deg/100',degrees(t)/100),('cos',cos(t)),('H582 inverse',tan(t/2)),('depth',h)]:
    print(label,val,'b-value',b-val,'k527 full / without H102',(val-.549277)/.000062,(val-.549432)/.000182)
print("H582 angle, offset",degrees(2*atan(b)),degrees(2*atan(b)-t))
print("log inverse, offset, arcsec",degrees(acos(exp(-b))),degrees(acos(exp(-b))-t),3600*degrees(acos(exp(-b))-t))
print('K proxy',1-exp(-2*b),'delta',1/3-exp(-2*b))
X=Operator.from_label('X')
Z=Operator.from_label('Z')
def ray(a):
    return Statevector([np.cos(radians(a)),np.sin(radians(a))])
def line(a):
    return a%180
for r in range(3):
    a=60*r
    p,q=ray(a),ray(a-90)
    scores=[]
    for s in (1,-1):
        y=Statevector((p.data+s*q.data)/sqrt(2))
        scores.append(round(float(y.expectation_value(X).real),8))
        assert y.equiv(ray(a-s*45))
        assert y.evolve(Z).equiv(ray(-a+s*45))
    print('r, axes, bisectors, X',r,[a,line(a-90)],[line(a-45),line(a+45)],scores)
    assert np.allclose(scores,[-1,1] if r==0 else [.5,-.5])
for d in [15,15-degrees(.0395773)]:
    print('delta, m=-1,0,+1 relative rays',d,[line(-6*m*d) for m in (-1,0,1)])
    print('r=0 bisectors with m=0',[[line(-3*m*d+j) for j in (0,90)] for m in (-1,1)])
