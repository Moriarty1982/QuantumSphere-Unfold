"""I9 local exploration. Run from root with python -B notes/research/i9_sonden_hc/weiterflug/i9_normal_hc.py."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from i9_hc_switch import m0,m1,A,C,T,D,K,L,G,B,I,s
Z=K*K.T
outside=s.diag(*([0,0,0,1,1,1,1,1]*2))
ell=K.T*L*K
assert outside*L==L*outside and outside*B==B*outside
assert L*K==K*ell
for H in [A,C]:
    # These conditions persist under the wall frame, which commutes with L and outside.
    W=(I-Z)*H*K
    assert outside*W==s.zeros(16,2) and L*W==-W*ell
def S(theta):
    return ((I-Z)*(I*s.cos(theta/2)+L*s.sin(theta/2))+
            Z*(I*s.cos(3*theta/2)-L*s.sin(3*theta/2)))
def conj(U,H):return U*H*U.T
om,kap,r=s.symbols('om kap r',real=True)
parities=[(B,[-1,-1,-1,-1]),(L,[1,-1,1,-1])]
for P,signs in parities:
    for H in [A,C]:
        for op,sign in zip([L,H,G,D],signs):
            assert conj(P,op)==sign*op
        M=s.I*om*L+kap*H-r*G
        assert -conj(B,M)==M
        assert conj(L,M-2*kap*H)==M
    print('B' if P==B else 'L','signs for L,h,G,D',signs)
    for sign in [1,-1]:
        diff=conj(P,T)-sign*T
        block=diff*K
        leak=(I-Z)*block
        print('T compare to sign',sign,'rank',diff.rank(),'core input squared',block.T*block,'shell part',leak.T*leak)
        assert leak.rank()==2
        out=outside*leak
        if P==L and sign==-1:
            assert L*leak==leak*ell and leak.T*leak==8*s.eye(2)
            print('nonzero L-linear block, orthogonal to the wall block')
        else:
            assert out.T*out==(20 if P==B else 40)*s.eye(2)
            print('outside wall directions',out.T*out)
        for mat in [m0,m1]:
            # Projection on shell x core. A phase shift cannot produce this component.
            assert (leak*mat*K.T).rank()==2
            assert (K*mat*leak.T).rank()==2
assert A!=-C and (A-C).rank()==16
# Reflection at fixed transverse n, even pulse, physical field frame, Delta=pi/2.
delta=s.pi/2
Bd=S(delta)*B
assert Bd*Bd==I
assert conj(Bd,D)==-L*D
assert K.T*conj(Bd,T)*K==-K.T*T*K
for sign in [1,-1]:
    defct=(I-Z)*(conj(Bd,T)-sign*T)*K
    print('centered B, shell Gram sign',sign,s.simplify(defct.T*defct))
    assert defct.rank()==2
    print('centered B outside wall',s.simplify(defct.T*outside*defct))
for H in [A,C]:
    M=s.I*L+s.sqrt(8)*H
    assert M+M.H!=s.zeros(16)
    assert conj(Bd,M)==-conj(S(delta),M)
    # Opposite direction, angle 0 at entry for mirrored profile, versus Delta at exit.
    assert -conj(Bd,M)==conj(S(delta),M)
    print('end wall ranks B alone, centered B', (conj(S(delta),M)+conj(B,M)).rank(),(conj(S(delta),M)+conj(Bd,M)).rank())
# All offsets in the wall frame. The two projections tested below vanish on
# every wall block, including its rotated, conjugated and velocity-scaled forms.
F=(I-Z)*T*K
linear=(F-L*F*ell)/2
remote=outside*F
assert linear.T*linear==2*s.eye(2) and remote.T*remote==10*s.eye(2)
assert L*linear==linear*ell and L*remote==-remote*ell
assert outside*linear==s.zeros(16,2)
assert L*G==G*L and Z*G==G*Z and outside*G==G*outside
assert G*(I-Z)==L*(I-Z)/2 and G*K==-3*K*ell/2
assert L*L==-I and B*L==-L*B
assert K*K.T*B==B*K*K.T
for P,phases,possible in [(B,(s.pi/2,-s.pi/2),(-s.pi/2,s.pi/2)),
                          (L,(0,s.pi),(s.pi,0))]:
    # Rotation phases for the two blocks after P and before S(delta).
    for X,a in zip((linear,remote),phases):
        assert P*X*(K.T*P.T*K)==(I*s.cos(a)+L*s.sin(a))*X
    for sign,theta in zip([1,-1],possible):
        # The remote block fixes theta modulo 2*pi. The linear part then tests equality.
        diff=(I-Z)*(conj(S(theta)*P,T)-sign*T)*K
        assert s.simplify(outside*diff)==s.zeros(16,2)
        residual=(diff-L*diff*ell)/2
        gram=s.simplify(residual.T*residual)
        expected=4 if P==B else (0 if sign==1 else 8)
        assert gram==expected*s.eye(2)
        print('after matching remote block', 'B' if P==B else 'L',
              'T sign',sign,'offset',theta,'linear residual Gram',gram)
assert D*L==-L*D and Z*D==s.zeros(16)
assert S(s.pi)==L and S(3*s.pi)==-L
assert conj(S(s.pi)*B,T)!=T and S(s.pi)*L==-I
print('PASS')
