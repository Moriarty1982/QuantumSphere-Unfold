# H532 (Vorab_H532.md): Takt W_k nur bei J = 0 (fallend), kein Raster, keine Vorausschau, festes k. Saat 532 (blind).
import os, sys, json
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
from multiprocessing import Pool
_me=os.path.abspath(__file__); OUT0=os.path.dirname(_me)
k743=os.path.join(os.path.dirname(OUT0),'kern_dritte_mode_h512','k743_kern_dritte_mode_h512.py')
src=open(k743).read().split('# K0: Original')[0]
__file__=k743; exec(src); __file__=_me; OUT=OUT0
lines.clear()
def p(*a): s=" ".join(str(x) for x in a); print(s, flush=True); lines.append(s)
e0,e8=core
S=np.rint(T*np.sqrt(15)); A0=S/np.sqrt(15); M0=1j*A0
def Xk(k):
    X=np.zeros((16,16)); X[k,0]=1; X[0,k]=-1; return tp(X)
WK={k:Wk for k,Wk in ((k,expm(np.pi/2*Xk(k))) for k in range(1,16))}
idx={k:int(np.argmax(P[k])) for k in range(16)}
TEND=T1_; MAXK=500
def Jof(u): return np.trace(u.conj().T@Cp@u).real
def f(s,y): return (-1j*(M0+Cp/s**3)@y.reshape(16,2)).ravel()
def ev(s,y): U=y.reshape(16,2); return np.trace(U.conj().T@Cp@U).real-ev.thr
ev.terminal=True; ev.direction=-1; ev.thr=0.0
def run_rule(u,k,tend=TEND,thr=0.0,choose=False):
    """Takt bei J = thr (fallend): u -> W_k u (bzw. bestes k bei choose). Rückgabe t0, Zahl der Takte, Liste (t, dJ, k)."""
    t=T0_; n=0; log=[]
    ev.thr=thr
    while True:
        sol=solve_ivp(f,(t,tend),u.ravel(),events=ev,rtol=1e-9,atol=1e-11,method="DOP853")
        if not sol.t_events[0].size: return tend,n,log
        t=float(sol.t_events[0][0]); u=sol.y_events[0][0].reshape(16,2)
        if k is None: return t,n,log
        J0=Jof(u)
        if choose:
            best=max(range(1,16),key=lambda q: Jof(WK[q]@u)); kk=best
        else: kk=k
        u=WK[kk]@u; dJ=Jof(u)-J0; n+=1; log.append((t,dJ,kk))
        if Jof(u)<=thr+1e-12: return t,n,log
        if n>=MAXK: return -t,n,log
def hits_of(seed):
    rng=np.random.default_rng(seed)
    draws=[(A,B,rng.uniform(0,np.pi/2),rng.uniform(0,2*np.pi)) for A in plus for B in minus for _ in range(400)]
    out=[]
    for A,B,th,ph in draws:
        u=np.zeros((16,2),complex); u[A,0]=1; u[B,1]=np.cos(th); u[e8,1]=np.exp(1j*ph)*np.sin(th)
        if crit(*jets(M0,Cp,u))[0]: out.append((u,A,B))
    return out
def job(a):
    u,k,tend,thr,ch=a; return run_rule(u,k,tend,thr,ch)
