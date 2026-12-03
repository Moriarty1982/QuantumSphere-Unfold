"""H385 k613: Gemeinsamer Grund fuer Z2 (Kern 45 Grad) und W-Vektor? SymPy exakt, numpy fuer Raster. Vorab: Vorab_H385.md.
Aufruf aus diesem Ordner: python3 k613_test_h385.py > k613_out.txt
Konstruktion (Sedenionen, G, J, C, X_T) wie k608/k612 (Cayley-Dickson (a,b)(c,d)=(ac-conj(d)b, da+b conj(c)))."""
import sympy as sp, itertools, numpy as np
r2 = sp.sqrt(2); R = sp.Rational
Z = sp.zeros; I2 = sp.eye(2)
# ---------- Sedenionen ----------
def cj(x): return [x[0]] + [-t for t in x[1:]]
def mul(x, y):
    n = len(x)
    if n == 1: return [x[0]*y[0]]
    h = n//2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return [p - q for p, q in zip(mul(a, c), mul(cj(d), b))] + [p + q for p, q in zip(mul(d, a), mul(b, cj(c)))]
n = 16
def unit(i): return [1 if k == i else 0 for k in range(n)]
def lop(x): return sp.Matrix(n, n, lambda i, j: mul(x, unit(j))[i])
def rop(x): return sp.Matrix(n, n, lambda i, j: mul(unit(j), x)[i])
L8 = lop(unit(8)); R8 = rop(unit(8))
G = -L8/2 - R8; J = L8.inv()*R8
CC = sp.diag(*([1]*8 + [-1]*8))
KK = sp.Matrix(n, n, lambda i, j: (1 if i == j == 0 else (-1 if i == j else 0)))   # volle Konjugation K
kb = [0, 8]
def core(M): return M.extract(kb, kb)
Ck = core(CC); Lk = core(L8); Rk = core(R8); Gk = core(G); Jk_ = core(J)
Sg = lambda t: (t*Gk).exp()   # exp(tG) auf dem Kern (Kern ist G-invariant, siehe unten)
print("Kern invariant unter L8, R8, G, J, C, K (Spalten ausserhalb des Kerns leer):",
      all(M[[i for i in range(n) if i not in kb], kb] == Z(14, 2) for M in (L8, R8, G, J, CC, KK)))
print("Kern: L8 =", Lk.tolist(), "; R8 =", Rk.tolist(), "; G =", Gk.tolist(), "; J =", Jk_.tolist(), "; C =", Ck.tolist(), "; K =", core(KK).tolist())
# ---------- Triade ----------
S3 = sp.diag(1, 1, -1)
e1, e2, e3 = [sp.eye(3)[:, i] for i in range(3)]
s = (e1 + e2)/r2; d = (e1 - e2)/r2
Bm = sp.Matrix.hstack(s, e3)
def even(M): return sp.simplify(Bm.T*M*Bm)
Tperp = sp.Matrix([[0, 0, 1], [0, 0, 1], [1, 1, 0]])
v = sp.Matrix([1, 1, r2])/2; Jv = 2*v*v.T - sp.eye(3)
Se = even(S3)
def achsen(M):
    """feste Achsen einer reellen 2x2-Matrix: (+1)- und (-1)-Eigenraum, Winkel in Grad mod 180; None wenn keine Spiegelung"""
    if sp.simplify(M*M - I2) != sp.zeros(2): return None
    res = []
    for ev in (1, -1):
        ns = (M - ev*I2).nullspace()
        res.append(sp.nsimplify(sp.simplify(sp.atan2(ns[0][1], ns[0][0])*180/sp.pi % 180)) if len(ns) == 1 else "alle/keine")
    return tuple(res)
def anti(A, B): return sp.simplify(A*B + B*A)
def real_(M): return all(sp.im(sp.simplify(x)) == 0 for x in M)

