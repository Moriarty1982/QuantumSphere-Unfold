import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np, itertools
fig,ax=plt.subplots(figsize=(9,9))
cols=["#dbe9f6","#f6dede","#f6dede","#dbe9f6"]*2
for k in range(8):
    a=np.linspace(k*np.pi/4,(k+1)*np.pi/4,30); ax.fill(np.r_[0,np.cos(a)],np.r_[0,np.sin(a)],color=cols[k],alpha=.4)
names=["E+","L1+","B+","L2+","E−","L1−","B−","L2−"]
P=[np.array([np.cos(j*np.pi/4),np.sin(j*np.pi/4)]) for j in range(8)]
style={1:("tab:green","45° (8 Wege, Nachbar)"),2:("tab:blue","90° (8 Wege)"),3:("tab:purple","135° (8 Wege)"),4:("k","180° (4 Wege, durch den Kern)")}
done=set()
for i,j in itertools.combinations(range(8),2):
    s=min((j-i)%8,(i-j)%8); c,l=style[s]
    ax.plot(*zip(P[i],P[j]),color=c,lw=1.6,alpha=.8,label=l if s not in done else None); done.add(s)
for j,p in enumerate(P):
    c="tab:orange" if j%2 else ("k" if j%4==0 else "purple")
    ax.plot(*p,"o",ms=16,color=c,zorder=5); ax.text(*(1.12*p),names[j],ha="center",va="center",weight="bold",color=c)
ax.legend(loc="lower center",bbox_to_anchor=(.5,-.12),ncol=2,fontsize=9)
ax.set_xlim(-1.25,1.25); ax.set_ylim(-1.25,1.25); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("8 Extrempunkte, jeder will zu einem der 7 anderen: 28 Wege, 4 Längen")
plt.savefig(OUT+"/extrempunkte_wege.png",dpi=150,bbox_inches="tight")
