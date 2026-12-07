# Erkundung Punkt 62: W_8 in allgemeinen Nullteiler-Wörtern (Länge 5 und 6, vollständig per Mitte-Treffen)
import os, time, collections, sys
import numpy as np
from scipy.linalg import expm
_HERE=os.path.dirname(os.path.abspath(__file__)); D0=os.path.dirname(_HERE)
src=open(os.path.join(D0,'k_gemischt.py')).read().split('p("")\np("Alle 16 Seitenmuster')[0].replace("_C=os.path.abspath(__file__)","_C=os.path.join(D0,'k_gemischt.py')")
exec(src); lines.clear()
OUT=os.path.join(_HERE,'k_w8_lang_out.txt')
def p(*a):
    global OUT
    s_=" ".join(str(x) for x in a); print(s_,flush=True); lines.append(s_); open(OUT,'w').write("\n".join(lines)+"\n")
I=np.eye(16); r2=np.sqrt(2); zs=sorted(zd)
G=[];nm=[]
for z in zs:
    for side,M in (('L',L),('R',R)):
        Q=expm(np.pi/2*(M[z[0]]+z[2]*M[z[1]])/r2); G+=[Q,Q.T]; nm+=[f"Q{side}{z}",f"Q{side}{z}^-1"]
G=np.array(G); n=len(G)
def Wm(k):
    m=I.copy(); m[:,0]=0; m[:,k]=0; m[k,0]=1; m[0,k]=-1; return m
targets={'W8':Wm(8),'W8^-1':Wm(8).T}
rng=np.random.default_rng(7); v1,v2,u1,u2=rng.normal(size=(4,16))
G2=np.einsum('aij,bjk->abik',G,G).reshape(-1,16,16)
# Hash von B (Länge 3 = G[a] G2[b]): h(B)=v1^T B v2, Kontrolle h'(B)=u1^T B u2
def hashes_len3(x1,x2):
    # returns array over (a,b): x1^T G[a] G2[b] x2
    left=G.transpose(0,2,1)@x1     # (n,16) = G[a]^T x1
    right=G2@x2                    # (n2,16)
    return left@right.T            # (n,n2)
