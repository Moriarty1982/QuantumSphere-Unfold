# Erkundung Punkt 84 (ohne Vorab-Notiz, Marc Karte „Rückwirkung a³ = J/t rechnen“): die Ablesung a³ = J/t (H516) als Rückwirkung im Lauf.
# Original: i u' = [i S/√15 + C/t³] u. Rückwirkung: t³ → a³ = λ J/t, also i u' = [i S/√15 + C t/(λ J)] u.
# λ gesetzt: (L1) λ = t₀⁴/J(t₀), damit a = t am Start (je Lauf); (L2) λ = 1 (Ablesung wörtlich, nur Stichprobe bis t = 8, sehr steif).
# L2 nur mit Argument --l2 (bricht wegen Steifheit nach > 25 min nicht ab, siehe README). Kein Takt, keine Wahlregel. Löser BDF (steif: die Kopplung wächst wie 1/J), Ereignis J = 1e-6. Nenner max(J, 1e-9).
import os, sys, json, time, numpy as np
from multiprocessing import Pool
from scipy.integrate import solve_ivp
_me=os.path.abspath(__file__); HERE=os.path.dirname(_me); _P84=HERE
base=os.path.join(os.path.dirname(HERE),'rm_strich_blind_h536','k768_rm_strich_blind_h536.py')
src=open(base).read().rsplit('if __name__=="__main__":',1)[0]
__file__=base; exec(src); _me=os.path.join(_P84,'k_rueckwirkung.py'); __file__=_me; HERE=_P84
lines.clear()
EPS=1e-6
def back(u,lam,tend,rtol=1e-7):
    def f(s,y):
        V=y.reshape(16,2); J=JC(V,Cp); return (-1j*(M0+Cp*s/(lam*max(J,1e-9)))@V).ravel()
    def ev(s,y): return JC(y.reshape(16,2),Cp)-EPS
    ev.terminal=True; ev.direction=-1
    sol=solve_ivp(f,(T0_,tend),u.ravel(),method="BDF",rtol=rtol,atol=rtol*1e-3,events=ev,t_eval=np.linspace(T0_,tend,400))
    Js=np.array([JC(sol.y[:,k].reshape(16,2),Cp) for k in range(sol.y.shape[1])])
    hit=bool(sol.t_events[0].size)
    return dict(hit=hit,t0=float(sol.t_events[0][0]) if hit else tend,Jmin=float(Js.min()),tmin=float(sol.t[Js.argmin()]),Jend=float(Js[-1]),
                nrm=float(np.linalg.norm(sol.y[:,-1])),n0=float(np.linalg.norm(u)),status=int(sol.status),
                Jgrid=Js[::40].tolist())
def free(u):
    fC,evC=make(Cp); sol=solve_ivp(fC,(T0_,32.0),u.ravel(),events=evC,rtol=1e-9,atol=1e-11,method="DOP853")
    return float(sol.t_events[0][0]) if sol.t_events[0].size else 32.0
def jL1(u): return back(u,T0_**4/JC(u,Cp),32.0)
def jL2(u): return back(u,1.0,8.0)
if __name__=="__main__":
    U=hitsC(536,Cp); p(f"Saat 536: {len(U)} Treffer (Klasse B, e₈), Start t₀ = {T0_}")
    with Pool(4) as pool: tf=np.array(pool.map(free,U))
    p(f"Ohne Rückwirkung (C/t³): J erreicht 0 in {np.mean(tf<32):.3f}, Median t₀ {np.median(tf):.3f}")
    with Pool(4) as pool: R=pool.map(jL1,U)
    hit=np.array([r['hit'] for r in R])
    p(f"L1 (λ = t₀⁴/J(t₀), a = t am Start), bis t = 32: J erreicht {EPS:g} in {hit.mean():.3f} ({hit.sum()} von {len(R)}); Löser-Status ≠ 0: {sum(r['status']!=0 for r in R)}")
    p(f"   min J: Median {np.median([r['Jmin'] for r in R]):.2e} (kleinstes {min(r['Jmin'] for r in R):.2e}), bei t Median {np.median([r['tmin'] for r in R]):.2f}; J(32) Median {np.median([r['Jend'] for r in R]):.2e}, Anteil J(32) > J(t₀) {np.mean([r['Jend']>JC(u,Cp) for r,u in zip(R,U)]):.3f}")
    p(f"   Normerhaltung: max |‖u(32)‖ − ‖u(½)‖| = {max(abs(r['nrm']-r['n0']) for r in R):.1e}")
    if hit.any(): p(f"   Läufe mit J → 0: t Median {np.median([r['t0'] for r in R if r['hit']]):.2f}")
    # Kontrolle Toleranz: 5 Läufe mit rtol 1e-9
    chk=[back(U[i],T0_**4/JC(U[i],Cp),32.0,rtol=1e-9) for i in range(5)]
    p(f"   Kontrolle rtol 1e-9 (5 Läufe): max relative Abweichung J(32) {max(abs(c['Jend']-R[i]['Jend'])/R[i]['Jend'] for i,c in enumerate(chk)):.1e}, J → 0: {sum(c['hit'] for c in chk)}")
    R2=[]
    if '--l2' in sys.argv:
      with Pool(4) as pool: R2=pool.map(jL2,U[:12])
      p(f"L2 (λ = 1, wörtlich), 12 Läufe bis t = 8: J erreicht {EPS:g} in {sum(r['hit'] for r in R2)}; min J Median {np.median([r['Jmin'] for r in R2]):.2e}; J(8) Median {np.median([r['Jend'] for r in R2]):.2e}")
    json.dump(dict(L1=R,L2=R2,free=tf.tolist()),open(os.path.join(HERE,'k_rueckwirkung_daten.json'),'w'))
    open(os.path.join(HERE,'k_rueckwirkung_out.txt'),'w').write("\n".join(lines)+"\n")