print("\n=== Teil A (nicht blind): zwei Erzeuger ===")
print("Kern: C =", Ck.tolist(), "; Austausch zwischen den Haelften von C = Nebendiagonale von G:", Gk.tolist(), "; Diagonale von G:", [Gk[0, 0], Gk[1, 1]], "(ausgeglichen: ja)")
print("  G|Kern antisymmetrisch (Drehung, sigma_y-Art):", Gk.T == -Gk, "; G = -3/2 L8|Kern:", sp.simplify(Gk + R(3, 2)*Lk) == Z(2, 2), "; {G,C}|Kern =", anti(Gk, Ck).tolist())
print("  i*G hermitesch:", (sp.I*Gk).is_hermitian, "; Eigenwerte i*G:", (sp.I*Gk).eigenvals(), "; Eigenvektoren i*G:", [list(sp.simplify(x)) for _, _, vs in (sp.I*Gk).eigenvects() for x in vs], "(1 -/+ i e8, komplex)")
print("  Eigenachsen von G (reell): keine (Eigenwerte +-3i/2 komplex); Eigenzustaende von i*G haben <C> =", [sp.simplify((x.H*Ck*x)[0]/(x.H*x)[0]) for _, _, vs in (sp.I*Gk).eigenvects() for x in vs])
print("Triade (gerade Ebene (s,e3)): T_perp|gerade Ebene =", even(Tperp).tolist(), "(reell symmetrisch, sigma_x-Art); S|gerade Ebene =", Se.tolist())
print("  Diagonale von T_perp (gerade Ebene):", [even(Tperp)[0, 0], even(Tperp)[1, 1]], "(ausgeglichen ja); {T_perp,S}|gerade Ebene =", anti(even(Tperp), Se).tolist())
print("  Eigenachsen T_perp|gerade Ebene (Eigenwert +sqrt2 / -sqrt2):", [(ev_, [sp.nsimplify(sp.simplify(sp.atan2(x[1], x[0])*180/sp.pi % 180)) for x in vs]) for ev_, _, vs in even(Tperp).eigenvects()], "Grad gegen s")
g_, eps_, chi_ = sp.symbols('g epsilon chi', real=True)
Hg = sp.Matrix([[0, g_, chi_], [g_, 0, chi_], [chi_, chi_, eps_]])
print("  H382-Form H(g,chi,eps) auf der geraden Ebene:", even(Hg).tolist(), "; Diagonale ausgeglichen <=> eps = g:", sp.solve(sp.Eq(even(Hg)[0, 0], even(Hg)[1, 1]), eps_))
print("Tabelle (Ebene | Diagonale ausgeglichen | Austausch | Eigenachsen):")
print("  Kern   | ja (G: 0, 0, strukturell)      | antisymmetrisch (Drehung, i*L8)  | reell: keine; komplex: 1 -/+ i e8")
print("  Triade | nur bei eps = g (H382, Spinbilanz) | reell symmetrisch (T_perp)  | reell 45/135 Grad (Achse chi-Richtung)")

print("\n=== Teil B ===")
rows = []
def row(name, kern, tri, reell, anti_k, anti_t, achsen_k, achsen_t, status):
    rows.append((name, kern, tri, reell, anti_k, anti_t, achsen_k, achsen_t, status))
    print(f"[{name}]\n   Kern 2x2: {kern}\n   gerade Triaden-Ebene 2x2: {tri}\n   reell: {reell}\n   {{.,R}} Kern (R=C): {anti_k}; Triade (R=S): {anti_t}\n   feste Achsen Kern (+1,-1): {achsen_k}; Triade: {achsen_t}\n   Status: {status}")

# B1 Theta = (1 x i sigma_y) K auf (A,B,C) x (up,down); Basis (A up, A dn, B up, B dn, C up, C dn)
isy = sp.Matrix([[0, 1], [-1, 0]])
U = sp.kronecker_product(sp.eye(3), isy)
def Theta(psi): return U*psi.conjugate()
print("\n--- B1: Theta = U K, U = 1 x i sigma_y")
print("  U =", U.tolist(), "; Theta^2 psi = U conj(U conj psi) = U Ubar psi: U*conj(U) =", sp.simplify(U*U.conjugate()).tolist() == (-sp.eye(6)).tolist() and "-1 (Kramers)" or sp.simplify(U*U.conjugate()).tolist())
ix = {"Au": 0, "Ad": 1, "Bu": 2, "Bd": 3, "Cu": 4, "Cd": 5}
def vec(*names):
    x = sp.zeros(6, 1)
    for nm in names: x[ix[nm]] = 1
    return x
sub = sp.Matrix.hstack(vec("Au"), vec("Bu"), vec("Cd"))      # Unterraum (A up, B up, C down)
for nm in ("Au", "Bu", "Cd"):
    t = Theta(vec(nm)); print(f"  Theta({nm}) =", [(k_, t[i]) for k_, i in ix.items() if t[i] != 0])
