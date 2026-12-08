# Erkundung (nach v5-r46, Punkt 91): Übertragung des Startvorzeichens über zwei Takte.
# Bei festen Takt-Zeiten ist alles linear: Spalte 2 = cosθ e_B + sinθ e^{iφ} e₈ ⇒ w = cosθ a + sinθ e^{iφ} b, a = M e_B, b = M e₈, M = W_B R(s) W_B U(t₁).
# X₂ = w†Kw mit K = 2(Π C̄ Π̄ + Π̄ C̄ Π) ⇒ X₂ = cos²θ X_aa + sin²θ X_bb + 2 sinθ cosθ Re(e^{iφ} κ), κ = a†K b.
import os, numpy as np
_ME_U=os.path.abspath(__file__)
base=os.path.join(os.path.dirname(os.path.dirname(_ME_U)),'gegenprobe_phase','k_phase.py')
src=open(base).read().rsplit('if __name__=="__main__":',1)[0]
__file__=base; exec(src); __file__=_ME_U; _me=_ME_U; MYDIR=os.path.dirname(_ME_U); lines.clear()
Cb=(Cp-A0@Cp@A0)/2; I16=np.eye(16); R=lambda x: np.cos(x)*I16+np.sin(x)*A0
def orbit(A_,B_): return 'S=−1' if S[A_,B_]<0 else ('CD' if (A_^B_)==8 else 'S=+1')
def evolve_cols(V,t0,t1):
    fC,_=make(Cp); n=V.shape[1]; out=[]
    for j in range(0,n,2):
        blk=V[:,j:j+2]
        if blk.shape[1]<2: blk=np.hstack([blk,np.zeros((16,1))])
        sol=solve_ivp(fC,(t0,t1),blk.astype(complex).ravel(),rtol=1e-11,atol=1e-13,method="DOP853")
        out.append(sol.y[:,-1].reshape(16,2))
    return np.hstack(out)[:,:n]
rows=[]
for sd in [534,535,536]:
    for u in hitsC(sd,Cp):
        A_,B_=AB(u)
        fC,evC=make(Cp); sol=solve_ivp(fC,(T0_,32.0),u.ravel(),events=evC,rtol=1e-10,atol=1e-12,method="DOP853")
        t1=float(sol.t_events[0][0]); u1=sol.y_events[0][0].reshape(16,2)
        k=max(ALL,key=lambda q:(JC(WK[q]@u1,Cp),-q)); kb=POS[k]
        if kb!=B_: continue
        v=WK[k]@u1; s=next_zero(v)
        Pi=np.zeros((16,16)); Pi[0,0]=Pi[kb,kb]=1; K=2*(Pi@Cb@(I16-Pi)+(I16-Pi)@Cb@Pi)
        Ub=evolve_cols(np.stack([I16[:,B_],I16[:,8]],1),T0_,t1)   # U(t₁) e_B, U(t₁) e₈
        M=WK[k]@R(s)@WK[k]
        a=M@Ub[:,0]; b=M@Ub[:,1]
        th=np.arccos(np.clip(abs(u[B_,1]),0,1)); ph=np.angle(u[8,1]/u[B_,1])
        Xaa=np.real(a.conj()@K@a); Xbb=np.real(b.conj()@K@b); kap=a.conj()@K@b
        X2=np.cos(th)**2*Xaa+np.sin(th)**2*Xbb+2*np.sin(th)*np.cos(th)*np.real(np.exp(1j*ph)*kap)
        w=WK[k]@(np.cos(s)*v+np.sin(s)*(A0@v))
        X2dir=np.real(w[:,1].conj()@K@w[:,1])
        rows.append(dict(o=orbit(A_,B_),th=th,ph=ph,Xaa=Xaa,Xbb=Xbb,kap=kap,X2=X2,X2dir=X2dir,t1=t1,s=s))
