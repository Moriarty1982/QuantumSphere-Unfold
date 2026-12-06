import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
b=0.5494056
fig,ax=plt.subplots(figsize=(8,8))
ax.fill([-1,1,1],[-1,-1,1],color="tab:blue",alpha=.08); ax.fill([-1,-1,1],[-1,1,1],color="tab:red",alpha=.08)
ax.plot([-1,1,1,-1,-1],[-1,-1,1,1,-1],"k",lw=1); ax.axhline(0,color="k",lw=1)
ax.plot([0,0],[-1.1,1.1],color="purple",lw=2.5,ls="-.")
ax.text(.03,-1.08,"Spiegelachse (vertikal)",color="purple")
s=np.linspace(-1,1,17); ax.plot([-1.1,1.1],[-1.1,1.1],color="tab:orange",lw=1.8); ax.plot(s,s,"o",color="tab:orange",ms=5)
ax.text(-.55,-.43,"Licht, 45° durch 0",rotation=45,color="tab:orange",ha="center")
ax.plot([-1.1,1.1],[1.1,-1.1],color="tab:orange",lw=1,ls=":",alpha=.6)
ax.text(.62,-.52,"Spiegelbild des Lichts",rotation=-45,color="tab:orange",alpha=.7,ha="center",fontsize=9)
ax.text(.55,-.85,"Dreieck unter dem Licht",color="tab:blue",ha="center"); ax.text(-.55,.85,"Dreieck über dem Licht",color="tab:red",ha="center")
for (x,y,t) in [(.9,.6,"I"),(-.9,.6,"II"),(-.9,-.6,"III"),(.9,-.6,"IV")]: ax.text(x,y,t,color="gray",fontsize=15,ha="center")
for n,(x,y),c in [("R",(1,0),"tab:blue"),("M",(1,b),"tab:green"),("P",(1,1),"tab:orange"),("T",(b,1),"tab:red")]:
    ax.plot(x,y,"o",color=c,ms=11,zorder=5); ax.text(x+.04,y+.03,n,color=c,fontsize=14,weight="bold")
ax.set_xlim(-1.15,1.2); ax.set_ylim(-1.15,1.15); ax.set_aspect("equal")
ax.set_xlabel("Port 1 (E)"); ax.set_ylabel("Port 2 (B)")
ax.set_title("Licht durch den Nullpunkt, 45°, über die ganze Ebene")
plt.tight_layout(); plt.savefig(OUT+"/licht_45_grad.png",dpi=150)
