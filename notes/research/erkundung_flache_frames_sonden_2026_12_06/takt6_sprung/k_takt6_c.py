# Nachtrag zu k_takt6.py: Abbruch-Rate nach (Takt-Nummer × Phase φ = (t − ½) mod π) und Abstände zwischen Takten.
import os, json, numpy as np
D=os.path.dirname(os.path.abspath(__file__)); d=json.load(open(os.path.join(D,'k_takt6_daten.json')))
L=[]; p=lambda *a: (print(*a), L.append(" ".join(map(str,a))))
rows=[(j+1,x[0],x[2]>0,(x[0]-0.5)%np.pi, x[0]-(r[j-1][0] if j else 0.5)) for runs in d.values() for r in runs for j,x in enumerate(r)]
R=np.array(rows,dtype=float); J,T,M,PH,DT=R.T
bins=[0,np.pi/4,3*np.pi/8,np.pi/2,5*np.pi/8,3*np.pi/4,np.pi]
p("Abbruch-Rate (m > 0 nach dem Takt) nach Takt-Nummer j und Phase φ = (t − ½) mod π; Einträge Treffer/Takte")
p("  j  | "+" | ".join(f"φ∈[{a:.2f},{b:.2f})" for a,b in zip(bins,bins[1:])))
for j in range(1,9):
    c=[]
    for a,b in zip(bins,bins[1:]):
        s=(J==j)&(PH>=a)&(PH<b); c.append(f"{int(M[s].sum()):4d}/{int(s.sum()):4d}" if s.sum() else "     –   ")
    p(f"  {j}  | "+" | ".join(f"{x:>14}" for x in c))
p(""); p("Phase und Abstand je Takt-Nummer (Median)")
for j in range(1,9):
    s=J==j; p(f"  Takt {j}: t {np.median(T[s]):.3f}, φ {np.median(PH[s]):.3f} (φ/π {np.median(PH[s])/np.pi:.3f}), Abstand zum vorigen {np.median(DT[s]):.3f}, Rate {M[s].mean():.2f}")
# logistische Trennung: erklärt φ die Rate auch innerhalb fester j?
p(""); p("Innerhalb j = 3..6: Rate für φ < π/2 gegen φ ≥ π/2")
for j in range(3,7):
    s=J==j; lo=s&(PH<np.pi/2); hi=s&(PH>=np.pi/2)
    p(f"  j = {j}: φ < π/2 {M[lo].mean():.2f} ({int(lo.sum())}), φ ≥ π/2 {M[hi].mean():.2f} ({int(hi.sum())}), Anteil φ ≥ π/2 {hi.sum()/s.sum():.2f}")
open(os.path.join(D,'k_takt6_c_out.txt'),'w').write("\n".join(L)+"\n")
