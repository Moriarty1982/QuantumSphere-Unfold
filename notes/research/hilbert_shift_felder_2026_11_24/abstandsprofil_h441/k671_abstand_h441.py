#!/usr/bin/env python3
"""H441 / k671: Abstandsprofil. Aufruf: python3 k671_abstand_h441.py | tee k671_out.txt
Einheiten: Heaviside-Lorentz, c=1, hbar=1. Normierung W = 2(E1.E2+B1.B2) wie H440."""
import numpy as np, sympy as sp
from scipy import integrate
from qiskit.quantum_info import SparsePauliOp, Statevector
np.set_printoptions(precision=6, suppress=True, linewidth=140)
def hdr(t): print("\n"+"="*8, t, "="*8)
beta = 0.5494056; v = beta; gam = 1/np.sqrt(1-v*v)

# ================= T1 =================
hdr("T1 Feld einer gleichfoermig bewegten Punktladung (e=1, v=beta x^)")
def fields(R, al):
    Rh = np.array([np.cos(al), np.sin(al), 0.]); den = 4*np.pi*R**2*(1-v*v*np.sin(al)**2)**1.5
    E = (1-v*v)*Rh/den; B = np.cross([v,0,0], E); return E, B
print("%7s %8s %12s %12s %12s %12s %12s %12s" % ("alpha","R","E.B","|B|/|E|","beta sin a","|p|","|q|","p.q"))
for al in (0.0, np.pi/6, np.pi/3, np.pi/2):
    for R in (1.0, 10.0):
        E,B = fields(R,al); p=(E+B)/2; q=(E-B)/2
        print("%7.4f %8.2f %12.3e %12.6f %12.6f %12.4e %12.4e %12.4e" % (al,R,E@B,np.linalg.norm(B)/np.linalg.norm(E),beta*np.sin(al),np.linalg.norm(p),np.linalg.norm(q),p@q))
print("alpha=90 Grad: |B|/|E| =", np.linalg.norm(fields(1,np.pi/2)[1])/np.linalg.norm(fields(1,np.pi/2)[0]), " = beta ->", beta, "  => Zustand M")
Rs = np.arange(1,101.)
print("\nExponent-Fit log|.| ueber R=1..100:")
maxdiff = 0
for al in (0.0, 0.3, np.pi/4, 1.0, np.pi/2):
    P=[];Q=[];PQ=[]
    for R in Rs:
        E,B=fields(R,al); p=(E+B)/2; q=(E-B)/2; P.append(np.linalg.norm(p)); Q.append(np.linalg.norm(q)); PQ.append(p@q); maxdiff=max(maxdiff,abs(P[-1]-Q[-1])/P[-1])
    print(" alpha=%.4f: Exponent |p| = %.6f, |q| = %.6f, p.q = %.6f ; |q|/|p| (R=1) = %.12f" % (al,np.polyfit(np.log(Rs),np.log(P),1)[0],np.polyfit(np.log(Rs),np.log(Q),1)[0],np.polyfit(np.log(Rs),np.log(PQ),1)[0],Q[0]/P[0]))
print("max relative |(|p|-|q|)|/|p| ueber alle R, alpha:", maxdiff, " (E.B=0 => |p|=|q| = sqrt(E^2+B^2)/2 ueberall, nicht nur bei einem Winkel)")
print("p.q = (E^2-B^2)/4 = E^2 (1 - beta^2 sin^2 a)/4 >= 0 (nie negativ fuer beta<1); |q| verschwindet nirgends (|q|/|p|=1).")
print("Zusatz: |q|/|p| = 1 heisst: Feld ist transversal-gleichfoermig (E.B=0); Verhaeltnis q.p/|p|^2 = (1-beta^2 sin^2 a)/(1+beta^2 sin^2 a):")
for al in (0,np.pi/2):
    E,B=fields(1,al); p=(E+B)/2;q=(E-B)/2; print("  alpha=%.4f: %.8f vs %.8f" % (al,p@q/(p@p),(1-(beta*np.sin(al))**2)/(1+(beta*np.sin(al))**2)))

# ================= T2 =================
hdr("T2 Wechselwirkungsenergie ruhender Quellen (e=g=1 Einheit je Feldtyp)")
def half_space_U(r):
    # I = int E1.E2 d^3x fuer e1=e2=1: 2 * (Halbraum naeher an Ladung 1), Kugelkoord. um Ladung 1, Polarachse zu Ladung 2
    def inner(c):
        f = lambda rho: (rho-r*c)/(rho*rho-2*rho*r*c+r*r)**1.5
        if c>0: return integrate.quad(f,0,r/(2*c),epsabs=1e-13,epsrel=1e-13)[0]
        return integrate.quad(f,0,np.inf,epsabs=1e-13,epsrel=1e-13)[0]
    val = integrate.quad(inner,-1,1,epsabs=1e-11,epsrel=1e-11,limit=200)[0]
    return 2*(2*np.pi*val)/(4*np.pi)**2
