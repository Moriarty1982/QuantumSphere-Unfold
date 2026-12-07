# Erkundung Punkt 65 (nach H529, Marc Karte „Warum k = 13 länger“): Verteilung der t₀ je k und Regel, wann der Takt W_k einen Lauf in die obere Stufe (t₀ ≈ 6,8) hebt.
import os, numpy as np
from collections import Counter
_me=os.path.abspath(__file__)
src=open(os.path.join(os.path.dirname(_me),'k761_takt_wk_op5_h529.py')).read().split('res={}')[0]
exec(src.replace("__file__=_me; OUT=OUT0","__file__=_me; OUT=os.path.dirname(_me)"))
lines.clear()
ik={k:int(np.argmax(P[k])) for k in range(16)}; inv={v:k for k,v in ik.items()}
T=np.array([[t0_kicked(uB(*draws[i],e8),Wk(k),np.pi/2) for i in hits] for k in range(9,16)]); U=T>5
bi=np.array([inv[draws[i][1]] for i in hits]); ai=np.array([inv[draws[i][0]] for i in hits])
p("Punkt 65 (Erkundung). H529-Lauf (Klasse B, e8, Δ = π/2, 122 Treffer). t₀-Verteilung je k (Klassen bis 2,2 | 2,2–3 | 3–3,8 | 3,8–4,5 | 4,5–5,5 | 5,5–6,5 | 6,5–7,2 | 7,2–8):")
for j,k in enumerate(range(9,16)):
    h,_=np.histogram(T[j],bins=[0,2.2,3,3.8,4.5,5.5,6.5,7.2,8.01])
    p(f"  k = {k}: {h.tolist()}  Anteil obere Stufe (t₀ > 5) {U[j].mean():.3f}, Median {np.median(T[j]):.3f}")
p("  ⇒ zwei Stufen (≈ 2–4,5 und ≈ 6,5–7,2), dazwischen nichts. Der Median springt, sobald mehr als die Hälfte oben liegt: k = 13 hat 55 %, die anderen 38–45 %.")
p("")
p("Anteil obere Stufe nach Index von B (Spalten 9..15) und Zeitmatrix-Eintrag S[e_k, e_B]:")
for j,k in enumerate(range(9,16)):
    p(f"  k = {k}: "+"  ".join(f"{b}:{U[j][bi==b].mean():.2f}({'−' if S[ik[k],ik[b]]<0 else '+' if S[ik[k],ik[b]]>0 else '0'})" for b in range(9,16)))
p("Anteil obere Stufe nach Index von A (1..7):")
for j,k in enumerate(range(9,16)):
    p(f"  k = {k}: "+"  ".join(f"{a}:{U[j][ai==a].mean():.2f}" for a in range(1,8)))
p("")
tab=Counter()
for j,k in enumerate(range(9,16)):
    for n in range(len(hits)):
        b,a=bi[n],ai[n]
        sb=0 if b==k else int(S[ik[k],ik[b]]); sa=int(S[ik[k],ik[a]]); part=(a==k-8)
        key=("B = e_k" if sb==0 else f"S_B = {sb:+d}", "A = e_(k−8)" if part else f"S_A = {sa:+d}")
        tab[key+("n",)]+=1; tab[key+("oben",)]+=int(U[j][n])
p("Regel (alle k zusammen, 7 × 122 Läufe); S_B = S[e_k, e_B], S_A = S[e_k, e_A]:")
for key in sorted({k_[:2] for k_ in tab}):
    n=tab[key+("n",)]; o=tab[key+("oben",)]; p(f"  {key[0]:8s}, {key[1]:12s}: {o:3d}/{n:3d} oben ({o/n:.3f})")
p("  Diagonale S[e_k, e_(k−8)] = −1 für alle k:",all(S[ik[k],ik[k-8]]==-1 for k in range(9,16)))
p("")
p("Zusammensetzung der Treffer je k (Zahl mit S_B = −1 und A ≠ e_(k−8), d. h. Regel erfüllt):")
for j,k in enumerate(range(9,16)):
    m=np.array([(b!=k and S[ik[k],ik[b]]==-1 and a!=k-8) for b,a in zip(bi,ai)])
    p(f"  k = {k}: {m.sum():3d} von 122 (davon oben {U[j][m].mean():.3f}); B = e_k {int((bi==k).sum())}, A = e_(k−8) {int((ai==k-8).sum())}")
m=np.concatenate([T[j][np.array([(b!=k and S[ik[k],ik[b]]==-1 and a!=k-8) for b,a in zip(bi,ai)])] for j,k in enumerate(range(9,16))])
p("t₀ bei erfüllter Regel: Perzentile 0/10/50/90/100 =",np.round(np.percentile(m,[0,10,50,90,100]),3).tolist())
open(os.path.join(os.path.dirname(_me),'k761d_out.txt'),'w').write("\n".join(lines)+"\n")
