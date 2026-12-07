# Erkundung (ohne Vorab-Notiz, nach H534): Warum J nach endlich vielen Takten positiv bleibt.
# Unter S allein (ohne C/t³): u(t) = cos t·u + sin t·A u (A = S/√15, A² = −1) ⇒ J(t) = a + b cos 2t + c sin 2t,
# a = (J(u)+J(Au))/2, b = (J(u)−J(Au))/2, c = Re tr(u† C A u)·2/2 ... (unten exakt), Rand m = a − √(b²+c²).
import os, sys, numpy as np
from multiprocessing import Pool
_me=os.path.abspath(__file__); HERE=os.path.dirname(_me)
base=os.path.join(os.path.dirname(HERE),'wahl_bei_null_h534','k766_wahl_bei_null_h534.py')
src=open(base).read().rsplit('if __name__=="__main__":',1)[0]
__file__=base; exec(src); __file__=_me
lines.clear()
A0=S/np.sqrt(15)
def abc(u,Cm=Cp):
    Au=A0@u; J0=JC(u,Cm); J1=JC(Au,Cm); c=np.trace(u.conj().T@Cm@Au).real*2/2
    # J(t) = cos²·J0 + sin²·J1 + 2 sin cos Re<u,C A u> = a + b cos2t + c' sin2t mit c' = Re<u,CAu>
    c=np.trace(u.conj().T@Cm@Au).real
    a=(J0+J1)/2; b=(J0-J1)/2; return a,b,c
def margin(u): a,b,c=abc(u); return a-np.hypot(b,c), a, np.hypot(b,c)
def trace_run(u,tend=32.0):
    """R* wie H534; protokolliert a, r an t=½, vor/nach jedem Takt und bei tend."""
    fC,evC=make(Cp); t=T0_; out=[('start',t)+margin(u)]
    n=0
    while True:
        sol=solve_ivp(fC,(t,tend),u.ravel(),events=evC,rtol=1e-9,atol=1e-11,method="DOP853")
        if not sol.t_events[0].size:
            u=sol.y[:,-1].reshape(16,2); out.append(('ende',tend)+margin(u)); return out
        t=float(sol.t_events[0][0]); u=sol.y_events[0][0].reshape(16,2)
        out.append(('vor',t)+margin(u))
        kk=max(ALL,key=lambda q:(JC(WK[q]@u,Cp),-q)); u=WK[kk]@u; n+=1
        out.append(('nach',t)+margin(u))
        if n>200: return out
def job(u): return trace_run(u)
if __name__=="__main__":
    # Kontrolle Formel: J(t) unter S allein gegen expm
    from scipy.linalg import expm
    rng=np.random.default_rng(1); u=rng.normal(size=(16,2))+1j*rng.normal(size=(16,2))
    a,b,c=abc(u); err=max(abs(JC(expm(A0*t)@u,Cp)-(a+b*np.cos(2*t)+c*np.sin(2*t))) for t in np.linspace(0,7,50))
    p(f"Kontrolle J(t) = a + b cos 2t + c sin 2t unter S allein (A² = −1): max Abweichung {err:.1e}")
    # Erhaltungsgrößen? a ist unter S allein konstant; mit C/t³ nicht.
    U=hitsC(534,Cp)
    with Pool(4) as pool: R=pool.map(job,U)
    st=np.array([r[0][2] for r in R]); en=np.array([r[-1][2] for r in R])
    p(f"Saat 534, {len(U)} Treffer (R* wie H534, bis 32).")
    p(f"Rand m = a − r am Start (t = ½): Median {np.median(st):.4f}, Anteil m > 0: {(st>0).mean():.3f}")
    p(f"Rand m bei t = 32: Median {np.median(en):.4f}, min {en.min():.4f}, Anteil m > 0: {(en>0).mean():.3f}")
    # nach letztem Takt
    last=np.array([[x for x in r if x[0]=='nach'][-1][2] if any(x[0]=='nach' for x in r) else np.nan for r in R])
    p(f"Rand m direkt nach dem letzten Takt: Median {np.nanmedian(last):.4f}, Anteil m > 0: {(last>0).mean():.3f}")
    # Verlauf: m nach jedem Takt (Takt-Nummer)
    mx=max(sum(1 for x in r if x[0]=='nach') for r in R)
    for j in range(1,min(mx,10)+1):
        v=[[x for x in r if x[0]=='nach'][j-1] for r in R if sum(1 for x in r if x[0]=='nach')>=j]
        m=np.array([x[2] for x in v]); a=np.array([x[3] for x in v]); rr=np.array([x[4] for x in v]); tt=np.array([x[1] for x in v])
        p(f"  nach Takt {j:2d} ({len(v):3d} Läufe): t Median {np.median(tt):.2f} | a {np.median(a):.4f} | r {np.median(rr):.4f} | m > 0: {(m>0).mean():.3f} | letzter Takt: {sum(1 for r in R if sum(1 for x in r if x[0]=='nach')==j)}")
    # Ist m > 0 nach dem letzten Takt hinreichend? Läufe mit m>0 nach Takt j, die danach trotzdem noch einen Takt brauchen
    bad=0; tot=0
    for r in R:
        na=[x for x in r if x[0]=='nach']
        for i,x in enumerate(na):
            if x[2]>0: tot+=1; bad+= i<len(na)-1
    p(f"Takte mit m > 0 danach: {tot}; davon folgt trotzdem noch ein Takt: {bad}")
    # Vorzeichen-Wechsel bei Takt: vor (m) -> nach (m)
    d=np.array([(x[2],y[2]) for r in R for x,y in zip(r,r[1:]) if x[0]=='vor' and y[0]=='nach'])
    p(f"Am Takt: m vor Median {np.median(d[:,0]):.4f}, nach {np.median(d[:,1]):.4f}; m steigt am Takt in {(d[:,1]>d[:,0]).mean():.3f}")
    # Zwischen den Takten (C/t³-Drift): m nach Takt j -> m vor Takt j+1
    e=np.array([(x[2],y[2],x[1]) for r in R for x,y in zip(r,r[1:]) if x[0]=='nach' and y[0] in('vor','ende')])
    p(f"Zwischen Takten: m sinkt in {(e[:,1]<e[:,0]).mean():.3f}; Drift nach dem letzten Takt (bis 32): Median {np.median([y[2]-x[2] for r in R for x,y in zip(r,r[1:]) if x[0]=='nach' and y[0]=='ende']):.5f}")
    open(os.path.join(os.path.dirname(_me),'k_j_haelt_out.txt'),'w').write("\n".join(lines)+"\n")
