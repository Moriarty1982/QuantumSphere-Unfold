import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
b=0.5494056; dl=np.pi/4-np.arctan(b)
fig,ax=plt.subplots(figsize=(9,9))
cols=["#dbe9f6","#f6dede","#f6dede","#dbe9f6"]*2
for k in range(8):
    a=np.linspace(k*np.pi/4,(k+1)*np.pi/4,30); ax.fill(np.r_[0,1.3*np.cos(a)],np.r_[0,1.3*np.sin(a)],color=cols[k],alpha=.45)
for j in range(4):
    a=j*np.pi/4; c="tab:orange" if j%2 else ("k" if j==0 else "purple")
    ax.plot([-1.3*np.cos(a),1.3*np.cos(a)],[-1.3*np.sin(a),1.3*np.sin(a)],color=c,lw=1.2,alpha=.6)
pal=plt.cm.tab10(np.arange(8)); n=1
for j in range(4):
    for s in (1,-1):
        aa=j*np.pi/4+s*dl; c=pal[n-1]
        ax.plot([np.cos(aa),-np.cos(aa)],[np.sin(aa),-np.sin(aa)],color=c,lw=2.5)
        for sg in (1,-1): ax.plot(sg*.95*np.cos(aa),sg*.95*np.sin(aa),"o",ms=12,color=c,zorder=5)
        ax.text(1.1*np.cos(aa),1.1*np.sin(aa),f"S{n}",ha="center",va="center",color=c,weight="bold")
        ax.text(-1.1*np.cos(aa),-1.1*np.sin(aa),f"S{n}",ha="center",va="center",color=c,weight="bold",alpha=.6)
        n+=1
ax.plot(0,0,"*",ms=22,color="k",zorder=6)
ax.text(0,-1.55,"Je zwei punktgespiegelte Sonden (E,B) ↔ (−E,−B) laufen auf einer Linie durch den Kern und treffen sich:\n16 Sonden → 8 Sonden S1–S8 auf 8 Linien (Winkel 16,2°, 28,8°, 61,2°, 73,8° und Spiegelbilder).",ha="center",fontsize=9)
ax.set_xlim(-1.5,1.5); ax.set_ylim(-1.7,1.4); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Gegenüberliegende Sonden treffen sich am Kern: 8 Sonden")
plt.tight_layout(); plt.savefig(OUT+"/acht_sonden.png",dpi=150)
