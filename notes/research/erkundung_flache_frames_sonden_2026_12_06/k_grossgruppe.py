# Erkundung Punkt 55 (ohne Vorab-Notiz, nach H524): Gruppe aller 30 Vierteldrehungen {L_a, R_a}; enthält sie W_k oder eine Wurzel von H_S = L_k R_k?
import os, collections
import numpy as np
_SELF=os.path.abspath(__file__); D0=os.path.dirname(_SELF)
src=open(os.path.join(D0,'k_gemischt.py')).read().split('# Box-Kites:')[0].replace("_C=os.path.abspath(__file__)","_C=os.path.join(D0,'k_gemischt.py')")
exec(src); lines.clear()
two=[c for c in ca if typ(c)==2]
# Darstellung: g e_j = s_j e_{j xor t}  ->  (t, Vorzeichenmaske)
def enc(M):
    M=np.rint(M).astype(int); t=int(np.nonzero(M[:,0])[0][0])
    ok=all(abs(M[j^t,j])==1 for j in range(16)); assert ok
    mask=sum(1<<j for j in range(16) if M[j^t,j]<0); return (t,mask)
gens=[enc(L[a]) for a in range(1,16)]+[enc(R[a]) for a in range(1,16)]
p("Jede Vierteldrehung L_a, R_a ist eine vorzeichenbehaftete Verschiebung e_j -> ±e_{j⊕a}:",all(g[0]==a for g,a in zip(gens,list(range(1,16))*2)))
def mul(g,h):  # (g h) e_j = g(s^h_j e_{j^t_h}) = s^h_j s^g_{j^t_h} e_{j^t_h^t_g}
    tg,mg=g; th,mh=h
    m=0
    for j in range(16):
        s=((mh>>j)&1)^((mg>>(j^th))&1)
        m|=s<<j
    return (tg^th,m)
seen={(0,0)}; fr=[(0,0)]
while fr:
    nf=[]
    for x in fr:
        for g in gens:
            y=mul(g,x)
            if y not in seen: seen.add(y); nf.append(y)
    fr=nf
p(f"Ordnung der Gruppe aller 30 Vierteldrehungen: {len(seen)} (= 2^{np.log2(len(seen)):.3f}); Verschiebungen: {len({t for t,m in seen})}, Vorzeichenmasken je Verschiebung: {sorted(collections.Counter(t for t,m in seen).values())[:3]}…")
p("W_k (tauscht nur e₀ ↔ e_k) ist keine Verschiebung (Index-Abbildung j -> j⊕t) für k ≠ 0 ⇒ W_k liegt in keiner Gruppe aus Vierteldrehungen: exakt.")
p("Allgemein: jedes Element, das e₀ auf ±e_k abbildet, bildet jedes e_j auf ±e_{j⊕k} ab (bewegt alle 16 Richtungen).")
roots=collections.Counter(); rootk=collections.Counter()
byT=collections.defaultdict(list)
for t,m in seen: byT[t].append(m)
for c in two:
    k=c[0]^c[1]; HS=(0,(1<<0)|(1<<k))
    r=[g for g in [(k,m) for m in byT[k]] if mul(g,g)==HS]
    rall=sum(1 for t in byT for m in byT[t] if mul((t,m),(t,m))==HS) if c==two[0] else None
    roots[len(r)]+=1
    if rall is not None: p(f"Beispiel {c}, k={k}: Wurzeln von H_S in der ganzen Gruppe: {rall}, davon mit Verschiebung k: {len(r)}")
p("Wurzeln g² = H_S mit Verschiebung k (je Kreis, notwendig nach Vorzeichen-Argument):",dict(roots))
# Beispiel einer Wurzel: welche Richtungen bewegt sie
c=two[0]; k=c[0]^c[1]
r=[(k,m) for m in byT[k] if mul((k,m),(k,m))==(0,1|(1<<k))]
if r:
    t,m=r[0]; p(f"  eine Wurzel: e_j -> ±e_(j⊕{k}), Vorzeichen −1 auf {[j for j in range(16) if (m>>j)&1]}; sie tauscht alle 8 Paare (j, j⊕k), nicht nur (e₀, e_k)")
open(os.path.join(D0,'k_grossgruppe_out.txt'),'w').write("\n".join(lines)+"\n")
