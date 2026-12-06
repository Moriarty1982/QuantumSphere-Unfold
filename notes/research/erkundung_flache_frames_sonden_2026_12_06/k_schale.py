import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
d=16.2218; A=np.radians(sorted([(k*45+s*d)%360 for k in range(8) for s in (1,-1)]))
fig,ax=plt.subplots(figsize=(9,9))
for k in range(8):
    a=np.radians(k*45); ax.plot([0,1.15*np.cos(a)],[0,1.15*np.sin(a)],color="tab:orange" if k%2 else "gray",lw=1,alpha=.6)
th=np.linspace(0,2*np.pi,300)
ax.fill(.12*np.cos(th),.12*np.sin(th),color="k",alpha=.85); ax.text(0,-.2,"Kern\n(nichts läuft durch)",ha="center",fontsize=8)
rs=.38; ax.plot(rs*np.cos(th),rs*np.sin(th),color="tab:green",lw=1.5,ls="--"); ax.text(.0,.42,"erste Schale (alle 15 anderen, gleicher Abstand)",ha="center",fontsize=8,color="tab:green")
for a in A: ax.plot(rs*np.cos(a),rs*np.sin(a),"o",ms=9,color="tab:green",zorder=5)
for a in A: ax.plot(np.cos(a),np.sin(a),"o",ms=7,color="tab:green",alpha=.35)
# Beispiel: Sonde startet bei 16,2° auf der Außenbahn, Ziel 196,2° (gegenüber)
a0=A[0]; start=np.array([np.cos(a0),np.sin(a0)])
# Weg: gerade bis Schale, dann Bogen um den Kern (Umlenkung) über Kopplung, dann hinaus zum Ziel
p1=rs*1.0*np.array([np.cos(a0),np.sin(a0)])
arc=np.linspace(a0,a0+np.pi,60); r_arc=rs*(1-.35*np.sin(np.linspace(0,np.pi,60)))
ax.plot([start[0],p1[0]],[start[1],p1[1]],color="tab:red",lw=2.5)
ax.plot(r_arc*np.cos(arc),r_arc*np.sin(arc),color="tab:red",lw=2.5)
end=np.array([np.cos(a0+np.pi),np.sin(a0+np.pi)]); p2=rs*np.array([np.cos(a0+np.pi),np.sin(a0+np.pi)])
ax.annotate("",xy=end,xytext=p2,arrowprops=dict(arrowstyle="-|>",color="tab:red",lw=2.5))
# Kopplung an eine Schalensonde
mid=a0+np.pi/2; pm=.75*rs*np.array([np.cos(mid),np.sin(mid)])
for ak in (A[4],A[5]):
    q=rs*np.array([np.cos(ak),np.sin(ak)]); ax.plot(*zip(pm,q),color="purple",lw=1.5,ls=":")
ax.text(-.55,.62,"dynamische Kopplung:\nSchwung von Schalen-Sonden",color="purple",fontsize=8,ha="center")
ax.text(start[0]+.03,start[1]+.05,"Start",color="tab:red",fontsize=9); ax.text(end[0]-.15,end[1]-.09,"Ziel",color="tab:red",fontsize=9)
ax.set_xlim(-1.2,1.2); ax.set_ylim(-1.2,1.2); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Umlenkung statt Durchgang: die erste Schale lenkt hart ab")
plt.savefig(OUT+"/schale_umlenkung.png",dpi=150,bbox_inches="tight")
