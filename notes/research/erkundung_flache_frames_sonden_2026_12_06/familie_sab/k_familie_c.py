# Nachtrag: Symmetrie. Signierte Permutationen g mit g S gᵀ = S, g C gᵀ = C, g e0 = e0, g e8 = ±e8 (Punkt 66: 21 Stück, 7:3).
# Der ganze Lauf (C/t³, Nullstellen, Wahlregel) ist unter g äquivariant ⇒ Muster hängt an (A, B) nur über die Bahn des Paares.
import os, numpy as np
from collections import Counter, defaultdict
from multiprocessing import Pool
_ME_83=os.path.abspath(__file__); _me=_ME_83; MYDIR=os.path.dirname(_me)
src=open(os.path.join(MYDIR,'k_familie.py')).read().rsplit('if __name__=="__main__":',1)[0]
__file__=os.path.join(MYDIR,'k_familie.py'); exec(src); __file__=_ME_83; _me=_ME_83; MYDIR=os.path.dirname(_ME_83); lines.clear()
Si=np.rint(S).astype(int)
def autos():
    res=[]
    def bt(pp,s,i):
        if i==16: res.append((tuple(pp),tuple(s))); return
        cands=[i] if i in (0,8) else [j for j in range(16) if j not in pp and tauv[j]==tauv[i] and j not in (0,8)]
        for j in cands:
            for sg in (1,-1):
                if i==0 and sg==-1: continue
                if all(sg*s[a]*Si[j,pp[a]]==Si[i,a] and sg*s[a]*Si[pp[a],j]==Si[a,i] for a in range(i)) and sg*Si[j,j]==Si[i,i]: bt(pp+[j],s+[sg],i+1)
    bt([],[],0); return res
G=autos()
def gm(g):
    M=np.zeros((16,16))
    for i in range(16): M[g[0][i],i]=g[1][i]
    return M
Gm=[gm(g) for g in G]
p(f"(1) Symmetrien in der Sonden-Basis: {len(Gm)}; g S gᵀ = S: {all(np.allclose(M@S@M.T,S) for M in Gm)}; g C gᵀ = C: {all(np.allclose(M@Cp@M.T,Cp) for M in Gm)}")
p(f"    W_k unter g: g W_k gᵀ = W_(k') mit Vorzeichen: {all(any(np.allclose(M@WK[k]@M.T,WK[q]) or np.allclose(M@WK[k]@M.T,WKinv[q]) for q in ALL) for M in Gm for k in ALL)}")
p(f"    g W_k gᵀ immer = W_(k') (nicht W⁻¹): {all(any(np.allclose(M@WK[k]@M.T,WK[q]) for q in ALL) for M in Gm for k in ALL)}")
# Bahnen der Paare (A oben, B unten)
up=[i for i in range(16) if tauv[i]>0]; lo=[i for i in range(16) if tauv[i]<0]
orb={}; seen=set()
for A_ in up:
    for B_ in lo:
        if (A_,B_) in seen: continue
        o={(g[0][A_],g[0][B_]) for g in G}; seen|=o
        for x in o: orb[x]=len([1 for y in orb.values()])  # placeholder
orbits=[]; seen=set()
for A_ in up:
    for B_ in lo:
        if (A_,B_) in seen: continue
        o=sorted({(g[0][A_],g[0][B_]) for g in G}); seen|=set(o); orbits.append(o)
p(f"(2) Bahnen der 49 Startpaare (A, B): {len(orbits)}, Größen {[len(o) for o in orbits]}")
for o in orbits: p(f"    Größe {len(o)}: S[A,B] = {sorted({int(Si[a,b]) for a,b in o})}, S[B,A] = {sorted({int(Si[b,a]) for a,b in o})}, Beispiel {o[0]}")
# Äquivarianz numerisch: Treffer u und g u geben dieselbe Takt-Folge (k abgebildet)
def kmap(M,k): return [q for q in ALL if np.allclose(M@WK[k]@M.T,WK[q])][0]
def eq_job(a):
    u,gi=a; M=Gm[gi]; k1=run_variant(u,(),8.0); k2=run_variant(M@u,(),8.0)
    return [kmap(M,k) for k in k1]==k2
U=hitsC(534,Cp)
with Pool(4) as pool: r=pool.map(eq_job,[(u,i%len(Gm)) for i,u in enumerate(U[:42])])
p(f"(3) Äquivarianz: Lauf von g·u = Bild des Laufs von u (bis t = 8), 42 Treffer × verschiedene g: {sum(r)}/{len(r)}")
# Muster je Bahn (sechs Saaten aus k_muster_d)
D=[]
def j2(u): A_,B_=AB(u); return typ(run_variant(u)),A_,B_
with Pool(4) as pool:
    for sd in [534,535,536,537,538,539]: D+=pool.map(j2,hitsC(sd,Cp))
oid={x:i for i,o in enumerate(orbits) for x in o}
p("(4) Muster je Bahn (774 Läufe):")
for i,o in enumerate(orbits):
    c=Counter(t for t,a,b in D if oid[(a,b)]==i); n=sum(c.values())
    p(f"    Bahn {i} (Größe {len(o)}, S[A,B] = {int(Si[o[0][0],o[0][1]]):+d}), n = {n}, K kehrt zurück {np.mean(['K' in t[2:] for t,a,b in D if oid[(a,b)]==i]):.2f}: "+", ".join(f"{a} {b}" for a,b in c.most_common(5)))
open(os.path.join(MYDIR,'k_familie_c_out.txt'),'w').write("\n".join(lines)+"\n")
