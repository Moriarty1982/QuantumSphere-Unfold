# Erkundung Punkt 27 (Marc 19:18, Regel gesetzt): Radikale der zwei D4-Kummer-Strukturen = E- und B-Hälfte des HC auf Licht.
# Was bleibt frei? Zuordnungen bis auf Oktonion-Automorphismen (Index-Wirkung GL(3,2) auf e1..e7, e8 und Kern e0 fest).
import os, sys, itertools
import numpy as np
from collections import Counter
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'k_kummer_trennen.py')).read().split("stats=defaultdict")[0].replace("lines=[]","lines=[]",1))
lines.clear()
def radical_H(W): return [r for r in range(1,8) if all(int(vec(r)@W@vec(x))%2==0 for x in range(8))]
names={0:'E',2:'B',4:'E',6:'B',1:'L1',5:'L1',3:'L2',7:'L2'}
GL3=[]
for cols in itertools.product(range(1,8),repeat=3):
    B=np.array([[(c>>i)&1 for i in range(3)] for c in cols]).T
    if round(np.linalg.det(B))%2: GL3.append(B)
def act(B,a):
    lo=np.array([(a>>i)&1 for i in range(3)]); y=(B@lo)%2
    return int(y[0]+2*y[1]+4*y[2])+(a&8)
p("Oktonion-Automorphismen mit Vorzeichen-Permutation der Basis wirken auf die Indizes als GL(3,2):",len(GL3),"Elemente")
sel=[]; info=Counter()
for rest in itertools.permutations(range(1,8)):
    f=(0,)+rest
    for flips in itertools.product([0,1],repeat=7):
        fl=(0,)+flips; idx={}
        for (k,s_) in probes:
            j=pairs.index((k%4,s_)); idx[(k,s_)]=f[j]+8*((k>=4)^fl[j])
        inv={v:kk for kk,v in idx.items()}
        As=[]
        for g in D4.values():
            A=affine_linear([idx[g(*inv[a])] for a in range(16)])
            if A is None: break
            As.append(A)
        if len(As)<2: continue
        invf=[i for i,W in enumerate(forms) if all(((A.T@W@A)%2==W).all() for A in As)]
        if len(invf)!=2: continue
        v={h:(idx[(h,1)]^idx[(h,-1)])%8 for h in range(8)}
        lab={}
        for i in invf:
            r=radical_H(forms[i])[0]; hs={names[h] for h in range(8) if v[h]==r}
            lab[i]=hs
        if sorted(map(tuple,lab.values()))!=[('B',),('E',)]: continue
        WE=[i for i in invf if lab[i]=={'E'}][0]; WB=[i for i in invf if lab[i]=={'B'}][0]
        sel.append((tuple(idx[pr] for pr in probes),WE,WB))
p("Zuordnungen, die die Regel erfüllen (Kern-Sonde (0,+) ↦ e0 fest):",len(sel))
# Bahnen unter GL(3,2)
seen=set(); orbits=[]
selset={s[0]:s for s in sel}
for lab_,WE,WB in sel:
    if lab_ in seen: continue
    orb=set()
    for B in GL3:
        img=tuple(act(B,a) for a in lab_)
        if img in selset: orb.add(img)
    seen|=orb; orbits.append((lab_,WE,WB,len(orb)))
p("Bahnen unter GL(3,2):",len(orbits),"; Bahngrößen:",dict(Counter(o[3] for o in orbits)))
# Merkmale je Bahn: Index der Sonden an E- und B-Halbachse, Radikale, Kern-Partner
for lab_,WE,WB,n in orbits:
    idx=dict(zip(probes,lab_))
    rE=radical_H(forms[WE])[0]; rB=radical_H(forms[WB])[0]
    p(f"  Bahn ({n}): Sonden-Indizes {{(k,s): e}} = {{{', '.join(f'{k}{chr(43) if s>0 else chr(8722)}:{idx[(k,s)]}' for k,s in probes)}}}; Radikal E: e{rE}, B: e{rB}")
open(os.path.join(OUT,'k_kummer_regel_out.txt'),'w').write("\n".join(lines)+"\n")
