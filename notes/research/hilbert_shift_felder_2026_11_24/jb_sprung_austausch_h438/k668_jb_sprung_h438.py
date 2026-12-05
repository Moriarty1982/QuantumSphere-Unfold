#!/usr/bin/env python3
"""H438 / k668: J_B-Sprung als Austausch M <-> T. Aufruf: python3 k668_jb_sprung_h438.py | tee k668_out.txt"""
import numpy as np, sympy as sp
from qiskit.quantum_info import Statevector, Operator
from qiskit.circuit.library import RYGate, RZGate, RXGate

np.set_printoptions(precision=6, suppress=True, linewidth=140)
beta = 0.5494056; x = beta**2; gL = (1+x)/(1-x)
nh = np.array([0., 0., 1.])
def hdr(t): print("\n"+"="*8, t, "="*8)
print("beta =", beta, " x =", x, " gamma_L =", gL, " theta_M = 2 arctan beta =", 2*np.arctan(beta), "rad =", np.degrees(2*np.arctan(beta)), "deg")

# ---------- Operationen ----------
def u_(E,B): return E@E+B@B
def S_(E,B): return np.cross(E,B)
def kugel(E,B):
    u = u_(E,B); return np.array([E@E-B@B, 2*E@B, 2*nh@S_(E,B)])/u
def JB(E,B): return B.copy(), E.copy()
def Ra(E,B,a): return E*np.cos(a)-B*np.sin(a), E*np.sin(a)+B*np.cos(a)
def D(E,B): return Ra(E,B,np.pi/2)
def Tum(E,B): return E.copy(), -B
def Par(E,B): return -E, B.copy()
def Rot(E,B,axis,ang):
    a = axis/np.linalg.norm(axis); K = np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]])
    R = np.eye(3)+np.sin(ang)*K+(1-np.cos(ang))*K@K; return R@E, R@B
def schub(E,B,v,n=nh):
    g = 1/np.sqrt(1-v*v); vv = v*n
    Epar = (E@n)*n; Bpar = (B@n)*n
    return Epar+g*((E-Epar)+np.cross(vv,B)), Bpar+g*((B-Bpar)-np.cross(vv,E))

EM = np.array([1.,0,0])/np.sqrt(1+x); BM = np.array([0,beta,0])/np.sqrt(1+x)
M = (EM,BM)
SM = S_(*M); bM = kugel(*M)
print("E_M =", EM, " B_M =", BM, " u =", u_(*M), " S_M =", SM, " |S_M| =", np.linalg.norm(SM), " 2beta/(1+x) =", 2*beta/(1+x))
print("Kugel M (b_S,b_C,b_3) =", bM, " |b| =", np.linalg.norm(bM))
print("p = (E+B)/2 =", (EM+BM)/2, " q = (E-B)/2 =", (EM-BM)/2)

# ================= T1 =================
hdr("T1 Zerlegung und Kugel mit Vorzeichen")
p1,p2,p3,q1,q2,q3 = sp.symbols('p1 p2 p3 q1 q2 q3', real=True)
p = sp.Matrix([p1,p2,p3]); q = sp.Matrix([q1,q2,q3]); Es = p+q; Bs = p-q
print("u - 2(|p|^2+|q|^2)        =", sp.simplify(Es.dot(Es)+Bs.dot(Bs)-2*(p.dot(p)+q.dot(q))))
print("S + 2 p x q               =", sp.simplify(Es.cross(Bs)+2*p.cross(q)).T, " (S = E x B = -2 p x q)")
print("E^2-B^2 - 4 p.q           =", sp.simplify(Es.dot(Es)-Bs.dot(Bs)-4*p.dot(q)))
print("E.B - (|p|^2-|q|^2)       =", sp.simplify(Es.dot(Bs)-(p.dot(p)-q.dot(q))))
print("=> u hat keinen Kreuzterm p.q, S nur Kreuzterm p x q; J_B: q -> -q (p gerade, q ungerade): u fest, S -> -S, E^2-B^2 -> -(E^2-B^2), E.B fest.")
print("Konsistenz u^2 = (E^2-B^2)^2 + 4(E.B)^2 + 4|S|^2 symbolisch:", sp.simplify((Es.dot(Es)+Bs.dot(Bs))**2-(Es.dot(Es)-Bs.dot(Bs))**2-4*Es.dot(Bs)**2-4*Es.cross(Bs).dot(Es.cross(Bs))))

