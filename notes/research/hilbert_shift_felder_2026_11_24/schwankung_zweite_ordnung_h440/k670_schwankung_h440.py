#!/usr/bin/env python3
"""H440 / k670: Schwankungen zweiter Ordnung. Aufruf: python3 k670_schwankung_h440.py | tee k670_out.txt"""
import numpy as np, sympy as sp, itertools
from scipy.linalg import expm
from qiskit.quantum_info import SparsePauliOp, Statevector, Operator

np.set_printoptions(precision=6, suppress=True, linewidth=140)
def hdr(t): print("\n"+"="*8, t, "="*8)
beta = 0.5494056; x = beta**2

# ================= T1 =================
hdr("T1 Zerlegung der Kopplung")
P1 = sp.Matrix(sp.symbols('p1x p1y p1z', real=True)); Q1 = sp.Matrix(sp.symbols('q1x q1y q1z', real=True))
P2 = sp.Matrix(sp.symbols('p2x p2y p2z', real=True)); Q2 = sp.Matrix(sp.symbols('q2x q2y q2z', real=True))
s1, s2 = sp.symbols('s1 s2', real=True)
E1=P1+s1*Q1; B1=P1-s1*Q1; E2=P2+s2*Q2; B2=P2-s2*Q2
W = sp.expand(2*(E1.dot(E2)+B1.dot(B2)))
Wform = 2*(2*P1.dot(P2) + 2*s1*s2*Q1.dot(Q2))  # = 4 p1.p2 + 4 s1 s2 q1.q2 (s_i^2 nicht verwendet)
print("W = 2(E1.E2+B1.B2); W - [4 p1.p2 + 4 s1 s2 q1.q2] =", sp.simplify(W-(4*P1.dot(P2)+4*s1*s2*Q1.dot(Q2))))
print("=> W = 4 p1.p2 + 4 s1 s2 q1.q2 (ohne s_i^2=1 zu benutzen); nur der q-Teil haengt von s1*s2 ab; s1, s2 einzeln treten nicht auf.")
Sint = (E1.cross(B2)+E2.cross(B1)).applyfunc(sp.expand)
Sform = 2*s1*Q1.cross(P2) - 2*s2*P1.cross(Q2)
print("S_int = E1xB2 + E2xB1; S_int - [2 s1 q1xp2 - 2 s2 p1xq2] =", sp.simplify(Sint-Sform).T)
print("=> S_int ist LINEAR in s1, s2 (kein s1*s2-Term, kein s-freier Term; p1xp2 und q1xq2 heben sich auf).")
print("   Terme: s1-abhaengig: 2 s1 q1 x p2;  s2-abhaengig: -2 s2 p1 x q2;  s1*s2: 0;  s-frei: 0")
print("   Test: dS/ds1 =", sp.simplify(sp.diff(Sint,s1)-2*Q1.cross(P2)).T, " dS/ds2 =", sp.simplify(sp.diff(Sint,s2)+2*P1.cross(Q2)).T, " d2S/ds1ds2 =", sp.simplify(sp.diff(Sint,s1,s2)).T)

EM = np.array([1.,0,0])/np.sqrt(1+x); BM = np.array([0,beta,0])/np.sqrt(1+x)
pM=(EM+BM)/2; qM=(EM-BM)/2
print("\nbeta =", beta, " x =", x, " E_M =", EM, " B_M =", BM, " u_M =", EM@EM+BM@BM, " |p|^2 =", pM@pM, " |q|^2 =", qM@qM)
def Rax(axis, w):
    a=np.array(axis,float); a/=np.linalg.norm(a)
    K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]); return np.eye(3)+np.sin(w)*K+(1-np.cos(w))*K@K
oms = np.linspace(0,np.pi,7)
for name,ax in (("z",[0,0,1]),("x",[1,0,0])):
    print(f"\nPaar 2 = Drehung von Paar 1 um {name}-Achse")
    print("%8s %10s %10s %10s %14s %14s" % ("omega","J=4q1.q2","K=4p1.p2","J/u","[1+x cos]/(1+x)","cos"))
    for w in oms:
        R=Rax(ax,w); J=4*qM@(R@qM); K=4*pM@(R@pM)
        print("%8.4f %10.6f %10.6f %10.6f %14.6f %14.6f" % (w,J,K,J/1.0,(1+x*np.cos(w))/(1+x),np.cos(w)))
