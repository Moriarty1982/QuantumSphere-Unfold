# Erkundung Punkt 53 (ohne Vorab-Notiz): die 42 Zwei-Index-Kreise (Kanten k, k', k, k') im Assessor-Graph
import os, collections, itertools
import numpy as np
_C=os.path.abspath(__file__)
src=open(os.path.join(os.path.dirname(_C),'k_gemischt.py')).read().split('p("")\np("Alle 16 Seitenmuster')[0]
exec(src); lines.clear()
two=[c for c in ca if typ(c)==2]
p(f"Zwei-Index-Kreise: {len(two)}")
def sub(c):
    k=c[0]^c[1]; kp=c[1]^c[2]; return tuple(sorted({0,k,kp,k^kp}))
subs=collections.Counter(sub(c) for c in two)
p(f"Untergruppen V = {{0, k, k′, k⊕k′}}: {len(subs)} verschiedene, je {sorted(set(subs.values()))} Kreis(e)")
p("  Lage: jedes V hat ein unteres Element m = k⊕k′ (1–7) und zwei obere k, k′:",all(sum(1 for x in V if 0<x<8)==1 and 8 not in V for V in subs))
ms=collections.Counter(min(x for x in V if x>0) for V in subs); p("  unteres Element m je V:",dict(sorted(ms.items())))
p("  Kreis = Nebenklasse p ⊕ V (vier Knoten):",all(set(c)=={c[0]^v for v in sub(c)} for c in two))
cos=collections.Counter(sub(c) for c in two)
allV=[V for V in itertools.combinations(range(16),4) if 0 in V and all((a^b) in V for a in V for b in V)]
cand=[(V,m) for V in allV for m in [min(x for x in V if x>0)] if sum(1 for x in V if 0<x<8)==1 and 8 not in V]
p(f"  alle Untergruppen der Ordnung 4 mit genau einem unteren Element und ohne 8: {len(cand)}; davon tragen Assessor-Kreise: {len(subs)}")
p("")
p("Gemischter Umlauf (eine Kante rechts, Muster LLLR): auf welchen der 16 Richtungen ist H = +1?")
plus=collections.Counter()
rel=collections.Counter()
for c in two:
    d=np.diag(holo(c,list("LLLR"))); P=frozenset(np.where(d>0)[0].tolist()); plus[len(P)]+=1
    V=set(sub(c)); cs=set(c)
    rel[(P>=cs, P>=V, P==cs|V, P==cs|V|{x^8 for x in cs|V})]+=1
p("  Anzahl +1-Richtungen:",dict(plus))
p("  (Kreis ⊆ +1, V ⊆ +1, +1 = Kreis ∪ V, +1 = Kreis ∪ V ∪ Bahnpartner):",dict(rel))
ex=two[0]; d=np.diag(holo(ex,list("LLLR"))); p(f"  Beispiel {ex}, V = {sub(ex)}: +1 auf {np.where(d>0)[0].tolist()}")
p("")
p("Vergleich Punkt 29 (Kummer-Kreise mit Kanten 8 und d, Kern-Kreis {0, 8, d, d⊕8}): gemischt +1 genau auf dem Kern-Kreis.")
p("Hier: Kreis-Untergruppe V enthält 0, aber nicht 8. Ist +1-Menge eine Untergruppe-Vereinigung?")
for c in two[:3]:
    d=np.diag(holo(c,list("LLLR"))); P=sorted(np.where(d>0)[0].tolist())
    closed=all((a^b) in P for a in P for b in P); p(f"  {c}: +1 = {P}, unter ⊕ abgeschlossen: {closed}")
clos=collections.Counter()
for c in two:
    d=np.diag(holo(c,list("LLLR"))); P=set(np.where(d>0)[0].tolist()); clos[all((a^b) in P for a in P for b in P)]+=1
p("  abgeschlossen (Untergruppe der Ordnung 8):",dict(clos))
p("")
p("Box-Kites: jeder Zwei-Index-Kreis nutzt zwei Box-Kites; Paare von Box-Kites:")
kp=collections.Counter(tuple(sorted(kites_of(c))) for c in two); p("  ",dict(kp))
p("  Anzahl verschiedener Box-Kite-Paare:",len(kp),"von",21)
p("")
p("All-L: H = −1 auf allen 16 ⇔ L_k und L_k′ antivertauschen:",all(np.allclose(L[c[0]^c[1]]@L[c[1]^c[2]]+L[c[1]^c[2]]@L[c[0]^c[1]],0) for c in two))
p("Kontrolle Basis-Vorzeichen: bei Kanten (k,k′,k,k′) kürzt sich Π s_k = s_k² s_k′² = 1 ⇒ Ergebnis basisunabhängig (Punkt 52).")
open(os.path.join(os.path.dirname(_C),'k_zweiindex_out.txt'),'w').write("\n".join(lines)+"\n")
p("")
p("Die zwei −1-Richtungen beim Umlauf mit genau einer abweichenden Kante (alle 8 Muster, alle 42 Kreise):")
chk=collections.Counter()
for pat in ["LLLR","LLRL","LRLL","RLLL","RRRL","RRLR","RLRR","LRRR"]:
    for c in two:
        d=np.diag(holo(c,list(pat))); M=set(np.where(d<0)[0].tolist())
        odd=[i for i in range(4) if pat[i]!=collections.Counter(pat).most_common(1)[0][0]][0]
        kf=c[odd]^c[(odd+1)%4]
        chk[(pat, M=={0,kf})]+=1
p("  (Muster, −1 genau auf {e₀, e_k} mit k = Index der abweichenden Kante):",dict(chk))
p("  Abweichende Kante in der Mitte (Kante 2 oder 3): −1-Menge allgemein:")
gen=collections.Counter()
for pat in ["LLLR","LLRL","LRLL","RLLL","RRRL","RRLR","RLRR","LRRR"]:
    for c in two:
        d=np.diag(holo(c,list(pat))); M=set(np.where(d<0)[0].tolist())
        maj=collections.Counter(pat).most_common(1)[0][0]; odd=[i for i in range(4) if pat[i]!=maj][0]
        kf=c[odd]^c[(odd+1)%4]; V=set(sub(c)); m=min(x for x in V if 0<x<8)
        x=0 if odd in (0,3) else m
        gen[(pat, M=={x,x^kf}, M<=V)]+=1
p("  (Muster, −1 genau auf {e_x, e_{x⊕k}} mit x = 0 bei Randkante bzw. x = m = k⊕k′ bei Mittelkante, −1-Menge ⊆ V):",dict(gen))
p("  Lesart: der gemischte Umlauf dreht genau zwei Richtungen um, beide in der Untergruppe V des Kreises: {e₀, e_k} (k = Index der Kante, die die Seite wechselt), wenn diese Kante am Start liegt, sonst {e_m, e_{m⊕k}}; die 14 übrigen kehren zurück.")
open(os.path.join(os.path.dirname(_C),'k_zweiindex_out.txt'),'w').write("\n".join(lines)+"\n")
p("")
mp=collections.defaultdict(set)
for c in two: mp[sub(c)].add(tuple(sorted(kites_of(c))))
p("Zuordnung Untergruppe V → Box-Kite-Paar eindeutig und bijektiv (21 ↔ 21):",all(len(v)==1 for v in mp.values()) and len({next(iter(v)) for v in mp.values()})==21)
open(os.path.join(os.path.dirname(_C),'k_zweiindex_out.txt'),'w').write("\n".join(lines)+"\n")
