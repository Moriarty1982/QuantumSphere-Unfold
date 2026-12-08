# Erkundung Punkt 82 (ohne Vorab-Notiz, nach v5-r45): Warum „größtes m“? Vergleich der Wahl nach m (Minimum von J unter S),
# a (Zeitmittel von J, unter S erhalten), r (Amplitude, kleinste), J (H534) unter den helfenden W_k; Läufe mit R_a′ und R_r′.
import os, numpy as np
from multiprocessing import Pool
from collections import Counter
_me=os.path.abspath(__file__); HERE=os.path.dirname(_me); _P82=HERE
base=os.path.join(os.path.dirname(HERE),'rm_strich_blind_h536','k768_rm_strich_blind_h536.py')
src=open(base).read().rsplit('if __name__=="__main__":',1)[0]
__file__=base; exec(src); _me=os.path.join(_P82,'k_warum_m.py'); __file__=_me; HERE=_P82
lines.clear()
def amr(u,Cm=Cp):
    Au=A0@u; J0=JC(u,Cm); J1=JC(Au,Cm); c=np.trace(u.conj().T@Cm@Au).real
    a=(J0+J1)/2; r=np.hypot((J0-J1)/2,c); return a,r,a-r
def helping(u,Cm): return [q for q in ALL if JC(WK[q]@u,Cm)>1e-12]
_pick_536=pick
def pick(u,rule,Cm):
    if rule in ("a'","r'"):
        good=helping(u,Cm) or ALL
        if rule=="a'": return max(good,key=lambda q:(amr(WK[q]@u,Cm)[0],-q))
        return min(good,key=lambda q:(amr(WK[q]@u,Cm)[1],q))
    return _pick_536(u,rule,Cm)
def compare(u,tend=32.0):
    """R_m′-Lauf; an jedem Takt: welche k wählen m, a, r, J unter den helfenden."""
    fC,evC=make(Cp); t=T0_; rec=[]
    while True:
        sol=solve_ivp(fC,(t,tend),u.ravel(),events=evC,rtol=1e-9,atol=1e-11,method="DOP853")
        if not sol.t_events[0].size: return rec
        t=float(sol.t_events[0][0]); u=sol.y_events[0][0].reshape(16,2)
        g=helping(u,Cp)
        if not g: return rec
        V={q:amr(WK[q]@u,Cp)+(JC(WK[q]@u,Cp),) for q in g}
        km=max(g,key=lambda q:(V[q][2],V[q][3],-q)); ka=max(g,key=lambda q:(V[q][0],-q))
        kr=min(g,key=lambda q:(V[q][1],q)); kj=max(g,key=lambda q:(V[q][3],-q))
        a0,r0,m0=amr(u,Cp)
        rec.append(dict(km=km,ka=ka,kr=kr,kj=kj,ng=len(g),a0=a0,r0=r0,dm=V[km][2]-m0,da=V[km][0]-a0,dr=V[km][1]-r0))
        u=WK[km]@u
        if len(rec)>=MAXK: return rec
def job2(a): u,rule,i=a; return run(u,rule,32.0,Cp)
if __name__=="__main__":
    # exakt geprüft: m = min_t J(t) unter S allein
    from scipy.linalg import expm
    rng=np.random.default_rng(2); err=0
    for _ in range(20):
        u=rng.normal(size=(16,2))+1j*rng.normal(size=(16,2)); a,r,m=amr(u)
        err=max(err,abs(min(JC(expm(A0*t)@u,Cp) for t in np.linspace(0,np.pi,4001))-m))
    p(f"Kontrolle m = min_t J(t) unter S allein (20 Zufallszustände, Gitter π/4000): max Abweichung {err:.1e}")
    U=hitsC(536,Cp); p(f"Saat 536: {len(U)} Treffer")
    with Pool(4) as pool: REC=pool.map(compare,U)
    T=[x for r in REC for x in r]; n=len(T)
    p(f"Takte unter R_m′: {n}; helfende k je Takt Median {np.median([x['ng'] for x in T]):.0f}")
    for key,name in (("ka","größtes a (Zeitmittel)"),("kr","kleinste Amplitude r"),("kj","größtes J (H534)")):
        p(f"  Wahl nach m = Wahl nach {name}: {np.mean([x['km']==x[key] for x in T]):.3f}")
    p(f"  am Takt (R_m′-Wahl): Δa Median {np.median([x['da'] for x in T]):+.4f}, Anteil Δa > 0 {np.mean([x['da']>0 for x in T]):.3f}; Δr Median {np.median([x['dr'] for x in T]):+.4f}, Anteil Δr < 0 {np.mean([x['dr']<0 for x in T]):.3f}")
    p(f"  vor dem Takt (J = 0): a Median {np.median([x['a0'] for x in T]):.4f}, r Median {np.median([x['r0'] for x in T]):.4f}")
    first=[r[0] for r in REC if r]
    p(f"  erster Takt: m = a: {np.mean([x['km']==x['ka'] for x in first]):.3f}, m = r: {np.mean([x['km']==x['kr'] for x in first]):.3f}, m = J: {np.mean([x['km']==x['kj'] for x in first]):.3f}")
    with Pool(4) as pool:
        for rule,name in (("m'","R_m′"),("a'","R_a′ (größtes Zeitmittel)"),("r'","R_r′ (kleinste Amplitude)"),("Z","zufällig helfend")):
            R=pool.map(job2,[(x,rule,i) for i,x in enumerate(U)]); s=summ(R)
            p(f"Lauf {name}: bis 32 {s[0]:.3f}, Takte Median {s[1]:.0f}, ein Takt {s[2]:.3f}, max {s[3]}")
    open(os.path.join(HERE,'k_warum_m_out.txt'),'w').write("\n".join(lines)+"\n")
