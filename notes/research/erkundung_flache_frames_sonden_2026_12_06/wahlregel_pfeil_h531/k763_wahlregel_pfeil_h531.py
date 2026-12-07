# H531 (Vorab_H531.md): Hält die Wahlregel unter den Drehungen e0 -> e_k den Zeitpfeil im OP5-Sonden-Lauf? Saat 531 (blind), Kontrolle Zufallswahl.
import os, json, numpy as np
_me=os.path.abspath(__file__); HERE=os.path.dirname(_me)
k762=os.path.join(os.path.dirname(HERE),'tunnel_e8_h530','k762_tunnel_e8_h530.py')
src=open(k762).read().split('p("")\np("=== Teil A')[0]
__file__=k762; exec(src); __file__=_me
lines.clear()
Id=np.eye(16)
OPTS=[("0",Id)]+[(f"W{k}",W[k]) for k in range(1,16)]
def hits_of(seed,Cm,up,dn):
    rng=np.random.default_rng(seed)
    draws=[(A,B,rng.uniform(0,np.pi/2),rng.uniform(0,2*np.pi)) for A in up for B in dn for _ in range(400)]
    M0=1j*S/np.sqrt(15); out=[]
    for A,B,th,ph in draws:
        u=np.zeros((16,2),complex); u[A,0]=1; u[B,1]=np.cos(th); u[e8,1]=np.exp(1j*ph)*np.sin(th)
        if crit(*jets(M0,Cm,u))[0]: out.append(u)
    return out
def run_random(L,u,Delta,rng):
    tk=[T0_+n*Delta for n in range(1,100) if T0_+n*Delta<T1_]
    marks=[0]+[ti(t) for t in tk]+[len(grid)-1]
    J,E=L.J_many(u[None],marks[0],marks[1]); z=zero_time(J[0],marks[0])
    if z is not None: return z
    u=E[0]
    for n in range(1,len(marks)-1):
        K=OPTS[rng.integers(16)][1]; J,E=L.J_many((K@u)[None],marks[n],marks[n+1]); z=zero_time(J[0],marks[n])
        if z is not None: return z
        u=E[0]
    return T1_
def anteil(ts): return float((np.array(ts)>=T1_-1e-9).mean())
from collections import Counter
L=Lauf(S,Cp)
H=hits_of(531,Cp,plus,minus)
b=[run(L,u,[("0",Id)],np.pi/2)[0] for u in H]
p(f"Saat 531: {len(H)} Treffer; ohne Takt Median t₀ {np.median(b):.3f}, Anteil bis 8 {anteil(b):.3f}")
chk=np.array([t_zero(1j*S/np.sqrt(15),Cp,u)[0] for u in H[:30]]); p(f"Kontrolle Propagator gegen direkte Integration (30): max |Δt₀| {np.abs(chk-np.array(b[:30])).max():.1e}")
res={}
for D,nm in ((np.pi/2,"π/2"),(np.pi/4,"π/4")):
    out=[run(L,u,OPTS,D) for u in H]; t=[o[0] for o in out]; c=Counter(sum([o[1] for o in out],[]))
    rng=np.random.default_rng(531); tr=[run_random(L,u,D,rng) for u in H for _ in range(20)]
    res[nm]=(anteil(t),anteil(tr),float(np.median(t)),float(np.median(tr)))
    p(f"Δ = {nm}: Regel Anteil bis 8 {anteil(t):.3f} (Median t₀ {np.median(t):.3f}); Zufallswahl Anteil {anteil(tr):.3f} (Median {np.median(tr):.3f}); Wahlen {dict(c.most_common(8))}")
AR,AZ=res["π/2"][0],res["π/2"][1]
K1=AR>=0.30; K2=AR>=3*AZ and AR-AZ>=0.20; K3=res["π/4"][0]>=0.30
p(f"K1 (A_Regel ≥ 0,30): {K1} | K2 (≥ 3·A_Zufall und +0,20): {K2} | K3 (Δ = π/4 ≥ 0,30): {K3}")
v='trägt' if K1 and K2 and K3 else ('trägt teilweise' if K1 and (K2 or K3) else 'widerlegt')
p(f"Urteil nach Vorab-Regel: {v}")
p("")
p("Nebenbefunde (nicht im Urteil):")
t=[run(L,u,OPTS,np.pi/2,"min")[0] for u in H]; p(f"  Nebenregel 'größtes Minimum', Δ = π/2: Anteil {anteil(t):.3f}")
O7=[("0",Id)]+[(f"W{k}",W[k]) for k in range(9,16)]
t=[run(L,u,O7,np.pi/2)[0] for u in H]; p(f"  nur W9…W15 (+ kein Takt), Δ = π/2: Anteil {anteil(t):.3f}")
H514=hits_of(514,Cp,plus,minus); t=[run(L,u,OPTS,np.pi/2)[0] for u in H514]; p(f"  Saat 514 ({len(H514)} Treffer, Vergleich H530): Anteil {anteil(t):.3f}")
LT=Lauf(S,-Cp); HT=hits_of(531,-Cp,minus,plus)
t=[run(LT,u,OPTS,np.pi/4)[0] for u in HT]; rng=np.random.default_rng(531); tr=[run_random(LT,u,np.pi/4,rng) for u in HT for _ in range(20)]
p(f"  T-Lesart (Saat 531, {len(HT)} Treffer), Δ = π/4: Regel {anteil(t):.3f}, Zufall {anteil(tr):.3f}")
u0=H[0]; t0,w0=run(L,u0,OPTS,np.pi/2)
_,E=L.J_many(u0[None],0,ti(T0_+np.pi/2))
json.dump({'u0re':u0.real.tolist(),'u0im':u0.imag.tolist(),'wahlen':w0,'t0':t0,'S':S.astype(int).tolist(),'res':res},open(os.path.join(HERE,'k763_daten.json'),'w'),indent=1)
p(f"Für die Gegenprobe: Treffer 0 (Saat 531): Wahlen {w0}, t₀ {t0:.6f}")
# längeres Fenster bis 16
T1_=16.0; grid=np.concatenate([np.arange(T0_,T1_,DT),[T1_]])
L16=Lauf(S,Cp)
t=[run(L16,u,OPTS,np.pi/2)[0] for u in H]; p(f"  Fenster bis 16, Δ = π/2: Regel Anteil bis 16 {anteil(t):.3f}, Median t₀ {np.median(t):.3f}")
open(os.path.join(HERE,'k763_out.txt'),'w').write("\n".join(lines)+"\n")
