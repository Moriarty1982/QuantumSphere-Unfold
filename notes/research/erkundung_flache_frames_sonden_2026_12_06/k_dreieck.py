import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
b=0.5494056
fig,ax=plt.subplots(figsize=(7,7))
ax.fill([0,1,1],[0,0,1],color="tab:blue",alpha=.08); ax.fill([0,0,1],[0,1,1],color="tab:red",alpha=.08)
ax.plot([0,1,1,0,0],[0,0,1,1,0],"k",lw=1.2)
s=np.linspace(0,1,13); ax.plot([0,1],[0,1],color="tab:orange",lw=1.5)
ax.plot(s,s,"o",color="tab:orange",ms=6)
ax.text(.42,.50,"Lichtlinie: Reihe von Lichtpunkten (E = B)",rotation=45,color="tab:orange",ha="center")
ax.text(.72,.18,"E-dominant\n|B| < |E|",ha="center",color="tab:blue",fontsize=12)
ax.text(.28,.80,"B-dominant\n|B| > |E|",ha="center",color="tab:red",fontsize=12)
for n,(x,y),c,o in [("R",(1,0),"tab:blue",(.03,.02)),("M",(1,b),"tab:green",(.03,0)),("P",(1,1),"tab:orange",(.03,.02)),("T",(b,1),"tab:red",(0,.03))]:
    ax.plot(x,y,"o",color=c,ms=11,zorder=5); ax.text(x+o[0],y+o[1],n,color=c,fontsize=15,weight="bold")
ax.plot([1,b],[b,1],"--",color="gray",lw=1); ax.text(.80,.84,"M ↔ T gespiegelt",color="gray",rotation=-45,ha="center")
ax.set_xlim(-.05,1.15); ax.set_ylim(-.05,1.15); ax.set_aspect("equal")
ax.set_xlabel("Port 1 (E)"); ax.set_ylabel("Port 2 (B)")
ax.set_title(f"Licht teilt in zwei gleiche Dreiecke (β_sym = {b:.4f})")
plt.tight_layout(); plt.savefig(OUT+"/zwei_dreiecke.png",dpi=150)
