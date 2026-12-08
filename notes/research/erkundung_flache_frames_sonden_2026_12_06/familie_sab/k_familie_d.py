# Nachtrag: die 2 Abweichungen der Äquivarianz in k_familie_c.py (Gleichstände der Wahl?)
import os, numpy as np
_ME_83=os.path.abspath(__file__); _me=_ME_83; MYDIR=os.path.dirname(_me)
src=open(os.path.join(MYDIR,'k_familie_c.py')).read().split('# Äquivarianz numerisch')[0]
__file__=os.path.join(MYDIR,'k_familie_c.py'); exec(src); __file__=_ME_83; _me=_ME_83; MYDIR=os.path.dirname(_ME_83); lines.clear()
def kmap(M,k): return [q for q in ALL if np.allclose(M@WK[k]@M.T,WK[q])][0]
def trace(u,tend=8.0):
    fC,evC=make(Cp); t=T0_; out=[]
    while len(out)<60:
        sol=solve_ivp(fC,(t,tend),u.ravel(),events=evC,rtol=1e-10,atol=1e-12,method="DOP853")
        if not sol.t_events[0].size: return out
        t=float(sol.t_events[0][0]); u=sol.y_events[0][0].reshape(16,2)
        Js=sorted(((JC(WK[q]@u,Cp),q) for q in ALL),reverse=True); kk=max(ALL,key=lambda q:(JC(WK[q]@u,Cp),-q))
        out.append((round(t,6),kk,Js[0][0]-Js[1][0])); u=WK[kk]@u
    return out
U=hitsC(534,Cp)
for i,u in enumerate(U[:42]):
    M=Gm[i%len(Gm)]; a=trace(u); b=trace(M@u)
    if [kmap(M,x[1]) for x in a]!=[x[1] for x in b]:
        p(f"Treffer {i}: u: {[(x[0],x[1],f'{x[2]:.1e}') for x in a]}"); p(f"          g·u: {[(x[0],x[1],f'{x[2]:.1e}') for x in b]}"); p(f"          Bild der k von u: {[kmap(M,x[1]) for x in a]}")
open(os.path.join(MYDIR,'k_familie_d_out.txt'),'w').write("\n".join(lines)+"\n")
