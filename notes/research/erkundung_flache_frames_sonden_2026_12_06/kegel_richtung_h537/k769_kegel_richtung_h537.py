# H537 / k769: Regel R_dir — Richtung des zweiten Takts aus Startphase und Bahn. Blind: Saat 541 (Vorab_H537.md).
import os, sys, json, numpy as np
from multiprocessing import Pool
from collections import Counter
_ME_537=os.path.abspath(__file__)
base=os.path.join(os.path.dirname(os.path.dirname(_ME_537)),'gegenprobe_phase','k_phase.py')
src=open(base).read().rsplit('if __name__=="__main__":',1)[0]
__file__=base; exec(src); __file__=_ME_537; _me=_ME_537; MYDIR=os.path.dirname(_ME_537); lines.clear()
SEED=int(sys.argv[1]) if len(sys.argv)>1 else 541
def orbit(A_,B_): return 'S=−1' if S[A_,B_]<0 else ('CD' if (A_^B_)==8 else 'S=+1')
def run_dir(u,A_,B_,use_dir=True,tend=32.0):
    """Regel R_dir (use_dir) bzw. R* (H534). Rückgabe: Liste (t, k, inv, m nach, J nach), Endzeit, Vergleich am Takt 2 (m_W, m_Winv, k1==k2)."""
    cond12=(np.real(np.conj(u[B_,1])*u[8,1])<0) and ((A_^B_)!=8)
    fC,evC=make(Cp); t=T0_; out=[]; cmp2=None
    while len(out)<60:
        sol=solve_ivp(fC,(t,tend),u.ravel(),events=evC,rtol=1e-10,atol=1e-12,method="DOP853")
        if not sol.t_events[0].size: return out,tend,cmp2
        t=float(sol.t_events[0][0]); u=sol.y_events[0][0].reshape(16,2)
        kk=max(ALL,key=lambda q:(JC(WK[q]@u,Cp),-q)); inv=False
        if len(out)==1:
            same=(kk==out[0][1]); cmp2=(margin(WK[kk]@u)[0],margin(WKinv[kk]@u)[0],same)
            if use_dir and cond12 and same: inv=True
        u=(WKinv[kk] if inv else WK[kk])@u
        out.append((t,kk,inv,margin(u)[0],JC(u,Cp)))
        if JC(u,Cp)<=1e-12: return out,t,cmp2
    return out,t,cmp2
def job(a):
    u,A_,B_,setname=a
    r={'set':setname,'o':orbit(A_,B_)}
    for nm,ud in [('Rdir',True),('Rstar',False)]:
        out,te,cmp2=run_dir(u,A_,B_,ud)
        r[nm]=dict(n=len(out),m2=(out[1][3]>0) if len(out)>1 else False,hold=te>=32.0-1e-9 and (len(out)==0 or out[-1][4]>1e-12),
                   inv2=(out[1][2] if len(out)>1 else None),
                   nk=next((i+1 for i,x in enumerate(out) if x[3]>0),None))
        if nm=='Rstar': r['cmp2']=cmp2
    return r
if __name__=="__main__":
    T=hitsC(SEED,Cp)
    jobs=[(u,)+AB(u)+('T',) for u in T]+[(mirror(u,'cos'),)+AB(u)+('G',) for u in T]
    with Pool(4) as pool: R=pool.map(job,jobs)
    p(f"H537 / k769, Saat {SEED}: Treffer T = {len(T)}, gespiegelte Menge G = {len(T)}")
    TG=R; 
    def frac(v,key,sub): return np.mean([x[key][sub] for x in v]) if v else float('nan')
    K1=frac(TG,'Rdir','m2'); K2=frac(TG,'Rdir','hold')
    p(f"K1: R_dir m > 0 nach Takt 2 in T ∪ G: {K1:.3f} (Schwelle 0,75) ⇒ {'erfüllt' if K1>=0.75 else 'nicht erfüllt'}")
    p(f"K2: R_dir J > 0 bis 32 in T ∪ G: {K2:.3f} (Schwelle 0,95) ⇒ {'erfüllt' if K2>=0.95 else 'nicht erfüllt'}")
    TS=[x for x in R if x['set']=='T' and x['o']!='CD' and x['cmp2'] is not None and x['cmp2'][2]]
    K3a=np.mean([x['cmp2'][1]>x['cmp2'][0] for x in TS]) if TS else float('nan')
    GG=[x for x in R if x['set']=='G' and x['cmp2'] is not None]
    K3b=np.mean([x['cmp2'][0]>x['cmp2'][1] for x in GG]) if GG else float('nan')
    k3=(K3a>=0.90) and (K3b>=0.70)
    p(f"K3: T, S = ±1, gleiches k: m(W⁻¹) > m(W) {K3a:.3f} (n = {len(TS)}, Schwelle 0,90); G: m(Regel) > m(Umkehr) {K3b:.3f} (n = {len(GG)}, Schwelle 0,70) ⇒ {'erfüllt' if k3 else 'nicht erfüllt'}")
    nK=sum([K1>=0.75,K2>=0.95,k3])
    p(f"URTEIL (Regel): {['widerlegt','trägt teilweise','trägt teilweise','trägt'][nK]} ({nK} von 3)")
    p("\nNebenbefunde:")
    for s in ['T','G']:
        for o in ['S=−1','CD','S=+1']:
            v=[x for x in R if x['set']==s and x['o']==o]
            if not v: continue
            p(f"  {s} {o:5s} (n = {len(v)}): R_dir m>0 nach Takt 2 {frac(v,'Rdir','m2'):.2f}, hält {frac(v,'Rdir','hold'):.2f}, Takt 2 umgekehrt {np.mean([x['Rdir']['inv2']==True for x in v]):.2f}, Takte bis Kegel Median {np.median([x['Rdir']['nk'] or 99 for x in v]):.0f} | R*: m>0 nach Takt 2 {frac(v,'Rstar','m2'):.2f}, hält {frac(v,'Rstar','hold'):.2f}, bis Kegel Median {np.median([x['Rstar']['nk'] or 99 for x in v]):.0f}")
    p(f"  Bedingung (iii) gleiches k am Takt 2: T {np.mean([x['cmp2'][2] for x in R if x['set']=='T' and x['cmp2']]):.2f}, G {np.mean([x['cmp2'][2] for x in R if x['set']=='G' and x['cmp2']]):.2f}")
    open(os.path.join(MYDIR,f'k769_out_saat{SEED}.txt' if SEED!=541 else 'k769_out.txt'),'w').write("\n".join(lines)+"\n")
    json.dump([{k:v for k,v in x.items()} for x in R],open(os.path.join(MYDIR,f'k769_daten_saat{SEED}.json'),'w'),default=str)
