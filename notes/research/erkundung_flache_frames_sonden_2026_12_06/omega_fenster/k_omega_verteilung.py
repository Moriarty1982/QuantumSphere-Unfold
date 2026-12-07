# Erkundung Punkt 57, Nachtrag: Verteilung der t0 bei negativer Drehrichtung, Fenster bis t = 20
import os, sys
import numpy as np
_me=os.path.abspath(__file__)
src=open(os.path.join(os.path.dirname(_me),'k_omega_fenster.py')).read().split('import time, sys')[0]
__file__=os.path.join(os.path.dirname(_me),'k_omega_fenster.py'); exec(src); __file__=_me
lines.clear()
def p(*a): s=" ".join(str(x) for x in a); print(s); lines.append(s)
bins=[0.5,2,3,4,5,6,7,8,10,12,14,16,18,20.01]
for om,k in [(0.0,11),(-1.0,11),(-1.0,12),(-0.7,12),(-0.5,11),(-0.15,11),(0.5,11),(1.0,11)]:
    A=1j*(S/np.sqrt(15)+om*Xk(k))
    h=[i for i,d in enumerate(draws) if crit(*jets(A,Cp,uB(*d,e8)))[0]]
    t0=np.array([t_zero(A,Cp,uB(*draws[i],e8),tend=20.0)[0] for i in h])
    c,_=np.histogram(t0,bins)
    p(f"ω = {om:+.2f}, k = {k}: {len(h)} Treffer, Median t₀ (bis 20) {np.median(t0):.3f}, Anteil J > 0 bis 8 {np.mean(t0>=8):.3f}, bis 20 {np.mean(t0>=20-1e-9):.3f}")
    p("   Histogramm t₀ ["+", ".join(f"{bins[j]:g}–{bins[j+1]:.0f}: {c[j]}" for j in range(len(c)))+"]")
open(os.path.join(os.path.dirname(_me),'k_omega_verteilung_out.txt'),'w').write("\n".join(lines)+"\n")
