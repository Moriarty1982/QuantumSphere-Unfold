# H516 (Vorab 6dc5ea3): Idee I3 im OP5-Lauf. Staub-Phase (|w_eff| ≤ 0,1) und danach Spannungs-Phase (w_eff ≤ −½) bei H > 0, ohne Vakuumterm?
import os, sys
import numpy as np
from scipy.integrate import solve_ivp
_me=os.path.abspath(__file__); OUT0 = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(_me)
k743=os.path.join(os.path.dirname(os.path.dirname(_me)),'kern_dritte_mode_h512','k743_kern_dritte_mode_h512.py')
src=open(k743).read().split('# K0: Original')[0]
__file__=k743; exec(src); __file__=_me; OUT=OUT0
lines.clear()
def p(*a): s=" ".join(str(x) for x in a); print(s); lines.append(s)
e0,e8=core; M=Ms["T"]
DT=0.005
def track(u):
    def f(t,y): return (-1j*(M+Cp/t**3)@y.reshape(16,2)).ravel()
    def ev(t,y):
        U=y.reshape(16,2); return np.trace(U.conj().T@Cp@U).real
    ev.terminal=True; ev.direction=-1
    tg=np.clip(np.arange(T0_,T1_+1e-9,DT),T0_,T1_)
    sol=solve_ivp(f,(T0_,T1_),u.ravel().astype(complex),events=ev,t_eval=tg,rtol=1e-9,atol=1e-11,method="DOP853")
    ts=sol.t; H=[];W=[]
    for k,t in enumerate(ts):
        J,Jd,Jdd=jets(M,Cp,sol.y[:,k].reshape(16,2),t)
        if J<=0: H.append(np.nan); W.append(np.nan); continue
        h=(Jd/J-1/t)/3; hd=(Jdd/J-(Jd/J)**2+1/t**2)/3
        H.append(h); W.append(-1-2*hd/(3*h*h) if h>0 else np.nan)
    return ts,np.array(H),np.array(W)
def runs(mask):
    out=[];s=None
    for i,m in enumerate(mask):
        if m and s is None: s=i
        if not m and s is not None: out.append((s,i-1)); s=None
    if s is not None: out.append((s,len(mask)-1))
    return out
NMIN=int(round(0.1/DT))
def classify(ts,H,W):
    pos=H>0
    dust=pos&(np.abs(W)<=0.1); ten=pos&(W<=-0.5)
    dr=[r for r in runs(dust) if r[1]-r[0]+1>=NMIN]
    k1=len(dr)>0; k2=False
    if k1:
        for (a,b) in dr:
            # ununterbrochen H > 0 ab Ende des Staub-Abschnitts
            j=b
            while j+1<len(ts) and pos[j+1]: j+=1
            tr=[r for r in runs(ten[b:j+1]) if r[1]-r[0]+1>=NMIN]
            if tr: k2=True; break
    # Zusatz: Folge der Phasen am Start
    return k1,k2
def uB2(A,B,th,phi,k):
    u=np.zeros((16,2),complex); u[A,0]=1; u[B,1]=np.cos(th); u[k,1]=np.exp(1j*phi)*np.sin(th); return u
# (a) Klasse O, e0, Ziehungen wie H512 (Saat 512, wie in k743)
rng=np.random.default_rng(512)
draws=[(A,B,rng.uniform(0,np.pi/4),rng.uniform(0,2*np.pi)) for A in plus for B in minus for _ in range(400)]
def uO(A,B,chi,phi):
    u=np.zeros((16,2),complex); u[A,0]=np.cos(chi); u[B,0]=np.exp(1j*phi)*np.sin(chi); u[e0,1]=1; return u
sets=[]
sets.append(("(a) Klasse O, e₀",[uO(*draws[i]) for i in range(len(draws)) if crit(*jets(M,Cp,uO(*draws[i])))[0]]))
rng=np.random.default_rng(514)
dB=[(A,B,rng.uniform(0,np.pi/2),rng.uniform(0,2*np.pi)) for A in plus for B in minus for _ in range(400)]
for nm,k in (("(b) Klasse B, e₀",e0),("(c) Klasse B, e₈",e8)):
    sets.append((nm,[uB2(*d,k) for d in dB if crit(*jets(M,Cp,uB2(*d,k)))[0]]))