def psi(E,B):
    pp=(E+B)/2; qq=(E-B)/2
    return np.arctan2(nh@np.cross(pp,qq), pp@qq)
def theta_frame(E,B): return 2*np.arctan2(np.linalg.norm(B), np.linalg.norm(E))
zero=np.zeros(3)
rows = {
 "R (reines E)": (np.array([1.,0,0]), zero),
 "M": M,
 "P (Nullfeld, E.B=0, |E|=|B|)": (np.array([1.,0,0])/np.sqrt(2), np.array([0,1.,0])/np.sqrt(2)),
 "T = J_B(M)": JB(*M),
 "D(M)": D(*M),
 "Gegenpol (reines B)": (zero, np.array([0,1.,0])),
}
print("\n%-32s %10s %10s %10s   Kugel(b_S,b_C,b_3)" % ("Frame","psi[deg]","theta[deg]","|p|,|q|"))
for k,(E,B) in rows.items():
    pp=(E+B)/2; qq=(E-B)/2
    print("%-32s %10.4f %10.4f  %.4f,%.4f   %s" % (k, np.degrees(psi(E,B)), np.degrees(theta_frame(E,B)), np.linalg.norm(pp), np.linalg.norm(qq), kugel(E,B)))
print("Beziehung: bei E.B=0 (|p|=|q|) ist cos psi = (E^2-B^2)/u = cos theta; psi = -sign(n.S)*theta (ψ negativ, wenn S || +n). ψ(M) =", np.degrees(psi(*M)), " -theta_M =", -np.degrees(2*np.arctan(beta)))
print("ψ(T) = ", np.degrees(psi(*JB(*M))), " ψ(D(M)) =", np.degrees(psi(*D(*M))), "(T hat theta = pi - theta_M, Vorzeichen von S umgekehrt)")

# Matrizen auf der Kugel: Zustaende in der xy-Ebene (S || n), Anpassung
rng = np.random.default_rng(1)
def zufall_xy():
    E = np.r_[rng.normal(size=2),0.]; B = np.r_[rng.normal(size=2),0.]; return E,B
def matrix(op, nfit=3):
    Xs=[];Ys=[]
    for _ in range(12):
        E,B = zufall_xy(); Xs.append(kugel(E,B)); Ys.append(kugel(*op(E,B)))
    Xs=np.array(Xs); Ys=np.array(Ys)
    Mx,res,_,_ = np.linalg.lstsq(Xs,Ys,rcond=None)
    return Mx.T, np.abs(Xs@Mx-Ys).max()
def axis_angle(Mx):
    w,v = np.linalg.eig(Mx); i = np.argmin(abs(w-1)); ax = np.real(v[:,i]); ax/=np.linalg.norm(ax)
    c = (np.trace(Mx)-1)/2; ang=np.arccos(np.clip(c,-1,1)); return ax, ang
ops = {"J_B":JB, "D=R_pi/2":D, "T (B->-B)":Tum, "Paritaet (E->-E)":Par, "R_alpha, alpha=pi/6":lambda E,B:Ra(E,B,np.pi/6)}
print("\nMatrizen der Operationen auf (b_S,b_C,b_3) (Anpassung an 12 Zufallszustaende in der xy-Ebene, max. Rest in Klammern):")
for k,op in ops.items():
    Mx,r = matrix(op); ax,ang = axis_angle(Mx)
    print(k, " Rest=%.1e det=%.6f" % (r, np.linalg.det(Mx))); print(Mx)
    print("   Drehung um Achse", ax, " Winkel[deg]=", np.degrees(ang))
