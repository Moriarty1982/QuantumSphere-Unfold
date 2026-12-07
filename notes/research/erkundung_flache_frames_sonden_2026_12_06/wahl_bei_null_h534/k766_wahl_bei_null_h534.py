# H534 (Vorab_H534.md): Wahl des besten W_k (k = 1..15) an jeder Nullstelle von J, ohne Raster, ohne Vorausschau. Saat 534 (blind).
import os, sys, json
import numpy as np
from multiprocessing import Pool
_me=os.path.abspath(__file__); HERE=os.path.dirname(_me)
base=os.path.join(os.path.dirname(HERE),'takt_nach_regel_h532','k764_takt_nach_regel_h532.py')
src=open(base).read().split('if __name__=="__main__":')[0]
__file__=base; exec(src); __file__=_me; OUT=HERE
lines.clear()
from scipy.integrate import solve_ivp
def make(Cm):
    def fC(s,y): return (-1j*(M0+Cm/s**3)@y.reshape(16,2)).ravel()
    def evC(s,y): U=y.reshape(16,2); return np.trace(U.conj().T@Cm@U).real
    evC.terminal=True; evC.direction=-1
    return fC,evC
def JC(u,Cm): return np.trace(u.conj().T@Cm@u).real
def run_star(u,opts,tend,Cm=None,rng=None):
    """R*: an J = 0 das k aus opts mit größtem J nach dem Takt (rng: zufällig unter ΔJ > 0)."""
    Cm=Cp if Cm is None else Cm; fC,evC=make(Cm)
    t=T0_; n=0; ks=[]; tl=None
    while True:
        sol=solve_ivp(fC,(t,tend),u.ravel(),events=evC,rtol=1e-9,atol=1e-11,method="DOP853")
        if not sol.t_events[0].size:
            uend=sol.y[:,-1].reshape(16,2); return dict(t0=tend,n=n,ks=ks,tl=tl,u=uend,Jmin=None)
        t=float(sol.t_events[0][0]); u=sol.y_events[0][0].reshape(16,2)
        if rng is None: kk=max(opts,key=lambda q: (JC(WK[q]@u,Cm),-q))
        else:
            good=[q for q in opts if JC(WK[q]@u,Cm)>1e-12]
            kk=good[rng.integers(len(good))] if good else opts[0]
        u=WK[kk]@u; n+=1; ks.append(kk); tl=t
        if JC(u,Cm)<=1e-12 or n>=MAXK: return dict(t0=t if n<MAXK else -t,n=n,ks=ks,tl=tl,u=u,Jmin=None)
def hitsC(seed,Cm):
    rng=np.random.default_rng(seed)
    draws=[(A,B,rng.uniform(0,np.pi/2),rng.uniform(0,2*np.pi)) for A in plus for B in minus for _ in range(400)]
    out=[]
    for A,B,th,ph in draws:
        u=np.zeros((16,2),complex); u[A,0]=1; u[B,1]=np.cos(th); u[e8,1]=np.exp(1j*ph)*np.sin(th)
        if crit(*jets(M0,Cm,u))[0]: out.append(u)
    return out
ALL=list(range(1,16)); LOW=list(range(9,16)); UP=list(range(1,8))
def job(a):
    u,opts,tend,sgn,seed=a
    Cm=Cp*sgn; rng=None if seed is None else np.random.default_rng(seed)
    r=run_star(u,opts,tend,Cm,rng); r['u']=None; return r