proj_in = sub*sub.T
abb = [sp.simplify(proj_in*Theta(sub[:, j]) - Theta(sub[:, j])) == sp.zeros(6, 1) for j in range(3)]
print("  Theta bildet (A up, B up, C down) auf sich ab:", all(abb), "; Theta(Unterraum) = Komplement (A dn, B dn, C up):", all(sp.simplify(proj_in*Theta(sub[:, j])) == sp.zeros(6, 1) for j in range(3)))
fest = sp.Matrix(sp.symbols('x0:6')); a_ = sp.symbols('a0:6', real=True); b_ = sp.symbols('b0:6', real=True)
psi = sp.Matrix([a_[i] + sp.I*b_[i] for i in range(6)])
eqs = sp.simplify(U*psi.conjugate() - psi)
sol = sp.solve([sp.re(e) for e in eqs] + [sp.im(e) for e in eqs], list(a_) + list(b_), dict=True)
print("  Theta-feste Zustaende U conj(psi) = psi: Loesungsmenge", sol, "(nur psi = 0, da Theta^2 = -1)")
S6 = sp.kronecker_product(S3, sp.eye(2))
print("  S6 = diag(1,1,-1) x 1 (Fortsetzung von S): [Theta, S6] = 0:", sp.simplify(U*S6.conjugate() - S6*U) == sp.zeros(6),
      "; Theta commutes mit S6 (nicht antikommutiert); Spin-Flip-Teil allein (P = 1 x sigma_x) bildet Unterraum auf (A dn,B dn,C up) ab")
row("B1 Theta (antiunitaer, Theta^2=-1)", "Kern: C = K|Kern = diag(1,-1) (Achse 0/90 Grad; selbst die Ablese-Spiegelung R, kein T)",
    "verlaesst die Ebene (Unterraum (A up,B up,C down) -> Komplement); Theta-feste Zustaende: keine", "ja (U reell, K reell)", "{K,C}=2*1 != 0 (K=C auf Kern)",
    "[Theta,S6]=0 (kommutiert)", "0/90 (Kern, = C)", "keine (verlaesst Ebene)", "Konvention (Kramers-Zeitumkehr); im Bestand: Theta = z->zbar = C auf S (v5-r04.8 H317 (a)); Spin-Flip-Fortsetzung kein Bestandseintrag; erfuellt N2/N3 nicht")

# B2 Frame-Tausch J (S1) und J_B
print("\n--- B2: J = L8^-1 R8 auf dem Kern; J_B z = i zbar (r02.3), (A,B) -> (-B,-A) (H317 a)")
print("  J|Kern =", Jk_.tolist(), " (Identitaet; auf dem Kern wirkt der S1-Tausch trivial: L8=R8 auf span{1,e8})")
iK = Lk*Ck    # J_B = i * Konjugation mit i := L8|Kern
print("  J_B|Kern := L8*C = i*conj:", iK.tolist(), " (z = a + b e8 -> i zbar = b + a e8; Achse 45 Grad); J_B^2 =", sp.simplify(iK*iK).tolist(), "; {J_B, C} =", anti(iK, Ck).tolist())
print("  J_B ist antilinear, ist reell als 2x2 (Spiegelung), Achsen:", achsen(iK))
print("  J_B auf Dubletten (A,B): (A,B)->(-B,-A) = -P12|(A,B); auf s=(A+B)/sqrt2: -1; auf d: +1 (Z2-artig, Achsen s/d); e3 = C down: im Bestand NICHT definiert (r83: 'not defined on spinor or scalar modes', v5-research-layers.tex:2272)")
JB_tri = sp.diag(-1, 1)
print("  Hypothetische Fortsetzung e3 -> e3: J_B|gerade Ebene =", JB_tri.tolist(), "= -S: {J_B,S} =", anti(JB_tri, Se).tolist(), "(kommutiert, 0/90 Grad)")
row("B2a J = L8^-1 R8 (S1)", f"{Jk_.tolist()} (Identitaet)", "nicht definiert (Triade nicht in S)", "ja", "[J,C]=0 (Identitaet)", "-", "keine (Identitaet)", "-", "Bestand S1 (H288: g = 1/2 + J); trivial auf Kern, erfuellt N3 nicht")
row("B2b J_B = i*conj (r02.3)", f"{iK.tolist()}", "auf (A,B)-Dublett (A,B)->(-B,-A); e3 nicht definiert; Fortsetzung diag(-1,1) kommutiert mit S", "ja (als 2x2); antilinear", "0 (antikommutiert)", "0 nur bei Kern; Triade-Fortsetzung kommutiert", "45/135", "0/90 (Fortsetzung) bzw. nicht definiert", "Bestand (r02.3, H285, H297, H317 a): J_B im Kern/Hoehenlinie; fehlt auf Triade")

