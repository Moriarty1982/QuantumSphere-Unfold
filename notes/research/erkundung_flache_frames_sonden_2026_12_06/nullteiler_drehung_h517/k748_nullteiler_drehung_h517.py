# H517 (Vorab 6464edb): Drehung über Nullteiler-Kreise (Assessor-Graph), Austritt = Eintritt?
import os, itertools
import numpy as np
OUT=os.path.dirname(os.path.abspath(__file__)); lines=[]
def p(*a): s=" ".join(str(x) for x in a); print(s); lines.append(s)
def cd_mult(n):
    if n==1: return lambda a,b: a*b
    m=cd_mult(n//2); h=n//2
    conj=lambda x: np.concatenate([[x[0]],-x[1:]])
    def mult(x,y):
        a,b=x[:h],x[h:]; c,d=y[:h],y[h:]
        cc=lambda v: conj(v) if h>1 else v
        return np.concatenate([m(a,c)-m(cc(d),b), m(d,a)+m(b,cc(c))])
    return mult
mul=cd_mult(16); E=np.eye(16)
L=[np.array([mul(E[k],E[j]) for j in range(16)]).T for k in range(16)]   # L[k] @ x = e_k x
R=[np.array([mul(E[j],E[k]) for j in range(16)]).T for k in range(16)]   # R[k] @ x = x e_k
p("Kontrollen: L(e_k)² = −1 für k=1..15:",all(np.allclose(L[k]@L[k],-E) for k in range(1,16)),
  "| R(e_k)² = −1:",all(np.allclose(R[k]@R[k],-E) for k in range(1,16)))
# Assessoren
zd=set()
diag=[((i,j,s),E[i]+s*E[j]) for i,j in itertools.combinations(range(1,16),2) for s in (1,-1)]
for (k1,x),(k2,y) in itertools.product(diag,repeat=2):
    if np.allclose(mul(x,y),0): zd.add(k1)
ass=sorted({k[:2] for k in zd}); units=sorted({u for a in ass for u in a})
p(f"Nullteiler-Diagonalen {len(zd)}, Assessoren {len(ass)}, Einheiten {units} ({len(units)})")
A=set(ass)|{(b,a) for a,b in ass}
def X(side,pq):
    p_,q_=pq; k=p_^q_; return (L if side=="L" else R)[k]
ok=all(np.allclose(np.abs(X("L",(a,b))@E[a]),E[b]) for a,b in A)
p("Jede Assessor-Kante bildet e_p auf ±e_q ab (links):",ok)
def cycles(nodes,n,edge):
    out=[]
    for c in itertools.permutations(nodes,n):
        if c[0]!=min(c): continue
        if n>2 and c[1]>c[-1]: continue        # Richtung einmal
        if all(edge(c[i],c[(i+1)%n]) for i in range(n)): out.append(c)
    return out
def holo(c,sides):
    H=E.copy()
    for i in range(len(c)):
        H=X(sides[i],(c[i],c[(i+1)%len(c)]))@H
    return H
def stats(cs,sides_fn):
    ent=0; full=0; meet=0; diagok=True; exs=[]
    for c in cs:
        H=holo(c,sides_fn(len(c)))
        if not np.allclose(H,np.diag(np.diag(H))): diagok=False
        d=np.diag(H)
        if d[c[0]]>0: ent+=1
        if all(d[v]>0 for v in c): full+=1; exs.append(c)
        if any(c[i]==(c[0]^8) for i in range(len(c))): meet+=1
    return ent,full,meet,diagok,exs
res={}
for side in ("L",):
    for n in (3,4):
        ca=cycles(units,n,lambda a,b:(a,b) in A)
        cf=cycles(units,n,lambda a,b:True)
        ea,fa,ma,da,exa=stats(ca,lambda m:[side]*m); ef,ff,mf,df,_=stats(cf,lambda m:[side]*m)
        res[n]=(len(ca),ea,fa,len(cf),ef,ff)
        p(f"Länge {n}, Kanten {side}: Assessor-Kreise {len(ca)} (H diagonal {da}), Austritt = Eintritt {ea} ({ea/max(len(ca),1):.3f}), ganze Bahn +1 {fa}, Bahnpartner im Kreis {ma}")
        p(f"           vollständiger Graph (14 Einheiten): Kreise {len(cf)} (H diagonal {df}), Austritt = Eintritt {ef} ({ef/len(cf):.3f}), ganze Bahn +1 {ff}")
        if exa: p("           Beispiele ganze Bahn +1:",exa[:6])
# Kriterien
k1=any(res[n][1]>0 for n in (3,4))
k2=any(abs(res[n][1]/max(res[n][0],1)-res[n][4]/res[n][3])>=0.10 for n in (3,4))
k3=any(res[n][2]>0 for n in (3,4))
p("")
p(f"K1 (es gibt Assessor-Kreis mit Austritt = Eintritt): {k1}")
p(f"K2 (Anteil weicht ≥ 0,10 vom vollständigen Graph ab): {k2}  "+", ".join(f"n={n}: {res[n][1]/max(res[n][0],1):.3f} vs {res[n][4]/res[n][3]:.3f}" for n in (3,4)))
p(f"K3 (ganze Bahn +1 auf einem Assessor-Kreis): {k3}")
verdict="trägt" if (k1 and k2 and k3) else ("trägt teilweise" if k1 and (k2 or k3) else "widerlegt")
p(f"Urteil nach Vorab-Regel: {verdict}")
p("")
p("Nachträglich (nicht Teil des Urteils): rechte und gemischte Kanten auf Assessor-Kreisen")
for n in (3,4):
    ca=cycles(units,n,lambda a,b:(a,b) in A)
    for nm,fn in (("alle R",lambda m:["R"]*m),("abwechselnd L,R",lambda m:["L","R"]*(m//2)+["L"]*(m%2))):
        e,f,_,d,_=stats(ca,fn); p(f"  Länge {n}, {nm}: Austritt = Eintritt {e}/{len(ca)}, ganze Bahn +1 {f}, H diagonal {d}")
open(os.path.join(OUT,'k748_out.txt'),'w').write("\n".join(lines)+"\n")