p(f"Treffer mit Takt-Ebene = B: {len(rows)}; Zerlegung gegen direkt: max |X₂ − X₂(direkt)| = {max(abs(r['X2']-r['X2dir']) for r in rows):.1e}")
for o in ['S=−1','CD','S=+1','alle']:
    v=[r for r in rows if o=='alle' or r['o']==o]; g=lambda k: np.array([r[k] for r in v])
    kap=g('kap'); cross=2*np.sin(g('th'))*np.cos(g('th'))*np.real(np.exp(1j*g('ph'))*kap)
    p(f"{o:5s} (n = {len(v)}): sinθ Median {np.median(np.sin(g('th'))):.3f}; cos²θ·X_aa Median {np.median(np.cos(g('th'))**2*g('Xaa')):+.4f}; Kreuzterm Median {np.median(cross):+.4f} (< 0: {(cross<0).mean():.2f}); sin²θ·X_bb {np.median(np.sin(g('th'))**2*g('Xbb')):+.4f}")
    p(f"      κ: |κ| Median {np.median(abs(kap)):.4f}, arg κ / π Median {np.median(np.angle(kap)/np.pi):+.3f} (Quartile {np.percentile(np.angle(kap)/np.pi,25):+.3f} … {np.percentile(np.angle(kap)/np.pi,75):+.3f}); cos φ < 0: {(np.cos(g('ph'))<0).mean():.2f}; X₂ < 0: {(g('X2')<0).mean():.2f}")
open(os.path.join(MYDIR,'k_uebertrag_out.txt'),'w').write("\n".join(lines)+"\n")
# 2) Startphasen der Treffer und Bedingung für Kreuzterm < 0
ph=np.array([r['ph'] for r in rows]); ak=np.array([np.angle(r['kap']) for r in rows])
p(f"\nφ/π der Treffer: min {np.min(np.mod(ph,2*np.pi))/np.pi:.3f}, max {np.max(np.mod(ph,2*np.pi))/np.pi:.3f}; Kreuzterm < 0 ⇔ cos(φ + arg κ) < 0 ⇔ φ ∈ (½π − arg κ, 3/2π − arg κ) = ({0.5-np.median(ak)/np.pi:.3f}π, {1.5-np.median(ak)/np.pi:.3f}π)")
# 3) Unabhängigkeit von B bei festen Zeiten (Symmetrie: Spalte 2 hängt nur von B, t₁, s ab)
def coeffs(B_,t1,s):
    k=[q for q in ALL if POS[q]==B_][0]
    Pi=np.zeros((16,16)); Pi[0,0]=Pi[B_,B_]=1; K=2*(Pi@Cb@(I16-Pi)+(I16-Pi)@Cb@Pi)
    Ub=evolve_cols(np.stack([I16[:,B_],I16[:,8]],1),T0_,t1); M=WK[k]@R(s)@WK[k]
    a=M@Ub[:,0]; b=M@Ub[:,1]; return np.real(a.conj()@K@a), a.conj()@K@b
lo=[i for i in range(16) if tauv[i]<0]
C7=[coeffs(B_,2.42,1.59) for B_ in lo]
p(f"Bei t₁ = 2,42, s = 1,59 für alle sieben unteren B: X_aa = {[round(c[0],10) for c in C7]}; κ gleich: {np.allclose([c[1] for c in C7],C7[0][1],atol=1e-10)} (κ = {C7[0][1]:.6f})")
# 4) Karte über (t₁, s)
p("\nKarte (B = e₁): X_aa und arg κ/π über t₁ (Zeilen) und s (Spalten); Kreuzterm-Fenster für φ")
ss=[0.6,0.9,1.2,1.4,1.59,1.8,2.1]
p("  t₁ \\ s: "+"  ".join(f"{s:>12.2f}" for s in ss))
for t1 in [0.8,1.0,1.5,2.0,2.2,2.42,2.6,3.0]:
    row=[coeffs(1,t1,s) for s in ss]
    p(f"  {t1:4.2f}  : "+"  ".join(f"{c[0]:+.3f}/{np.angle(c[1])/np.pi:+.2f}" for c in row))
open(os.path.join(MYDIR,'k_uebertrag_out.txt'),'w').write("\n".join(lines)+"\n")