print("=> J_B = Drehung um pi um die b_C-Achse; D = Drehung um pi um b_3; T = Paritaet = Drehung um pi um b_S; R_alpha = Drehung 2alpha um b_3 (alle det=+1).")
print("(Hinweis: T und Paritaet wirken auf der Kugel gleich; sie unterscheiden sich um J_B-Komposition mit D? Pruefe: Par∘T = D^2-artig:)")
Mt,_=matrix(Tum); Mp,_=matrix(Par); print("  Mt-Mp =", np.abs(Mt-Mp).max())
Mj,_=matrix(JB); Md,_=matrix(D)
print("  J_B = T ∘ D auf Kugel?  ", np.abs(Mj-Mt@Md).max(), " (Rest)  | D∘T:", np.abs(Mj-Md@Mt).max())

# Raumdrehungen
print("\nRaumdrehung (Kugel-Abbildung wirkt nur auf b_3 = 2 n.S/u, b_S,b_C fest):")
for ax_name,ax in (("um E (x)",np.array([1.,0,0])),("um B (y)",np.array([0,1.,0])),("um n (z)",nh)):
    for ang in (np.pi/3,np.pi):
        E2,B2 = Rot(*M,ax,ang); print("  Drehung %s um %.1f deg: Kugel = %s" % (ax_name,np.degrees(ang),kugel(E2,B2)))
print("=> Drehung um pi um E-Achse: (b_S,b_C,b_3) -> (b_S,b_C,-b_3) fuer M (S -> -S wegen B -> -B und z -> -z); allgemein b_3 -> b_3 cos(Theta) bei Drehung um x.")
E2,B2 = Rot(*D(*M), np.array([1.,0,0]), np.pi)
print("J_B(M) = Rot_pi(E-Achse) ∘ D (M) auf Feldern: E,B =", E2, B2, " | J_B(M):", JB(*M)[0], JB(*M)[1], " Differenz:", np.abs(E2-JB(*M)[0]).max(), np.abs(B2-JB(*M)[1]).max())
print("(auf der Kugel nur Reflexion b_3 -> -b_3 nach D; allein ist D·Rot keine Kugel-Drehung um b_C, da Raumdrehung kein Kugelelement ist)")

# Schub längs n
print("\nSchub von M laengs n (Felder normiert mit neuem u): v, u'/u, S'/u', Kugel")
for v in (0.0, beta, 0.7, 2*beta/(1+x), 0.95, -beta, -0.7):
    E2,B2 = schub(*M,v); print("  v=%.7f  u'=%.6f  S'z=%.6f  Kugel=%s" % (v,u_(E2,B2),S_(E2,B2)[2],kugel(E2,B2)))
etaM = np.arctanh(beta)
print("eta_M = artanh beta =", etaM, " tanh(2 eta_M) = 2beta/(1+x) =", np.tanh(2*etaM))
print("Schub mit v=beta liefert reines E (R): Kugel =", kugel(*schub(*M,beta)))
v2 = np.tanh(2*etaM); Mp_ = schub(*M,v2); print("Schub v = tanh(2 eta_M) =", v2, " -> M' Kugel =", kugel(*Mp_), " (b_S fest, b_3 -> -b_3, b_C = 0): S gespiegelt")
print("  Bei Geschwindigkeitsaddition: M ist 'Schub von R um -eta_M' (v=beta macht R); M' = Schub von R um -eta_M - 2 eta_M? Nachrechnen: Rapiditaet gegenueber M: +2 eta_M (v=+0.844); M' liegt bei Rapiditaet -eta_M relativ R (b_3 -> -b_3 mit gleichem b_S).")
for v in (0.2,0.5,-0.3,0.9):
    E2,B2 = schub(*M,v); eta_neu = etaM - np.arctanh(v)
    print("  v=%+.2f: b_S=%.6f vs sech(2 eta')=%.6f ; b_3=%.6f vs tanh(2 eta')=%.6f" % (v,kugel(E2,B2)[0],1/np.cosh(2*eta_neu),kugel(E2,B2)[2],np.tanh(2*eta_neu)))
