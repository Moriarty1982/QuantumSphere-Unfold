"""k869 / H596: Gibt der Frame-Tausch J_B der T-Mode ein negatives Energie-Vorzeichen?
Teile a-d nach Vorab_H596 (Commit cc603a03). sympy exakt. Ausgabe nach k869_out.txt (per Umleitung).
"""
import sympy as sp

PASS = FAIL = 0
def chk(name, cond):
    global PASS, FAIL
    ok = bool(cond)
    PASS += ok; FAIL += (not ok)
    print(("PASS " if ok else "FAIL ") + name)

def zero(e):
    return sp.simplify(sp.expand(e)) == 0

# ---------------- Teil a: Dualitaetsdrehung, exakt ----------------
print("== Teil a: Wirkung unter D(theta), J_B = D(pi/2)")
E = sp.Matrix(sp.symbols('E1:4', real=True)); B = sp.Matrix(sp.symbols('B1:4', real=True))
th = sp.symbols('theta', real=True)
def D(t, E, B):
    return sp.cos(t)*E + sp.sin(t)*B, -sp.sin(t)*E + sp.cos(t)*B
s  = E.dot(E) - B.dot(B); p = E.dot(B); u = (E.dot(E) + B.dot(B))/2
Et, Bt = D(th, E, B)
st = Et.dot(Et) - Bt.dot(Bt); pt = Et.dot(Bt); ut = (Et.dot(Et) + Bt.dot(Bt))/2
chk("a1 u invariant fuer alle theta", zero(ut - u))
chk("a2 s + 2i p dreht mit e^{-2i theta}", zero(sp.expand_complex(st + 2*sp.I*pt - sp.exp(-2*sp.I*th)*(s + 2*sp.I*p))))
Ej, Bj = D(sp.pi/2, E, B)
chk("a3 J_B: s -> -s", zero(Ej.dot(Ej) - Bj.dot(Bj) + s))
chk("a4 J_B: E.B -> -E.B", zero(Ej.dot(Bj) + p))
chk("a5 J_B: u fest", zero((Ej.dot(Ej) + Bj.dot(Bj))/2 - u))
chk("a6 J_B: Poynting E x B fest", zero((Ej.cross(Bj) - E.cross(B)).norm()**2))
sig = [sp.Matrix([[0,1],[1,0]]), sp.Matrix([[0,-sp.I],[sp.I,0]]), sp.Matrix([[1,0],[0,-1]])]
def f(E, B):
    return sum(((E[i] + sp.I*B[i])/2*sig[i] for i in range(3)), sp.zeros(2))
F = f(E, B); Fj = f(Ej, Bj)
chk("a7 Spinorform: f -> -i f", zero((Fj + sp.I*F).norm()**2) if False else all(zero(x) for x in (Fj + sp.I*F)))
chk("a8 f^2 = (s+2ip)/4 * 1", all(zero(x) for x in (F*F - (s + 2*sp.I*p)/4*sp.eye(2))))
chk("a9 f^2 -> -f^2", all(zero(x) for x in (Fj*Fj + F*F)))
print("   Lagrange-Dichte L = s/2 wechselt das Vorzeichen (L_T = -L_M, r81), Energiedichte u nicht.")

# ---------------- Teil b: Energie eines Zustands ----------------
print("== Teil b: Kastenmode und kanonische Energie")
z, t, k, E0, Lb = sp.symbols('z t k E0 L', positive=True)
w = k
Ex = E0*sp.sin(k*z)*sp.cos(w*t); By = -E0*sp.cos(k*z)*sp.sin(w*t)  # Lauf 1 hatte +, Testfeld falsch (b1/b2 FAIL), korrigiert
Ev = sp.Matrix([Ex, 0, 0]); Bv = sp.Matrix([0, By, 0])
def curl(V):
    x, y = sp.symbols('x y')
    return sp.Matrix([sp.diff(V[2], y) - sp.diff(V[1], z), sp.diff(V[0], z) - sp.diff(V[2], x), sp.diff(V[1], x) - sp.diff(V[0], y)])
