# Erkundung Punkt 22 (ANGEPASST / Fitting, Marc 18:46 + Karte „Nullteiler + Kreuzprodukt“):
# M = i[ √2·L(z) + r·K(n) ], z = (e_i ± e_j)/√2 Nullteiler (Assessor-Diagonale), K(n) = 7D-Kreuzprodukt n × auf e1..e7,
# Zeitmatrix C = diag(τ)/4, τ ∈ {−1,0,+1}^16. Ziel: 16×16 in exakte OP5-Drei-Moden-Kopien zerlegen
# (2er-Block mit M ≅ λσ_y zwischen τ = +1 und τ = −1, plus entkoppelte Nullmode mit M = 0, τ = 0).
import os, sys, itertools
import numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'k_viertel.py')).read().split("for n in (8,16):")[0])
lines=[]
def p(*a):
    s=" ".join(str(x) for x in a); print(s); lines.append(s)
S=cd_mult(16); E=np.eye(16)
Lm=lambda x: np.array([S(x,E[j]) for j in range(16)]).T
C8=cd_mult(8); E8=np.eye(8)
phi=np.array([[C8(E8[i],E8[j]) for j in range(8)] for i in range(8)])[1:,1:,1:]
def K16(k):
    K=np.zeros((16,16)); K[1:8,1:8]=np.einsum('i,jik->kj',np.eye(7)[k-1],phi); return K
zds=[((i,j,s),(E[i]+s*E[j])/np.sqrt(2)) for i in range(1,8) for j in range(9,16) if j!=i+8 for s in (1,-1)]
def comps(M):
    n=M.shape[0]; adj=np.abs(M)>1e-9; seen=[-1]*n; out=[]
    for s0 in range(n):
        if seen[s0]>=0: continue
        st=[s0]; seen[s0]=len(out); c=[s0]
        while st:
            a=st.pop()
            for b in range(n):
                if adj[a,b] and seen[b]<0: seen[b]=len(out); st.append(b); c.append(b)
        out.append(sorted(c))
    return out
rng=np.random.default_rng(0)
def blocks(mats):
    n=mats[0].shape[0]; basis=[]
    for i in range(n):
        for j in range(i,n):
            X=np.zeros((n,n)); X[i,j]=X[j,i]=1; basis.append(X)
    rows=np.array([np.concatenate([(X@A-A@X).ravel() for A in mats]) for X in basis]).T
    _,s,vt=np.linalg.svd(rows); null=vt[np.sum(s>1e-9):]
    Q=sum(rng.normal()*sum(c*X for c,X in zip(v,basis)) for v in null)
    ev,V=np.linalg.eigh(Q); groups=[[0]]
    for k in range(1,n):
        if abs(ev[k]-ev[k-1])<1e-7: groups[-1].append(k)
        else: groups.append([k])
    return V,groups
def triad_parts(Mb,Cb):
    V,groups=blocks([Mb,Cb]); pairs=[]; zeros=0
    for g in groups:
        W=V[:,g]; m=np.linalg.eigvalsh(1j*(W.T@Mb@W)); c=np.linalg.eigvalsh(W.T@Cb@W)*4
        if len(g)==2 and np.allclose(c,[-1,1]) and abs(m[0]+m[1])<1e-7 and abs(m[1])>1e-7: pairs.append(round(m[1],6))
        if len(g)==1 and abs(m[0])<1e-7 and abs(c[0])<1e-7: zeros+=1
    return pairs,zeros
def best_per_block(M,c):
    Mb=M[np.ix_(c,c)]; opts={}
    for tau in itertools.product([1,-1,0],repeat=len(c)):
        pr,z0=triad_parts(Mb,np.diag(tau)/4)
        key=(len(pr),z0)
        if key not in opts: opts[key]=(tau,pr)
    return opts

p("Angepasst (Fitting): Stärkenverhältnis r und Zeitmuster τ werden gewählt, nicht hergeleitet.")
lab,z=zds[0]; A=np.sqrt(2)*Lm(z)
p(f"Beispiel z = (e{lab[0]} + e{lab[1]})/√2, n = e{lab[0]} (ausgerichtet). Spektrum von i·L(z): {sorted(set(np.round(np.linalg.eigvalsh(1j*Lm(z)),4)))}, Nullmoden {int(np.sum(np.abs(np.linalg.eigvalsh(1j*Lm(z)))<1e-9))}")
# feines r-Raster: wo treten Nullmoden auf?
special=[]
for r in np.round(np.arange(0,4.0001,0.01),4):
    ev=np.linalg.eigvalsh(1j*(A+r*K16(lab[0])))
    nz=int(np.sum(np.abs(ev)<1e-9))
    if nz: special.append((r,nz))
p("r-Raster 0..4 (Schritt 0,01): Nullmoden von M nur bei", special, "(r = 2 ⇔ β/α = √2 bei normiertem z)")
for r in (0.0,1.0,2.0):
    M=A+r*K16(lab[0]); cs=comps(M); tot_p=0; tot_z=0; lam=[]
    desc=[]
    for c in cs:
        opts=best_per_block(M,c)
        # bevorzugt: Nullmoden, sonst Paare
        kz=max(opts,key=lambda k:(k[1],k[0])); kp=max(opts,key=lambda k:(k[0],k[1]))
        desc.append((c,{k:v[0] for k,v in opts.items() if k[0]+k[1]>0}))
    p(f" r = {r}: Blöcke (Standardbasis) {[len(c) for c in cs]}")
    for c,o in desc:
        p(f"   Block {[f'e{x}' for x in c]}: (OP5-Paare, Nullmoden τ=0) → Beispiel-τ: " + "; ".join(f"{k}: {v}" for k,v in sorted(o.items())))
