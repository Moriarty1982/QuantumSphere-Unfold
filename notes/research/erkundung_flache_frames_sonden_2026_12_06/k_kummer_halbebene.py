# Erkundung Punkt 35 (Marc 20:19, Karte „Halbebene als Regel prüfen“).
# Regel: die Sedenion-Hälfte (Index +8) liegt auf einer Halbebene. Zwei Muster (Punkt 34): Schnitt längs E (Seiten nach Vorzeichen von B) oder längs B (nach Vorzeichen von E).
# Im flachen Bild (Port 1 = E waagrecht, Port 2 = B senkrecht) ist die Zeitumkehr T: (E, B) ↦ (E, −B) = Spiegel an der E-Achse, die Parität P: (E, B) ↦ (−E, B) = Spiegel an der B-Achse.
# Frage: welche Muster tauscht T, welche P; wie viele Klassen bleiben; was sagt G (Kern-Sonde) dazu.
import os, sys, itertools
import numpy as np
from collections import Counter
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
here=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(here,'k_kummer_zeit.py')).read().split("res={}")[0].replace("OUT = sys.argv[1]","_o = sys.argv[1]"))
lines.clear()
ang={pr:(pr[0]*45+pr[1]*16.22)%360 for pr in probes}
def side(lab_):
    idx=dict(zip(probes,lab_)); return frozenset(pr for pr in probes if idx[pr]>=8)
Tm=lambda k,s:((-k)%8,-s)     # Spiegel an der E-Achse = Zeitumkehr (B ↦ −B)
Pm=lambda k,s:((4-k)%8,-s)    # Spiegel an der B-Achse = Parität (E ↦ −E)
allp=frozenset(probes)
pats=Counter(); cls_by=defaultdict(set) if False else {}
for lab_,_,_ in sel:
    s=side(lab_); pats[s]+=1; cls_by.setdefault(s,set()).add(cls_of[lab_])
def kind(s):
    t=frozenset(Tm(*x) for x in s); q=frozenset(Pm(*x) for x in s)
    return ("T tauscht" if t==allp-s else ("T fest" if t==s else "T –"))+", "+("P tauscht" if q==allp-s else ("P fest" if q==s else "P –"))
def halfplane(s):
    order=sorted(probes,key=lambda x:ang[x]); return any(set(order[(i+j)%16] for j in range(8))==set(s) for i in range(16))
p("Muster (Punkt 34):",len(pats))
p("Verhalten unter T (Spiegel E-Achse) und P (Spiegel B-Achse):",dict(Counter(kind(s) for s in pats)))
for s in pats:
    if halfplane(s):
        ys=[np.sin(np.radians(ang[x])) for x in s]; xs=[np.cos(np.radians(ang[x])) for x in s]
        cut="längs E (Seite = Vorzeichen von B)" if all(y<0 for y in ys) or all(y>0 for y in ys) else ("längs B (Seite = Vorzeichen von E)" if all(x<0 for x in xs) or all(x>0 for x in xs) else "?")
        p(f"   Halbebene {cut}: {kind(s)}; Klassen aus Punkt 27: {len(cls_by[s])}; Zuordnungen {pats[s]}")
p("Regel „T tauscht die Hälften“ allein: Muster",sum(1 for s in pats if kind(s).startswith("T tauscht")),"von 16; mit Halbebene: 1 (Schnitt längs E).")
# Kern-Sonde (0,+) ↦ e0: unter T geht sie nach (0,−), unter P nach (4,−); ihr Bahnpartner (4,+) trägt e8.
for lab_,_,_ in sel[:1]: pass
cnt=Counter()
for lab_,_,_ in sel:
    s=side(lab_)
    if not halfplane(s): continue
    idx=dict(zip(probes,lab_))
    cnt[(kind(s), "T(Kern) trägt", "+8" if idx[Tm(0,1)]>=8 else "Okt.", "P(Kern) trägt", "+8" if idx[Pm(0,1)]>=8 else "Okt.")]+=1
p("Wohin T und P die Kern-Sonde (0,+) bringen (Halbebenen-Muster):")
for k,v in cnt.items(): p("   ",k,":",v)
# Was bleibt bei Schnitt längs E: Fano-Lage (Punkt 34)
pair_list=[(k,s_) for k in range(4) for s_ in (1,-1)]
def fano(lab_):
    idx=dict(zip(probes,lab_)); low={pr:idx[pr]%8 for pr in pair_list}
    return frozenset(t for t in itertools.combinations(pair_list,3) if all(low[x] for x in t) and low[t[0]]^low[t[1]]^low[t[2]]==0)
sE=[s for s in pats if halfplane(s) and kind(s).startswith("T tauscht")][0]
fl=Counter(fano(l) for l,_,_ in sel if side(l)==sE)
p("Schnitt längs E: verbleibende Klassen",len(cls_by[sE]),"; Fano-Lagen:",len(fl))
for f,n in fl.items():
    on_axes=sum(1 for t in f if all(x[0]%2==0 for x in t))   # Geraden nur aus E/B-Halbachsen (k = 0, 2)
    p(f"   {n} Zuordnungen: Fano-Geraden",sorted(tuple(f"{k}{'+' if s__>0 else '−'}" for k,s__ in t) for t in f),"; davon nur auf E/B:",on_axes)
open(os.path.join(OUT,'k_kummer_halbebene_out.txt'),'w').write("\n".join(lines)+"\n")
