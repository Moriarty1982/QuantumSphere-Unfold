# H513 (Vorab_H513.md, Commit 96d6527): Erreicht der OP5-Lauf mit gekoppeltem Kern die Laufzeit des Originals, wenn der Kern einen Anteil von einer Sonde übernimmt?
# Nutzt Aufbau und Funktionen aus k743 (H512). Aufruf: python3 k744_kern_anteil_sonde_h513.py [Ausgabeordner]
import os, sys
import numpy as np
_me=os.path.abspath(__file__); OUT0 = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(_me)
k743=os.path.join(os.path.dirname(os.path.dirname(_me)),'kern_dritte_mode_h512','k743_kern_dritte_mode_h512.py')
src=open(k743).read().split('# K0: Original')[0]
__file__=k743; exec(src); __file__=_me; OUT=OUT0
lines.clear()
def p(*a): s=" ".join(str(x) for x in a); print(s); lines.append(s)
Kp=core[1]
p("H513 / k744. Kern-Sonden: K =",probes[K],", K' =",probes[Kp])
# K0
C3=np.diag([1,-1,0])/4; sy=np.array([[0,-1j],[1j,0]]); M3=np.zeros((3,3),complex); M3[:2,:2]=sy
u3=np.zeros((3,2),complex); u3[:,0]=np.array([2,-1+1j,0])/np.sqrt(6); u3[2,1]=1
t0orig=t_zero(M3,C3,u3)[0]; p(f"K0: t₀(Orig) = {t0orig:.4f}")
rng=np.random.default_rng(512)
d512=[(A,B,rng.uniform(0,np.pi/4),rng.uniform(0,2*np.pi)) for A in plus for B in minus for _ in range(400)]
def uB(A,B,th,phi,k=K):
    u=np.zeros((16,2),complex); u[A,0]=1; u[B,1]=np.cos(th); u[k,1]=np.exp(1j*phi)*np.sin(th); return u
hb=[i for i,d in enumerate(d512) if crit(*jets(Ms["T"],Cp,uB(d[0],d[1],2*d[2],d[3])))[0]]
p(f"K0: Klasse B (H512, K = (0,+)), (T): {len(hb)} Treffer (Soll 77)")
p("")
rng=np.random.default_rng(513)
draws=[]
for A in plus:
    for B in minus:
        for _ in range(400):
            al=rng.uniform(0,np.pi/4); th=rng.uniform(al,np.pi/2); draws.append((A,B,al,th,rng.uniform(0,2*np.pi),rng.uniform(0,2*np.pi)))
def uBp(A,B,al,th,psi,phi):
    u=np.zeros((16,2),complex); u[A,0]=np.cos(al); u[Kp,0]=np.exp(1j*psi)*np.sin(al); u[B,1]=np.cos(th); u[K,1]=np.exp(1j*phi)*np.sin(th); return u
hits={nm:[i for i,d in enumerate(draws) if crit(*jets(M,Cp,uBp(*d)))[0]] for nm,M in Ms.items()}
for nm in Ms: p(f"Klasse B', M = ({nm}): Treffer {len(hits[nm])}/{len(draws)} = {len(hits[nm])/len(draws):.4f}")
pT=len(hits["T"])/len(draws); pT0=len(hits["T0"])/len(draws)
K1=pT>=0.01; p(f"K1: p_T = {pT:.4f} (≥ 0,01) ⇒ {'erfüllt' if K1 else 'nicht erfüllt'}")
t0=np.array([t_zero(Ms["T"],Cp,uBp(*draws[i]))[0] for i in hits["T"]])
med=np.median(t0) if len(t0) else float('nan')
K2=bool(len(t0)) and med>=t0orig
if len(t0): p(f"K2: Median t₀ = {med:.4f} (10/90 % {np.percentile(t0,10):.3f}/{np.percentile(t0,90):.3f}, max {t0.max():.3f}, Anteil t₀ = 8: {(t0>=T1_-1e-9).mean():.3f}) gegen {t0orig:.4f} ⇒ {'erfüllt' if K2 else 'nicht erfüllt'}")
else: p("K2: keine Treffer ⇒ nicht erfüllt")
K3=pT0<=0.1*pT and pT>0
p(f"K3: p_T0 = {pT0:.4f} gegen 0,1·p_T = {0.1*pT:.4f} ⇒ {'erfüllt' if K3 else 'nicht erfüllt'}")
verdict="trägt" if (K1 and K2 and K3) else ("trägt teilweise" if (K1 and (K2!=K3)) else "widerlegt")
p(f"Urteil nach Vorab-Regel: K1 {K1}, K2 {K2}, K3 {K3} ⇒ {verdict}")
p("")
p("Nebenbefunde:")
if hits["T"]:
    al=np.array([draws[i][2] for i in hits["T"]]); th=np.array([draws[i][3] for i in hits["T"]])
    for lo,hi in ((0,np.pi/16),(np.pi/16,np.pi/8),(np.pi/8,np.pi/4)):
        m=(al>=lo)&(al<hi)
        if m.any(): p(f"  α in [{np.degrees(lo):.1f}°, {np.degrees(hi):.1f}°): Treffer {m.sum()}, Median t₀ {np.median(t0[m]):.3f}")
    p(f"  θ − α der Treffer: Median {np.degrees(np.median(th-al)):.1f}°; J(½) Median {np.median((np.cos(al)**2-np.cos(th)**2)/4):.4f}")
    best=hits["T"][int(np.argmax(t0))]; p("  längster Treffer: Ziehung",best,"(A,B,α,θ,ψ,φ) =",tuple(round(float(x),6) if isinstance(x,float) else x for x in draws[best]),f"t₀ = {t0.max():.4f}")
    first=hits["T"][0]; p("  erster Treffer (für Gegenprobe): Ziehung",first,"=",tuple(repr(x) for x in draws[first]),"jets",tuple(round(float(x),8) for x in jets(Ms['T'],Cp,uBp(*draws[first]))),f"t₀ {t_zero(Ms['T'],Cp,uBp(*draws[first]))[0]:.6f}")
if hits["G"]:
    tg=np.array([t_zero(Ms["G"],Cp,uBp(*draws[i]))[0] for i in hits["G"][:400]]); p(f"  (G): Median t₀ der ersten {len(tg)} Treffer {np.median(tg):.4f}")
hk=[i for i,d in enumerate(d512) if crit(*jets(Ms["T"],Cp,uB(d[0],d[1],2*d[2],d[3],k=Kp)))[0]]
s=f"  Klasse B mit K = (4,+), (T): {len(hk)} Treffer"
if hk: s+=f", Median t₀ {np.median([t_zero(Ms['T'],Cp,uB(d512[i][0],d512[i][1],2*d512[i][2],d512[i][3],k=Kp))[0] for i in hk]):.4f}"
p(s)
open(os.path.join(OUT,'k744_out.txt'),'w').write("\n".join(lines)+"\n")
