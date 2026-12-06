import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
b=0.5494056; dl=np.pi/4-np.arctan(b)   # Abstand der Sonden zur Halbachse: so, dass das Paar an L1+ genau M und T ist
def gam(a):
    t=abs(np.tan(a)); v=min(t,1/t) if t>0 else 0.0
    return 1/np.sqrt(1-v*v), v
fig,ax=plt.subplots(figsize=(9.5,9.5))
cols=["#dbe9f6","#f6dede","#f6dede","#dbe9f6"]*2
for k in range(8):
    a=np.linspace(k*np.pi/4,(k+1)*np.pi/4,30); ax.fill(np.r_[0,1.3*np.cos(a)],np.r_[0,1.3*np.sin(a)],color=cols[k],alpha=.5)
names=["E+","L1+","B+","L2+","E−","L1−","B−","L2−"]
n=1; rows=[]
for j in range(8):
    a=j*np.pi/4; c="tab:orange" if j%2 else ("k" if j%4==0 else "purple")
    ax.plot([0,1.3*np.cos(a)],[0,1.3*np.sin(a)],color=c,lw=2 if j%2 else 1.5)
    ax.text(1.42*np.cos(a),1.42*np.sin(a),names[j],ha="center",va="center",color=c,weight="bold")
    r=.85; ps=[]
    for s in (+1,-1):
        aa=a+s*dl; p=np.array([r*np.cos(aa),r*np.sin(aa)]); ps.append(p)
        g,v=gam(aa); rows.append((n,names[j],np.degrees(aa)%360,v,g))
        ax.plot(*p,"o",ms=15,color="white",mec="tab:green",mew=2,zorder=5)
        ax.text(*p,str(n),ha="center",va="center",fontsize=8,zorder=6)
        ax.text(*(p*1.17),f"γ={g:.3f}",ha="center",va="center",fontsize=7.5,color="tab:green")
        n+=1
    ax.plot(*zip(*ps),color="tab:green",lw=1.5,alpha=.6,zorder=4)
ax.text(0,-1.58,f"Sonden mit Masse: nie auf der Lichtlinie. Abstand zur Halbachse {np.degrees(dl):.2f}° (Annahme: Paar an L1+ = M, T).\n"
        "v = t im E-dominanten, v = 1/t im B-dominanten Oktanten; γ = 1/√(1−v²). Verschränkung der 16 untereinander offen.",ha="center",fontsize=8.5)
ax.set_xlim(-1.6,1.6); ax.set_ylim(-1.7,1.6); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("16 Sonden mit Masse: Zeitdilatation γ je Lage")
plt.tight_layout(); plt.savefig(OUT+"/sonden_gamma.png",dpi=150)
for r in rows: print("%2d %-4s %7.2f°  v=%.4f  γ=%.4f"%r)
