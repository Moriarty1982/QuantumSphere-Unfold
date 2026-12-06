# Erkundung Punkt 31 (Marc 20:03, Karte „Händigkeit mit G verbinden“).
# Volle 16 Dimensionen, Spinor-Raum 256, Chiralität ω = Produkt aller 16 γ (ω² = 1).
# (a) Hebung aller 224 Umläufe p → q → q⊕8 → p⊕8 für Kanten links / rechts / gemischt: welche Chiralität sieht +1?
# (b) G = −L(e8)(½ + J) = −½L(e8) − R(e8) (H288): Hebung von exp(θG) bis zur vollen Drehung, Lage gegen ω.
import os, sys
import numpy as np
from collections import Counter
from scipy.linalg import expm
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
here=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(here,'k_viertel.py')).read().split("for n in (8,16):")[0])
lines=[]
def p(*a):
    s=" ".join(str(x) for x in a); print(s); lines.append(s)
S=cd_mult(16); E=np.eye(16)
L=[np.array([S(E[a],E[b]) for b in range(16)]).T for a in range(16)]
R=[np.array([S(E[b],E[a]) for b in range(16)]).T for a in range(16)]
X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1]).astype(complex); I2=np.eye(2)
G16=[]
for k in range(8):
    for P_ in (X,Y):
        ops=[Z]*k+[P_]+[I2]*(7-k); M=ops[0]
        for o in ops[1:]: M=np.kron(M,o)
        G16.append(M)
w=np.eye(256,dtype=complex)
for g in G16: w=w@g
if not np.allclose(w@w,np.eye(256)): w=1j*w
Pm=(np.eye(256)-w)/2; Pp=(np.eye(256)+w)/2
def gen(A): return 0.25*sum(A[i,j]*G16[i]@G16[j] for i in range(16) for j in range(16) if A[i,j]!=0)
lift={}
for nm,M in (("L",L),("R",R)):
    for a in range(1,16): lift[(nm,a)]=expm(np.pi/2*gen(M[a]))
def cls(U):
    if np.allclose(U,np.eye(256)): return "+1"
    if np.allclose(U,-np.eye(256)): return "−1"
    if np.allclose(U,w): return "+ω (Zeit + auf ω=+1)"
    if np.allclose(U,-w): return "−ω (Zeit + auf ω=−1)"
    a=np.allclose(U@Pp,Pp); b=np.allclose(U@Pm,Pm)
    return f"anders (auf ω=+1 identisch: {a}, auf ω=−1 identisch: {b})"
p("Chiralität ω: ω² = 1:",np.allclose(w@w,np.eye(256)),"; Spur ω =",round(np.trace(w).real,6))
for nm,k8,kd in (("links","L","L"),("rechts","R","R"),("gemischt (Bahnpaar rechts, Oktant links)","R","L")):
    c=Counter()
    for a in range(16):
        for b in range(16):
            if b in (a,a^8): continue
            d=a^b; kern=0 in (a,b,a^8,b^8)
            U=lift[(k8,8)]@lift[(kd,d)]@lift[(k8,8)]@lift[(kd,d)]
            c[("Kern-Kreis" if kern else "übrige",cls(U))]+=1
    p(f"Kanten {nm}:")
    for k,v in sorted(c.items()): p("   ",k,":",v)
# G
G=-0.5*L[8]-R[8]
p("")
p("G = −½L(e8) − R(e8): schief:",np.allclose(G,-G.T),"; Eigenwerte i·",sorted(Counter(np.round(np.linalg.eigvals(G).imag,6)).items()))
Gh=gen(G)
p("Ĝ vertauscht mit ω:",np.allclose(Gh@w,w@Gh))
for th,lab in ((2*np.pi,"2π"),(4*np.pi,"4π")):
    p(f"   Hebung exp({lab}·Ĝ):",cls(expm(th*Gh)),"; im Vektorbild exp(",lab,"G) = 1:",np.allclose(expm(th*G),np.eye(16)))
# Händigkeit von G auf den zwei Chiralitäten: Spektrum von iĜ je Hälfte
ev=np.linalg.eigvalsh(1j*Gh)
for nm,P_ in (("ω=+1",Pp),("ω=−1",Pm)):
    Q=np.linalg.eigh(P_)[1][:,128:]
    e=np.linalg.eigvalsh(Q.conj().T@(1j*Gh)@Q)
    p(f"   iĜ auf {nm}: Spur {round(np.trace(Q.conj().T@(1j*Gh)@Q).real,6)}, Eigenwerte",sorted(Counter(np.round(e,4)).items()))
# direkter Vergleich: Umlauf mit linken Kanten = Hebung der vollen G-Drehung?
U2pi=expm(2*np.pi*Gh); n_eq=0; n_inv=0
for a in range(16):
    for b in range(16):
        if b in (a,a^8): continue
        d=a^b
        U=lift[("L",8)]@lift[("L",d)]@lift[("L",8)]@lift[("L",d)]
        n_eq+=np.allclose(U,U2pi); n_inv+=np.allclose(U,np.linalg.inv(U2pi))
p(f"Umlauf mit linken Kanten = Hebung von exp(2πG): {n_eq} von 224 (unabhängig von der γ-Konvention)")
open(os.path.join(OUT,'k_kummer_hand_out.txt'),'w').write("\n".join(lines)+"\n")
