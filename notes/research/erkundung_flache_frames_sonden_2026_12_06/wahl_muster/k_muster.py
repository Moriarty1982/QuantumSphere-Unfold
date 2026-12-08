# Erkundung (ohne Vorab-Notiz, nach Punkt 78): Muster der Wahlregel aus H534 herleiten.
import os, json, numpy as np
from multiprocessing import Pool
from collections import Counter
_me=os.path.abspath(__file__); MYDIR=os.path.dirname(_me)
base=os.path.join(os.path.dirname(MYDIR),'takt6_sprung','k_takt6.py')
src=open(base).read().rsplit('if __name__=="__main__":',1)[0]
__file__=base; exec(src); __file__=_me; MYDIR=os.path.dirname(_me); lines.clear()
tauv=np.rint(np.real(np.diag(Cp))*4).astype(int)
POS={k:int([i for i in range(1,16) if abs(WK[k][i,0])>0.5][0]) for k in ALL}   # Label k -> Index im Sonden-Raum (W_k: e0 -> Index POS[k])
def w(u): return np.sum(abs(u)**2,axis=1)
def typ(ks): return ''.join('K' if k==ks[0] else ('O' if k<8 else 'U') for k in ks)
def full(u,tend=32.0):
    """volle Läufe (mit C/t³): je Takt (t, k, Zustand vor dem Takt)."""
    fC,evC=make(Cp); t=T0_; out=[]
    while True:
        sol=solve_ivp(fC,(t,tend),u.ravel(),events=evC,rtol=1e-10,atol=1e-12,method="DOP853")
        if not sol.t_events[0].size: return out
        t=float(sol.t_events[0][0]); u=sol.y_events[0][0].reshape(16,2)
        kk=max(ALL,key=lambda q:(JC(WK[q]@u,Cp),-q)); out.append((t,kk,u.copy())); u=WK[kk]@u
        if len(out)>60: return out
def abc_of(v): return abc(v)
def next_zero(v):
    """reines S-Modell: erste Nullstelle s > 0 von J(s) = a + b cos 2s + c sin 2s (fallend); None wenn m > 0."""
    a,b,c=abc(v); r=np.hypot(b,c)
    if a>r: return None
    ph=np.arctan2(c,b)          # J = a + r cos(2s − ph)
    x=np.arccos(-a/r)           # 2s − ph = ±x + 2πn ; fallende Nullstelle: 2s − ph = x + 2πn
    s=((x+ph)/2)%np.pi
    if s<1e-9: s+=np.pi
    return s
def pure(v,k1,nmax=40):
    """ab dem Zustand v nach Takt 1 (k1) im reinen S-Modell weiter; gibt k-Folge."""
    ks=[k1]
    while len(ks)<nmax:
        s=next_zero(v)
        if s is None: return ks
        v=np.cos(s)*v+np.sin(s)*(A0@v)
        kk=max(ALL,key=lambda q:(JC(WK[q]@v,Cp),-q)); ks.append(kk); v=WK[kk]@v
    return ks
def job(u):
    F=full(u); ks=[x[1] for x in F]
    v1=WK[F[0][1]]@F[0][2]
    return ks, pure(v1,F[0][1]), [(x[0],x[1],w(x[2]).tolist()) for x in F]
if __name__=="__main__":
    # (1) Änderung von J am Takt, exakt: ΔJ = τ_k (w₀ − w_k)/4
    rng=np.random.default_rng(7); u=rng.normal(size=(16,2))+1j*rng.normal(size=(16,2))
    err=max(abs(JC(WK[k]@u,Cp)-JC(u,Cp)-tauv[POS[k]]*(w(u)[0]-w(u)[POS[k]])/4) for k in ALL)
    p(f"(1) ΔJ = τ_k (w₀ − w_k)/4 am Takt W_k (w_i = Zeilengewicht): max Abweichung {err:.1e}; τ = {tauv.tolist()}, Label → Index {POS}")
    seeds=[534,535,536]; R=[]
    with Pool(4) as pool:
        for sd in seeds: R+=pool.map(job,hitsC(sd,Cp))
    # (2) Wahl als Gewichtsvergleich
    ok=0; n=0; up=[k for k in ALL if tauv[POS[k]]>0]; lo=[k for k in ALL if tauv[POS[k]]<0]; iu=[POS[k] for k in up]; il=[POS[k] for k in lo]
    for ks,_,F in R:
        for t,k,ww in F:
            ww=np.array(ww); o=ww[0]-ww[iu].min(); l=ww[il].max()-ww[0]
            pred=(up[int(np.argmin(ww[iu]))] if o>l else lo[int(np.argmax(ww[il]))]); n+=1; ok+=pred==k
    p(f"(2) Regel = Gewichtsvergleich: k ∈ oben (kleinstes w_k) genau wenn w₀ > (min_oben w + max_unten w)/2, sonst unten (größtes w_k): {ok}/{n}")
    # (3) reines S-Modell ab Takt 1
    same=sum(1 for ks,pk,_ in R if ks==pk); samet=sum(1 for ks,pk,_ in R if typ(ks)==typ(pk))
    p(f"(3) reines S-Modell ab Takt 1 ({len(R)} Läufe, Saaten {seeds}): k-Folge gleich {same}, Muster gleich {samet}")
    c=Counter(typ(ks) for ks,_,_ in R); cp=Counter(typ(pk) for _,pk,_ in R)
    p("    Muster voll: "+", ".join(f"{a} {b}" for a,b in c.most_common(10)))
    p("    Muster rein: "+", ".join(f"{a} {b}" for a,b in cp.most_common(10)))
    # (4) Gewichte an den Takten 1, 2
    for j in range(3):
        W0=np.array([F[j][2][0] for _,_,F in R if len(F)>j]); 
        p(f"(4) Takt {j+1}: w₀ Median {np.median(W0):.3f}; Abstand Zeit {np.median([F[j][0]-(F[j-1][0] if j else 0.5) for _,_,F in R if len(F)>j]):.3f}")
    json.dump([[ks,pk] for ks,pk,_ in R],open(os.path.join(MYDIR,'k_muster_daten.json'),'w'))
    open(os.path.join(MYDIR,'k_muster_out.txt'),'w').write("\n".join(lines)+"\n")
