# Zeit aus den Doppeldrehungen M = L(e_i)L(e_j) herauskürzen: gibt es eine Achse u mit M u = ±u (dann zerfällt M in 1 + 15)?
import os, sys, itertools, collections
import numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'k_viertel.py')).read().split("for n in (8,16):")[0])
lines=[]
for n in (8,16):
    mul=cd_mult(n); E=np.eye(n)
    L=[np.array([mul(E[i],E[k]) for k in range(n)]).T for i in range(n)]
    C=collections.Counter(); ex=None
    for i,j in itertools.product(range(1,n),repeat=2):
        if i==j: continue
        M=L[i]@L[j]
        w,V=np.linalg.eig(M)
        real=[k for k in range(n) if abs(w[k].imag)<1e-9]
        if not real: C["keine reelle Achse (M² = −1): Zeit nicht abspaltbar"]+=1; continue
        P=np.real(V[:,real]); plus=sum(1 for k in real if w[k].real>0); minus=len(real)-plus
        # Anteil von e_0 in den Fixachsen
        Q,_=np.linalg.qr(P); e0=np.linalg.norm(Q.T@E[0])**2
        C[f"reelle Achsen: {plus}× (+1), {minus}× (−1); e_0-Anteil im Fixraum {e0:.3f}"]+=1
        if ex is None:
            k=int(np.argmax(abs(M@E[0]))); s=int(round((M@E[0])[k])); s2=int(round((M@E[k])[0]))
            ex=f"Beispiel (i,j)=({i},{j}): M e_0 = {s:+d} e_{k}, M e_{k} = {s2:+d} e_0 ⇒ Zeitachse u = (e_0 {'+' if s>0 else '−'} e_{k})/√2 mit M u = {'+' if s*1==s2*1 or True else ''}…"
            for sg in (1,-1):
                u=(E[0]+sg*E[k])/np.sqrt(2); r=M@u
                if np.allclose(r,u): ex+=f" u=(e_0{'+' if sg>0 else '−'}e_{k})/√2 ist Fixachse (+1)."
                if np.allclose(r,-u): ex+=f" u=(e_0{'+' if sg>0 else '−'}e_{k})/√2 kehrt um (−1)."
    lines.append(f"=== Dimension {n} ==="); lines+= [f"  {v:4d} Paare: {k}" for k,v in sorted(C.items())]
    if ex: lines.append("  "+ex)
print("\n".join(lines)); open(os.path.join(OUT,"k_zeit_kuerzen_out.txt"),"w").write("\n".join(lines)+"\n")