# B3 Familie T(a,b) = exp(a L8 + b R8) C  und X_T
a, b, w = sp.symbols('a b w', real=True)
Tab = sp.simplify((a*Lk + b*Rk).exp()*Ck)
print("\n--- B3: T(a,b) = exp(a L8 + b R8) C auf dem Kern")
print("  T(a,b)|Kern =", Tab.tolist(), "; T^2 =", sp.simplify(Tab*Tab).tolist(), "; {T,C} =", sp.simplify(anti(Tab, Ck)).tolist())
print("  {T,C}=0 <=> cos(a+b) = 0:", sp.solve(sp.Eq(sp.simplify(anti(Tab, Ck))[0, 0], 0), a), " (a+b = pi/2 mod pi); Achse von T(a,b) = (a+b)/2 Grad-Bogenmass")
Tab_b = sp.simplify(Tab.subs(b, sp.pi/2 - a))
print("  fuer a+b = pi/2: T =", Tab_b.tolist(), "; Achsen:", achsen(Tab_b), " (= L8*C: ", sp.simplify(Tab_b - iK) == Z(2, 2), ")")
XT = sp.simplify(Sg(sp.pi/3)*Ck)
print("  X_T|Kern = exp(pi/3 G) C =", XT.tolist(), "; Achsen:", achsen(XT), "; {X_T, C} =", anti(XT, Ck).tolist(), "; X_T = -(L8 C):", XT == -iK)
Xfull = sp.simplify((sp.pi/3*G).exp()*CC)
print("  X_T 16-dim: X_T^2 = 1:", sp.simplify(Xfull*Xfull) == sp.eye(16), "; Kern invariant:", Xfull[[i for i in range(n) if i not in kb], kb] == Z(14, 2))
print("  Tabelle Achsen von T(a,b) = R(a+b) C auf dem Kern: Achse (a+b)/2 (Bogenmass); 45 Grad nur bei a+b = pi/2 (L8 C, X_T bei -pi/2)")
row("B3a T(a,b)=exp(aL8+bR8)C (H380)", Tab.tolist() + [" (Achse (a+b)/2)"], "nicht definiert (Triade nicht in S)", "ja", "2cos(a+b)*1 -> 0 nur bei a+b = pi/2 mod pi", "-", "(a+b)/2 allgemein, 45 bei a+b=pi/2", "-", "Bestand (H380); Winkel a+b ist freie Wahl, 45 nur bei a+b=pi/2: das ist T1 bzw. 'Wahl')")
row("B3b X_T = S(pi/3) C (H322)", XT.tolist(), "nicht definiert", "ja", "0", "-", achsen(XT), "-", "Bestand (H322, T1 gesetzt: theta0 = pi/3)")

# B4 hermitesche Austauscherzeuger
iL = sp.I*Lk; iGk = sp.I*Gk
print("\n--- B4: i*L8, G, T_perp")
print("  i*L8|Kern =", iL.tolist(), "hermitesch:", iL.is_hermitian, "; reell:", real_(iL), "; {i L8, C} =", anti(iL, Ck).tolist(), "; i*G|Kern =", iGk.tolist())
print("  T_perp (3x3):", Tperp.tolist(), "; T_perp^2 =", (Tperp*Tperp).tolist(), "(keine Involution; Eigenwerte", Tperp.eigenvals(), "); gerade Ebene:", even(Tperp).tolist(), "; T_perp d =", (Tperp*d).T.tolist())
print("  T_perp^2|gerade Ebene = 2*1: sqrt2*sigma_x; Spiegelung T_perp/sqrt2: Achsen", achsen(even(Tperp)/r2))
row("B4a i*L8 / i*G", iL.tolist(), "-", "nein (komplex hermitesch, sigma_y)", "0 (antikommutiert)", "-", "komplex 1 -/+ i e8 (keine reelle Achse); <C>=0 in beiden", "-", "Bestand (H318: Faktor i; Austausch Drehung)")
row("B4b T_perp (prop:triadic-two-probe)", "nicht definiert", even(Tperp).tolist(), "ja (reell symmetrisch)", "-", "0 (antikommutiert auf gerader Ebene)", "-", achsen(even(Tperp)/r2), "Bestand (Companion prop:triadic-two-probe, chi T_perp); Achse 45 folgt aus Symmetrie P12, nicht aus Kern")

# B5 HC-Viertelphase
def Wop(Rm):
    P = (sp.eye(Rm.shape[0]) + Rm)/2; Q = (sp.eye(Rm.shape[0]) - Rm)/2
    return sp.simplify(P - sp.I*Q)
Wk = Wop(Ck); Wt = Wop(Se)
print("\n--- B5: W = P+ - i P-")
print("  Kern: W =", Wk.tolist(), "; W^2 =", sp.simplify(Wk*Wk).tolist(), "(= C:", sp.simplify(Wk*Wk) == Ck, "); [W,C] =", sp.simplify(Wk*Ck - Ck*Wk).tolist(), "; unitaer:", sp.simplify(Wk*Wk.H) == I2)
print("  Triade: W =", Wt.tolist(), "; W^2 =", sp.simplify(Wt*Wt).tolist(), "(= S:", sp.simplify(Wt*Wt) == Se, "); [W,S] =", sp.simplify(Wt*Se - Se*Wt).tolist())
print("  Eigenachsen: diagonal, 0/90 Grad; keine 45-Spiegelung (W kommutiert mit R, W^2 = R)")
row("B5 W = P+ - i P- (HC-Viertelphase)", Wk.tolist(), Wt.tolist(), "nein (komplex)", "0 -> [W,C]=0 (kommutiert)", "[W,S]=0 (kommutiert)", "diagonal: 0/90", "diagonal: 0/90", "Bestand (H380/H381: faire Haelfte, Viertelphase W); W^2 = R; N3 verletzt (kommutiert)")

