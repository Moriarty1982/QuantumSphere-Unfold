import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
b=0.5494056
fig,ax=plt.subplots(figsize=(10,6.5))
ax.fill([0,1,1],[0,0,1],color="tab:blue",alpha=.08); ax.fill([0,-1,-1],[0,0,1],color="tab:blue",alpha=.08)
ax.fill([0,1,-1],[0,1,1],color="tab:red",alpha=.08)
ax.plot([-1,1,1,-1,-1],[0,0,1,1,0],"k",lw=1.2)
ax.plot([0,0],[-.05,1.1],color="purple",lw=2.5,ls="-.")
ax.text(.02,1.08,"Spiegelachse (E = 0)",color="purple",fontsize=11)
s=np.linspace(0,1,13)
for sg in (1,-1):
    ax.plot([0,sg],[0,1],color="tab:orange",lw=1.5); ax.plot(sg*s,s,"o",color="tab:orange",ms=5)
ax.text(.45,.53,"Lichtlinie E = B",rotation=33,color="tab:orange",ha="center")
ax.text(-.45,.53,"Lichtlinie −E = B",rotation=-33,color="tab:orange",ha="center")
ax.text(.75,.15,"E-dominant",color="tab:blue",ha="center"); ax.text(-.75,.15,"E-dominant (gespiegelt)",color="tab:blue",ha="center")
ax.text(0,.82,"B-dominant",color="tab:red",ha="center")
pts=[("R",(1,0),"tab:blue"),("M",(1,b),"tab:green"),("P",(1,1),"tab:orange"),("T",(b,1),"tab:red")]
for n,(x,y),c in pts:
    for sg,lab in ((1,n),(-1,n+"′")):
        ax.plot(sg*x,y,"o",color=c,ms=10,zorder=5,alpha=1 if sg>0 else .6)
        ax.text(sg*x+(.04 if sg>0 else -.1),y+.03,lab,color=c,fontsize=14,weight="bold")
ax.set_xlim(-1.2,1.2); ax.set_ylim(-.08,1.15); ax.set_aspect("equal")
ax.set_xlabel("Port 1 (E)"); ax.set_ylabel("Port 2 (B)")
ax.set_title("Vertikale Achse als Spiegel: E → −E")
plt.tight_layout(); plt.savefig(OUT+"/spiegelachse.png",dpi=150)
