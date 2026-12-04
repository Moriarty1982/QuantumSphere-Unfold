#!/usr/bin/env python3
"""H436 / k666: Leck M <-> T (Duality-Drehung R_alpha, J_B). Aufruf: python3 k666_leck_h436.py | tee k666_out.txt"""
import numpy as np, sympy as sp
from scipy.special import j0
from scipy.linalg import expm
from qiskit.quantum_info import Statevector, Operator, SparsePauliOp
from qiskit.circuit.library import RYGate

beta = 0.5494056; x = beta**2; gL = (1+x)/(1-x)
def hdr(t): print("\n"+"="*8, t, "="*8)
print("beta =", beta, " x =", x, " gamma_L =", gL, " 1/gamma_L =", 1/gL)

# ---------- numerische Felder ----------
Em = np.array([1,0,0])/np.sqrt(1+x); Bm = np.array([0,beta,0])/np.sqrt(1+x)
def Ra(E,B,a): return E*np.cos(a)-B*np.sin(a), E*np.sin(a)+B*np.cos(a)
def JB(E,B): return B,E
def scheibe(E,B):
    u=E@E+B@B; return np.array([E@E-B@B, 2*E@B, 2*np.linalg.norm(np.cross(E,B))])/u
bM = scheibe(Em,Bm); ET,BT = JB(Em,Bm); bT = scheibe(ET,BT)
Dv = Ra(Em,Bm,np.pi/2)
print("u(M) =", Em@Em+Bm@Bm, " Scheibe M =", bM, " |b|=", np.linalg.norm(bM))
print("Scheibe T=J_B(M) =", bT)
print("Scheibe R_pi/2(M) =", scheibe(*Dv), " Scheibe J_B(M) =", scheibe(*JB(Em,Bm)))
print("b_3 = 2beta/(1+beta^2)? ", 2*beta/(1+x))

# ---------- T1 ----------
hdr("T1 Platz")
a,v = sp.symbols('alpha v', real=True)
E1,E2,E3,B1,B2,B3 = sp.symbols('E1 E2 E3 B1 B2 B3', real=True)
Ev = sp.Matrix([E1,E2,E3]); Bv = sp.Matrix([B1,B2,B3])
def sRa(E,B,al): return E*sp.cos(al)-B*sp.sin(al), E*sp.sin(al)+B*sp.cos(al)
def sJB(E,B): return B,E
def sch(E,B): return sp.simplify(E.dot(E)-B.dot(B)+2*sp.I*E.dot(B))
# Schub laengs z: E_perp' = g(E + v x B), B_perp' = g(B - v x E), parallel fest (c=1)
g = 1/sp.sqrt(1-v**2); vz = sp.Matrix([0,0,v])
def schub(E,B):
    Epar = sp.Matrix([0,0,E[2]]); Bpar = sp.Matrix([0,0,B[2]])
    Ep = (E-Epar); Bp = (B-Bpar)
    return Epar+g*(Ep+vz.cross(B)), Bpar+g*(Bp-vz.cross(E))
Es,Bs = schub(Ev,Bv)
d = sp.simplify(sch(Es,Bs)-sch(Ev,Bv))
print("Schub: s' - s =", d, "(symbolischer Nullrest)")
print("Schub: u' - u =", sp.simplify(Es.dot(Es)+Bs.dot(Bs)-Ev.dot(Ev)-Bv.dot(Bv)), "(nicht null, u ist nicht Schub-invariant; s ist es)")
# M unter Schub: |B|/|E| bleibt beta? s fest => b_S/b_C-Winkel fest nur bis auf u
print("=> Schuebe lassen s fest; b_S=Re(s)/u wechselt Vorzeichen nicht beliebig: s(M)>0 reell, s(T)<0 reell, s fest => M nie T (Re s hat festes Vorzeichen).")
print("s(M) =", Em@Em-Bm@Bm, " s(T) =", ET@ET-BT@BT)
Ej,Bj = sJB(*sRa(*sJB(Ev,Bv),a))
Er,Br = sRa(Ev,Bv,a); Erm,Brm = sRa(Ev,Bv,-a)
print("J_B R_a J_B - R_(-a): ", sp.simplify(Ej-Erm).T, sp.simplify(Bj-Brm).T, "(Nullrest: JRJ = R_-a)")
print("J_B R_a J_B - R_(+a) ungleich 0 (Beispiel a=pi/3, E=x,B=y):",
      [sp.simplify(t.subs({a:sp.pi/3,E1:1,E2:0,E3:0,B1:0,B2:1,B3:0})) for t in (Ej-Er)] )
