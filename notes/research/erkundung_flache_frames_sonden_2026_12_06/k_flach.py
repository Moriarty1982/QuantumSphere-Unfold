import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
b=0.5494056
fig,axs=plt.subplots(1,2,figsize=(12,6))
for ax in axs:
    ax.axhline(0,color="k",lw=1.2); ax.axvline(0,color="k",lw=1.2)
    ax.set_xlim(-2.2,2.2); ax.set_ylim(-2.2,2.2); ax.set_aspect("equal")
    ax.grid(alpha=.25)
    for (x,y,s) in [(1.6,1.9,"I"),(-1.6,1.9,"II"),(-1.6,-1.9,"III"),(1.6,-1.9,"IV")]:
        ax.text(x,y,s,fontsize=16,ha="center",color="gray")
axs[0].set_title("Flaches Koordinatensystem, 4 Sektoren")
axs[0].set_xlabel("x"); axs[0].set_ylabel("y")
ax=axs[1]; ax.set_title("Vorschlag: Port 1 : Port 2, Steigung t = |B|/|E|")
ax.set_xlabel("Port 1 (E)"); ax.set_ylabel("Port 2 (B)")
for name,t,c in [("R  t=0",0,"tab:blue"),(f"M  t=β={b:.3f}",b,"tab:green"),("P  t=1",1,"tab:orange"),(f"T  t=1/β={1/b:.3f}",1/b,"tab:red")]:
    a=np.arctan(t); ax.plot([0,2*np.cos(a)],[0,2*np.sin(a)],color=c,lw=2)
    ax.plot(1.5*np.cos(a),1.5*np.sin(a),"o",color=c); ax.text(1.55*np.cos(a)+.05,1.55*np.sin(a)-.12,name,color=c)
plt.tight_layout(); plt.savefig(OUT+"/vier_sektoren.png",dpi=150)
