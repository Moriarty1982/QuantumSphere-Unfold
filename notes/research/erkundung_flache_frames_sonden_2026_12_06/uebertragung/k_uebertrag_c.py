# Nachtrag: welche Startphasen φ lässt die Startauswahl (J > 0, H > 0, ä > 0) zu? Gleichmäßiges Gitter in θ, φ, alle 49 Paare.
import os, numpy as np
_ME_UC=os.path.abspath(__file__)
base=os.path.join(os.path.dirname(_ME_UC),'k_uebertrag.py')
src=open(base).read().split("rows=[]")[0]
__file__=base; exec(src); __file__=_ME_UC; _me=_ME_UC; MYDIR=os.path.dirname(_ME_UC); lines.clear()
up=[i for i in range(16) if tauv[i]>0]; lo=[i for i in range(16) if tauv[i]<0]
ths=np.linspace(0.01,np.pi/2-0.01,40); phs=np.linspace(0,2*np.pi,72,endpoint=False)
quad=np.zeros(4); tot=0; Hpos=np.zeros(4)
for A_ in up[:2]:
  for B_ in lo:
    for th in ths:
      for ph in phs:
        u=np.zeros((16,2),complex); u[A_,0]=1; u[B_,1]=np.cos(th); u[8,1]=np.exp(1j*ph)*np.sin(th)
        J,Jd,Jdd=jets(M0,Cp,u); ok,H,acc=crit(J,Jd,Jdd); q=int(np.mod(ph,2*np.pi)//(np.pi/2))
        if H is not None and H>0: Hpos[q]+=1
        if ok: quad[q]+=1; tot+=1
p(f"Gitter θ × φ (40 × 72), A ∈ {{2 obere}}, B alle 7: Startauswahl erfüllt {tot}; nach Quadrant von φ (I, II, III, IV): {quad.astype(int).tolist()}")
p(f"Nur H > 0 (ohne ä > 0) nach Quadrant: {Hpos.astype(int).tolist()}  ⇒ H > 0 wählt cos φ < 0 (exakt, Punkt 86), ä > 0 wählt zusätzlich sin φ < 0")
open(os.path.join(MYDIR,'k_uebertrag_c_out.txt'),'w').write("\n".join(lines)+"\n")
