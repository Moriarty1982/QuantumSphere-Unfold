# Erkundung (nach Punkt 85), Nachtrag: woher das Vorzeichen von Re(P₀* Q₈) kommt.
# Kette: Startauswahl (H > 0) ⇒ Re(u_B* u₈) < 0 ⇒ ... ⇒ Re(P₀* Q₈) > 0 ⇒ X < 0 (C̄[0,8] = −7/60).
import os, json, numpy as np
_ME_XC=os.path.abspath(__file__)
src=open(os.path.join(os.path.dirname(_ME_XC),'k_x.py')).read().split("rows=[]")[0]
__file__=os.path.join(os.path.dirname(_ME_XC),'k_x.py'); exec(src); __file__=_ME_XC; _me=_ME_XC; MYDIR=os.path.dirname(_ME_XC); lines.clear()
Sm=np.rint(A0*np.sqrt(15)).astype(int)
lo=[i for i in range(16) if tauv[i]<0]
p(f"S[B,8] für die sieben unteren B: {[int(Sm[b,8]) for b in lo]}; S[0,8] = {Sm[0,8]}; 60·C̄[0,8] = {60*Cb[0,8]:+.6f}")
# 1) J'(T0) am Start exakt: J' = −S[B,8] Re(u_B* u_8)/(2√15)
rng=np.random.default_rng(1); err=0
for _ in range(200):
    A_=int(rng.choice([i for i in range(16) if tauv[i]>0])); B_=int(rng.choice(lo)); th=rng.uniform(0,np.pi/2); ph=rng.uniform(0,2*np.pi)
    u=np.zeros((16,2),complex); u[A_,0]=1; u[B_,1]=np.cos(th); u[8,1]=np.exp(1j*ph)*np.sin(th)
    J,Jd,Jdd=jets(M0,Cp,u); err=max(err,abs(Jd-(-Sm[B_,8]*np.real(np.conj(u[B_,1])*u[8,1])/(2*np.sqrt(15)))))
p(f"J'(T₀) = −S[B,8]·Re(u_B* u₈)/(2√15) am Zwei-Sonden-Start mit Kern-Anteil: max Abweichung {err:.1e} (200 Stichproben)")
p("H > 0 ⇔ J'/J > 1/T₀ ⇒ nötig Re(u_B* u₈) < 0, d. h. cos φ < 0 (Kern läuft gegenphasig zur unteren Sonde).")
# 2) Kette über die ersten zwei Takte
res=[]; nh=0; nall=0
for sd in [534,535,536]:
    for u in hitsC(sd,Cp):
        A_,B_=AB(u); o='S=−1' if Sm[A_,B_]<0 else ('CD' if (A_^B_)==8 else 'S=+1')
        fC,evC=make(Cp); sol=solve_ivp(fC,(T0_,32.0),u.ravel(),events=evC,rtol=1e-10,atol=1e-12,method="DOP853")
        u1=sol.y_events[0][0].reshape(16,2); k=max(ALL,key=lambda q:(JC(WK[q]@u1,Cp),-q)); kb=POS[k]
        v=WK[k]@u1; s=next_zero(v); x=np.cos(s)*v+np.sin(s)*(A0@v); w=WK[k]@x
        P=np.zeros_like(w); P[[0,kb]]=w[[0,kb]]; Q=w-P; X=4*np.real(np.trace(P.conj().T@Cb@Q))
        r=lambda a,b: np.real(np.conj(a)*b)
        res.append(dict(o=o,kbB=kb==B_,st=r(u[B_,1],u[8,1]),pre1=r(u1[kb,1],u1[8,1]),post1=r(v[0,1],v[8,1]),pre2=r(x[kb,1],x[8,1]),post2=r(w[0,1],w[8,1]),
            dom=4*Cb[0,8]*r(w[0,1],w[8,1]),X=X,W=WK[k][0,kb]))
p(f"\nTreffer (Saaten 534–536): {len(res)}; Takt-Ebene = B: {sum(r['kbB'] for r in res)}")
for o in ['S=−1','CD','S=+1','alle']:
    v=[r for r in res if o=='alle' or r['o']==o]
    f=lambda key: f"{np.median([r[key] for r in v]):+.4f} (> 0: {np.mean([r[key]>0 for r in v]):.2f})"
    p(f"{o} (n = {len(v)}):")
    p(f"   Start Re(u_B* u₈)            {f('st')}")
    p(f"   vor Takt 1 Re(u_B* u₈)       {f('pre1')}")
    p(f"   nach Takt 1 Re(u₀* u₈)       {f('post1')}   (W[0,B] = {np.median([r['W'] for r in v]):+.0f})")
    p(f"   vor Takt 2 Re(x_B* x₈)       {f('pre2')}")
    p(f"   nach Takt 2 Re(P₀* Q₈)       {f('post2')}")
    p(f"   Hauptterm −(7/15)Re(P₀*Q₈)   {f('dom')};  X {f('X')}")
    p(f"   Vorzeichen gleich (Start < 0 und X < 0): {np.mean([(r['st']<0)==(r['X']<0) for r in v]):.2f}")
open(os.path.join(MYDIR,'k_x_c_out.txt'),'w').write("\n".join(lines)+"\n")
json.dump(Sm.tolist(),open(os.path.join(MYDIR,'S_matrix.json'),'w'))
