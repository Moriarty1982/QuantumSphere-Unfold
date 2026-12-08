# Erkundung (ohne Vorab-Notiz, nach Punkt 81): Warum wählt das Vorzeichen S[A,B] die Familie der Takt-Muster?
import os, numpy as np
from multiprocessing import Pool
from collections import Counter
_ME_83=os.path.abspath(__file__); _me=_ME_83; MYDIR=os.path.dirname(_me)
base=os.path.join(os.path.dirname(MYDIR),'wahl_muster','k_muster.py')
src=open(base).read().rsplit('if __name__=="__main__":',1)[0]
__file__=base; exec(src); __file__=_ME_83; _me=_ME_83; MYDIR=os.path.dirname(_ME_83); lines.clear()
WKinv={k:WK[k].T.copy() for k in ALL}   # W_k^{-1}: e0 -> −e_k
def fam(u): A_,B_=AB(u); return int(S[A_,B_])
def run_variant(u,flip=(),tend=32.0):
    """voller Lauf (mit C/t³); Takte mit Nummer in flip werden als W_k^{-1} ausgeführt (gleiches k nach Regel, gleiches ΔJ)."""
    fC,evC=make(Cp); t=T0_; ks=[]
    while len(ks)<60:
        sol=solve_ivp(fC,(t,tend),u.ravel(),events=evC,rtol=1e-10,atol=1e-12,method="DOP853")
        if not sol.t_events[0].size: return ks
        t=float(sol.t_events[0][0]); u=sol.y_events[0][0].reshape(16,2)
        kk=max(ALL,key=lambda q:(JC(WK[q]@u,Cp),-q))
        u=(WKinv[kk] if (len(ks)+1) in flip else WK[kk])@u; ks.append(kk)
    return ks
def pure_start(u,nmax=40):
    """ganz ohne C: reine Drehung exp(A s) ab t = ½, Takte an den Nullstellen nach Regel."""
    v=u.copy(); ks=[]
    while len(ks)<nmax:
        s=next_zero(v)
        if s is None: return ks
        v=np.cos(s)*v+np.sin(s)*(A0@v)
        kk=max(ALL,key=lambda q:(JC(WK[q]@v,Cp),-q)); ks.append(kk); v=WK[kk]@v
    return ks
def job(u):
    return fam(u), typ(run_variant(u)), typ(run_variant(u,(1,))), typ(run_variant(u,(2,))), typ(run_variant(u,(1,2))), typ(pure_start(u))
if __name__=="__main__":
    # Eichinvarianz: Umlauf e0 -> e_A -> e_B -> e0 (zwei Schritte mit A, ein Takt W_B)
    p("Umlauf-Vorzeichen h = S[0,A]·S[A,B]·σ, σ = +1 für W_B (e0 → +e_B), −1 für W_B⁻¹.")
    p("  Basis-Vorzeichenwechsel e_A → −e_A: S[0,A], S[A,B] wechseln beide ⇒ h fest; e_B → −e_B: S[A,B] und σ wechseln ⇒ h fest; e0 → −e0: S[0,A] und σ wechseln ⇒ h fest.")
    p(f"  Index-Basis: S[0,j] = {sorted(set(S[0,1:].astype(int)))} für alle j ≥ 1 ⇒ h = −S[A,B] (mit W_B).")
    U=[]; 
    for sd in [534,535,536]: U+=hitsC(sd,Cp)
    with Pool(4) as pool: R=pool.map(job,U)
    names=['voll (Regel)','Takt 1 als W_B⁻¹','Takt 2 als W_B⁻¹','Takt 1 und 2 als W_B⁻¹','ganz ohne C ab t = ½']
    for i,nm in enumerate(names):
        p(""); p(f"{nm}:")
        for f in (-1,1):
            c=Counter(r[i+1] for r in R if r[0]==f); n=sum(c.values())
            p(f"  S[A,B] = {f:+d} (n = {n}): "+", ".join(f"{a} {b}" for a,b in c.most_common(6)))
    # Familie als Rückkehr von K nach dem Schwall
    def back(t): return 'K' in t[2:]
    p(""); p("Anteil „K kehrt nach Takt 2 zurück“ je Familie:")
    for i,nm in enumerate(names):
        row=[]
        for f in (-1,1):
            v=[back(r[i+1]) for r in R if r[0]==f]; row.append(f"S[A,B] = {f:+d}: {np.mean(v):.2f}")
        p(f"  {nm:24s}: "+" | ".join(row))
    open(os.path.join(MYDIR,'k_familie_out.txt'),'w').write("\n".join(lines)+"\n")
