# Nachtrag zu H533 (nachträglich, nicht im Urteil): Was wählt die Wahlregel mit Vorausschau im Vergleich zu den lokalen Größen (Sprung ΔJ, Steigung dJ/dt)?
import os, numpy as np
from collections import Counter
_me=os.path.abspath(__file__); HERE=os.path.dirname(_me)
src=open(os.path.join(HERE,'k765_regel_lokal_h533.py')).read().split('L=Lauf(S,Cp)')[0]
__file__=os.path.join(HERE,'k765_regel_lokal_h533.py'); exec(src); __file__=_me; HERE=os.path.dirname(_me)
lines.clear()
L=Lauf(S,Cp); H=hits_of(SEED,Cp,plus,minus)
def trace(u,Delta):
    """Wahlregel H531; je Takt: Rang der gewählten Option nach Sprung und nach Steigung, gleich R1?"""
    tk=[T0_+n*Delta for n in range(1,100) if T0_+n*Delta<T1_]
    marks=[0]+[ti(t) for t in tk]+[len(grid)-1]
    J,E=L.J_many(u[None],marks[0],marks[1])
    if zero_time(J[0],marks[0]) is not None: return []
    u=E[0]; out=[]; Ks=np.array([K for _,K in OPTS])
    for n in range(1,len(marks)-1):
        i0,i1=marks[n],marks[n+1]; J,E=L.J_many(np.einsum('oij,jk->oik',Ks,u),i0,i1)
        best=None
        for o in range(16):
            z=zero_time(J[o],i0); sc=(1,J[o,-1]) if z is None else (0,z)
            if best is None or sc[0]>best[0][0] or (sc[0]==best[0][0] and sc[1]>best[0][1]+1e-12): best=(sc,o,z)
        sc,o,z=best
        jump=np.array([Jof(K@u,Cp) for K in Ks]); sl=np.array([dJ(K@u,Cp) for K in Ks])
        out.append(dict(name=OPTS[o][0],rj=int((jump>jump[o]+1e-12).sum())+1,rs=int((sl>sl[o]+1e-12).sum())+1,r1=OPTS[o][0]==R1(u,Cp,None),
                        sj=jump[o]-Jof(u,Cp),s=sl[o],ok=z is None))
        if z is not None: break
        u=E[o]
    return out
for Dl,nm in ((np.pi/2,"π/2"),(np.pi/4,"π/4")):
    T=sum([trace(u,Dl) for u in H],[])
    rj=Counter(x['rj'] for x in T); rs=Counter(x['rs'] for x in T)
    p(f"Δ = {nm}: {len(T)} Takte der Wahlregel. Rang nach Sprung ΔJ: {dict(sorted(rj.items())[:6])}; Rang nach Steigung: {dict(sorted(rs.items())[:6])}")
    p(f"  gewählt = R1-Wahl: {np.mean([x['r1'] for x in T]):.3f}; Sprung der gewählten Option > 0: {np.mean([x['sj']>0 for x in T]):.3f}; Steigung danach > 0: {np.mean([x['s']>0 for x in T]):.3f}; Anteil 'kein Takt': {np.mean([x['name']=='0' for x in T]):.3f}")
open(os.path.join(HERE,'k765c_out.txt'),'w').write("\n".join(lines)+"\n")
