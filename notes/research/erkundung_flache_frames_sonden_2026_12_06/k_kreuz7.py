# Erkundung Punkt 19: 7D-Kreuzprodukt aus den Oktonionen (Levi-Civita-artiges Symbol phi_ijk)
import os, sys, itertools
import numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'k_viertel.py')).read().split("for n in (8,16):")[0])

def struct(n):
    m=cd_mult(n); E=np.eye(n)
    return np.array([[m(E[i],E[j]) for j in range(n)] for i in range(n)])  # C[i,j,k]
lines=[]
def p(*a):
    s=" ".join(str(x) for x in a); print(s); lines.append(s)

C=struct(8)
phi=C[1:,1:,1:]          # phi[i,j,k] = <e_i e_j, e_k>, i,j,k = 1..7
p("phi: Einträge != 0:", int(np.sum(np.abs(phi)>1e-9)), " Werte:", sorted(set(int(v) for v in np.round(phi[np.abs(phi)>1e-9]))))
anti=all(np.allclose(phi,-phi.transpose(t)) for t in [(1,0,2),(0,2,1),(2,1,0)])
p("voll antisymmetrisch:", anti)
tri=[t for t in itertools.combinations(range(7),3) if abs(phi[t])>1e-9]
p("Tripel (Fano-Geraden), Indizes 1..7:", [(a+1,b+1,c+1,int(round(phi[a,b,c]))) for a,b,c in tri], "Anzahl", len(tri), "von 35")
# jedes Paar i!=j hat genau einen dritten Partner
cnt=[[int(np.sum(np.abs(phi[i,j])>1e-9)) for j in range(7)] for i in range(7)]
p("7x7: Zahl der Partner k je Paar (i,j):", set(cnt[i][j] for i in range(7) for j in range(7) if i!=j), "Diagonale:", set(cnt[i][i] for i in range(7)))
# Kreuzprodukt
cross=lambda a,b: np.einsum('i,j,ijk->k',a,b,phi)
rng=np.random.default_rng(1); err=0; errJ=0
for _ in range(2000):
    a,b,c=rng.normal(size=(3,7))
    x=cross(a,b)
    err=max(err,abs(x@x-(a@a)*(b@b)+(a@b)**2), abs(x@a), abs(x@b))
    errJ=max(errJ,np.linalg.norm(cross(a,cross(b,c))+cross(b,cross(c,a))+cross(c,cross(a,b))))
p("|a×b|² = |a|²|b|² − (a·b)², a×b ⊥ a,b: max. Fehler", f"{err:.1e}")
p("Jacobi-Identität verletzt (max. Norm):", f"{errJ:.3f}", "(=> keine Lie-Algebra, anders als 3D)")
# Kontraktion
d=np.eye(7)
lhs=np.einsum('ijk,ilm->jklm',phi,phi)
dd=np.einsum('jl,km->jklm',d,d)-np.einsum('jm,kl->jklm',d,d)
psi=lhs-dd
p("phi_ijk phi_ilm = δδ − δδ + ψ_jklm; ψ voll antisymmetrisch:",
  all(np.allclose(psi,-psi.transpose(t)) for t in [(1,0,2,3),(0,2,1,3),(0,1,3,2)]),
  " Vierer mit ψ != 0:", len([q for q in itertools.combinations(range(7),4) if abs(psi[q])>1e-9]), "von 35")
p("Komplement-Prüfung: jeder ψ-Vierer = Komplement einer Fano-Geraden:",
  sorted(tuple(sorted(set(range(7))-set(q))) for q in itertools.combinations(range(7),4) if abs(psi[q])>1e-9)==sorted(tri))
# 7x7-Matrizen Phi_k
p("Matrizen (Φ_k)_ij = φ_ijk: antisymmetrisch 7×7, Ränge:", [int(np.linalg.matrix_rank(phi[:,:,k])) for k in range(7)])
# Symmetriegruppe: Lie-Algebra {A in so(7): A erhält phi}
basis=[]
for i,j in itertools.combinations(range(7),2):
    A=np.zeros((7,7)); A[i,j]=1; A[j,i]=-1; basis.append(A)
M=np.array([(np.einsum('ai,ajk->ijk',A,phi)+np.einsum('aj,iak->ijk',A,phi)+np.einsum('ak,ija->ijk',A,phi)).ravel() for A in basis]).T
p("so(7) hat Dim. 21; Unteralgebra, die φ erhält: Dim.", 21-np.linalg.matrix_rank(M), "(= G₂)")
# Vergleich echtes 7D-Levi-Civita
p("Echtes 7D-Levi-Civita ε_{i1..i7}: 7 Indizes, 5040 Einträge != 0; Kreuzprodukt aus ε hätte 6 Argumente. φ hat 3 Indizes, 42 Einträge != 0.")
# Sedenionen: geht ein 15D-Kreuzprodukt?
C16=struct(16); phi15=C16[1:,1:,1:]
cr15=lambda a,b: np.einsum('i,j,ijk->k',a,b,phi15)
e15=0; ortho=0
for _ in range(500):
    a,b=rng.normal(size=(2,15)); x=cr15(a,b)
    e15=max(e15,abs(x@x-(a@a)*(b@b)+(a@b)**2)); ortho=max(ortho,abs(x@a),abs(x@b))
