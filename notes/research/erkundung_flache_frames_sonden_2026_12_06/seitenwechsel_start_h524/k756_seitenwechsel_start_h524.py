# H524 (Vorab_H524.md): Nullteiler-Umlauf mit Seitenwechsel am Start als Drehung durch die Zeit
import os, collections
import numpy as np
_SELF=os.path.abspath(__file__); D0=os.path.dirname(os.path.dirname(_SELF))
src=open(os.path.join(D0,'k_gemischt.py')).read().split('# Box-Kites:')[0].replace("_C=os.path.abspath(__file__)","_C=os.path.join(D0,'k_gemischt.py')")
exec(src); lines.clear()
two=[c for c in ca if typ(c)==2]
p(f"Zwei-Index-Kreise: {len(two)}")
I16=np.eye(16,dtype=int)
def key(M): return np.rint(M).astype(int).tobytes()
def closure(gens,cap=None):
    gens=[np.rint(g).astype(int) for g in gens]
    seen={key(I16):I16}; frontier=[I16]
    while frontier:
        nf=[]
        for M in frontier:
            for g in gens:
                N=g@M; k=key(N)
                if k not in seen: seen[k]=N; nf.append(N)
        frontier=nf
        if cap and len(seen)>cap: return None
    return seen
def W(k):
    M=I16.copy(); M[:,0]=0; M[:,k]=0; M[k,0]=1; M[0,k]=-1; return M   # e0 -> e_k, e_k -> -e0
def run(Lx,Rx,verbose=False):
    k0=k1=k2=0; ctrl=0; tr=0; orders=collections.Counter()
    for c in two:
        k=c[0]^c[1]; kp=c[1]^c[2]
        HS=Lx[kp]@Lx[k]@Lx[kp]@Rx[k]
        Y=Lx[kp]@Rx[k]
        D=np.eye(16); D[0,0]=D[k,k]=-1
        ctrl+=np.allclose(HS,D) and np.allclose(HS,Lx[k]@Rx[k])
        # Transport-Kontrolle (Punkt 53): Wechsel an Kante j
        ok=True
        for j in range(4):
            Xs=[]
            for i in range(4):
                a=c[i]^c[(i+1)%4]; Xs.append(Rx[a] if i==j else Lx[a])
            H=Xs[3]@Xs[2]@Xs[1]@Xs[0]; B=np.eye(16)
            for i in range(j): B=Xs[i]@B
            a=c[j]^c[(j+1)%4]
            ok&=np.allclose(H,np.linalg.inv(B)@Lx[a]@Rx[a]@B)
        tr+=ok
        G=closure([Lx[k],Lx[kp],Rx[k],Rx[kp]]); orders[len(G)]+=1
        k1+=key(W(k)) in G
        k2+=np.allclose(Y@Y,HS)
    return ctrl,tr,k1,k2,orders
ctrl,tr,k1,k2,orders=run(L,R)
p(f"Kontrolle H_S = diag(−1 auf e0, e_k) = L_k R_k: {ctrl}/42")
p(f"Kontrolle Transport H_j = B_j⁻¹ (L_a R_a) B_j für alle 4 Lagen: {tr}/42")
p(f"Ordnung von G_c = <L_k, L_k′, R_k, R_k′>: {dict(orders)}")
p(f"K1 (W_k in G_c): {k1}/42")
p(f"K2 (Y² = H_S): {k2}/42")
c=two[0]; k=c[0]^c[1]; kp=c[1]^c[2]; Y=L[kp]@R[k]; HS=L[kp]@L[k]@L[kp]@R[k]
p(f"Beispiel {c}, k={k}, k′={kp}: diag(Y²) = {np.rint(np.diag(Y@Y)).astype(int).tolist()}")
p(f"                         diag(H_S) = {np.rint(np.diag(HS)).astype(int).tolist()}")
p("")
p("Basis-Vorzeichen (200 Muster, Saat 524):")
rng=np.random.default_rng(524); res=collections.Counter()
for t in range(200):
    s=np.where(rng.random(16)<0.5,-1,1); s[0]=1; Dg=np.diag(s)
    Lt=[s[q]*Dg@L[q]@Dg for q in range(16)]; Rt=[s[q]*Dg@R[q]@Dg for q in range(16)]
    _,_,a,b,_=run(Lt,Rt); res[(a,b)]+=1
p(f"  (K1, K2) über die Muster: {dict(res)}")
K1=k1==42 and all(a==42 for a,b in res); K2=k2==42 and all(b==42 for a,b in res)
p(f"K1 erfüllt: {K1}; K2 erfüllt: {K2}")
p("Urteil:", "trägt" if K1 and K2 else ("trägt teilweise" if K1 or K2 else "widerlegt"))
p("")
p("Nachträglich: W_k in der Gruppe aller 30 Vierteldrehungen {L_a, R_a}?")
Gall=closure([L[a] for a in range(1,16)]+[R[a] for a in range(1,16)],cap=300000)
if Gall is None: p('  Gruppe größer als 300000 Elemente, Abschluss abgebrochen (keine Aussage)')
else: p(f"  Ordnung: {len(Gall)}; W_k enthalten für k in den Kreisen: {sorted({c[0]^c[1] for c in two if key(W(c[0]^c[1])) in Gall})}")
open(os.path.join(os.path.dirname(_SELF),'k756_out.txt'),'w').write("\n".join(lines)+"\n")
