# Punkt 69 (Erkundung, ohne Vorab-Notiz, nach H530): Warum hält die Teildrehung R8(α) = exp(α X8) bei α ≈ π/4 den OP5-Lauf?
import os, numpy as np
from scipy.linalg import expm
_me=os.path.abspath(__file__); HERE=os.path.dirname(_me)
k762=os.path.join(os.path.dirname(HERE),'tunnel_e8_h530','k762_tunnel_e8_h530.py')
src=open(k762).read().split('p("")\np("=== Teil A')[0]
__file__=k762; exec(src); __file__=_me
lines.clear()
Id=np.eye(16); X8=Xk(8)
def R(a): return expm(a*X8)
# 1. Kopplung der Kern-Richtungen an die Sonden
up=[i for i in range(16) if tau[i]==1]; dn=[i for i in range(16) if tau[i]==-1]
p("1. Zeilen von S: e0 zu oben", set(S[e0,up].astype(int)), "unten", set(S[e0,dn].astype(int)), "; e8 zu oben", set(S[e8,up].astype(int)), "unten", set(S[e8,dn].astype(int)), "; S[e0,e8] =", int(S[e0,e8]))
dp=(np.eye(16)[e8]-np.eye(16)[e0])/np.sqrt(2); dm=(np.eye(16)[e8]+np.eye(16)[e0])/np.sqrt(2)
p("   d₊ = (e8 − e0)/√2 koppelt an oben", np.round(set((dp@S)[up]).pop(),6) if len(set(np.round((dp@S)[up],9)))==1 else np.round((dp@S)[up],3), "unten", np.round((dp@S)[dn],3).tolist())
p("   d₋ = (e8 + e0)/√2 koppelt an oben", np.round((dm@S)[up],3).tolist(), "unten", np.round((dm@S)[dn],3).tolist())
p("   R8(π/4): e8 ↦", np.round(R(np.pi/4)@np.eye(16)[e8],4)[[e0,e8]].tolist(), " e0 ↦", np.round(R(np.pi/4)@np.eye(16)[e0],4)[[e0,e8]].tolist(), "(Komponenten e0, e8)")
# 2. Kern-Lage am ersten Takt und bester Winkel je Lauf
hits=setup(Cp,plus,minus); L=Lauf(S,Cp); tk1=ti(T0_+np.pi/2)
_,E=L.J_many(np.array(hits),0,tk1)
w0=(np.abs(E[:,e0,:])**2).sum(1); w8=(np.abs(E[:,e8,:])**2).sum(1)
p(f"2. Am ersten Takt (t = {T0_+np.pi/2:.3f}): Gewicht e0 Median {np.median(w0):.4f}, e8 Median {np.median(w8):.4f}, Kern gesamt {np.median(w0+w8):.4f}")
als=np.linspace(-np.pi/2,np.pi/2,181)
def Pplus(u,a):
    v=R(a)@u; c=v[[e0,e8],:]; return float((np.abs(dp[[e0,e8]]@c)**2).sum())
best_t=[];best_P=[];t_at=[]
for u0,u in zip(hits,E):
    t=np.array([run(L,u0,[("0",Id),("R",R(a))],np.pi/2)[0] if False else 0 for a in []])
for i,(u0,u) in enumerate(zip(hits,E)):
    P=np.array([Pplus(u,a) for a in als]); best_P.append(als[P.argmax()])
# t0 als Funktion von α (grob, 37 Werte) mit fester Wahl R(α) am ersten Takt, danach kein Takt
ag=np.linspace(-np.pi/2,np.pi/2,37); T=np.zeros((len(hits),len(ag)))
for j,a in enumerate(ag):
    Ra=R(a)
    for i,u0 in enumerate(hits): T[i,j]=run(L,u0,[("R",Ra)],1e9 if False else np.pi/2)[0]
p("   t₀ mit Takt R8(α) an jedem Takt, Median über Läufe je α:", [(round(a/np.pi,3),round(float(np.median(T[:,j])),2),round(float((T[:,j]>=T1_-1e-9).mean()),2)) for j,a in enumerate(ag)])
bestP=np.array(best_P)
p(f"   α mit größtem Gewicht auf d₊ nach dem Takt: Median {np.median(bestP)/np.pi:.3f}π, Spanne 10–90 % {np.percentile(bestP,10)/np.pi:.3f}π – {np.percentile(bestP,90)/np.pi:.3f}π")
p(f"   Anteil des Kerns auf d₊ vor dem Takt (α = 0): Median {np.median([Pplus(u,0) for u in E])/np.median(w0+w8):.3f} relativ zum Kern")
# 3. Kern-Anteil schon am Start in d₊ bzw. d₋ (Klasse B mit Kern-Richtung d statt e8), ohne Takt
rng=np.random.default_rng(514)
draws=[(A,B,rng.uniform(0,np.pi/2),rng.uniform(0,2*np.pi)) for A in plus for B in minus for _ in range(400)]
M0=1j*S/np.sqrt(15)
for nm,d in (("e8",np.eye(16)[e8]),("d₊ = (e8 − e0)/√2",dp),("d₋ = (e8 + e0)/√2",dm),("e0",np.eye(16)[e0])):
    us=[]
    for A,B,th,ph in draws:
        u=np.zeros((16,2),complex); u[A,0]=1; u[B,1]=np.cos(th); u[:,1]+=np.exp(1j*ph)*np.sin(th)*d
        if crit(*jets(M0,Cp,u))[0]: us.append(u)
    t=np.array([run(L,u,[("0",Id)],np.pi/2)[0] for u in us]) if us else np.array([])
    p(f"3. Start mit Kern-Anteil auf {nm}: {len(us)} Treffer" + (f", Median t₀ {np.median(t):.3f}, J > 0 bis 8: {(t>=T1_-1e-9).mean():.3f}" if len(us) else ""))
# 4. T-Lesart: gleiche Kopplung, Rollen getauscht
LT=Lauf(S,-Cp); hT=setup(-Cp,minus,plus)
for a,nm in ((np.pi/4,"π/4"),(-np.pi/4,"−π/4"),(np.pi/2,"π/2")):
    t=np.array([run(LT,u,[("R",R(a))],np.pi/4)[0] for u in hT])
    p(f"4. T-Lesart (Δ = π/4, Takt R8({nm}) an jedem Takt): Median t₀ {np.median(t):.3f}, bis 8: {(t>=T1_-1e-9).mean():.3f}")
open(os.path.join(HERE,'k_teildrehung45_out.txt'),'w').write("\n".join(lines)+"\n")