def hashes_len2(x1,x2): return ((G.transpose(0,2,1)@x1)@(G@x2).T)  # x1^T G[a]G[b] x2
def mitm(lenA,lenB,label):
    t=time.time()
    hB=(hashes_len3 if lenB==3 else hashes_len2)(v1,v2).ravel()
    hr=np.round(hB,9); hs,order=np.unique(hr,return_index=True)
    p(f'  B-Seite: {len(hB)} Wörter, {len(hs)} verschiedene Hashwerte')
    hits=collections.Counter(); found=[]
    # A^{-1} T = B  <=>  h(B) = v1^T A^T T v2 = (A v1)^T (T v2)
    for tn,T in targets.items():
        w=T@v2; wu=T@u2
        nA2=len(G2) if lenA==3 else n
        X=(G2 if lenA==3 else G)@v1          # (nA2,16)
        ncand=0
        for a0 in range(n):
            q=(G[a0]@X.T).T@w                # (nA2,)
            lo=np.searchsorted(hs,q-1e-8); hi=np.searchsorted(hs,q+1e-8)
            cand=np.nonzero(hi>lo)[0]; ncand+=len(cand)
            for ib2 in cand:
                A=G[a0]@(G2[ib2] if lenA==3 else G[ib2])
                for pos in range(lo[ib2],hi[ib2]):
                    ib=order[pos]
                    B=(G[ib//len(G2)]@G2[ib%len(G2)]) if lenB==3 else (G[ib//n]@G[ib%n])
                    if np.allclose(A@B,T,atol=1e-9):
                        hits[tn]+=1
                        if len(found)<5: found.append((tn,a0,int(ib2),int(ib)))
        hits[tn+' Kandidaten']=ncand
    p(f"Länge {lenA+lenB} (A {lenA} · B {lenB}): Treffer {dict(hits)} Beispiele {found} ({round(time.time()-t)} s)")
    return hits

def symm_paare():
    """Automorphismen der Sedenionen als vorzeichenbehaftete Permutationen (GL(3,2) auf den unteren drei Bits, Bit 3 fest, Vorzeichen per F2-Gleichungssystem):
    sie erhalten e0, schicken e8 auf ±e8 und permutieren die 336 Erzeuger. Ein Wort ergibt W8^{±1} genau dann, wenn sein Konjugat es tut."""
    import itertools
    sg=np.zeros((16,16),int)
    for i in range(16):
        for j in range(16): sg[i,j]=int(round((L[i]@E[j])[i^j]))
    def perm(m):
        a,b,c=m; return [((a if i&1 else 0)^(b if i&2 else 0)^(c if i&4 else 0))|(i&8) for i in range(16)]
    nulls=[]
    for bits in range(1<<15):
        x=[0]+[(bits>>(k-1))&1 for k in range(1,16)]
        if all((x[i]^x[j]^x[i^j])==0 for i in range(1,16) for j in range(1,16) if i!=j): nulls.append(x)
    grp=[]
    for m in itertools.product(range(1,8),repeat=3):
        a,b,c=m
        if len({a,b,c})<3 or (a^b)==c: continue
        pm=perm(m)
        for signs in itertools.product((0,1),repeat=0): pass
        # Vorzeichen: Suche über Nullraum-Verschiebung einer Lösung (lineares System, Gauss)
        rows=[]
        for i in range(1,16):
            for j in range(1,16):
                if i!=j:
                    r=(1<<i)^(1<<j)^((1<<(i^j)) if (i^j) else 0); rows.append((r,0 if sg[pm[i],pm[j]]==sg[i,j] else 1))
        piv={}
        for r,cc in rows:
            for bb in sorted(piv,reverse=True):
                if r>>bb&1: r^=piv[bb][0]; cc^=piv[bb][1]
            if r: piv[r.bit_length()-1]=(r,cc)
        x=[0]*16
        for bb in sorted(piv):
            r,cc=piv[bb]; v=cc
            for k in range(bb):
                if r>>k&1: v^=x[k]
            x[bb]=v
        for y in nulls:
            S=np.zeros((16,16))
            for i in range(16): S[pm[i],i]=(-1)**(x[i]^y[i])
            grp.append(S)
    ok=all(np.allclose(S@L[i]@S.T,sum(S[k,i]*L[k] for k in range(16))) for S in grp for i in (1,2,4,8))
    key=lambda M: np.round(M*1e6).astype(np.int64).tobytes()
    idx={key(g):i for i,g in enumerate(G)}
    P=np.array([[idx[key(S@G[i]@S.T)] for i in range(n)] for S in grp])   # (|grp|, n)
    seen=np.zeros((n,n),bool); reps=[]
    for a in range(n):
        for b in range(n):
            if seen[a,b]: continue
            reps.append((a,b)); seen[P[:,a],P[:,b]]=True
    return len(grp),ok,reps

def mitm_pref(prefs, extra, label):
    """A = G[a0] G[a1] (G[a2] falls extra=2) G2[b], B Länge 3: Länge 2+extra-1+2+3."""
    t=time.time()
    hB=hashes_len3(v1,v2).ravel(); hr=np.round(hB,9); hs,order=np.unique(hr,return_index=True)
    XA=G if extra==0 else G2
    X=XA@v1; hits=collections.Counter(); found=[]; ncand=0
    for (a0,a1) in prefs:
        P0=G[a0]@G[a1]
        mids=[P0] if extra==1 else ([P0@G[a2] for a2 in range(n)] if extra==2 else [P0])
        for mi,Pm in enumerate(mids):
            for tn,T in targets.items():
                w=T@v2
                q=(Pm@X.T).T@w
                lo=np.searchsorted(hs,q-1e-8); hi=np.searchsorted(hs,q+1e-8)
                cand=np.nonzero(hi>lo)[0]; ncand+=len(cand)
                for ib2 in cand:
                    A=Pm@XA[ib2]
                    for pos in range(lo[ib2],hi[ib2]):
                        ib=order[pos]; B=G[ib//len(G2)]@G2[ib%len(G2)]
                        if np.allclose(A@B,T,atol=1e-9):
                            hits[tn]+=1
                            if len(found)<5: found.append((tn,a0,a1,mi,int(ib2),int(ib)))
    L_=2+max(extra-1,0)+(1 if extra==0 else 2)+3
    p(f"Länge {L_} ({label}): Treffer {dict(hits)}, Kandidaten {ncand}, Beispiele {found} ({round(time.time()-t)} s)")
import sys
mode=sys.argv[1] if len(sys.argv)>1 else 'haupt'
if mode=='haupt':
    mitm(2,3,'5'); mitm(3,3,'6')
elif mode=='kontrolle':
    OUT=os.path.join(_HERE,'k_w8_lang_kontrolle_out.txt'); lines.clear()
    targets={'W9':Wm(9),'W1':Wm(1)}
    p('Kontrolle der Suche: bekannte Ziele W9 (H527) und W1 (Punkt 60) bei Länge 6')
    mitm(3,3,'6')
elif mode=='k6':
    ng,ok,reps=symm_paare()
    OUT=os.path.join(_HERE,'k_w8_lang_k6_out.txt'); lines.clear()
    targets={f'W{k}{e}':(Wm(k) if e=='' else Wm(k).T) for k in range(9,16) for e in ('','^-1')}
    p('Kontrolle der symmetrie-reduzierten Suche: Ziele W_9..W_15 und Inverse (unter den Automorphismen abgeschlossen), Länge 6 = (g1 g2 g3)(B Länge 3)')
    mitm_pref(reps,0,'k6')
elif mode in ('l7','l8'):
    ng,ok,reps=symm_paare()
    OUT=os.path.join(_HERE,f'k_w8_lang_{mode}_out.txt'); lines.clear()
    p(f'Symmetrie: {ng} Automorphismen (Probe ok: {ok}), Bahnen der Anfangspaare (g1,g2): {len(reps)} statt {n*n}')
    lo_,hi_=int(sys.argv[2]),int(sys.argv[3])
    mitm_pref(reps[lo_:hi_], 1 if mode=='l7' else 2, f'{mode} Paare {lo_}-{hi_}')
