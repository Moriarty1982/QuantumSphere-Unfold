# Erkundung Punkt 38 (Marc 20:56, Karte „OP5-Lauf beide Lagen“).
# OP5-Drei-Moden-Lauf (Punkt 20/23): i u' = [M + C/t³] u, a³ = tr(u†Cu)/t, u 16×2, u†u = I, gerechnet im SONDEN-Raum (Basis = 16 Sonden).
# Beide Fano-Lagen (Punkt 35/36) mit denselben Anfangsdaten in Sonden-Koordinaten; Paare (l, l∘σ_L) aus Punkt 36.
# M-Varianten: i·G (G = −½L8 − R8), i·L(e8), i·L(z) mit Nullteiler z = (e_idx(M-Sonde (1,+)) + e_idx(Sonde (5,−)))/√2.
# C (Zeitmatrix, im Sonden-Raum geometrisch): τ = +1 auf der oberen Hälfte (Oktonion-Seite), −1 auf der unteren (Sedenion-Seite), 0 auf dem Kern-Paar (0,+), (4,+).
import os, sys, itertools
import numpy as np
from collections import Counter
from scipy.integrate import solve_ivp
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
here=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(here,'k_kummer_halbebene.py')).read().split("open(os.path.join(OUT,'k_kummer_halbebene_out.txt')")[0]
exec(src.replace("OUT = sys.argv[1]","_o = sys.argv[1]"))
lines.clear()
selE=[l for l,_,_ in sel if side(l)==sE]
F=sorted({fano(l) for l in selE},key=lambda f:sorted(map(sorted,f)))
sL=lambda k,s:(k,-s) if k%2==1 else (k,s)
Lm=[np.array([S(E[a],E[b]) for b in range(16)]).T for a in range(16)]
Rm=[np.array([S(E[b],E[a]) for b in range(16)]).T for a in range(16)]
G=-0.5*Lm[8]-Rm[8]
def to_probe(A,l):
    P=np.zeros((16,16))
    for i,pr in enumerate(probes): P[l[i],i]=1     # Sonde i ↔ Index l[i]
    return P.T@A@P
tau=np.array([0 if pr in ((0,1),(4,1)) else (1 if pr not in sE else -1) for pr in probes]); Cp=np.diag(tau)/4
p("τ im Sonden-Raum (Reihenfolge probes):",tau.tolist(),"; Summe",int(tau.sum()))
T0,T1=0.5,8.0; ts=np.linspace(T0,T1,376)
def run(M,u):
    sol=solve_ivp(lambda t,y:(-1j*(M+Cp/t**3)@y.reshape(16,2)).ravel(),(T0,T1),u.ravel().astype(complex),t_eval=ts,rtol=1e-9,atol=1e-11)
    U=sol.y.T.reshape(-1,16,2); return np.einsum('tia,ij,tja->t',U.conj(),Cp,U).real
def Mvars(l):
    idx=dict(zip(probes,l))
    z=(E[idx[(1,1)]]+E[idx[(5,-1)]])/np.sqrt(2)
    Lz=np.array([S(z,E[j]) for j in range(16)]).T
    zd=np.allclose(Lz@np.linalg.pinv(Lz)@Lz,Lz) and np.linalg.matrix_rank(Lz)<16
    return {"i·G":1j*to_probe(G,l),"i·L(e8)":1j*to_probe(Lm[8],l),"i·L(z)":1j*to_probe(Lz,l)}, zd
rng=np.random.default_rng(7)
res={}; zdc=Counter()
pairs_=[]
for l in selE:
    if fano(l)!=F[0]: continue
    idx=dict(zip(probes,l)); l2=tuple(idx[sL(*pr)] for pr in probes)
    pairs_.append((l,l2))
pick=[pairs_[i] for i in rng.choice(len(pairs_),12,replace=False)]
for l,l2 in pick:
    M1,z1=Mvars(l); M2,z2=Mvars(l2); zdc[(z1,z2)]+=1
    for _ in range(2):
        z=rng.normal(size=(16,2))+1j*rng.normal(size=(16,2)); u,_=np.linalg.qr(z)
        for k in M1:
            J1=run(M1[k],u); J2=run(M2[k],u)
            same_spec=np.allclose(np.sort(np.linalg.eigvalsh(M1[k])),np.sort(np.linalg.eigvalsh(M2[k])))
            # gleich bis auf Vorzeichen-Umeichung? |M1| = |M2| elementweise
            res.setdefault(k,[]).append((np.max(np.abs(J1-J2)), np.allclose(np.abs(M1[k]),np.abs(M2[k])), same_spec,
                                         ts[np.argmax(J1<=0)] if (J1<=0).any() else T1, ts[np.argmax(J2<=0)] if (J2<=0).any() else T1))
p("Nullteiler-Eigenschaft von z in (Lage 1, Lage 2):",dict(zdc))
p("Vergleich Lage 1 gegen Lage 2 (12 Zuordnungs-Paare × 2 Anfangsdaten, gleiche Anfangsdaten in Sonden-Koordinaten):")
for k,v in res.items():
    d=np.array([x[0] for x in v])
    p(f"   M = {k}: max |J₁ − J₂| = {d.max():.2e}; |M| gleich: {sum(x[1] for x in v)}/{len(v)}; Spektrum gleich: {sum(x[2] for x in v)}/{len(v)}; "
      f"Ende J > 0 (Lage 1 / Lage 2) Mittel {np.mean([x[3] for x in v]):.2f} / {np.mean([x[4] for x in v]):.2f}")
open(os.path.join(OUT,'k_op5_fano_out.txt'),'w').write("\n".join(lines)+"\n")
# Statistik für M = i·L(z): Kriterien des OP5-Laufs bei t = 1/2 (J > 0, H > 0, a''/a > 0) und Dauer J > 0, je Lage
def jets(M,u,t=T0):
    Ht=M+Cp/t**3; ud=-1j*Ht@u; udd=-Ht@Ht@u
    J=np.trace(u.conj().T@Cp@u).real
    Jd=np.trace(ud.conj().T@Cp@u+u.conj().T@Cp@ud).real
    Jdd=np.trace(udd.conj().T@Cp@u+2*ud.conj().T@Cp@ud+u.conj().T@Cp@udd).real
    if J<=1e-12: return False
    H=(Jd/J-1/t)/3; acc=(Jdd/J-(Jd/J)**2+1/t**2)/3+H**2
    return H>0 and acc>0
stat={0:[0,0,[]],1:[0,0,[]]}
rng=np.random.default_rng(11)
for l,l2 in pick[:6]:
    Ms=[Mvars(l)[0]["i·L(z)"],Mvars(l2)[0]["i·L(z)"]]
    for _ in range(300):
        z=rng.normal(size=(16,2))+1j*rng.normal(size=(16,2)); u,_=np.linalg.qr(z)
        for i in (0,1):
            stat[i][1]+=1
            if jets(Ms[i],u):
                stat[i][0]+=1
                if len(stat[i][2])<40:
                    J=run(Ms[i],u); stat[i][2].append(ts[np.argmax(J<=0)] if (J<=0).any() else T1)
p("M = i·L(z), 6 Paare × 300 Anfangsdaten (gleiche für beide Lagen):")
for i in (0,1):
    h,n,d=stat[i]; p(f"   Lage {i+1}: OP5-Kriterien erfüllt {h}/{n} = {h/n:.3f}; bei Treffern J > 0 bis t im Mittel {np.mean(d):.2f} (Median {np.median(d):.2f}, {len(d)} integriert)")
open(os.path.join(OUT,'k_op5_fano_out.txt'),'w').write("\n".join(lines)+"\n")