sz = sp.simplify(sch(Er,Br)/sch(Ev,Bv)); print("s(R_a)/s =", sp.simplify(sz.rewrite(sp.exp)), " -> s -> exp(+2 i a) s bei z=E+iB -> e^{ia} z (Vorab-Notiz schreibt e^{-2ia}: Konvention)")
sv=sch(Ev,Bv); sr=sch(Er,Br)
print("s'(R_a) - e^{2ia}s =", sp.simplify(sp.expand((sr-sp.exp(2*sp.I*a)*sv).rewrite(sp.cos))))
uv=Ev.dot(Ev)+Bv.dot(Bv)
bS=(Ev.dot(Ev)-Bv.dot(Bv))/uv; bC=2*Ev.dot(Bv)/uv
bS2=sp.simplify((Er.dot(Er)-Br.dot(Br))/uv); bC2=sp.simplify(2*Er.dot(Br)/uv)
print("b_S' - (bS cos2a - bC sin2a) =", sp.simplify(bS2-(bS*sp.cos(2*a)-bC*sp.sin(2*a))))
print("b_C' - (bS sin2a + bC cos2a) =", sp.simplify(bC2-(bS*sp.sin(2*a)+bC*sp.cos(2*a))))
print("=> R_a dreht (b_S,b_C) um +2a um die b_3-Achse (b_S -> b_C positiv); b_3 fest (|S|/u fest, s. T2)")
print("alpha=pi/2: b_S' =", sp.simplify(bS2.subs(a,sp.pi/2)), "(= -b_S), also R_pi/2 M -> T-Scheibe; numerisch", scheibe(*Dv))
print("Numerisch: R_{pi/2}(M) = T bis auf E,B-Vektoren? E'=",Dv[0],"B'=",Dv[1]," vs J_B(M): E=",ET,"B=",BT)

# ---------- T2 ----------
hdr("T2 Energie")
def sigma(E,B): return sp.Matrix(3,3,lambda i,j: E[i]*E[j]+B[i]*B[j]-sp.Rational(1,2)*(1 if i==j else 0)*(E.dot(E)+B.dot(B)))
S0 = Ev.cross(Bv); Sr = Er.cross(Br)
print("u(R_a)-u =", sp.simplify(Er.dot(Er)+Br.dot(Br)-uv))
print("S(R_a)-S =", sp.simplify(Sr-S0).T)
print("sigma(R_a)-sigma =", sp.simplify(sigma(Er,Br)-sigma(Ev,Bv)))
print("|s|^2 - u^2 + 4|S|^2 =", sp.simplify(sv*sp.conjugate(sv)-uv**2+4*S0.dot(S0)))
print("|s(R_a)|^2-|s|^2 =", sp.simplify(sr*sp.conjugate(sr)-sv*sp.conjugate(sv)))
# Zeitmittel
al0,t,w,xs = sp.symbols('alpha0 t omega xs', positive=True)
tau = sp.symbols('tau', real=True)
print("E-Anteil E'^2/u von M: 1/(1+x) - sin^2(a)/gamma_L ; Mittel <sin^2(a0 sin tau)> = (1-J0(2 a0))/2")
ser = sp.series((1-sp.besselj(0,2*al0))/2, al0, 0, 8).removeO()
print("Reihe <sin^2 alpha> =", sp.expand(ser))
msin = float((1-j0(2*0.1))/2); numint = np.mean(np.sin(0.1*np.sin(np.linspace(0,2*np.pi,200001)[:-1]))**2)
print("<sin^2> exakt (alpha0=0.1) =", msin, " numerisch =", numint, " alpha0^2/2 =", 0.1**2/2)
Eshare0 = 1/(1+x)
print("E-Anteil statisch =", Eshare0, " Zeitmittel =", Eshare0-msin/gL, " Aenderung =", -msin/gL, " (= -<sin^2>/gamma_L: ", -msin/gL, ")")
tt=np.linspace(0,2*np.pi,200001)[:-1]; al=0.1*np.sin(tt)
Es_,Bs_ = Ra(Em[:,None],Bm[:,None],al)
uu=(Es_**2+Bs_**2).sum(0); Ssum=np.cross(Es_.T,Bs_.T)
print("num. Zeitmittel E-Anteil =", np.mean((Es_**2).sum(0)/uu), " u min/max =", uu.min(),uu.max(), " max|S-S0| =", np.abs(Ssum-np.cross(Em,Bm)).max())
print("Mittel u =", uu.mean(), " Mittel S =", Ssum.mean(0), " S0 =", np.cross(Em,Bm))
E_,B_ = sJB(Ev,Bv)
print("J_B: u'-u =", sp.simplify(E_.dot(E_)+B_.dot(B_)-uv), " S'+S =", sp.simplify(B_.cross(E_)+S0).T, " s' + conj(s) =", sp.simplify(sch(E_,B_)+sp.conjugate(sv)))
print("J_B: sigma'-sigma =", sp.simplify(sigma(E_,B_)-sigma(Ev,Bv)))
# Parität, T
print("Paritaet E->-E: S ->", sp.simplify((-Ev).cross(Bv)+S0).T, "(S'=-S); s' - conj(s) =", sp.simplify(sch(-Ev,Bv)-sp.conjugate(sv)))