# J_B(M) = D(Schub(M, v2))
E2,B2 = D(*Mp_)
print("\nPruefung J_B(M) = D ∘ Schub(2 eta_M)(M):")
print("  Kugel D(Schub(M)) =", kugel(E2,B2), " Kugel J_B(M) =", kugel(*JB(*M)))
print("  Feldverhaeltnisse (normiert): E''/|E''| =", E2/np.linalg.norm(E2), " B''/|B''| =", B2/np.linalg.norm(B2), "| J_B(M): ", JB(*M)[0]/np.linalg.norm(JB(*M)[0]), JB(*M)[1]/np.linalg.norm(JB(*M)[1]))
print("  Verhaeltnis |E''|/|E_JB|, |B''|/|B_JB| =", np.linalg.norm(E2)/np.linalg.norm(JB(*M)[0]), np.linalg.norm(B2)/np.linalg.norm(JB(*M)[1]), " (gleich -> J_B(M) = D(Schub) bis auf Skalierung u'/u =", u_(E2,B2),")")
print("  Variante: Schub (Spiegel der Geschwindigkeit von M gegen R, d.h. S -> -S bei festem s) dann D (pi-Drehung um b_3); Reihenfolge D∘Schub; Reihenfolge Schub∘D:")
E3,B3 = schub(*D(*M),v2); print("   Schub∘D Kugel =", kugel(E3,B3))
E3,B3 = schub(*D(*M),-v2); print("   Schub(-v)∘D Kugel =", kugel(E3,B3))

# stetiger Weg: Drehung um b_C-Achse
print("\nStetiger Weg M -> J_B(M): Drehung um die b_C-Achse um chi in [0,pi]; Punkt (b_S,b_C,b_3)=(cos(phi),0,sin(phi)), phi_M = theta_M =", np.degrees(2*np.arctan(beta)))
phiM = np.arctan2(bM[2],bM[0])
def punkt(phi): return np.array([np.cos(phi),0,np.sin(phi)])
for name,sgn in (("positiv (b_S->b_3, ueber P=(0,0,1) zum Gegenpol=(-1,0,0))",+1),("negativ (ueber R=(1,0,0) zu P_rev=(0,0,-1))",-1)):
    print(" Richtung",name)
    for chi_deg in (0,15,32.0,60,90,122,148,180):
        ph = phiM + sgn*np.radians(chi_deg); b = punkt(ph); 
        print("   chi=%6.1f  b=(%.4f,%.4f,%.4f)  b_S %s" % (chi_deg,*b,"> 0 (Schub erreichbar)" if b[0]>1e-9 else ("= 0" if abs(b[0])<1e-9 else "< 0 (nicht durch Schub von M erreichbar)")))
