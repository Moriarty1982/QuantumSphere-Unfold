import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
b=0.5494056
fig,ax=plt.subplots(figsize=(8.5,8.5))
cols=["#dbe9f6","#f6dede","#f6dede","#dbe9f6"]*2
for k in range(8):
    a=np.linspace(k*np.pi/4,(k+1)*np.pi/4,30); ax.fill(np.r_[0,1.2*np.cos(a)],np.r_[0,1.2*np.sin(a)],color=cols[k],alpha=.6)
    m=(k+.5)*np.pi/4; ax.text(1.05*np.cos(m),1.05*np.sin(m),str(k+1),fontsize=16,ha="center",va="center",color="gray",weight="bold")
ax.axhline(0,color="k",lw=1); ax.plot([0,0],[-1.25,1.25],color="purple",lw=2.5,ls="-.")
s=np.linspace(-1.2,1.2,2)
ax.plot(s,s,color="tab:orange",lw=2); ax.plot(s,-s,color="tab:orange",lw=2,ls="--")
ax.text(.75,1.2,"Licht E = B (|E|=|B|)",color="tab:orange"); ax.text(-1.25,1.2,"Licht −E = B (|E|=|B|)",color="tab:orange"); ax.text(1.0,-.07,"rein elektrisch",color="k",fontsize=9); ax.text(.03,1.0,"rein magnetisch",color="purple",fontsize=9)
ax.text(.03,-1.22,"Spiegelachse",color="purple")
for n,t,c in [("R",0,"tab:blue"),("M",b,"tab:green"),("P",1,"tab:orange"),("T",1/b,"tab:red")]:
    a=np.arctan(t)
    for sg,lab,al in ((1,n,1),(-1,n+"′",.6)):
        x,y=sg*.8*np.cos(a),.8*np.sin(a); ax.plot(x,y,"o",color=c,ms=11,alpha=al,zorder=5)
        ax.text(x+(.05 if sg>0 else -.15),y+.04,lab,color=c,fontsize=14,weight="bold")
th=np.linspace(0,2*np.pi,200); ax.plot(.8*np.cos(th),.8*np.sin(th),color="gray",lw=.5,ls=":")
ax.set_xlim(-1.3,1.3); ax.set_ylim(-1.3,1.3); ax.set_aspect("equal")
ax.set_xlabel("Port 1 (E)"); ax.set_ylabel("Port 2 (B)")
ax.set_title("Achsen + zwei Lichtlinien = 8 Oktanten zu je 45°")
plt.tight_layout(); plt.savefig(OUT+"/acht_oktanten_e_b.png",dpi=150)
