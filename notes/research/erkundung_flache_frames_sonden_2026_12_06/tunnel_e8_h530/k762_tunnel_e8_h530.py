# H530 (Vorab_H530.md): Wählt der OP5-Sonden-Lauf den Weg zu e8 (Takt W8) nur, wenn alle anderen Wege (W_k, k != 8) gesperrt sind?
# Aufbau wie H514/H529 (Klasse B, e8 übernimmt den Anteil, Saat 514). Aufruf: python3 k762_tunnel_e8_h530.py
import os, sys, json
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
_me=os.path.abspath(__file__); OUT0=os.path.dirname(_me)
k743=os.path.join(os.path.dirname(OUT0),'kern_dritte_mode_h512','k743_kern_dritte_mode_h512.py')
src=open(k743).read().split('# K0: Original')[0]
__file__=k743; exec(src); __file__=_me; OUT=OUT0
lines.clear()
def p(*a): s=" ".join(str(x) for x in a); print(s, flush=True); lines.append(s)
e0,e8=core
S=np.rint(T*np.sqrt(15)); assert np.allclose(S,-S.T)
def Xk(k):
    X=np.zeros((16,16)); X[k,0]=1; X[0,k]=-1; return tp(X)
idx={k:int(np.argmax(P[k])) for k in range(16)}
W={k:expm(np.pi/2*Xk(k)) for k in range(1,16)}
for k,Wm in W.items():
    assert np.allclose(Wm@Wm.T,np.eye(16)) and np.allclose(Wm@np.eye(16)[idx[0]],np.eye(16)[idx[k]])
p("Kontrolle: W_k orthogonal, W_k e0 = e_k für k = 1..15: True. τ(e_k):",{k:int(tau[idx[k]]) for k in range(1,16)})
ORD=[1,2,3,4,5,6,7,9,10,11,12,13,14,15]
# ---------- Propagator auf feinem Gitter ----------
DT=0.002
grid=np.concatenate([np.arange(T0_,T1_,DT),[T1_]])
def propagator(Smat,Cm):
    M=1j*Smat/np.sqrt(15)
    def f(t,y): return (-1j*(M+Cm/t**3)@y.reshape(16,16)).ravel()
    sol=solve_ivp(f,(T0_,T1_),np.eye(16,dtype=complex).ravel(),t_eval=grid,rtol=1e-11,atol=1e-12,method="DOP853")
    return sol.y.T.reshape(-1,16,16)
class Lauf:
    def __init__(s,Smat,Cm):
        s.U=propagator(Smat,Cm); s.C=Cm; s.cache={}
    def seg(s,i0,i1):
        if (i0,i1) not in s.cache:
            Us=s.U[i0:i1+1]@np.linalg.inv(s.U[i0]); Q=np.einsum('tji,jk,tkl->til',Us.conj(),s.C,Us)
            s.cache[(i0,i1)]=(Us,Q)
        return s.cache[(i0,i1)]
    def J_seg(s,u,i0,i1):
        Us,Q=s.seg(i0,i1); V=np.einsum('tij,jk->tik',Us,u)
        return np.einsum('tik,ij,tjk->t',V.conj(),s.C,V).real, V
    def J_many(s,X,i0,i1):
        """X: (o,16,2) Zustände am Gitterpunkt i0 ⇒ J (o,t) und Endzustände (o,16,2)."""
        Us,Q=s.seg(i0,i1)
        J=np.einsum('oik,tij,ojk->ot',X.conj(),Q,X).real
        return J, np.einsum('ij,ojk->oik',Us[-1],X)
def ti(t): return int(round((t-T0_)/DT)) if t<T1_ else len(grid)-1
def zero_time(J,i0):
    """erstes Gitterintervall mit J <= 0, linear interpoliert; None wenn positiv."""
    neg=np.nonzero(J<=0)[0]
    if neg.size==0: return None
    j=neg[0]
    if j==0: return grid[i0]
    a,b=J[j-1],J[j]; return grid[i0+j-1]+DT*a/(a-b)
def run(L,u,options,Delta,regel="ende"):
    """Wahlregel an t_n = ½ + nΔ (n ≥ 1). options: Liste (name, Matrix), Reihenfolge = Rang bei Gleichstand. Gibt t0 und Liste der Wahlen."""
    tk=[T0_+n*Delta for n in range(1,100) if T0_+n*Delta<T1_]
    marks=[0]+[ti(t) for t in tk]+[len(grid)-1]
    J,E=L.J_many(u[None],marks[0],marks[1]); z=zero_time(J[0],marks[0])
    if z is not None: return z,[]
    u=E[0]; wahl=[]; Ks=np.array([K for _,K in options]); names=[nm for nm,_ in options]
    for n in range(1,len(marks)-1):
        i0,i1=marks[n],marks[n+1]
        J,E=L.J_many(np.einsum('oij,jk->oik',Ks,u),i0,i1)
        best=None
        for o in range(len(options)):
            z=zero_time(J[o],i0)
            sc=(1, J[o,-1] if regel=="ende" else J[o].min()) if z is None else (0,z)
            if best is None or sc[0]>best[0][0] or (sc[0]==best[0][0] and sc[1]>best[0][1]+1e-12): best=(sc,o,z)
        sc,o,z=best; wahl.append(names[o])
        if z is not None: return z,wahl
        u=E[o]
    return T1_,wahl
