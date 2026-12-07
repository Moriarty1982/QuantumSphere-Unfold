# H529 Nachtrag (nachträglich, nicht Teil des Urteils): woher kommt die Verlängerung? Einzelner Takt vs. Takt-Folge; Phase des ersten Takts; Lage der Nullstellen.
import os, sys, numpy as np
_me=os.path.abspath(__file__)
src=open(os.path.join(os.path.dirname(_me),'k761_takt_wk_op5_h529.py')).read().split('res={}')[0]
exec(src.replace("__file__=_me; OUT=OUT0","__file__=_me; OUT=os.path.dirname(_me)"))
lines.clear()
from scipy.integrate import solve_ivp
def t0_sched(u,K,times,tend=T1_):
    t=T0_; pts=sorted([x for x in times if T0_<x<tend])+[tend]
    for t1 in pts:
        def f(s,y): return (-1j*(M0+Cp/s**3)@y.reshape(16,2)).ravel()
        def ev(s,y): U=y.reshape(16,2); return np.trace(U.conj().T@Cp@U).real
        ev.terminal=True; ev.direction=-1
        sol=solve_ivp(f,(t,t1),u.ravel(),events=ev,rtol=1e-8,atol=1e-10,method="DOP853")
        if sol.t_events[0].size: return float(sol.t_events[0][0])
        u=sol.y[:,-1].reshape(16,2); t=t1
        if t>=tend-1e-12: return tend
        u=K@u
        if Jof(u)<=0: return t
    return tend
W=Wk(9); Hs=W@W
p("Nachtrag H529 (nachträglich). Ohne Takt: Median t₀",round(float(np.median(base)),3),"; Anteil t₀ > ½ + π/2 = 2,071:",round(float((base>0.5+np.pi/2).mean()),3))
for nm,times in (("nur ein Takt bei ½ + π/2",[0.5+np.pi/2]),("Takt-Folge ½ + nπ/2",[0.5+n*np.pi/2 for n in range(1,6)]),
                 ("nur ein Takt bei 2,30",[2.30]),("nur ein Takt bei 1,80",[1.80])):
    for kn,K in (("W_9",W),("H_S",Hs)):
        t0=np.array([t0_sched(uB(*draws[i],e8),K,times) for i in hits])
        p(f"  {nm:28s} {kn}: Median t₀ {np.median(t0):.3f}, Anteil t₀ = Takt-Zeit (J ≤ 0 direkt nach Sprung) {np.mean([any(abs(x-y)<1e-9 for y in times) for x in t0]):.3f}, J > 0 bis 8 {np.mean(t0>=T1_-1e-9):.3f}")
open(os.path.join(os.path.dirname(_me),'k761c_out.txt'),'w').write("\n".join(lines)+"\n")
