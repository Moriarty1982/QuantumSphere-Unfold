# Erkundung Punkt 32 (Marc 20:07, Karte „Warum links? prüfen“).
# Gibt etwas im Bild vor, dass die Kanten Linksmultiplikationen L_a sind (Punkt 31) und nicht R_a oder gemischt (Tafel, Punkt 28)?
# Kandidaten: (A) G selbst (Verflechtung H288), (B) Konjugation x ↦ x̄ (Spiegel), (C) Kern/E-B/M-T über e8, (D) Spin-Hebung.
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
G=-0.5*L[8]-R[8]; Gm=-0.5*R[8]-L[8]   # G und sein Spiegelbild (L ↔ R)
def in_span(X,fam):
    A=np.array([f.ravel() for f in fam]).T; c,*_=np.linalg.lstsq(A,X.ravel(),rcond=None); return np.linalg.norm(A@c-X.ravel())<1e-9
D=[d for d in range(1,16) if d!=8]
p("(A) Verflechtung: [G, X_a] wieder in der Familie {X_b} (alle a = 1..15)?")
for gn,g in (("G = −½L8 − R8",G),("Spiegel G' = −½R8 − L8",Gm)):
    for fn,F in (("L",L),("R",R)):
        ok=sum(in_span(g@F[a]-F[a]@g,F[1:]) for a in range(1,16))
        p(f"   {gn}, Familie {fn}: {ok} von 15")
# Fluss: exp(θG) X_a exp(−θG) in span X?
th=0.37
for fn,F in (("L",L),("R",R)):
    U=expm(th*G); ok=sum(in_span(U@F[a]@U.T,F[1:]) for a in range(1,16))
    p(f"   Fluss exp(θG) (θ = 0,37) trägt Familie {fn} in sich: {ok} von 15")
p("")
C=np.diag([1]+[-1]*15)
p("(B) Konjugation C: x ↦ x̄. C L_a C = −R_a für alle a ≥ 1:",all(np.allclose(C@L[a]@C,-R[a]) for a in range(1,16)),
  "; C G C = −G' (Spiegel-G, Vorzeichen):",np.allclose(C@G@C,-Gm), "; C G C = −G:",np.allclose(C@G@C,-G))
p("    ⇒ der Spiegel tauscht linke und rechte Kanten und zugleich G mit seinem Spiegelbild: die Paarung bleibt.")
p("")
# (C) Kanten-Paarung je Variante mit G und G': gleiche Hebung?
X_=np.array([[0,1],[1,0]],complex); Y_=np.array([[0,-1j],[1j,0]]); Z_=np.diag([1,-1]).astype(complex); I2=np.eye(2)
G16=[]
for k in range(8):
    for P_ in (X_,Y_):
        ops=[Z_]*k+[P_]+[I2]*(7-k); M=ops[0]
        for o in ops[1:]: M=np.kron(M,o)
        G16.append(M)
def gen(A): return 0.25*sum(A[i,j]*G16[i]@G16[j] for i in range(16) for j in range(16) if A[i,j]!=0)
lift={(n,a):expm(np.pi/2*gen(M[a])) for n,M in (("L",L),("R",R)) for a in range(1,16)}
UG=expm(2*np.pi*gen(G)); UGm=expm(2*np.pi*gen(Gm))
p("(C) Hebung eines Umlaufs gegen volle Drehung von G bzw. G' (alle 224):")
for nm,k8,kd in (("links","L","L"),("rechts","R","R"),("gemischt R8/L_d","R","L"),("gemischt L8/R_d","L","R")):
    c=Counter()
    for a in range(16):
        for b in range(16):
            if b in (a,a^8): continue
            d=a^b; U=lift[(k8,8)]@lift[(kd,d)]@lift[(k8,8)]@lift[(kd,d)]
            c[("= G" if np.allclose(U,UG) else "")+("= G'" if np.allclose(U,UGm) else "")+("weder" if not (np.allclose(U,UG) or np.allclose(U,UGm)) else "")]+=1
    p(f"   Kanten {nm}: {dict(c)}")
p("")
# (D) E/B bzw. M/T über e8: die Bahnpaar-Kante ist L8 oder R8; G enthält beide. Welche ist „Drehung von G“ im Kern?
K=[0,8]
p("(D) Auf dem Kern span{e0,e8}: G =",np.round(G[np.ix_(K,K)],3).tolist(),"; L8 =",L[8][np.ix_(K,K)].tolist(),"; R8 =",R[8][np.ix_(K,K)].tolist())
Q=[i for i in range(16) if i not in K]
p("    Auf den 14 Richtungen: G = c·L8 mit c =",
  [round(float(np.sum(G[np.ix_(Q,Q)]*L[8][np.ix_(Q,Q)])/np.sum(L[8][np.ix_(Q,Q)]**2)),4)],
  "; Rest:",round(float(np.linalg.norm(G[np.ix_(Q,Q)]-(np.sum(G[np.ix_(Q,Q)]*L[8][np.ix_(Q,Q)])/np.sum(L[8][np.ix_(Q,Q)]**2))*L[8][np.ix_(Q,Q)])),6),
  "; R8 = −L8 auf den Richtungen:",np.allclose(R[8][np.ix_(Q,Q)],-L[8][np.ix_(Q,Q)]))
open(os.path.join(OUT,'k_kummer_warum_links_out.txt'),'w').write("\n".join(lines)+"\n")
