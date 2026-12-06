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
n=1
for j in range(4):
    for s in (1,-1):
        aa=j*np.pi/4+s*dl; c="tab:blue" if abs(np.cos(aa))>abs(np.sin(aa)) else "tab:red"
        ax.plot([np.cos(aa),-np.cos(aa)],[np.sin(aa),-np.sin(aa)],color=c,lw=2.5)
        for sg in (1,-1): ax.plot(sg*.95*np.cos(aa),sg*.95*np.sin(aa),"o",ms=12,color=c,zorder=5)
        ax.text(1.1*np.cos(aa),1.1*np.sin(aa),f"S{n}",ha="center",va="center",color=c,weight="bold")
        ax.text(-1.1*np.cos(aa),-1.1*np.sin(aa),f"S{n}",ha="center",va="center",color=c,weight="bold",alpha=.6)
        n+=1
ax.plot(0,0,"*",ms=22,color="k",zorder=6)
ax.text(0,-1.55,"Je Vierer heben sich die Raumimpulse auf (Spiegel- und Punktsymmetrie): beide Vierer ruhen.\nMasse je Vierer = Summe der γ: 12,20 m (Lesart r70) bzw. 8,97 m (v = t); beide Vierer gleich, J_B tauscht sie.",ha="center",fontsize=9)
ax.set_xlim(-1.5,1.5); ax.set_ylim(-1.7,1.4); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Zwei Vierer: E-dominant (S1, S2, S4, S7) und B-dominant (S3, S5, S6, S8)")
plt.tight_layout(); plt.savefig(OUT+"/zwei_vierer.png",dpi=150)
