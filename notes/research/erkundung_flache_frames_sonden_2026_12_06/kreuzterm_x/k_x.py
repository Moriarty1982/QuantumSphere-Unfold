# Erkundung (ohne Vorab-Notiz, nach Punkt 85): Vorzeichen des Kreuzterms X am zweiten Takt.
import os, numpy as np
from collections import Counter
_ME_X=os.path.abspath(__file__)
src=open(os.path.join(os.path.dirname(os.path.dirname(_ME_X)),'hin_rueck','k_hin_rueck.py')).read().rsplit('if __name__=="__main__":',1)[0]
__file__=os.path.join(os.path.dirname(os.path.dirname(_ME_X)),'hin_rueck','k_hin_rueck.py'); exec(src); __file__=_ME_X; _me=_ME_X; MYDIR=os.path.dirname(_ME_X); lines.clear()
Cb=(Cp-A0@Cp@A0)/2
p("C̄ = (C − ACA)/2 in der Sonden-Basis, ·60 gerundet (Zeilen 0 und 8, dann je untere Zeile B):")
p("  60·C̄[0,·] = "+str(np.rint(60*Cb[0]).astype(int).tolist()))
p("  60·C̄[8,·] = "+str(np.rint(60*Cb[8]).astype(int).tolist()))
p(f"  60·C̄ ganzzahlig: {np.allclose(60*Cb,np.rint(60*Cb))}")
lo=[i for i in range(16) if tauv[i]<0]; up=[i for i in range(16) if tauv[i]>0]
for b in lo[:2]: p(f"  60·C̄[{b},·] = "+str(np.rint(60*Cb[b]).astype(int).tolist()))
rows=[]
for u in [x for sd in [534,535,536] for x in hitsC(sd,Cp)]:
    A_,B_=AB(u); o='S=−1' if S[A_,B_]<0 else ('CD' if (A_^B_)==8 else 'S=+1')
    fC,evC=make(Cp); sol=solve_ivp(fC,(T0_,32.0),u.ravel(),events=evC,rtol=1e-10,atol=1e-12,method="DOP853")
    u1=sol.y_events[0][0].reshape(16,2); k=max(ALL,key=lambda q:(JC(WK[q]@u1,Cp),-q)); v=WK[k]@u1; s=next_zero(v)
    x=np.cos(s)*v+np.sin(s)*(A0@v); kb=POS[k]; w=WK[k]@x
    P=np.zeros_like(w); P[[0,kb]]=w[[0,kb]]; Q=w-P
    X=2*np.real(np.trace((A0@P).conj().T@Cp@(A0@Q))); X4=4*np.real(np.trace(P.conj().T@Cb@Q))
    col=[4*np.real(np.vdot(P[:,c],Cb@Q[:,c])) for c in (0,1)]
    # Beiträge nach Zeile von P (0 oder B) und Zielindex j in Q
    contrib={}
    for c in (0,1):
        for r in (0,kb):
            for j in range(16):
                if j in (0,kb): continue
                val=4*np.real(np.conj(P[r,c])*Cb[r,j]*Q[j,c])
                key=('e0' if r==0 else 'eB', 'Kern e8' if j==8 else ('A' if j==A_ else ('oben' if tauv[j]>0 else 'unten')), c)
                contrib[key]=contrib.get(key,0)+val
    rows.append((o,X,X4,col,contrib,kb==B_))
R=rows
p(f"\nX = 4 Re⟨P, C̄ Q⟩: max |X − 4Re⟨P,C̄Q⟩| = {max(abs(r[1]-r[2]) for r in R):.1e}; Takt-Ebene = Start-Sonde B: {sum(r[5] for r in R)}/{len(R)}")
for o in ['S=−1','CD','S=+1']:
    v=[r for r in R if r[0]==o]; cs=np.array([r[3] for r in v])
    p(f"\n{o} (n = {len(v)}): X Median {np.median([r[1] for r in v]):+.4f}; Spalte 1 (Start e_A) {np.median(cs[:,0]):+.4f} (< 0: {(cs[:,0]<0).mean():.2f}), Spalte 2 (Start e_B, e₈) {np.median(cs[:,1]):+.4f} (< 0: {(cs[:,1]<0).mean():.2f})")
    keys=sorted({k for r in v for k in r[4]})
    for kk in keys:
        a=np.array([r[4].get(kk,0) for r in v])
        if np.median(abs(a))>2e-3: p(f"   P-Zeile {kk[0]}, Q-Teil {kk[1]:8s}, Spalte {kk[2]+1}: Median {np.median(a):+.4f}, < 0: {(a<0).mean():.2f}")
open(os.path.join(MYDIR,'k_x_out.txt'),'w').write("\n".join(lines)+"\n")