if __name__=="__main__":
    # Kontrolle dJ-Formel
    rng=np.random.default_rng(0); u=rng.normal(size=(16,2))+1j*rng.normal(size=(16,2))
    tau16=np.array([np.real(Cp[i,i])*4 for i in range(16)])
    err=max(abs(Jof(WK[k]@u)-Jof(u)-tau16[idx[k]]*(np.sum(abs(u[idx[0]])**2)-np.sum(abs(u[idx[k]])**2))/4) for k in range(1,16))
    p(f"Kontrolle ΔJ = τ_k(|u₀|² − |u_k|²)/4 für k = 1..15: max Abweichung {err:.1e}")
    H=hits_of(532); U=[h[0] for h in H]
    with Pool(4) as pool:
        b=pool.map(job,[(u,None,TEND,0.0,False) for u in U])
        bt=np.array([x[0] for x in b])
        p(f"Saat 532: {len(U)} Treffer; ohne Takt Median t₀ {np.median(bt):.3f}, Anteil bis 8 {(bt>=TEND-1e-9).mean():.3f}")
        chk=np.array([t_zero(M0,Cp,u)[0] for u in U[:20]]); p(f"Kontrolle gegen t_zero (20): max |Δt₀| {np.abs(chk-bt[:20]).max():.1e}")
        p(""); p("Urteil: Regel R(k), Takt bei J = 0, Saat 532, Fenster bis 8")
        res={}; firstok={}
        for k in range(9,16):
            o=pool.map(job,[(u,k,TEND,0.0,False) for u in U])
            t0=np.array([abs(x[0]) for x in o]); nk=np.array([x[1] for x in o]); cap=sum(1 for x in o if x[0]<0)
            A=float((t0>=TEND-1e-9).mean()); m=float(np.median(t0)); res[k]=(A,m)
            # erste Nullstelle: dJ>0 ? nach S[e_k,e_B]
            fo={+1:[0,0],-1:[0,0]}
            for (u,Aa,Bb),x in zip(H,o):
                s=int(S[idx[k],Bb]); 
                if s in fo and x[2]: fo[s][0]+=1; fo[s][1]+= x[2][0][1]>0
            firstok[k]=fo
            p(f"  k = {k:2d}: A = {A:.3f} | Median t₀ {m:.3f} | 10/90 % {np.percentile(t0,10):.2f}/{np.percentile(t0,90):.2f} | Takte Median {np.median(nk):.0f}, max {nk.max()} | Grenze 500 erreicht: {cap}")
            p(f"           erste Nullstelle ΔJ > 0: S[e_k,e_B] = +1: {fo[1][1]}/{fo[1][0]}, = −1: {fo[-1][1]}/{fo[-1][0]}")
        K1=sum(1 for k in res if res[k][0]>=0.30); K2=sum(1 for k in res if res[k][1]>=6.0)
        p(f"K1 (A ≥ 0,30): {K1} von 7 (nötig 5) ⇒ {K1>=5}")
        p(f"K2 (Median t₀ ≥ 6,0): {K2} von 7 (nötig 5) ⇒ {K2>=5}")
        n=(K1>=5)+(K2>=5); p(f"Urteil nach Vorab-Regel: {'trägt' if n==2 else 'trägt teilweise' if n==1 else 'widerlegt'}")
        p(""); p("Nebenbefunde (nicht im Urteil):")
        H5=hits_of(514); U5=[h[0] for h in H5]
        A5=[];M5=[]
        for k in range(9,16):
            o=pool.map(job,[(u,k,TEND,0.0,False) for u in U5]); t0=np.array([abs(x[0]) for x in o]); A5.append((t0>=TEND-1e-9).mean()); M5.append(np.median(t0))
        p(f"  Saat 514 ({len(U5)} Treffer), R(k): Anteile bis 8 {np.round(A5,3).tolist()}, Mediane {np.round(M5,2).tolist()}")
        o=pool.map(job,[(u,9,TEND,0.0,True) for u in U]); t0=np.array([abs(x[0]) for x in o])
        from collections import Counter; c=Counter(q for x in o for (_,_,q) in x[2])
        p(f"  Wahl bei J = 0 (k* = argmax ΔJ, k = 1..15): A = {(t0>=TEND-1e-9).mean():.3f}, Median t₀ {np.median(t0):.3f}, gewählt {dict(sorted(c.items()))}")
        As=[];Ms=[]
        for k in range(9,16):
            J0s=[Jof(u) for u in U]
            o=pool.map(job,[(u,k,TEND,J/10,False) for u,J in zip(U,J0s)]); t0=np.array([abs(x[0]) for x in o]); As.append((t0>=TEND-1e-9).mean()); Ms.append(np.median(t0))
        p(f"  Schwelle J(½)/10: Anteile bis 8 {np.round(As,3).tolist()}, Mediane {np.round(Ms,2).tolist()}")
        A16=[]
        for k in range(9,16):
            o=pool.map(job,[(u,k,16.0,0.0,False) for u in U]); t0=np.array([abs(x[0]) for x in o]); A16.append((t0>=16-1e-9).mean())
        p(f"  Fenster bis 16, R(k): Anteile bis 16 {np.round(A16,3).tolist()}")
        u,Aa,Bb=H[0]; x=run_rule(u,11)
        p("Für die Gegenprobe: erster Treffer A,B =",Aa,Bb,"; k = 11: t₀ =",round(x[0],6),"; Takte",x[1],"; erste Taktzeiten",[round(t,6) for t,_,_ in x[2][:4]])
        json.dump({'S':S.astype(int).tolist(),'tau':tau.tolist(),'W11':np.rint(WK[11]).astype(int).tolist(),'u0re':u.real.tolist(),'u0im':u.imag.tolist(),'e11':idx[11],'e0':idx[0]},open(os.path.join(OUT,'k764_daten.json'),'w'))
    open(os.path.join(OUT,'k764_out.txt'),'w').write("\n".join(lines)+"\n")