print("(u_M = 1; J(omega=0) = 4|q|^2 = u, K(omega=0)=4|p|^2 = u; um z: J=K=u cos(omega); um x: J=K=u (1+x cos omega)/(1+x) -> pi: u (1-x)/(1+x) >0)")
# S_int Zahlenbeispiel
print("\nS_int-Koeffizienten (M, Paar2 = Rz(omega) Paar1): c1 = 2 q1 x p2, c2 = -2 p1 x q2")
for w in oms:
    R=Rax([0,0,1],w); c1=2*np.cross(qM,R@pM); c2=-2*np.cross(pM,R@qM); print("omega=%.4f c1=%s c2=%s" % (w,c1,c2))

# ================= T2 =================
hdr("T2 Zwei Qubits")
G,J = sp.symbols('Gamma J', positive=True); Jr = sp.symbols('Jr', real=True)
X=sp.Matrix([[0,1],[1,0]]); Z=sp.Matrix([[1,0],[0,-1]]); I2=sp.eye(2)
kp=sp.kronecker_product
Hs = -G*(kp(X,I2)+kp(I2,X)) + Jr*kp(Z,Z)
print("charakteristisches Polynom:", sp.factor(Hs.charpoly().as_expr()))
ev = sp.solve(Hs.charpoly().as_expr(), sp.Symbol('lambda'))
print("exaktes Spektrum:", ev)
E0 = -sp.sqrt(Jr**2+4*G**2)
print("E0(J) = -sqrt(J^2+4 Gamma^2); E0(J)-E0(-J) =", sp.simplify(E0-E0.subs(Jr,-Jr)))
ser = sp.series(E0.subs(Jr,J)-E0.subs(Jr,0), J, 0, 6).removeO()
print("E0(J)-E0(0) =", sp.expand(ser), "  (Gamma>0)")
print("Verschiebung -(sqrt(J^2+4G^2)-2G) = -J^2/(sqrt(J^2+4G^2)+2G) <= 0 fuer alle J (Zaehler>=0, Nenner>0)")
# numerisch Vorzeichen ueber J/Gamma in [-10,10]
Gam=1.0
Xs=np.array([[0,1],[1,0]]); Zs=np.diag([1.,-1.]); I=np.eye(2)
def H_np(Jv,Gv=1.0): return -Gv*(np.kron(Xs,I)+np.kron(I,Xs))+Jv*np.kron(Zs,Zs)
grid=np.linspace(-10,10,2001)
sh=np.array([np.linalg.eigvalsh(H_np(j))[0]-np.linalg.eigvalsh(H_np(0))[0] for j in grid])
sym=max(abs(np.linalg.eigvalsh(H_np(j))[0]-np.linalg.eigvalsh(H_np(-j))[0]) for j in grid)
print("numerisch J/Gamma in [-10,10] (2001 Punkte): max Verschiebung =", sh.max(), " min =", sh.min(), " max|E0(J)-E0(-J)| =", sym)
print("Spektrum fuer Gamma<0 gleich (X->-X durch Z1Z2-Konjugation)? max Abw.:", max(abs(np.linalg.eigvalsh(H_np(j,-1.0))[0]-np.linalg.eigvalsh(H_np(j,1.0))[0]) for j in grid))

# Qiskit
Hq = lambda Jv,Gv=1.0: SparsePauliOp.from_list([("IX",-Gv),("XI",-Gv),("ZZ",Jv)])
Z1Z2=SparsePauliOp.from_list([("ZZ",1.0)]); Z1=SparsePauliOp.from_list([("IZ",1.0)]); Z2=SparsePauliOp.from_list([("ZI",1.0)])
print("\n%6s %12s %12s %9s %9s %9s %12s %12s" % ("J/G","E0 num","-sqrt(J2+4)","<Z1Z2>_GS","<Z1>_GS","<Z2>_GS","E0-E0(0)","-J^2/4+J^4/64"))
def ev0(Jv):
    Hm=Hq(Jv).to_matrix(); w,v=np.linalg.eigh(Hm); return w,v
for Jv in (-2,-0.5,0.1,0.5,2):
    w,v=ev0(Jv); g=Statevector(np.ascontiguousarray(v[:,0]))
    print("%6.2f %12.8f %12.8f %9.5f %9.1e %9.1e %12.8f %12.8f" % (Jv,w[0],-np.sqrt(Jv**2+4),g.expectation_value(Z1Z2).real,g.expectation_value(Z1).real,g.expectation_value(Z2).real,w[0]+2,-Jv**2/4+Jv**4/64))
    # Spektrum
