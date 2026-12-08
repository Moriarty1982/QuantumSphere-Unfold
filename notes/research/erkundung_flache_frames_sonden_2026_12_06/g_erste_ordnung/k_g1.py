# Erkundung Punkt 93: g(t) = ⟨U e_B, C U e₈⟩ in erster Ordnung in C (Wechselwirkungsbild).
# u = R(x) w, x = t − ½, R(x) = cos x + sin x·A;  w′ = −i m(x) w / t³,  m(x) = R(−x) C R(x) = C̄ + D cos2x + ½E sin2x.
# Dyson: w ≈ 1 − iF − G₂,  F(t) = ∫ m/t′³ dt′ = C̄ I₀ + D I_c + ½E I_s,  G₂(t) = ∫ m(t′)F(t′)/t′³ dt′.
# g = [ (1+iF)ᵀ m(x) (1−iF) ]_{B8} ⇒ erste Ordnung: g₁ = m_B8(x) + i[F, m(x)]_B8  (F, m reell).
import os, numpy as np, json
from scipy.integrate import quad, solve_ivp
_ME_G=os.path.abspath(__file__)
base=os.path.join(os.path.dirname(os.path.dirname(_ME_G)),'gegenprobe_phase','k_phase.py')
src=open(base).read().rsplit('if __name__=="__main__":',1)[0]
__file__=base; exec(src); __file__=_ME_G; _me=_ME_G; MYDIR=os.path.dirname(_ME_G); lines.clear()
I16=np.eye(16); Cb=(Cp-A0@Cp@A0)/2; D=(Cp+A0@Cp@A0)/2; E=Cp@A0-A0@Cp
m=lambda x: Cb+D*np.cos(2*x)+0.5*E*np.sin(2*x)
R=lambda x: np.cos(x)*I16+np.sin(x)*A0
I0=lambda t: 2-1/(2*t*t)
Ic=lambda t: quad(lambda s: np.cos(2*(s-T0_))/s**3,T0_,t,epsabs=1e-13,epsrel=1e-12)[0]
Is=lambda t: quad(lambda s: np.sin(2*(s-T0_))/s**3,T0_,t,epsabs=1e-13,epsrel=1e-12)[0]
F=lambda t: Cb*I0(t)+D*Ic(t)+0.5*E*Is(t)
B_=1
def g1(t):
    x=t-T0_; M=m(x); Ft=F(t); return M[B_,8]+1j*(Ft@M-M@Ft)[B_,8]
# numerisches g(t)
fC,_=make(Cp); ts=np.linspace(T0_,3.0,1001)
def evolve(v):
    blk=np.stack([v,np.zeros(16)],1).astype(complex)
    return solve_ivp(fC,(T0_,3.0),blk.ravel(),t_eval=ts,rtol=1e-11,atol=1e-13,method="DOP853").y.reshape(16,2,-1)[:,0,:]
UB=evolve(I16[:,B_]); U8=evolve(I16[:,8]); gn=np.einsum('it,i,it->t',UB.conj(),np.diag(Cp),U8)
gl=np.array([g1(t) for t in ts])
p(f"g numerisch gegen g₁ (erste Ordnung) auf [½, 3]: max |Re Δ| {np.max(abs(gn.real-gl.real)):.2e}, max |Im Δ| {np.max(abs(gn.imag-gl.imag)):.2e}; max |g| {np.max(abs(gn)):.3f}, max |Im g| {np.max(abs(gn.imag)):.3f}")
p(f"Re g = m_B8(x) exakt: max |Re g − m_B8| {np.max(abs(gn.real-np.array([m(t-T0_)[B_,8] for t in ts]))):.2e}")
# t₁(φ): cosφ·Re g − sinφ·Im g = 0
def t1_of(gs,ph):
    J=np.real(np.exp(1j*ph)*gs); i=np.where((J[1:]<=0)&(J[:-1]>0))[0]
    if not i.size: return np.nan
    j=i[0]; return ts[j]+(ts[j+1]-ts[j])*J[j]/(J[j]-J[j+1])
rows=json.load(open(os.path.join(os.path.dirname(MYDIR),'lage_t1_s','k_lage_daten.json')))
tf=np.array([r['t1'] for r in rows]); ph=np.array([r['ph'] for r in rows])
tn=np.array([t1_of(gn,x) for x in ph]); t1l=np.array([t1_of(gl,x) for x in ph])
p(f"t₁ aus g₁ gegen g numerisch: |Δ| Median {np.nanmedian(abs(t1l-tn)):.4f}, max {np.nanmax(abs(t1l-tn)):.4f}; gegen vollen Lauf: Median {np.nanmedian(abs(t1l-tf)):.4f}, max {np.nanmax(abs(t1l-tf)):.4f}")
for x in [0.92,1.0,1.11,1.25,1.4,1.49,1.5]:
    p(f"  φ = {x:.2f}π: t₁ aus g₁ {t1_of(gl,x*np.pi):.4f}, aus g numerisch {t1_of(gn,x*np.pi):.4f}")
