# Punkt 92, Teil 2: führende Ordnung in θ.
# θ = 0: J ≡ 0 (Zwei-Sonden-Ausschluss). Erste Ordnung: J ≈ 2 sinθ cosθ Re(e^{iφ} g(t)), g(t) = ⟨U(t)e_B, C U(t)e₈⟩.
# ⇒ t₁(φ) = erste Nullstelle von Re(e^{iφ} g(t)); s₀(t₁) = reine-S-Nullstelle nach W_B auf U(t₁)[e_A, e_B].
import os, numpy as np
_ME_L2=os.path.abspath(__file__)
base=os.path.join(os.path.dirname(os.path.dirname(_ME_L2)),'gegenprobe_phase','k_phase.py')
src=open(base).read().rsplit('if __name__=="__main__":',1)[0]
__file__=base; exec(src); __file__=_ME_L2; _me=_ME_L2; MYDIR=os.path.dirname(_ME_L2); lines.clear()
import json
rows=json.load(open(os.path.join(MYDIR,'k_lage_daten.json')))
I16=np.eye(16)
SS=np.rint(A0*np.sqrt(15)).astype(int)
q=(A0@Cp@A0)[1,8]
p(f"(ACA)[B,8] für alle unteren B: {sorted(set(np.round([(A0@Cp@A0)[b,8]*60 for b in range(16) if tauv[b]<0],10)))} /60")
# reines S, führende Ordnung: f(x) = −sin x (q sin x + cos x/(4√15)) ⇒ Nullstelle tan x = −1/(4√15 q)
x1=np.mod(np.arctan2(-1/(4*np.sqrt(15)),q),np.pi)
p(f"reines S, führende Ordnung: x₁ = {x1:.6f} ⇒ t₁ = T₀ + x₁ = {T0_+x1:.6f} (voll Median 2,4174, reines S je Treffer Median 2,3235)")
# g(t) mit C
fC,_=make(Cp)
ts=np.linspace(T0_,3.2,6001)
def evolve(v):
    blk=np.stack([v,np.zeros(16)],1).astype(complex)
    sol=solve_ivp(fC,(T0_,3.2),blk.ravel(),t_eval=ts,rtol=1e-11,atol=1e-13,method="DOP853")
    return sol.y.reshape(16,2,-1)[:,0,:]
pred={}
for B_ in sorted(set(int(r['B']) for r in rows)):
    UB=evolve(I16[:,B_]); U8=evolve(I16[:,8])
    pred[B_]=np.einsum('it,i,it->t',UB.conj(),np.diag(Cp),U8)
p(f"g(t) gleich für alle B: {all(np.allclose(pred[b],pred[list(pred)[0]],atol=1e-9) for b in pred)}")
g=pred[list(pred)[0]]
def t1_lead(ph):
    J=np.real(np.exp(1j*ph)*g); i=np.where((J[1:]<=0)&(J[:-1]>0))[0]
    return ts[i[0]] if i.size else np.nan
tl=np.array([t1_lead(r['ph']) for r in rows]); tf=np.array([r['t1'] for r in rows]); th=np.array([r['th'] for r in rows])
d=tf-tl
p(f"t₁ führende Ordnung (mit C) gegen voll: |Δ| Median {np.nanmedian(abs(d)):.4f}, max {np.nanmax(abs(d)):.4f}; Korrelation Δ mit sin θ: {np.corrcoef(d,np.sin(th))[0,1]:+.3f}")
for lo,hi in [(0,0.05),(0.05,0.1),(0.1,0.2),(0.2,1.6)]:
    m=(np.sin(th)>=lo)&(np.sin(th)<hi)
    if m.sum(): p(f"  sinθ ∈ [{lo},{hi}): n={m.sum():3d}, Δt₁ Median {np.median(d[m]):+.4f}")
# Bereich von t₁ über φ im Auswahlfenster
phs=np.linspace(0.92*np.pi,1.5*np.pi,59); tt=[t1_lead(x) for x in phs]
p(f"t₁ führend über φ ∈ (0,92π, 1,5π): {np.nanmin(tt):.3f} … {np.nanmax(tt):.3f}; bei φ = π: {t1_lead(np.pi):.4f}; bei 1,25π: {t1_lead(1.25*np.pi):.4f}; bei 1,5π: {t1_lead(1.5*np.pi):.4f}")
# s₀: reine S nach Takt auf U(t₁)[e_A, e_B] (θ = 0)
Cb=(Cp-A0@Cp@A0)/2; D=(Cp+A0@Cp@A0)/2; E=Cp@A0-A0@Cp
def s_pure(v):
    a,b,c=[np.real(np.trace(v.conj().T@M@v)) for M in (Cb,D,E/2)]; r=np.hypot(b,c)
    if a>r: return np.nan
    return ((np.arccos(-a/r)+np.arctan2(c,b))/2)%np.pi
def s0(A_,B_,t1):
    k=[q_ for q_ in ALL if POS[q_]==B_][0]
    blk=np.stack([I16[:,A_],I16[:,B_]],1).astype(complex)
    sol=solve_ivp(fC,(T0_,t1),blk.ravel(),rtol=1e-11,atol=1e-13,method="DOP853")
    return s_pure(WK[k]@sol.y[:,-1].reshape(16,2))
sp=[]; sf=[]
for r in rows:
    if int(r['kb'])!=int(r['B']): continue
    A_=None
    sp.append(s0(int(r['A']),int(r['B']),r['t1'])); sf.append(r['s'])
sp=np.array(sp); sf=np.array(sf)
p(f"s₀(t₁) bei θ = 0 (A = e2 als Vertreter) gegen s: |Δ| Median {np.nanmedian(abs(sf-sp)):.4f}, max {np.nanmax(abs(sf-sp)):.4f}, Korrelation {np.corrcoef(sf,sp)[0,1]:+.3f}")
p("s₀ über t₁ (A = e2, B = e1): "+", ".join(f"{t:.2f}→{s0(2,1,t):.3f}" for t in [2.3,2.35,2.4,2.45,2.5,2.55]))
open(os.path.join(MYDIR,'k_lage_c_out.txt'),'w').write("\n".join(lines)+"\n")
# Bahnen getrennt: s₀(t₁) mit C bei θ = 0 für A in drei Bahnen (B = e₁)
SSm=np.rint(A0*np.sqrt(15)).astype(int)
reps={'S=−1':2,'CD':9,'S=+1':4}
for o,A_ in reps.items():
    p(f"s₀ mit C, θ = 0, {o} (A = e{A_}, B = e1): "+", ".join(f"{t:.2f}→{s0(A_,1,t):.3f}" for t in [2.3,2.35,2.4,2.42,2.45,2.5,2.55]))
orb=lambda A_,B_: 'S=−1' if SSm[A_,B_]<0 else ('CD' if (A_^B_)==8 else 'S=+1')
for o in reps:
    sel=[(r['s'],s0(int(r['A']),int(r['B']),r['t1'])) for r in rows if int(r['kb'])==int(r['B']) and orb(int(r['A']),int(r['B']))==o]
    a=np.array(sel); dd=abs(a[:,0]-a[:,1])
    p(f"  {o}: n={len(a)}, |s − s₀(t₁)| Median {np.nanmedian(dd):.4f}, 90 % {np.nanpercentile(dd,90):.4f}, max {np.nanmax(dd):.4f}")
open(os.path.join(MYDIR,'k_lage_c_out.txt'),'w').write("\n".join(lines)+"\n")