# ---------- Ziehungen ----------
def setup(Cm,up,dn):
    rng=np.random.default_rng(514)
    draws=[(A,B,rng.uniform(0,np.pi/2),rng.uniform(0,2*np.pi)) for A in up for B in dn for _ in range(400)]
    def uB(A,B,th,phi):
        u=np.zeros((16,2),complex); u[A,0]=1; u[B,1]=np.cos(th); u[e8,1]=np.exp(1j*phi)*np.sin(th); return u
    M0=1j*S/np.sqrt(15)
    hits=[uB(*d) for d in draws if crit(*jets(M0,Cm,uB(*d)))[0]]
    return hits
def teilA(Cm,up,dn,label,Delta=np.pi/2,regel="ende",kontrolle=False):
    hits=setup(Cm,up,dn); L=Lauf(S,Cm)
    base=np.array([run(L,u,[("0",np.eye(16))],Delta)[0] for u in hits])
    p(f"[{label}] Treffer {len(hits)}, ohne Takt Median t₀ {np.median(base):.3f}")
    if kontrolle:
        chk=np.array([t_zero(1j*S/np.sqrt(15),Cm,u)[0] for u in hits])
        p(f"  Kontrolle Propagator gegen direkte Integration: max |Δt₀| = {np.abs(chk-base).max():.1e}")
        w9=np.array([run(L,u,[("W9",W[9])],Delta)[0] for u in hits])
        p(f"  Kontrolle fester Takt W9 (ohne Wahl): Median t₀ {np.median(w9):.3f} (H529: 4,15)")
    rng=np.random.default_rng(530); orders=[rng.permutation(ORD) for _ in range(10)]
    res={}
    for n in (0,7,11,13,14):
        ords=orders if 0<n<14 else orders[:1]
        h=[];g=[];chosen_k=[]
        for o in ords:
            offen=[k for k in ORD if k not in set(o[:n])]
            opts=[("0",np.eye(16))]+[(f"W{k}",W[k]) for k in offen]
            for u in hits:
                t1,w1=run(L,u,opts+[("W8",W[8])],Delta,regel)
                t2,_=run(L,u,opts,Delta,regel)
                h.append("W8" in w1); g.append(t1-t2); chosen_k+=w1
        h=np.array(h); g=np.array(g)
        gm=float(np.median(g[h])) if h.any() else float('nan')
        res[n]=dict(h8=float(h.mean()),g_med_W8=gm,g_mean=float(g.mean()),n=len(h))
        from collections import Counter
        c=Counter(chosen_k)
        p(f"  n = {n:2d} gesperrt: h₈ = {h.mean():.3f} ({h.sum()}/{len(h)}), Median Gewinn in W8-Läufen {gm:.3f}, mittlerer Gewinn {g.mean():.3f}; Wahlen {dict(c.most_common(6))}")
    return res,hits,L
p("")
p("=== Teil A (Urteil): Wahlregel 'J am nächsten Takt', Δ = π/2, M-Lesart ===")
cE=np.cosh(np.arctanh(0.5494056)); gL=np.cosh(2*np.arctanh(0.5494056))
plus_=plus; minus_=minus
resA,hitsA,LA=teilA(Cp,plus_,minus_,"M",kontrolle=True)
def urteil(res,thr=0.5):
    K1=res[14]['h8']>=0.25 and res[14]['g_med_W8']>=thr
    K2=res[0]['h8']<=0.05
    hs=[res[n]['h8'] for n in (0,7,11,13,14)]
    K3=all(hs[i+1]>=hs[i]-0.02 for i in range(4)) and hs[-1]>=hs[0]+0.20
    v='trägt' if K1 and K2 else ('trägt teilweise' if K1 and K3 else 'widerlegt')
    return K1,K2,K3,v
K1,K2,K3,v=urteil(resA)
p(f"K1 (n=14: h₈ ≥ 0,25 und Median Gewinn ≥ 0,5): {K1} | K2 (n=0: h₈ ≤ 0,05): {K2} | K3 (nicht fallend, +0,20): {K3}")
p(f"Urteil nach Vorab-Regel: {v}")
for nm,thr in (("0,5·cosh η",0.5*cE),("0,5·γ_L",0.5*gL)):
    p(f"  Schwelle {nm} = {thr:.4f}: Urteil {urteil(resA,thr)[3]}")