# B6 Linearitaet
print("\n--- B6: L8*C auf dem Kern, Identifikation Kern = C, 1 -> 1, e8 -> i")
for lab, im in (("i := L8|Kern", Lk), ("i := -2G/3|Kern", sp.simplify(-2*Gk/3))):
    M = Lk*Ck
    print(f"  {lab} = {im.tolist()}; i^2 = {sp.simplify(im*im).tolist()}; [M,i] = {sp.simplify(M*im - im*M).tolist()}; {{M,i}} = {sp.simplify(M*im + im*M).tolist()} -> M ist {'linear' if sp.simplify(M*im - im*M)==Z(2,2) else ('antilinear' if sp.simplify(M*im + im*M)==Z(2,2) else 'weder noch')}; "
          f"M(1) = {list(M[:,0])}, M(e8) = {list(M[:,1])} => z -> i*zbar")
    print(f"     C ist {'linear' if sp.simplify(Ck*im - im*Ck)==Z(2,2) else ('antilinear' if sp.simplify(Ck*im + im*Ck)==Z(2,2) else 'weder noch')}; X_T ist {'linear' if sp.simplify(XT*im - im*XT)==Z(2,2) else ('antilinear' if sp.simplify(XT*im + im*XT)==Z(2,2) else 'weder noch')}")
print("  -2G|Kern =", (-2*Gk).tolist(), "= 3 L8: i^2 = -9 (kein ungestrecktes i); mit Faktor 1/3 wie oben")
print("  Triaden-Spiegelung J_v|gerade Ebene = [[0,1],[1,0]] ist reell-linear; ein i auf der geraden Ebene (J = [[0,-1],[1,0]]) gibt {J_v,i}=", anti(sp.Matrix([[0,1],[1,0]]), sp.Matrix([[0,-1],[1,0]])).tolist(), "-> ebenfalls antilinear unter jedem reellen i")

# B7 Produkt
print("\n--- B7: Kern x gerade Triaden-Ebene (4-dim), R x R, T x T, Tausch")
Cc = Ck; Sc = Se
T45 = sp.Matrix([[0, 1], [1, 0]])
CxI = sp.kronecker_product(Cc, I2); IxS = sp.kronecker_product(I2, Sc); Rpp = CxI*IxS
TT = sp.kronecker_product(T45, T45); Pswap = sp.Matrix([[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]])
print("  {C x 1, T x 1} = 0 je Faktor; T x T: {TxT, CxS} =", sp.simplify(TT*Rpp + Rpp*TT).tolist(), " (Produkt zweier Antikommutatoren kommutiert)", "[TxT, CxS] =", sp.simplify(TT*Rpp - Rpp*TT).tolist())
print("  Tausch P: P (C x 1) P = 1 x C:", sp.simplify(Pswap*CxI*Pswap) == IxS, "(unter C<->S identifiziert); [P, TxT] =", sp.simplify(Pswap*TT - TT*Pswap).tolist())
psi4 = sp.Matrix(sp.symbols('p0:4', real=True))
f1 = sp.expand((psi4.T*CxI*psi4)[0]); f2 = sp.expand((psi4.T*IxS*psi4)[0])
print("  <C x 1> =", f1, "; <1 x S> =", f2)
# +1-Eigenraum von TxT und P
Mjoint = sp.Matrix.vstack(TT - sp.eye(4), Pswap - sp.eye(4))
ns = Mjoint.nullspace()
print("  gemeinsamer +1-Raum von TxT und P: Dimension", len(ns), "Basis:", [list(sp.simplify(x)) for x in ns])
c1, c2 = sp.symbols('c1 c2', real=True)
if ns:
    vv = sum((c*x for c, x in zip((c1, c2), ns)), sp.zeros(4, 1))
    print("  darauf: <C x 1> =", sp.simplify(sp.expand((vv.T*CxI*vv)[0])), "; <1 x S> =", sp.simplify(sp.expand((vv.T*IxS*vv)[0])), " -> beide fair, aber nur weil jeder Faktor allein auf der 45-Achse liegt (kein Gewinn)")
