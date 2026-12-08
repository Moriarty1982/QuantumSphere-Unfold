# Erkundung (nach Punkt 87): Warum der Rest von X bei gespiegelter Startphase negativ bleibt.
# Zerlegung X = Σ 4 Re(conj(P_r,c) C̄_rj Q_j,c) nach P-Zeile r ∈ {e0, e_B}, Ziel j (Gruppe), Spalte c; Original gegen gespiegelt.
import os, numpy as np
_ME_R=os.path.abspath(__file__)
base=os.path.join(os.path.dirname(os.path.dirname(_ME_R)),'gegenprobe_phase','k_phase.py')
src=open(base).read().rsplit('if __name__=="__main__":',1)[0]
__file__=base; exec(src); __file__=_ME_R; _me=_ME_R; MYDIR=os.path.dirname(_ME_R); lines.clear()
Cb=(Cp-A0@Cp@A0)/2
p("60·C̄ Zeile e₀: "+str((60*Cb[0]).round(2).tolist()))
p("Gruppen der Ziel-Sonde j: Kern e8 | A (Start-Sonde Spalte 1) | oben (τ=+1, ≠A) | unten (τ=−1, ≠B)")
def state2(u):
    fC,evC=make(Cp); sol=solve_ivp(fC,(T0_,32.0),u.ravel(),events=evC,rtol=1e-10,atol=1e-12,method="DOP853")
    if not sol.t_events[0].size: return None
    u1=sol.y_events[0][0].reshape(16,2); k=max(ALL,key=lambda q:(JC(WK[q]@u1,Cp),-q)); kb=POS[k]
    v=WK[k]@u1; s=next_zero(v)
    if s is None: return None
    x=np.cos(s)*v+np.sin(s)*(A0@v); return WK[k]@x, kb, u1, v, x
U=[]
for sd in [534,535,536]: U+=hitsC(sd,Cp)
for mode,lab in [('orig','Original (cos φ < 0)'),('cos','gespiegelt (cos φ → −cos φ)')]:
    rows=[]
    for u in U:
        A_,B_=AB(u); o='S=−1' if S[A_,B_]<0 else ('CD' if (A_^B_)==8 else 'S=+1')
        r=state2(mirror(u,mode))
        if r is None: continue
        w,kb,u1,v,x=r
        if kb!=B_: continue
        P=np.zeros_like(w); P[[0,kb]]=w[[0,kb]]; Q=w-P
        X=4*np.real(np.trace(P.conj().T@Cb@Q)); con={}
        for c in (0,1):
            for rr in (0,kb):
                for j in range(16):
                    if j in (0,kb): continue
                    g='Kern e8' if j==8 else ('A' if j==A_ else ('oben' if tauv[j]>0 else 'unten'))
                    key=('e0' if rr==0 else 'eB',g,c); con[key]=con.get(key,0)+4*np.real(np.conj(P[rr,c])*Cb[rr,j]*Q[j,c])
        # Normen der Teile
        nrm=dict(P0c1=abs(w[0,0])**2,PBc1=abs(w[kb,0])**2,P0c2=abs(w[0,1])**2,PBc2=abs(w[kb,1])**2,Q8=abs(w[8,1])**2+abs(w[8,0])**2)
        rows.append((o,X,con,nrm))
    p(f"\n=== {lab}, n = {len(rows)} (Takt-Ebene = B) ===")
    for o in ['S=−1','CD','S=+1']:
        v=[r for r in rows if r[0]==o]; keys=sorted({k for r in v for k in r[2]})
        p(f"  {o} (n = {len(v)}): X Median {np.median([r[1] for r in v]):+.4f}; |P|² Spalte 1 e0/eB {np.median([r[3]['P0c1'] for r in v]):.3f}/{np.median([r[3]['PBc1'] for r in v]):.3f}, Spalte 2 e0/eB {np.median([r[3]['P0c2'] for r in v]):.3f}/{np.median([r[3]['PBc2'] for r in v]):.3f}, |Q₈|² {np.median([r[3]['Q8'] for r in v]):.3f}")
        for kk in keys:
            a=np.array([r[2].get(kk,0) for r in v])
            if np.median(abs(a))>1.5e-3: p(f"     P-Zeile {kk[0]}, Ziel {kk[1]:7s}, Spalte {kk[2]+1}: Median {np.median(a):+.4f}, < 0: {(a<0).mean():.2f}")
        tot={}
        for c in (0,1):
            a=np.array([sum(val for k,val in r[2].items() if k[2]==c) for r in v]); tot[c]=a
        p(f"     Summe Spalte 1 {np.median(tot[0]):+.4f} (< 0: {(tot[0]<0).mean():.2f}), Spalte 2 {np.median(tot[1]):+.4f} (< 0: {(tot[1]<0).mean():.2f})")
open(os.path.join(MYDIR,'k_rest_out.txt'),'w').write("\n".join(lines)+"\n")