p("Sedenionen, Im(ab) in 15D: antisymmetrisch:", np.allclose(phi15,-phi15.transpose(1,0,2)), " senkrecht max.", f"{ortho:.1e}",
  " Norm-Identität max. Fehler", f"{e15:.2f}", "(=> kein Kreuzprodukt in 15D; nur 3 und 7)")
# Bezug Punkt 16: 42 = Paare i != j
p("Bezug Punkt 16: 42 Einträge φ != 0 = 42 geordnete Paare (i,j), i != j, je genau ein e_k = ±e_i e_j")
open(os.path.join(OUT,'k_kreuz7_out.txt'),'w').write("\n".join(lines)+"\n")

# Grafik: Fano-Ebene + 7x7-Tafel e_i × e_j = ±e_k
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig,(a1,a2)=plt.subplots(1,2,figsize=(14,6.6))
# Fano: Punkte nach Lage 1..7 (Dreieck + Mitten + Zentrum)
P={}
corners=[(0,1.0),(-0.866,-0.5),(0.866,-0.5)]
# Zuordnung: Geraden (1,2,3),(1,4,5),(1,6,7),(2,4,6),(2,5,7),(3,4,7),(3,5,6); Zentrum = 1? wähle 4 Kanten-Geraden
# Suche Zuordnung per Brute force: Ecken A,B,C, Mitten AB,BC,CA, Zentrum; Geraden: 3 Seiten, 3 Mediane, Kreis
pos={'A':corners[0],'B':corners[1],'C':corners[2],
     'AB':((corners[0][0]+corners[1][0])/2,(corners[0][1]+corners[1][1])/2),
     'BC':(0,-0.5),'CA':((corners[2][0]+corners[0][0])/2,(corners[2][1]+corners[0][1])/2),'Z':(0,0)}
geo=[('A','AB','B'),('B','BC','C'),('C','CA','A'),('A','Z','BC'),('B','Z','CA'),('C','Z','AB'),('AB','BC','CA')]
L=[set(t) for t in [(a+1,b+1,c+1) for a,b,c in tri]]
names=list(pos)
for perm in itertools.permutations(range(1,8)):
    mp=dict(zip(names,perm))
    if sorted(map(sorted,[[mp[x] for x in g] for g in geo]))==sorted(map(sorted,L)): break
for g in geo[:6]:
    xs=[pos[x][0] for x in (g[0],g[2])]; ys=[pos[x][1] for x in (g[0],g[2])]; a1.plot(xs,ys,color="#3a6ea5",lw=1.5)
a1.add_patch(plt.Circle((0,0),0.5,fill=False,color="#3a6ea5",lw=1.5))
for x,(px,py) in pos.items():
    a1.add_patch(plt.Circle((px,py),0.09,color="white",ec="black",zorder=3))
    a1.text(px,py,f"e{mp[x]}",ha="center",va="center",fontsize=11,zorder=4)
a1.set_xlim(-1.1,1.1); a1.set_ylim(-0.8,1.2); a1.set_aspect("equal"); a1.axis("off")
a1.set_title("Fano-Ebene: 7 Richtungen, 7 Geraden = 7 Tripel mit φ_ijk = ±1\n(jedes Paar liegt auf genau einer Geraden)",fontsize=11)
T=np.zeros((7,7)); lab=[["" for _ in range(7)] for _ in range(7)]
for i in range(7):
    for j in range(7):
        if i==j: lab[i][j]="0"; continue
        k=int(np.argmax(np.abs(phi[i,j]))); s=int(round(phi[i,j,k])); T[i,j]=s
        lab[i][j]=("+" if s>0 else "−")+f"e{k+1}"
a2.imshow(T,cmap="RdBu_r",vmin=-1.6,vmax=1.6)
for i in range(7):
    for j in range(7): a2.text(j,i,lab[i][j],ha="center",va="center",fontsize=10)
a2.set_xticks(range(7)); a2.set_xticklabels([f"e{j+1}" for j in range(7)]); a2.set_yticks(range(7)); a2.set_yticklabels([f"e{i+1}" for i in range(7)])
a2.set_title("7×7-Tafel e_i × e_j = Σ_k φ_ijk e_k\n42 Einträge ±1, Diagonale 0, antisymmetrisch",fontsize=11)
fig.text(0.5,0.01,"φ_ijk: 3 Indizes (nicht das 7-Index-ε); |a×b|² = |a|²|b|² − (a·b)² exakt; Jacobi verletzt; Symmetriegruppe G₂ (Dim. 14 von so(7) = 21); in 15D (Sedenionen) kein Kreuzprodukt.",ha="center",fontsize=9.5)
plt.tight_layout(rect=(0,0.04,1,1)); plt.savefig(os.path.join(OUT,"kreuz7_fano.png"),dpi=130)
