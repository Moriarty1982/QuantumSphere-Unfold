import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
d=np.radians(16.2218)
fig,axs=plt.subplots(1,2,figsize=(13,6.8))
for ax,(title,angs,c,g) in zip(axs,[("Achsen-Vierer A (γ = 1,185)",[d,np.pi/2-d,np.pi/2+d,np.pi-d],"tab:blue",1.185),
                                    ("Licht-Vierer L (γ = γ_L = 1,865)",[np.pi/4-d,np.pi/4+d,3*np.pi/4-d,3*np.pi/4+d],"tab:orange",1.865)]):
    for j in range(4):
        a=j*np.pi/4; cc="tab:orange" if j%2 else "gray"
        ax.plot([-1.2*np.cos(a),1.2*np.cos(a)],[-1.2*np.sin(a),1.2*np.sin(a)],color=cc,lw=1,alpha=.5)
    P=[]
    for k,a in enumerate(angs):
        ax.plot([np.cos(a),-np.cos(a)],[np.sin(a),-np.sin(a)],color=c,lw=2.5)
        p=np.array([np.cos(a),np.sin(a)]); P.append(p); ax.plot(*p,"o",ms=13,color=c,zorder=5)
        ax.text(*(1.13*p),"abcd"[k],ha="center",va="center",weight="bold")
    # Klein-Netz: drei Spiegelungen als Kanten
    for (i,j),st in [((0,1),"--"),((2,3),"--"),((0,2),":"),((1,3),":")]:
        ax.plot(*zip(P[i],P[j]),color="k",ls=st,lw=1)
    [ax.plot(*zip(P[i],P[j]),color="crimson",lw=4,zorder=4) for i,j in ((0,3),(1,2))]; ax.set_title(title); ax.set_xlim(-1.35,1.35); ax.set_ylim(-1.35,1.35); ax.set_aspect("equal"); ax.axis("off")
fig.text(.5,.04,"Kanten = die drei Spiegelungen der Kleinschen Vierergruppe (rot dick: Spiegel an der Achse = hart verschränkt; -- Spiegel an der Lichtlinie = J_B, ··· Drehung um 90°).\n"
         "Zeitkomponente = a+b+c+d (alle gleichphasig); drei Raumkomponenten = Vorzeichenmuster (+,+,−,−), (+,−,+,−), (+,−,−,+).",ha="center",fontsize=9)
plt.savefig(OUT+"/hart_verschraenkt.png",dpi=150,bbox_inches="tight")
