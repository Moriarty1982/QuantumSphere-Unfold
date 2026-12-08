# Nachtrag: Takt 2 als W_B oder W_B⁻¹ = W_B·H_S. Vor dem Takt wird nur der Anteil in der Ebene P = (e0, e_B) umgedreht (x_P → −x_P).
# Exakt: J nach dem Takt gleich; a, b, c ändern sich nur über Kreuzterme P–Q: a_ε = a₀ + ε X/2, b_ε = b₀ − ε X/2, c_ε = c₀ + ε Y.
import os, numpy as np
from collections import Counter
_ME_85=os.path.abspath(__file__)
src=open(os.path.join(os.path.dirname(_ME_85),'k_hin_rueck.py')).read().rsplit('if __name__=="__main__":',1)[0]
__file__=os.path.join(os.path.dirname(_ME_85),'k_hin_rueck.py'); exec(src); __file__=_ME_85; _me=_ME_85; MYDIR=os.path.dirname(_ME_85); lines.clear()
def split(v,B_):
    P=np.zeros_like(v); P[[0,B_]]=v[[0,B_]]; return P, v-P
def XY(w):
    """w = Zustand direkt nach Takt 2 bei ε = +1 (W_B); P-Anteil von w nach dem Takt: Ebene (e0,e_B) wieder."""
    return None
rows=[]
for u in [x for sd in [534,535,536] for x in hitsC(sd,Cp)]:
    A_,B_=AB(u); o='S=−1' if S[A_,B_]<0 else ('CD' if (A_^B_)==8 else 'S=+1')
    fC,evC=make(Cp); sol=solve_ivp(fC,(T0_,32.0),u.ravel(),events=evC,rtol=1e-10,atol=1e-12,method="DOP853")
    u1=sol.y_events[0][0].reshape(16,2); k=max(ALL,key=lambda q:(JC(WK[q]@u1,Cp),-q)); v=WK[k]@u1; s=next_zero(v)
    x=np.cos(s)*v+np.sin(s)*(A0@v); kb=POS[k]
    wp=WK[k]@x; wm=WKinv[k]@x                     # nach Takt 2: ε = +1 (W_B, KK = H_S) bzw. ε = −1 (W_B⁻¹)
    P,Q=split(wp,kb)                               # wm = −P + Q (Anteil in der Ebene umgedreht)
    ok=np.allclose(wm,-P+Q)
    Jp,Jm=JC(wp,Cp),JC(wm,Cp)
    X=2*np.real(np.trace((A0@P).conj().T@Cp@(A0@Q)))   # Kreuzterm in J(A w)
    X0=2*np.real(np.trace(P.conj().T@Cp@Q))             # Kreuzterm in J(w)
    Y=np.real(np.trace(P.conj().T@Cp@A0@Q)+np.trace(Q.conj().T@Cp@A0@P))
    a0=(JC(Q,Cp)+JC(P,Cp)+JC(A0@Q,Cp)+JC(A0@P,Cp))/2; b0=(JC(Q,Cp)+JC(P,Cp)-JC(A0@Q,Cp)-JC(A0@P,Cp))/2
    c0=np.real(np.trace(P.conj().T@Cp@A0@P)+np.trace(Q.conj().T@Cp@A0@Q))
    mp=margin(wp)[0]; mm=margin(wm)[0]
    mp2=a0+X/2+X0/2-np.hypot(b0+X0/2-X/2,c0+Y); mm2=a0-X/2-X0/2-np.hypot(b0-X0/2+X/2,c0-Y)
    rows.append((o,ok,Jp,Jm,X0,X,Y,mp,mm,mp2,mm2,a0,np.hypot(b0,c0)))
R=rows
p(f"W_B⁻¹ x = −P + Q mit W_B x = P + Q (P in der Ebene (e0, e_B)): {all(r[1] for r in R)}; J nach Takt gleich: max |ΔJ| {max(abs(r[2]-r[3]) for r in R):.1e}; Kreuzterm in J(w) X₀: max |X₀| {max(abs(r[4]) for r in R):.1e}")
p(f"Formel m_ε = a₀ + εX/2 − √((b₀ − εX/2)² + (c₀ + εY)²) gegen direkt: max Abweichung {max(max(abs(r[7]-r[9]),abs(r[8]-r[10])) for r in R):.1e}")
for o in ['S=−1','CD','S=+1']:
    v=np.array([r[5:9]+r[11:13] for r in R if r[0]==o])
    p(f"  {o} (n = {len(v)}): X Median {np.median(v[:,0]):+.4f}, Y Median {np.median(v[:,1]):+.4f}, a₀ {np.median(v[:,4]):.4f}, √(b₀²+c₀²) {np.median(v[:,5]):.4f} | m bei W_B (KK = H_S) > 0: {(v[:,2]>0).mean():.2f}, bei W_B⁻¹: {(v[:,3]>0).mean():.2f} | X < 0: {(v[:,0]<0).mean():.2f}")
open(os.path.join(MYDIR,'k_hin_rueck_c_out.txt'),'w').write("\n".join(lines)+"\n")
