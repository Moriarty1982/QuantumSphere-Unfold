import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
b=0.5494056; dl=np.pi/4-np.arctan(b)
fig,ax=plt.subplots(figsize=(9,9))
cols=["#dbe9f6","#f6dede","#f6dede","#dbe9f6"]*2
for k in range(8):
    a=np.linspace(k*np.pi/4,(k+1)*np.pi/4,30); ax.fill(np.r_[0,1.3*np.cos(a)],np.r_[0,1.3*np.sin(a)],color=cols[k],alpha=.5)
names=["E+","L1+","B+","L2+","E−","L1−","B−","L2−"]
for j in range(8):
    a=j*np.pi/4; c="tab:orange" if j%2 else ("k" if j%4==0 else "purple")
    ax.plot([0,1.3*np.cos(a)],[0,1.3*np.sin(a)],color=c,lw=2 if j%2 else 1.5)
    ax.text(1.42*np.cos(a),1.42*np.sin(a),names[j],ha="center",va="center",color=c,weight="bold")
    for s in (1,-1):
        aa=a+s*dl
        for r,al in [(.95,1),(.6,.6),(.3,.35)]:
            ax.plot(r*np.cos(aa),r*np.sin(aa),"o",ms=11*r+3,color="tab:green",alpha=al,zorder=5)
        ax.annotate("",xy=(.18*np.cos(aa),.18*np.sin(aa)),xytext=(.9*np.cos(aa),.9*np.sin(aa)),
                    arrowprops=dict(arrowstyle="->",color="tab:green",lw=1,alpha=.7))
    for r in (.95,.6,.3):
        p=[r*np.cos(a+dl),r*np.sin(a+dl)]; q=[r*np.cos(a-dl),r*np.sin(a-dl)]
        ax.plot([p[0],q[0]],[p[1],q[1]],color="tab:green",lw=1,alpha=.5)
ax.plot(0,0,"*",ms=22,color="k",zorder=6); ax.text(.05,-.12,"Kern",fontsize=11)
ax.text(0,-1.58,"Sonden wandern bei festem Winkel auf den Kern zu: γ bleibt gleich, der Abstand im Paar schrumpft,\nam Kern fallen alle 16 zusammen.",ha="center",fontsize=9)
ax.set_xlim(-1.6,1.6); ax.set_ylim(-1.7,1.6); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("16 Sonden wandern entlang ihrer Halbachsen zum Kern")
plt.tight_layout(); plt.savefig(OUT+"/sonden_wandern.png",dpi=150)
