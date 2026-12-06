import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
d=16.2218
ang=[(k*45+s*d)%360 for k in range(8) for s in (1,-1)]
order=np.argsort(ang); ang=[ang[i] for i in order]
lab=[f"{a:.0f}°" for a in ang]
fig,axs=plt.subplots(1,2,figsize=(14,7))
for ax,t in zip(axs,["Kopplungsmatrix K (16×16): noch nicht belegt","Aktivierungsmatrix A (16×16): hängt an den Lagen auf den Bahnen"]):
    M=np.zeros((16,16))
    for i in range(16):
        for j in range(16):
            if i==j: M[i,j]=.15
            elif abs(((ang[i]-ang[j]+180)%360)-180)>179: M[i,j]=1
    ax.imshow(M,cmap="Reds",vmin=0,vmax=1.2)
    for i in range(16):
        for j in range(16):
            if i!=j and M[i,j]<1: ax.text(j,i,"?",ha="center",va="center",fontsize=7,color="gray")
            if M[i,j]==1: ax.text(j,i,"H",ha="center",va="center",fontsize=8,color="white",weight="bold")
    ax.set_xticks(range(16)); ax.set_yticks(range(16)); ax.set_xticklabels(lab,rotation=90,fontsize=7); ax.set_yticklabels(lab,fontsize=7)
    ax.set_title(t,fontsize=10)
fig.text(.5,.02,"H = Bahnpartner (gegenüber, hart, immer verschränkt). ? = offen. Lagen der Sonden zufällig auf ihren Bahnen (Lesart a: Entropie der Lagen).",ha="center",fontsize=9)
plt.savefig(OUT+"/matrizen_16x16.png",dpi=150,bbox_inches="tight")
