# Nachtrag: Spalte 1 (Start e_A) läuft unabhängig von der Startphase (Spalten entwickeln sich getrennt; gekoppelt nur über die Takt-Zeiten).
# Reines S-Modell: w = W_B R(s) W_B R(α) e_A, R(x) = cos x + sin x·A. Beitrag X₁(α, s) = 4 Re⟨P, C̄ Q⟩ in Spalte 1, Gitter über α, s.
import os, numpy as np
_ME_RC=os.path.abspath(__file__)
base=os.path.join(os.path.dirname(_ME_RC),'k_rest.py')
src=open(base).read().split("U=[]")[0]
__file__=base; exec(src); __file__=_ME_RC; _me=_ME_RC; MYDIR=os.path.dirname(_ME_RC); lines.clear()
I16=np.eye(16); R=lambda x: np.cos(x)*I16+np.sin(x)*A0
up=[i for i in range(16) if tauv[i]>0]; lo=[i for i in range(16) if tauv[i]<0]
def kfor(B):  # Label k mit POS[k] = B
    return [k for k in ALL if POS[k]==B][0]
def X1(A_,B_,al,s):
    W=WK[kfor(B_)]; w=W@R(s)@W@R(al)@I16[:,A_]
    P=np.zeros_like(w); P[[0,B_]]=w[[0,B_]]; Q=w-P; return 4*np.real(P.conj()@Cb@Q)
g=np.linspace(0,2*np.pi,73)[:-1]
p("Reines S-Modell, Spalte 1 = e_A, Takt 1 und 2 = W_B: Anteil X₁ < 0 auf dem Gitter α, s ∈ [0, 2π) (72×72) und Mittel")
for o in ['S=−1','CD','S=+1']:
    vals=[]; means=[]
    for A_ in up:
        for B_ in lo:
            oo='S=−1' if S[A_,B_]<0 else ('CD' if (A_^B_)==8 else 'S=+1')
            if oo!=o: continue
            M=np.array([[X1(A_,B_,a,s) for s in g] for a in g]); vals.append(M); means.append(M.mean())
    V=np.array(vals)
    p(f"  {o} ({len(vals)} Paare): X₁ < 0 auf {np.mean(V<0):.2f} des Gitters, Mittel {np.mean(means):+.5f} (Spanne der Paar-Mittel {min(means):+.5f} … {max(means):+.5f}), max |X₁| {abs(V).max():.4f}")
    # Bei den tatsächlichen Zeiten: α = t₁ − T₀ ungefähr, s ~ 1.5–1.65
    for al,s,lab in [(2.42-T0_,1.55,'Original t₁ 2,42, s 1,55'),(1.00-T0_,1.55,'gespiegelt t₁ 1,00, s 1,55')]:
        x=[X1(A_,B_,al,s) for A_ in up for B_ in lo if ('S=−1' if S[A_,B_]<0 else ('CD' if (A_^B_)==8 else 'S=+1'))==o]
        p(f"     bei {lab}: X₁ < 0 {np.mean(np.array(x)<0):.2f}, Median {np.median(x):+.4f}")
open(os.path.join(MYDIR,'k_rest_c_out.txt'),'w').write("\n".join(lines)+"\n")
# Mit echter Entwicklung (C/t³) für Spalte 1 bis t₁, dann reine Drehung s und W_B: X₁(t₁, s)
p("\nSpalte 1 mit echter Entwicklung bis t₁ (C/t³ wirkt), danach reine Drehung s: Median X₁ je Bahn")
def col1_at(A_,ts):
    f=lambda t,y: -1j*(A0*(-1j)*1j+0)@y if False else None
    fC,_=make(Cp)
    u=np.zeros((16,2),complex); u[A_,0]=1
    sol=solve_ivp(fC,(T0_,ts[-1]),u.ravel(),t_eval=ts,rtol=1e-10,atol=1e-12,method="DOP853")
    return sol.y.T.reshape(-1,16,2)[:,:,0]
ts=np.array([0.8,0.9,1.0,1.1,1.2,1.5,2.0,2.2,2.42,2.6,3.0])
for o in ['S=−1','CD','S=+1']:
    pairs=[(A_,B_) for A_ in up for B_ in lo if ('S=−1' if S[A_,B_]<0 else ('CD' if (A_^B_)==8 else 'S=+1'))==o]
    res=np.zeros((len(pairs),len(ts),3))
    for i,(A_,B_) in enumerate(pairs):
        C1=col1_at(A_,ts); W=WK[kfor(B_)]
        for j in range(len(ts)):
            for l,s in enumerate([1.45,1.55,1.65]):
                w=W@R(s)@W@C1[j]; P=np.zeros_like(w); P[[0,B_]]=w[[0,B_]]; Q=w-P; res[i,j,l]=4*np.real(P.conj()@Cb@Q)
    p(f"  {o}: "+"; ".join(f"t₁ {t:.2f}: {np.median(res[:,j,:]):+.4f} (<0 {np.mean(res[:,j,:]<0):.2f})" for j,t in enumerate(ts)))
open(os.path.join(MYDIR,'k_rest_c_out.txt'),'w').write("\n".join(lines)+"\n")
p("\nGespiegelte Läufe haben t₁ ≈ 1,01 und kürzere Drehung s (Quartile 0,64 / 0,75 / 1,19; Original 1,52 / 1,59 / 1,64, Saat 534). X₁ über s:")
ss=[0.4,0.6,0.75,0.9,1.0,1.2,1.4,1.55,1.7,2.0]
for t1 in [1.0,2.42]:
    for o in ['S=−1','CD','S=+1']:
        pairs=[(A_,B_) for A_ in up for B_ in lo if ('S=−1' if S[A_,B_]<0 else ('CD' if (A_^B_)==8 else 'S=+1'))==o]
        row=[]
        for s in ss:
            x=[]
            for A_,B_ in pairs:
                c1=col1_at(A_,np.array([t1]))[0]; W=WK[kfor(B_)]; w=W@R(s)@W@c1
                P=np.zeros_like(w); P[[0,B_]]=w[[0,B_]]; Q=w-P; x.append(4*np.real(P.conj()@Cb@Q))
            row.append(f"s {s:.2f}: {np.median(x):+.4f}")
        p(f"  t₁ {t1:.2f} {o:5s}: "+"; ".join(row))
open(os.path.join(MYDIR,'k_rest_c_out.txt'),'w').write("\n".join(lines)+"\n")
