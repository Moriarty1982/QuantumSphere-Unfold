# Erkundung Teil 2: Mittel-Operator C̄ = (C − A C A)/2 (J über eine Periode gemittelt = u† C̄ u) und Ausschlag-Operator.
import os, numpy as np
_me=os.path.abspath(__file__); HERE=os.path.dirname(_me)
base=os.path.join(os.path.dirname(HERE),'kern_dritte_mode_h512','k743_kern_dritte_mode_h512.py')
src=open(base).read().split('# K0: Original')[0]
__file__=base; exec(src); __file__=_me
lines.clear()
def p(*a): s=" ".join(str(x) for x in a); print(s, flush=True); lines.append(s)
S=np.rint(T*np.sqrt(15)); A=S/np.sqrt(15); C=Cp.real
Cb=(C-A@C@A)/2; Bm=(C+A@C@A)/2; Cc=(C@A-A@C)/2   # J(t) = u†[Cb + cos2t·Bm + sin2t·Cc']u
p("A² = −1:",np.allclose(A@A,-np.eye(16)),"; C̄ vertauscht mit A:",np.allclose(Cb@A,A@Cb))
ev=np.linalg.eigvalsh(Cb); p("Eigenwerte C̄ (×60):",np.round(np.sort(ev)*60,6).tolist())
p("Spur C̄ =",round(np.trace(Cb),12),"; Spur C =",round(np.trace(C),12))
# Rand-Bedingung für einen Zustand: m = a − sqrt(b²+c²) > 0. Zufallszustände (Haar, 16×2): Anteil m>0
rng=np.random.default_rng(7); cnt=0; N=200000
for _ in range(N):
    u=rng.normal(size=(16,2))+1j*rng.normal(size=(16,2)); u/=np.linalg.norm(u)
    Au=A@u; J0=np.trace(u.conj().T@C@u).real; J1=np.trace(Au.conj().T@C@Au).real; c=np.trace(u.conj().T@C@Au).real
    cnt+= (J0+J1)/2>np.hypot((J0-J1)/2,c)
p(f"Zufallszustände (Haar, 16×2, {N}): Anteil mit J(t) > 0 für alle t unter S allein: {cnt/N:.4f}")
open(os.path.join(HERE,'k_j_haelt_c_out.txt'),'w').write("\n".join(lines)+"\n")