N=0;n1=0;n2=0; allW0=[]; hend=[]; wmin=[]; wmax=[]
for nm,us in sets:
    a1=a2=0; he=[]
    for u in us:
        ts,H,W=track(u)
        k1,k2=classify(ts,H,W); a1+=k1; a2+=k2
        pos=np.where(H>0)[0]; 
        # Ende der ersten Expansionsphase
        j=0
        while j+1<len(H) and H[j+1]>0: j+=1
        he.append(ts[j]); allW0.append(W[0])
        wv=W[:j+1]; wmin.append(np.nanmin(wv)); wmax.append(np.nanmax(wv))
    N+=len(us); n1+=a1; n2+=a2; hend+=he
    p(f"{nm}: {len(us)} Treffer; Staub-Abschnitt {a1}, Staub → Spannung {a2}; Ende der ersten Expansion Median t = {np.median(he):.3f}")
p("")
p(f"Gesamt: {N} Treffer. w_eff bei t = ½: Median {np.median(allW0):.3f} (10/90 %: {np.percentile(allW0,10):.3f}/{np.percentile(allW0,90):.3f})")
p(f"In der ersten Expansionsphase: min w_eff Median {np.median(wmin):.3f}, max w_eff Median {np.median(wmax):.3f}")
f1=n1/N; f2=n2/N
p(f"K1 Staub-Abschnitt (≥ 0,1 lang, H > 0, |w| ≤ 0,1): {n1}/{N} = {f1:.4f} (Schranke 0,05) ⇒ {'erfüllt' if f1>=0.05 else 'nicht erfüllt'}")
p(f"K2 Staub → Spannung (danach ≥ 0,1 mit w ≤ −½, H > 0 durchgehend): {n2}/{N} = {f2:.4f} (Schranke 0,01) ⇒ {'erfüllt' if f2>=0.01 else 'nicht erfüllt'}")
K1=f1>=0.05; K2=f2>=0.01
p(f"Urteil nach Vorab-Regel: {'trägt' if K1 and K2 else 'trägt teilweise' if K1 else 'widerlegt'}")
# Kontrolle Original
C3=np.diag([1,-1,0])/4; sy=np.array([[0,-1j],[1j,0]]); M3=np.zeros((3,3),complex); M3[:2,:2]=sy
u3=np.zeros((3,2),complex); u3[:,0]=np.array([2,-1+1j,0])/np.sqrt(6); u3[2,1]=1
J,Jd,Jdd=jets(M3,C3,u3); h=(Jd/J-2)/3; hd=(Jdd/J-(Jd/J)**2+4)/3
p(f"Kontrolle Original (t = ½): H = {h:.6f} (2/3), Ḣ = {hd:.6f}, w_eff = {-1-2*hd/(3*h*h):.6f}")
p(f"Anteil der Treffer mit w_eff(½) < −1 (stärker als Λ): {np.mean(np.array(allW0)<-1):.3f}; mit −1 ≤ w_eff(½) < −⅓: {np.mean((np.array(allW0)>=-1)&(np.array(allW0)<-1/3)):.3f}")
# Original: w_eff entlang der ersten Expansionsphase
def track3(u):
    def f(t,y): return (-1j*(M3+C3/t**3)@y.reshape(3,2)).ravel()
    tg=np.array([0.5,0.6,0.7,0.8,0.85,0.88])
    sol=solve_ivp(f,(0.5,0.88),u.ravel(),t_eval=tg,rtol=1e-11,atol=1e-13,method="DOP853")
    out=[]
    for k,t in enumerate(sol.t):
        J,Jd,Jdd=jets(M3,C3,sol.y[:,k].reshape(3,2),t); h=(Jd/J-1/t)/3; hd=(Jdd/J-(Jd/J)**2+1/t**2)/3
        out.append((t,h,-1-2*hd/(3*h*h) if h>0 else float('nan')))
    return out
p("Original, erste Expansionsphase (t, H, w_eff): "+"; ".join(f"({t:.2f}, {h:.4f}, {w:.3f})" for t,h,w in track3(u3)))
# Ein Treffer für die Gegenprobe: erster Treffer aus (c)
uG=sets[2][1][0]; ts,H,W=track(uG)
iA,iB,iK=[int(x) for x in np.nonzero(np.abs(uG).sum(1))[0]]
p(f"Gegenprobe-Treffer (c)[0]: besetzt {np.nonzero(np.abs(uG).sum(1))[0].tolist()}, u = {np.round(uG[np.abs(uG).sum(1)>0],15).tolist()}")
p("  w_eff bei t = 0,5/0,6/0,7: "+", ".join(f"{W[int(round((t-0.5)/DT))]:.6f}" for t in (0.5,0.6,0.7))+"; H: "+", ".join(f"{H[int(round((t-0.5)/DT))]:.6f}" for t in (0.5,0.6,0.7)))
open(os.path.join(OUT,'k747_out.txt'),'w').write("\n".join(lines)+"\n")
