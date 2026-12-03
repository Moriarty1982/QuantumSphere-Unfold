"""H383 k611: Ist die Rang-eins-Form des Triadenblocks nativ? SymPy exakt.
Triade (A,B,C), Spin s=(+1,+1,-1), S=diag(s). v=(1,1,sqrt2)/2."""
import sympy as s, random, itertools
import numpy as np
g, lam, a, b, eps, chi, t = s.symbols('g lambda a b epsilon chi t', real=True)
r2 = s.sqrt(2)
sv = [1, 1, -1]; S = s.diag(*sv)
v = s.Matrix([1, 1, r2]) / 2
H = s.Matrix([[0, g, r2*g], [g, 0, r2*g], [r2*g, r2*g, g]])

print("=== Kontrolle ===")
print("H - (-g I + 4 g v v^T) =", s.simplify(H - (-g*s.eye(3) + 4*g*v*v.T)).tolist())
print("Eigenwerte:", H.eigenvals(), " Gewichte v:", [x**2 for x in v], " Sum w^2 s:", sum(x**2*si for x, si in zip(v, sv)))

print("\n=== Teil A ===")
# P1: Block c + lam w w^T mit w=(a,a,b); g=lam a^2, chi=lam a b, eps(rel)=lam(b^2-a^2)
w = s.Matrix([a, a, b]); Om = lam*w*w.T
g_ = Om[0, 1]; chi_ = Om[0, 2]; eps_ = Om[2, 2] - Om[0, 0]
print("g, chi, eps_rel =", g_, chi_, eps_)
# (1) Kanalbedingung chi^2 = g(3g-eps) (Schur-Summenkanal bei z=3g gibt 3g, Differenzkanal -g)
chan = s.simplify(chi_**2 - g_*(3*g_ - eps_))
print("chi^2 - g(3g-eps) =", s.factor(chan), " Nullstellen b:", s.solve(chan, b))
print("  => Kanalverhaeltnis (3g,-g) bei z=3g allein erzwingt b^2=2a^2 (w prop (1,1,+-sqrt2))")
# (2) W-Bedingungen eps=g, chi=sqrt2 g, g>0
sol = s.solve([eps_ - g_, chi_ - r2*g_], [b, lam], dict=True)
print("Loesungen eps=g, chi=sqrt2 g (b, lam):", sol)
print("  eps=g allein:", s.solve(eps_ - g_, b), " chi=sqrt2 g allein:", s.solve(chi_ - r2*g_, b))
# Aequivalenz: b=sqrt2 a -> w prop v
wv = w.subs(b, r2*a); print("w(b=sqrt2 a) parallel v:", s.simplify(wv - 2*a*v).tolist())
print("Vorzeichen: b=-sqrt2 a gibt chi=-sqrt2 g (Phase von C); w'=(1,1,-sqrt2)/2, <v|w'> =", s.simplify((v.T*s.Matrix([1,1,-r2])/2)[0]))
# P2: Axialtransfer sum w_i^2 s_i = 2a^2 - b^2 = 0
ax = s.simplify(sum(w[i]**2*sv[i] for i in range(3)))
print("Axialtransfer sum w^2 s =", ax, " Nullstellen b:", s.solve(ax, b))
print("  => b^2=2a^2, identisch zur Kanalbedingung (P1) -- w prop v bis auf Vorzeichen von b")
# Nicht symmetrisches w=(a1,a2,b): Axialneutralitaet allein
a1, a2 = s.symbols('a1 a2', real=True)
print("unsymmetrisch: a1^2+a2^2-b^2=0 ist eine Kegelflaeche (kein eindeutiges w); Symmetrie w1=w2 noetig fuer Eindeutigkeit")