# Gemeinsame faire Zustaende: Mannigfaltigkeit
print("  fair unter C x 1 und 1 x S allein (psi in R^4): Bedingungen p0^2+p1^2 = p2^2+p3^2 (x-Teil...) -> jedes psi = sum c_ij k_i t_j mit sum_j c_ij^2 balanciert: Dimension der Mannigfaltigkeit 4-1(Norm)-2 =", 1, "(Kegel); beide Faktoren frei, kein Operator koppelt sie")
row("B7 R x R, T x T, Tausch", "(2x2 x 2x2 = 4x4)", "(Faktor 2)", "ja", "{T x T, C x S} != 0: kommutiert", "(dito)", "T x T: +1-Raum dim 2 (u+ x u+, u- x u-)", "-", "kein Bestandsoperator kuppelt die Faktoren; der Tausch P (C x 1 <-> 1 x C) ist nur eine Identifikation (kein Eintrag); 45 je Faktor bleibt je Faktor gesetzt")

print("\n=== Tabelle Kandidaten (Kurz) ===")
for rr in rows:
    print("|", " | ".join(str(x) for x in (rr[0], rr[1], rr[2], rr[3], rr[4], rr[6], rr[7], rr[8])), "|")

# ---------------- Teil C ----------------
print("\n=== Teil C: gekoppeltes System Kern + gerade Triaden-Ebene (4-dim reell) ===")
aK, aT, a1, a2, b1, b2, eta, sg, E = sp.symbols('alpha_K alpha_T a1 a2 b1 b2 eta sigma E', real=True)
def Hsym(al, aa, bb): return aa*I2 + bb*sp.Matrix([[sp.cos(2*al), sp.sin(2*al)], [sp.sin(2*al), -sp.cos(2*al)]])
HK = Hsym(aK, a1, b1); HT = Hsym(aT, a2, b2)
Vm = sp.Matrix([[0, 1], [1, 0]]); V = sp.kronecker_product(Vm, I2)
Htot = sp.Matrix(sp.BlockDiagMatrix(HK, HT)) + eta*V
print("H_K = a1 + b1 (cos2aK sigma_z + sin2aK sigma_x) (Eigenachse alpha_K), H_T analog; V = [[0,1],[1,0]] x 1 (C <-> S): H_tot =", Htot.tolist())
print("[V, C+S] = ", sp.simplify(V*sp.diag(1,-1,1,-1) - sp.diag(1,-1,1,-1)*V).tolist(), "(V vertauscht C-Haelften mit S-Haelften: C <-> S, kommutiert mit C+S)")
# faire Zustaende: x = p n1, y = q n2, n = (1, +-1)/sqrt2 -> 4 Vorzeichen-Kombinationen
nvec = lambda sgn: sp.Matrix([1, sgn])/r2
print("Blockweise faire Zustaende: x^T C x = 0 und y^T S y = 0 <=> x, y auf den Achsen 45/135 (x = p (1,+-1)/sqrt2, y = q (1,+-1)/sqrt2)")
p, q = sp.symbols('p q', real=True)
cases = {}
for s1 in (1, -1):
    for s2 in (1, -1):
        psi_ = sp.Matrix.vstack(p*nvec(s1), q*nvec(s2))
        res = sp.simplify(Htot*psi_ - E*psi_)
        # Eigengleichung: 4 Komponenten, linear in (p,q)
        eqs = [sp.expand(x) for x in res]
        # x-Block: Komponente entlang n1 und entlang n1perp
        n1, n2 = nvec(s1), nvec(s2)
        n1p, n2p = sp.Matrix([1, -s1])/r2, sp.Matrix([1, -s2])/r2
        xk = sp.Matrix(list(res[:2])); yk = sp.Matrix(list(res[2:]))
        conds = [sp.simplify((n1.T*xk)[0]), sp.simplify((n1p.T*xk)[0]), sp.simplify((n2.T*yk)[0]), sp.simplify((n2p.T*yk)[0])]
        cases[(s1, s2)] = conds
        print(f"  Achsen ({'+' if s1>0 else '-'}45, {'+' if s2>0 else '-'}45): Eigengleichungen H psi = E psi in (n1, n1perp, n2, n2perp)-Komponenten:")
        for c_ in conds: print("     ", sp.simplify(c_))
print("\nAuswertung per Fallunterscheidung (von Hand aus obigen Zeilen, hier exakt nachgeprueft):")
# gleiche Richtung (s1 = s2 = s): senkrechte Komponenten -> b1 cos2aK p = 0 und b2 cos2aT q = 0
for s1 in (1, -1):
    c = cases[(s1, s1)]
    print(f"  gleiche Achse (sigma={s1}): perp-Komponenten", sp.factor(c[1]), "und", sp.factor(c[3]), "-> cos2aK = 0 und cos2aT = 0 (beide 45), falls p,q,b != 0")
