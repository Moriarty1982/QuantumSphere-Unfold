# H533 (Vorab_H533.md): Hält eine lokale Regel ohne Vorausschau (R1: schwerste untere Sonde in den Kern drehen) den Zeitpfeil im OP5-Sonden-Lauf? Saat 533.
import os, json, numpy as np
from collections import Counter
_me=os.path.abspath(__file__); HERE=os.path.dirname(_me)
k763=os.path.join(os.path.dirname(HERE),'wahlregel_pfeil_h531','k763_wahlregel_pfeil_h531.py')
src=open(k763).read().split('from collections import Counter')[0]
k762=os.path.join(os.path.dirname(HERE),'tunnel_e8_h530','k762_tunnel_e8_h530.py')
__file__=k763; exec(src); __file__=_me; HERE=os.path.dirname(_me)
lines.clear()
SEED=533
M0=1j*S/np.sqrt(15)
I0=idx[0]; assert I0==e0 and idx[8]==e8
LOW=list(range(9,16)); UP=list(range(1,8))
def w(u): return (np.abs(u)**2).sum(1)
def Jof(u,Cm): return float(np.einsum('ik,ij,jk->',u.conj(),Cm,u).real)
def dJ(u,Cm): return float(np.einsum('ik,ij,jk->',u.conj(),1j*(M0@Cm-Cm@M0),u).real)
# Regeln: choose(u,Cm,rng) -> Name der Option
D=dict(OPTS)
def R1(u,Cm,rng,ks=LOW):
    ww=w(u); k=max(ks,key=lambda k:(ww[idx[k]],-k)); return f"W{k}"
def R1b(u,Cm,rng,ks=LOW):
    ww=w(u); k=max(ks,key=lambda k:(ww[idx[k]],-k)); return f"W{k}" if ww[idx[k]]>ww[I0] else "0"
def R2(u,Cm,rng):
    best=None
    for nm,K in OPTS:
        v=Jof(K@u,Cm)
        if best is None or v>best[0]+1e-12: best=(v,nm)
    return best[1]
def R3(u,Cm,rng):
    best=None
    for nm,K in OPTS:
        v=dJ(K@u,Cm)
        if best is None or v>best[0]+1e-12: best=(v,nm)
    return best[1]
def R4(u,Cm,rng): return f"W{rng.choice(LOW)}"
def run_rule(L,u,Delta,rule,rng=None):
    tk=[T0_+n*Delta for n in range(1,100) if T0_+n*Delta<T1_]
    marks=[0]+[ti(t) for t in tk]+[len(grid)-1]
    J,E=L.J_many(u[None],marks[0],marks[1]); z=zero_time(J[0],marks[0])
    if z is not None: return z,[]
    u=E[0]; wahl=[]
    for n in range(1,len(marks)-1):
        nm=rule(u,L.C,rng); wahl.append(nm); K=D[nm]
        J,E=L.J_many((K@u)[None],marks[n],marks[n+1]); z=zero_time(J[0],marks[n])
        if z is not None: return z,wahl
        u=E[0]
    return T1_,wahl
L=Lauf(S,Cp)
H=hits_of(SEED,Cp,plus,minus)
b=[run(L,u,[("0",Id)],np.pi/2)[0] for u in H]
p(f"Saat {SEED}: {len(H)} Treffer; ohne Takt Median t₀ {np.median(b):.3f}, Anteil bis 8 {anteil(b):.3f}")
chk=np.array([t_zero(M0,Cp,u)[0] for u in H[:30]]); p(f"Kontrolle Propagator gegen direkte Integration (30): max |Δt₀| {np.abs(chk-np.array(b[:30])).max():.1e}")
# Kontrolle Sprungformel
rng=np.random.default_rng(1); err=0
for _ in range(50):
    u=rng.normal(size=(16,2))+1j*rng.normal(size=(16,2)); ww=w(u)
    for k in range(1,16):
        if k==8: continue
        pred=(ww[idx[k]]-ww[I0])/4*(1 if tau[idx[k]]<0 else -1)
        err=max(err,abs(Jof(W[k]@u,Cp)-Jof(u,Cp)-pred))
