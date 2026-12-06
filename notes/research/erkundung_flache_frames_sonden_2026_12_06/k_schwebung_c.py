# Nachtrag zu Punkt 50: Abstand der Nullstellen in Einheiten der schnellen Periode π und Verlauf des langsamen Teils.
import os
import numpy as np
_me=os.path.abspath(__file__); _C=_me
src=open(os.path.join(os.path.dirname(_me),'k_schwebung.py')).read().split('p(f"Punkt 50.')[0]
exec(src); OUT=os.path.dirname(_C); lines.clear()
ts=np.linspace(T0_,TEND,6000); tf=ts[ts>=T1]
p("Nachtrag Punkt 50 (k_schwebung_c.py): Lage der Nullstellen relativ zur schnellen Schwingung und Anteil des langsamen Teils")
p("  λ    Median t₀  Häufung (t₀ mod π)  Anzahl übersprungener Minima (Median)  langsamer Teil L(t₀)/L(t1)  schnelle Amplitude/L(t1)")
for lam in (1.0,1.5,1.6,2.0,2.4,2.6):
    Sv=var(lam); M=1j*Sv/np.sqrt(15); w,V=np.linalg.eigh(M); Vi=V.conj().T
    h=[d for d in draws if crit(*jets(M,Cp,uB(*d,e8)))[0]]
    t0s=[];skip=[];lr=[];ar=[]
    for d in h:
        sol=full(M,uB(*d,e8),ts=ts); U1=sol.y[:,np.searchsorted(ts,T1)].reshape(16,2)
        a=Vi@U1; G=np.einsum('ak,ab,bk->ab',a.conj(),Vi@Cp@V,a); dW=w[:,None]-w[None,:]; slow=np.abs(dW)<0.5
        E=np.exp(1j*np.outer(tf-T1,dW.ravel())).reshape(len(tf),16,16)
        Ls=np.real(np.einsum('tab,ab->t',E*slow,G)); Jf=np.real(np.einsum('tab,ab->t',E*(~slow),G)); J=Ls+Jf
        z=np.where(J<=0)[0]; t0=tf[z[0]] if len(z) else TEND
        mins=[i for i in range(1,len(tf)-1) if J[i]<J[i-1] and J[i]<=J[i+1] and tf[i]<t0]
        t0s.append(t0); skip.append(len(mins)); i0=min(np.searchsorted(tf,t0),len(tf)-1)
        lr.append(Ls[i0]/Ls[0]); ar.append(np.abs(Jf[:600]).max()/Ls[0])
    t0s=np.array(t0s); m=np.mod(t0s,np.pi)
    hist=np.histogram(m,bins=6,range=(0,np.pi))[0]
    p(f"  {lam:4.2f}  {np.median(t0s):6.2f}    {hist.tolist()}     {np.median(skip):4.0f}                                 {np.median(lr):+.3f}                      {np.median(ar):.3f}")
open(os.path.join(OUT,'k_schwebung_c_out.txt'),'w').write("\n".join(lines)+"\n")
