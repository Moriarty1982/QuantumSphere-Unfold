# Erkundung Punkt 50 (ohne Vorab-Notiz): Folgen die Nullstellen von J (Punkt 49) aus der Schwebung der verschobenen Frequenzen ω± gegen 1?
# Vorgehen: voller Lauf bis t1, danach freie Entwicklung unter M (C/t³ weggelassen) exakt per Eigenzerlegung;
# J_frei(t) = Σ c_ab exp(-i(ω_a-ω_b)(t-t1)); Aufteilung in langsam (|Δω| < 0,5) und schnell (|Δω| ≈ 2).
import os
import numpy as np
from scipy.integrate import solve_ivp
_me=os.path.abspath(__file__); _SELF=_me
k746=os.path.join(os.path.dirname(_me),'kern_kopplung_h515','k746_kern_kopplung_h515.py')
src=open(k746).read().split('p(""); p("K1/K2')[0]
__file__=k746; exec(src); __file__=_SELF; _me=_SELF; OUT=os.path.dirname(_SELF)
lines.clear()
def p(*a): s=" ".join(str(x) for x in a); print(s); lines.append(s)
TEND=60.0; T1=3.0
def full(M,u,tend=TEND,ts=None):
    n=u.shape[0]
    def f(t,y): return (-1j*(M+Cp/t**3)@y.reshape(n,2)).ravel()
    sol=solve_ivp(f,(T0_,tend),u.ravel().astype(complex),t_eval=ts,rtol=1e-9,atol=1e-11,method="DOP853")
    return sol
def Jof(U): return np.trace(U.conj().T@Cp@U).real
def first_zero(ts,J):
    k=np.where(J<=0)[0]; return ts[k[0]] if len(k) else np.inf
p(f"Punkt 50. Fenster bis {TEND}, Übergang zur freien Entwicklung bei t1 = {T1} (C/t³ dort {1/(4*T1**3):.4f})")
p("  λ     n   Median t₀ voll | frei ab t1 | Hülle | Übereinstimmung |t₀voll−t₀frei|<0,1 / Hülle±1   Schwebungsperioden 2π/(ω₊−1), 2π/(1−ω₋), 2π/(ω₊−ω₋)")
ts=np.linspace(T0_,TEND,6000); tf=ts[ts>=T1]
for lam in (1.0,1.3,1.5,1.6,1.7,2.0,2.4,2.6):
    Sv=var(lam); M=1j*Sv/np.sqrt(15)
    w,V=np.linalg.eigh(M)       # M hermitesch: Eigenwerte = ±ω
    Vi=V.conj().T
    h=[d for d in draws if crit(*jets(M,Cp,uB(*d,e8)))[0]]
    tv=[];tfr=[];th=[]
    for d in h:
        u=uB(*d,e8); sol=full(M,u,ts=ts)
        Jv=np.array([Jof(sol.y[:,i].reshape(16,2)) for i in range(len(ts))])
        t0v=first_zero(ts,Jv)
        if t0v<T1: tv.append(t0v); tfr.append(t0v); th.append(t0v); continue
        U1=sol.y[:,np.searchsorted(ts,T1)].reshape(16,2)
        a=Vi@U1                      # Amplituden in der Eigenbasis
        Cv=Vi@Cp@V                   # C in der Eigenbasis
        G=np.einsum('ak,ab,bk->ab',a.conj(),Cv,a)   # c_ab
        dW=w[:,None]-w[None,:]
        slow=np.abs(dW)<0.5
        E=np.exp(1j*np.outer(tf-T1,dW.ravel())).reshape(len(tf),16,16)
        Js=np.real(np.einsum('tab,ab->t',E*slow,G)); Jf=np.real(np.einsum('tab,ab->t',E*(~slow),G))
        Af=np.abs(G[~slow]).sum()    # obere Schranke der schnellen Amplitude
        tv.append(t0v); tfr.append(first_zero(tf,Js+Jf)); th.append(first_zero(tf,Js-Af) )
    tv,tfr,th=map(np.array,(tv,tfr,th))
    tfr=np.where(np.isinf(tfr),TEND,tfr); th=np.where(np.isinf(th),TEND,th); tv=np.where(np.isinf(tv),TEND,tv)
    wp=max(abs(w)); wm=min(abs(w))
    per=(2*np.pi/(wp-1) if wp>1+1e-9 else np.inf, 2*np.pi/(1-wm) if wm<1-1e-9 else np.inf, 2*np.pi/(wp-wm) if wp-wm>1e-9 else np.inf)
    p(f"  {lam:4.2f} {len(h):4d}   {np.median(tv):6.2f}       | {np.median(tfr):6.2f}     | {np.median(th):6.2f} | {np.mean(abs(tv-tfr)<0.1):.2f} / {np.mean(th<=tv+1e-9):.2f}"
      f"        {per[0]:7.1f} {per[1]:7.1f} {per[2]:7.1f}")
p("")
p("Spalten: t₀ frei = erste Nullstelle der freien Entwicklung ab t1; Hülle = erste Zeit, in der der langsame Teil unter die Schranke Σ|c_ab| des schnellen Teils fällt (notwendige Bedingung für J ≤ 0).")
open(os.path.join(OUT,'k_schwebung_out.txt'),'w').write("\n".join(lines)+"\n")
