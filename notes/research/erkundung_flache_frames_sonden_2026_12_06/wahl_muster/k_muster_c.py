# Nachtrag: Warum wählt Takt 2 dasselbe k wie Takt 1? Gewichte am zweiten Takt im reinen S-Modell.
import os, numpy as np
_me=os.path.abspath(__file__); MYDIR=os.path.dirname(_me)
src=open(os.path.join(MYDIR,'k_muster.py')).read().rsplit('if __name__=="__main__":',1)[0]
__file__=os.path.join(MYDIR,'k_muster.py'); exec(src); __file__=_me; MYDIR=os.path.dirname(_me); lines.clear()
U=hitsC(534,Cp); rows=[]
for u in U:
    F=full(u,8.0); k1=F[0][1]; i=POS[k1]; v=WK[k1]@F[0][2]
    s=next_zero(v); v2=np.cos(s)*v+np.sin(s)*(A0@v); ww=w(v2)
    lo_other=max(ww[POS[k]] for k in ALL if tauv[POS[k]]<0 and k!=k1); up_min=min(ww[POS[k]] for k in ALL if tauv[POS[k]]>0)
    Av=A0@v; wa=w(Av)
    rows.append((s,ww[0],ww[i],lo_other,up_min,w(v)[0],w(v)[i],wa[0],wa[i],F[1][1]==k1))
R=np.array(rows,float)
names=['s bis Takt 2','w0 am Takt 2','w_k1 am Takt 2','max w andere unten','min w oben','w0 nach Takt 1','w_k1 nach Takt 1','w0(Av)','w_k1(Av)']
for j,nm in enumerate(names): p(f"  {nm:22s}: Median {np.median(R[:,j]):.4f}  (Spanne {R[:,j].min():.4f}–{R[:,j].max():.4f})")
p(f"  Takt 2 = k1 (voller Lauf): {int(R[:,9].sum())}/{len(R)}")
open(os.path.join(MYDIR,'k_muster_c_out.txt'),'w').write("\n".join(lines)+"\n")
# Ist das k von Takt 1 das der Start-Sonde B? (u0 = e_A ⊗ (1,0) + (cos θ e_B + e^{iφ} sin θ e₈) ⊗ (0,1))
cnt=0; cntA=0; rat=[]
for u in U:
    F=full(u,8.0); k1=F[0][1]; A_,B_=AB(u); cnt+=POS[k1]==B_; cntA+=POS[k1]==A_
    v=WK[k1]@F[0][2]; s=next_zero(v); v2=np.cos(s)*v+np.sin(s)*(A0@v)
    rat.append((w(v2)[POS[k1]], w(u)[B_], np.sum(w(u))))
rat=np.array(rat)
p(f"  POS[k₁] = B (Start-Sonde unten): {cnt}/{len(U)}; = A: {cntA}/{len(U)}")
p(f"  w_B am Takt 2 / w_B am Start: Median {np.median(rat[:,0]/rat[:,1]):.3f}; Gesamtgewicht {np.median(rat[:,2]):.3f}")
open(os.path.join(MYDIR,'k_muster_c_out.txt'),'w').write("\n".join(lines)+"\n")
