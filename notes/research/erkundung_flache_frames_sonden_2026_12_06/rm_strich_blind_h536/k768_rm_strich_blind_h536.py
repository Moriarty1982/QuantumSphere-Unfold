# H536 (Vorab_H536.md): Regel R_m' (größtes m unter den helfenden W_k) blind auf Saat 536; Kontrolle Z (zufällige helfende Drehung).
import os, json, numpy as np
from multiprocessing import Pool
from collections import Counter
_me=os.path.abspath(__file__); HERE=os.path.dirname(_me); _H536=HERE
base=os.path.join(os.path.dirname(HERE),'kegel_gezielt_h535','k767_kegel_gezielt_h535.py')
src=open(base).read().rsplit('if __name__=="__main__":',1)[0]
__file__=base; exec(src); _me=os.path.join(_H536,'k768_rm_strich_blind_h536.py'); __file__=_me; HERE=_H536
lines.clear()
_pick_old=pick
def pick(u,rule,Cm):
    if rule=="m'":
        good=[q for q in ALL if JC(WK[q]@u,Cm)>1e-12] or ALL
        return max(good,key=lambda q:(mval(WK[q]@u,Cm),JC(WK[q]@u,Cm),-q))
    if rule.startswith("Z"):
        good=[q for q in ALL if JC(WK[q]@u,Cm)>1e-12] or ALL
        return int(_RNG.choice(good))
    return _pick_old(u,rule,Cm)
_RNG=np.random.default_rng(5360)
def job(a):
    global _RNG
    u,rule,sgn,tend,i=a
    if rule=="Z": _RNG=np.random.default_rng([5360,i])
    return run(u,rule,tend,Cp*sgn)
def summ(R):
    ok=np.array([r['ok'] for r in R]); n=np.array([r['n'] for r in R if r['ok']])
    return ok.mean(), (np.median(n) if n.size else float('nan')), ((n==1).mean() if n.size else 0.0), (n.max() if n.size else 0), dict(sorted(Counter(n.tolist()).items()))
if __name__=="__main__":
    U5=hitsC(535,Cp)
    with Pool(4) as pool: R5=pool.map(job,[(x,"m'",1,32.0,i) for i,x in enumerate(U5)])
    a=summ(R5); p(f"Kontrolle Saat 535 ({len(U5)}): R_m' {a[0]:.3f}, Median {a[1]:.0f} Takte (H535-Nachtrag: 1,000, Median 1)")
    U=hitsC(536,Cp); bt=np.array([t_zero(M0,Cp,x)[0] for x in U])
    p(f"Saat 536: {len(U)} Treffer; ohne Takt Median t₀ {np.median(bt):.3f}")
    with Pool(4) as pool:
        Rm=pool.map(job,[(x,"m'",1,32.0,i) for i,x in enumerate(U)])
        Rz=pool.map(job,[(x,"Z",1,32.0,i) for i,x in enumerate(U)])
        Rs=pool.map(job,[(x,"J",1,32.0,i) for i,x in enumerate(U)])
        R64=pool.map(job,[(x,"m'",1,64.0,i) for i,x in enumerate(U)])
    A,med,one,mx,dist=summ(Rm)
    p(f"R_m' bis 32: {A:.3f}; Takte Median {med:.0f}, Anteil genau 1 Takt {one:.3f}, max {mx}, Verteilung {dist}; W8 gewählt {sum(k==8 for r in Rm for k in r['ks'])}")
    K1=A>=0.95; K2=(med<=2) and (one>=0.40)
    p(f"K1 (≥ 0,95 bis 32): {K1} | K2 (Median ≤ 2 und Anteil 1 Takt ≥ 0,40): {K2}")
    p("URTEIL: "+("trägt" if K1 and K2 else "trägt teilweise" if K1 or K2 else "widerlegt"))
    p("Nebenbefunde:")
    for name,R in (("Kontrolle Z (zufällige helfende)",Rz),("R* (H534)",Rs),("R_m' bis 64",R64)):
        s=summ(R); p(f"  {name}: {s[0]:.3f}, Takte Median {s[1]:.0f}, Anteil 1 Takt {s[2]:.3f}, max {s[3]}")
    m1=np.array([r['m1'] for r in Rm if r['m1'] is not None]); me=np.array([r['mend'] for r in Rm if r['ok']])
    p(f"  m > 0 nach dem ersten Takt: {(m1>0).mean():.3f}; m bei t = 32: Median {np.median(me):.4f}, Anteil > 0 {(me>0).mean():.3f}")
    UT=hitsC(536,-Cp)
    if len(UT):
        with Pool(4) as pool: RT=pool.map(job,[(x,"m'",-1,32.0,i) for i,x in enumerate(UT)])
        p(f"  T-Lesart ({len(UT)} Treffer): R_m' {summ(RT)[0]:.3f}")
    else: p("  T-Lesart: keine Treffer (wie H535)")
    U7=hitsC(537,Cp)
    with Pool(4) as pool: R7=pool.map(job,[(x,"m'",1,32.0,i) for i,x in enumerate(U7)])
    s=summ(R7); p(f"  Saat 537 ({len(U7)}): R_m' {s[0]:.3f}, Median {s[1]:.0f}, Anteil 1 Takt {s[2]:.3f}")
    # Wolfram-Gegenprobe: erster Treffer der Saat 536
    t,z=first_zero(U[0]); kk=pick(z,"m'",Cp); v=WK[kk]@z
    p(f"Gegenprobe-Daten: Treffer 0, erste Nullstelle t = {t:.7f}, Wahl k = {kk}, J danach {JC(v,Cp):.6f}, m danach {mval(v):.6f}")
    json.dump(dict(u0=np.asarray(U[0]).tolist() if not np.iscomplexobj(U[0]) else [[ [c.real,c.imag] for c in row] for row in U[0]],t=t,k=int(kk)),open(os.path.join(HERE,'k768_daten.json'),'w'))
    open(os.path.join(HERE,'k768_out.txt'),'w').write("\n".join(lines)+"\n")
