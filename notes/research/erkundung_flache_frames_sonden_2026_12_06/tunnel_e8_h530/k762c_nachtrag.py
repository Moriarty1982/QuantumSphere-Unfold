# H530 Nachtrag (nicht im Urteil, nachträglich): T-Lesart mit früherem Takt, Laufzeiten je Stufe, Rang von W8 am ersten Takt, Regel min gegen ende, α-Kurve fein.
import os, numpy as np
_me=os.path.abspath(__file__)
src=open(os.path.join(os.path.dirname(_me),'k762_tunnel_e8_h530.py')).read().split('p("")\np("=== Teil A')[0]
__file__=os.path.join(os.path.dirname(_me),'k762_tunnel_e8_h530.py'); exec(src); __file__=_me
lines.clear()
Id=np.eye(16)
# 1. T-Lesart
hT=setup(-Cp,minus,plus); LT=Lauf(S,-Cp)
bT=np.array([run(LT,u,[("0",Id)],np.pi/2)[0] for u in hT])
p(f"1. T-Lesart: {len(hT)} Treffer, t₀ ohne Takt: Median {np.median(bT):.3f}, Max {bT.max():.3f}; Anteil t₀ > ½ + π/2 = {T0_+np.pi/2:.3f}: {(bT>T0_+np.pi/2).mean():.3f}")
p("   Bei Δ = π/2 fällt jede Nullstelle vor den ersten Takt ⇒ keine Wahl, Messgrößen leer (nicht 'nie gewählt').")
for D,nm in ((np.pi/4,"π/4"),(np.pi/8,"π/8")):
    rng=np.random.default_rng(530); orders=[rng.permutation(ORD) for _ in range(10)]
    row=[]
    for n in (0,7,11,13,14):
        ords=orders if 0<n<14 else orders[:1]; h=[];g=[]
        for o in ords:
            offen=[k for k in ORD if k not in set(o[:n])]; opts=[("0",Id)]+[(f"W{k}",W[k]) for k in offen]
            for u in hT:
                t1,w1=run(LT,u,opts+[("W8",W[8])],D); t2,_=run(LT,u,opts,D); h.append("W8" in w1); g.append(t1-t2)
        h=np.array(h); g=np.array(g); row.append((n,round(h.mean(),3),round(float(np.median(g[h])),3) if h.any() else None))
    p(f"   T-Lesart Δ = {nm}: (n gesperrt, h₈, Median Gewinn in W8-Läufen) {row}")
# 2. Laufzeiten je Stufe (M, Δ = π/2)
hM=setup(Cp,plus,minus); LM=Lauf(S,Cp)
rng=np.random.default_rng(530); orders=[rng.permutation(ORD) for _ in range(10)]
p("2. M, Δ = π/2: Median t₀ mit W8 / ohne W8, Anteil J > 0 bis 8 (mit W8)")
for n in (0,7,11,13,14):
    ords=orders if 0<n<14 else orders[:1]; a=[];b=[]
    for o in ords:
        offen=[k for k in ORD if k not in set(o[:n])]; opts=[("0",Id)]+[(f"W{k}",W[k]) for k in offen]
        for u in hM: a.append(run(LM,u,opts+[("W8",W[8])],np.pi/2)[0]); b.append(run(LM,u,opts,np.pi/2)[0])
    a=np.array(a); b=np.array(b)
    p(f"   n = {n:2d}: {np.median(a):.3f} / {np.median(b):.3f}; bis 8: {(a>=T1_-1e-9).mean():.3f}")
# 3. Rang von W8 am ersten Takt unter allen 16 Optionen (J am zweiten Takt; überlebende vor nicht überlebenden)
tk1,tk2=ti(T0_+np.pi/2),ti(T0_+np.pi)
J0,E0=LM.J_many(np.array(hM),0,tk1)
names=["0"]+[f"W{k}" for k in ORD]+["W8"]; Ks=np.array([Id]+[W[k] for k in ORD]+[W[8]])
ranks=[];better0=[]
for u in E0:
    J,_=LM.J_many(np.einsum('oij,jk->oik',Ks,u),tk1,tk2)
    sc=[(1,Jo[-1]) if zero_time(Jo,tk1) is None else (0,zero_time(Jo,tk1)) for Jo in J]
    order=sorted(range(16),key=lambda o:sc[o],reverse=True); ranks.append(order.index(15)+1); better0.append(sc[15]>sc[0])
ranks=np.array(ranks)
p(f"3. Rang von W8 unter 16 Optionen am ersten Takt (1 = beste): Median {np.median(ranks):.0f}, Verteilung {np.bincount(ranks,minlength=17)[1:].tolist()}; W8 besser als 'kein Takt': {np.mean(better0):.3f}")
# 4. Regel min gegen ende: gleiche Wahlen?
diff=0;tot=0
for o in orders[:3]:
    offen=[k for k in ORD if k not in set(o[:7])]; opts=[("0",Id)]+[(f"W{k}",W[k]) for k in offen]+[("W8",W[8])]
    for u in hM:
        tot+=1; diff+= run(LM,u,opts,np.pi/2,"ende")[1]!=run(LM,u,opts,np.pi/2,"min")[1]
p(f"4. Regel 'min' gegen 'ende' (n = 7, 3 Reihenfolgen): verschiedene Wahlfolgen {diff} von {tot}")
# 5. α-Kurve fein (alle gewöhnlichen gesperrt, Δ = π/2): Median t₀ und Anteil bis 8
from scipy.linalg import expm
X8=Xk(8); row=[]
for j in range(0,17):
    a=j*np.pi/32; R=expm(a*X8); t=np.array([run(LM,u,[("0",Id),("R",R)],np.pi/2)[0] for u in hM])
    row.append((f"{j}π/32",round(float(np.median(t)),2),round(float((t>=T1_-1e-9).mean()),2)))
p("5. Teildrehung R8(α), α = jπ/32: (α, Median t₀, Anteil bis 8)",row)
open(os.path.join(os.path.dirname(_me),'k762c_out.txt'),'w').write("\n".join(lines)+"\n")
