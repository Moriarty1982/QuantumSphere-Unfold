# Erkundung Punkt 26: was vertauscht die zwei Kummer-Strukturen, die D4 übrig lässt (Punkt 25)?
import os, sys, itertools
import numpy as np
from collections import Counter, defaultdict
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
lines=[]
def p(*a):
    s=" ".join(str(x) for x in a); print(s); lines.append(s)
probes=[(k,s) for k in range(8) for s in (1,-1)]
pairs=[(k,s) for k in range(4) for s in (1,-1)]
D4={'rot90':lambda k,s:((k+2)%8,s),'spiegelE':lambda k,s:((-k)%8,-s)}
# Kandidaten außerhalb D4 (Winkel θ = k·45° + s·d)
cands={
 'Drehung 45° (Achse ↔ Lichtlinie, H297)':lambda k,s:((k+1)%8,s),
 'Spiegel unter 22,5°':lambda k,s:((1-k)%8,-s),
 'Tausch der zwei Sonden je Halbachse (s ↦ −s)':lambda k,s:(k,-s),
 'Händigkeit: Spiegel E-Achse ohne s-Tausch (k ↦ −k)':lambda k,s:((-k)%8,s),
 'Drehung 45° mit s-Tausch':lambda k,s:((k+1)%8,-s),
 'Bahnpartner (180°)':lambda k,s:((k+4)%8,s),
}
forms=[]
for bits in itertools.product([0,1],repeat=6):
    W=np.zeros((4,4),int); idx=0
    for i in range(4):
        for j in range(i+1,4): W[i,j]=W[j,i]=bits[idx]; idx+=1
    if round(np.linalg.det(W))%2==1: forms.append(W)
fkey=lambda W: tuple(W.ravel())
fid={fkey(W):i for i,W in enumerate(forms)}
vec=lambda a: np.array([(a>>i)&1 for i in range(4)])
XOR=np.array([[a^b for b in range(16)] for a in range(16)])
def affine_linear(perm):
    perm=np.array(perm); c=perm[0]
    if not ((perm[XOR]^c)==(perm[:,None]^perm[None,:])).all(): return None
    return np.array([vec(perm[1<<i]^c) for i in range(4)]).T
stats=defaultdict(Counter); n2=0
gl_swap=Counter()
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
        inv_forms=[i for i,W in enumerate(forms) if all(((A.T@W@A)%2==W).all() for A in As)]
        if len(inv_forms)!=2: continue
        n2+=1; W1,W2=[forms[i] for i in inv_forms]
        for name,g in cands.items():
            A=affine_linear([idx[g(*inv[a])] for a in range(16)])
            if A is None: stats[name]['nicht affin']+=1; continue
            # A transportiert Form W nach A^{-T} W A^{-1}; prüfe Bild von W1
            Ainv=np.round(np.linalg.inv(A)).astype(int)%2
            # inverse über GF(2): brute force
            for M in [A]:
                pass
            img=lambda W: (A.T@W@A)%2   # Rückzug; Rückzug von W1 = W2 ⇔ Bild vertauscht
            r1,r2=fid[fkey(img(W1))],fid[fkey(img(W2))]
            a,b=inv_forms
            if (r1,r2)==(a,b): stats[name]['erhält beide']+=1
            elif (r1,r2)==(b,a): stats[name]['vertauscht die zwei']+=1
            else: stats[name]['führt heraus']+=1
p("Zuordnungen mit genau 2 D4-invarianten Kummer-Strukturen:",n2)
for name,c in stats.items():
    p(f"  {name}: "+", ".join(f"{k} {v}" for k,v in c.most_common()))
open(os.path.join(OUT,'k_kummer_trennen_out.txt'),'w').write("\n".join(lines)+"\n")

# Teil 2: algebraische Merkmale, die W1 und W2 unterscheiden
ass=[(i,j) for i in range(1,8) for j in range(9,16) if j!=i+8]
subs=sorted({frozenset({0,i,j,i^j}) for i,j in ass},key=sorted)
om=lambda W,a,b: int(vec(a)@W@vec(b))%2
iso=lambda W,S: all(om(W,a,b)==0 for a in S for b in S)
def radical_H(W):   # Radikal der Form auf dem Oktonion-Teil {0..7}
    return [r for r in range(1,8) if all(om(W,r,x)==0 for x in range(8))]
