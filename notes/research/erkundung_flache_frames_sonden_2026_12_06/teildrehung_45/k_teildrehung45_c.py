# Punkt 69, Teil c: ein einzelner Takt R8(α) am ersten Takt (t = ½ + π/2), danach kein Takt; bester Winkel je Lauf; Wahlregel (0 oder R) zum Vergleich.
import os, numpy as np
from scipy.linalg import expm
_me=os.path.abspath(__file__); HERE=os.path.dirname(_me)
k762=os.path.join(os.path.dirname(HERE),'tunnel_e8_h530','k762_tunnel_e8_h530.py')
src=open(k762).read().split('p("")\np("=== Teil A')[0]
__file__=k762; exec(src); __file__=_me
lines.clear()
Id=np.eye(16); X8=Xk(8); R=lambda a: expm(a*X8)
hits=setup(Cp,plus,minus); L=Lauf(S,Cp); tk1=ti(T0_+np.pi/2); end=len(grid)-1
_,E=L.J_many(np.array(hits),0,tk1)
dp=(np.eye(16)[e8]-np.eye(16)[e0])/np.sqrt(2)
ag=np.linspace(0,np.pi/2,73)
T=np.zeros((len(hits),len(ag)))
for j,a in enumerate(ag):
    J,_=L.J_many(np.einsum('ij,ojk->oik',R(a),E),tk1,end)
    for i in range(len(hits)):
        z=zero_time(J[i],tk1); T[i,j]=T1_ if z is None else z
p("Einzeltakt R8(α) bei t = ½ + π/2: (α/π, Median t₀, Anteil bis 8)")
p("  ",[(round(a/np.pi,4),round(float(np.median(T[:,j])),2),round(float((T[:,j]>=T1_-1e-9).mean()),2)) for j,a in enumerate(ag) if j%3==0])
fr=(T>=T1_-1e-9).mean(0); jm=int(fr.argmax())
p(f"  größter Anteil bis 8: {fr.max():.3f} bei α = {ag[jm]/np.pi:.4f}π; Fenster (Anteil ≥ ½ des Maximums): {ag[fr>=fr.max()/2].min()/np.pi:.4f}π – {ag[fr>=fr.max()/2].max()/np.pi:.4f}π")
# bester Winkel je Lauf (längstes t0; bei mehreren bis 8 die Mitte des Bereichs)
opt=[]
for i in range(len(hits)):
    m=T[i].max(); idx=np.nonzero(T[i]>=m-1e-9)[0]; opt.append(ag[idx].mean())
opt=np.array(opt)
# Vorhersage: Winkel, bei dem die Kopplung des Kerns an die untere Hälfte am Takt verschwindet (Gewicht auf d- minimal)
dm=(np.eye(16)[e8]+np.eye(16)[e0])/np.sqrt(2)
pred=[]
for u in E:
    P=[float((np.abs(dm@(R(a)@u))**2).sum()) for a in ag]; pred.append(ag[int(np.argmin(P))])
pred=np.array(pred)
p(f"  bester Winkel je Lauf: Median {np.median(opt)/np.pi:.4f}π (10–90 %: {np.percentile(opt,10)/np.pi:.3f}π – {np.percentile(opt,90)/np.pi:.3f}π)")
p(f"  Winkel mit kleinstem Gewicht auf d₋ (Kopplung nur nach oben): Median {np.median(pred)/np.pi:.4f}π; Korrelation mit bestem Winkel {np.corrcoef(opt,pred)[0,1]:.3f}")
# Gewicht auf d- nach dem Takt gegen Erfolg
succ=T[:,jm]>=T1_-1e-9; Pm=np.array([float((np.abs(dm@(R(ag[jm])@u))**2).sum()) for u in E]); Pk=np.array([float((np.abs(u[[e0,e8]])**2).sum()) for u in E])
p(f"  bei α = {ag[jm]/np.pi:.4f}π: relatives Gewicht auf d₋ (Anteil am Kern) Median bei Erfolg {np.median(Pm[succ]/Pk[succ]):.3f}, ohne Erfolg {np.median(Pm[~succ]/Pk[~succ]):.3f}")
open(os.path.join(HERE,'k_teildrehung45_c_out.txt'),'w').write("\n".join(lines)+"\n")
