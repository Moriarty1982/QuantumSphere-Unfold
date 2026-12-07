# H527, nachträglich (nicht Teil des Urteils): Struktur der gefundenen Wörter W_k = Q_L(a)Q_L(b)Q_L(c) · Q_R(c)Q_R(b)Q_R(a)
import os, json
import numpy as np
from scipy.linalg import expm
_SELF=os.path.abspath(__file__); HERE=os.path.dirname(_SELF)
src=open(os.path.join(os.path.dirname(HERE),'nullteiler_drehung_h517','k748_nullteiler_drehung_h517.py')).read().split('A=set(ass)')[0]
src=src.replace("OUT=os.path.dirname(os.path.abspath(__file__))","OUT=HERE")
exec(src); lines.clear()
def p(*a): s_=" ".join(str(x) for x in a); print(s_,flush=True); lines.append(s_)
I=np.eye(16)
def LZ(i,j,s): return (L[i]+s*L[j])/np.sqrt(2)
def RZ(i,j,s): return (R[i]+s*R[j])/np.sqrt(2)
def W(k):
    M=I.copy(); M[:,0]=0; M[:,k]=0; M[k,0]=1; M[0,k]=-1; return M
def parse(n):
    side=n[2]; body=n[4:-2]; s=1 if '+' in body else -1; a,b=body.replace('+','-').split('-'); return side,int(a[1:]),int(b[1:]),s
words=json.load(open(os.path.join(HERE,'k759c_woerter.json')))
p("L(ẑ) und R(ẑ) vertauschen für alle 84 ẑ:",all(np.allclose(LZ(i,j,s)@RZ(i,j,s),RZ(i,j,s)@LZ(i,j,s)) for (i,j,s) in zd))
for k,w in words.items():
    k=int(k); zs=[parse(n)[1:] for n in w[:3]]
    PL=expm(np.pi/2*LZ(*zs[0]))@expm(np.pi/2*LZ(*zs[1]))@expm(np.pi/2*LZ(*zs[2]))
    PR=expm(np.pi/2*RZ(*zs[2]))@expm(np.pi/2*RZ(*zs[1]))@expm(np.pi/2*RZ(*zs[0]))
    ev=np.angle(np.linalg.eigvals(PL))/np.pi
    p(f"k = {k}: ẑ = {zs}; Indizes a⊕b⊕c der drei Nullteiler (XOR der Paare): {[i^j for i,j,_ in zs]}; "
      f"P_L·P_R = W_k: {np.allclose(PL@PR,W(k))}; P_L P_R = P_R P_L: {np.allclose(PL@PR,PR@PL)}; "
      f"P_L allein feste Richtungen: {int(np.sum(np.isclose(np.diag(PL),1)))}; Eigenwinkel von P_L / π (gerundet): {sorted(set(np.round(ev,4)))[:6]}…")
open(os.path.join(HERE,'k759d_out.txt'),'w').write("\n".join(lines)+"\n")
