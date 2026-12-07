# H535 (Vorab_H535.md): Regel R_m (an jeder Nullstelle von J das W_k mit größtem m = a − √(b²+c²)) gegen R* aus H534. Saat 535 (blind).
import os, json, numpy as np
from multiprocessing import Pool
from scipy.linalg import expm
_me=os.path.abspath(__file__); HERE=os.path.dirname(_me); _H535=HERE
base=os.path.join(os.path.dirname(HERE),'j_haelt','k_j_haelt.py')
src=open(base).read().rsplit('if __name__=="__main__":',1)[0]
__file__=base; exec(src); _me=os.path.join(_H535,'k767_kegel_gezielt_h535.py'); __file__=_me; HERE=_H535
lines.clear()
def mval(u,Cm=Cp):
    Au=A0@u; J0=JC(u,Cm); J1=JC(Au,Cm); c=np.trace(u.conj().T@Cm@Au).real
    return (J0+J1)/2-np.hypot((J0-J1)/2,c)
def pick(u,rule,Cm):
    if rule=="m": return max(ALL,key=lambda q:(mval(WK[q]@u,Cm),JC(WK[q]@u,Cm),-q))
    return max(ALL,key=lambda q:(JC(WK[q]@u,Cm),-q))
def run(u,rule,tend=32.0,Cm=None):
    Cm=Cp if Cm is None else Cm; fC,evC=make(Cm); t=T0_; ks=[]; m1=None
    while True:
        sol=solve_ivp(fC,(t,tend),u.ravel(),events=evC,rtol=1e-9,atol=1e-11,method="DOP853")
        if not sol.t_events[0].size: return dict(ok=True,n=len(ks),ks=ks,m1=m1,mend=mval(sol.y[:,-1].reshape(16,2),Cm),t0=tend)
        t=float(sol.t_events[0][0]); u=sol.y_events[0][0].reshape(16,2)
        k=pick(u,rule,Cm); u=WK[k]@u; ks.append(k)
        if m1 is None: m1=mval(u,Cm)
        if JC(u,Cm)<=1e-12 or len(ks)>=MAXK: return dict(ok=False,n=len(ks),ks=ks,m1=m1,mend=None,t0=t)
def first_zero(u,Cm=None):
    Cm=Cp if Cm is None else Cm; fC,evC=make(Cm)
    sol=solve_ivp(fC,(T0_,32.0),u.ravel(),events=evC,rtol=1e-9,atol=1e-11,method="DOP853")
    return (float(sol.t_events[0][0]),sol.y_events[0][0].reshape(16,2)) if sol.t_events[0].size else (None,None)
def exist(u,Cm=None):
    Cm=Cp if Cm is None else Cm; t,z=first_zero(u,Cm)
    if t is None: return None
    ms=[(mval(WK[q]@z,Cm),JC(WK[q]@z,Cm)) for q in ALL]
    return dict(any=any(m>0 and J>1e-12 for m,J in ms),best=max(m for m,J in ms),nk=sum(1 for m,J in ms if m>0 and J>1e-12))
def jm(a): u,rule,sgn=a; return run(u,rule,32.0,Cp*sgn)
def je(a): u,sgn=a; return exist(u,Cp*sgn)
def partial(u):
    t,z=first_zero(u)
    best=-9
    for k in ALL:
        X=np.zeros((16,16)); X[idx[k],idx[0]]=1; X[idx[0],idx[k]]=-1
        for al in np.linspace(0.05,1.0,20)*np.pi:
            v=expm(al*X)@z
            if JC(v,Cp)>1e-12: best=max(best,mval(v))
    return best
