# Erkundung Punkt 93, Teil D: obere Schwelle c* (J fällt auf 0) zwischen 64 und 512, je Lauf per Bisektion in log c, bis t = 16.
# Dieselbe Stichprobe wie Teil A (jeder 9. Lauf nach c_eff sortiert), Lauf 5 (J(½) = 1,4·10⁻⁶ ≈ Ereignisschwelle 10⁻⁶) ausgelassen.
import os, json, numpy as np
from multiprocessing import Pool
_me=os.path.abspath(__file__); HERE=os.path.dirname(_me); _P=HERE
base=os.path.join(HERE,'k_lambda_schwelle.py')
src=open(base).read().rsplit('if __name__=="__main__":',1)[0]
__file__=base; exec(src); __file__=_me; HERE=_P
lines.clear()
def bis(a):
    i,u=a; lo,hi=64.0,512.0
    for _ in range(6):
        m=np.sqrt(lo*hi); r=back(u,m*T0_**4/JC(u,Cp),16.0)
        if r['status']<0: return (i,lo,hi,'offen')
        if r['hit']: hi=m
        else: lo=m
    return (i,lo,hi,'ok')
if __name__=="__main__":
    U=hitsC(538,Cp); J0=np.array([JC(x,Cp) for x in U]); ce=J0/np.median(J0)
    idx=[i for i in np.argsort(ce)[::9] if J0[i]>1e-5]
    with Pool(4) as pool: R=pool.map(bis,[(i,U[i]) for i in idx])
    cs=[np.sqrt(lo*hi) for i,lo,hi,s in R]
    for i,lo,hi,s in R: pl(f"   Lauf {i:3d}: c_eff {ce[i]:.3g}, J(½) {J0[i]:.2e}: c* in [{lo:.1f}, {hi:.1f}] ({s})")
    pl(f"D: obere Schwelle c* ({len(R)} Läufe, bis 16): Median {np.median(cs):.0f}, Bereich {min(cs):.0f}–{max(cs):.0f}; Korrelation log c* mit log J(½): {np.corrcoef(np.log(cs),np.log(J0[idx]))[0,1]:.2f}")
    open(os.path.join(HERE,'k_lambda_oben_out.txt'),'w').write("\n".join(lines)+"\n")
