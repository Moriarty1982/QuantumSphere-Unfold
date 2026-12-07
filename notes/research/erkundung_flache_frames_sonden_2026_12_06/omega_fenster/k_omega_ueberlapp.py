# Erkundung Punkt 57, Nachtrag: Überlapp von X_k mit S und Eigenwerte von A(ω) = S/√15 + ω X_k
import os
import numpy as np
_me=os.path.abspath(__file__)
src=open(os.path.join(os.path.dirname(_me),'k_omega_fenster.py')).read().split('import time, sys')[0]
__file__=os.path.join(os.path.dirname(_me),'k_omega_fenster.py'); exec(src); __file__=_me
lines.clear()
def p(*a): s=" ".join(str(x) for x in a); print(s); lines.append(s)
for k in range(9,16):
    X=Xk(k); ov=np.sum(S*X)/2; i0,ik=int(np.argmax(P[0])),int(np.argmax(P[k]))
    p(f"k = {k}: S-Eintrag (e0 → e_k) im Sonden-Raum = {S[ik,i0]:+.0f}, X_k-Eintrag = {X[ik,i0]:+.0f}, ½⟨S, X_k⟩ = {ov:+.0f}")
for om in (-1.0,-0.7,-0.6,-0.5,0.0,0.5,1.0):
    A=S/np.sqrt(15)+om*Xk(11); w=np.sort(np.abs(np.linalg.eigvals(A).imag))[::2]
    p(f"ω = {om:+.1f}, k = 11: |Frequenzen| von A = {np.round(w,4).tolist()}")
open(os.path.join(os.path.dirname(_me),'k_omega_ueberlapp_out.txt'),'w').write("\n".join(lines)+"\n")
