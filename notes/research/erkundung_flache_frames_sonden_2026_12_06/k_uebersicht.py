# Übersichtsgrafik des Aufbaus (Punkte 1–18)
import os, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
b=0.5494056; d=np.pi/4-np.arctan(b)
fig=plt.figure(figsize=(16,15))
# (1) Ebene
ax=fig.add_axes([0.02,0.50,0.46,0.46])
cols=["#dbe9f6","#f6dede","#f6dede","#dbe9f6"]*2
for k in range(8):
    a=np.linspace(k*np.pi/4,(k+1)*np.pi/4,30); ax.fill(np.r_[0,1.2*np.cos(a)],np.r_[0,1.2*np.sin(a)],color=cols[k],alpha=.5)
    m=(k+.5)*np.pi/4; ax.text(1.12*np.cos(m),1.12*np.sin(m),str(k+1),color="gray",ha="center",va="center")
for k in range(4):
    a=k*np.pi/4; c="tab:orange" if k%2 else ("k" if k==0 else "purple")
    ax.plot([-1.25*np.cos(a),1.25*np.cos(a)],[-1.25*np.sin(a),1.25*np.sin(a)],color=c,lw=1.8 if k%2 else 1.2)
th=np.linspace(0,2*np.pi,200)
ax.fill(.1*np.cos(th),.1*np.sin(th),color="k"); ax.plot(.35*np.cos(th),.35*np.sin(th),"--",color="tab:green")
A=[k*np.pi/4+s*d for k in range(8) for s in (1,-1)]
for a in A:
    ax.plot(.95*np.cos(a),.95*np.sin(a),"o",color="tab:green",ms=7); ax.plot(.35*np.cos(a),.35*np.sin(a),"o",color="tab:green",ms=4,alpha=.6)
    ax.plot([.95*np.cos(a),.38*np.cos(a)],[.95*np.sin(a),.38*np.sin(a)],color="tab:green",lw=.5,alpha=.5)
for n,t,c in [("R",0,"tab:blue"),("M",b,"tab:green"),("P",1,"tab:orange"),("T",1/b,"tab:red")]:
    a=np.arctan(t); ax.text(1.32*np.cos(a),1.32*np.sin(a),n,color=c,fontsize=15,weight="bold",ha="center",va="center")
ax.text(0,-1.45,"E/B-Ebene: 2 Achsen + 2 Lichtlinien = 8 Oktanten; R, M, P, T bei t = 0, β, 1, 1/β.\n16 Sonden (je 2 pro Oktant), wandern zum Kern; erste Schale lenkt um, durch den Kern läuft nichts.",ha="center",fontsize=9)
ax.set_xlim(-1.5,1.5); ax.set_ylim(-1.6,1.45); ax.set_aspect("equal"); ax.axis("off"); ax.set_title("① Bild: Oktanten, Frames, Sonden, Schale, Kern",fontsize=12)
# (2) ternäre Matrix
ax=fig.add_axes([0.55,0.53,0.40,0.40])
ang=sorted([(np.degrees(a))%360 for a in A]); M=np.full((16,16),np.nan)
rng=np.random.default_rng(1)
for i in range(16):
    for j in range(16):
        if i==j: M[i,j]=1
        elif abs(((ang[i]-ang[j]+180)%360)-180)>179: M[i,j]=1
for i in range(16):
    for j in range(16):
        if np.isnan(M[i,j]): ax.text(j,i,"?",ha="center",va="center",fontsize=7,color="gray")
        elif i!=j: ax.text(j,i,"H",ha="center",va="center",fontsize=8,color="white",weight="bold")
ax.imshow(np.nan_to_num(M,nan=0),cmap="Reds",vmin=-.2,vmax=1.3)
ax.set_xticks([]); ax.set_yticks([])
ax.set_title("② 16×16: Kopplung K und Aktivierung A ∈ {−1, 0, +1}\nH = Bahnpartner (hart), ? = lageabhängig, noch offen",fontsize=11)
ax.text(7.5,17.6,"Zeit positiv nach Rahmenwechsel ⇔ jede Schleife trägt gerade Zahl von −1",ha="center",fontsize=9)
# (3) Doppeldrehungen
ax=fig.add_axes([0.06,0.08,0.40,0.32])
labs=["L(e_i)² = −1\n(Halbdrehung)","M² = −1\n(Vierteldrehung)","Assessor-Paare\n(Nullteiler)"]
v8=[7,42,0]; v16=[15,126,84]; x=np.arange(3)
ax.bar(x-.2,v8,.4,label="Oktonionen 𝕆 (8)",color="#9ecae1"); ax.bar(x+.2,v16,.4,label="Sedenionen 𝕊 (16)",color="#3182bd")
for xi,(p,q) in enumerate(zip(v8,v16)): ax.text(xi-.2,p+2,str(p),ha="center"); ax.text(xi+.2,q+2,str(q),ha="center")
ax.set_xticks(x); ax.set_xticklabels(labs,fontsize=9); ax.legend(fontsize=9)
ax.set_title("③ Zwei Vierteldrehungen L(e_i)L(e_j)",fontsize=12)
ax.text(1,-62,"−1 ↔ Halbdrehung (Zeitumkehr, per Rahmenwechsel aufhebbar)   +1 ↔ fester Teil an den Assessor-Paaren   0 ↔ Nullteiler-Produkte\n"
        "𝕊: 84 Nullteiler-Diagonalen, 336 Paare x·y = 0, nur 14 Einheiten; e₀, e₈ (Kern) frei.\nAssessor-Paare: 8 zeitfreie Richtungen (M = ±1) + 8 mit der Zeit (Vierteldrehung).",ha="center",fontsize=8.5)
ax.spines[['top','right']].set_visible(False)
# (4) 8 ⊗ 2
ax=fig.add_axes([0.55,0.06,0.40,0.36]); ax.axis("off"); ax.set_xlim(0,10); ax.set_ylim(0,8)
ax.set_title("④ 16 = 8 ⊗ 2 (Cayley-Dickson-Paare (e_k, e_{k+8}))",fontsize=12)
ax.add_patch(Rectangle((0.5,2.5),4,4,fc="#c6dbef",ec="k")); ax.text(2.5,4.5,"X\n8×8\n(Oktonionen-Teil)",ha="center",va="center")
ax.text(5.1,4.5,"⊗",fontsize=26,ha="center",va="center")
ax.add_patch(Rectangle((6,3.5),2,2,fc="#fdd0a2",ec="k")); ax.text(7,4.5,"Y\n2×2",ha="center",va="center")
ax.text(7,3.1,"Kern-Paar (e₀, e₈)\nmit der Zeit e₀",ha="center",va="top",fontsize=9,color="tab:red")
ax.text(5,1.4,"L(e₈) = X ⊗ J,  J = [[0, −1], [1, 0]]: einzige Vierteldrehung als reines Produkt\n"
        "Doppeldrehungen: 14 Paare L(e_i)L(e_{i+8}) rein X⊗Y, alle übrigen 196 genau X₁⊗Y₁ + X₂⊗Y₂",ha="center",fontsize=9)
fig.suptitle("Erkundung „Frames im flachen Vier-Sektoren-Bild“ – Stand 06.12.2026 (ohne H-Nummer)",fontsize=15,y=1.03)
plt.savefig(os.path.join(OUT,"uebersicht.png"),dpi=130,bbox_inches="tight")