print("\n=== Teil B: Katalog ===")
def analyse(name, M, note=""):
    M = s.Matrix(M); r = M.rank()
    print(f"\n({name}) Rang {r}. {note}")
    print("  Block:", M.tolist()); print("  Eigenwerte:", M.eigenvals())
    if r == 1:
        ev = [(val, vecs) for val, m, vecs in M.eigenvects() if val != 0][0]
        val, vecs = ev; w0 = vecs[0]; w0 = w0/ w0.norm()
        ax_ = s.simplify(sum(w0[i]**2*sv[i] for i in range(3)))
        print("  lambda =", val, " w (normiert) =", w0.T.tolist(), " Axialtransfer sum w^2 s =", ax_)
        par = s.simplify(w0.cross(v).norm()) == 0
        print("  w parallel v:", par, "  (|<v|w>| =", s.simplify(abs((v.T*w0)[0])), ")")
        if s.simplify(M[0,1]-M[1,0])==0 and s.simplify(M[0,2]-M[1,2])==0:
            gg, cc, ee = M[0,1], M[0,2], M[2,2]-M[0,0]
            print(f"  W-Form: g={gg}, chi={cc}, eps_rel={ee}; Rest chi^2-g(3g-eps) =", s.simplify(cc**2-gg*(3*gg-ee)),
                  "; eps-g =", s.simplify(ee-gg), "; chi-sqrt2 g =", s.simplify(cc-r2*gg))
    else:
        print("  Rang ist nicht eins; Eigenvektoren:", [(val, [list(x) for x in vecs]) for val, m, vecs in M.eigenvects()])
    return M
l = s.symbols('lambda', positive=True)
w1 = s.Matrix([1, 1, 1])
analyse("i H147-Skalar, gleiche Kopplung", l*w1*w1.T, "Fundstelle generationszahl_h138/Ergebnis_H147_Rest_als_Graviton.md (H147d: c o c gleich gewichtet; Zeile 'Rest'), H344 (zwei_arme_ablenkung_h344) und kern_hc_halb_h380/Erkundung_W_Vermittler.md; wirkt dort auf 4 Generationskopien, nicht auf Triadenkanaele: Uebertragung ist Annahme.")
# Lesart (ii): einzelner gelueckter Modus; Schur: M_eff = -mu^2/(Delta - z) |b><b|
mu, Dl, z = s.symbols('mu Delta z', positive=True)
bb = s.Matrix([a, a, b])
Meff = -mu**2/(Dl - z)*bb*bb.T
print("\n(ii) Elimination einer Mode (native-operator-link.tex:204-250, v480:native-schur-mass / native-flat-gap-mass): V = mu*b^T (1x3), M_eff(z) = -V^*(Delta-z)^-1 V")
print("  Block:", Meff.tolist(), " Rang:", Meff.rank(), " Kopplungsvektor b NICHT festgelegt (Zeile 'No native values of mu, Delta or the triadic matrix elements').")
print("  Axialtransfer sum b^2 s =", s.simplify(2*a**2 - b**2), " parallel v genau fuer b=+-sqrt2 a")
print("  Vorzeichen: lambda_eff = -mu^2/(Delta-z) < 0 fuer z<Delta; g = lambda a^2 <0 (Spektrum des Blocks dann {3g,-g,-g} mit g<0)")
analyse("ii-a gleich gekoppelt b=(1,1,1) (Lesart #627, chi=g)", -mu**2/(Dl-z)*w1*w1.T)
analyse("ii-b b=(1,1,sqrt2)", -mu**2/(Dl-z)*s.Matrix([1,1,r2])*s.Matrix([1,1,r2]).T, "nur durch Wahl, nicht Bestand")
# (iii) U_C7
P_probe = s.diag(1, 1, 0)
analyse("iii-a U_C7, P = Sondenebene: lambda_C (1-P)", l*(s.eye(3)-P_probe), "thm:variational-form, sources/research/parts/v470/10_sphaera_and_physics.tex:2200-2215; P-Wahl nicht festgelegt")
analyse("iii-b U_C7, P = ganze Triade", l*(s.eye(3)-s.eye(3)))
for nm, p in (("v", v), ("(1,1,0)/sqrt2", s.Matrix([1,1,0])/r2)):
    analyse(f"iii-c U_C7, P = |{nm}><{nm}|: lambda_C(1-P)", l*(s.eye(3)-p*p.T), "Rang 2; Rang eins nur fuer Rang-2-P")
