# Erkundung (ohne Vorab-Notiz, nach Punkt 77): Warum springt der Anteil m > 0 nach Takt 6 auf 82 %?
# Grundlage: Punkt 75 (j_haelt/k_j_haelt.py), Regel R* aus H534. Mehrere Saaten, Zerlegung nach Taktzeit, k und Klasse.
import os, sys, numpy as np
from multiprocessing import Pool
from collections import Counter
_me=os.path.abspath(__file__); MYDIR=os.path.dirname(_me)
base=os.path.join(os.path.dirname(MYDIR),'j_haelt','k_j_haelt.py')
src=open(base).read().rsplit('if __name__=="__main__":',1)[0]
__file__=base; exec(src); __file__=_me
lines.clear()
def AB(u):
    A=int(np.argmax(abs(u[:,0]))); w=abs(u[:,1]).copy(); w[e8]=0; B=int(np.argmax(w)); return A,B
def run(u,tend=32.0):
    """R* wie H534; je Takt (t, k, m nach, a, r, m vor)."""
    fC,evC=make(Cp); t=T0_; out=[]
    while True:
        sol=solve_ivp(fC,(t,tend),u.ravel(),events=evC,rtol=1e-9,atol=1e-11,method="DOP853")
        if not sol.t_events[0].size: return out, margin(sol.y[:,-1].reshape(16,2))[0]
        t=float(sol.t_events[0][0]); u=sol.y_events[0][0].reshape(16,2); mv=margin(u)[0]
        kk=max(ALL,key=lambda q:(JC(WK[q]@u,Cp),-q)); u=WK[kk]@u
        m,a,r=margin(u); out.append((t,kk,m,a,r,mv))
        if len(out)>200: return out, None
def job(u): return run(u)
if __name__=="__main__":
    seeds=[534,535,536,537,538,539]
    allR={}
    with Pool(4) as pool:
        for sd in seeds:
            U=hitsC(sd,Cp); R=pool.map(job,U); allR[sd]=(U,R)
    p("Anteil m > 0 direkt nach Takt j (unter Läufen mit ≥ j Takten) = Abbruch-Rate des Takts j")
    tot=Counter(); hit=Counter()
    for sd in seeds:
        U,R=allR[sd]; row=[]
        for j in range(1,11):
            v=[r[0][j-1] for r in R if len(r[0])>=j]
            if not v: row.append("   –   "); continue
            h=sum(1 for x in v if x[2]>0); tot[j]+=len(v); hit[j]+=h
            row.append(f"{h:2d}/{len(v):3d}")
        p(f"  Saat {sd} ({len(U)} Treffer): "+" ".join(row))
    p("  alle Saaten:            "+" ".join(f"{hit[j]/tot[j]:.2f}" if tot[j] else "  –  " for j in range(1,11)))
    p("  (Läufe je Takt):        "+" ".join(f"{tot[j]:4d}" for j in range(1,11)))
    # nach Taktzeit statt Takt-Nummer
    p(""); p("Abbruch-Rate nach Taktzeit t (alle Saaten, alle Takte)")
    T=np.array([x[0] for sd in seeds for r in allR[sd][1] for x in r[0]]); Mp=np.array([x[2]>0 for sd in seeds for r in allR[sd][1] for x in r[0]])
    J=np.array([i+1 for sd in seeds for r in allR[sd][1] for i,x in enumerate(r[0])])
    edges=[0.5,2,3,4,4.5,5,5.5,6,6.5,7,8,10,32]
    for lo,hi in zip(edges,edges[1:]):
        s=(T>=lo)&(T<hi)
        if s.sum(): p(f"  t in [{lo:4.1f},{hi:4.1f}): {Mp[s].sum():4d}/{s.sum():4d} = {Mp[s].mean():.2f} | Takt-Nr. Median {np.median(J[s]):.0f}")
    # Taktzeiten modulo π/2 (Takt-Raster aus Punkt 70: t = ½ + n·π/2)
    p(""); p("Taktzeit-Phase φ = (t − ½) mod π (Nullstellen von J unter S allein haben Abstand ≈ π/2)")
    ph=np.mod(T-0.5,np.pi)
    for lo in np.arange(0,np.pi,np.pi/8):
        s=(ph>=lo)&(ph<lo+np.pi/8)&(T>3)
        if s.sum(): p(f"  φ in [{lo:.2f},{lo+np.pi/8:.2f}), t > 3: {Mp[s].sum():4d}/{s.sum():4d} = {Mp[s].mean():.2f}")
    # Saat 534 im Detail: Läufe mit ≥ 6 Takten
    U,R=allR[534]
    p(""); p("Saat 534, Läufe mit ≥ 6 Takten: Klasse (A, B, S_B des 1. k), k-Folge, Taktzeiten, m nach Takt 6")
    cl=Counter()
    for u,(r,mend) in zip(U,R):
        if len(r)<6: continue
        A,B=AB(u); k1=r[0][1]; SB=int(S[k1,B]); x=r[5]
        cl[(x[2]>0, tuple(q[1] for q in r[:6]))]+=1
    p("  k-Folgen der ersten 6 Takte (m>0 nach Takt 6?, Folge): Anzahl")
    for (ok,ks),n in sorted(cl.items(),key=lambda z:-z[1])[:15]: p(f"    {ok!s:5} {ks}: {n}")
    six=[r[5] for r,_ in R if len(r)>=6]
    p(f"  Takt 6: t Median {np.median([x[0] for x in six]):.3f}, Spanne {min(x[0] for x in six):.3f}–{max(x[0] for x in six):.3f}")
    p(f"  m vor Takt 6 Median {np.median([x[5] for x in six]):.4f}; nach {np.median([x[2] for x in six]):.4f}")
    # Einfluss der Startklasse: welche Läufe kommen bis Takt 6?
    p(""); p("Saat 534: Zahl der Takte nach Startklasse (A, B)")
    byc={}
    for u,(r,_) in zip(U,R): byc.setdefault(AB(u),[]).append(len(r))
    for c,v in sorted(byc.items()): p(f"  A=e{c[0]}, B=e{c[1]}: n = {len(v)}, Takte {sorted(v)}")
    import json
    json.dump({str(sd):[[list(map(float,x[:1]))+[int(x[1])]+list(map(float,x[2:])) for x in r] for r,_ in allR[sd][1]] for sd in seeds},open(os.path.join(MYDIR,'k_takt6_daten.json'),'w'))
    open(os.path.join(MYDIR,'k_takt6_out.txt'),'w').write("\n".join(lines)+"\n")
