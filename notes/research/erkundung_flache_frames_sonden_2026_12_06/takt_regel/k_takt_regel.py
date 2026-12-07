# Erkundung Punkt 66 (Marc Karte „Regel aus der Algebra herleiten“, nach Punkt 65): warum entscheidet S[e_k, e_B] (und der CD-Partner A = e_(k−8))?
# (1) Symmetrie: signierte Permutationen, die S (Zeitmatrix aus linken Kanten), τ und das Kern-Paar e0, e8 festlassen. (2) Folge: Takt-Wirkung je Startsonde = feste Kurve je Bahn.
# (3) Zusammensetzung des vollen J aus Spalten-Kurven; Klassen-Tabelle der H529-Treffer.
import os, sys, numpy as np
from scipy.integrate import solve_ivp
_me=os.path.abspath(__file__); HERE=os.path.dirname(_me)
src=open(os.path.join(HERE,'..','takt_wk_op5_h529','k761_takt_wk_op5_h529.py')).read().split('res={}')[0]
__file__=os.path.join(HERE,'..','takt_wk_op5_h529','k761_takt_wk_op5_h529.py')
exec(src.replace("__file__=_me; OUT=OUT0","OUT=HERE"))
__file__=_me
lines.clear()
ik={k:int(np.argmax(P[k])) for k in range(16)}; inv={v:k for k,v in ik.items()}
Si=np.array([[S[ik[i],ik[j]] for j in range(16)] for i in range(16)]).astype(int)
tau_i=np.array([int(round(np.diag(Cp)[ik[i]]*4)) for i in range(16)])
p("Punkt 66 (Erkundung). S im Index-Raum (Zeile i, Spalte j = S[e_i, e_j]); τ =",tau_i.tolist())
def autos(fixed):
    res=[]
    def bt(pp,s,i):
        if i==16: res.append((tuple(pp),tuple(s))); return
        cands=[i] if i in fixed else [j for j in range(16) if j not in pp and tau_i[j]==tau_i[i] and j not in fixed]
        for j in cands:
            for sg in (1,-1):
                if i==0 and sg==-1: continue
                if all(sg*s[a]*Si[j,pp[a]]==Si[i,a] and sg*s[a]*Si[pp[a],j]==Si[a,i] for a in range(i)): bt(pp+[j],s+[sg],i+1)
    bt([],[],0); return res
G=autos({0,8})
p(f"(1) Signierte Permutationen g mit g S gᵀ = S, g C gᵀ = C, g e0 = e0, g e8 = ±e8: {len(G)}")
lin=all(all(g[0][i^j]==g[0][i]^g[0][j] for i in range(16) for j in range(16)) for g in G)
cyc=sorted(set(len({g[0][1],}) for g in G))
p(f"    alle F₂-linear auf den Indizes (g(i⊕j) = g(i)⊕g(j)): {lin}; Indizes 1–7 und 9–15 je unter sich: {all(set(g[0][1:8])==set(range(1,8)) for g in G)}")
ords=[]
for g in G:
    pp=np.array(g[0]); q=np.arange(16); n=0
    while True:
        q=pp[q]; n+=1
        if (q==np.arange(16)).all(): break
    ords.append(n)
from collections import Counter
p(f"    Ordnungen der Elemente: {dict(Counter(ords))} ⇒ Gruppe der Ordnung 21 = 7:3 (Frobenius-Gruppe in GL(3,2)), transitiv auf {{9,…,15}}: {len({g[0][9] for g in G})==7}")
p("    Stabilisator von e_k (g e_k = e_k mit demselben Vorzeichen wie e0, so dass g W_k gᵀ = W_k), Bahnen und S[e_k, ·]:")
okall=True
for k in range(9,16):
    H=[g for g in G if g[0][k]==k and g[1][k]==g[1][0]]
    orbs=sorted(set(tuple(sorted(set(g[0][j] for g in H))) for j in range(16)))
    big=[o for o in orbs if len(o)>1]
    signs=[sorted(set(int(Si[k,j]) for j in o)) for o in big]
    okall&=all(len(s_)==1 for s_ in signs) and len(H)==3
    p(f"    k = {k}: |Stab| = {len(H)}, Dreier-Bahnen {big}, S[e_k,·] darauf {signs}; einzeln: CD-Partner {k-8} (S = {Si[k,k-8]}), e_k selbst")
p(f"    ⇒ für jedes k: Stabilisator ℤ₃, die Dreier-Bahnen sind genau die Vorzeichen-Klassen von S[e_k, ·] (oben +, oben −, unten +, unten −); CD-Partner und e_k liegen allein: {okall}")
# Kommutieren prüfen (Sonden-Raum)
def gmat(g):
    M=np.zeros((16,16))
    for i in range(16): M[ik[g[0][i]],ik[i]]=g[1][i]
    return M
k=9; H=[g for g in G if g[0][k]==k and g[1][k]==g[1][0]]
p("    Kontrolle Sonden-Raum (k = 9): g S gᵀ = S, g C gᵀ = C, g W_9 gᵀ = W_9 für alle 3:",all(np.allclose(gmat(g)@S@gmat(g).T,S) and np.allclose(gmat(g)@Cp@gmat(g).T,Cp) and np.allclose(gmat(g)@Wk(9)@gmat(g).T,Wk(9)) for g in H))
p("")
# (2) Spalten-Kurven
def kc(v0,k):
    t=0.5; out=[];T=[]; v=v0.astype(complex)
    while t<8-1e-9:
        tb=min(t+np.pi/2,8.0); ts=np.linspace(t,tb,121)
        sol=solve_ivp(lambda s,y:-1j*(M0+Cp/s**3)@y,(t,tb),v,t_eval=ts,rtol=1e-10,atol=1e-12,method="DOP853")
        out.append(sol.y.T[1:]); T.append(ts[1:]); v=sol.y[:,-1]; t=tb
        if k and t<8-1e-9: v=Wk(k)@v
    return np.concatenate(T),np.concatenate(out)
