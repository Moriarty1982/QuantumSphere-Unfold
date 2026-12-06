# Erkundung Punkt 23: ganzes 16er-System des OP5-Laufs mit M = i·L(z), z = (e1 + e10)/√2 (angepasst nach Punkt 22).
# i u' = [M + C/t^3] u (κ = 1, ρ_vac = 0), a^3 = tr(u†Cu)/t, u 16×2, u†u = I.
import os, sys, itertools
import numpy as np
from scipy.integrate import solve_ivp
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'k_viertel.py')).read().split("for n in (8,16):")[0])
lines=[]
def p(*a):
    s=" ".join(str(x) for x in a); print(s); lines.append(s)
S=cd_mult(16); E=np.eye(16)
Lz=np.array([S((E[1]+E[10])/np.sqrt(2),E[j]) for j in range(16)]).T
M=1j*Lz
blocks=[[0,1,10,11],[2,3,8,9],[4,5,14,15],[6,7,12,13]]   # Blöcke aus Punkt 22
def Cmat(pattern):
    tau=np.zeros(16)
    for b,pt in zip(blocks,pattern):
        for i,s in zip(b,pt): tau[i]=s
    return np.diag(tau)/4
CA=Cmat([(1,-1,-1,1),(1,-1,-1,1),(0,0,0,0),(0,0,0,0)])   # 4 Kopien + 4 Nullmoden (Punkt 22)
CB=Cmat([(1,-1,-1,1)]*4)                                  # Zeitmuster überall, keine Nullmoden
T0,T1=0.5,8.0
ts=np.linspace(T0,T1,751)
def integrate(C,u):
    def rhs(t,y): U=y.reshape(16,2); return (-1j*(M+C/t**3)@U).ravel()
    sol=solve_ivp(rhs,(T0,T1),u.ravel().astype(complex),t_eval=ts,rtol=1e-9,atol=1e-11)
    U=sol.y.T.reshape(-1,16,2)
    J=np.einsum('tia,ij,tja->t',U.conj(),C,U).real
    gram=np.abs(np.einsum('tia,tib->tab',U.conj(),U)-np.eye(2)).max()
    return J,gram
def phases(J):
    pos=J>1e-12; tJ=ts[np.argmin(pos)] if not pos.all() else T1
    la=np.full_like(J,np.nan); la[pos]=np.log(J[pos]/ts[pos])/3
    H=np.gradient(la,ts); acc=np.gradient(H,ts)+H**2
    def first_end(mask):
        bad=np.where(~mask & (ts<tJ))[0]; return ts[bad[0]] if len(bad) else tJ
    return tJ,first_end(H>0),first_end(acc>0)
def jets(C,u,t=T0):
    Ht=M+C/t**3; ud=-1j*Ht@u; udd=-Ht@Ht@u
    J=np.trace(u.conj().T@C@u).real
    Jd=np.trace(ud.conj().T@C@u+u.conj().T@C@ud).real
    Jdd=np.trace(udd.conj().T@C@u+2*ud.conj().T@C@ud+u.conj().T@C@udd).real
    if J<=1e-12: return J,np.nan,np.nan
    H=(Jd/J-1/t)/3; return J,H,(Jdd/J-(Jd/J)**2+1/t**2)/3+H**2
# OP5-2er-Blöcke: invariante Unterräume von (M, C) in den Blöcken 1, 2 (wie Punkt 22), Basis w+ (τ = +1), w− (τ = −1) mit M = λσ_y
rng0=np.random.default_rng(0)
def inv_blocks(Mb,Cb):
    n=Mb.shape[0]; basis=[]
    for i in range(n):
        for j in range(i,n):
            X=np.zeros((n,n)); X[i,j]=X[j,i]=1; basis.append(X)
    rows=np.array([np.concatenate([(X@A-A@X).ravel() for A in (Mb,Cb)]) for X in basis]).T
    _,sv,vt=np.linalg.svd(rows); nul=vt[np.sum(sv>1e-9):]
    Q=sum(rng0.normal()*sum(c*X for c,X in zip(v,basis)) for v in nul)
    ev,V=np.linalg.eigh(Q); groups=[[0]]
    for k in range(1,n):
        if abs(ev[k]-ev[k-1])<1e-7: groups[-1].append(k)
        else: groups.append([k])
    return V,groups
pairs=[]
for b in blocks[:2]:
    Mb=Lz[np.ix_(b,b)]; Cb=CA[np.ix_(b,b)]
    V,groups=inv_blocks(Mb,Cb)
    for g in groups:
        W=V[:,g]
        if len(g)!=2: p('  (Teilblock der Größe',len(g),'übersprungen)'); continue
        cw,R=np.linalg.eigh(W.T@Cb@W); W=W@R      # Spalte 0: τ = −1, Spalte 1: τ = +1
        if not np.allclose(cw*4,[-1,1]): continue
        wp=np.zeros(16,complex); wm=np.zeros(16,complex); wp[b]=W[:,1]; wm[b]=W[:,0]
        m=wp.conj()@M@wm
        wm=wm*(-1j*abs(m)/m)                                 # M_{+−} = −iλ wie σ_y
        pairs.append((wp,wm,abs(m),cw))
