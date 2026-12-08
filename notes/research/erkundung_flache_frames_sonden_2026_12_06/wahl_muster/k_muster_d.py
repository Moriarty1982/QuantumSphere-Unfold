# Nachtrag: Hängt das Muster an der Startklasse (A, B), an S_A, S_B oder an θ, φ?
import os, numpy as np
from collections import Counter, defaultdict
_me=os.path.abspath(__file__); MYDIR=os.path.dirname(_me)
src=open(os.path.join(MYDIR,'k_muster.py')).read().rsplit('if __name__=="__main__":',1)[0]
__file__=os.path.join(MYDIR,'k_muster.py'); exec(src); __file__=_me; MYDIR=os.path.dirname(_me); lines.clear()
from multiprocessing import Pool
def j2(u):
    F=full(u,32.0); A_,B_=AB(u); th=np.arctan2(abs(u[e8,1]),abs(u[B_,1])); ph=np.angle(u[e8,1])
    return typ([x[1] for x in F]), A_, B_, th, ph
D=[]
with Pool(4) as pool:
    for sd in [534,535,536,537,538,539]: D+=pool.map(j2,hitsC(sd,Cp))
cls=defaultdict(list)
for t,A_,B_,th,ph in D: cls[(A_,B_)].append(t)
pure_=sum(max(Counter(v).values()) for v in cls.values())
p(f"{len(D)} Läufe, {len(cls)} Klassen (A, B): häufigstes Muster je Klasse deckt {pure_}/{len(D)} = {pure_/len(D):.2f}")
# Klassen nach Vorzeichen S[A,B], S[B,e8], S[A,e8] (Index-Basis)
c2=defaultdict(list)
for t,A_,B_,th,ph in D: c2[(int(S[A_,B_]),int(S[B_,e8]),int(S[A_,e8]))].append(t)
for key,v in sorted(c2.items()):
    c=Counter(v); p(f"  S[A,B], S[B,e8], S[A,e8] = {key}: n = {len(v)}: "+", ".join(f"{a} {b}" for a,b in c.most_common(5)))
# Abhängigkeit von θ innerhalb einer Klasse
big=max(cls,key=lambda k:len(cls[k])); p(f"größte Klasse {big}, n = {len(cls[big])}")
for t,A_,B_,th,ph in sorted([d for d in D if (d[1],d[2])==big],key=lambda d:d[3]): p(f"   θ {th:.3f} φ {ph:+.3f}: {t}")
open(os.path.join(MYDIR,'k_muster_d_out.txt'),'w').write("\n".join(lines)+"\n")
p(""); p("Muster nach Familie S[A,B] und Kern-Anteil θ (alle Klassen)")
for sab in (-1,1):
    v=sorted([(d[3],d[0]) for d in D if int(S[d[1],d[2]])==sab])
    th=np.array([x[0] for x in v]); edges=np.linspace(0,th.max()+1e-9,9)
    p(f" S[A,B] = {sab:+d} (n = {len(v)}):")
    for lo,hi in zip(edges,edges[1:]):
        c=Counter(t for a,t in v if lo<=a<hi)
        if c: p(f"   θ ∈ [{lo:.3f},{hi:.3f}): "+", ".join(f"{a} {b}" for a,b in c.most_common(4)))
# Takt-Zahl gegen θ: Rangkorrelation je Familie
from scipy.stats import spearmanr
for sab in (-1,1):
    v=[(d[3],len(d[0])) for d in D if int(S[d[1],d[2]])==sab]; r=spearmanr([a for a,_ in v],[b for _,b in v])
    p(f" S[A,B] = {sab:+d}: Spearman(θ, Zahl der Takte) = {r.correlation:.2f}")
open(os.path.join(MYDIR,'k_muster_d_out.txt'),'w').write("\n".join(lines)+"\n")
