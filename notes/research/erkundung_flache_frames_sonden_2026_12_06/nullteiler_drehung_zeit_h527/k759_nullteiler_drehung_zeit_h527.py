# H527 (Vorab_H527.md): Drehung durch die Zeit W_k aus Nullteiler-Vierteldrehungen Q = exp((π/2) L(ẑ)), exp((π/2) R(ẑ))?
import os, itertools, collections, time
import numpy as np
from scipy.linalg import expm
_SELF=os.path.abspath(__file__); HERE=os.path.dirname(_SELF)
src=open(os.path.join(os.path.dirname(HERE),'nullteiler_drehung_h517','k748_nullteiler_drehung_h517.py')).read().split('A=set(ass)')[0]
src=src.replace("OUT=os.path.dirname(os.path.abspath(__file__))","OUT=HERE")
exec(src); lines.clear()
def p(*a): s_=" ".join(str(x) for x in a); print(s_,flush=True); lines.append(s_)
def save(): open(os.path.join(HERE,'k759_out.txt'),'w').write("\n".join(lines)+"\n")
I=np.eye(16)
p(f"Nullteiler-Diagonalen {len(zd)}, Assessoren {len(ass)}")
Ms=[];names=[]
for (i,j,s) in sorted(zd):
    z=(E[i]+s*E[j])/np.sqrt(2)
    Ms.append(sum(z[k]*L[k] for k in range(16))); names.append(('L',i,j,s))
    Ms.append(sum(z[k]*R[k] for k in range(16))); names.append(('R',i,j,s))
# --- Kontrollen (nicht blind)
spec=collections.Counter(tuple(np.round(np.sqrt(np.abs(np.linalg.eigvalsh(-(M@M)))),6)) for M in Ms)
p("Frequenzen von L(ẑ), R(ẑ) (Wurzeln der Eigenwerte von −M²), Häufigkeit:",{k:v for k,v in spec.items()})
p("Erwartung der Vorab-Notiz L(ẑ)³ = −L(ẑ):",all(np.allclose(M@M@M,-M) for M in Ms),"(nicht erfüllt: es gibt drei Frequenzen 0, 1, √2)")
p("Kern 4-dimensional:",all(np.linalg.matrix_rank(M)==12 for M in Ms),"| e0 im Kern:",any(np.allclose(M@E[0],0) for M in Ms))
def parts(M):
    M2=M@M; return (M2+I)@(M2+2*I)/2, -M2@(M2+2*I), M2@(M2+I)/2
def Qth(M,th):
    P0,P1,P2=parts(M); return P0+M@P1+np.cos(th)*P2+np.sin(th)*M@P2/np.sqrt(2)
TH=np.pi/np.sqrt(2)
Q=[expm(np.pi/2*M) for M in Ms]
p("Q = exp((π/2) M) = P₀ + M P₁ + cos(π/√2) P₂ + sin(π/√2) M P₂/√2:",all(np.allclose(Q[i],Qth(Ms[i],TH)) for i in range(len(Ms))))
p("Q orthogonal, det 1:",all(np.allclose(q@q.T,I) and np.isclose(np.linalg.det(q),1) for q in Q),
  "| Q lässt den Kern fest (Austritt = Eintritt dort):",all(np.allclose(Q[i]@parts(Ms[i])[0],parts(Ms[i])[0]) for i in range(len(Ms))))
p("Q hat unendliche Ordnung (Eigenwerte e^{±iπ/√2} auf dem √2-Teil, π/√2 kein rationales Vielfaches von π) ⇒ G_Z unendlich, Abschluss entscheidet nicht.")
basis=[]
def add(M):
    v=M.ravel(); B=np.array(basis+[v])
    if np.linalg.matrix_rank(B,tol=1e-8)>len(basis): basis.append(v); return True
    return False
for M in Ms: add(M)
d0=len(basis); mats=[b.reshape(16,16) for b in basis]; ch=True
while ch:
    ch=False
    for A_,B_ in itertools.combinations(list(mats),2):
        C=A_@B_-B_@A_
        if add(C): mats.append(C); ch=True
p(f"Lie-Algebra: Spann der L(ẑ), R(ẑ) Dimension {d0}, erzeugte Algebra Dimension {len(basis)} (so(16) = 120) ⇒ die stetige Gruppe enthält W_k trivial; über die diskrete Gruppe sagt das nichts.")
for th0,nm in ((0,'1'),(np.pi/2,'i')):
    G=[Qth(M,th0) for M in Ms]; seen={np.round(I*1e6).astype(np.int64).tobytes()}; fr=[I]; big=False
    while fr and not big:
        nf=[]
        for X_ in fr:
            for g in G:
                N=g@X_; k_=np.round(N*1e6).astype(np.int64).tobytes()
                if k_ not in seen: seen.add(k_); nf.append(N)
                if len(seen)>200000: big=True; break
            if big: break
        fr=nf
    p(f"Spezialisierung u = e^(iθ) → {nm} (Homomorphismus, da e^(iπ/√2) transzendent): Bildgruppe {'> 200000 Elemente, nicht endlich erkannt' if big else len(seen)}")
