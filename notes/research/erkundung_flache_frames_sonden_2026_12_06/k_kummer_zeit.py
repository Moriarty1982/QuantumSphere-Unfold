# Erkundung Punkt 28 (Marc 19:21, Karte „Zeitmatrix als Kriterium“).
# Zeitmatrix A_pq = Vorzeichen s in e_p e_q = s·e_{p⊕q} (Sedenion-Tafel, Cayley-Dickson-Basis), gelesen in Umlaufrichtung (p vor q gegen den Uhrzeigersinn).
# Kriterium (Punkte 9, 14, 15): es gibt lokale Zeitrichtungen τ_p = ±1 mit τ_p τ_q A_pq = +1 auf allen Oktant-Paaren ((k,+),(k+1,−)) und allen Bahnpaaren ((k,s),(k+4,s)),
# also jede Schleife trägt eine gerade Zahl von −1 (Harary). Lesart: Rahmenwechsel = Vorzeichenwahl je Sonde.
import os, sys, itertools
import numpy as np
from collections import Counter
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
src=os.path.join(os.path.dirname(os.path.abspath(__file__)),'k_kummer_regel.py')
code=open(src).read().split('p("Zuordnungen, die die Regel erfüllen')[0]
exec(code)
lines.clear()
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'k_viertel.py')).read().split("for n in (8,16):")[0])
S=cd_mult(16); E=np.eye(16)
sgn=np.zeros((16,16),int)
for a in range(16):
    for b in range(16):
        v=S(E[a],E[b]); k=int(np.argmax(np.abs(v))); assert k==a^b; sgn[a,b]=int(round(v[k]))
oct_edges=[((k,1),((k+1)%8,-1)) for k in range(8)]
bp_edges=[((k,s),((k+4)%8,s)) for k in range(4) for s in (1,-1)]
def balanced(idx,edges):
    # Graph mit Kantenvorzeichen, Zweifärbung per BFS
    adj={pr:[] for pr in probes}
    for p_,q in edges:
        w=sgn[idx[p_],idx[q]]; adj[p_].append((q,w)); adj[q].append((p_,w))
    tau={}
    for s0 in probes:
        if s0 in tau: continue
        tau[s0]=1; st=[s0]
        while st:
            a=st.pop()
            for b,w in adj[a]:
                want=tau[a]*w
                if b not in tau: tau[b]=want; st.append(b)
                elif tau[b]!=want: return False
    return True
# Klassen aus Punkt 27 neu aufbauen
GLsel=[]
seen=set(); orbits=[]; selset={s[0] for s in sel}
cls_of={}
for lab_,WE,WB in sel:
    if lab_ in seen: continue
    orb=set()
    for B in GL3:
        img=tuple(act(B,a) for a in lab_)
        if img in selset: orb.add(img)
    for o in orb: cls_of[o]=len(orbits)
    seen|=orb; orbits.append(lab_)
p("Klassen aus Punkt 27:",len(orbits),"; Zuordnungen:",len(sel))
res={}
for name,edges in [("nur Oktant-Paare",oct_edges),("nur Bahnpaare",bp_edges),("Oktant-Paare + Bahnpaare",oct_edges+bp_edges)]:
    ok=[lab_ for lab_,_,_ in sel if balanced(dict(zip(probes,lab_)),edges)]
    per=Counter(cls_of[l] for l in ok)
    p(f"{name}: zulässige Zuordnungen {len(ok)} von {len(sel)}; Klassen mit mindestens einer zulässigen {len(per)} von {len(orbits)}; "
      f"Klassen ganz zulässig {sum(1 for c,n in per.items() if n==168)}")
    res[name]=(ok,per)
