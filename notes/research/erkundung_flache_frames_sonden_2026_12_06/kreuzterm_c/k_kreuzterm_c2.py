# Teil 2: auch vor dem ersten Takt (t = ½ … 2,07, C/t³ bis 2) Ordnung 0 bzw. 1 statt exakt. Wie gut bleibt die Stufen-Zuordnung?
import os, numpy as np
MYDIR=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(MYDIR,'k_kreuzterm_c.py')).read().split('idxk={')[0]
exec(src); lines.clear()
SGp=np.linspace(0,D,301); TABp=[Ivals(T0_,s) for s in SGp]
def pre(u,order):
    I0,Ic,Is=TABp[-1]; d=-1j*(Cb*I0+Bt*Ic+Dt*Is)
    z0=R(D)@u; z1=R(D)@(d@u) if order==1 else 0*z0
    return z0,z1
idxk={k:int(np.argmax(P[k])) for k in range(16)}
rows=[]
for k in range(9,16):
    Wm=Wk(k)
    for i in hits:
        A_,B_,th,ph=draws[i]; u=uB(A_,B_,th,ph,e8)
        sb=int(S[idxk[k],B_]) if B_!=idxk[k] else 0
        t_ex=t0_kicked(u,Wm,D)
        z0,z1=pre(u,0); t_00=tzero(*path(Wm@z0,Wm,0))
        z0,z1=pre(u,1); u1=Wm@(z0+z1); t_11=tzero(*path(u1,Wm,1))
        rows.append((k,sb,t_ex,t_00,t_11))
r=np.array(rows)
p(f"Teil 2 (auch vor dem ersten Takt genähert), 7 × {len(hits)} Läufe, Stufe = t₀ > 6:")
for lab,c in (("Ordnung 0 überall (Punkt-70-Modell)",3),("Ordnung 1 überall",4)):
    same=np.mean((r[:,c]>6)==(r[:,2]>6))
    p(f"  {lab}: Stufen-Zuordnung gleich wie exakt {same:.3f}; |Δt₀| Median {np.median(abs(r[:,c]-r[:,2])):.3f}")
    for sb in (-1,1):
        m=r[:,1]==sb; p(f"     S_B = {sb:+d}: Anteil obere Stufe exakt {np.mean(r[m,2]>6):.3f}, Modell {np.mean(r[m,c]>6):.3f}")
open(os.path.join(MYDIR,'k_kreuzterm_c2_out.txt'),'w').write("\n".join(lines)+"\n")