p("Invariante: keine gefunden (Lie-Algebra voll, Spezialisierungen nicht klein). Nach Vorab-Regel Wortsuche.")
save()
# --- Ziele
def W(k):
    M=I.copy(); M[:,0]=0; M[:,k]=0; M[k,0]=1; M[0,k]=-1; return M
Ks=list(range(1,16))
HS={k:L[k]@R[k] for k in Ks}
p("Kontrolle W_k² = H_S = L_k R_k:",all(np.allclose(W(k)@W(k),HS[k]) for k in Ks))
# --- Wortsuche: Erzeuger Q und Q⁻¹ = Qᵀ
G=np.array(Q+[q.T for q in Q]); nG=len(G)
rng=np.random.default_rng(527); HV=rng.integers(1,2**62,size=256,dtype=np.int64)
def hkeys(Mb): return (np.rint(Mb.reshape(len(Mb),256)*1e6).astype(np.int64)*HV).sum(axis=1)
def dedupe(Mb):
    h=hkeys(Mb); _,ix=np.unique(h,return_index=True); return Mb[np.sort(ix)]
B1=dedupe(G); B2=dedupe(np.concatenate([B1,np.einsum('aij,bjk->abik',G,B1).reshape(-1,16,16)]))
B2=dedupe(np.concatenate([I[None],B2]))
p(f"Kugeln: |B≤1| = {len(B1)+1}, |B≤2| = {len(B2)} (mit Einheit)")
t=time.time(); H3=[hkeys(B2)]
for g in G: H3.append(hkeys(np.einsum('ij,bjk->bik',g,B2)))
H3=np.unique(np.concatenate(H3)); p(f"|B≤3| (Hash) = {len(H3)}  ({time.time()-t:.0f} s)"); save()
def inset(h): ix=np.searchsorted(H3,h); ix[ix>=len(H3)]=0; return H3[ix]==h
# K1: W_k = A·B mit A, B ∈ B≤3 ⇔ A⁻¹ W_k ∈ B≤3; A = g·C, C ∈ B≤2 (und A ∈ B≤2 selbst)
KS=list(range(9,16))
def timesW(Ainv,k):
    X_=Ainv.copy(); X_[:,:,0]=Ainv[:,:,k]; X_[:,:,k]=-Ainv[:,:,0]; return X_
hits={k:0 for k in KS}; t=time.time()
def As():
    yield B2
    for g in G: yield np.einsum('ij,bjk->bik',g,B2)
for Ab in As():
    Ainv=np.transpose(Ab,(0,2,1))
    for k in KS:
        X_=timesW(Ainv,k)
        m=inset(hkeys(X_))
        if m.any():
            for idx in np.where(m)[0]:
                hits[k]+=1
p(f"K1-Suche (Länge ≤ 6, {(nG+1)*len(B2)} Elemente A): Hash-Treffer je k: {hits}  ({time.time()-t:.0f} s)")
# Treffer exakt prüfen: alle B≤3 als Matrizen nicht gespeichert ⇒ bei Treffer B direkt in B≤3 suchen
H2=set(hkeys(B2).tolist())
def find_in_B3(X_):
    for C in [I]+list(G):
        Y=C.T@X_  # X = C·D, D ∈ B≤2
        hd=hkeys(Y[None])[0]
        if hd in H2: return True
    return False
p("Kontrolle timesW = A⁻¹ W_k:",all(np.allclose(timesW(G[:3].transpose(0,2,1),k),G[:3].transpose(0,2,1)@W(k)) for k in KS))
K1={}
for k in KS:
    ok=False
    if hits[k]:
        for Ab in As():
            Ainv=np.transpose(Ab,(0,2,1)); X_=timesW(Ainv,k); m=inset(hkeys(X_))
            for idx in np.where(m)[0]:
                if find_in_B3(X_[idx]): ok=True; break
            if ok: break
    K1[k]=ok
p("K1 bestätigt je k (bis Länge 6, über Hash-Werte; exakte Prüfung in k759c):",K1)
# K2: Wurzel von H_S in B≤3 (direkt) und U ∈ B≤6 mit U² = H_S nur über U = W_k-artige Treffer; zusätzlich U ∈ B≤3·B≤3 wird nicht vollständig gesucht
r2={k:0 for k in KS}
for Ab in As():
    A2=np.einsum('bij,bjk->bik',Ab,Ab)
    for k in KS:
        r2[k]+=int(np.sum(np.all(np.abs(A2-HS[k])<1e-8,axis=(1,2))))
p("K2-Suche: U ∈ B≤3 mit U² = H_S, Anzahl je k:",r2)
k1=all(K1[k] for k in range(9,16)); k2=k1 or all(r2[k]>0 for k in range(9,16))
p(f"K1 (alle k = 9..15, bis Länge 6): {k1}; K2 (bis Länge 3 bzw. über K1): {k2}")
p(f"Urteil nach Vorab-Regel: {'trägt' if k1 and k2 else 'trägt teilweise' if k2 else 'widerlegt'} (Wortsuche, nicht entschieden über Länge 6 hinaus)")
save()