# Optimum über Kombination der Blöcke: Zahl exakter Drei-Moden-Kopien = min(Paare, Nullmoden) maximieren
def best_triads(M):
    cs=comps(M); per=[list(best_per_block(M,c).keys()) for c in cs]
    best=(0,0,0)
    for choice in itertools.product(*per):
        P=sum(k[0] for k in choice); Z=sum(k[1] for k in choice)
        cand=(min(P,Z),P,Z)
        if cand>best: best=cand
    return best,[len(c) for c in cs]
p("Bestes Ergebnis je r (Zahl exakter OP5-Kopien = min(Paare, Nullmoden)):")
for r in (0.0,0.5,1.0,np.sqrt(2),2.0,3.0):
    (t,P,Z),bl=best_triads(A+r*K16(lab[0]))
    p(f"   r = {r:.4f}: Blöcke {bl}, Kopien {t} (Paare {P}, Nullmoden {Z})")
# Alle 84 Nullteiler, ausgerichtet n = e_i, r = 0 und r = 2
from collections import Counter
cnt=Counter()
for lab2,z2 in zds:
    A2=np.sqrt(2)*Lm(z2)
    for r in (0.0,2.0):
        (t,P,Z),bl=best_triads(A2+r*K16(lab2[0])); cnt[(r,t,P,Z,tuple(bl))]+=1
p("Alle 84 Nullteiler (n = e_i ausgerichtet):")
for k,v in sorted(cnt.items()): p(f"   r = {k[0]}: Kopien {k[1]} (Paare {k[2]}, Nullmoden {k[3]}), Blöcke {list(k[4])}: {v}×")
# nicht ausgerichtet
cnt2=Counter()
for lab2,z2 in zds[:12]:
    A2=np.sqrt(2)*Lm(z2)
    for kk in range(1,8):
        if kk==lab2[0]: continue
        for r in (1.0,2.0):
            cs=comps(A2+r*K16(kk)); cnt2[(r,tuple(sorted(len(c) for c in cs)))]+=1
p("Nicht ausgerichtet (n ≠ e_i, Stichprobe 12 Nullteiler × 6 Richtungen): Blöcke", dict(cnt2), "(8er-Blöcke, keine Zerlegung in 4er)")
# OP5-Lauf auf einer reduzierten Kopie
def jets(M,C,u,t=0.5):
    Ht=M+C/t**3; ud=-1j*Ht@u; udd=-Ht@Ht@u
    J=np.trace(u.conj().T@C@u).real
    Jd=np.trace(ud.conj().T@C@u+u.conj().T@C@ud).real
    Jdd=np.trace(udd.conj().T@C@u+2*ud.conj().T@C@ud+u.conj().T@C@udd).real
    H=(Jd/J-1/t)/3; return J,Jd,Jdd,H,(Jdd/J-(Jd/J)**2+1/t**2)/3+H**2
M=1j*(A)/np.sqrt(2)   # physikalische Normierung: i·L(z) mit |z| = 1
cs=comps(A); lamset=set()
for c in cs:
    o=best_per_block(A,c)
    for (np_,nz),(tau,pr) in o.items():
        if np_>0: lamset|=set(np.round(np.array(pr)/np.sqrt(2),4))
p("Kopplungsstärken λ der OP5-Paare bei r = 0 (i·L(z), |z| = 1):", sorted(lamset))
sy=np.array([[0,-1j],[1j,0]])
for lam in sorted(lamset):
    M3=np.zeros((3,3),complex); M3[:2,:2]=lam*sy; C3=np.diag([1,-1,0])/4
    u=np.zeros((3,2),complex); u[:2,0]=np.array([2,-1+1j])/np.sqrt(6); u[2,1]=1
    J,Jd,Jdd,H,acc=jets(M3,C3,u)
    p(f"   Kopie mit λ = {lam}: J = {J:.4f}, J' = {Jd:.4f}, J'' = {Jdd:.4f}, H = {H:.4f}, a''/a = {acc:.4f}")
open(os.path.join(OUT,'k_fit_nullteiler_out.txt'),'w').write("\n".join(lines)+"\n")
p("Stärken λ je Block bei r = 0, τ-Muster (1, −1, −1, 1) bzw. Nullblöcke τ = 0:")
for r in (0.0,2.0):
    M=A+r*K16(lab[0])
    for c in comps(M):
        pr,z0=triad_parts(M[np.ix_(c,c)],np.diag([1,-1,-1,1])/4)
        ev=np.linalg.eigvalsh(1j*M[np.ix_(c,c)])/np.sqrt(2)
        p(f"   r = {r}, Block {[f'e{x}' for x in c]}: Spektrum {np.round(ev,4).tolist()}, OP5-Paare λ = {[round(x/np.sqrt(2),4) for x in pr]}")
open(os.path.join(OUT,'k_fit_nullteiler_out.txt'),'w').write("\n".join(lines)+"\n")