def maxwell(Ev, Bv):
    r1 = curl(Ev) + sp.diff(Bv, t); r2 = curl(Bv) - sp.diff(Ev, t)
    return all(zero(x) for x in list(r1) + list(r2))
chk("b1 Original loest Maxwell (Vakuum, c=1)", maxwell(Ev, Bv))
Ed, Bd = D(sp.pi/2, Ev, Bv)
chk("b2 J_B-Bild loest Maxwell", maxwell(Ed, Bd))
nL = sp.pi/k  # Kastenlaenge pi/k, Mode n=1
H0 = sp.integrate(((Ev.dot(Ev) + Bv.dot(Bv))/2), (z, 0, nL))
Hd = sp.integrate(((Ed.dot(Ed) + Bd.dot(Bd))/2), (z, 0, nL))
print("   Energie Original:", sp.simplify(H0), " Bild:", sp.simplify(Hd))
chk("b3 Energie des Bildes = Energie des Originals (> 0, zeitlos)", zero(H0 - Hd) and sp.simplify(H0 - E0**2*sp.pi/(4*k)) == 0)
LM0 = sp.integrate(((Ev.dot(Ev) - Bv.dot(Bv))/2), (z, 0, nL)); LMd = sp.integrate(((Ed.dot(Ed) - Bd.dot(Bd))/2), (z, 0, nL))
chk("b4 Wirkung des Bildes = - Wirkung des Originals (punktweise in t)", zero(LM0 + LMd))
q, qd, om = sp.symbols('q qdot omega', real=True)
LMo = (qd**2 - om**2*q**2)/2
for name, L in (("L_M", LMo), ("L_T = -L_M", -LMo)):
    pc = sp.diff(L, qd); Hc = sp.expand(pc*qd - L)
    print(f"   {name}: p = {pc}, H = {Hc}")
chk("b5 Freiheitsgrad mit L_T = -L_M hat H_T = -H_M", zero(sp.diff(-LMo, qd)*qd + LMo - (-(qd**2 + om**2*q**2)/2)))
print("   b-Kriterium (Bestandsaussage 'T als eigener Freiheitsgrad') -> Belegtabelle k869_belege_teil_b.md")

# ---------------- Teil c: Proca, Lesart B ----------------
print("== Teil c: massives Vektorfeld")
m = sp.symbols('m', positive=True)
x_, y_, r = sp.symbols('x y r', real=True)
R = sp.sqrt(x_**2 + y_**2 + z**2)
phi = sp.exp(-m*R)/R  # statische Proca-Loesung (Yukawa): (-Lap + m^2) phi = 0 ausserhalb 0
lap = sum(sp.diff(phi, v, 2) for v in (x_, y_, z))
chk("c0 Yukawa phi loest (-Lap+m^2)phi = 0 (r>0)", zero(sp.simplify(-lap + m**2*phi)))
Es = sp.Matrix([-sp.diff(phi, v) for v in (x_, y_, z)])
divE = sum(sp.diff(Es[i], v) for i, v in enumerate((x_, y_, z)))
chk("c1 Proca: div E = -m^2 phi != 0 (Gauss mit Masse)", zero(sp.simplify(divE + m**2*phi)))
# Bild: B' = -E, E' = B = 0 ; div B' = m^2 phi != 0 -> verletzt div B = 0
chk("c2 D(pi/2) keine Symmetrie: div B' = m^2 phi != 0", not zero(sp.simplify(-divE)))
a, ad = sp.symbols('a adot', real=True)
LP = (ad**2 - k**2*a**2)/2 - m**2*a**2/2       # Transversalmode, Proca
LB = -(ad**2 - k**2*a**2)/2 - m**2*a**2/2      # Lesart B: Kinetik (Feldstaerke) gedreht, Masse bleibt
nu = sp.symbols('nu', positive=True)
def disp(L):
    # Euler-Lagrange mit a = e^{-i nu t}: d/dt dL/dad - dL/da = 0
    c2 = sp.diff(L, ad, 2); c0 = sp.diff(L, a, 2)
    return sp.solve(sp.Eq(-c2*nu**2 - c0, 0), nu**2)