E=np.eye(16)
def Jc(X,Y=None): Y=X if Y is None else Y; return np.einsum('ti,ij,tj->t',X.conj(),Cp,Y)
tg,X1=kc(E[ik[1]],0); f=Jc(X1).real
curves={}; mx=0
for k in range(9,16):
    for j in [x for x in range(1,16) if x!=8]:
        _,X=kc(E[ik[j]],k); D=Jc(X).real-tau_i[j]*f
        cl=('A' if j<8 else 'B', 'P' if j==k-8 else ('k' if j==k else int(Si[k,j])))
        if cl in curves: mx=max(mx,np.abs(D-curves[cl]).max())
        else: curves[cl]=D
p(f"(2) Takt-Wirkung einer Einzelspalte D_j(t) = J(mit Takt W_k) − τ_j f(t): {len(curves)} Klassen über alle k = 9–15 und j, größte Abweichung in einer Klasse {mx:.1e}")
p("    (Symmetrie (1) gibt Gleichheit je k; Transitivität auf k gibt Gleichheit über k.) Klassen:",sorted(curves,key=str))
# e8-Teil und Kreuzterm
_,X8=kc(E[e8],9); g8=Jc(X8).real; xs={}
mx8=0
for k in range(9,16):
    _,X8k=kc(E[e8],k); mx8=max(mx8,np.abs(Jc(X8k).real-g8).max())
    for j in range(9,16):
        _,XB=kc(E[ik[j]],k); x=Jc(XB,X8k); cl=('k' if j==k else int(Si[k,j]))
        if cl in xs: mx8=max(mx8,np.abs(x-xs[cl]).max())
        else: xs[cl]=x
p(f"    Kern-Spalte e8 und Kreuzterm ⟨B|C|e8⟩: ebenfalls nur von der Klasse abhängig (größte Abweichung {mx8:.1e})")
p("    ⇒ J(t) = (1 − c²) f + D_A + c² D_B + s² g8 + 2cs Re(e^{iφ} x_B),  c = cos θ, s = sin θ; Klasse A ∈ {+, −, Partner}, B ∈ {+, −, e_k}: 9 Fälle, k fällt heraus.")
p("")
# (3) Klassen-Tabelle der Treffer und Zeiten der ersten Nullstelle der reinen Takt-Wirkung
def first_zero(J):
    i=np.where((tg>0.5+np.pi/2+1e-9)&(J<=0))[0]; return tg[i[0]] if len(i) else 8.0
p("(3) Reine Takt-Wirkung (θ = 0, J ≡ 0 ohne Takt): erste Nullstelle von D_A + D_B nach dem ersten Takt:")
for a in ('P',1,-1):
    p("    A "+str(a).rjust(2)+": "+"  ".join(f"B {str(b):>2}: {first_zero(curves[('A',a)]+curves[('B',b)]):.2f}" for b in ('k',1,-1)))
p("    Mittel nach dem ersten Takt: "+", ".join(f"D_{c[0]}{c[1]} {np.mean(curves[c][tg>2.08]):+.4f}" for c in sorted(curves,key=str)))
p("    Kern-Teil: Mittel s²-Term g8 − g8(ohne Takt) nach dem Takt",round(float(np.mean((g8-Jc(kc(E[e8],0)[1]).real)[tg>2.08])),4),
  "; Kreuz |x_B| Mittel: "+", ".join(f"B {c}: {np.mean(np.abs(xs[c][tg>2.08])):.4f}" for c in ('k',1,-1)))
hcls=Counter(); up=Counter()
for kk in range(9,16):
    for i in hits:
        a,b=inv[draws[i][0]],inv[draws[i][1]]
        cl=('P' if a==kk-8 else int(Si[kk,a]), 'k' if b==kk else int(Si[kk,b]))
        c,s=np.cos(draws[i][2]),np.sin(draws[i][2]); ph_=draws[i][3]
        J=(1-c*c)*f+curves[('A',cl[0])]+c*c*curves[('B',cl[1])]+s*s*g8+2*c*s*np.real(np.exp(1j*ph_)*xs[cl[1]])
        i0=np.where(J<=0)[0]; tz=tg[i0[0]] if len(i0) else 8.0
        hcls[cl]+=1; up[cl]+=int(tz>5)
p("    Zusammensetzung aus den Klassen-Kurven (ohne neuen Lauf) für die 7 × 122 H529-Läufe, Anteil obere Stufe je Klasse (A, B):")
for cl in sorted(hcls,key=str): p(f"      {str(cl):12s} {up[cl]:3d}/{hcls[cl]:3d}")
p(f"    gesamt oben {sum(up.values())} (H529-Lauf direkt: 379 = 315 + 64)")
import json; json.dump(Si.tolist(),open(os.path.join(HERE,'k_takt_regel_S_index.json'),'w'))
open(os.path.join(HERE,'k_takt_regel_out.txt'),'w').write("\n".join(lines)+"\n")