ok,per=res["Oktant-Paare + Bahnpaare"]
p("Verteilung je Klasse (zulässige von 168):",dict(Counter(per.get(c,0) for c in range(len(orbits)))))
# Zyklen-Struktur des Graphen
lab_=sel[0][0]; 
p("Graph Oktant-Paare + Bahnpaare: 16 Kanten, jeder Knoten Grad 2 ⇒ Kreise; Kreislängen:",
  sorted(Counter(len(c) for c in [[1]]).elements()) if False else "siehe unten")
# Kreise bestimmen
adj={pr:[] for pr in probes}
for p_,q in oct_edges+bp_edges: adj[p_].append(q); adj[q].append(p_)
seenp=set(); cyc=[]
for s0 in probes:
    if s0 in seenp: continue
    c=[s0]; seenp.add(s0); prev=None; cur=s0
    while True:
        nxt=[x for x in adj[cur] if x!=prev and (x not in seenp or (x==s0 and len(c)>2))]
        if not nxt: break
        n_=nxt[0]
        if n_==s0: break
        c.append(n_); seenp.add(n_); prev,cur=cur,n_
    cyc.append(c)
p("   Kreise:",[len(c) for c in cyc])
open(os.path.join(OUT,'k_kummer_zeit_out.txt'),'w').write("\n".join(lines)+"\n")

# Orientierungsfreie Fassung: Umlauf-Vorzeichen (Holonomie) h = Π s(c_i, c_{i+1}) entlang jedes Kreises in Laufrichtung.
# Umkehr der Laufrichtung ändert h um (−1)^(Zahl der Kanten ohne e0); in allen Kreisen gerade ⇒ h ist richtungsunabhängig.
def holonomies(idx):
    out=[]
    for c in cyc:
        h=1
        for i in range(len(c)):
            h*=sgn[idx[c[i]],idx[c[(i+1)%len(c)]]]
        hr=1; cr=c[::-1]
        for i in range(len(cr)):
            hr*=sgn[idx[cr[i]],idx[cr[(i+1)%len(cr)]]]
        assert h==hr
        out.append(h)
    return tuple(out)
hc=Counter(); perc={}
for lab_,_,_ in sel:
    h=holonomies(dict(zip(probes,lab_))); hc[h]+=1; perc.setdefault(cls_of[lab_],Counter())[h]+=1
p("Umlauf-Vorzeichen der 4 Kreise (Oktant-Paar, Bahnpaar, Oktant-Paar, Bahnpaar), richtungsunabhängig geprüft:")
for h,n in hc.most_common(): p(f"   {h}: {n} Zuordnungen")
allpos=[c for c,cn in perc.items() if cn.get((1,1,1,1),0)==168]
somepos=[c for c,cn in perc.items() if cn.get((1,1,1,1),0)>0]
p(f"   Klassen mit allen Umläufen +1 (positive Zeit nach Rahmenwechsel): ganz {len(allpos)}, teilweise {len(somepos)} von {len(orbits)}")
p("   Hinweis: Vorzeichenwechsel einzelner Basisvektoren heben sich im Umlauf heraus (jede Sonde kommt zweimal vor); h ist damit auch unter Oktonion-Automorphismen fest.")
open(os.path.join(OUT,'k_kummer_zeit_out.txt'),'w').write("\n".join(lines)+"\n")

# Ist das eine Eigenschaft der Sedenion-Tafel allein? Umlauf p → q → q⊕8 → p⊕8 → p für alle Paare
hh=Counter()
for a in range(16):
    for b in range(16):
        if b in (a,a^8): continue
        h=sgn[a,b]*sgn[b,b^8]*sgn[b^8,a^8]*sgn[a^8,a]
        kern=(0 in (a,b,a^8,b^8))
        hh[(kern,h)]+=1
p("Tafel allein, Umlauf p → q → q⊕8 → p⊕8 (alle 224 geordneten Paare): (enthält Kern-Paar {e0,e8}, Vorzeichen) →",dict(hh))
open(os.path.join(OUT,'k_kummer_zeit_out.txt'),'w').write("\n".join(lines)+"\n")