feat=Counter(); diffsub=Counter(); example=None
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
        W1,W2=forms[invf[0]],forms[invf[1]]
        r1,r2=radical_H(W1),radical_H(W2)
        p8=lambda W: tuple(sorted(x for x in range(16) if om(W,8,x)==0))
        feat[("Radikal auf {0..7} gleich" if r1==r2 else "Radikal auf {0..7} verschieden",
              "8⊥ gleich" if p8(W1)==p8(W2) else "8⊥ verschieden")]+=1
        nd=sum(iso(W1,S)!=iso(W2,S) for S in subs); diffsub[nd]+=1
        if example is None: example=(idx,invf,r1,r2,[sorted(S) for S in subs if iso(W1,S)!=iso(W2,S)])
p("Teil 2 (21504 Fälle mit 2 Strukturen):")
for k,v in feat.items(): p(f"  {k[0]}, {k[1]}: {v}")
p("  Zahl der Assessor-Ebenen (von 21), die in genau einer der zwei Strukturen isotrop sind:",dict(diffsub))
idx,invf,r1,r2,ds=example
p("  Beispiel: Radikal auf Oktonion-Teil W1:",r1,"W2:",r2,"; Assessor-Ebenen, die trennen:",ds)
# Teil 3: GL(4,2)-Elemente im Zentralisator der D4-Linearteile, die W1 ↔ W2 tauschen (Beispiel)
inv={v:kk for kk,v in idx.items()}
As=[affine_linear([idx[g(*inv[a])] for a in range(16)]) for g in D4.values()]
W1,W2=forms[invf[0]],forms[invf[1]]
sw=[]
for cols in itertools.product(range(1,16),repeat=4):
    A=np.array([vec(c) for c in cols]).T
    if round(np.linalg.det(A))%2==0: continue
    if not all((((A@B)%2)==((B@A)%2)).all() for B in As): continue
    if ((A.T@W1@A)%2==W2).all(): sw.append(A)
p("  Teil 3: lineare Abbildungen, die mit D4 vertauschen und W1 ↔ W2 tauschen:",len(sw))
for A in sw[:4]:
    perm=[int(sum(((A@vec(a))%2)[i]<<i for i in range(4))) for a in range(16)]
    pp={inv[a]:inv[perm[a]] for a in range(16)}
    moved=sorted({(k,s) for (k,s),(k2,s2) in pp.items() if (k,s)!=(k2,s2)})
    p("    Sonden-Permutation:",{f"{k}{'+' if s>0 else '−'}":f"{k2}{'+' if s2>0 else '−'}" for (k,s),(k2,s2) in pp.items() if (k,s)!=(k2,s2)})
open(os.path.join(OUT,'k_kummer_trennen_out.txt'),'w').write("\n".join(lines)+"\n")

# Teil 4 (Marc 19:13: HC auf Licht?): Zu welcher Bildrichtung gehören die zwei Radikale?
# Halbachsen-Vektor v_h = Index(h,+) ⊕ Index(h,−) (mod 8). Klasse: welche Halbachsen (E, B, L1, L2) tragen das Radikal von W1 bzw. W2.
names={0:'E',2:'B',4:'E',6:'B',1:'L1',5:'L1',3:'L2',7:'L2'}
def classify(idx):
    inv={v:kk for kk,v in idx.items()}
    As=[]
    for g in D4.values():
        A=affine_linear([idx[g(*inv[a])] for a in range(16)])
        if A is None: return None
        As.append(A)
    invf=[i for i,W in enumerate(forms) if all(((A.T@W@A)%2==W).all() for A in As)]
    if len(invf)!=2: return ('n',len(invf))
    r=[radical_H(forms[i])[0] for i in invf]
    v={h:(idx[(h,1)]^idx[(h,-1)])%8 for h in range(8)}
    return tuple(sorted(tuple(sorted({names[h] for h in range(8) if v[h]==ri})) for ri in r))
rot45=lambda k,s:((k+1)%8,s)
trans=Counter()
for rest in itertools.permutations(range(1,8)):
    f=(0,)+rest
    for flips in itertools.product([0,1],repeat=7):
        fl=(0,)+flips; idx={}
        for (k,s_) in probes:
            j=pairs.index((k%4,s_)); idx[(k,s_)]=f[j]+8*((k>=4)^fl[j])
        c=classify(idx)
        if c is None or c[0]=='n': continue
        trans[(c,classify({pr:idx[rot45(*pr)] for pr in probes}))]+=1
p("Teil 4: Radikale der zwei Strukturen ↔ Halbachsen (Klasse) und dieselbe Zuordnung um 45° gedreht gelesen (H297):")
for (a,b),v in trans.most_common(): p(f"  {a} → nach 45°: {b}: {v}")
open(os.path.join(OUT,'k_kummer_trennen_out.txt'),'w').write("\n".join(lines)+"\n")