chiP=np.pi/2-phiM; chiR=phiM; chiG=np.pi-phiM; chiP2=np.pi/2+phiM
print(" Positiv: P bei chi=%.3f deg, Gegenpol (reines B, S=0) bei chi=%.3f deg, Ziel T bei 180." % (np.degrees(chiP),np.degrees(chiG)))
print(" Negativ: R bei chi=%.3f deg, P_rev (S umgekehrt, Nullfeld) bei chi=%.3f deg, Ziel T bei 180." % (np.degrees(chiR),np.degrees(chiP2)))
print(" Schub-erreichbar (b_C=0, b_S>0): nur der Bogen phi in (-90,90) deg, d.h. M, R und M'=(b_S,0,-b_3) (chi = 2 theta_M = %.3f deg negativ); J_B(M) hat b_S<0 und ist nicht durch Schuebe von M erreichbar (Schuebe erhalten s=E^2-B^2+2iE.B bis Skalierung u'/u, b_S-Vorzeichen fest)." % np.degrees(2*phiM))
print(" J_B(M) = M' gedreht um pi um b_3 (D). Beide Wege laufen durch einen S=0- bzw. S-umgekehrten Punkt: positiv durch Gegenpol (S=0), negativ durch R (S=0).")
# qiskit: Bloch-Kugel-Kontrolle (b_S,b_C,b_3)->(x,y,z)
def bloch_state(b):
    th = np.arccos(b[2]); ph = np.arctan2(b[1],b[0])
    return Statevector([np.cos(th/2), np.exp(1j*ph)*np.sin(th/2)])
def bloch_vec(sv):
    r = sv.data; rho = np.outer(r,r.conj()); X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
    return np.real([np.trace(rho@X),np.trace(rho@Y),np.trace(rho@Z)])
# Zuordnung: Bloch (x,y,z) = (b_S, b_C, b_3)
sv0 = bloch_state(bM); print("\nQiskit-Kontrolle (Bloch-Vektor = (b_S,b_C,b_3)): M ->", bloch_vec(sv0))
for nm,g in (("J_B = RY(pi)",RYGate(np.pi)),("D = RZ(pi)",RZGate(np.pi)),("T/Par = RX(pi)",RXGate(np.pi))):
    print("  ",nm,"->",bloch_vec(sv0.evolve(Operator(g))))

# ================= T2 =================
hdr("T2 Austausch zweier Sonden")
def bilanz(A, Bz, name):
    JA = JB(*A); JBz = JB(*Bz)
    uA,uB = u_(*A),u_(*Bz); uA2,uB2 = u_(*JA),u_(*JBz)
    SA,SB = S_(*A),S_(*Bz); SA2,SB2 = S_(*JA),S_(*JBz)
    print("\n%s:" % name)
    print("  u_A vorher/nachher = %.6f/%.6f ; u_B = %.6f/%.6f" % (uA,uA2,uB,uB2))
    print("  S_A =",SA," -> ",SA2,"  dS_A =",SA2-SA)
    print("  S_B =",SB," -> ",SB2,"  dS_B =",SB2-SB)
    print("  Summe S vorher =",SA+SB," nachher =",SA2+SB2,"  Summe dS =",(SA2-SA)+(SB2-SB))
    print("  dS_A + dS_B = 0 (Gesamtimpuls erhalten, A gibt/B nimmt)? ", np.allclose((SA2-SA)+(SB2-SB),0), " | Summe u =", uA+uB, "->", uA2+uB2)
    # Ruecksprung
    JJA = JB(*JA); JJB = JB(*JBz)
    print("  Sprung+Ruecksprung: dS_A,netto =", S_(*JJA)-SA," dS_B,netto =", S_(*JJB)-SB)
    return SA2-SA, SB2-SB
A = M
dA1,dB1 = bilanz(A, JB(*M), "Fall 1: A = M, B = J_B(M)")
dA2,dB2 = bilanz(A, D(*M), "Fall 2: A = M, B = D(M)")
print("\nVerweilanteil f im gesprungenen Zustand J_B(M) (A-Sonde, Zeitmittel der Felder):")
print("  Formeln: <E>=((1-f)xhat + f beta yhat)/sqrt(1+x); <E^2>/u=(1-f+f x)/(1+x) (Mittel der Quadrate); |<E>|^2/u = ((1-f)^2+f^2 x)/(1+x); <S>=(1-2f) S_M")
print("   f      <E^2>/u   dE-Anteil   F=<E> (Fx,Fy)               |F|        |F|/|F(0)|  <S>_z        S(<E>,<B>)_z")
F0 = EM
for f in (0.0,0.01,0.1,0.5):
    Em_ = (1-f)*EM + f*BM; Bm_ = (1-f)*BM + f*EM
    e2 = (1-f)*EM@EM + f*BM@BM
    Sm = (1-f)*SM + f*S_(*JB(*M))
    print("  %.2f   %.6f  %+.6f  (%.6f,%.6f)  %.6f   %.6f   %.6f   %.6f" % (f,e2/1.0,e2-EM@EM,Em_[0],Em_[1],np.linalg.norm(Em_),np.linalg.norm(Em_)/np.linalg.norm(F0),Sm[2],S_(Em_,Bm_)[2]))