# ---------- T3 ----------
hdr("T3 Sichtbarkeit")
S_M = np.cross(Em,Bm); uM = Em@Em+Bm@Bm
print("S(M) =", S_M, " |S|/u =", np.linalg.norm(S_M)/uM, " = b_3/2 =", bM[2]/2)
print("R_a: Delta S = 0 (T2 symbolisch), bei fester u.")
Ejb,Bjb = JB(Em,Bm); dS_JB = np.cross(Ejb,Bjb)-S_M
print("J_B: Delta S =", dS_JB, " |Delta S|/u =", np.linalg.norm(dS_JB)/uM, " = b_3 =", bM[2])
# Rot(pi um E-Achse) o D
Rx = np.diag([1,-1,-1]); Ed,Bd = Ra(Em,Bm,np.pi/2); Ec,Bc = Rx@Ed, Rx@Bd
print("Rot_x(pi)∘D (M): E =", Ec, "B =", Bc, " J_B(M): E =", Ejb, "B =", Bjb, " gleich:", np.allclose(Ec,Ejb) and np.allclose(Bc,Bjb))
print("  S nach Rot∘D =", np.cross(Ec,Bc), " (Delta S =", np.cross(Ec,Bc)-S_M,"); D allein: Delta S =", np.cross(Ed,Bd)-S_M)
print("  allgemein: Rot_x(pi)∘D = J_B nur auf M (E||x, B||y), nicht fuer beliebige E,B; Rot erhaelt die Scheibenkoordinaten.")
print("  => nur eine rauemliche Drehung (kein Feldfreiheitsgrad, Symmetrie des Vakuums) kehrt S um; Duality allein nie.")
ar = sp.symbols('a', real=True)
Eq_,Bq_ = sRa(sp.Matrix([1,0,0])/sp.sqrt(1+x),sp.Matrix([0,beta,0])/sp.sqrt(1+x),ar)
F = Eq_
print("F(alpha)=E' =", [sp.simplify(c) for c in F], "\n  Entwicklung 2. Ordnung:", [sp.series(c,ar,0,3).removeO() for c in F])
Fs = sp.series(F[0],ar,0,3).removeO()
print("  <F_x>(a0) exakt = J0(a0)/sqrt(1+x) = ", float(j0(0.1)/np.sqrt(1+x)), " F_x(0)=", 1/np.sqrt(1+x), " Delta<F_x> =", float((j0(0.1)-1)/np.sqrt(1+x)), " ~ -a0^2/4/sqrt(1+x) =", -0.1**2/4/np.sqrt(1+x))
print("  <F_y> = 0 (sin a ungerade): ", np.mean(Es_[1]) , "num.; num. <F_x> =", np.mean(Es_[0]))
print("  <|F|^2> = <E'^2> = u*E-Anteil:", np.mean((Es_**2).sum(0)))
print("  => Kraft: 1. Ordnung ~ y-Richtung, Mittel 0; 2. Ordnung: F_x -a^2/2, Mittel -a0^2/4/sqrt(1+x) NICHT null (Betrag der Kraft aendert sich, Zyklusmittel ungleich null).")
# Qiskit
print("\n-- Qiskit", __import__('qiskit').__version__, "--")
th=np.arccos(bM[0]); ph=np.arctan2(bM[2],bM[1])  # Z=b_S, X=b_C, Y=b_3
psi = Statevector([np.cos(th/2), np.exp(1j*ph)*np.sin(th/2)])
Xp,Yp,Zp = [SparsePauliOp(p) for p in "XYZ"]
def bloch(s): return np.array([s.expectation_value(Zp).real, s.expectation_value(Xp).real, s.expectation_value(Yp).real])
print("Bloch(Z,X,Y) praepariert =", bloch(psi), " erwartet", bM)
for al_ in [0.0,0.05,0.1,np.pi/4,np.pi/2]:
    s2 = psi.evolve(RYGate(2*al_)); b=bloch(s2)
    pred = np.array([bM[0]*np.cos(2*al_)-bM[1]*np.sin(2*al_), bM[0]*np.sin(2*al_)+bM[1]*np.cos(2*al_), bM[2]])
    print(f"  alpha={al_:.4f}: Bloch={b}, R_a-Vorhersage={pred}, max|diff|={np.abs(b-pred).max():.2e}")
