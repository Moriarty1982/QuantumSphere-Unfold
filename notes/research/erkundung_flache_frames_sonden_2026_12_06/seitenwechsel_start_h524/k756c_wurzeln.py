# H524 Nachtrag (nach der Rechnung): Quadratwurzeln von H_S in G_c, Abstand von W_k
import os, collections
import numpy as np
_SELF=os.path.abspath(__file__); D0=os.path.dirname(os.path.dirname(_SELF))
src=open(os.path.join(os.path.dirname(_SELF),'k756_seitenwechsel_start_h524.py')).read().split('ctrl,tr,k1,k2,orders=run(L,R)')[0]
__file__=os.path.join(os.path.dirname(_SELF),'k756_seitenwechsel_start_h524.py'); exec(src); __file__=_SELF; lines.clear()
roots=collections.Counter(); inv=collections.Counter(); cen=collections.Counter(); exch=collections.Counter()
for c in two:
    k=c[0]^c[1]; kp=c[1]^c[2]
    HS=np.rint(L[kp]@L[k]@L[kp]@R[k]).astype(int)
    G=list(closure([L[k],L[kp],R[k],R[kp]]).values())
    rs=[g for g in G if np.array_equal(g@g,HS)]
    roots[len(rs)]+=1
    # Wurzeln, die e0 in die Ebene (e0,e_k) abbilden
    inplane=[g for g in rs if abs(g[k,0])==1]
    inv[len(inplane)]+=1
    # wie viele Richtungen bewegt die beste solche Wurzel (nicht fest)?
    if inplane: exch[min(int(np.sum(np.diag(g)!=1)) for g in inplane)]+=1
    cen[sum(np.array_equal(g@HS,HS@g) for g in G)]+=1
p("Anzahl g in G_c mit g² = H_S (je Kreis):",dict(roots))
p("davon mit g e0 = ±e_k (Drehung in der Ebene e0, e_k):",dict(inv))
p("kleinste Zahl nicht fester Richtungen einer solchen Wurzel (W_k hätte 2):",dict(exch))
p("Zentralisator von H_S in G_c (Größe):",dict(cen))
c=two[0]; k=c[0]^c[1]; kp=c[1]^c[2]
p(f"Beispiel {c}: L_k R_k = H_S, L_k e0 = e_k; L_k² = −1 auf allen 16 (keine Wurzel von H_S).")
open(os.path.join(os.path.dirname(_SELF),'k756c_out.txt'),'w').write("\n".join(lines)+"\n")