print("  Ordnung f: dF = f (-xhat + beta yhat)/sqrt(1+x) = f (B_M - E_M); d<E^2>/u = -f (1-x)/(1+x) = -f/gamma_L; f=0.5: <E> = (E+B)/2 = p, <S>=0 (Mittel gleich dem J_B-geraden Anteil p, Kompensator).")
print("  Ordnung f in |F|: |F|/|F0| = 1 - f + O(f^2)?  ->  d|F|/df|_0 =", (-(1)+0)/1, "(Betrag, wegen F_y quadratisch)")
print("  Fall 2 (B = D(M)): B-Sonde, ihr E-Anteil im Mittel analog; Rate der Verweilzeit gleich fuer beide Sonden angenommen (gemeinsamer Sprung)")
fB = 0.1; ED,BD = D(*M); E_mean = (1-fB)*ED + fB*BD
print("  Fall 2, f=0.1: <E>_B =", E_mean, " |.|=", np.linalg.norm(E_mean), " <S>_B(z) =", ((1-fB)*S_(ED,BD)+fB*S_(*JB(ED,BD)))[2])

# ================= T3 =================
hdr("T3 Vorzeichen der Kraft gegen die Lage der Verbindungslinie")
print("Konvention: e = Einheitsvektor A -> B; Impuls auf A := dS_A; positiv bei dS_A.e > 0 (A bewegt sich auf B zu = Anziehung). Fuer B: e_B = -e.")
print("Azimut-Test (e = (sin th cos ph, sin th sin ph, cos th)): dS_A.e haengt nur von cos th ab (S || z):")
print("   th[deg]  cos      Fall1 dS_A.e  Fall1 dS_B.(-e)  Fall2 dS_A.e  Fall2 dS_B.(-e)   Vorzeichen F1(A,B) / F2(A,B)")
def vz(w): return "+" if w>1e-12 else ("-" if w<-1e-12 else "0")
for th in (0,np.pi/6,np.pi/3,np.pi/2,2*np.pi/3,np.pi):
    for ph in (0.0,1.1):
        e = np.array([np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)])
        r = (dA1@e, dB1@(-e), dA2@e, dB2@(-e))
        if ph==0.0:
            print("   %6.1f  %+.4f   %+.6f     %+.6f        %+.6f     %+.6f        %s%s / %s%s" % (np.degrees(th),np.cos(th),*r,vz(r[0]),vz(r[1]),vz(r[2]),vz(r[3])))
        else:
            r0 = (dA1@np.array([np.sin(th),0,np.cos(th)]),); assert abs(r0[0]-r[0])<1e-12
print("Zweite Variante: A startet in J_B(M) statt M (Fall 1 mit vertauschten Rollen): dS_A =", S_(*M)-S_(*JB(*M)), " -> Vorzeichen kehrt um.")
print("Vorzeichen von dS_A.e = -2|S| cos(th): Wechsel bei th = pi/2; Wert 2|S|=2beta/(1+x)=", 2*beta/(1+x), " fest, Vorzeichen frei (Lage von S zur Verbindungslinie und Startzustand M/J_B(M)).")