p("")
p("=== Frame: T-Lesart (C → −C, A unten, B oben, Kern-Anteil e8) ===")
resT,_,_=teilA(-Cp,minus_,plus_,"T")
p(f"T-Lesart: K1/K2/K3/Urteil = {urteil(resT)}")
p("")
p("=== Nebenregel 'größtes Minimum' und Δ = π/4 (nicht im Urteil) ===")
r2,_,_=teilA(Cp,plus_,minus_,"M, Regel min"); p("  Urteil-Form:",urteil(r2))
r3,_,_=teilA(Cp,plus_,minus_,"M, Δ = π/4",Delta=np.pi/4); p("  Urteil-Form:",urteil(r3))
p("")
p("=== WKB-Teil W: alle gewöhnlichen Wege gesperrt, Teildrehung R8(α) = exp(α X8) ===")
X8=Xk(8); hal=[]
for j in range(1,9):
    a=j*np.pi/16; R=expm(a*X8)
    hh=[];gg=[]
    for u in hitsA:
        t1,w1=run(LA,u,[("0",np.eye(16)),("R",R)],np.pi/2); t2=run(LA,u,[("0",np.eye(16))],np.pi/2)[0]
        hh.append("R" in w1); gg.append(t1-t2)
    hh=np.array(hh); hal.append(hh.mean())
    p(f"  α = {j}π/16: h = {hh.mean():.3f}, Median Gewinn in gewählten Läufen {np.median(np.array(gg)[hh]) if hh.any() else float('nan'):.3f}")
al=np.arange(1,9)*np.pi/16; hal=np.array(hal); ok=hal>0
def fit(x,y):
    A=np.vstack([x,np.ones_like(x)]).T; c,*_=np.linalg.lstsq(A,y,rcond=None); r=y-A@c
    return c[0],1-(r@r)/((y-y.mean())@(y-y.mean())) if len(y)>2 and np.ptp(y)>0 else float('nan')
if ok.sum()>=5:
    s1,R1=fit(al[ok],np.log(hal[ok])); s2,R2=fit(al[ok]**2,np.log(hal[ok]))
    fallend=all(hal[i+1]<=hal[i]+1e-12 for i in range(7))
    p(f"  ln h gegen α: Steigung {s1:.3f}, R² {R1:.3f}; gegen α²: Steigung {s2:.3f}, R² {R2:.3f}; h fallend: {fallend}")
    p(f"  WKB-Form vorhanden: {fallend and ((s1<0 and R1>=0.9) or (s2<0 and R2>=0.9))}")
else:
    p(f"  nur {ok.sum()} Punkte mit h > 0: WKB-Form nicht prüfbar ⇒ nicht vorhanden")
p("")
p("=== Nebenbefund: stetige Sperrung der Kanten (Wortlaut Koordinator) ===")
up=set(plus_); dn=set(minus_); pr=[i for i in range(16) if i not in core]
def blocked(edges):
    Sb=S.copy()
    for i,j in edges: Sb[i,j]=Sb[j,i]=0
    return Sb
X_=[(i,j) for i in up for j in dn]; U_=[(i,j) for i in up for j in up if i<j]; L_=[(i,j) for i in dn for j in dn if i<j]
Z0=[(e0,j) for j in pr]; E8=[(e8,j) for j in range(16) if j!=e8]
assert len(X_)==49 and len(U_)==21 and len(L_)==21 and len(Z0)==14 and len(E8)==15
for nm,ed in (("S0 nichts",[]),("S1 oben–unten",X_),("S2 alle Sonden-Kanten",X_+U_+L_),("S3 + e0–Sonde",X_+U_+L_+Z0)):
    out=[]
    for e8zu in (False,True):
        Lb=Lauf(blocked(ed+(E8 if e8zu else [])),Cp); t0=[];fl=[]
        for u in hitsA:
            J,V=Lb.J_seg(u,0,len(grid)-1); z=zero_time(J,0); t0.append(T1_ if z is None else z)
            n8=(np.abs(V[:,e8,:])**2).sum(1); fl.append(np.abs(np.diff(n8)).sum())
        out.append((np.array(t0),np.array(fl)))
    (ta,fa),(tz,fz)=out
    p(f"  {nm}: Median t₀ e8 offen {np.median(ta):.3f} / e8 zu {np.median(tz):.3f}; Median Gewinn {np.median(ta-tz):+.3f}; J>0 bis 8: {(ta>=T1_-1e-9).mean():.2f}/{(tz>=T1_-1e-9).mean():.2f}; Durchsatz Φ8 Median {np.median(fa):.3f}")
# Daten für die Gegenprobe
u=hitsA[0]; t1,w1=run(LA,u,[("0",np.eye(16)),("W8",W[8])],np.pi/2)
p("")
p(f"Für die Gegenprobe: Treffer 0, n = 14, Optionen (0, W8): Wahlen {w1}, t₀ = {t1:.6f}")
json.dump({'S':S.astype(int).tolist(),'tau':tau.tolist(),'W8':np.rint(W[8]).astype(int).tolist(),'u0re':u.real.tolist(),'u0im':u.imag.tolist(),
           'wahlen':w1,'t0':t1,'resA':resA,'resT':resT},open(os.path.join(OUT,'k762_daten.json'),'w'),indent=1)
open(os.path.join(OUT,'k762_out.txt'),'w').write("\n".join(lines)+"\n")
