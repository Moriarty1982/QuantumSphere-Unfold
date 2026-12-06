import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np, itertools, collections
d=16.2218
A=sorted([(k*45+s*d)%360 for k in range(8) for s in (1,-1)])
def cross(a,b):
    lo,hi=sorted((a,b));
    if hi-lo>180: lo,hi=hi,lo+360
    return sum(1 for m in range(0,720,45) if lo<m<hi), round(min(hi-lo,360-(hi-lo)),2)
C=collections.Counter()
E=[]
for i,j in itertools.combinations(range(16),2):
    n,dl=cross(A[i],A[j]); C[(dl,n)]+=1; E.append((i,j,dl,n))
out=["Startpunkte: "+", ".join(f"{a:.1f}°" for a in A),"Klassen (Winkelabstand, gekreuzte Grenzen): Anzahl Wege"]
for (dl,n),c in sorted(C.items()): out.append(f"  {dl:7.2f}°  {n} Grenzen: {c}")
out.append(f"Summe: {sum(C.values())}")
print("\n".join(out)); open(OUT+"/k_16wege_out.txt","w").write("\n".join(out)+"\n")
fig,ax=plt.subplots(figsize=(9,9))
for k in range(8):
    a=np.radians(k*45); ax.plot([0,1.1*np.cos(a)],[0,1.1*np.sin(a)],color="tab:orange" if k%2 else "gray",lw=1)
cm={0:"tab:green",1:"tab:blue",2:"tab:purple",3:"tab:red",4:"k"}
P=[np.array([np.cos(np.radians(a)),np.sin(np.radians(a))]) for a in A]
seen=set()
for i,j,dl,n in E:
    ax.plot(*zip(P[i],P[j]),color=cm[n],lw=1.8 if n==0 else .8,alpha=.9 if n==0 else .45,label=f"{n} Grenzen gekreuzt" if n not in seen else None); seen.add(n)
for k,p in enumerate(P): ax.plot(*p,"o",ms=9,color="tab:green",zorder=5)
ax.legend(loc="lower center",bbox_to_anchor=(.5,-.1),ncol=5,fontsize=8)
ax.set_xlim(-1.2,1.2); ax.set_ylim(-1.2,1.2); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("16 Startpunkte, freie Route zu allen 15 anderen: 120 Wege")
plt.savefig(OUT+"/sechzehn_wege.png",dpi=150,bbox_inches="tight")
