# H532 Nachtrag (nachträglich, nicht im Urteil): Wahl bei J = 0 — Zahl der Takte, Fenster 16/32, Anteil |u0|² am Takt, nur k = 9..15 als Optionen
import os, sys, numpy as np
from multiprocessing import Pool
sys.argv=[sys.argv[0]]
_me=os.path.abspath(__file__); HERE=os.path.dirname(_me)
src=open(os.path.join(HERE,'k764_takt_nach_regel_h532.py')).read().split('if __name__=="__main__":')[0]
__file__=os.path.join(HERE,'k764_takt_nach_regel_h532.py'); exec(src); __file__=_me
lines.clear()
def run_choose(u,opts,tend):
    t=T0_; n=0; ks=[]; u0s=[]
    ev.thr=0.0
    while True:
        sol=solve_ivp(f,(t,tend),u.ravel(),events=ev,rtol=1e-9,atol=1e-11,method="DOP853")
        if not sol.t_events[0].size: return tend,n,ks,u0s
        t=float(sol.t_events[0][0]); u=sol.y_events[0][0].reshape(16,2)
        u0s.append(float(np.sum(abs(u[idx[0]])**2)))
        kk=max(opts,key=lambda q: Jof(WK[q]@u)); u=WK[kk]@u; n+=1; ks.append(kk)
        if Jof(u)<=1e-12 or n>=MAXK: return t,n,ks,u0s
def job2(a): return run_choose(*a)
if __name__=="__main__":
    U=[h[0] for h in hits_of(532)]
    with Pool(4) as pool:
        for nm,opts in (("k = 1..15",list(range(1,16))),("k = 9..15",list(range(9,16))),("k = 1..7",list(range(1,8)))):
            for tend in (8.0,16.0,32.0):
                o=pool.map(job2,[(u,opts,tend) for u in U]); t0=np.array([x[0] for x in o]); n=np.array([x[1] for x in o])
                p(f"Wahl {nm}, Fenster {tend:g}: Anteil bis Rand {(t0>=tend-1e-9).mean():.3f}, Median t₀ {np.median(t0):.2f}, Takte Median {np.median(n):.0f} (max {n.max()}), Takte je Zeiteinheit {np.median(n/(t0-0.5)):.2f}")
            u0=np.concatenate([x[3] for x in o]) if any(x[3] for x in o) else np.array([0.])
            p(f"   |u₀|² am Takt (Fenster 32): Median {np.median(u0):.3f}, min {u0.min():.3f}")
    open(os.path.join(HERE,'k764c_out.txt'),'w').write("\n".join(lines)+"\n")
