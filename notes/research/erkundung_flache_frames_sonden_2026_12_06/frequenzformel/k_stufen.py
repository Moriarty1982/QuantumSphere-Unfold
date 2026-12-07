# Erkundung Punkt 58, Teil 2: Lage der t0-Häufungen gegen die Frequenzen ν±
import os
import numpy as np
_me=os.path.abspath(__file__); _HERE=os.path.dirname(_me)
base=os.path.join(os.path.dirname(_HERE),'omega_fenster','k_omega_fenster.py')
src=open(base).read().split('import time, sys')[0]
__file__=base; exec(src); __file__=_me
lines.clear()
def p(*a): s_=" ".join(str(x) for x in a); print(s_); lines.append(s_)
def clusters(t):
    t=np.sort(t); c=[[t[0]]]
    for v in t[1:]:
        (c[-1].append(v) if v-c[-1][-1]<0.25 else c.append([v]))
    return [(float(np.median(g)),len(g)) for g in c if len(g)>=5]
for om in (-1.0,-0.7,-0.5,-0.25,0.0,0.25,0.5,1.0):
  for k in (11,12):
    A=1j*(S/np.sqrt(15)+om*Xk(k))
    h=[i for i,d in enumerate(draws) if crit(*jets(A,Cp,uB(*d,e8)))[0]]
    t0=np.array([t_zero(A,Cp,uB(*draws[i],e8),tend=20.0)[0] for i in h])
    r=np.sqrt(1+om/np.sqrt(15)+om**2/4); np_,nm=om/2+r,-om/2+r
    cl=clusters(t0); gaps=[round(cl[j+1][0]-cl[j][0],3) for j in range(len(cl)-1)]
    p(f"ω = {om:+.2f}, k = {k}: ν₊ = {np_:.4f}, ν₋ = {nm:.4f}; Perioden π (Frequenz 1, Takt 2), 2π/(ν₊+ν₋) = {2*np.pi/(np_+nm):.3f}, 2π/(1+ν₊) = {2*np.pi/(1+np_):.3f}, 2π/(1+ν₋) = {2*np.pi/(1+nm):.3f}")
    p(f"      Häufungen t₀ (≥ 5 Läufe, Mitte/Anzahl): {[(round(a,3),n) for a,n in cl]}; Abstände {gaps}")
open(os.path.join(_HERE,'k_stufen_out.txt'),'w').write("\n".join(lines)+"\n")