# ================= T4 =================
hdr("T4 Skala")
print("|dS_A|/u = 2|S|/u = 2beta/(1+x) =", np.linalg.norm(dA1)/u_(*M), " = b_3 =", bM[2], " = 2/gamma_L? 2/gL =", 2/gL, "(nein, = sin(theta_M)=", np.sin(2*np.arctan(beta)),")")
print("1/gamma_L = (1-x)/(1+x) =", 1/gL, " = cos theta_M = b_S =", bM[0], "; (b_S)^2+(b_3)^2 =", bM[0]**2+bM[2]**2)
print("Dimensionszaehlung (alle in Einheiten c=1):")
print("  dimensionslos: b_S,b_C,b_3, |dS|/u = 2 beta/(1+beta^2), E-Anteil, f, theta, psi, beta, gamma_L")
print("  ∝ u (Feldenergiedichte): u, |S| = (b_3/2) u, dS = b_3 u (Impulsdichte/c, je Sprung), sigma, E^2, B^2")
print("  ∝ gesetzte Rate Gamma: Kraftdichte = Gamma * dS pro Zeit (Impulsubertrag pro Zeit) ≈ Gamma b_3 u; Verweilanteil f = Gamma_ab / ... (frei)")
print("  keine Laenge: |dS_A|/u hat keine Laengenskala; Reichweite nicht aus dem Bestand (r56, H283); Kraftgesetz F(r) nicht festgelegt")
print("  Zahl: |dS_A|/u =", np.linalg.norm(dA1)/u_(*M), " bei beta = 0.5494056")

# ================= T5 =================
hdr("T5 Zwei-Sonden-Bild (H344)")
m_b = sp.symbols('m_over_b', positive=True); vv = sp.symbols('v', positive=True)
dl = lambda v: 2*m_b*(1/v**2+1)
bs = sp.symbols('beta', positive=True)
print("symbolisch: delta(1/beta)/delta(beta) =", sp.simplify(dl(1/bs)/dl(bs)), "  (= beta^2)")
print("symbolisch: delta(1/beta) - beta^2 delta(beta) =", sp.simplify(dl(1/bs)-bs**2*dl(bs)))
print("delta(beta)    in 2m/b =", 1/x+1, "")
print("delta(1/beta)  in 2m/b =", x+1, " (H344: 2.604 m/b)  -> in m/b:", 2*(x+1))
print("delta(beta)/delta(1/beta) = 1/x =", (1/x+1)/(x+1), " = 1/beta^2 =", 1/x)
print("allgemein: (1/v^2+1) = (1+v^2)/v^2, (v^2+1) = v^2 (1/v^2+1): delta(1/v) = v^2 delta(v) fuer jedes v (nur PPN-gamma=1; fuer allgemeines gamma_PPN: 1/v^2+gamma -> v^2+gamma, Faktor v^2 nur bei gamma=1).")
gp = sp.symbols('gamma_p', positive=True)
print("allgemeines gamma_PPN: delta(1/b)/delta(b) =", sp.simplify((bs**2+gp)/(1/bs**2+gp)))
print("J_B bildet Feldverhaeltnis |B|/|E| = beta auf 1/beta ab (E<->B): ", np.linalg.norm(JB(*M)[1])/np.linalg.norm(JB(*M)[0]), " = 1/beta =", 1/beta, ". Diese Zuordnung der Geschwindigkeit (v = |B|/|E| bzw. 1/ .) ist die H344-Zuordnung (M-Sonde v=beta, T-Sonde v=1/beta); J_B bildet die Sonden ab, nicht die Ablenkung: delta_T = beta^2 delta_M ist eine Eigenschaft von 1/v^2+1, nicht von J_B (Abbildung v -> 1/v kommt aus J_B).")
print("Zahlen: delta_M = %.6f (2m/b), delta_T = %.6f (2m/b), Verhaeltnis delta_M/delta_T = %.6f, delta_T/delta_M = %.6f = beta^2 = %.6f" % (1/x+1,x+1,(1/x+1)/(x+1),(x+1)/(1/x+1),x))
