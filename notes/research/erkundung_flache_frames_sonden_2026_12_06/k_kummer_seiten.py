# Erkundung Punkt 34 (Marc 20:15, Karte „Bits als Seiten deuten“).
# In jeder Zuordnung trägt von jedem Bahnpaar (k, s) / (k+4, s) genau ein Mitglied die Sedenion-Hälfte (Index +8). Welche Sonden das sind ( „Seite“ H8),
# und ob die 32 Klassen aus Punkt 27 genau diese Seiten-Muster sind, wird hier gezählt; dazu die Lage der Muster im Bild (Halbebene, E/B, Lichtlinien).
import os, sys, itertools
import numpy as np
from collections import Counter
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
here=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(here,'k_kummer_zeit.py')).read().split("res={}")[0].replace("OUT = sys.argv[1]","_o = sys.argv[1]"))
lines.clear()
p("Klassen aus Punkt 27:",len(orbits),"; Zuordnungen:",len(sel))
ang={pr:(pr[0]*45+pr[1]*16.22)%360 for pr in probes}
order=sorted(probes,key=lambda x:ang[x])
def side(lab_):
    idx=dict(zip(probes,lab_)); return frozenset(pr for pr in probes if idx[pr]>=8)
per=Counter(); cls_side={}
for lab_,_,_ in sel:
    s=side(lab_); per[s]+=1; cls_side.setdefault(cls_of[lab_],set()).add(s)
p("verschiedene Seiten-Muster H8 (8 Sonden mit Index ≥ 8):",len(per),"; Zuordnungen je Muster:",dict(Counter(per.values())))
p("Seiten-Muster je Klasse:",dict(Counter(len(v) for v in cls_side.values())),"; Klassen je Muster:",
  dict(Counter(sum(1 for v in cls_side.values() if s in v) for s in per)))
def word(s): return "".join(("8" if pr in s else "·") for pr in order)
def desc(s):
    ks=Counter(pr[0] for pr in s)
    halfplane=any(set(order[(i+j)%16] for j in range(8))==set(s) for i in range(16))
    # Anteil an E (k=0,4), B (2,6), Lichtlinien (1,3,5,7) — Halbachse der Sonde
    e=sum(1 for pr in s if pr[0]%4==0); b=sum(1 for pr in s if pr[0]%4==2); l=sum(1 for pr in s if pr[0]%2==1)
    sym=[]
    for nm,g in (("Drehung 90°",lambda k,s_:((k+2)%8,s_)),("Spiegel E",lambda k,s_:((-k)%8,-s_)),("Spiegel B",lambda k,s_:((4-k)%8,-s_)),
                 ("Drehung 45°",lambda k,s_:((k+1)%8,s_)),("s ↦ −s",lambda k,s_:(k,-s_))):
        img=frozenset(g(*pr) for pr in s); comp=frozenset(probes)-s
        sym.append(nm+(" fest" if img==s else (" tauscht Seiten" if img==comp else " –")))
    return f"Halbebene {halfplane}; auf E {e}, B {b}, Lichtlinien {l}; " + ", ".join(sym)
p("")
p("Muster in Winkel-Reihenfolge ab 0° (8 = Sonde trägt Sedenion-Hälfte), mit Lage:")
for s,n in sorted(per.items(),key=lambda x:word(x[0])):
    p(f"   {word(s)}  ({n})  {desc(s)}")
# Bits: je Halbachsen-Paar (k mod 4, s) welches Mitglied (k < 4 oder k ≥ 4) die +8 trägt
p("")
pair_list=[(k,s_) for k in range(4) for s_ in (1,-1)]
bitv=Counter()
for s in per:
    bitv[tuple(int((k+4,s_) in s) for k,s_ in pair_list)]+=1
M=np.array([list(b) for b in bitv]); 
def rank2(A):
    A=[int("".join(map(str,r)),2) for r in A]; r=0
    for bit in reversed(range(8)):
        piv=[x for x in A if (x>>bit)&1]
        if not piv: continue
        pv=piv[0]; A=[x^pv if ((x>>bit)&1 and x!=pv) else x for x in A if x!=pv]; r+=1
    return r
p("Bits je Bahnpaar (k = 0..3, s = ±; 1 = Mitglied bei k+4 trägt +8): Muster bilden affinen Raum der Dimension",rank2((M[1:]^M[0]).tolist()),"über F2 (16 = 2^4)")
fixed=[pair_list[i] for i in range(8) if len(set(M[:,i]))==1]
p("   feste Bits (in allen Mustern gleich):",fixed)
# lineare Bedingungen über F2
sols=[]
for c in itertools.product([0,1],repeat=9):
    a=np.array(c[:8]); b0=c[8]
    if a.any() and all((a@m)%2==b0 for m in M): sols.append((tuple(a),b0))
p("   lineare Bedingungen a·bits = b über F2, die alle Muster erfüllen:",len(sols))
for a,b0 in sols: p("     ",{pair_list[i]:1 for i in range(8) if a[i]},"=",b0)
# Was trennt die zwei Klassen mit gleichem Seiten-Muster? GL(3,2)-feste Größe: welche Halbachsen-Paare (k mod 4, s) liegen mit Index-Unterteil
# auf einer Fano-Geraden (a ⊕ b ⊕ c = 0, alle ≠ 0)
p("")
def fano_triples(lab_):
    idx=dict(zip(probes,lab_)); low={pr:idx[pr]%8 for pr in pair_list}
    return frozenset(t for t in itertools.combinations(pair_list,3) if all(low[x] for x in t) and low[t[0]]^low[t[1]]^low[t[2]]==0)
rep={}
for lab_,_,_ in sel: rep.setdefault(cls_of[lab_],lab_)
by_side={}
for c,lab_ in rep.items(): by_side.setdefault(side(lab_),[]).append(c)
diff=Counter(); ft_all=Counter()
for s_,cs in by_side.items():
    f1,f2=fano_triples(rep[cs[0]]),fano_triples(rep[cs[1]]); ft_all[f1]+=1; ft_all[f2]+=1
    diff[(f1==f2, len(f1), len(f2))]+=1
p("Zwei Klassen je Muster: gleiche Fano-Geraden auf den Halbachsen-Paaren?",dict(diff))
p("verschiedene Fano-Lagen über alle 32 Klassen:",len(ft_all),"; Häufigkeiten:",dict(Counter(ft_all.values())))
for ft,n in ft_all.items():
    p("   ",n,"Klassen:",sorted(tuple(f"{k}{'+' if s__>0 else '−'}" for k,s__ in t) for t in ft))
open(os.path.join(OUT,'k_kummer_seiten_out.txt'),'w').write("\n".join(lines)+"\n")
