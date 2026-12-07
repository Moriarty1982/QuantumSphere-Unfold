# Daten für die Wolfram-Gegenprobe: erster Lauf der Saat 534 mit Muster KKOKOU; Zustand vor Takt 6.
import os, json, numpy as np
_me=os.path.abspath(__file__); MYDIR=os.path.dirname(_me)
base=os.path.join(MYDIR,'k_takt6.py'); src=open(base).read().rsplit('if __name__=="__main__":',1)[0]
__file__=base; exec(src); __file__=_me; lines.clear()
U=hitsC(534,Cp)
for i,u0 in enumerate(U):
    fC,evC=make(Cp); t=T0_; u=u0; ks=[]; pre=None
    while len(ks)<6:
        sol=solve_ivp(fC,(t,32.0),u.ravel(),events=evC,rtol=1e-9,atol=1e-11,method="DOP853")
        if not sol.t_events[0].size: break
        t=float(sol.t_events[0][0]); u=sol.y_events[0][0].reshape(16,2)
        if len(ks)==5: pre=(t,u.copy())
        kk=max(ALL,key=lambda q:(JC(WK[q]@u,Cp),-q)); ks.append(kk); u=WK[kk]@u
    typ=''.join('K' if k==ks[0] else ('O' if k<8 else 'U') for k in ks)
    if typ=='KKOKOU': break
t6,u6=pre
res={q:JC(WK[q]@u6,Cp) for q in ALL}; best=max(ALL,key=lambda q:(res[q],-q)); m=margin(WK[best]@u6)
p(f"Lauf {i}, k-Folge {ks} ({typ}), Takt 6 bei t = {t6:.6f}, J vor = {JC(u6,Cp):.2e}")
p(f"beste k = {best}, J danach = {res[best]:.8f}, m = a − r = {m[0]:.8f} (a {m[1]:.8f}, r {m[2]:.8f}), m vor = {margin(u6)[0]:.8f}")
json.dump({'S':S.astype(int).tolist(),'tau':(np.real(np.diag(Cp))*4).round().astype(int).tolist(),'ure':u6.real.tolist(),'uim':u6.imag.tolist(),'best':best,'m':m[0]},open(os.path.join(MYDIR,'k_takt6_d.json'),'w'))
open(os.path.join(MYDIR,'k_takt6_d_out.txt'),'w').write("\n".join(lines)+"\n")