null=np.linalg.svd(Lz)[2][-4:]   # Kern von L(z)
p("OP5-2er-Blöcke in Block 1, 2:", len(pairs), "; λ =", sorted(set(round(x[2],4) for x in pairs)), "; C-Spektrum je Block", sorted(set(tuple(np.round(x[3]*4,3)) for x in pairs)))
p("Kern von L(z): 4 Vektoren, Träger", sorted(set(int(i) for v in null for i in np.where(np.abs(v)>1e-9)[0])), "(Blöcke 3, 4)")
v=np.array([2,-1+1j])/np.sqrt(6)
def copy_u(weights,phase=None):
    u=np.zeros((16,2),complex)
    for w,(wp,wm,lam,_) in zip(weights,pairs): u[:,0]+=w*(v[0]*wp+v[1]*wm)
    u[:,0]/=np.linalg.norm(u[:,0]); u[:,1]=null[0]
    return u
res=[]
# (1) eine Kopie
for name,w in [("eine Kopie",[1,0,0,0]),("vier Kopien gleich gewichtet",[1,1,1,1]),("vier Kopien, Gewichte 1,2,3,4",[1,2,3,4])]:
    w=w[:len(pairs)]+[0]*(len(pairs)-len(w))
    u=copy_u(w); J0,H0,a0=jets(CA,u); J,g=integrate(CA,u); tJ,tH,ta=phases(J)
    p(f"{name}: Start J = {J0:.4f}, H = {H0:.4f}, ä/a = {a0:.4f}; J > 0 bis t = {tJ:.2f}, H > 0 bis {tH:.2f}, ä > 0 bis {ta:.2f}; Gram {g:.1e}")
# (2) zufällige Startwerte, gefiltert auf J, H, ä/a > 0 bei t = 1/2
rng=np.random.default_rng(11)
def rand_u():
    z=rng.normal(size=(16,2))+1j*rng.normal(size=(16,2)); q,_=np.linalg.qr(z); return q
for label,C in [("A: Zeitmuster nur Blöcke 1, 2 (4 Kopien + Nullmoden)",CA),("B: Zeitmuster auf allen Blöcken (keine Nullmoden)",CB)]:
    acc=[];tries=0
    while len(acc)<150 and tries<40000:
        tries+=1; u=rand_u(); J0,H0,a0=jets(C,u)
        if J0>1e-9 and H0>0 and a0>0: acc.append(u)
    durs=np.array([phases(integrate(C,u)[0]) for u in acc])
    p(f"{label}: Trefferquote am Start {len(acc)}/{tries} = {len(acc)/tries:.3f}; über {len(acc)} Läufe:")
    for k,nm in enumerate(["J > 0 (a³ > 0)","H > 0 (Expansion)","ä > 0 (Beschleunigung)"]):
        d=durs[:,k]; p(f"    {nm} bis t: Median {np.median(d):.2f}, 90 % {np.quantile(d,0.9):.2f}, Max {d.max():.2f}, Anteil bis Ende {T1}: {np.mean(d>=T1-1e-9):.2f}")
    res.append((label,durs))
open(os.path.join(OUT,'k_lauf16_out.txt'),'w').write("\n".join(lines)+"\n")
# Grafik
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig,ax=plt.subplots(1,2,figsize=(12,4.6))
u=copy_u([1,1,1,1][:len(pairs)]); J,_=integrate(CA,u)
ax[0].plot(ts,np.where(J>0,J/ts,np.nan),color="#2b6cb0"); ax[0].set_xlabel("t"); ax[0].set_ylabel("a³ = J/t")
ax[0].set_title("Vier OP5-Kopien zusammen (Nullteiler e1+e10)"); ax[0].axvline(phases(J)[1],ls="--",color="gray"); ax[0].text(phases(J)[1],ax[0].get_ylim()[1]*0.9," Ende Expansion",color="gray")
for (label,d),col in zip(res,["#2b6cb0","#c53030"]):
    ax[1].hist(d[:,1],bins=30,alpha=0.6,color=col,label=label.split(":")[0]+(": mit Nullmoden" if "Nullmoden)" in label and "keine" not in label else ": ohne Nullmoden"))
ax[1].set_xlabel("t, bis zu dem H > 0 bleibt"); ax[1].set_ylabel("Läufe"); ax[1].legend(fontsize=8); ax[1].set_title("Zufällige Startwerte (J, H, ä > 0 bei t = ½)")
plt.tight_layout(); plt.savefig(os.path.join(OUT,"lauf16.png"),dpi=120)
