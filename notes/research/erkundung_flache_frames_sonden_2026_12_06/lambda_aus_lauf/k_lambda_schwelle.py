# Erkundung Punkt 93 (ohne Vorab-Notiz, Marc Karte „λ aus dem Lauf bestimmen“).
# Rückwirkung a³ = λ J/t (Punkt 84, H538): i u' = [i S/√15 + C t/(λ J)] u, λ = c·t₀⁴/J(t₀).
# Frage: gibt es je Lauf eine Schwelle c*, ab der J doch auf 0 fällt? Wo liegt L1 (c = 1)? Warum hält das gemeinsame λ aus H538 nur 81 %?
# c_eff = λ_gemeinsam·J(t₀)/t₀⁴ = J(t₀)/Median J(t₀) ist der c-Wert, den das gemeinsame λ dem einzelnen Lauf gibt.
# Code aus H538 (k770, backW mit Rechenzeit-Grenze) übernommen. Grenze hier WALL s je Lauf; Abbruch = „offen“ (weder gehalten noch gefallen).
import os, sys, json, time, numpy as np
from multiprocessing import Pool
_me=os.path.abspath(__file__); HERE=os.path.dirname(_me); _P=HERE
base=os.path.join(os.path.dirname(HERE),'rueckwirkung_blind_h538','k770_rueckwirkung_blind_h538.py')
src=open(base).read().rsplit('if __name__=="__main__":',1)[0]
__file__=base; exec(src); __file__=_me; HERE=_P
lines.clear()
WALL=float(os.environ.get('WALL','150'))
def run(a):
    i,u,c,tend=a
    t=time.time(); r=back(u,c*T0_**4/JC(u,Cp),tend); r['i']=i; r['c']=c; r['sec']=time.time()-t; return r
def lab(r): return 'offen' if r['status']<0 else ('fällt' if r['hit'] else 'hält')
if __name__=="__main__":
    U=hitsC(538,Cp); J0=np.array([JC(x,Cp) for x in U]); ce=J0/np.median(J0)
    pl(f"Saat 538: {len(U)} Läufe, t₀ = {T0_}; c_eff = J(t₀)/Median J(t₀): Quantile 0/10/25/50/75/90/100 % = "+", ".join(f"{q:.3g}" for q in np.percentile(ce,[0,10,25,50,75,90,100])))
    pl(f"   c_eff < ½: {(ce<0.5).sum()}, c_eff > 2: {(ce>2).sum()}, größtes {ce.max():.2f}")
    # Teil A: c-Leiter auf einer Stichprobe (jeder 9. Lauf, nach c_eff sortiert verteilt)
    idx=list(np.argsort(ce)[::9]); CS=[1/256,1/32,1/4,1,8,64,512]; TE=16.0
    jobs=[(i,U[i],c,TE) for c in CS for i in idx]
    with Pool(4) as pool: RA=pool.map(run,jobs,chunksize=1)
    pl(f"A: c-Leiter, {len(idx)} Läufe, bis t = {TE:g}, Grenze {WALL:g} s je Lauf")
    for c in CS:
        rr=[r for r in RA if r['c']==c]
        pl(f"   c = {c:g}: hält {sum(lab(r)=='hält' for r in rr)}, fällt {sum(lab(r)=='fällt' for r in rr)}, offen {sum(lab(r)=='offen' for r in rr)}; "
           f"min J Median {np.nanmedian([r['Jmin'] for r in rr]):.2e}; t(J=0) Median {np.median([r['t0'] for r in rr if r['hit']]) if any(r['hit'] for r in rr) else float('nan'):.2f}; Rechenzeit Median {np.median([r['sec'] for r in rr]):.0f} s")
    # Schwelle je Lauf: kleinstes c der Leiter mit „fällt“, größtes mit „hält“
    pl("   je Lauf (c_eff, hält bis c, fällt ab c):")
    for i in idx:
        rr=sorted([r for r in RA if r['i']==i],key=lambda r:r['c'])
        h=[r['c'] for r in rr if lab(r)=='hält']; f=[r['c'] for r in rr if lab(r)=='fällt']; o=[r['c'] for r in rr if lab(r)=='offen']
        pl(f"     Lauf {i:3d}: c_eff {ce[i]:.3g}, J(½) {J0[i]:.2e}; hält {h}, fällt {f}, offen {o}")
    # Teil B: gemeinsames λ (H538) nur für die Läufe mit c_eff < ½ (die anderen liegen im in H538 geprüften Bereich ½–2 oder knapp darüber)
    lam=T0_**4/np.median(J0); low=[i for i in range(len(U)) if ce[i]<0.5]
    with Pool(4) as pool: RB=pool.map(run,[(i,U[i],ce[i],32.0) for i in low],chunksize=1)
    pl(f"B: gemeinsames λ = {lam:.4g} für {len(low)} Läufe mit c_eff < ½, bis 32: hält {sum(lab(r)=='hält' for r in RB)}, fällt {sum(lab(r)=='fällt' for r in RB)}, offen {sum(lab(r)=='offen' for r in RB)}")
    for r in sorted(RB,key=lambda r:r['c']):
        if lab(r)!='hält': pl(f"     Lauf {r['i']:3d}: c_eff {r['c']:.3g} → {lab(r)} (t {r['t0']:.2f})")
    json.dump(dict(A=RA,B=RB,ce=ce.tolist(),J0=J0.tolist()),open(os.path.join(HERE,'k_lambda_schwelle_daten.json'),'w'),default=float)
    open(os.path.join(HERE,'k_lambda_schwelle_out.txt'),'w').write("\n".join(lines)+"\n")
