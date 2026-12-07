# H527, Nachtrag zur Wortsuche (Länge ≤ 5 erfolglos, dann Länge 6): explizites Wort für W_k aus Nullteiler-Vierteldrehungen herausziehen und exakt prüfen
import os, itertools, time
import numpy as np
from scipy.linalg import expm
_SELF=os.path.abspath(__file__); HERE=os.path.dirname(_SELF)
src=open(os.path.join(os.path.dirname(HERE),'nullteiler_drehung_h517','k748_nullteiler_drehung_h517.py')).read().split('A=set(ass)')[0]
src=src.replace("OUT=os.path.dirname(os.path.abspath(__file__))","OUT=HERE")
exec(src); lines.clear()
def p(*a): s_=" ".join(str(x) for x in a); print(s_,flush=True); lines.append(s_)
I=np.eye(16)
Ms=[];names=[]
for (i,j,s) in sorted(zd):
    z=(E[i]+s*E[j])/np.sqrt(2)
    Ms.append(sum(z[k]*L[k] for k in range(16))); names.append(f"L(e{i}{'+' if s>0 else '-'}e{j})")
    Ms.append(sum(z[k]*R[k] for k in range(16))); names.append(f"R(e{i}{'+' if s>0 else '-'}e{j})")
Q=[expm(np.pi/2*M) for M in Ms]
G=[np.eye(16)]+Q+[q.T for q in Q]; gname=['1']+['Q['+n+']' for n in names]+['Q['+n+']⁻¹' for n in names]
nG=len(G); Ga=np.array(G)
rng=np.random.default_rng(527); HV=rng.integers(1,2**62,size=256,dtype=np.int64)
def hkeys(Mb): return (np.rint(Mb.reshape(len(Mb),256)*1e6).astype(np.int64)*HV).sum(axis=1)
# B2 mit Wörtern (a, b): Matrix G[a] @ G[b]
ab=np.array([(a,b) for a in range(nG) for b in range(nG)])
B2=np.einsum('aij,bjk->abik',Ga,Ga).reshape(-1,16,16)
h2=hkeys(B2); _,ix=np.unique(h2,return_index=True); ix=np.sort(ix); B2=B2[ix]; ab=ab[ix]; h2=h2[ix]
d2=dict(zip(h2.tolist(),range(len(h2))))
p(f"|B≤2| = {len(B2)} (Wörter aus 337 Zeichen inkl. 1)")
def W(k):
    M=I.copy(); M[:,0]=0; M[:,k]=0; M[k,0]=1; M[0,k]=-1; return M
def word_mat(w):
    M=I.copy()
    for g in w: M=M@G[g]
    return M
found={}
for k in range(9,16):
    t=time.time(); X=np.transpose(B2,(0,2,1))@W(k)          # X = C⁻¹ W_k, gesucht X = G[c] G[d] G[e]
    for c in range(nG):
        Y=G[c].T@X; hy=hkeys(Y)
        for idx in np.where(np.isin(hy,h2))[0]:
            j=d2[int(hy[idx])]
            w=[int(ab[idx][0]),int(ab[idx][1]),c,int(ab[j][0]),int(ab[j][1])]
            if np.max(np.abs(word_mat(w)-W(k)))<1e-12:
                found[k]=[g for g in w if g!=0]; break
        if k in found: break
    if k in found:
        w=found[k]; p(f"k = {k}: W_k = "+" · ".join(gname[g] for g in w)+f"  (Länge {len(w)}, max Abweichung {np.max(np.abs(word_mat(w)-W(k))):.1e}, {time.time()-t:.0f} s)")
    else: p(f"k = {k}: kein Wort der Länge ≤ 5 gefunden ({time.time()-t:.0f} s)")
open(os.path.join(HERE,'k759c_out.txt'),'w').write("\n".join(lines)+"\n")
import json; json.dump({str(k):[gname[g] for g in w] for k,w in found.items()},open(os.path.join(HERE,'k759c_woerter.json'),'w'),ensure_ascii=False,indent=1)

# Länge 6: W_k = G[a]·C · G[c]·D mit C, D ∈ B≤2
t=time.time(); H3=[h2]
for g in G[1:]: H3.append(hkeys(np.einsum('ij,bjk->bik',g,B2)))
H3=np.unique(np.concatenate(H3)); p(f"|B≤3| (Hash) = {len(H3)} ({time.time()-t:.0f} s)")
def inset(h): ix=np.searchsorted(H3,h); ix[ix>=len(H3)]=0; return H3[ix]==h
for k in range(9,16):
    if k in found: continue
    t=time.time(); done=False
    for a in range(nG):
        A=np.einsum('ij,bjk->bik',G[a],B2); X=np.transpose(A,(0,2,1))@W(k)
        m=np.where(inset(hkeys(X)))[0]
        for idx in m[:50]:
            for c in range(nG):
                hy=int(hkeys((G[c].T@X[idx])[None])[0])
                if hy in d2:
                    j=d2[hy]; w=[a,int(ab[idx][0]),int(ab[idx][1]),c,int(ab[j][0]),int(ab[j][1])]
                    if np.max(np.abs(word_mat(w)-W(k)))<1e-12: found[k]=[g for g in w if g!=0]; done=True; break
            if done: break
        if done: break
    if k in found:
        w=found[k]; p(f"k = {k}: W_k = "+" · ".join(gname[g] for g in w)+f"  (Länge {len(w)}, max Abweichung {np.max(np.abs(word_mat(w)-W(k))):.1e}, {time.time()-t:.0f} s)")
    else: p(f"k = {k}: kein Wort der Länge 6 bestätigt ({time.time()-t:.0f} s)")
open(os.path.join(HERE,'k759c_out.txt'),'w').write("\n".join(lines)+"\n")
json.dump({str(k):[gname[g] for g in w] for k,w in found.items()},open(os.path.join(HERE,'k759c_woerter.json'),'w'),ensure_ascii=False,indent=1)