print("%8s %16s %16s %12s" % ("r","num int E1.E2","1/(4 pi r)","r*num*4pi"))
vals=[]
for r in (0.5,1,2,4,8):
    u=half_space_U(r); vals.append(u); print("%8.2f %16.10f %16.10f %12.8f" % (r,u,1/(4*np.pi*r),u*4*np.pi*r))
rr=np.array([0.5,1,2,4,8]); print("Exponent-Fit int E1.E2 ~ r^n: n =", np.polyfit(np.log(rr),np.log(vals),1)[0])
print("Magnetische Ladungen: B_i = g_i r^/(4 pi r^2) -> int B1.B2 = g1 g2/(4 pi r) (gleiche Rechnung). Gesamt int(E1.E2+B1.B2) = (e1e2+g1g2)/(4 pi r)")
print("Normierung W = 2(E1.E2+B1.B2) (H440): W = 2(e1e2+g1g2)/(4 pi r).")
e1,e2,g1,g2,a1,a2,b1,b2,s1,s2,r=sp.symbols('e1 e2 g1 g2 a1 a2 b1 b2 s1 s2 r',real=True)
# a=(e+g)/2, b=(e-g)/2; Sprung s: e<->g  =>  e=a+s b, g=a-s b
sub={e1:a1+s1*b1,g1:a1-s1*b1,e2:a2+s2*b2,g2:a2-s2*b2}
Wexpr=sp.expand((2*(e1*e2+g1*g2)/(4*sp.pi*r)).subs(sub))
target=(4*a1*a2+4*s1*s2*b1*b2)/(4*sp.pi*r)
print("W(e=a+s b, g=a-s b) =", sp.simplify(Wexpr))
print("W - [4 a1 a2 + 4 s1 s2 b1 b2]/(4 pi r) mit s_i^2=1 reduziert:", sp.simplify(sp.expand(Wexpr-target).subs({s1**2:1,s2**2:1})), "  (Faktor 1; U ohne den Vorfaktor 2 waere halb so gross)")
print("Kreuzterme a_i b_j s_j:", sp.simplify(sp.expand(Wexpr).coeff(s1,1).subs(s2,0)),"-> verschwinden (s1 s2^0 Koeff.). Nur s1*s2-Term bleibt:  J(r)=kappa/r mit kappa = 4 b1 b2/(4 pi) = b1 b2/pi")
print("Quelle nur elektrisch (g=0): a=b=e/2 => kappa = e1 e2/(4 pi) =", "alpha = 1/137.036 (e1=e2=e) in W-Normierung; in U-Normierung (ohne 2): kappa_U = alpha/2.")
alpha_em=1/137.036
print("Zahlenpruefung: e1=e2=e, g=0, e^2/(4pi)=alpha: kappa =", 4*(0.5)**2*alpha_em, " (=alpha)")
# (iii) gleiche Geschwindigkeit
hdr("T2 (iii) beide Ladungen gleiche Geschwindigkeit beta (numerisch real-space, ohne Faktor 2)")
def U_moving(par):
    # r=1 im Laborsystem; par: Trennung laengs x (True) oder senkrecht (False). x'=gamma x Raum.
    r = 1.0
    rvec = np.array([gam*r,0,0]) if par else np.array([0,r,0.])
    rl = np.linalg.norm(rvec); rh = rvec/rl
    # Basis: e3=rh; e1,e2 senkrecht
    t = np.array([1.,0,0]) if abs(rh[0])<0.9 else np.array([0,1.,0]); e1_=np.cross(rh,t); e1_/=np.linalg.norm(e1_); e2_=np.cross(rh,e1_)
    M = np.diag([1., gam**2*(1+v*v), gam**2*(1+v*v)])
    gc,gw = np.polynomial.legendre.leggauss(80); phis=np.linspace(0,2*np.pi,24,endpoint=False)
    def inner(c,phi):
        s=np.sqrt(max(1-c*c,0)); n=c*rh+s*(np.cos(phi)*e1_+np.sin(phi)*e2_)
        def f(rho):
            d=rho*n-rvec; return n@M@d/np.linalg.norm(d)**3
        up = rl/(2*c) if c>0 else np.inf
        return integrate.quad(f,0,up,epsabs=1e-12,epsrel=1e-12,limit=200)[0]
    tot=0
    for c,w in zip(gc,gw):
        tot+=w*np.mean([inner(c,ph) for ph in phis])*2*np.pi
    return 2*tot/gam/(4*np.pi)**2
