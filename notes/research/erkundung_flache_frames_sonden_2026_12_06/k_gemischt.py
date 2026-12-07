# Erkundung Punkt 52 (ohne Vorab-Notiz): gemischte Kanten (L/R) auf den Assessor-Vierer-Kreisen aus H517
import os, collections, itertools
import numpy as np
_C=os.path.abspath(__file__)
src=open(os.path.join(os.path.dirname(_C),'nullteiler_drehung_h517','k748_nullteiler_drehung_h517.py')).read().split('res={}')[0]
exec(src); lines.clear()
ca=cycles(units,4,lambda a,b:(a,b) in A)
def typ(c): return len({c[i]^c[(i+1)%4] for i in range(4)})
# Box-Kites: Zusammenhangskomponenten des "Ko-Assessor"-Graphen (Assessoren a,b mit Nullteiler-Produkt zwischen ihren Diagonalen)
diagv={k:v for k,v in [((i,j,s),E[i]+s*E[j]) for i,j in itertools.combinations(range(1,16),2) for s in (1,-1)]}
co=collections.defaultdict(set)
for (k1,x),(k2,y) in itertools.product(diagv.items(),repeat=2):
    if k1 in zd and k2 in zd and np.allclose(mul(x,y),0): co[k1[:2]].add(k2[:2])
seen=set(); kites=[]
for a in ass:
    if a in seen: continue
    comp=set(); st=[a]
    while st:
        u=st.pop()
        if u in comp: continue
        comp.add(u); st.extend(co[u]-comp)
    seen|=comp; kites.append(sorted(comp))
p(f"Box-Kites (Komponenten der Ko-Assessor-Beziehung): {len(kites)}, Größen {[len(k) for k in kites]}")
kite_of={a:i for i,k in enumerate(kites) for a in k}
def kites_of(c):
    return {kite_of[tuple(sorted((c[i],c[(i+1)%4])))] for i in range(4)}
p("")
p("Alle 16 Seitenmuster (Kante 1..4 links/rechts) auf den 210 Vierer-Kreisen:")
p("  Muster  Start zurück  ganze Bahn +1  (davon Typ 2 Indizes / 4 Indizes)  ganze Bahn in einem Box-Kite")
for sides in itertools.product("LR",repeat=4):
    st=0; full=[]
    for c in ca:
        d=np.diag(holo(c,list(sides)))
        if d[c[0]]>0: st+=1
        if all(d[v]>0 for v in c): full.append(c)
    t=collections.Counter(typ(c) for c in full); onek=sum(len(kites_of(c))==1 for c in full)
    p(f"  {''.join(sides)}    {st:3d}           {len(full):3d}            ({t.get(2,0)} / {t.get(4,0)})                     {onek}")
p("")
alt=[c for c in ca if all(np.diag(holo(c,["L","R","L","R"]))[v]>0 for v in c)]
p(f"Die 18 Kreise (LRLR): {alt}")
p("Typ (verschiedene Indizes):",dict(collections.Counter(typ(c) for c in alt)))
p("Kanten-Indizes k = p⊕q:",[tuple(c[i]^c[(i+1)%4] for i in range(4)) for c in alt])
p("Box-Kites je Kreis:",[sorted(kites_of(c)) for c in alt])
p("Kreise je Box-Kite (LRLR, ganze Bahn):",dict(collections.Counter(min(kites_of(c)) for c in alt if len(kites_of(c))==1)))
p("Alle Typ-2-Kreise (42) je Box-Kite:",dict(collections.Counter(len(kites_of(c)) for c in ca if typ(c)==2)))
alt_RL=[c for c in ca if all(np.diag(holo(c,["R","L","R","L"]))[v]>0 for v in c)]
p(f"Start mit R (RLRL): {len(alt_RL)} Kreise, gleiche Menge wie LRLR: {set(alt)==set(alt_RL)}")
d16=collections.Counter(int(np.sum(np.diag(holo(c,['L','R','L','R']))>0)) for c in alt)
p("LRLR auf den 18: Anzahl +1 über alle 16 Richtungen:",dict(d16))
ok8=[c for c in alt if np.diag(holo(c,['L','R','L','R']))[0]>0 and np.diag(holo(c,['L','R','L','R']))[8]>0]
p("davon mit Kern e0, e8 ebenfalls +1:",len(ok8))
open(os.path.join(os.path.dirname(_C),'k_gemischt_out.txt'),'w').write("\n".join(lines)+"\n")
cnt=collections.Counter(v for c in alt for v in c)
p("Häufigkeit der Einheiten in den 18 Kreisen:",dict(sorted(cnt.items())))
p("Nicht beteiligte Einheiten:",[u for u in units if u not in cnt])
p("")
p("Konvention: Vorzeichenwechsel der Basis e_k → s_k e_k (s_k = ±1). Dann L(e_k) → s_k D L(e_k) D, R ebenso; H → (Π s_k über die Kanten) · D H D = ±H.")
p("Prüfung mit 200 zufälligen Vorzeichen-Mustern (Saat 52): Anzahl 'ganze Bahn +1' und 'H auf dem Kreis konstant (±1)' je Seitenmuster")
rng=np.random.default_rng(52)
pats=[tuple(s) for s in ("LLLL","LLLR","LRLR","LRRL","LLRR")]
Ls,Rs=list(L),list(R)
res52={pt:[] for pt in pats}
for trial in range(200):
    s=np.where(rng.random(16)<0.5,-1,1); s[0]=1; D=np.diag(s)
    Lt=[s[k]*D@Ls[k]@D for k in range(16)]; Rt=[s[k]*D@Rs[k]@D for k in range(16)]
    for pt in pats:
        full=0; const=0
        for c in ca:
            H=E.copy()
            for i in range(4):
                k=c[i]^c[(i+1)%4]; H=(Lt if pt[i]=="L" else Rt)[k]@H
            d=np.diag(H)[list(c)]
            full+=all(d>0); const+=(abs(d.sum())==4)
        res52[pt].append((full,const))
for pt in pats:
    f=[x[0] for x in res52[pt]]; c=[x[1] for x in res52[pt]]
    p(f"  {''.join(pt)}: ganze Bahn +1 von {min(f)} bis {max(f)}; H konstant auf dem Kreis: {sorted(set(c))}")
p("Kontrolle: neue Basis ist wieder Sedenion-Multiplikation mit L(e_k)² = −1:",all(np.allclose((s[k]*D@Ls[k]@D)@(s[k]*D@Ls[k]@D),-E) for k in range(1,16)))
open(os.path.join(os.path.dirname(_C),'k_gemischt_out.txt'),'w').write("\n".join(lines)+"\n")