# s: Zustand bei t₁ aus Dyson-Reihe, Takt, reines S
def s_pure(v):
    a,b,c=[np.real(np.trace(v.conj().T@Mx@v)) for Mx in (Cb,D,E/2)]; r=np.hypot(b,c)
    if a>r or r==0: return np.nan
    return ((np.arccos(-a/r)+np.arctan2(c,b))/2)%np.pi
def G2(t): # ∫ m(t′)F(t′)/t′³ dt′ (numerisch, Matrixquadratur)
    ss=np.linspace(T0_,t,801); vals=np.array([m(s-T0_)@F(s)/s**3 for s in ss]); return np.trapezoid(vals,ss,axis=0)
SSm=np.rint(A0*np.sqrt(15)).astype(int)
orb=lambda A_,B_: 'S=−1' if SSm[A_,B_]<0 else ('CD' if (A_^B_)==8 else 'S=+1')
cache={}
def s_order(A_,B_,t1,order):
    key=(round(t1,3),order)
    if key not in cache:
        Ft=F(t1); W=I16-1j*Ft
        if order==2: W=W-G2(t1)
        cache[key]=W
    k=[q for q in ALL if POS[q]==B_][0]
    v=WK[k]@R(t1-T0_)@cache[key]@np.stack([I16[:,A_],I16[:,B_]],1)
    return s_pure(v)
for o in ['S=−1','CD','S=+1']:
    sel=[r for r in rows if int(r['kb'])==int(r['B']) and orb(int(r['A']),int(r['B']))==o]
    for order in (1,2):
        d=np.array([r['s']-s_order(int(r['A']),int(r['B']),r['t1'],order) for r in sel])
        p(f"s {o} (n={len(sel)}), Dyson Ordnung {order}: |s − s_pred| Median {np.nanmedian(abs(d)):.4f}, 90 % {np.nanpercentile(abs(d),90):.4f}, ohne Nullstelle {np.isnan(d).sum()}")
open(os.path.join(MYDIR,'k_g1_out.txt'),'w').write("\n".join(lines)+"\n")
# Zweite Ordnung für g: g₂ = [(1 + iF − G₂ᵀ) m (1 − iF − G₂)]_B8 bis Ordnung 2 (F symmetrisch)
def g2(t):
    x=t-T0_; M=m(x); Ft=F(t); G=G2(t)
    return M[B_,8]+1j*(Ft@M-M@Ft)[B_,8]+(Ft@M@Ft-G.T@M-M@G)[B_,8]
ts2=ts[::5]; gl2=np.array([g2(t) for t in ts2]); gn2=gn[::5]
p(f"g bis zweite Ordnung: max |Re Δ| {np.max(abs(gn2.real-gl2.real)):.2e}, max |Im Δ| {np.max(abs(gn2.imag-gl2.imag)):.2e}")
def t1_of2(gs,ph,tt):
    J=np.real(np.exp(1j*ph)*gs); i=np.where((J[1:]<=0)&(J[:-1]>0))[0]
    if not i.size: return np.nan
    j=i[0]; return tt[j]+(tt[j+1]-tt[j])*J[j]/(J[j]-J[j+1])
t2l=np.array([t1_of2(gl2,x,ts2) for x in ph])
p(f"t₁ aus g bis 2. Ordnung: gegen g numerisch |Δ| Median {np.nanmedian(abs(t2l-tn)):.4f}, max {np.nanmax(abs(t2l-tn)):.4f}; gegen vollen Lauf Median {np.nanmedian(abs(t2l-tf)):.4f}, max {np.nanmax(abs(t2l-tf)):.4f}")
for x in [0.92,1.0,1.25,1.5]:
    p(f"  φ = {x:.2f}π: t₁ 2. Ordnung {t1_of2(gl2,x*np.pi,ts2):.4f}")
open(os.path.join(MYDIR,'k_g1_out.txt'),'w').write("\n".join(lines)+"\n")
p("Kontrolle für Wolfram: Im g₁ bei t = 1, 2, 2,42: "+", ".join(f"{g1(t).imag:.8f}" for t in (1.0,2.0,2.42))+f"; Im g numerisch bei 2,42: {np.interp(2.42,ts,gn.imag):.8f}")
open(os.path.join(MYDIR,'k_g1_out.txt'),'w').write("\n".join(lines)+"\n")
