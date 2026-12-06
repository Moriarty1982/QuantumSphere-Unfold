# Erkundung Punkt 45 (Marc 23:15, Karte „Grund für e8 suchen (Erkundung)“): Welche Kopplungen von e8 verlängern den OP5-Lauf (H514)?
# Keine Vorab-Notiz. Gleiche Ziehungen wie H514 (Saat 514, Klasse B), je Variante von T: Treffer (J, H, ä > 0 bei t = ½) und Median t₀ (erste Nullstelle von J).
import os, sys
import numpy as np
_me=os.path.abspath(__file__); OUT0 = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(_me)
k743=os.path.join(os.path.dirname(_me),'kern_dritte_mode_h512','k743_kern_dritte_mode_h512.py')
src=open(k743).read().split('# K0: Original')[0]
__file__=k743; exec(src); __file__=_me; OUT=OUT0
lines.clear()
def p(*a): s=" ".join(str(x) for x in a); print(s); lines.append(s)
e0,e8=core
S=np.rint(T*np.sqrt(15))
up=[j for j in range(16) if tau[j]==1]; dn=[j for j in range(16) if tau[j]==-1]
def setc(A,i,js,val=None,scale=None):
    A=A.copy()
    for j in js:
        v=A[i,j]*scale if scale is not None else val
        A[i,j]=v; A[j,i]=-v
    return A
V={"T (Original-Kopplung)":S,
   "Eintrag e0–e8 = 0":setc(S,e0,[e8],0),
   "e8 → obere Hälfte = 0":setc(S,e8,up,0),
   "e8 → untere Hälfte = 0":setc(S,e8,dn,0),
   "e0 → obere Hälfte = 0":setc(S,e0,up,0),
   "e0 → untere Hälfte = 0":setc(S,e0,dn,0),
   "anderer Kern entkoppelt (für e8: e0 aus)":setc(setc(S,e0,up+dn,0),e0,[e8],0),
   "anderer Kern entkoppelt (für e0: e8 aus)":setc(setc(S,e8,up+dn,0),e8,[e0],0),
   "Vorzeichen Zeile e8 gedreht (Kontrolle, = Basiswechsel e8 → −e8)":setc(S,e8,up+dn+[e0],scale=-1),
   "e8 → untere Hälfte Vorzeichen gedreht (e8 gleichförmig)":setc(S,e8,dn,scale=-1),
   "e0 → untere Hälfte Vorzeichen gedreht (e0 im τ-Muster)":setc(S,e0,dn,scale=-1)}
rng=np.random.default_rng(514)
draws=[(A,B,rng.uniform(0,np.pi/2),rng.uniform(0,2*np.pi)) for A in plus for B in minus for _ in range(400)]
def uB(A,B,th,phi,k):
    u=np.zeros((16,2),complex); u[A,0]=1; u[B,1]=np.cos(th); u[k,1]=np.exp(1j*phi)*np.sin(th); return u
p("Punkt 45 / Zerlegung der Kopplung. Gleiche Ziehungen wie H514 (Saat 514, Klasse B, 19600).")
for nm,Sv in V.items():
    M=1j*Sv/np.sqrt(15); q=np.allclose((Sv/np.sqrt(15))@(Sv/np.sqrt(15)),-np.eye(16))
    out=[]
    for kn,k in (("e0",e0),("e8",e8)):
        h=[i for i,d in enumerate(draws) if crit(*jets(M,Cp,uB(*d,k)))[0]]
        t0=[t_zero(M,Cp,uB(*draws[i],k))[0] for i in h]
        out.append(f"{kn}: {len(h):3d} Treffer, Median t₀ {np.median(t0) if t0 else float('nan'):.3f}")
    p(f"  {nm:62s} Vierteldrehung {str(q):5s} | "+" | ".join(out))
# Startableitungen: J'(½) aus dem Kreuzterm B–K
p("")
p("Startableitung: J'(½) = 2 Re⟨u₂| i[M, C] |u₂⟩ hat nur den Kreuzterm B–K: J'(½) = −½·cos θ sin θ·Re(e^{iφ})·T_{BK}·(−1)… (Betrag |T_{BK}| = 1/√15 für alle B, K).")
p("  ⇒ der Start sieht nur den einen Eintrag T_{BK}; e0 und e8 unterscheiden sich am Start nur im Vorzeichen, das die Phase φ ausgleicht. Der Unterschied entsteht im Lauf.")
open(os.path.join(OUT,'k_e8_zerlegung_out.txt'),'w').write("\n".join(lines)+"\n")
