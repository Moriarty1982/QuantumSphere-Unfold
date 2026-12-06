# H515 (Vorab e92094a): Trägt die Richtung der Kern-Kern-Kopplung e0–e8 den Vorteil von e8 im OP5-Lauf (Klasse B, wie H514)?
import os, sys
import numpy as np
_me=os.path.abspath(__file__); OUT0 = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(_me)
k743=os.path.join(os.path.dirname(os.path.dirname(_me)),'kern_dritte_mode_h512','k743_kern_dritte_mode_h512.py')
src=open(k743).read().split('# K0: Original')[0]
__file__=k743; exec(src); __file__=_me; OUT=OUT0
lines.clear()
def p(*a): s=" ".join(str(x) for x in a); print(s); lines.append(s)
e0,e8=core
S=np.rint(T*np.sqrt(15))
probes=[j for j in range(16) if j not in (e0,e8)]
def var(lam=1.0, pattern=None):
    A=S.copy()
    if pattern=="tau":   # beide Kern-Zeilen im Muster von e8
        for j in probes: A[e0,j]=A[e8,j]; A[j,e0]=-A[e0,j]
    if pattern=="uni":   # beide Kern-Zeilen im Muster von e0
        for j in probes: A[e8,j]=A[e0,j]; A[j,e8]=-A[e8,j]
    A[e0,e8]=-lam; A[e8,e0]=lam
    return A
assert np.allclose(var(1.0),S), "lambda=1 muss das Original sein"
p(f"Kontrolle: S[e0,e8] im Original = {S[e0,e8]:+.0f}, S antisymmetrisch {np.allclose(S,-S.T)}, (S/√15)² = −1: {np.allclose((S/np.sqrt(15))@(S/np.sqrt(15)),-np.eye(16))}")
rng=np.random.default_rng(514)
draws=[(A,B,rng.uniform(0,np.pi/2),rng.uniform(0,2*np.pi)) for A in plus for B in minus for _ in range(400)]
p(f"Ziehungen: {len(draws)} (Saat 514, Klasse B, wie H514)")
def uB(A,B,th,phi,k):
    u=np.zeros((16,2),complex); u[A,0]=1; u[B,1]=np.cos(th); u[k,1]=np.exp(1j*phi)*np.sin(th); return u
def run(Sv):
    M=1j*Sv/np.sqrt(15); q=np.allclose((Sv/np.sqrt(15))@(Sv/np.sqrt(15)),-np.eye(16))
    res={}
    for kn,k in (("e0",e0),("e8",e8)):
        h=[i for i,d in enumerate(draws) if crit(*jets(M,Cp,uB(*d,k)))[0]]
        t0=[t_zero(M,Cp,uB(*draws[i],k))[0] for i in h]
        res[kn]=(len(h), float(np.median(t0)) if t0 else float('nan'))
    return q,res
def show(nm,q,r):
    D=r["e8"][1]-r["e0"][1]
    p(f"  {nm:40s} Vierteldrehung {str(q):5s} | e0: {r['e0'][0]:3d} Treffer, Median t₀ {r['e0'][1]:.3f} | e8: {r['e8'][0]:3d}, {r['e8'][1]:.3f} | D = {D:+.3f}")
    return D
p(""); p("K1/K2: Originalmuster, Eintrag S[e0,e8] = −λ")
lams=[-1,-0.5,0,0.5,1,1.5,2]; Ds=[]; R={}
for lam in lams:
    q,r=run(var(lam)); R[lam]=r; Ds.append(show(f"λ = {lam:+.1f}",q,r))
k1 = Ds[0]<0 and min(R[-1]["e0"][0],R[-1]["e8"][0])>=30
viol=[Ds[i]-Ds[i+1] for i in range(len(Ds)-1) if Ds[i+1]<Ds[i]]
k2 = (len(viol)==0) or (len(viol)==1 and viol[0]<=0.05)
p(f"K1 (D(−1) < 0, je ≥ 30 Treffer): {k1}")
p(f"K2 (D monoton in λ, ≤ 1 Verletzung ≤ 0,05): {k2}  Verletzungen: {['%.3f'%v for v in viol]}")
p(""); p("K3: gleiche Muster der Kern-Zeilen")
K3={}
for pat,pn in (("tau","beide τ-Muster"),("uni","beide gleichförmig")):
    for lam in (1,-1,0):
        q,r=run(var(lam,pat)); K3[(pat,lam)]=show(f"{pn}, λ = {lam:+d}",q,r)
k3 = all(abs(K3[(pt,1)])>=0.2 and abs(K3[(pt,-1)])>=0.2 and K3[(pt,1)]>0 for pt in ("tau","uni"))
p(f"Kontrolle Symmetrie: D(−1) + D(+1): τ {K3[('tau',-1)]+K3[('tau',1)]:+.2e}, gleichförmig {K3[('uni',-1)]+K3[('uni',1)]:+.2e}; D(0): τ {K3[('tau',0)]:+.2e}, gleichförmig {K3[('uni',0)]:+.2e}")
p(f"K3 (|D(±1)| ≥ 0,2 und D(+1) > 0 bei gleichen Mustern): {k3}")
n=sum([k1,k2,k3]); p(""); p(f"Urteil nach Vorab-Regel: {'trägt' if n==3 else 'trägt teilweise' if n==2 else 'widerlegt'} ({n} von 3)")
open(os.path.join(OUT,'k746_out.txt'),'w').write("\n".join(lines)+"\n")
