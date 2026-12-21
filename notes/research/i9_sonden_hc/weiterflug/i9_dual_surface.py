"""Local I9 exploration at 32a6bf22. From root: python -B notes/research/i9_sonden_hc/weiterflug/i9_dual_surface.py"""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
 from i9_wall_exchange import *
 from hc_halo import B as hc
 from i9_halo_frame import G
C16=s.diag(*([1]*8+[-1]*8))
assert L==hc*C16
for name,S0,ds,gs in [('B',hc,-1,-1),('C16',C16,1,-1),('L',L,-1,1)]:
 assert S0*D*S0.T==ds*D and S0*G*S0.T==gs*G
 assert S0*U*S0.T==(U if gs==1 else U.T)
 print(name,ds,gs,'T defect ranks (+,-)',(S0*T*S0.T-T).rank(),(S0*T*S0.T+T).rank())
assert (L*T*L.T-T).rank()==12 and (L*T*L.T+T).rank()==16
ell=E.T*L*E
ellK=K.T*L*K
assert L*E==E*ell and ell*ell==-s.eye(4) and ell*u==u*ell and ell*d==-d*ell
for A0 in [a,b]:
 assert A0*L==-ellK*A0
chi=(out[:,1]+out[:,2])/s.sqrt(2)
assert chi==k(s.eye(2),ellK)*g
M=k(s.eye(4),ell)
assert H*M==M*H
assert M*N==bell(v1,w2)/s.sqrt(2)+bell(v2,w1)/s.sqrt(2)
dual=M*N
assert odd*dual==s.zeros(16,1) and R*dual==s.zeros(16,1)
assert expect(dual,H)==s.S.Half and dual.reshape(4,4).rank()==4
check(Cp.H*chi-(c*c+h*h)*dual/4)
assert (k(f,f).T*N)[0]==s.S.Half
q=k(f,ell*f)
assert d*f==f and d*ell*f==-ell*f
assert (q.T*dual)[0]==s.S.Half
check(Cp*q-(c*c+h*h)*chi/8)
check(Cm*q-(c*c+h*h)*t/8)
check(g.T*Cp*q)
plus=(s.eye(2)[:,0]+s.eye(2)[:,1])/s.sqrt(2)
minus=(s.eye(2)[:,0]-s.eye(2)[:,1])/s.sqrt(2)
check(X*q-(c*c+h*h)*k(plus,plus)/8)
check(Y*q+(c*c+h*h)*k(minus,minus)/8)
check((X*q).H*Y*q)
assert chi.reshape(2,2)*chi.reshape(2,2).T==s.eye(2)/2
print('paths orthogonal; fixed g dark; rotated chi stays selective at all phases')
print('same step H=-U tensor U: -1 weight 0, expectation +1/2, Schmidt rank 4')
# q is the actual product input. The readout mode and its correlation
# must not be identified with the bare incoming pair.
print('unfiltered q overlap with H:',expect(q,H))
assert expect(q,H)==-s.Rational(1,4)
print('PASS')
Y0=Cp.subs({c:1,h:0})
pairphase=k(phase,phase)
check(Cp*H*q-((c*c+h*h)*chi-s.sqrt(3)*(c*c-h*h)*g)/16)
check(Y0*H*pairphase*q-(c*c+h*h)*(chi-s.sqrt(3)*g)/16)
check(Cp*q-Y0*pairphase*q)
assert chi.dot(g)==0
for y0 in [Y0*q,Y0*H*q]:
 assert y0.dot(y0)==s.Rational(1,64)
 yy=8*y0.reshape(2,2)
 assert yy*yy.T==s.eye(2)/2
assert 64*(Y0*q).dot(Y0*H*q)==s.S.Half
print('normalized overlap: phase first 1/2, step first uniform phase profile sqrt(2/5)')
print('both phase-first conditional core states maximally entangled')
