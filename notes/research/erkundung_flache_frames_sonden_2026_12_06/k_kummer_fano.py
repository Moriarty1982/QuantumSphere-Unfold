# Erkundung Punkt 36 (Marc 20:44, Karte „Fano-Lage deuten“).
# Nach Punkt 35 (Halbebene längs E, T tauscht die Hälften) bleiben 2 Klassen, getrennt durch die Fano-Lage auf den Halbachsen-Paaren.
# Frage: welche Abbildung führt die eine Lage in die andere, ist das ein Spiegel (Händigkeit) oder etwas anderes, und wählt G / die linken Kanten eine davon?
import os, sys, itertools
import numpy as np
from collections import Counter
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
here=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(here,'k_kummer_halbebene.py')).read().split("open(os.path.join(OUT,'k_kummer_halbebene_out.txt')")[0]
exec(src.replace("OUT = sys.argv[1]","_o = sys.argv[1]"))
lines.clear()
pair_names=lambda pr:f"{pr[0]}{'+' if pr[1]>0 else '−'}"
selE=[l for l,_,_ in sel if side(l)==sE]
F=sorted({fano(l) for l in selE},key=lambda f:sorted(map(sorted,f)))
p("Schnitt längs E: Zuordnungen",len(selE),"; Fano-Lagen",len(F))
pts=[pr for pr in pair_list if pr!=(0,1)]
maps=[]
for perm in itertools.permutations(pts):
    m=dict(zip(pts,perm))
    if frozenset(frozenset(m[x] for x in l) for l in map(frozenset,F[0]))==frozenset(map(frozenset,F[1])): maps.append(m)
inv=[m for m in maps if all(m[m[x]]==x for x in pts)]
p("Abbildungen der 7 Halbachsen-Paare, die Lage 1 in Lage 2 führen:",len(maps),"; davon Involutionen:",len(inv))
for m in inv: p("   ",{pair_names(x):pair_names(y) for x,y in m.items() if x!=y})
# Kandidat: Tausch der zwei Sonden auf den Lichtlinien-Halbachsen (k ungerade), E/B-Sonden fest — bei k = 1 ist das der Tausch M ↔ T
sw=lambda k,s:(k,-s) if k%2==1 else (k,s)
selset={l for l,_,_ in sel}
res=Counter()
for l in selE:
    idx=dict(zip(probes,l)); l2=tuple(idx[sw(*pr)] for pr in probes)
    res[(l2 in selset, side(l2)==sE if l2 in selset else None, (fano(l2)!=fano(l)) if l2 in selset else None, cls_of.get(l2)!=cls_of[l] if l2 in selset else None)]+=1
p("Tausch der Sonden-Paare auf den Lichtlinien (s ↦ −s für k = 1, 3, 5, 7; bei k = 1 Tausch M ↔ T):")
p("   (bleibt HC-Regel, gleiches Seiten-Muster, andere Fano-Lage, andere Klasse):",dict(res))
# nur M ↔ T (k = 1) bzw. nur eine Lichtlinie
for ks,nm in (((1,),"nur k = 1 (M ↔ T)"),((1,5),"Lichtlinie L1 (k = 1, 5)"),((3,7),"Lichtlinie L2 (k = 3, 7)")):
    sw2=lambda k,s,ks=ks:(k,-s) if k in ks else (k,s)
    r=Counter()
    for l in selE:
        idx=dict(zip(probes,l)); l2=tuple(idx[sw2(*pr)] for pr in probes)
        r[l2 in selset and side(l2)==sE]+=1
    p(f"   {nm}: bleibt in der Auswahl {dict(r)}")
# Spiegel (Händigkeit): Gegen-Algebra e_i e_j ↦ e_j e_i lässt die Geraden-Menge fest ⇒ Fano-Lage ist keine Händigkeit
p("Gegen-Algebra (Spiegel der Multiplikation, x·y ↦ y·x) ändert nur Vorzeichen, nicht die Geraden: die Fano-Lage ist keine Händigkeit.")
# G / linke Kanten: Umläufe der vier Kreise (Punkt 33) und G-Hebung sind in beiden Lagen gleich
Tt=np.zeros((16,16),int)
for a in range(16):
    for b in range(16):
        if a!=b: Tt[a,b]=int(round(S(E[a^b],E[a])[b]))
def hol4(l):
    idx=dict(zip(probes,l)); out=[]
    adj={pr:[] for pr in probes}
    for x,y in oct_edges+bp_edges: adj[x].append(y); adj[y].append(x)
    seen=set()
    for s0 in probes:
        if s0 in seen: continue
        c=[s0]; seen.add(s0); prev=None; cur=s0
        while True:
            nx=[x for x in adj[cur] if x!=prev and x not in seen]
            if not nx: break
            prev,cur=cur,nx[0]; c.append(cur); seen.add(cur)
        h=1
        for i in range(len(c)): h*=Tt[idx[c[i]],idx[c[(i+1)%len(c)]]]
        out.append(h)
    return tuple(out)
p("Linke Kanten, Umläufe der vier Kreise je Fano-Lage:",{i:dict(Counter(hol4(l) for l in selE if fano(l)==f)) for i,f in enumerate(F)})
open(os.path.join(OUT,'k_kummer_fano_out.txt'),'w').write("\n".join(lines)+"\n")
