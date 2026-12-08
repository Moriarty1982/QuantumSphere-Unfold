# Nachtrag: die 6 Abweichungen in (2) von k_muster.py
import os, numpy as np
_me=os.path.abspath(__file__); MYDIR=os.path.dirname(_me)
src=open(os.path.join(MYDIR,'k_muster.py')).read().rsplit('if __name__=="__main__":',1)[0]
__file__=os.path.join(MYDIR,'k_muster.py'); exec(src); __file__=_me; MYDIR=os.path.dirname(_me); lines.clear()
from multiprocessing import Pool
up=[k for k in ALL if tauv[POS[k]]>0]; lo=[k for k in ALL if tauv[POS[k]]<0]; iu=[POS[k] for k in up]; il=[POS[k] for k in lo]
R=[]
with Pool(4) as pool:
    for sd in [534,535,536]: R+=pool.map(full,hitsC(sd,Cp))
for F in R:
    for t,k,u in F:
        ww=w(u); o=ww[0]-ww[iu].min(); l=ww[il].max()-ww[0]
        pred=(up[int(np.argmin(ww[iu]))] if o>l else lo[int(np.argmax(ww[il]))])
        if pred!=k: p(f"t {t:.3f}: gewählt k = {k} (ΔJ {JC(WK[k]@u,Cp):+.2e}), Gewichtsregel k = {pred}, oben {o:+.2e}, unten {l:+.2e}")
open(os.path.join(MYDIR,'k_muster_e_out.txt'),'w').write("\n".join(lines)+"\n")
