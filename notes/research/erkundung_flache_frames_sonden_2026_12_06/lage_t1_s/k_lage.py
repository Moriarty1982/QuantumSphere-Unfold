# Erkundung Punkt 92: Lage der Nullstellen t₁ (erste von J) und s (Abstand zur zweiten, nach Takt 1).
# Reines S-Modell: u(t₀+x) = (cos x + sin x·A) u(t₀) ⇒ J = ⟨C̄⟩ + cos2x ⟨D⟩ + ½ sin2x ⟨E⟩, D = (C+ACA)/2, E = CA − AC.
import os, numpy as np
_ME_L=os.path.abspath(__file__)
base=os.path.join(os.path.dirname(os.path.dirname(_ME_L)),'gegenprobe_phase','k_phase.py')
src=open(base).read().rsplit('if __name__=="__main__":',1)[0]
__file__=base; exec(src); __file__=_ME_L; _me=_ME_L; MYDIR=os.path.dirname(_ME_L); lines.clear()
Cb=(Cp-A0@Cp@A0)/2; D=(Cp+A0@Cp@A0)/2; E=Cp@A0-A0@Cp
def trip(u): return [np.real(np.trace(u.conj().T@M@u)) for M in (Cb,D,E/2)]
def zero_pure(u):
    a,b,c=trip(u); R=np.hypot(b,c)
    if R<=abs(a): return np.nan,(a,b,c)
    xs=np.linspace(1e-6,np.pi,200001); J=a+b*np.cos(2*xs)+c*np.sin(2*xs)
    i=np.where(np.sign(J[1:])!=np.sign(J[:-1]))[0]
    return (xs[i[0]] if i.size else np.nan),(a,b,c)
rows=[]
for sd in [534,535,536]:
    for u in hitsC(sd,Cp):
        A_,B_=AB(u)
        fC,evC=make(Cp); sol=solve_ivp(fC,(T0_,32.0),u.ravel(),events=evC,rtol=1e-10,atol=1e-12,method="DOP853")
        t1=float(sol.t_events[0][0]); u1=sol.y_events[0][0].reshape(16,2)
        k=max(ALL,key=lambda q:(JC(WK[q]@u1,Cp),-q)); v=WK[k]@u1; s=next_zero(v)
        x1,tr0=zero_pure(u); xs_,tr1=zero_pure(v)
        th=np.arccos(np.clip(abs(u[B_,1]),0,1)); ph=np.mod(np.angle(u[8,1]/u[B_,1]),2*np.pi)
        rows.append(dict(t1=t1,s=s,x1=T0_+x1,xs=xs_,tr0=tr0,tr1=tr1,th=th,ph=ph,kb=POS[k],B=B_,A=A_))
g=lambda k: np.array([r[k] for r in rows])
p(f"Treffer: {len(rows)}")
p(f"t₁ voll: Median {np.median(g('t1')):.4f}, Quartile {np.percentile(g('t1'),25):.4f} … {np.percentile(g('t1'),75):.4f}, min {g('t1').min():.3f}, max {g('t1').max():.3f}")
p(f"t₁ reines S ab T₀: Median {np.nanmedian(g('x1')):.4f}; ohne Nullstelle (|a| ≥ R): {np.isnan(g('x1')).sum()}")
p(f"s voll: Median {np.median(g('s')):.4f}, Quartile {np.percentile(g('s'),25):.4f} … {np.percentile(g('s'),75):.4f}")
p(f"s reines S ab Takt 1: Median {np.nanmedian(g('xs')):.4f}; |s − s_S| Median {np.nanmedian(abs(g('s')-g('xs'))):.4f}, max {np.nanmax(abs(g('s')-g('xs'))):.4f}; ohne Nullstelle {np.isnan(g('xs')).sum()}")
a0=np.array([r['tr0'] for r in rows]); a1=np.array([r['tr1'] for r in rows])
p(f"Start (reines S): a Median {np.median(a0[:,0]):+.5f}, b {np.median(a0[:,1]):+.5f}, c {np.median(a0[:,2]):+.5f}")
p(f"Nach Takt 1: a' Median {np.median(a1[:,0]):+.5f}, b' {np.median(a1[:,1]):+.5f}, c' {np.median(a1[:,2]):+.5f}; |a'|/R' Median {np.median(abs(a1[:,0])/np.hypot(a1[:,1],a1[:,2])):.4f}")
p(f"Takt-Ebene = B: {np.mean(g('kb')==g('B')):.3f}")
for lo,hi in [(0,0.08),(0.08,0.12),(0.12,0.2),(0.2,1.6)]:
    m=(np.sin(g('th'))>=lo)&(np.sin(g('th'))<hi)
    if m.sum(): p(f"  sinθ ∈ [{lo},{hi}): n={m.sum():3d}, t₁ Median {np.median(g('t1')[m]):.3f}, s Median {np.median(g('s')[m]):.3f}")
for lo,hi in [(1.1,1.2),(1.2,1.3),(1.3,1.4),(1.4,1.5)]:
    m=(g('ph')/np.pi>=lo)&(g('ph')/np.pi<hi)
    if m.sum(): p(f"  φ/π ∈ [{lo},{hi}): n={m.sum():3d}, t₁ Median {np.median(g('t1')[m]):.3f}, s Median {np.median(g('s')[m]):.3f}")
import json; json.dump([{k:(list(map(float,v)) if isinstance(v,tuple) else float(v)) for k,v in r.items()} for r in rows],open(os.path.join(MYDIR,'k_lage_daten.json'),'w'))
open(os.path.join(MYDIR,'k_lage_out.txt'),'w').write("\n".join(lines)+"\n")
