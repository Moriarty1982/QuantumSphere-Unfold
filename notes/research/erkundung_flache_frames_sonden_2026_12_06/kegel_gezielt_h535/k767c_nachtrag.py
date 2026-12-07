# Nachtrag zu H535 (nachträglich, nicht im Urteil): R_m' = größtes m nur unter den helfenden Drehungen (J > 0 nach dem Takt); W8 lässt J = 0 und beendete R_m.
import os, numpy as np
from multiprocessing import Pool
from collections import Counter
_me=os.path.abspath(__file__); HERE=os.path.dirname(_me); _H535C=HERE
src=open(os.path.join(HERE,'k767_kegel_gezielt_h535.py')).read().rsplit('if __name__=="__main__":',1)[0]
__file__=os.path.join(HERE,'k767_kegel_gezielt_h535.py'); exec(src); _me=os.path.join(_H535C,'k767c_nachtrag.py'); __file__=_me; HERE=_H535C
lines.clear()
def pick2(u,rule,Cm):
    good=[q for q in ALL if JC(WK[q]@u,Cm)>1e-12] or ALL
    return max(good,key=lambda q:(mval(WK[q]@u,Cm),JC(WK[q]@u,Cm),-q))
pick=pick2
def jm2(a): u,sgn=a; return run(u,"m",32.0,Cp*sgn)
if __name__=="__main__":
    for seed in (535,534):
        U=hitsC(seed,Cp)
        with Pool(4) as pool: R=pool.map(jm2,[(x,1) for x in U])
        n=np.array([r['n'] for r in R if r['ok']])
        p(f"Saat {seed} ({len(U)} Treffer): R_m' bis 32 {np.mean([r['ok'] for r in R]):.3f}, Takte Median {np.median(n):.0f} (max {n.max()}), Verteilung {dict(sorted(Counter(n.tolist()).items()))}; W8 gewählt {sum(k==8 for r in R for k in r['ks'])}")
    open(os.path.join(HERE,'k767c_out.txt'),'w').write("\n".join(lines)+"\n")
