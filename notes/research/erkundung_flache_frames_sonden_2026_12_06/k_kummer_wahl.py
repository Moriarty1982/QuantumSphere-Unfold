# Erkundung Punkt 25: zeichnet das flache Bild (Lagen der 16 Sonden) eine der 28 Kummer-Strukturen aus?
# Sonde (k, s): Winkel k·45° + s·16,22°, k = 0..7, s = ±1. Bahnpartner (k+4, s) ↔ Index ⊕ 8 (Punkt 18, hergeleitet).
# Gewählt werden die Zuordnung der 8 Bahnpaare (k mod 4, s) → F2^3 und je Paar, welches Mitglied +8 bekommt.
# Translationen von F2^4 ändern nichts (Paar (0,+) → 0, Mitglied k = 0 ohne +8 fest): 7!·2^7 = 645120 Fälle.
import os, sys, itertools
import numpy as np
from collections import Counter
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
lines=[]
def p(*a):
    s=" ".join(str(x) for x in a); print(s); lines.append(s)
probes=[(k,s) for k in range(8) for s in (1,-1)]
pairs=[(k,s) for k in range(4) for s in (1,-1)]
geo={'rot90':lambda k,s:((k+2)%8,s),'spiegelE':lambda k,s:((-k)%8,-s),'rot45':lambda k,s:((k+1)%8,s),
     'spiegelLicht':lambda k,s:((2-k)%8,-s)}
groups={'Z4 (Drehung 90°)':['rot90'],'D4 (Drehung 90°, Spiegel E-Achse)':['rot90','spiegelE'],'D8 (mit Drehung 45°)':['rot45','spiegelE'],
        'D4 über Spiegel E-Achse und Spiegel Lichtlinie (dieselbe Gruppe)':['spiegelE','spiegelLicht']}
# symplektische Formen
forms=[]
for bits in itertools.product([0,1],repeat=6):
    W=np.zeros((4,4),int); idx=0
    for i in range(4):
        for j in range(i+1,4): W[i,j]=W[j,i]=bits[idx]; idx+=1
    if round(np.linalg.det(W))%2==1: forms.append(W)
vec=lambda a: np.array([(a>>i)&1 for i in range(4)])
def affine_linear(perm):
    c=perm[0]
    for a in range(16):
        for b in range(16):
            if perm[a^b]^c != perm[a]^perm[b]: return None
    A=np.array([vec(perm[1<<i]^c) for i in range(4)]).T
    return A
XOR=np.array([[a^b for b in range(16)] for a in range(16)])
def affine_linear(perm):
    perm=np.array(perm); c=perm[0]
    if not ((perm[XOR]^c)==(perm[:,None]^perm[None,:])).all(): return None
    return np.array([vec(perm[1<<i]^c) for i in range(4)]).T
res={g:Counter() for g in groups}; examples={}
count=0
for rest in itertools.permutations(range(1,8)):
    f=(0,)+rest
    for flips in itertools.product([0,1],repeat=7):
        fl=(0,)+flips; count+=1
        idx={}
        for (k,s_) in probes:
            j=pairs.index((k%4,s_)); top=(k>=4)^fl[j]; idx[(k,s_)]=f[j]+8*top
        inv={v:kk for kk,v in idx.items()}
        for gname,gens in groups.items():
            As=[]
            for g in gens:
                A=affine_linear([idx[geo[g](*inv[a])] for a in range(16)])
                if A is None: break
                As.append(A)
            if len(As)<len(gens): res[gname]['nicht affin']+=1; continue
            inv_forms=[k_ for k_,W in enumerate(forms) if all(((A.T@W@A)%2==W).all() for A in As)]
            res[gname][len(inv_forms)]+=1
            examples.setdefault((gname,len(inv_forms)),[]).append((f,fl,tuple(inv_forms)))
p("Zuordnungen (bis auf Translation):",count)
for g,c in res.items():
    p(f"  {g}: " + ", ".join(f"{k}: {v}" for k,v in sorted(c.items(),key=lambda x:str(x[0]))) + "   (Schlüssel = Zahl der erhaltenen Kummer-Strukturen von 28)")
for (g,n),ex in sorted(examples.items(),key=lambda x:(x[0][0],x[0][1])):
    allf=Counter(x[2] for x in ex)
    p(f"  {g}, {n} Struktur(en): {len(ex)} Zuordnungen; verschiedene Strukturmengen {len(allf)}; Strukturen insgesamt beteiligt {len(set(i for t in allf for i in t))} von 28")
    if n==1:
        f,fl,fi=ex[0]; p(f"     Beispiel: Paar (k mod 4, s) → Index {dict(zip(pairs,f))}, +8-Mitglied umgedreht {fl}; Form\n{forms[fi[0]]}")
open(os.path.join(OUT,'k_kummer_wahl_out.txt'),'w').write("\n".join(lines)+"\n")

# Zusatz: trennt eine weitere Bildgröße die 2 verbleibenden Strukturen? Oktant-Paare (Punkt 9): Sonden (k,+) und (k+1,−) liegen im selben Oktanten.
om=lambda W,a,b: int(vec(a)@W@vec(b))%2
split=Counter()
for f,fl,fi in examples.get(('D4 (Drehung 90°, Spiegel E-Achse)',2),[]):
    idx={}
    for (k,s_) in probes:
        j=pairs.index((k%4,s_)); idx[(k,s_)]=f[j]+8*((k>=4)^fl[j])
    doct=[idx[(k,1)]^idx[((k+1)%8,-1)] for k in range(8)]
    sig=[]
    for w in fi:
        W=forms[w]
        sig.append((tuple(om(W,d,8) for d in doct), sum(om(W,doct[k],doct[(k+1)%8]) for k in range(8))))
    split[(sig[0]!=sig[1], tuple(sorted(sig)))]+=1
p("Zusatz (D4, 2 Strukturen): Oktant-Paar-Differenzen d_k; Signatur (ω(d_k, 8) je k, Σ ω(d_k, d_{k+1})) je Struktur:")
for k,v in split.most_common(6): p(f"   trennt: {k[0]}; Signaturen {k[1]}: {v}×")
p("   trennt in", sum(v for k,v in split.items() if k[0]), "von", sum(split.values()), "Fällen")
open(os.path.join(OUT,'k_kummer_wahl_out.txt'),'w').write("\n".join(lines)+"\n")