p(f"Kontrolle Sprungformel ΔJ = ±(w_k − w₀)/4: max Fehler {err:.1e}")
res={}
for Dl,nm in ((np.pi/2,"π/2"),(np.pi/4,"π/4")):
    o1=[run_rule(L,u,Dl,R1) for u in H]; t1=[o[0] for o in o1]; c=Counter(sum([o[1] for o in o1],[]))
    tw=[run(L,u,OPTS,Dl)[0] for u in H]
    rr=np.random.default_rng(SEED); tz=[run_random(L,u,Dl,rr) for u in H for _ in range(20)]
    res[nm]=dict(R1=anteil(t1),Wahl=anteil(tw),Zufall=anteil(tz),medR1=float(np.median(t1)))
    p(f"Δ = {nm}: R1 Anteil bis 8 {anteil(t1):.3f} (Median t₀ {np.median(t1):.3f}); Wahlregel {anteil(tw):.3f}; Zufall {anteil(tz):.3f}; Takte R1 {dict(c.most_common(7))}")
r=res["π/2"]
K1=r["R1"]>=0.30; K2=r["R1"]>=0.5*r["Wahl"] and r["R1"]>=3*r["Zufall"]; K3=res["π/4"]["R1"]>=0.30
p(f"K1 (A_R1 ≥ 0,30): {K1} | K2 (≥ 0,5·A_Wahl und ≥ 3·A_Zufall): {K2} | K3 (Δ = π/4 ≥ 0,30): {K3}")
v='trägt' if K1 and K2 and K3 else ('trägt teilweise' if K1 and (K2 or K3) else 'widerlegt')
p(f"Urteil nach Vorab-Regel: {v}")
p("")
p("Nebenregeln (nicht im Urteil):")
for Dl,nm in ((np.pi/2,"π/2"),(np.pi/4,"π/4")):
    for rn,rule in (("R1b",R1b),("R2 größter Sprung",R2),("R3 größte Steigung",R3)):
        o=[run_rule(L,u,Dl,rule) for u in H]; t=[x[0] for x in o]; c=Counter(sum([x[1] for x in o],[]))
        p(f"  Δ = {nm}, {rn}: Anteil {anteil(t):.3f} (Median t₀ {np.median(t):.3f}); Takte {dict(c.most_common(5))}")
    rr=np.random.default_rng(SEED); t=[run_rule(L,u,Dl,R4,rr)[0] for u in H for _ in range(20)]
    p(f"  Δ = {nm}, R4 zufällige untere Sonde: Anteil {anteil(t):.3f} (Median t₀ {np.median(t):.3f})")
LT=Lauf(S,-Cp); HT=hits_of(SEED,-Cp,minus,plus)
RT=lambda u,Cm,rng: R1(u,Cm,rng,ks=UP)
t=[run_rule(LT,u,np.pi/4,RT)[0] for u in HT]; t_=[run_rule(LT,u,np.pi/4,R1)[0] for u in HT]
p(f"  T-Lesart (Saat {SEED}, {len(HT)} Treffer), Δ = π/4: R1 gespiegelt (obere Sonde) {anteil(t):.3f}; R1 ungespiegelt (untere) {anteil(t_):.3f}")
u0=H[0]; t0,w0=run_rule(L,u0,np.pi/2,R1)
json.dump({'u0re':u0.real.tolist(),'u0im':u0.imag.tolist(),'wahlen':w0,'t0':t0,'res':res},open(os.path.join(HERE,'k765_daten.json'),'w'),indent=1)
p(f"Für die Gegenprobe: Treffer 0 (Saat {SEED}), R1, Δ = π/2: Takte {w0}, t₀ {t0:.6f}")
T1_=16.0; grid=np.concatenate([np.arange(T0_,T1_,DT),[T1_]])
L16=Lauf(S,Cp)
t=[run_rule(L16,u,np.pi/2,R1)[0] for u in H]; p(f"  Fenster bis 16, Δ = π/2: R1 Anteil bis 16 {anteil(t):.3f}, Median t₀ {np.median(t):.3f}")
open(os.path.join(HERE,'k765_out.txt'),'w').write("\n".join(lines)+"\n")