# (iv) U_HC
print("\n(iv) U_HC = lambda_H ||H_C - Lambda[M,P]||^2 (v470/10_sphaera_and_physics.tex:2160-2215, prop:closure-equation Zeile 2144): quadratische Strafe auf das Feld H_C, KEIN Operator auf Psi; kein Triadenblock.")
print("  Diagnose [M,P] fuer M=H_W:")
for nm, P in (("Sondenebene", P_probe), ("|v><v|", v*v.T), ("e3", s.diag(0,0,1))):
    Cm = H*P - P*H
    print(f"   P={nm}: [H,P] =", Cm.tolist(), " Rang", Cm.rank(), " [H,P]^T[H,P] Rang", (Cm.T*Cm).rank())
print("   -> P=|v><v| ist invariant unter H_W (Eigenvektor): [H,P]=0, Lambda=0 (HC_Closure_Load_Stability.md: Lambda=0 bei exakter Schliessung); folgt aus W-Form, erzeugt sie nicht.")
# (v) Selektor
C = s.Matrix([[0, s.Rational(1,4), 0], [s.Rational(1,4), 0, 0], [0, 0, 0]])
analyse("v-a Selektor C = sigma_x/4 + 0", C, "analysis/OP5_Triadic_Sonde_Field_Equation.md Z.29 (C=diag(1,-1,0)/4 in Summe/Differenz-Basis), H381 Vorab Z.14/32; Kopplung F(t) C mit skalarem F")
analyse("v-b C^2", C*C, "= diag(1,1,0)/16, Projektor auf Sondenebene")
# (vi)
print("\n(vi) HC-Projektor 1/2(1+j) (hc_zwei_haelften_h311/Ergebnis_H311:30: e+ = c+d j, c=d=1/2) ist ein Projektor in der Algebra, die Triade (A,B,C) ist dort nicht als j-Eigenraeume identifiziert: kein Triadenblock im Bestand.")
print("  Nur illustrativ, falls j=S (Annahme): 1/2(1+S) und 1/2(1-S):")
analyse("vi-a (1+S)/2", (s.eye(3)+S)/2); analyse("vi-b (1-S)/2", (s.eye(3)-S)/2)
analyse("vi-c j = A<->B-Tausch, (1+j)/2 auf Sondenebene", s.Matrix([[1,1,0],[1,1,0],[0,0,0]])/2)
# (vii)
print("\n(vii) Spinbilanz-Bilinearform der #628-Torsion: X^a = Psibar (C x gamma^a) Psi (OP5_Vector_Torsion_Field_Equation.md Z.5; OP5_Triadic_Sonde_Field_Equation.md Z.3): C ist die Bilinearform, die Dynamik i u' = [M + F(t) C] u traegt F*C als Kopplung.")
print("  Der Vermittler ist also C (siehe v-a): Rang 2, spurfrei, ZWEI Eigenvektoren (1,+-1,0)/sqrt2 mit Eigenwerten +-1/4, dritte Mode p ungekoppelt. Axiale Quelle = spurfreier Teil von A^+A+B^+B (Ausschluss zweier Sonden, Z.4); kein Triadenblock mit w3 != 0.")
print("  Rang-eins-Anteile von C: C=(1/4)(|s><s|-|d><d|), s=(1,1,0)/sqrt2, d=(1,-1,0)/sqrt2; jeweils w3=0, normierter Axialtransfer +1")

print("\n=== Teil C ===")
# Kommutator [Om,S], Om = c + lam w w^T
w3v = s.Matrix(s.symbols('w1 w2 w3', real=True)); W1, W2, W3 = w3v
comm = (lam*w3v*w3v.T)*S - S*(lam*w3v*w3v.T)
print("[Om,S] =", comm.tolist())
print("Kommutator verschwindet genau fuer w3*(w1,w2)=0 (S w = +-w): ", s.solve([comm[0,2], comm[1,2]], [W3]) , "bzw. w1=w2=0 oder w3=0")
u = s.Matrix(s.symbols('u1 u2 u3'))
dS = s.simplify(s.I*(u.H*comm*u)[0])
print("d<S>/dt = i<u|[Om,S]|u> =", dS)
# fuer reelles u0=v: Null bei t=0 fuer alle reellen w; zweite Ableitung
Om = lam*w3v*w3v.T

