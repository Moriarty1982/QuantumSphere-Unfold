# Nachtrag: Zerlegung Δm = m(W_B) − m(W_B⁻¹) am zweiten Takt in X-Teil und Wurzel-Teil (b, c, Y), Original gegen gespiegelte Phase.
import os, numpy as np
_ME_PC=os.path.abspath(__file__)
src=open(os.path.join(os.path.dirname(_ME_PC),'k_phase.py')).read().rsplit('if __name__=="__main__":',1)[0]
__file__=os.path.join(os.path.dirname(_ME_PC),'k_phase.py'); exec(src); __file__=_ME_PC; _me=_ME_PC; MYDIR=os.path.dirname(_ME_PC); lines.clear()
def parts(u):
    fC,evC=make(Cp); sol=solve_ivp(fC,(T0_,32.0),u.ravel(),events=evC,rtol=1e-10,atol=1e-12,method="DOP853")
    if not sol.t_events[0].size: return None
    u1=sol.y_events[0][0].reshape(16,2); k=max(ALL,key=lambda q:(JC(WK[q]@u1,Cp),-q)); kb=POS[k]
    v=WK[k]@u1; s=next_zero(v)
    if s is None: return None
    x=np.cos(s)*v+np.sin(s)*(A0@v); w=WK[k]@x
    P=np.zeros_like(w); P[[0,kb]]=w[[0,kb]]; Q=w-P
    X=2*np.real(np.trace((A0@P).conj().T@Cp@(A0@Q))); Y=np.real(np.trace(P.conj().T@Cp@A0@Q)+np.trace(Q.conj().T@Cp@A0@P))
    a0=(JC(Q,Cp)+JC(P,Cp)+JC(A0@Q,Cp)+JC(A0@P,Cp))/2; b0=(JC(Q,Cp)+JC(P,Cp)-JC(A0@Q,Cp)-JC(A0@P,Cp))/2
    c0=np.real(np.trace(P.conj().T@Cp@A0@P)+np.trace(Q.conj().T@Cp@A0@Q))
    mp=a0+X/2-np.hypot(b0-X/2,c0+Y); mm=a0-X/2-np.hypot(b0+X/2,c0-Y)
    mp0=a0+X/2-np.hypot(b0-X/2,c0); mm0=a0-X/2-np.hypot(b0+X/2,c0)
    return dict(X=X,Y=Y,a0=a0,b0=b0,c0=c0,dm=mp-mm,droot=X-(mp-mm),dmY0=mp0-mm0,mp=mp,mm=mm,mchk=abs(mp-margin(w)[0]))
U=[]
for sd in [534,535,536]: U+=hitsC(sd,Cp)
for mode,lab in [('orig','Original (Treffer, cos φ < 0)'),('cos','gespiegelt cos φ → −cos φ')]:
    R=[]
    for u in U:
        A_,B_=AB(u); o='S=−1' if S[A_,B_]<0 else ('CD' if (A_^B_)==8 else 'S=+1')
        r=parts(mirror(u,mode))
        if r: r['o']=o; R.append(r)
    p(f"\n=== {lab}, n = {len(R)}; Formel gegen margin: max {max(r['mchk'] for r in R):.1e} ===")
    p("  Δm = m(W_B) − m(W_B⁻¹) = X − [√((b₀−X/2)²+(c₀+Y)²) − √((b₀+X/2)²+(c₀−Y)²)]")
    for o in ['S=−1','CD','S=+1','alle']:
        v=[r for r in R if o=='alle' or r['o']==o]; g=lambda k: np.array([r[k] for r in v])
        p(f"  {o:5s} (n = {len(v)}): X {np.median(g('X')):+.4f}  Y {np.median(g('Y')):+.4f}  b₀ {np.median(g('b0')):+.4f}  c₀ {np.median(g('c0')):+.4f}  a₀ {np.median(g('a0')):+.4f}")
        p(f"        Δm Median {np.median(g('dm')):+.4f} (W_B besser: {np.mean(g('dm')>0):.2f});  Δm ohne Y {np.median(g('dmY0')):+.4f} (W_B besser: {np.mean(g('dmY0')>0):.2f});  Wurzel-Teil {np.median(g('droot')):+.4f}")
        p(f"        sign(Δm) = −sign(X): {np.mean(np.sign(g('dm'))==-np.sign(g('X'))):.2f};  sign(Δm) = sign(Y·c₀): {np.mean(np.sign(g('dm'))==np.sign(g('Y')*g('c0'))):.2f}")
open(os.path.join(MYDIR,'k_phase_c_out.txt'),'w').write("\n".join(lines)+"\n")
# Hauptterm −(7/15)Re(P₀*Q₈) und Rest, gleiche Rechnung (reines S nach Takt 1, Takt 2 = gleiches k)
Cb=(Cp-A0@Cp@A0)/2
p("\nHauptterm 4·C̄[0,8]·Re(P₀*Q₈) (Spalte 2) und Rest X − Hauptterm:")
for mode in ['orig','cos']:
    D=[]
    for u in U:
        w0=mirror(u,mode); A_,B_=AB(u); o='S=−1' if S[A_,B_]<0 else ('CD' if (A_^B_)==8 else 'S=+1')
        fC,evC=make(Cp); sol=solve_ivp(fC,(T0_,32.0),w0.ravel(),events=evC,rtol=1e-10,atol=1e-12,method="DOP853")
        if not sol.t_events[0].size: continue
        u1=sol.y_events[0][0].reshape(16,2); t1=sol.t_events[0][0]; k=max(ALL,key=lambda q:(JC(WK[q]@u1,Cp),-q)); kb=POS[k]
        v=WK[k]@u1; s=next_zero(v)
        if s is None: continue
        x=np.cos(s)*v+np.sin(s)*(A0@v); w=WK[k]@x; P=np.zeros_like(w); P[[0,kb]]=w[[0,kb]]; Q=w-P
        X=4*np.real(np.trace(P.conj().T@Cb@Q)); dom=4*Cb[0,8]*np.real(np.conj(w[0,1])*w[8,1])
        D.append((o,X,dom,X-dom,t1,kb==B_))
    for o in ['S=−1','CD','S=+1']:
        a=np.array([d[1:] for d in D if d[0]==o],float)
        p(f"  {mode:4s} {o:5s}: t₁ Median {np.median(a[:,3]):.2f}, Takt-Ebene = B {a[:,4].mean():.2f}; Hauptterm {np.median(a[:,1]):+.4f} (< 0: {(a[:,1]<0).mean():.2f}); Rest {np.median(a[:,2]):+.4f} (< 0: {(a[:,2]<0).mean():.2f}); X < 0: {(a[:,0]<0).mean():.2f}")
open(os.path.join(MYDIR,'k_phase_c_out.txt'),'w').write("\n".join(lines)+"\n")