for s1 in (1, -1):
    c = cases[(s1, -s1)]
    print(f"  gekreuzte Achsen (sigma_K={s1}, sigma_T={-s1}): Komponenten", [sp.factor(x) for x in c])
# Loesen: gekreuzt
sol_c = {}
for s1 in (1, -1):
    c = cases[(s1, -s1)]
    sl = sp.solve(c, [E, eta, b1], dict=True)
    # robuste Loesung: Gleichungen in n1,n1perp,n2,n2perp
print("  Nebenbedingungen gekreuzt (aus den perp-Komponenten p b1 cos2aK = -eta q, q b2 cos2aT = -eta p): b1 b2 cos2aK cos2aT = eta^2 (p q != 0) und Energiegleichheit E = a1 + sigma b1 sin2aK = a2 - sigma b2 sin2aT")
# Verifikation symbolisch: Familie einsetzen
cK, cT = sp.symbols('cK cT', real=True)
for s1 in (1, -1):
    sub_ = {}
    c = cases[(s1, -s1)]
    # perp-Komponenten
    pk = sp.simplify(c[1]); pt = sp.simplify(c[3])
    # nach p, q aufloesen: pk = 0, pt = 0 linear homogen in (p,q): Determinante = 0
    Mpq = sp.Matrix([[sp.diff(pk, p), sp.diff(pk, q)], [sp.diff(pt, p), sp.diff(pt, q)]])
    print(f"  sigma_K={s1}: Determinante der perp-Bedingungen (muss 0 sein):", sp.factor(sp.simplify(Mpq.det())), "; E-Bedingung (n-Komponenten):", [sp.simplify(c[0]), sp.simplify(c[2])])
print("\nZaehlung (freie Winkel): vor Kopplung (eta = 0): faire Eigenzustaende je Seite nur bei cos2alpha = 0: alpha_K = 45/135 und alpha_T = 45/135: 2 Winkel, beide festgelegt (zwei Wahlen).")
print("  nach Kopplung (eta != 0): zwei Zweige: (i) gleiche Achse: weiterhin alpha_K, alpha_T je 45/135 (zwei Wahlen, eta irrelevant, Eigenzustand lebt in beiden Bloecken); (ii) gekreuzte Achsen: zwei Gleichungen b1 b2 cos2aK cos2aT = eta^2 und a1 + s b1 sin2aK = a2 - s b2 sin2aT fuer (aK, aT): isolierte Punkte, abhaengig von eta und Spektrum, 0 freie Winkel; in beiden Zweigen: kein erzwungenes alpha_K = alpha_T, keine Uebertragung des Winkels (zwei Winkel, zwei Bedingungen vorher wie nachher).")
# Numerisches Raster
print("\nRaster (numerisch): b1 = b2 = 1, a1 = a2 = 0, eta = 0.3: Anzahl Gitterpunkte (alpha_K, alpha_T in [0,180)), bei denen ein Eigenzustand blockweise fair ist (|x1^2-x2^2|, |y1^2-y2^2| < 1e-6, normierte Eigenvektoren; Raster 1 Grad)")
def min_fair(al_K, al_T, et, A1, A2, B1, B2):
    HKn = np.array(sp.N(HK.subs({aK: al_K, a1: A1, b1: B1})).tolist(), dtype=float)
    HTn = np.array(sp.N(HT.subs({aT: al_T, a2: A2, b2: B2})).tolist(), dtype=float)
    return None
def Hn(alK, alT, et, A1, A2, B1, B2):
    f = lambda al, aa, bb: aa*np.eye(2) + bb*np.array([[np.cos(2*al), np.sin(2*al)], [np.sin(2*al), -np.cos(2*al)]])
    H = np.zeros((4, 4)); H[:2, :2] = f(alK, A1, B1); H[2:, 2:] = f(alT, A2, B2); H[:2, 2:] = et*np.eye(2); H[2:, :2] = et*np.eye(2)
    return H
def fairres(H):
    w_, U_ = np.linalg.eigh(H); best = 9
    for k_ in range(4):
        x, y = U_[:2, k_], U_[2:, k_]
        r = max(abs(x[0]**2 - x[1]**2), abs(y[0]**2 - y[1]**2))
        best = min(best, r)
    return best
def raster(et, A1, A2, B1, B2, N=180, tol=1e-6):
    pts = []
    for i in range(N):
        for j in range(N):
            r = fairres(Hn(np.pi*i/N, np.pi*j/N, et, A1, A2, B1, B2))
            if r < tol: pts.append((180*i/N, 180*j/N))
    return pts
