import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
fig,ax=plt.subplots(figsize=(9,9))
cols=["#dbe9f6","#f6dede","#f6dede","#dbe9f6"]*2
for k in range(8):
    a=np.linspace(k*np.pi/4,(k+1)*np.pi/4,30); ax.fill(np.r_[0,1.3*np.cos(a)],np.r_[0,1.3*np.sin(a)],color=cols[k],alpha=.5)
    m=(k+.5)*np.pi/4; ax.text(1.2*np.cos(m),1.2*np.sin(m),str(k+1),fontsize=13,ha="center",va="center",color="gray")
names=["E+","L1+","B+","L2+","E−","L1−","B−","L2−"]
n=1
for j in range(8):
    a=j*np.pi/4; c="tab:orange" if j%2 else ("k" if j%4==0 else "purple")
    ax.plot([0,1.3*np.cos(a)],[0,1.3*np.sin(a)],color=c,lw=2 if j%2 else 1.5)
    ax.text(1.42*np.cos(a),1.42*np.sin(a),names[j],ha="center",va="center",color=c,weight="bold")
    r=.85; d=.09
    p1=np.array([r*np.cos(a)-d*np.sin(a), r*np.sin(a)+d*np.cos(a)])
    p2=np.array([r*np.cos(a)+d*np.sin(a), r*np.sin(a)-d*np.cos(a)])
    ax.plot(*zip(p1,p2),color="tab:green",lw=2.5)
    for p in (p1,p2):
        ax.plot(*p,"o",ms=13,color="white",mec="tab:green",mew=2,zorder=5)
        ax.text(*p,str(n),ha="center",va="center",fontsize=8,zorder=6); n+=1
ax.text(0,-1.6,"grün: Kreuzverschränkung je Halbachse (bekannt) · Verschränkung der 16 untereinander: offen",ha="center",fontsize=9,color="tab:green")
ax.set_xlim(-1.6,1.6); ax.set_ylim(-1.7,1.6); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("8 Halbachsen × 2 kreuzverschränkte Sonden = 16 Sonden")
plt.tight_layout(); plt.savefig(OUT+"/sechzehn_sonden.png",dpi=150)
