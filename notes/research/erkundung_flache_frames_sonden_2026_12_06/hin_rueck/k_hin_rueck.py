# Erkundung (ohne Vorab-Notiz, nach Punkt 83): Hin- und Rückdrehung W_B, dann W_B⁻¹ an den ersten zwei Nullstellen von J.
import os, numpy as np
from multiprocessing import Pool
from collections import Counter
_ME_85=os.path.abspath(__file__)
base=os.path.join(os.path.dirname(os.path.dirname(_ME_85)),'familie_sab','k_familie.py')
src=open(base).read().rsplit('if __name__=="__main__":',1)[0]
__file__=base; exec(src); __file__=_ME_85; _me=_ME_85; MYDIR=os.path.dirname(_ME_85); lines.clear()
def run_log(u,flip=(),tend=32.0,pure_after=None):
    """Lauf nach Regel; Takte in flip als W⁻¹. pure_after = n: ab Takt n ohne C (reine Drehung). Protokoll je Takt (t, k, m nach, J nach)."""
    fC,evC=make(Cp); t=T0_; out=[]
    while len(out)<60:
        if pure_after is not None and len(out)>=pure_after:
            s=next_zero(u)
            if s is None: return out,t
            u=np.cos(s)*u+np.sin(s)*(A0@u); t=t+s
        else:
            sol=solve_ivp(fC,(t,tend),u.ravel(),events=evC,rtol=1e-10,atol=1e-12,method="DOP853")
            if not sol.t_events[0].size: return out,tend
            t=float(sol.t_events[0][0]); u=sol.y_events[0][0].reshape(16,2)
        kk=max(ALL,key=lambda q:(JC(WK[q]@u,Cp),-q))
        u=(WKinv[kk] if (len(out)+1) in flip else WK[kk])@u
        out.append((t,kk,margin(u)[0],JC(u,Cp)))
    return out,t
def job(u):
    r={}
    for name,fl,pa in [('Regel',(),None),('Takt 2 als W⁻¹',(2,),None),('Takt 1 als W⁻¹',(1,),None),('Takt 2 als W⁻¹, ab Takt 1 ohne C',(2,),1),('Regel, ab Takt 1 ohne C',(),1)]:
        o,te=run_log(u,fl,32.0,pa); r[name]=o
    return fam(u), AB(u), r
if __name__=="__main__":
    U=[]
    for sd in [534,535,536]: U+=hitsC(sd,Cp)
    with Pool(4) as pool: R=pool.map(job,U)
    names=list(R[0][2].keys())
    for nm in names:
        n=np.array([len(r[2][nm]) for r in R]); tl=np.array([r[2][nm][-1][0] for r in R])
        k2=np.array([r[2][nm][1][1]==r[2][nm][0][1] for r in R if len(r[2][nm])>1])
        mp=[np.mean([x[2]>0 for x in [r[2][nm][j] for r in R if len(r[2][nm])>j]]) for j in range(4)]
        p(f"{nm}: Takte Median {np.median(n):.0f} (Verteilung {dict(sorted(Counter(n).items()))}), letzter Takt t Median {np.median(tl):.2f}; Takt 2 = k von Takt 1: {k2.mean():.2f}; m > 0 nach Takt 1–4: "+" / ".join(f'{x:.2f}' for x in mp))
    # nach Bahn
    p(""); p("Takt 2 als W⁻¹ je Bahn: Muster")
    orbit=lambda A_,B_: 'S=−1' if S[A_,B_]<0 else ('CD' if (A_^B_)==8 else 'S=+1')
    for o in ['S=−1','CD','S=+1']:
        c=Counter(typ([x[1] for x in r[2]['Takt 2 als W⁻¹']]) for r in R if orbit(*r[1])==o)
        p(f"  {o}: "+", ".join(f"{a} {b}" for a,b in c.most_common(5)))
    # Zustand nach W_B, Drehung, W_B⁻¹ gegen ungestörten Lauf
    p(""); p("Vergleich: Zustand nach Takt 2 (W_B, Drehung s, W_B⁻¹) gegen ohne beide Takte (nur Drehung), reines S-Modell ab Takt 1:")
    ov=[]; ss=[]
    for u in U[:126]:
        fC,evC=make(Cp); sol=solve_ivp(fC,(T0_,32.0),u.ravel(),events=evC,rtol=1e-10,atol=1e-12,method="DOP853")
        t1=float(sol.t_events[0][0]); u1=sol.y_events[0][0].reshape(16,2)
        k=max(ALL,key=lambda q:(JC(WK[q]@u1,Cp),-q)); v=WK[k]@u1; s=next_zero(v); ss.append(s)
        a=WKinv[k]@(np.cos(s)*v+np.sin(s)*(A0@v)); b=np.cos(s)*u1+np.sin(s)*(A0@u1)
        ov.append(abs(np.vdot(a.ravel(),b.ravel()))/np.linalg.norm(a)/np.linalg.norm(b))
    p(f"  |⟨a|b⟩| Median {np.median(ov):.4f} (Spanne {min(ov):.4f}–{max(ov):.4f}); s Median {np.median(ss):.3f}")
    open(os.path.join(MYDIR,'k_hin_rueck_out.txt'),'w').write("\n".join(lines)+"\n")
