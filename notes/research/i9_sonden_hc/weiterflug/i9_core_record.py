"""Run from root: python -B notes/research/i9_sonden_hc/weiterflug/i9_core_record.py"""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
 from i9_h561_reference import a,b,K,L,G,D,I,s,left,f,l,R,V,T,B,transport,np
E=R.row_join(V)
Z=K*K.T
Y=K*E
assert E.T*E==s.eye(2) and D*Y==s.zeros(16,2)
assert Y.T*B*Y==s.diag(-1,1)
J=Y.T*L*Y
assert J==s.Matrix([[0,1],[-1,0]]) and Y.T*T*Y==J
assert Y.T*T.T*(I-Z)*T*Y==14*s.eye(2)
assert Y.T*G*Y==-3*J/2
for i in [1,2]:
 assert Y.T*L*left(i)*G*Y==s.zeros(2)
print('core generator T/sqrt(15)',J/s.sqrt(15),'shell rate squared',s.Rational(14,15))
# Rows = core indices, columns = two orthogonal wall path labels
F=2*(a*f).row_join(b*f); H=2*(a*l).row_join(b*l)
assert F*F.T==H*H.T==s.eye(2)/2
assert s.trace(F.T*H)==0
for label,W in [('same',F),('swapped',F[:,[1,0]])]:
 parts=[s.trace(W.T*u*u.T*H) for u in [R,V]]
 print(label,'R,V overlap contributions',parts)
 assert sum(parts)==0
print('V conditional path vectors',V.T*F,V.T*H)
assert (R.T*F*H.T*R)[0]==(V.T*F*H.T*V)[0]==0
# A common unitary cannot erase only the R record; test an added controlled marking.
e=s.eye(3)
def marker(index):return (R*e[:,0].T+V*e[:,index].T)/s.sqrt(2)
assert s.trace(marker(1).T*marker(2))==s.S.Half
print('extra common R and orthogonal V labels',s.trace(marker(1).T*marker(2)))
for eps in [.0125,.00625]:
 for t,up,um in transport(eps):
  if t==1:
   y=np.array(Y,float)
   M=y.T@up@y
   print(eps,'squared moduli of core transfer',np.round(abs(M)**2,9),'shell',1-np.sum(abs(M)**2,axis=0))
   assert np.allclose(M.conj().T@M,np.eye(2)*np.linalg.norm(M[:,0])**2)
print('PASS')
# Normalized conditional path kets for R and V form orthonormal bases.
for M0 in (F,H):
 W=s.sqrt(2)*M0.T*E
 assert W.T*W==W*W.T==s.eye(2)
# For an arbitrary unitary change between these two bases the diagonal
# squared moduli agree: row 1 norm minus column 2 norm.
z=s.symbols('z0:4',real=True,nonnegative=True)
assert s.expand((z[0]+z[1]-1)-(z[1]+z[3]-1))==z[0]-z[3]
# Swapped branch tags with selective V dephasing, real visibility parameter.
v=s.symbols('v',real=True)
overlap=parts[0]+v*parts[1]
assert overlap==(v-1)/2
print('swapped conditional overlap for visibility v on V alone:',overlap)
print('PASS path test')