for par,name in ((True,"parallel zur Bewegung"),(False,"senkrecht zur Bewegung")):
    u=U_moving(par); an=(1+v*v)/(4*np.pi) if par else gam/(4*np.pi)
    print("%-24s num r*U = %.8f  analytisch = %.8f  Faktor gegenueber ruhend (1/(4 pi r)): num %.6f" % (name,u,an,u*4*np.pi))
print("Analytisch (Fourier, D=k_perp^2+k_x^2/gamma^2):  U = e1e2 gamma/(4 pi rho') [ (1+beta^2) - beta^2 r_perp^2/rho'^2 ], rho'^2=gamma^2 x^2+r_perp^2")
print("  parallel:     U = (1+beta^2)/(4 pi r) = (2 gamma^2-1)/(gamma^2) /(4 pi r)  ->", 1+beta**2)
print("  senkrecht:    U = gamma/(4 pi r)                                         ->", gam)
print("  (Feldenergie-Integral nicht Lorentz-invariant; beta->0 ergibt 1; Faktor 2 fuer W-Normierung.)")
print("  gamma =",gam," 1+beta^2 =",1+beta**2)

# ================= T3 =================
hdr("T3 Bindung E0(r) = -sqrt(kappa^2/r^2 + 4 Gamma^2)")
k,G,rs,l = sp.symbols('kappa Gamma r ell',positive=True)
E0 = -sp.sqrt(k**2/rs**2+4*G**2)
ser = sp.series(E0, rs, sp.oo, 6)
print("Reihe r->oo:", ser)
F = -sp.diff(E0,rs); print("F = -dE0/dr =", sp.simplify(F), " (<0 fuer alle r: zeigt zu kleinerem r = anziehend)")
print("F fuer r>>ell: Reihe", sp.series(F,rs,sp.oo,6), "; fuer r<<ell:", sp.series(F,rs,0,2))
kap=2.0; Gam=1.0; ell=kap/(2*Gam)
def Ef(r): return -np.sqrt(kap**2/r**2+4*Gam**2)
def Ff(r,h=1e-6): return -(Ef(r+h)-Ef(r-h))/(2*h)
for lo,hi,name in ((1e-3,1e-2,"r<<ell"),(1e2,1e3,"r>>ell")):
    rgrid=np.geomspace(lo,hi,30); Fv=np.array([Ff(x,h=x*1e-5) for x in rgrid])
    print(" Fit |F| ~ r^n  %s (r in [%g,%g], kappa=2, Gamma=1): n = %.6f, Vorzeichen F: %s" % (name,lo,hi,np.polyfit(np.log(rgrid),np.log(abs(Fv)),1)[0],"negativ (anziehend)" if (Fv<0).all() else "gemischt"))
print("\nQiskit: H = -Gamma(X1+X2) + (kappa/r) Z1Z2, Gamma=1, kappa=2 => ell=1")
print("%6s %10s %14s %14s %14s %14s" % ("r/ell","J","E0 qiskit","-sqrt(J2+4)","<Z1Z2>","-J/sqrt(J2+4)"))
for x in (0.1,0.5,1,2,10):
    Jv=kap/(x*ell); H=SparsePauliOp.from_list([("IX",-Gam),("XI",-Gam),("ZZ",Jv)])
    w,vv=np.linalg.eigh(H.to_matrix()); g=Statevector(np.ascontiguousarray(vv[:,0]))
    print("%6.2f %10.4f %14.8f %14.8f %14.8f %14.8f" % (x,Jv,w[0],-np.sqrt(Jv**2+4),g.expectation_value(SparsePauliOp.from_list([("ZZ",1.0)])).real,-Jv/np.sqrt(Jv**2+4)))

# ================= T4 =================
hdr("T4 4D harmonische Moden, Weg (b)")
rr_,a_,m_=sp.symbols('r a m',positive=True)
f=rr_**a_; lap=sp.simplify(sp.diff(f,rr_,2)+3/rr_*sp.diff(f,rr_)-m_*(m_+2)/rr_**2*f)
print("Delta_4 (r^a Y_m) = r^(a-2) [a(a+2)-m(m+2)] Y_m ->", sp.factor(sp.simplify(lap/f*rr_**2)), " (Y_m: S^3-Eigenwert -m(m+2))")
print("a(a+2)=m(m+2) Loesungen:", sp.solve(sp.Eq(a_*(a_+2),m_*(m_+2)),a_))
for mm in range(0,5):
    res=[sp.simplify(lap.subs(m_,mm).subs(a_,aa)) for aa in (mm,-mm-2)]
    print(" m=%d: Delta4(r^%d Y)/..=%s, Delta4(r^%d Y)/..=%s" % (mm,mm,res[0],-mm-2,res[1]))
