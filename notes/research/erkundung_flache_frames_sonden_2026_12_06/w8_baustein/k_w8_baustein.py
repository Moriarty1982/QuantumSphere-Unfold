# Erkundung Punkt 63: W_8 aus ganzzahligen Bausteinen (Go-artig: exakte Teilzüge kombinieren)
# Idee: W_k (k≠8) ist ein Wort (H527). Gibt es ein ganzzahliges Element c im Erzeugnis mit c e0 = ±e0, c e_k = ±e8,
# dann ist c W_k c⁻¹ die Viertel-Drehung in der Ebene (e0, e8), also W_8 oder W_8⁻¹.
import os, json, collections, itertools
import numpy as np
from scipy.linalg import expm
_HERE=os.path.dirname(os.path.abspath(__file__)); D0=os.path.dirname(_HERE)
src=open(os.path.join(D0,'k_gemischt.py')).read().split('p("")\np("Alle 16 Seitenmuster')[0].replace("_C=os.path.abspath(__file__)","_C=os.path.join(D0,'k_gemischt.py')")
exec(src); lines.clear()
OUT=os.path.join(_HERE,'k_w8_baustein_out.txt')
def p(*a):
    s_=" ".join(str(x) for x in a); print(s_,flush=True); lines.append(s_); open(OUT,'w').write("\n".join(lines)+"\n")
I=np.eye(16); r2=np.sqrt(2); zs=sorted(zd)
def Q(side,z,e=1):
    i,j,s=z; M=L if side=='L' else R
    return expm(e*np.pi/2*(M[i]+s*M[j])/r2)
def name(side,z,e):
    i,j,s=z; return f"Q{'⁻¹' if e<0 else ''}[{side}(e{i}{'+' if s>0 else '-'}e{j})]"
def Wm(k):
    m=I.copy(); m[:,0]=0; m[:,k]=0; m[k,0]=1; m[0,k]=-1; return m
# 1) ganzzahlige Bausteine aus gespiegelten Sechser-Wörtern Q_L(a)Q_L(b)Q_L(c)Q_R(c)Q_R(b)Q_R(a), je Stelle Q oder Q⁻¹
letters=[(z,e) for z in zs for e in (1,-1)]
QL=np.array([Q('L',z,e) for z,e in letters]); QR=np.array([Q('R',z,e) for z,e in letters]); m=len(letters)
Mid=np.einsum('aij,ajk->aik',QL,QR)
bau={}   # Matrix -> Wort (erstes gefundenes)
for a in range(m):
    for b in range(m):
        Wt=np.einsum('ij,cjk,kl->cil',QL[a]@QL[b],Mid,QR[b]@QR[a])
        ok=np.abs(Wt-np.round(Wt)).max((1,2))<1e-9
        for c in np.nonzero(ok)[0]:
            key=np.round(Wt[c]).astype(int).tobytes()
            if key not in bau: bau[key]=(a,b,int(c))
p(f"1) Ganzzahlige Elemente aus gespiegelten Sechser-Wörtern: {len(bau)} verschiedene")
mats={k:np.frombuffer(k,dtype=int).reshape(16,16) for k in bau}
mv=collections.Counter(int(np.nonzero(M[:,8])[0][0]) for M in mats.values())
p("   Bild von e8 (Index) → Anzahl Elemente:",dict(sorted(mv.items())))
# 2) Baustein c mit c e0 = ±e0 und c e_k = ±e8
def word_of(key):
    a,b,c=bau[key]; (za,ea),(zb,eb),(zc,ec)=letters[a],letters[b],letters[c]
    return [('L',za,ea),('L',zb,eb),('L',zc,ec),('R',zc,ec),('R',zb,eb),('R',za,ea)]
W527=json.load(open(os.path.join(D0,'nullteiler_drehung_zeit_h527','k759c_woerter.json')))
def parse(tok):   # "Q[L(e1-e10)]"
    side=tok[2]; inner=tok[4:-2]; sgn=1 if '+' in inner else -1
    i,j=inner.replace('e','').replace('+',' ').replace('-',' ').split(); return (side,(int(i),int(j),sgn),1)
def ev(word):
    g=I.copy()
    for side,z,e in word: g=g@Q(side,z,e)
    return g
def inv(word): return [(s,z,-e) for s,z,e in reversed(word)]
found={}
for k in range(9,16):
    wk=[parse(t) for t in W527[str(k)]]
    assert np.allclose(ev(wk),Wm(k)) or np.allclose(ev(wk),Wm(k).T)
    for key,M in mats.items():
        if abs(M[0,0])==1 and abs(M[8,k])==1:
            cw=word_of(key); w=cw+wk+inv(cw); g=ev(w)
            if np.allclose(g,Wm(8),atol=1e-9): found[k]=w; break
            if np.allclose(g,Wm(8).T,atol=1e-9): found[k]=inv(w); break
for k,w in found.items():
    g=ev(w)
    p(f"2) k = {k}: Wort der Länge {len(w)} = W8 (e0 → e8, alle 14 übrigen Richtungen fest): {np.allclose(g,Wm(8),atol=1e-12)}, max. Abweichung {np.abs(g-Wm(8)).max():.1e}")
    p("   ", " ".join(name(*t) for t in w))
json.dump({str(k):[name(*t) for t in w] for k,w in found.items()},open(os.path.join(_HERE,'k_w8_baustein_woerter.json'),'w'),ensure_ascii=False,indent=1)
# 3) Was der Baustein c für k = 9 tut (signierte Permutation)
w=found[9]; cw=w[:6]; C=np.round(ev(cw)).astype(int)
p("3) Baustein c (erste sechs Buchstaben des Wortes für k = 9) als signierte Permutation, nur bewegte Richtungen e_j → ±e_i:")
p("   ", ", ".join(f"e{j}→{'+' if C[i,j]>0 else '−'}e{i}" for j in range(16) for i in range(16) if C[i,j]!=0 and not (i==j and C[i,j]==1)))
p("   Damit: W8 = c W9 c⁻¹ mit W9 aus H527; Länge 6 + 6 + 6 = 18. Kürzeste Länge liegt zwischen 9 und 18 (bis 8 keins, Punkt 62).")
