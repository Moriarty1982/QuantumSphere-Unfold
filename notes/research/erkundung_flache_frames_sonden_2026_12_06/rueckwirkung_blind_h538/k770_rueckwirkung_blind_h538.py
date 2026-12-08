# H538 (Vorab_H538.md): Rechenzeit-Grenze 300 s je Lauf (Abbruch = nicht gehalten, offen gezählt).
# Rückwirkung a³ = λ J/t, λ = c·t₀⁴/J(t₀), ohne Takt, blind auf Saat 538. Code aus Punkt 84 (k_rueckwirkung.py) übernommen.
import os, sys, json, numpy as np
from multiprocessing import Pool
_me=os.path.abspath(__file__); HERE=os.path.dirname(_me); _H538=HERE
base=os.path.join(os.path.dirname(HERE),'rueckwirkung_a3','k_rueckwirkung.py')
src=open(base).read().rsplit('if __name__=="__main__":',1)[0]
__file__=base; exec(src); _me=os.path.join(_H538,'k770_rueckwirkung_blind_h538.py'); __file__=_me; HERE=_H538
lines.clear()
import time
WALL=300.0   # Rechenzeit-Grenze je Lauf (s); Überschreitung = Löser-Abbruch, zählt nach Vorab-Regel als nicht gehalten
class _Wall(Exception): pass
def backW(u,lam,tend,rtol=1e-7):
    t0w=time.time()
    def f(s,y):
        if time.time()-t0w>WALL: raise _Wall(s)
        V=y.reshape(16,2); J=JC(V,Cp); return (-1j*(M0+Cp*s/(lam*max(J,1e-9)))@V).ravel()
    def ev(s,y): return JC(y.reshape(16,2),Cp)-EPS
    ev.terminal=True; ev.direction=-1
    try:
        sol=solve_ivp(f,(T0_,tend),u.ravel(),method="BDF",rtol=rtol,atol=rtol*1e-3,events=ev,t_eval=np.linspace(T0_,tend,400))
    except _Wall as e:
        return dict(hit=False,t0=float(e.args[0]),Jmin=float('nan'),tmin=float('nan'),Jend=float('nan'),nrm=float('nan'),n0=float(np.linalg.norm(u)),status=-2)
    Js=np.array([JC(sol.y[:,k].reshape(16,2),Cp) for k in range(sol.y.shape[1])])
    hit=bool(sol.t_events[0].size)
    return dict(hit=hit,t0=float(sol.t_events[0][0]) if hit else tend,Jmin=float(Js.min()),tmin=float(sol.t[Js.argmin()]),Jend=float(Js[-1]),
                nrm=float(np.linalg.norm(sol.y[:,-1])),n0=float(np.linalg.norm(u)),status=int(sol.status))
back=backW
def pl(s): p(s); print(s,flush=True)
def jc(a):
    u,c,tend,Cs=a
    if Cs==1: return back(u,c*T0_**4/JC(u,Cp),tend)
    return backC(u,c*T0_**4/JC(u,-Cp),tend)
def jfix(a): u,lam=a; return back(u,lam,32.0)
def backC(u,lam,tend):
    global Cp
    old=Cp; Cp=-old
    try: return back(u,lam,tend)
    finally: Cp=old
def free(u):
    fC,evC=make(Cp); sol=solve_ivp(fC,(T0_,32.0),u.ravel(),events=evC,rtol=1e-9,atol=1e-11,method="DOP853")
    return float(sol.t_events[0][0]) if sol.t_events[0].size else 32.0
def summ(R,U):
    hit=np.array([r['hit'] for r in R]); st=sum(r['status']<0 for r in R)
    held=np.mean([(not r['hit']) and r['status']>=0 for r in R])
    ok=[(r,u) for r,u in zip(R,U) if r['status']>=0]
    return held,hit.sum(),st,np.median([r['Jmin'] for r,u in ok]),min(r['Jmin'] for r,u in ok),np.median([r['tmin'] for r,u in ok]),np.mean([r['Jend']>JC(u,Cp) for r,u in ok])