# 4D Kopplung zweier m=0 Quellen: G=1/(4 pi^2 R^2); int grad G1.grad G2 d^4x ?= G(r)
def U4(r):
    # Halbraum um Ladung 1; x = rho(cos chi, sin chi w3); Mass rho^3 sin^2chi drho dchi * 4 pi ; grad G = -2 R/(4pi^2 R^4)
    def inner(chi):
        c=np.cos(chi)
        f=lambda rho: rho**3*(4*(rho*rho - rho*r*c))/((4*np.pi**2)**2*rho**4*(rho*rho-2*rho*r*c+r*r)**2)
        up= r/(2*c) if c>0 else np.inf
        return integrate.quad(f,0,up,epsabs=1e-13,epsrel=1e-12,limit=200)[0]*np.sin(chi)**2*4*np.pi
    return 2*integrate.quad(inner,0,np.pi,epsabs=1e-11,epsrel=1e-10,limit=200)[0]
vv4=[];rr4=np.array([0.5,1,2,4])
print("%6s %16s %16s %12s" % ("r","int gradG1.gradG2","G(r)=1/(4pi^2 r^2)","Verh."))
for r in rr4:
    u=U4(r); vv4.append(u); print("%6.2f %16.10f %16.10f %12.8f" % (r,u,1/(4*np.pi**2*r**2),u*4*np.pi**2*r**2))
print("Exponent-Fit 4D-Kopplung: n =", np.polyfit(np.log(rr4),np.log(vv4),1)[0], "(analytisch: int grad G1.grad G2 = G(r) ~ r^-2)")
print("=> J4(r)=kappa4/r^2;  E0=-sqrt(kappa4^2/r^4+4 Gamma^2) = -2Gamma - kappa4^2/(4 Gamma r^4)+...; F ~ -r^-5 (anziehend); kleines r: -|kappa4|/r^2")
print("\nTabelle Weg (a) Maxwell 3D  vs  Weg (b) Tiefe=ln r (4D, m=0):")
print("%-34s %-24s %-24s" % ("","(a) 3D Coulomb","(b) 4D harmonisch"))
for row in (("Feld der Quelle","~ r^-2","~ r^-3 (grad G)"),("Kopplung J(r)","kappa/r","kappa4/r^2"),("E0, r<<ell","-|kappa|/r","-|kappa4|/r^2"),("E0, r>>ell","-2G - kappa^2/(4G r^2)","-2G - kappa4^2/(4G r^4)"),("Kraft r>>ell","-kappa^2/(2G r^3)","-kappa4^2/(G r^5)"),("Kraft r<<ell","-kappa/r^2","-2 kappa4/r^3"),("Vorzeichen","anziehend","anziehend"),("Laenge ell","|kappa|/(2G)","sqrt(|kappa4|/(2G))")):
    print("%-34s %-24s %-24s" % row)
print("Beide Wege: Exponent ohne neue Zahl nur mit Lesart (Punktquelle / Tiefe=ln r); Staerke kappa bzw. kappa4 haengt an Ladung/Normierung, Gamma gesetzt.")

# ================= T5 =================
hdr("T5 Skalen")
al=1/137.036
print("kappa dimensionslos (hbar=c=1): kappa = 4 b1 b2/(4 pi), g=0, b=e/2 => kappa = e^2/(4 pi) = alpha =", al)
print("[E0] = Energie=1/Laenge; J=kappa/r hat Dimension 1/Laenge ok. ell = kappa/(2 Gamma): Laenge, wenn Gamma Energie.")
print("ell * Gamma = kappa/2 =", al/2, " (U-Normierung: alpha/4 =", al/4,")")
print("Beispiel: Gamma = 1 (Einheit) -> ell = %.6f /Gamma" % (al/2))
print("Laenge ohne Gamma: NEIN. Aus kappa (dimensionslos), Potenzgesetz J=kappa/r und ħ=c=1 laesst sich keine Laenge bilden; im Bestand keine Laenge (r56, H283). Bei r<<ell: E0=-kappa/r skalenfrei; bei r>>ell: Gamma-abhaengig.")