dd = (Om*S-S*Om); nested = Om*dd-dd*Om
d2S = s.simplify(-(v.T*nested*v)[0])
print("d2<S>/dt2(0) fuer u0=v (reell) =", s.factor(d2S))
ws = s.Matrix([a, a, b])
d2s = s.factor(s.simplify(d2S.subs({W1: a, W2: a, W3: b})))
print("  symmetrisch w=(a,a,b):", d2s, " Nullstellen b:", s.solve(d2s, b))
# <S>(t) exakt fuer symmetrisches w, u0 = v: Zerlegung u0 in Eigenraeume von Om
n2 = 2*a**2 + b**2
print("  Om w = lam n2 w;  v = alpha w/|w| + v_perp,  <S>(t) = const iff v Eigenvektor oder S-invariant")
# Eigenvektor-Bedingung: v parallel w oder v perp w
print("  v Eigenvektor von lam w w^T  <=> w parallel v (b=sqrt2 a) oder w perp v: <v|w> =", s.factor(s.simplify((v.T*ws)[0])), "-> b=-sqrt2 a")
print("  Beide Zweige geben <S>(t)=0 fuer alle t (u0=v stationaer). Zusaetzlich S-erhaltende Zweige: w3=0 oder w1=w2=0.")
# Numerische Stichproben
rng = np.random.default_rng(1)
Sn = np.diag([1., 1., -1.]); vn = np.array([1, 1, np.sqrt(2)])/2
def maxS(wv, lamv, u0, T=np.linspace(0, 20, 401)):
    O = lamv*np.outer(wv, wv); ev, U = np.linalg.eigh(O); out = 0
    for tt in T:
        ut = U @ (np.exp(-1j*ev*tt) * (U.conj().T @ u0)); out = max(out, abs(np.real(ut.conj() @ Sn @ ut)))
    return out
print("\nStichproben, u0 = v (reell), 2000 zufaellige symmetrische w=(a,a,b), lambda=1: max_t |<S>|")
cnt = 0; hits = []
for k in range(2000):
    aa, bb_ = rng.normal(), rng.normal(); wv = np.array([aa, aa, bb_]); m = maxS(wv, 1.0, vn.astype(complex))
    if m < 1e-9: hits.append(bb_/aa)
print("  Treffer (<S> == 0 fuer alle t) bei b/a:", sorted(set(np.round(hits, 6))), " (n =", len(hits), "von 2000; die Treffermenge hat Mass Null)")
# gezielt
for lab, wv in (("w=v", [1,1,np.sqrt(2)]), ("w=(1,1,-sqrt2)", [1,1,-np.sqrt(2)]), ("w=(1,1,1)", [1,1,1]), ("w=(1,1,0)", [1,1,0]), ("w=(0,0,1)", [0,0,1]), ("w=(1,1,2)", [1,1,2]), ("w=(1,-1,0.3)", [1,-1,0.3]), ("w=(1,0,0)", [1,0,0])):
    print(f"  {lab}: max|<S>| = {maxS(np.array(wv, float), 1.0, vn.astype(complex)):.3e}")
print("Allgemeine (nicht symmetrische) zufaellige w, 2000 Stueck, u0 = v:")
hits = 0
for k in range(2000):
    wv = rng.normal(size=3)
    if maxS(wv, 1.0, vn.astype(complex)) < 1e-9: hits += 1
print("  Treffer:", hits)
# beliebige Phasen des spinbilanzierten Startzustands
print("Spinbilanzierter Startzustand mit zufaelligen Phasen (|u|=|v|), w=v bzw. w=(1,1,-sqrt2):")
for lab, wv in (("w=v", [1,1,np.sqrt(2)]), ("w=(1,1,-sqrt2)", [1,1,-np.sqrt(2)])):
    mx = 0
    for k in range(200):
        ph = np.exp(1j*rng.uniform(0, 2*np.pi, 3)); mx = max(mx, maxS(np.array(wv, float), 1.0, vn*ph, np.linspace(0, 10, 101)))
    print(f"  {lab}: max ueber Phasen und t |<S>| = {mx:.3e}")
print("  (Bei w=v bleibt <S>=0 nur fuer die in Phase mit v liegenden Startzustaende; Phasen erzeugen Axialspinfluss,", "siehe Zahlen.)")
print("\nBestandsregel fuer axiale Neutralitaet: keine gefunden (siehe Bericht); nur OP5_Vector_Torsion/Triadic fordern verschwindende axiale RAUMquelle als Bedingung an die Anfangsdaten (u^+u = s I2), nicht an den Vermittler.")
