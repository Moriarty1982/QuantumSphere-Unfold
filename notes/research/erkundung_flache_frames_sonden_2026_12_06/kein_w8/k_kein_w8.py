# Erkundung Punkt 61: Warum kein W_8? (Thread „Frames im flachen Vier-Sektoren-Bild“, 07.12.2026)
# Teil A: e0, e8 liegen für alle 168 Erzeuger im Frequenz-1-Raum.
# Teil B: kein Wort bis Länge 5 aus den 336 Nullteiler-Vierteldrehungen (mit Inversen) bringt die Kern-Ebene (e0,e8) auf (e0,e_k), k ≠ 8.
# Teil C: nimmt man die 14 „Streben“ (e_i ± e_{i+8})/√2 (keine Nullteiler) dazu, entsteht W_8 in gespiegelten Sechser-Wörtern.
import os, collections, time
import numpy as np
from scipy.linalg import expm
_HERE=os.path.dirname(os.path.abspath(__file__)); D0=os.path.dirname(_HERE)
src=open(os.path.join(D0,'k_gemischt.py')).read().split('p("")\np("Alle 16 Seitenmuster')[0].replace("_C=os.path.abspath(__file__)","_C=os.path.join(D0,'k_gemischt.py')")
exec(src); lines.clear()
def p(*a):
    s_=" ".join(str(x) for x in a); print(s_,flush=True); lines.append(s_)
    open(os.path.join(_HERE,'k_kein_w8_out.txt'),'w').write("\n".join(lines)+"\n")
I=np.eye(16); r2=np.sqrt(2); zs=sorted(zd)
# ---- A
c=collections.Counter()
for (i,j,s) in zs:
    for nm,M in (('L',L),('R',R)):
        A=(M[i]+s*M[j])/r2; A2=A@A
        c[(nm, bool(np.allclose(A2@E[0],-E[0])), bool(np.allclose(A2@E[8],-E[8])))]+=1
p("A: (Seite, L(ẑ)²e0 = −e0, L(ẑ)²e8 = −e8) →",dict(c))
p("   ⇒ jede Vierteldrehung dreht e0 und e8 exakt um 90° (e0 → ẑ, e8 → ẑ·e8 bzw. e8·ẑ), ohne transzendente Anteile.")
# ---- B
G=[]
for (i,j,s) in zs:
    for M in (L,R):
        Q=expm(np.pi/2*(M[i]+s*M[j])/r2); G+=[Q,Q.T]
G=np.array(G); n=len(G)
iu=np.triu_indices(16,1)
def pl(a,b):
    P=(a[:,:,None]*b[:,None,:]-a[:,None,:]*b[:,:,None])[:,iu[0],iu[1]]
    idx=np.argmax(np.abs(P)>1e-7,axis=1); sg=np.sign(P[np.arange(len(P)),idx]); return P*sg[:,None]
def keys(P): return [r.tobytes() for r in np.round(P*1e6).astype(np.int64)]
G2=np.einsum('aij,bjk->abik',G,G).reshape(-1,16,16)
As=np.concatenate([I[None],G,G2]); left={}
for k in [k for k in range(1,16) if k!=8]:
    P=pl(As.transpose(0,2,1)[:,:,0],As.transpose(0,2,1)[:,:,k])
    for a,key in enumerate(keys(P)): left.setdefault(key,(a,k))
hits=collections.Counter()
def test(Bs,lab):
    P=pl(Bs[:,:,0],Bs[:,:,8]); hits[lab]+=sum(1 for key in keys(P) if key in left)
test(I[None],'0'); test(G,'1'); test(G2,'2')
t=time.time()
for a in range(n): test(np.einsum('ij,bjk->bik',G[a],G2),'3')
p(f"B: Wörter g = A·B (A Länge ≤ 2, B Länge ≤ 3; 336 Erzeuger inkl. Inverse) mit g·(e0,e8)-Ebene = (e0,e_k), k ≠ 8: je Länge von B {dict(hits)} ({round(time.time()-t)} s)")
p("   ⇒ bis Länge 5 kein Wort, das W_k (k ≠ 8) in W_8 konjugiert.")
# e0 -> ±e8 ist dagegen leicht erreichbar (Länge 4):
def kv(v): return np.round(v*1e7).astype(np.int64).tobytes()
lk=collections.defaultdict(int)
for A in G2:
    for s in (1,-1): lk[kv(A.T@(s*E[8]))]+=1
p("   Kontrolle: Wörter der Länge 4 mit g e0 = ±e8:", sum(lk.get(kv(v),0) for v in G2[:,:,0]), "(e0 → e8 allein ist leicht; schwer ist, alles andere festzuhalten)")
# ---- C
strut=[(i,i+8,s) for i in range(1,8) for s in (1,-1)]
A=(L[1]+L[9])/r2; B_=A+(R[1]+R[9])/r2
p("C: Strebe (e1+e9)/√2: Frequenzen von L:",sorted(set(np.round(np.sqrt(np.abs(np.linalg.eigvals(A@A).real)),6))),
  "| det L =",round(np.linalg.det(A),6),"(invertierbar, kein Nullteiler) | Frequenzen von L+R:",sorted(set(np.round(np.sqrt(np.abs(np.linalg.eigvals(B_@B_).real)),6))))
Z=zs+strut; isS=[z in strut for z in Z]; nZ=len(Z)
def Qs(z,M):
    i,j,s=z; return expm(np.pi/2*(M[i]+s*M[j])/r2)
QL=np.array([Qs(z,L) for z in Z]); QR=np.array([Qs(z,R) for z in Z])
Mid=np.einsum('aij,ajk->aik',QL,QR)
res=collections.Counter(); ex={}; allk=collections.Counter()
for a in range(nZ):
    for b in range(nZ):
        W=np.einsum('ij,cjk,kl->cil',QL[a]@QL[b],Mid,QR[b]@QR[a])
        ok=np.abs(W-np.round(W)).max((1,2))<1e-9
        for c_ in np.nonzero(ok)[0]:
            w=np.round(W[c_]); mv=tuple(int(x) for x in np.nonzero(np.abs(w-I).sum(0)>0)[0])
            ns=isS[a]+isS[b]+isS[c_]
            if mv==(0,8):
                blk=tuple(int(x) for x in w[np.ix_([0,8],[0,8])].ravel())
                typ={(0,-1,1,0):"W_8 (e0→e8)",(0,1,-1,0):"W_8⁻¹",(-1,0,0,-1):"−1 auf (e0,e8)"}.get(blk,str(blk))
                key=(isS[a],isS[b],isS[c_],typ); res[key]+=1; ex.setdefault(key,(Z[a],Z[b],Z[c_]))
p("   Gespiegelte Wörter Q_L(a)Q_L(b)Q_L(c)Q_R(c)Q_R(b)Q_R(a) aus 84 Nullteilern + 14 Streben, die nur (e0,e8) bewegen:")
p("   (a Strebe?, b Strebe?, c Strebe?, Wirkung) → Anzahl, Beispiel")
for k,v in sorted(res.items(),key=lambda kv:(kv[0][3],kv[0][:3])): p("  ",k,v,ex[k])
p("   ⇒ ohne Strebe nur −1 auf (e0,e8) = W_8²; W_8 selbst genau mit einer oder drei Streben.")
