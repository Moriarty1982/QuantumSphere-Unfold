# Erkundung (nach Punkt 86): Gegenprobe mit gespiegelter Startphase cos φ → −cos φ (u₈ → −conj(u₈)).
import os, numpy as np
from multiprocessing import Pool
from collections import Counter
_ME_P=os.path.abspath(__file__)
base=os.path.join(os.path.dirname(os.path.dirname(_ME_P)),'hin_rueck','k_hin_rueck.py')
src=open(base).read().rsplit('if __name__=="__main__":',1)[0]
__file__=base; exec(src); __file__=_ME_P; _me=_ME_P; MYDIR=os.path.dirname(_ME_P); lines.clear()
Cb=(Cp-A0@Cp@A0)/2
def mirror(u,mode):
    w=u.copy()
    if mode=='cos': w[8,1]=-np.conj(u[8,1])      # cos φ → −cos φ, sin φ bleibt
    elif mode=='pi': w[8,1]=-u[8,1]              # φ → φ + π
    return w
def Xsign(u):
    fC,evC=make(Cp); sol=solve_ivp(fC,(T0_,32.0),u.ravel(),events=evC,rtol=1e-10,atol=1e-12,method="DOP853")
    if not sol.t_events[0].size: return None
    u1=sol.y_events[0][0].reshape(16,2); k=max(ALL,key=lambda q:(JC(WK[q]@u1,Cp),-q)); kb=POS[k]
    v=WK[k]@u1; s=next_zero(v)
    if s is None: return None
    x=np.cos(s)*v+np.sin(s)*(A0@v); w=WK[k]@x
    P=np.zeros_like(w); P[[0,kb]]=w[[0,kb]]; Q=w-P
    return 4*np.real(np.trace(P.conj().T@Cb@Q)), np.real(np.conj(u[AB(u)[1],1])*u[8,1])
def job(a):
    u,mode=a; w=mirror(u,mode); A_,B_=AB(u)
    o='S=−1' if S[A_,B_]<0 else ('CD' if (A_^B_)==8 else 'S=+1')
    J,Jd,Jdd=jets(M0,Cp,w); ok=crit(J,Jd,Jdd)[0]
    r={'o':o,'crit':ok,'Jd':Jd,'X':Xsign(w)}
    for nm,fl in [('W',()),('Winv',(2,))]:
        out,te=run_log(w,fl,32.0,None); r[nm]=(len(out),out[1][2]>0 if len(out)>1 else False, te>=32.0-1e-9)
    return r
if __name__=="__main__":
    U=[]
    for sd in [534,535,536]: U+=hitsC(sd,Cp)
    for mode in ['orig','cos','pi']:
        with Pool(4) as pool: R=pool.map(job,[(u,mode) for u in U])
        p(f"\n=== Startphase {mode} ({'Original, Treffer' if mode=='orig' else ('cos φ → −cos φ' if mode=='cos' else 'φ → φ + π')}), n = {len(R)} ===")
        p(f"  Startauswahl (J>0, H>0, beschl.) erfüllt: {np.mean([r['crit'] for r in R]):.2f}; J′(T₀) > 0: {np.mean([r['Jd']>0 for r in R]):.2f}")
        for o in ['S=−1','CD','S=+1','alle']:
            v=[r for r in R if o=='alle' or r['o']==o]; xs=[r['X'][0] for r in v if r['X'] is not None]
            p(f"  {o:5s} (n = {len(v)}): X Median {np.median(xs):+.4f}, X < 0: {np.mean(np.array(xs)<0):.2f} (n_X = {len(xs)})")
            for nm,lab in [('W','Takt 2 = W_B (Regel)'),('Winv','Takt 2 = W_B⁻¹')]:
                p(f"        {lab:22s}: m > 0 nach Takt 2 {np.mean([r[nm][1] for r in v]):.2f}; J > 0 bis 32 {np.mean([r[nm][2] for r in v]):.2f}; Takte Median {np.median([r[nm][0] for r in v]):.0f}")
    open(os.path.join(MYDIR,'k_phase_out.txt'),'w').write("\n".join(lines)+"\n")