def A(rs,tend): t=np.array([abs(r['t0']) for r in rs]); return float((t>=tend-1e-9).mean())
if __name__=="__main__":
    U=hitsC(534,Cp)
    with Pool(4) as pool:
        b=pool.map(job,[(u,[],8.0,1,None) for u in U]) if False else None
        bt=np.array([t_zero(M0,Cp,u)[0] for u in U])
        p(f"Saat 534: {len(U)} Treffer; ohne Takt Median t₀ {np.median(bt):.3f}, Anteil bis 8 {(bt>=T1_-1e-9).mean():.3f}")
        r8=pool.map(job,[(u,ALL,8.0,1,None) for u in U]); r32=pool.map(job,[(u,ALL,32.0,1,None) for u in U]); r8m=pool.map(job,[(u,LOW,8.0,1,None) for u in U])
        A8,A32,A8m=A(r8,8),A(r32,32),A(r8m,8)
        cap=sum(1 for r in r32 if r['t0']<0)
        n32=np.array([r['n'] for r in r32]); tl=np.array([r['tl'] if r['tl'] else 0.5 for r in r32])
        p(""); p("Urteil: Regel R* (Wahl k = 1..15 bei J = 0), Saat 534")
        p(f"  A₈ = {A8:.3f} | A₃₂ = {A32:.3f} | A₈⁻ (nur k = 9..15) = {A8m:.3f} | Takte bis 32: Median {np.median(n32):.0f}, max {n32.max()} | letzter Takt Median t = {np.median(tl):.2f}, max {tl.max():.2f} | Grenze 500: {cap}")
        K1=A8>=0.80; K2=A32>=0.70; K3=A8m<=A8/2
        p(f"K1 (A₈ ≥ 0,80): {K1}; K2 (A₃₂ ≥ 0,70): {K2}; K3 (A₈⁻ ≤ A₈/2): {K3}")
        v='trägt' if (K1 and K2 and K3) else ('trägt teilweise' if K1 and (K2+K3)==1 else 'widerlegt')
        p(f"Urteil nach Vorab-Regel: {v}")
        p(""); p("Nebenbefunde (nicht im Urteil):")
        rr=pool.map(job,[(u,ALL,8.0,1,1000*i+j) for i,u in enumerate(U) for j in range(10)])
        p(f"  Zufällig unter helfenden Drehungen (ΔJ > 0), 10 Wiederholungen: A₈ = {A(rr,8):.3f}")
        rr=pool.map(job,[(u,ALL,32.0,1,1000*i+j) for i,u in enumerate(U) for j in range(10)])
        p(f"     dasselbe bis 32: A₃₂ = {A(rr,32):.3f}")
        ru=pool.map(job,[(u,UP,8.0,1,None) for u in U]); p(f"  nur k = 1..7: A₈ = {A(ru,8):.3f}")
        from collections import Counter
        c=Counter(k for r in r32 for k in r['ks']); p(f"  gewählte k (bis 32): {dict(sorted(c.items()))}")
        # Zustand nach letztem Takt (bis 32): Gewichte bei t = 32 und Minimum J auf [t_letzt, 32]
        stats=[]
        for u in U[:60]:
            r=run_star(u,ALL,32.0)
            if r['t0']<32: continue
            fC,_=make(Cp)
            t1=r['tl'] if r['tl'] else 0.5
            # neu integrieren von letztem Takt: dazu Lauf bis tl wiederholen ist teuer; nehmen Endzustand rückwärts integrieren
            sol=solve_ivp(fC,(32.0,t1+1e-9),r['u'].ravel(),rtol=1e-9,atol=1e-11,method="DOP853",dense_output=True)
            ts=np.linspace(t1+1e-6,32,4000); Js=[JC(sol.sol(s).reshape(16,2),Cp) for s in ts]
            w=np.sum(abs(r['u'])**2,axis=1); tau_=np.real(np.diag(Cp))*4
            stats.append((min(Js),w[tau_>0].sum(),w[tau_<0].sum(),w[tau_==0].sum()))
        s=np.array(stats)
        p(f"  Zustand nach letztem Takt (erste 60 Treffer, {len(s)} bis 32): min J danach Median {np.median(s[:,0]):.4f} (min {s[:,0].min():.4f}); Gewicht bei t = 32 oben/unten/Kern Median {np.median(s[:,1]):.3f}/{np.median(s[:,2]):.3f}/{np.median(s[:,3]):.3f}")
        U2=hitsC(532,Cp); r=pool.map(job,[(u,ALL,32.0,1,None) for u in U2]); p(f"  Saat 532 ({len(U2)} Treffer): A₃₂ = {A(r,32):.3f} (erwartet 1)")
        UT=hitsC(534,-Cp); r=pool.map(job,[(u,ALL,8.0,-1,None) for u in UT]); r2=pool.map(job,[(u,ALL,32.0,-1,None) for u in UT])
        p(f"  T-Lesart (C → −C, {len(UT)} Treffer): A₈ = {A(r,8):.3f}, A₃₂ = {A(r2,32):.3f}")
        u=U[0]; r=run_star(u,ALL,8.0)
        p("Für die Gegenprobe: erster Treffer, Wahlen",r['ks'],"; Taktzeiten",[round(x,6) for x in []] ,"; t₀",r['t0'],"; J(8) =",round(JC(r['u'],Cp),8))
        # Taktzeiten separat
        fC,evC=make(Cp); t=T0_; uu=u; tz=[]
        for kk in r['ks']:
            sol=solve_ivp(fC,(t,8.0),uu.ravel(),events=evC,rtol=1e-9,atol=1e-11,method="DOP853"); t=float(sol.t_events[0][0]); uu=WK[kk]@sol.y_events[0][0].reshape(16,2); tz.append(round(t,6))
        p("   Taktzeiten",tz)
        json.dump({'S':S.astype(int).tolist(),'tau':tau.tolist(),'u0re':u.real.tolist(),'u0im':u.imag.tolist()},open(os.path.join(OUT,'k766_daten.json'),'w'))
    open(os.path.join(OUT,'k766_out.txt'),'w').write("\n".join(lines)+"\n")
