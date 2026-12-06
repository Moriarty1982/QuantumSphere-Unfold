# Erkundung Punkt 30 (Marc 20:00, Karte „Doppelumlauf als Spinor deuten“).
# Umlauf p → q → q⊕8 → p⊕8 → p mit Kanten-Drehungen exp(θ X_a), θ: 0 → π/2 (X = L oder R, X_a² = −1).
# Hebung in die Spin-Gruppe: Kante ↦ exp(θ·¼ Σ_ij (X_a)_ij γ_i γ_j). Gefragt: Spinor-Vorzeichen nach einem und nach zwei Umläufen.
import os, sys
import numpy as np
from collections import Counter
from scipy.linalg import expm
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'k_viertel.py')).read().split("for n in (8,16):")[0])
lines=[]
def p(*a):
    s=" ".join(str(x) for x in a); print(s); lines.append(s)
S=cd_mult(16); E=np.eye(16)
L=[np.array([S(E[a],E[b]) for b in range(16)]).T for a in range(16)]
R=[np.array([S(E[b],E[a]) for b in range(16)]).T for a in range(16)]
def gammas(n):
    # Clifford-Erzeuger (Jordan-Wigner), γ_iγ_j + γ_jγ_i = 2δ_ij, Dimension 2^(n/2)
    X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1]).astype(complex); I=np.eye(2)
    m=n//2; G=[]
    for k in range(m):
        for P in (X,Y):
            ops=[Z]*k+[P]+[I]*(m-k-1); M=ops[0]
            for o in ops[1:]: M=np.kron(M,o)
            G.append(M)
    return G
def spin_gen(A,G):
    n=len(G); return 0.25*sum(A[i,j]*G[i]@G[j] for i in range(n) for j in range(n) if A[i,j]!=0)
def lift_loop(ops,G):
    U=np.eye(G[0].shape[0],dtype=complex)
    for A in ops: U=expm(np.pi/2*spin_gen(A,G))@U
    return U
def sign(U):
    # +1, −1, ±ω (Chiralität = Produkt aller γ, +1 auf einer Spinor-Hälfte, −1 auf der anderen) oder Eigenwert-Zählung
    d=U.shape[0]
    if np.allclose(U,np.eye(d)): return "+1"
    if np.allclose(U,-np.eye(d)): return "−1"
    G=G4 if d==4 else G16
    w=np.eye(d,dtype=complex)
    for g in G: w=w@g
    if not np.allclose(w@w,np.eye(d)): w=1j*w
    if np.allclose(U,w): return "+ω"
    if np.allclose(U,-w): return "−ω"
    ev=np.linalg.eigvals(U); c=Counter(int(round(np.real(z))) for z in ev) if np.allclose(np.imag(ev),0) else "komplex"
    return f"Involution (+1 ×{c[1]}, −1 ×{c[-1]})" if c!="komplex" else "komplex"
# 1) Im 4-dim Kreis-Raum V = span{e_p, e_q, e_q⊕8, e_p⊕8} (L_d, L_8, R_d, R_8 lassen V fest)
G4=gammas(4); G16=None
res=Counter(); inv=True
for a in range(16):
    for b in range(16):
        if b in (a,a^8): continue
        d=a^b; idx=[a,b,b^8,a^8]
        kern=0 in idx
        for nm,X8,Xd in [("links",L[8],L[d]),("rechts",R[8],R[d]),("gemischt",R[8],L[d])]:
            B8=X8[np.ix_(idx,idx)]; Bd=Xd[np.ix_(idx,idx)]
            inv&=np.allclose(np.abs(X8[:,idx]).sum(axis=0)[[0]],1) and np.allclose(np.linalg.norm(X8[np.ix_(idx,idx)],axis=0),1) and np.allclose(np.linalg.norm(Xd[np.ix_(idx,idx)],axis=0),1)
            ops=[Bd,B8,Bd,B8]
            Hv=B8@Bd@B8@Bd
            U1=lift_loop(ops,G4); U2=U1@U1
            # Dualität der zwei Kanten-Drehungen in V: vertauschen (verschiedene SU(2)-Faktoren) oder antivertauschen (derselbe)
            rel="vertauschen" if np.allclose(B8@Bd,Bd@B8) else ("antivertauschen" if np.allclose(B8@Bd,-Bd@B8) else "weder")
            res[(nm,"Kern-Kreis" if kern else "übrige",sign(Hv),rel,sign(U1),sign(U2))]+=1
p("V = span{e_p, e_q, e_q⊕8, e_p⊕8} bleibt unter X_8, X_d fest:",inv)
p("(Kanten, Kreis, Umlauf in SO(4), Kanten in V, Hebung 1 Umlauf, Hebung 2 Umläufe): Anzahl der 224 geordneten Paare")
for k,v in sorted(res.items()): p("  ",k,":",v)
# Spinor-Bild in V: SO(4) = SU(2)₊ × SU(2)₋ / ±1. Antivertauschende Vierteldrehungen liegen im selben Faktor: Umlauf (j₈ j_d)² = −1 in SU(2),
# in SO(3) = SU(2)/±1 eine volle 360°-Drehung (Identität), −1 ist das Spinor-Vorzeichen; doppelt = 720° = +1.
# 2) Volle 16 Dimensionen (Spinor-Raum 256) für einige Kreise
G16=gammas(16)
r16=Counter()
for (a,b) in [(1,2),(0,3),(1,6),(5,11),(0,9),(3,4)]:
    d=a^b; kern=0 in (a,b,a^8,b^8)
    for nm,X8,Xd in [("links",L[8],L[d]),("gemischt",R[8],L[d])]:
        U1=lift_loop([Xd,X8,Xd,X8],G16); r16[(nm,"Kern-Kreis" if kern else "übrige",sign(U1),sign(U1@U1))]+=1
p("Volle 16 Dimensionen, Spinor-Raum 256 (Stichprobe 6 Kreise): (Kanten, Kreis, Hebung 1 Umlauf, Hebung 2 Umläufe)")
for k,v in sorted(r16.items()): p("  ",k,":",v)
open(os.path.join(OUT,'k_kummer_spinor_out.txt'),'w').write("\n".join(lines)+"\n")