print("Spektren (Qiskit-Matrix, aufsteigend):")
for Jv in (-2,-0.5,0.1,0.5,2): print(" J=%5.2f" % Jv, ev0(Jv)[0], " exakt:", sorted([-np.sqrt(Jv**2+4),-Jv,Jv,np.sqrt(Jv**2+4)]))
print("Grundzustand: Vorzeichen <Z1Z2> = -sign(J) (J>0 antiferro-, J<0 ferromagnetisch); Paritaet X1X2: Grundzustand Eigenzustand => <Z_i>=0.")
# Zeitentwicklung aus |00>
print("\nZeitentwicklung aus |00> (Z=+1,+1), t in [0, 50/Gamma], dt=0.01")
dt=0.01; nst=5000
for Jv in (-2,-0.5,0.1,0.5,2):
    U=Operator(expm(-1j*Hq(Jv).to_matrix()*dt)); sv=Statevector.from_label("00")
    zz=[];z1=[];z2=[]
    for k in range(nst+1):
        zz.append(sv.expectation_value(Z1Z2).real); z1.append(sv.expectation_value(Z1).real); z2.append(sv.expectation_value(Z2).real)
        sv=sv.evolve(U)
    zz=np.array(zz); w,v=ev0(Jv)
    psi0=np.zeros(4,complex); psi0[0]=1; c=v.conj().T@psi0; zzm=v.conj().T@Z1Z2.to_matrix()@v
    diag=sum(abs(c[k])**2*zzm[k,k].real for k in range(4))  # unendliche Zeitmittelung (nichtentartet)
    print("J/G=%5.2f  <Z1Z2>_t-Mittel = %9.5f  (Anfang 1.0; Diagonalensemble %9.5f)  <Z1>_Mittel=%8.5f  <Z2>_Mittel=%8.5f" % (Jv,zz.mean(),diag,np.mean(z1),np.mean(z2)))

# S_int im Grundzustand: Erwartung <S_int> = 2<Z1> c... 
hdr("S_int-Erwartung im Grundzustand")
R=Rax([0,0,1],1.0); c1=2*np.cross(qM,R@pM); c2=-2*np.cross(pM,R@qM)
for Jv in (-2,0.5,2):
    w,v=ev0(Jv); g=Statevector(np.ascontiguousarray(v[:,0]))
    S=c1*g.expectation_value(Z1).real + c2*g.expectation_value(Z2).real
    print("J/G=%5.2f  <S_int> = %s  (|.| < 1e-12: %s)" % (Jv,S,np.abs(S).max()<1e-12))

# ================= T3 =================
hdr("T3 Invarianz der Verschiebung")
rng=np.random.default_rng(3)
pp1,qq1,pp2,qq2=[rng.normal(size=3) for _ in range(4)]
def Wf(p1,q1,p2,q2,a,b): 
    E1=p1+a*q1;B1=p1-a*q1;E2=p2+b*q2;B2=p2-b*q2; return 2*(E1@E2+B1@B2)
def Wd(E1,B1,E2,B2): return 2*(E1@E2+B1@B2)
print("W direkt aus (E,B) unter Transformationen (je 4 Zustaende s1,s2), Differenz zu W:")
ops={"Spiegel (p,q->-p,-q)": lambda E,B:(-E,-B), "Paritaet E->-E": lambda E,B:(-E,B), "Zeitumkehr B->-B": lambda E,B:(E,-B),
     "sigma s->-s (beide)": None}
for nm,op in ops.items():
    d=[]
    for a,b in itertools.product((1,-1),repeat=2):
        E1=pp1+a*qq1;B1=pp1-a*qq1;E2=pp2+b*qq2;B2=pp2-b*qq2
        if op is None: d.append(Wf(pp1,qq1,pp2,qq2,-a,-b)-Wf(pp1,qq1,pp2,qq2,a,b))
        else:
            e1,b1=op(E1,B1); e2,b2=op(E2,B2); d.append(Wd(e1,b1,e2,b2)-Wd(E1,B1,E2,B2))
    print("  %-26s max|dW| = %.2e" % (nm,max(abs(np.array(d)))))
print("Wirkung auf (p,q): Spiegel p->-p,q->-q ; Zeitumkehr B->-B: p'=(E-B)/2=q', i.e. p<->q wenn s=+1 (allgemein p'=s q, q'=p) ; Paritaet E->-E: p'=-s q, q'=-p.")
print("  => Zeitumkehr/Paritaet vertauschen die Rollen von p und q (J <-> K); W selbst ist invariant (Summe E1.E2 + B1.B2).")
ts=[(a,b) for a in (1,-1) for b in (1,-1)]
for a,b in ts:
    E1=pp1+a*qq1;B1=pp1-a*qq1;E2=pp2+b*qq2;B2=pp2-b*qq2
    pa1=(-E1+B1)/2;qa1=(-E1-B1)/2;pa2=(-E2+B2)/2;qa2=(-E2-B2)/2
    print("  s=(%+d,%+d): p1'.p2' = %9.5f vs s1s2 q1.q2 = %9.5f ; q1'.q2' = %9.5f vs p1.p2 = %9.5f" % (a,b,pa1@pa2,a*b*qq1@qq2,qa1@qa2,pp1@pp2))