print("   Proca nu^2 =", disp(LP), "  Lesart B nu^2 =", disp(LB))
chk("c3 Lesart B: nu^2 = k^2 - m^2 (tachyonisch, K1)", sp.simplify(disp(LB)[0] - (k**2 - m**2)) == 0)
HB = sp.expand(sp.diff(LB, ad)*ad - LB)
print("   H_B =", HB)
# laufende Mode a = A cos(nu t): mittlere Energie
A = sp.symbols('A', positive=True); nuB = sp.sqrt(k**2 - m**2)
HBt = HB.subs({a: A*sp.cos(nuB*t), ad: -A*nuB*sp.sin(nuB*t)})
chk("c4 Energie der laufenden Mode (k>m) = -A^2 (k^2-m^2)/2 < 0, konstant", zero(sp.simplify(HBt + A**2*(k**2 - m**2)/2)))

# ---------------- Teil d: Variante 2 gegen Variante 1 ----------------
print("== Teil d: Krein-Signaturen")
aw, bw, g, wM, wT = sp.symbols('a b g omega_M omega_T', positive=True)
w2 = sp.symbols('omega', positive=True)
# Variante 2: (a-b) ad^2/2 - (a+b) w^2 a^2/2, ein Oszillator
L2 = (aw - bw)*ad**2/2 - (aw + bw)*w2**2*a**2/2
print("   Variante 2: ein Freiheitsgrad je Impuls, nu^2 =", disp(L2))
# Krein-Signatur = Vorzeichen der Energie der Mode e^{-i nu t} mit nu>0: sign(a-b)
chk("d1 Variante 2: genau eine positive Frequenz je Impuls -> kein Paar entgegengesetzter Signatur", len(disp(L2)) == 1)
# Variante 1: q_M (+), q_T (-), Kopplung g q_M q_T
qM, qT, qMd, qTd = sp.symbols('q_M q_T qMd qTd', real=True)
def charpoly(L, qs, qds):
    M = sp.Matrix([[sp.diff(L, i, j) for j in qds] for i in qds])   # kinetische Matrix
    K = sp.Matrix([[sp.diff(L, i, j) for j in qs] for i in qs])     # -Potentialmatrix
    return sp.factor((-nu**2*M - K).det())
L1 = (qMd**2 - wM**2*qM**2)/2 - (qTd**2 - wT**2*qT**2)/2 - g*qM*qT
P1 = charpoly(L1, (qM, qT), (qMd, qTd))
X = sp.symbols('X')
roots1 = sp.solve(P1.subs(nu**2, X), X)
disc1 = sp.discriminant(sp.expand(P1.subs(nu**2, X)), X)
print("   Variante 1 (Signaturen +,-): Diskriminante in nu^2:", sp.factor(disc1))
chk("d2 Variante 1: Jordan-Punkt (Krein-Kollision) bei g = |wM^2 - wT^2|/2", zero(disc1.subs(g, (wM**2 - wT**2)/2)))
L1s = (qMd**2 - wM**2*qM**2)/2 + (qTd**2 - wT**2*qT**2)/2 - g*qM*qT
disc1s = sp.discriminant(sp.expand(charpoly(L1s, (qM, qT), (qMd, qTd)).subs(nu**2, X)), X)
print("   Kontrolle gleiche Signaturen: Diskriminante:", sp.factor(disc1s))
chk("d3 Kontrolle (+,+): Diskriminante >= 0, keine Kollision bei g>0", sp.factor(disc1s - ((wM**2 - wT**2)**2 + 4*g**2)) == 0)
print("   d: Variante 2 hat je Impuls nur einen Oszillator -> kein M-T-Paar, kein Deckel (Kriterium d nicht erfuellt)")

print(f"\nSUMME: {PASS} PASS, {FAIL} FAIL")
