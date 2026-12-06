# Erkundung Punkt 48 (Marc Karte „De-Sitter-Augenblick ansehen“, 06.12.2026): Warum hat das OP5-Original bei t = ½ exakt w_eff = −1 (Ḣ = 0)?
# Drei-Moden-Lauf i u' = [M + C/t³] u, M = σ_y ⊕ 0, C = diag(1,−1,0)/4, a³ = J/t. Familie u₁ = (cos χ, e^{iφ} sin χ, 0), u₂ = e₃ (enthält das Original), Startzeit t₀ allgemein.
import os, sys
import sympy as sp, numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
L=[]
def p(*a): s=" ".join(str(x) for x in a); print(s); L.append(s)
t=sp.symbols('t',positive=True); chi,phi=sp.symbols('chi phi',real=True)
C=sp.diag(1,-1,0)/4; M=sp.Matrix([[0,-sp.I,0],[sp.I,0,0],[0,0,0]])
def jets(u,t0):
    H=M+C/t0**3; ud=-sp.I*H*u; udd=-sp.I*((-3*C/t0**4)*u+H*ud)
    tr=lambda A: sp.simplify(sp.re(sp.expand(A.trace())))
    return tr(u.H*C*u), 2*tr(u.H*C*ud), 2*(tr(ud.H*C*ud)+tr(u.H*C*udd))
u=sp.Matrix([[sp.cos(chi),0],[sp.exp(sp.I*phi)*sp.sin(chi),0],[0,1]])
J,Jd,Jdd=[sp.simplify(sp.expand_trig(x)) for x in jets(u,t)]
c,s=sp.symbols('c s')
p("Familie, Startzeit t₀ = t: J =",J,"; J' =",sp.simplify(Jd),"; J'' =",sp.simplify(Jdd))
Hdot3=sp.simplify(Jdd/J-(Jd/J)**2+1/t**2)
form=-4+sp.sin(2*chi)*sp.sin(phi)/(sp.cos(2*chi)*t**3)-4*sp.sin(2*chi)**2*sp.cos(phi)**2/sp.cos(2*chi)**2+1/t**2
p("3Ḣ(t₀) = −4 + s·sin φ/(c t₀³) − 4 s² cos²φ/c² + 1/t₀²  (c = cos 2χ, s = sin 2χ); Rest gegen sympy:",sp.simplify(sp.expand_trig(Hdot3-form)))
p("  ⇒ der konstante Teil −4 (aus M², ‖M‖ = 1) und 1/t₀² (aus a³ = J/t) heben sich genau bei t₀ = ½ = 1/(2‖M‖) auf.")
Hd_half=sp.simplify(form.subs(t,sp.Rational(1,2)))
p("  bei t₀ = ½: 3Ḣ =",sp.factor(sp.simplify(sp.expand_trig(Hd_half))),"= (4s/c²)(2c sin φ − s cos²φ)")
c0=sp.acos(2/sp.sqrt(6)); sub={chi:c0,phi:3*sp.pi/4}
p("Original: cos 2χ =",sp.nsimplify(sp.simplify(sp.cos(2*c0))),", sin 2χ =",sp.simplify(sp.sin(2*c0)),", φ = 3π/4; 2c sin φ =",sp.simplify((2*sp.cos(2*chi)*sp.sin(phi)).subs(sub)),
  ", s cos²φ =",sp.simplify((sp.sin(2*chi)*sp.cos(phi)**2).subs(sub)),"⇒ Ḣ(½) =",sp.simplify(Hd_half.subs(sub)))
p("Original mit allgemeiner Startzeit (gleiche Spalten bei t₀): 3Ḣ(t₀) =",sp.factor(sp.simplify(form.subs(sub))),"; Nullstelle nur t₀ = ½")
# Anteile in der Familie bei t₀ = ½
X,P=np.meshgrid(np.linspace(0,np.pi/4,801)[1:-1],np.linspace(0,2*np.pi,1601)[:-1])
cc,ss=np.cos(2*X),np.sin(2*X); Jn=cc/4; Jdn=-ss*np.cos(P)/2; Jddn=-cc+2*ss*np.sin(P)
H=(Jdn/Jn-2)/3; Hd=(Jddn/Jn-(Jdn/Jn)**2+4)/3; hit=(H>0)&(Hd+H**2>0)
p(f"Familie bei t₀ = ½ (Gitter 799×1600): Anteil mit H, ä > 0: {hit.mean():.4f}; davon Ḣ > 0 (w < −1): {(Hd[hit]>0).mean():.3f}, Ḣ < 0 (−1 < w < −⅓): {(Hd[hit]<0).mean():.3f}; Ḣ = 0 ist eine Kurve (Maß null)")
p("Einordnung: w = −1 (Ḣ = 0) ist die Grenze zwischen „stärker als Λ“ und gewöhnlicher Beschleunigung; für jede Startzeit ist sie eine Kurve (Maß null) im Raum der Anfangsdaten.")
p("Bei t₀ = ½ = 1/(2‖M‖) heben sich der konstante Teil und 1/t₀² auf, die Kurve wird tan 2χ = 2 sin φ/cos²φ. Das gewählte Datum (2, −1 + i, 0)/√6 der OP5-Notiz liegt genau darauf")
p("(rationale Werte J, J', J'' = 1/12, 1/3, 1); mit denselben Spalten bei anderer Startzeit gilt Ḣ ≠ 0. Wahl der Notiz, keine Struktur des Laufs; die typische lokale Beschleunigung ist w < −1.")
open(os.path.join(OUT,'k_desitter_out.txt'),'w').write("\n".join(L)+"\n")
