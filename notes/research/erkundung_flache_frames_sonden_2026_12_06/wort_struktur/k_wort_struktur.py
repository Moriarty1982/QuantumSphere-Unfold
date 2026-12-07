# Erkundung Punkt 60 (ohne Vorab-Notiz, nach H527): alle gespiegelten Wörter Q_L(a)Q_L(b)Q_L(c)·Q_R(c)Q_R(b)Q_R(a)
import os, itertools, collections, time
import numpy as np
from scipy.linalg import expm
_SELF=os.path.abspath(__file__); HERE=os.path.dirname(_SELF); D0=os.path.dirname(HERE)
src=open(os.path.join(D0,'k_gemischt.py')).read().split('p("")\np("Alle 16 Seitenmuster')[0].replace("_C=os.path.abspath(__file__)","_C=os.path.join(D0,'k_gemischt.py')")
exec(src); lines.clear()
def p(*a): s_=" ".join(str(x) for x in a); print(s_,flush=True); lines.append(s_)
def save(): open(os.path.join(HERE,'k_wort_struktur_out.txt'),'w').write("\n".join(lines)+"\n")
I=np.eye(16)
Z=sorted(zd)                                   # (i,j,s), 84
gens=[]                                        # (z, e) mit e = ±1 (Q oder Q⁻¹)
for z in Z:
    for e in (1,-1): gens.append((z,e))
def LZ(z): i,j,s=z; return (L[i]+s*L[j])/np.sqrt(2)
def RZ(z): i,j,s=z; return (R[i]+s*R[j])/np.sqrt(2)
QL=np.array([expm(e*np.pi/2*LZ(z)) for z,e in gens]); QR=np.array([expm(e*np.pi/2*RZ(z)) for z,e in gens])
n=len(gens); p(f"Erzeuger: {n} (84 Nullteiler × Q, Q⁻¹); Box-Kites: {len(kites)}")
Mc=np.einsum('cij,cjk->cik',QL,QR)            # Q_L(c)Q_R(c)
hits=[]; t=time.time()
for a in range(n):
    A=np.einsum('ij,bjk->bik',QL[a],QL)        # Q_L(a)Q_L(b), b
    B=np.einsum('bij,jk->bik',QR,QR[a])        # Q_R(b)Q_R(a), b
    X=np.einsum('bij,cjk,bkl->bcil',A,Mc,B)    # b, c
    Xr=np.rint(X)
    ok=np.all(np.abs(X-Xr)<1e-9,axis=(2,3))
    for b,c in zip(*np.where(ok)):
        M=Xr[b,c]
        if np.allclose(M,I): continue
        d=np.diag(M); moved=[i for i in range(16) if d[i]!=1]
        hits.append((a,b,c,tuple(moved),M))
p(f"Gespiegelte Wörter mit ganzzahligem Ergebnis ≠ 1: {len(hits)}  ({time.time()-t:.0f} s)")
save()
# Einordnung
def plane_type(M,moved):
    if len(moved)==2:
        p_,q_=moved
        if M[q_,p_]==1 and M[p_,q_]==-1: return f"W({p_}→{q_})"
        if M[q_,p_]==-1 and M[p_,q_]==1: return f"W({q_}→{p_})"
        if M[p_,p_]==-1 and M[q_,q_]==-1: return f"−1 auf ({p_},{q_})"
    return f"{len(moved)} bewegt"
typ=collections.Counter(); byk=collections.defaultdict(list)
for a,b,c,moved,M in hits:
    t_=plane_type(M,moved); typ[t_ if not t_.startswith('W(') else ('W mit e0' if 0 in moved else 'W ohne e0')]+=1
    if t_.startswith('W(') and 0 in moved: byk[[x for x in moved if x!=0][0]].append((a,b,c,t_))
p("Arten der Ergebnisse:",dict(typ))
p("W_k (Ebene (e0, e_k)) je k:",{k:len(v) for k,v in sorted(byk.items())})
save()
def nm(g):
    (i,j,s),e=gens[g]; return f"{'' if e>0 else '⁻'}(e{i}{'+' if s>0 else '−'}e{j})"
for k in sorted(byk):
    v=byk[k]; kc=collections.Counter(); sh=collections.Counter(); ex=[]
    for a,b,c,t_ in v:
        za,zb,zc=gens[a][0],gens[b][0],gens[c][0]
        ass_=[tuple(sorted(z[:2])) for z in (za,zb,zc)]
        kc[tuple(sorted({kite_of[x] for x in ass_}))]+=0; kc[len({kite_of[x] for x in ass_})]+=1
        same=( ass_[0]==ass_[1], ass_[1]==ass_[2], ass_[0]==ass_[2])
        xo=tuple(z[0]^z[1] for z in (za,zb,zc))
        sh[(same, tuple(sorted(set(xo))), tuple(gens[g][1] for g in (a,b,c)))]+=1
        if len(ex)<3: ex.append(f"{nm(a)} {nm(b)} {nm(c)} → {t_}")
    p(f"k = {k}: {len(v)} Wörter; Zahl verschiedener Box-Kites je Wort: {dict((x,y) for x,y in kc.items() if isinstance(x,int))}")
    for key,cnt in sorted(sh.items(),key=lambda x:-x[1])[:6]:
        p(f"     Muster (gleicher Assessor a=b, b=c, a=c) {key[0]}, Indizes i⊕j {key[1]}, Q/Q⁻¹ {key[2]}: {cnt}")
    p("     Beispiele:"," | ".join(ex))
save()
# --- Nachtrag: feinere Einordnung
p("")
p("Feinere Einordnung je k:")
for k in sorted(byk):
    v=byk[k]; pairs=collections.Counter(); ech=collections.Counter(); trip=set(); zt=set(); dirn=collections.Counter()
    for a,b,c,t_ in v:
        zs=[gens[g][0] for g in (a,b,c)]
        xo=[z[0]^z[1] for z in zs]
        pairs[(tuple(xo))]+=1
        ech[tuple(gens[g][1] for g in (a,b,c))]+=1
        trip.add(tuple(z[:2] for z in zs)); zt.add(tuple(zs))
        dirn[t_.startswith(f"W(0→")]+=1
    p(f"k = {k}: Folgen der Indizes i⊕j (a, b, c) → Anzahl: {dict(sorted(pairs.items()))}")
    p(f"     Q/Q⁻¹-Muster: {len(ech)} von 8, je {set(ech.values())}; verschiedene Nullteiler-Tripel {len(zt)}, Assessor-Tripel {len(trip)}; Richtung e0→e_k: {dirn[True]}, e_k→e0: {dirn[False]}")
ex3=[h for h in hits if len(h[3])==3][:2]
for a,b,c,moved,M in ex3:
    p(f"Beispiel '3 bewegt': {nm(a)} {nm(b)} {nm(c)}, bewegt {moved}, Block {M[np.ix_(moved,moved)].astype(int).tolist()}")
c3=collections.Counter(tuple(h[3]) for h in hits if len(h[3])==3)
p(f"'3 bewegt': {sum(c3.values())} Wörter, {len(c3)} verschiedene Richtungs-Tripel, enthalten e0: {all(0 in t for t in c3)}")
save()