print("  => RY(+2a) reproduziert R_a (Drehung b_S->b_C um 2a um Y=b_3); alpha=pi/2: b_S =", bloch(psi.evolve(RYGate(np.pi)))[0], "= -b_S(M)")
alr = np.linspace(0,2*np.pi,9)
print("  b_S(alpha) =", [round(bloch(psi.evolve(RYGate(2*q)))[0],4) for q in alr], "(alpha= k*pi/4)")
Delta = 2/gL
print("Delta = 2/gamma_L =", Delta)
def ev(Hmat, s, tgrid):
    out=[]
    for tq in tgrid: out.append(bloch(s.evolve(Operator(expm(-1j*Hmat*tq)))))
    return np.array(out)
Zm=np.diag([1,-1]).astype(complex); Ym=np.array([[0,-1j],[1j,0]])
psi0 = Statevector([1,0])
print("g/Delta | max dZ (aus M) | mean dZ (aus M) | max dZ (aus |0>, b_S=1) | mean (|0>) | Rabi P_max=(2g/D)^2/(1+(2g/D)^2) | (g/D)^2")
for gg in [0.01,0.05,0.1,0.3]:
    H=(Delta/2)*Zm+gg*Ym; Om=np.sqrt((Delta/2)**2+gg**2)
    tgrid=np.linspace(0,2*np.pi/Om*0.5*40,1601)  # 20 Rabi-Perioden pi/Om*...
    r1=ev(H,psi,tgrid); r0=ev(H,psi0,tgrid)
    dz1=r1[:,0]-bM[0]; dz0=1-r0[:,0]  # 1-<Z> = 2P(1)
    P=dz0/2
    rabi=(2*gg/Delta)**2/(1+(2*gg/Delta)**2)
    print(f"{gg/Delta:.5f} | {np.abs(dz1).max():.6f} | {dz1.mean():.6f} | {dz0.max():.6f} | {dz0.mean():.6f} | P_max {P.max():.6f} P_mean {P.mean():.6f} Rabi {rabi:.6f} | {(gg/Delta)**2:.6f}")
print("  Konvention: P(|0>->|1>) = (1-<Z>)/2; Rabi-Formel P_max = g^2/(g^2+(Delta/2)^2). Aus M startend: Bloch-Komponente Y=b_3 liegt in Richtung g -> Praezession um (Delta/2 Z + g Y) mit Achse n=(Delta/2,g) in (Z,Y).")