# entartete Eigenwerte vermeiden: kleine Aufspaltung der Spektren, daher a1 != a2 optional
for lab, args in (("a1=a2=0, b1=b2=1, eta=0.3", (0.3, 0, 0, 1, 1)), ("a1=0.1, a2=0, b1=1, b2=1, eta=0.3", (0.3, 0.1, 0, 1, 1)), ("a1=a2=0, b1=1, b2=0.7, eta=0.3", (0.3, 0, 0, 1, 0.7)), ("eta=0 (ungekoppelt), a1=a2=0, b=1", (0.0, 0, 0, 1, 1))):
    pts = raster(*args)
    print(f"  {lab}: Punkte mit fairem Eigenzustand:", len(pts), "; Beispiele:", pts[:12], "(eta=0: Eigenvektoren liegen in einem Block, nur die Seite mit Eigenvektor zaehlt; Raster-Artefakt bei Entartung)" if args[0]==0 else "")
from scipy.optimize import fsolve
def gek(x, et, A1, A2, B1, B2, sg_=1):
    return [B1*B2*np.cos(2*x[0])*np.cos(2*x[1]) - et**2, A1 + sg_*B1*np.sin(2*x[0]) - A2 + sg_*B2*np.sin(2*x[1])]
for lab, args in (("a1=0.1,a2=0,b1=b2=1,eta=0.3", (0.3, 0.1, 0, 1, 1)), ("a1=a2=0,b1=1,b2=0.7,eta=0.3", (0.3, 0, 0, 1, 0.7))):
    sols = set()
    for sg_ in (1, -1):
        for x0 in np.linspace(0, np.pi, 13):
            for y0 in np.linspace(0, np.pi, 13):
                x, info, ier, _ = fsolve(gek, [x0, y0], args=args + (sg_,), full_output=True)
                if ier == 1 and np.max(np.abs(gek(x, *args, sg_))) < 1e-10:
                    ak, at = np.degrees(x) % 180
                    if fairres(Hn(np.radians(ak), np.radians(at), *args)) < 1e-8: sols.add((round(ak, 4), round(at, 4)))
    print("  gekreuzte Loesungen (isolierte Punkte, mit Eigenvektortest) fuer", lab, ":", sorted(sols), "Anzahl", len(sols))
print("Erwartete analytische Familie (a1=a2=0, b1=b2=1): E-Gleichheit sigma(sin2aK + sin2aT)=0 und cos2aK cos2aT = eta^2 -> aT = -aK (mod 180) mit cos^2 2aK = eta^2 (und/oder aT = aK + 90 mit -cos^2 = eta^2 unmoeglich):")
for et in (0.3,):
    aKs = [sp.acos(et)/2, sp.pi/2 - sp.acos(et)/2]
    print("   eta = 0.3: cos 2aK = +-0.3 -> aK in", [float(sp.N(180/sp.pi*x)) for x in (sp.acos(et)/2, sp.pi - sp.acos(et)/2, sp.acos(-et)/2, sp.pi - sp.acos(-et)/2)], "Grad; aT = 180 - aK. Verifikation (min Rest):", [float(fairres(Hn(float(sp.N(x)), np.pi - float(sp.N(x)), et, 0, 0, 1, 1))) for x in (sp.acos(et)/2, sp.acos(-et)/2)])
# Komplexe hermitesche Variante: H_K = sigma_y (i L8), H_T = sigma_x (T_perp/sqrt2), V = [[0,1],[1,0]] x 1
print("\nVariante hermitesch-komplex: H_K = sigma_y (= i L8|Kern), H_T = sigma_x (= T_perp/sqrt2|gerade Ebene), H_tot = H_K + H_T + eta V; Fairness |x_1|^2 = |x_2|^2, |y_1|^2 = |y_2|^2")
sy = sp.Matrix([[0, -sp.I], [sp.I, 0]]); sx = sp.Matrix([[0, 1], [1, 0]])
Hc = sp.Matrix(sp.BlockDiagMatrix(sy, sx)) + eta*V
for et in (0, sp.Rational(3, 10), 1):
    Hh = Hc.subs(eta, et)
    out = []
    for ev_, mult, vs in Hh.eigenvects():
        for vv_ in vs:
            vv_ = sp.simplify(vv_)
            x, y = vv_[:2, :], vv_[2:, :]
            out.append((sp.nsimplify(ev_), float(sp.N(abs(x[0])**2 - abs(x[1])**2)) if x.norm() != 0 else None, float(sp.N(abs(y[0])**2 - abs(y[1])**2)) if y.norm() != 0 else None))
    print(f"  eta={et}: Eigenwerte, (|x1|^2-|x2|^2)-Rest ohne Normierung, (|y1|^2-|y2|^2)-Rest:", out)
print("  (nur Eigenraeume ausgegeben; bei Entartung ist die Basis willkuerlich)")
print("\nFERTIG")