if __name__=="__main__":
    out={}
    U=hitsC(538,Cp); pl(f"Saat 538: {len(U)} Treffer (Klasse B, e₈), t₀ = {T0_}")
    with Pool(4) as pool: tf=np.array(pool.map(free,U))
    pl(f"Kontrolle ohne Rückwirkung: J erreicht 0 in {np.mean(tf<32):.3f}, Median t₀ {np.median(tf):.3f}")
    U6=hitsC(536,Cp)
    with Pool(4) as pool: R6=pool.map(jc,[(x,1.0,32.0,1) for x in U6[:8]])
    pl(f"Kontrolle Punkt 84 (Saat 536, 8 Läufe, c = 1, bis 32): J erreicht 0 in {sum(r['hit'] for r in R6)}")
    res={}
    for c,tend in ((1.0,64.0),(0.5,32.0),(2.0,32.0)):
        with Pool(4) as pool: R=pool.map(jc,[(x,c,tend,1) for x in U],chunksize=1)
        s=summ(R,U); res[c]=s
        pl(f"c = {c:g} bis t = {tend:g}: gehalten {s[0]:.3f} (J → 0 in {s[1]}, Löser-Abbruch {s[2]}); min J Median {s[3]:.2e} (kleinstes {s[4]:.2e}) bei t Median {s[5]:.2f}; J(Ende) > J(½) in {s[6]:.3f}")
        out[str(c)]=[{k:r[k] for k in ('hit','t0','Jmin','tmin','Jend','status')} for r in R]
        if c==1.0: pl(f"   Normerhaltung max {np.nanmax([abs(r['nrm']-r['n0']) for r in R]):.1e}")
    K1=res[1.0][0]>=0.95; K2=res[0.5][0]>=0.90 and res[2.0][0]>=0.90
    pl(f"K1 (c = 1 bis 64 ≥ 0,95): {K1} | K2 (c = ½ und 2 bis 32 je ≥ 0,90): {K2}")
    pl("URTEIL: "+("trägt" if K1 and K2 else "trägt teilweise" if K1 or K2 else "widerlegt"))
    pl("Nebenbefunde:")
    lam=T0_**4/np.median([JC(x,Cp) for x in U])
    with Pool(4) as pool: RF=pool.map(jfix,[(x,lam) for x in U])
    s=summ(RF,U); pl(f"  gemeinsames λ = {lam:.4g} (t₀⁴/Median J(½)) bis 32: gehalten {s[0]:.3f}, J → 0 in {s[1]}")
    U9=hitsC(539,Cp)
    with Pool(4) as pool: R9=pool.map(jc,[(x,1.0,32.0,1) for x in U9])
    s=summ(R9,U9); pl(f"  Saat 539 ({len(U9)}), c = 1 bis 32: gehalten {s[0]:.3f}, J → 0 in {s[1]}")
    UT=hitsC(538,-Cp)
    if len(UT):
        with Pool(4) as pool: RT=pool.map(jc,[(x,1.0,32.0,-1) for x in UT])
        pl(f"  T-Lesart ({len(UT)} Treffer): J erreicht 0 in {sum(r['hit'] for r in RT)}")
    else: pl("  T-Lesart: keine Treffer (wie H534–H536)")
    chk=[back(U[i],T0_**4/JC(U[i],Cp),32.0,rtol=1e-9) for i in range(5)]
    Rr=[back(U[i],T0_**4/JC(U[i],Cp),32.0) for i in range(5)]
    pl(f"  Toleranz rtol 1e-9 (5 Läufe bis 32): max relative Abweichung J(32) {max(abs(a['Jend']-b['Jend'])/b['Jend'] for a,b in zip(chk,Rr) if a['status']>=0 and b['status']>=0):.1e}, J → 0: {sum(a['hit'] for a in chk)}")
    i0=0; pl(f"Gegenprobe-Daten: Treffer 0, J(½) = {JC(U[0],Cp):.10f}; u0 nicht null: "+"; ".join(f"[{i+1},{j+1}]={U[0][i,j]:.16g}" for i in range(16) for j in range(2) if abs(U[0][i,j])>0))
    tt=np.linspace(T0_,6,12); 
    json.dump(out,open(os.path.join(HERE,'k770_daten.json'),'w'))
    open(os.path.join(HERE,'k770_out.txt'),'w').write("\n".join(lines)+"\n")