if __name__=="__main__":
    rng=np.random.default_rng(1); u=rng.normal(size=(16,2))+1j*rng.normal(size=(16,2))
    a,b,c=abc(u); err=max(abs(JC(expm(A0*t)@u,Cp)-(a+b*np.cos(2*t)+c*np.sin(2*t))) for t in np.linspace(0,7,50))
    p(f"Kontrolle J(t) = a + b cos 2t + c sin 2t unter S allein: max Abweichung {err:.1e}")
    U=hitsC(535,Cp); bt=np.array([t_zero(M0,Cp,x)[0] for x in U])
    p(f"Saat 535: {len(U)} Treffer; ohne Takt Median t₀ {np.median(bt):.3f}, Anteil bis 8 {(bt>=T1_-1e-9).mean():.3f}")
    with Pool(4) as pool:
        E=pool.map(je,[(x,1) for x in U]); E=[e for e in E if e is not None]
        K1v=np.mean([e['any'] for e in E])
        p(f"Existenz an der ersten Nullstelle ({len(E)} Läufe): mindestens ein W_k mit m > 0 und J > 0 in {K1v:.3f}; Anzahl solcher k Median {np.median([e['nk'] for e in E]):.0f}; bestes m Median {np.median([e['best'] for e in E]):.4f}")
        Rm=pool.map(jm,[(x,"m",1) for x in U]); Rs=pool.map(jm,[(x,"J",1) for x in U])
        Am=np.mean([r['ok'] for r in Rm]); nm=np.array([r['n'] for r in Rm if r['ok']])
        As=np.mean([r['ok'] for r in Rs]); ns=np.array([r['n'] for r in Rs if r['ok']])
        p(f"R_m: Anteil bis 32 {Am:.3f}, Takte Median {np.median(nm) if nm.size else float('nan'):.0f} (max {nm.max() if nm.size else 0}); R* (H534) auf denselben Treffern: {As:.3f}, Takte Median {np.median(ns):.0f} (max {ns.max()})")
        K1=K1v>=0.5; K2=Am>=0.9 and nm.size>0 and np.median(nm)<=2
        p(f"K1 (Existenz ≥ 0,50): {K1} | K2 (R_m ≥ 0,90 bis 32 und Median ≤ 2 Takte): {K2}")
        v='trägt' if K1 and K2 else ('trägt teilweise' if K1 or K2 else 'widerlegt')
        p(f"Urteil nach Vorab-Regel: {v}")
        p(""); p("Nebenbefunde (nicht im Urteil):")
        m1=np.array([r['m1'] for r in Rm if r['m1'] is not None]); p(f"  m > 0 direkt nach dem ersten Takt von R_m: {(m1>0).mean():.3f} ({len(m1)} Läufe)")
        from collections import Counter
        p(f"  Verteilung der Taktzahl R_m: {dict(sorted(Counter(nm.tolist()).items()))}; R*: {dict(sorted(Counter(ns.tolist()).items()))}")
        p(f"  gewählte k unter R_m: {dict(sorted(Counter(k for r in Rm for k in r['ks']).items()))}")
        me=np.array([r['mend'] for r in Rm if r['ok']]); p(f"  m bei t = 32 (R_m): Median {np.median(me):.4f}, Anteil > 0 {(me>0).mean():.3f}")
        U4=hitsC(534,Cp); R4=pool.map(jm,[(x,"m",1) for x in U4]); R4s=pool.map(jm,[(x,"J",1) for x in U4])
        n4=np.array([r['n'] for r in R4 if r['ok']])
        p(f"  Saat 534 ({len(U4)} Treffer): R_m {np.mean([r['ok'] for r in R4]):.3f} bis 32, Takte Median {np.median(n4):.0f}; R* {np.mean([r['ok'] for r in R4s]):.3f} (Kontrolle H534: 1,000)")
        PB=pool.map(partial,U[:60]); PB=np.array(PB); p(f"  Teildrehungen R_k(α), α ∈ (0, π], erste Nullstelle (60 Treffer): bestes m > 0 in {(PB>0).mean():.3f}, Median {np.median(PB):.4f}")
        UT=hitsC(535,-Cp)
        if UT:
            RT=pool.map(jm,[(x,"m",-1) for x in UT]); p(f"  T-Lesart ({len(UT)} Treffer): R_m {np.mean([r['ok'] for r in RT]):.3f} bis 32")
        else: p("  T-Lesart: keine Treffer mit J, H, ä > 0 bei t = ½ (wie H534), keine Aussage")
    u=U[0]; t,z=first_zero(u); k=pick(z,"m",Cp)
    p(f"Für die Gegenprobe: Treffer 0, erste Nullstelle t = {t:.6f}, R_m wählt W{k}, m danach {mval(WK[k]@z):.6f}, J danach {JC(WK[k]@z,Cp):.6f}")
    json.dump({'u0re':u.real.tolist(),'u0im':u.imag.tolist(),'t1':t,'k':k,'m':mval(WK[k]@z)},open(os.path.join(HERE,'k767_daten.json'),'w'))
    open(os.path.join(HERE,'k767_out.txt'),'w').write("\n".join(lines)+"\n")
