# Erkundung Punkt 33 (Marc 20:10, Karte „Zeitmatrix aus G neu bauen“).
# Zeitmatrix aus linken Kanten (Punkt 32): Schritt p → q trägt das Vorzeichen T_pq mit e_{p⊕q}·e_p = T_pq·e_q (L(e_d) bewegt p nach q).
# T ist antisymmetrisch (L_d² = −1). Fragen: (1) Kriterium aus Punkt 28 (Oktant-Paare + Bahnpaare, Rahmenwechsel); (2) volle Matrix auf allen 120 Sonden-Paaren,
# Schalt-Klasse (bis auf Rahmenwechsel) über Dreiecks-Umläufe in Winkel-Reihenfolge: trennt sie die 32 Klassen aus Punkt 27?
import os, sys, itertools
import numpy as np
from collections import Counter
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
here=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(here,'k_kummer_zeit.py')).read().split("res={}")[0].replace("OUT = sys.argv[1]","_o = sys.argv[1]"))
lines.clear()
T=np.zeros((16,16),int)
for p_ in range(16):
    for q in range(16):
        if p_==q: continue
        v=S(E[p_^q],E[p_]); T[p_,q]=int(round(v[q]))
p("Zeitmatrix aus G (linke Kanten): antisymmetrisch:",bool((T==-T.T).all()),"; ternär, Diagonale 0")
p("Klassen aus Punkt 27:",len(orbits),"; Zuordnungen:",len(sel))
# Winkel-Reihenfolge der Sonden: Halbachse k·45° ± 16,22°
ang={pr:(pr[0]*45+pr[1]*16.22)%360 for pr in probes}
order=sorted(probes,key=lambda x:ang[x])
pos={pr:i for i,pr in enumerate(order)}
adj={pr:[] for pr in probes}
for p_,q in oct_edges+bp_edges: adj[p_].append(q); adj[q].append(p_)
seenp=set(); cyc=[]
for s0 in probes:
    if s0 in seenp: continue
    c=[s0]; seenp.add(s0); prev=None; cur=s0
    while True:
        nxt=[x for x in adj[cur] if x!=prev and x not in seenp]
        if not nxt: break
        prev,cur=cur,nxt[0]; c.append(cur); seenp.add(cur)
    cyc.append(c)
def hol(idx,c):
    h=1
    for i in range(len(c)): h*=T[idx[c[i]],idx[c[(i+1)%len(c)]]]
    return h
cnt=Counter()
for lab_,_,_ in sel:
    idx=dict(zip(probes,lab_)); cnt[tuple(hol(idx,c) for c in cyc)]+=1
p("(1) Umläufe der vier Kreise (Oktant-Paar, Bahnpaar, …):",dict(cnt))
p("    ⇒ im Vektorbild alle vier −1 (wie Punkt 29), im Spinor-Bild alle −ω = volle G-Drehung (Punkt 31): das Kriterium wählt keine Klasse.")
# (2) volle Matrix: Dreiecke in Winkel-Reihenfolge
tris=list(itertools.combinations(order,3))
sig=Counter(); per_cls={}
for lab_,_,_ in sel:
    idx=dict(zip(probes,lab_))
    v=tuple(hol(idx,list(t)) for t in tris)
    sig[v]+=1; per_cls.setdefault(cls_of[lab_],set()).add(v)
p(f"(2) volle Matrix auf allen 120 Paaren, Schalt-Klasse über die 560 Dreiecks-Umläufe (Winkel-Reihenfolge):")
p(f"    verschiedene Schalt-Klassen über alle 5376 Zuordnungen: {len(sig)}; Größen:",dict(Counter(sig.values())))
p(f"    je Klasse aus Punkt 27 verschiedene Schalt-Klassen:",dict(Counter(len(s) for s in per_cls.values())))
shared=Counter()
for v in sig:
    shared[sum(1 for s in per_cls.values() if v in s)]+=1
p("    eine Schalt-Klasse kommt in so vielen der 32 Klassen vor:",dict(shared))
# Anteil positiver Dreiecke je Schalt-Klasse (Maß für „positive Zeit“)
pos_frac=Counter()
for v,n in sig.items(): pos_frac[sum(1 for x in v if x>0)]+=n
p("    positive Dreiecke (von 560) über die Zuordnungen:",dict(sorted(pos_frac.items())))
# Vergleich mit der Vorzeichentafel aus Punkt 28 (Produkt e_p e_q)
sig2=Counter()
for lab_,_,_ in sel:
    idx=dict(zip(probes,lab_)); sig2[tuple(int(np.prod([sgn[idx[a],idx[b]] for a,b in [(t[0],t[1]),(t[1],t[2]),(t[2],t[0])]])) for t in tris)]+=1
p("    zum Vergleich Tafel aus Punkt 28 (e_p e_q): verschiedene Schalt-Klassen",len(sig2))
open(os.path.join(OUT,'k_kummer_zeit_g_out.txt'),'w').write("\n".join(lines)+"\n")
# (3) Hängt die Schalt-Klasse an der Vorzeichen-Konvention der Basis? Wechsel e_a ↦ ε_a e_a (e0, e8 fest, sonst ändert G sein Vorzeichen):
# T_pq ↦ ε_{p⊕q} ε_p ε_q T_pq. Der Faktor ε_{p⊕q} hängt an der Kante, nicht an der Sonde ⇒ Dreiecke können kippen.
rng=np.random.default_rng(1)
def partition(Tm):
    lab_of={}
    for lab_,_,_ in sel:
        idx=dict(zip(probes,lab_))
        v=tuple(int(np.prod([Tm[idx[a],idx[b]] for a,b in [(t[0],t[1]),(t[1],t[2]),(t[2],t[0])]])) for t in tris)
        lab_of.setdefault(v,[]).append(lab_)
    return {frozenset(g) for g in lab_of.values()}, lab_of
P0,_=partition(T)
p("(3) Basis-Vorzeichen ε (e0, e8 fest), 5 zufällige Konventionen:")
for r in range(5):
    eps=np.ones(16,int); eps[[a for a in range(1,16) if a!=8]]=rng.choice([-1,1],14)
    Te=np.array([[eps[a^b]*eps[a]*eps[b]*T[a,b] for b in range(16)] for a in range(16)])
    Pe,lo=partition(Te)
    same_cls=Counter(len({cls_of[l] for l in g}) for g in Pe)
    p(f"    Konvention {r+1}: Schalt-Klassen {len(Pe)}, gleiche Einteilung wie Standard: {Pe==P0}; Klassen aus Punkt 27 je Schalt-Klasse: {dict(same_cls)}")
# Konventionsfrei sind Umläufe, in denen jede Bewegung d = p⊕q gerade oft vorkommt (z. B. die Vierer-Kreise d, 8, d, 8).
open(os.path.join(OUT,'k_kummer_zeit_g_out.txt'),'w').write("\n".join(lines)+"\n")