print("Verschiebung zweiter Ordnung -J^2/(4 Gamma): J->-J invariant (E0 gerade, exakt); K-Teil nur c-Zahl; sigma: s1s2 invariant; Gamma->-Gamma: Spektrum invariant (s.o.).")
print("Parity/Zeitumkehr: p,q tauschen die Rollen (J<->K), aber p'=-s q enthaelt s; W ist als Funktion der Zustaende unveraendert, also bleibt das Spektrum (und -J^2/(4G)) invariant.")

# ================= T4 =================
hdr("T4 Abstandsprofil (gesetzt)")
r=np.logspace(0,3,121)  # in Einheiten, J(1)=1*Gamma
print("Profil GESETZT: |q_i(r)| ~ r^-n. Fall A: Paar 2 spuert Feld 1 mit Amplitude ~ r^-n, eigenes q2 fest: J ~ r^-n (Auftrag). Fall B: beide Felder am jeweils anderen Ort ~ r^-n: J ~ r^-2n (Vorab-Erwartung r^-4n fuer E).")
Gv=1.0
for case,fac in (("A: J ~ r^-n",1),("B: J ~ r^-2n",2)):
    for n in (1,2,3):
        for J0 in (1e-3,1.0):  # J(r=1)/Gamma : schwach / stark
            Jr_=J0*r**(-fac*n); E0r=-Jr_**2/(np.sqrt(Jr_**2+4*Gv**2)+2*Gv)  # stabile Form von E0(J)-E0(0)
            # lokale Steigung bei grossen r (J<<G): d ln|E|/d ln r
            sl=np.gradient(np.log(-E0r),np.log(r)); slF=None
            F=-np.gradient(E0r,r)
            print("Fall %s n=%d J0/G=%g: Steigung ln|dE|/ln r bei r=30: %8.4f (Erw. %d); bei r=1: %8.4f; Kraft F=-dE/dr<0 (anziehend) ueberall: %s; ln|F|-Steigung bei r=30: %8.4f (Erw. %d)" % (case[0],n,J0,np.interp(30,r,sl),-2*fac*n,np.interp(1,r,sl),bool(np.all(F[r>1]<0)),np.interp(30,r,np.gradient(np.log(abs(F)),np.log(r))),-2*fac*n-1))
    print("  Starkkopplung |J|>>Gamma: E0 -> -|J| - ... ~ r^-%d (Fall %s), also langsamer als r^-%d." % (fac,case[0],2*fac))
print("Formeln: E_bind = -J^2/(4 Gamma) (J<<Gamma) ~ -A r^(-2 fac n); F = -dE/dr = -2 fac n A r^(-2 fac n -1) < 0 => anziehend. Fall A: n=1,2,3: E ~ r^-2,-4,-6; Fall B: r^-4,-8,-12 (Vorab: r^-4n).")
print("Bestand: Felder homogen (J unabhaengig von r) => E0 konstant => Kraft 0. Profil nicht aus dem Bestand hergeleitet: gesetzt.")

# ================= T5 =================
hdr("T5 Einheiten")
print("J = 4 q1.q2 ~ Energiedichte u [E/V]; mit Volumen V: J_V = J*V ~ Energie. Gamma ~ Energie. Verschiebung -J_V^2/(4 Gamma) ~ Energie^2/Energie = Energie. Dimensionslos: J_V/Gamma = u V/Gamma.")
w=0.0; R=Rax([0,0,1],w); print("M, omega=0: u =", EM@EM+BM@BM, " J = 4|q|^2 =", 4*qM@(R@qM), " K = 4|p|^2 =", 4*pM@(R@pM), " => J/u =", 4*qM@(R@qM)/(EM@EM+BM@BM), "(J=u gilt, da |p|=|q| bei E.B=0, u=2(|p|^2+|q|^2)=4|q|^2)")
print("Ohne V und Gamma ist u V/Gamma frei: absolute Skala braucht Gamma (Sprungamplitude) und das Volumen V (Ueberlapp/Spaltbreite) in Einheiten von u; beide im Bestand nicht festgelegt (vgl. I8/H350/H351).")
