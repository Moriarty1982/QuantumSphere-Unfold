import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
phi=np.degrees(0.0395773407)
fig,ax=plt.subplots(1,2,figsize=(15,5.8),dpi=160)
a=ax[0]; d=np.linspace(0,90,901)
for av in range(0,360,60):
    y=(av-d)%360
    y=np.where(np.abs(np.diff(y,prepend=y[0]))>100,np.nan,y)
    a.plot(d,y,color="#bbbbbb",lw=1)
    a.text(1,(av-1)%360,f"a = {av}°",fontsize=7,color="#888888",va="bottom")
yA=(-60-d)%360; a.plot(d,yA,color="k",lw=2.2,label="Assoziator A[U₀,U₁,U₂]: Phase −60° − δ")
y60=(60-d)%360; y60=np.where(np.abs(np.diff(y60,prepend=y60[0]))>100,np.nan,y60)
a.plot(d,y60,color="#ff7f0e",lw=2,label="Wörter mit a = 60°, z. B. (U₁U₀)U₂")
for x,l,c in [(15,"Baum π/12","#d62728"),(30,"Baum π/6","#2ca02c"),(15-phi,"π/12 − φ","#9467bd")]:
    a.axvline(x,color=c,ls="--",lw=1.2); a.text(x+0.7,355,l,rotation=90,va="top",fontsize=8,color=c)
a.axhline(45,color="#ff7f0e",ls=":",lw=1.3); a.text(70,48,"Kernwinkel 45°",fontsize=8,color="#ff7f0e")
a.plot([15],[45],"o",color="#ff7f0e",ms=7); a.plot([75],[45],"o",color="#ff7f0e",ms=7)
a.set_xlim(0,90); a.set_ylim(0,360); a.set_xlabel("Brannen-Phase δ [Grad]"); a.set_ylabel("Phase im vierten Bereich R₄ [Grad]")
a.set_title("Alle 18 Grad-3-Wörter liegen ganz in R₄, Betrag 1, Phase a − δ"); a.legend(fontsize=8,loc="lower left"); a.grid(alpha=.3)
b=ax[1]; d2=np.linspace(0,60,601)
b.plot(d2,np.ones_like(d2),color="#1f77b4",lw=2.2,label="Lage (N): |A|² = 1, A liegt in R₄")
b.plot(d2,4*np.sin(np.radians(3*d2))**2,color="#d62728",lw=2.2,label="Lage (G): |A|² = 4 sin² 3δ, A liegt im Kern (e₈)")
for x,l,c in [(15,"Baum π/12","#d62728"),(30,"Baum π/6","#2ca02c"),(15-phi,"π/12 − φ","#9467bd")]:
    b.axvline(x,color=c,ls="--",lw=1.2)
b.set_xlabel("Brannen-Phase δ [Grad]"); b.set_ylabel("|A|²"); b.set_title("Gewicht des Assoziators: unterscheidet nur die Lage"); b.legend(fontsize=8); b.grid(alpha=.3)
fig.suptitle("H420 · Was im vierten Bereich lebt (Ergebnis, Python und Wolfram übereinstimmend)",fontsize=13)
fig.tight_layout(rect=[0,0,1,0.94]); fig.savefig("h420_ergebnis.png")