# ---------- T4 ----------
hdr("T4 Skala")
fs,fS,fs_abs = sp.symbols('u Sabs sabs', positive=True)
print("(a) Erzeuger invariant unter J_B (symbolisch): u:", sp.simplify(E_.dot(E_)+B_.dot(B_)-uv)==0,
      " |S|^2:", sp.simplify(B_.cross(E_).dot(B_.cross(E_))-S0.dot(S0))==0,
      " |s|^2:", sp.simplify(sch(E_,B_)*sp.conjugate(sch(E_,B_))-sv*sp.conjugate(sv))==0)
print("    unter R_a: u, |S|, |s|, b_3 invariant (T2); b_S -> -b_S unter J_B:", sp.simplify((E_.dot(E_)-B_.dot(B_))/uv+bS)==0)
print("    Identitaet u^2 = |s|^2 + 4|S|^2 (T2, Nullrest). Damit jedes f(u,|S|,|s|) gleich an M und T: E_M = E_T, keine Luecke.")
print("    numerisch M: u,|S|,|s| =", uM, np.linalg.norm(S_M), abs(Em@Em-Bm@Bm), " T:", ET@ET+BT@BT, np.linalg.norm(np.cross(ET,BT)), abs(ET@ET-BT@BT))
print("(b) Delta/u = 2/gamma_L =", 2/gL, " = 2 b_S(M) ; Amplitude g/Delta (Verschiebung g^2/Delta in u); Zeitskala hbar/Delta = u^-1 gL/2")
for gg in [0.01,0.05,0.1,0.3]: print(f"    g={gg}: g/Delta={gg/Delta:.5f}, g^2/Delta={gg**2/Delta:.6f} u, max. Rabi-Amplitude P={(2*gg/Delta)**2/(1+(2*gg/Delta)**2):.6f}")
print("(c) sigma_ij, T^{0mu}=(u, S) unter R_a invariant (T2: Nullreste) -> Gravitation (T^{mu nu}) sieht R_a nicht. J_B: u, sigma_ij invariant, S -> -S (T^{0i} wechselt Vorzeichen).")
print("(d) Groessen des Lecks: Winkel alpha, 2alpha, g/Delta (dimensionslos); u, |S|, Spannungen, Delta=2u/gamma_L, g (∝u); omega (Rate), nur wenn alpha(t) mit gesetzter Rate omega laeuft (∝ omega, nicht aus Bestand); alpha0 (freie Amplitude, dimensionslos, nicht gesetzt). Einheit liefert nur u (Feldskala).")
print("    b_S, b_C, b_3, gamma_L, beta: dimensionslos; <F>: ∝ sqrt(u); Energiezuwachs T-Anteil: ∝ u*alpha0^2.")

# ---------- T5 ----------
hdr("T5 Medium")
a0=sp.symbols('alpha0',positive=True)
print("T-Anteil (B^2/u) von M unter R_a: x/(1+x) + sin^2(a)/gamma_L ; Zuwachs <B^2> = u*(1-J0(2 a0))/(2 gamma_L) = u*(a0^2/2 - a0^4/6 + ...)/gamma_L")
print("Reihe:", sp.expand(ser/ sp.Symbol('gL')))
print("Zuwachs/u (a0=0.1) =", msin/gL, " T-Anteil gesamt Mittel =", x/(1+x)+msin/gL, " numerisch:", np.mean((Bs_**2).sum(0)/uu))
for U in [0.5,1,2,10]:
    print(f"  u={U}: <delta B^2> = {U*msin/gL:.6f}  (Zuwachs/u konstant = {msin/gL:.6f}) -> proportional zu u")
print("Zustandsgleichung: Energiedichte rho ∝ u*frac; Druck (Spannungstensor) invariant unter R_a (T2). Zuwachs ist Umverteilung E<->B bei konstanter u, sigma_ij; kein Beitrag zu rho, p; Zuwachs ∝ u (nicht u-unabhaengig).")
ov = lambda al_: (1+(-bM[0]**2*np.cos(2*al_)+bM[2]**2))/2
print("Zusatz: Bloch-Ueberlapp mit T-Zustand P_T(alpha)=(1-bS^2 cos2a+b3^2)/2: alpha=0 ->", ov(0), " alpha=pi/2 ->", ov(np.pi/2), " Zyklusmittel (a0=0.1):", np.mean(ov(al)))
