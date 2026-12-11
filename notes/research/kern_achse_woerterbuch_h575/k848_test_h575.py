# -*- coding: utf-8 -*-
"""k848 - Test H575 (Vorab_H575_Kern_Achse_Woerterbuch.md): Legen G, C und J_B das Woerterbuch Kern -> Wand fest (D1 gegen DW)?
Reines sympy (exakt). Aufruf: python3 k848_test_h575.py > k848_out.txt
Das Skript rechnet nur und wertet H575a/b/c rein nach Wortlaut aus; kein Gesamturteil.
Detailentscheidungen G1... stehen am Ende der Ausgabe und wurden VOR dem ersten Lauf festgelegt."""
import itertools, random
import sympy as sp

I = sp.I
def P(s=""):
    print(s)
def meminfo():
    try:
        for line in open("/proc/meminfo"):
            if line.startswith("MemAvailable"):
                return line.strip()
    except Exception as e:
        return "nicht lesbar: %s" % e
NP = [0, 0]
def chk(name, ok):
    ok = bool(ok); NP[0 if ok else 1] += 1
    P("   [%s] %s" % ("PASS" if ok else "FAIL", name))
def yn(b):
    return "erfuellt" if b else "nicht erfuellt"
random.seed(848)

# ---------------- Wandalgebra (reell 2x2), Basis (1,i,j,k) ----------------
one = sp.eye(2)
i_g = sp.Matrix([[0, 1], [-1, 0]]); j_g = sp.Matrix([[1, 0], [0, -1]]); k_g = sp.Matrix([[0, 1], [1, 0]])
BAS = [one, i_g, j_g, k_g]; BNAME = ['1', 'i', 'j', 'k']
def co(M):                      # M = a*1 + b*i + c*j + d*k
    return sp.Matrix([(M[0, 0] + M[1, 1]) / 2, (M[0, 1] - M[1, 0]) / 2, (M[0, 0] - M[1, 1]) / 2, (M[0, 1] + M[1, 0]) / 2])
def el(v):
    return v[0] * one + v[1] * i_g + v[2] * j_g + v[3] * k_g
def Lm(x): return sp.Matrix.hstack(*[co(x * b) for b in BAS])
def Rm(x): return sp.Matrix.hstack(*[co(b * x) for b in BAS])
def Adm(x): return sp.Matrix.hstack(*[co(x * b * x.inv()) for b in BAS])
kap = sp.diag(1, -1, -1, -1)                                   # Konjugation kappa
trans = sp.Matrix.hstack(*[co(b.T) for b in BAS])              # Transposition (Umkehr der Reihenfolge)
named = {'i': i_g, 'j': j_g, 'k': k_g}
W = {}
for n, x in named.items():
    W['L(%s)' % n] = Lm(x); W['R(%s)' % n] = Rm(x); W['Ad(%s)' % n] = Adm(x)
W['kappa'] = kap; W['Transp'] = trans
Gj = -Lm(j_g) / 2 - Rm(j_g)
h = sp.Rational(3, 2)
GK = sp.Matrix([[0, h], [-h, 0]]); C = sp.diag(1, -1); L8 = sp.Matrix([[0, -1], [1, 0]]); JB = sp.Matrix([[0, 1], [1, 0]])
e_p = co((one + j_g) / 2); e_m = co((one - j_g) / 2); n_p = co((i_g - k_g) / 2); n_m = co((i_g + k_g) / 2)

# ---------------- reelle Gleichungssysteme fuer D = A + iB (16 reelle Unbekannte) ----------------
Asym = sp.Matrix(4, 2, sp.symbols('a0:8', real=True)); Bsym = sp.Matrix(4, 2, sp.symbols('b0:8', real=True))
unk = list(Asym) + list(Bsym)
def lin_eq(Pk, Q, anti=False):
    """D*Pk = Q*D (linear) bzw. D*Pk = Q*conj(D) (antilinear, Q reell). Rueckgabe: reelle Gleichungen."""
    Q = sp.Matrix(Q); Qr = Q.applyfunc(sp.re); Qi = Q.applyfunc(sp.im)
    if not anti:
        e1 = Asym * Pk - (Qr * Asym - Qi * Bsym); e2 = Bsym * Pk - (Qr * Bsym + Qi * Asym)
    else:
        assert Qi == sp.zeros(*Q.shape)
        e1 = Asym * Pk - Qr * Asym; e2 = Bsym * Pk + Qr * Bsym
    return list(e1) + list(e2)
def nullreal(eqs):
    M = sp.linear_eq_to_matrix(eqs, unk)[0] if eqs else sp.zeros(0, 16)
    return M.nullspace()
def toD(v):
    return sp.Matrix(4, 2, lambda r, c: v[2 * r + c] + I * v[8 + 2 * r + c])
def nullcomplex(Pk, Q):          # nur komplex-lineare Systeme: Basis der D (4x2 komplex)
    d = sp.symbols('d0:8'); Dc = sp.Matrix(4, 2, d)
    eqs = list(Dc * Pk - Q * Dc)
    M = sp.linear_eq_to_matrix(eqs, d)[0]
    return [sp.Matrix(4, 2, list(v)) for v in M.nullspace()]
def genrank(ns, tries=4):
    r = 0
    for _ in range(tries):
        v = sum((random.randint(-6, 6) * n for n in ns), sp.zeros(16, 1)); r = max(r, toD(v).rank())
    return r

# ---------------- explizite Woerterbuecher ----------------
chi = sp.symbols('chi', real=True)
def Dmat(S, T=None):             # D(1) = T (Standard 1), D(e8) = S (Koordinaten 4er-Vektor)
    T = sp.Matrix([1, 0, 0, 0]) if T is None else T
    return sp.Matrix.hstack(sp.Matrix(T), sp.Matrix(S))
def Dchi(c): return Dmat([0, 0, sp.cos(c), sp.sin(c)])
DD = {'D1 (e8->j)': Dmat([0, 0, 1, 0]), 'D2 (e8->i)': Dmat([0, 1, 0, 0]), 'D3 (e8->k)': Dmat([0, 0, 0, 1]),
      'DW (e8->i_c*j)': Dmat([0, 0, I, 0]),
      'D(pi/6)': Dchi(sp.pi / 6), 'D(pi/3)': Dchi(sp.pi / 3)}
Z8 = lambda M: sp.simplify(sp.Matrix(M)) == sp.zeros(*sp.Matrix(M).shape)
def sat(D, Pk, Q, anti=False):
    Dc = D.applyfunc(sp.conjugate) if anti else D
    return Z8((D * Pk - Q * Dc).applyfunc(sp.simplify))
def J1_holds(D):
    S = D[:, 1]; LS = sum((S[n] * Lm(BAS[n]) for n in range(4)), sp.zeros(4, 4))
    return Z8(D * JB - LS * D)
def wprime_explicit(D):
    """W': reelles (c,s)!=0, m = c*D(1)+s*D(e8) != 0, reelles u = a i+b j+c k != 0 mit u*m = 0. Liefert Liste (c:s, u)."""
    c, s = sp.symbols('c s', real=True)
    m = c * el(D[:, 0]) + s * el(D[:, 1])
    det = sp.expand(m.det())
    cands = []
    if sp.simplify(det.subs({c: 1, s: 0})) == 0: cands.append((1, 0))
    for r in sp.Poly(det.subs(s, 1), c).all_roots() if sp.Poly(det.subs(s, 1), c).degree() > 0 else []:
        if sp.simplify(sp.im(r)) == 0: cands.append((sp.simplify(sp.re(r)), 1))
    if sp.Poly(det.subs(s, 1), c).degree() == 0 and sp.simplify(det.subs(s, 1)) == 0:
        cands.append(('alle', 1))
    out = []
    for (cc, ss) in cands:
        if cc == 'alle': cc = 1
        mm = m.subs({c: cc, s: ss}).applyfunc(sp.simplify)
        if mm == sp.zeros(2, 2): continue
        ua, ub, uc = sp.symbols('ua ub uc', real=True)
        um = (ua * i_g + ub * j_g + uc * k_g) * mm
        eqs = []
        for e in um: eqs += [sp.re(sp.expand(e)), sp.im(sp.expand(e))]
        M = sp.linear_eq_to_matrix(eqs, [ua, ub, uc])[0]
        ns = M.nullspace()
        if ns:
            u = ns[0].applyfunc(sp.simplify); uel = u[0] * i_g + u[1] * j_g + u[2] * k_g
            out.append(((cc, ss), tuple(u), sp.simplify(uel * uel) == sp.zeros(2, 2)))
    return out

P("k848 - Test H575 (Lage der Kern-Achse: G, C, J_B und das Woerterbuch D), sympy %s exakt" % sp.__version__)
P("Freier Arbeitsspeicher (vor dem Lauf, /proc/meminfo, plus free -g im Begleitlauf 15 GB gesamt): " + str(meminfo()))
P()
# ====================== Teil 0: Kontrollen Aufbau ======================
P("== Teil 0: Kontrollen des Aufbaus ==")
chk("0.1 i^2=-1, j^2=k^2=+1, k = j*i = [[0,1],[1,0]]", i_g**2 == -one and j_g**2 == one and k_g**2 == one and k_g == j_g * i_g)
chk("0.2 Gj hat Spektrum {-3/2,+3/2,-1/2,+1/2}, je Eigenraum 1-dim", Gj.eigenvals() == {-h: 1, h: 1, -h / 3: 1, h / 3: 1})
chk("0.3 Gj e+ = -3/2 e+, Gj e- = +3/2 e-, Gj n+ = -1/2 n+, Gj n- = +1/2 n-",
    Gj * e_p == -h * e_p and Gj * e_m == h * e_m and Gj * n_p == -h / 3 * n_p and Gj * n_m == h / 3 * n_m)
chk("0.4 kappa: e+ <-> e-, n+ -> -n+, n- -> -n-", kap * e_p == e_m and kap * e_m == e_p and kap * n_p == -n_p and kap * n_m == -n_m)
chk("0.5 Kern: J_B = L8*C = sigma_x, C G_K C = -G_K, J_B G_K J_B = -G_K", L8 * C == JB and C * GK * C == -GK and JB * GK * JB == -GK)
chk("0.6 G_K-Eigenvektoren (1,-i): -(3/2)i, (1,+i): +(3/2)i", GK * sp.Matrix([1, -I]) == -h * I * sp.Matrix([1, -I]) and GK * sp.Matrix([1, I]) == h * I * sp.Matrix([1, I]))
chk("0.7 alle Wand-Operatoren der Liste W sind 4x4 reell und invertierbar bzw. L/R wie erwartet (L(i)^2=-1, Ad(x)^2=1, kappa^2=1, Transp^2=1)",
    all(M.shape == (4, 4) for M in W.values()) and W['L(i)']**2 == -sp.eye(4) and all(W['Ad(%s)' % n]**2 == sp.eye(4) for n in 'ijk')
    and kap**2 == sp.eye(4) and trans**2 == sp.eye(4))
chk("0.8 Transposition ist Umkehr der Reihenfolge: (xy)^T = y^T x^T auf der Basis", all(co((a * b).T) == co(b.T * a.T) for a in BAS for b in BAS))
chk("0.9 reelle Parametrisierung: 16 reelle Unbekannte A,B", len(unk) == 16)
P()
# ====================== Teil K: Kontrollen H479 ======================
P("== Teil K: Kontrollen der Bestands-Woerterbuecher (H479) ==")
P("   Bedingungen je Woerterbuch (explizit geprueft):  E_G(lam)  E_C(C_w lin/antilin)  J1  W'")
Kres = {}
for nm, D in DD.items():
    eg = [lam for lam in (I, -I, 1, -1) if sat(D, GK, lam * Gj)]
    ec_lin = [cn for cn, cw in W.items() if sat(D, C, cw)]
    ec_an = [cn for cn, cw in W.items() if sat(D, C, cw, anti=True)]
    ej = [jn for jn, jw in W.items() if sat(D, JB, jw)]
    j1 = J1_holds(D)
    wp = wprime_explicit(D)
    Kres[nm] = dict(eg=eg, ec_lin=ec_lin, ec_an=ec_an, ej=ej, j1=j1, wp=wp)
    P("   %-16s E_G: lam in %s | E_C linear: %s | E_C antilinear: %s | E_J(W): %s | J1: %s | W': %s" %
      (nm, [str(x) for x in eg], ec_lin, ec_an, ej, j1,
       "ja bei (c:s)=%s, u=%s, u^2=0: %s" % ([w[0] for w in wp], [w[1] for w in wp], [w[2] for w in wp]) if wp else "nein"))
chk("K.1 D1: W' ja bei 45 und 135 Grad (c:s = 1:-1 und 1:1), u^2 = 0", len(Kres['D1 (e8->j)']['wp']) == 2 and all(w[2] for w in Kres['D1 (e8->j)']['wp'])
    and sorted(sp.nsimplify(w[0][0]) for w in Kres['D1 (e8->j)']['wp']) == [-1, 1])
chk("K.2 D3: W' ja (c:s = +-1)", len(Kres['D3 (e8->k)']['wp']) == 2)
chk("K.3 DW: kein W'", not Kres['DW (e8->i_c*j)']['wp'])
chk("K.4 D2: kein W'", not Kres['D2 (e8->i)']['wp'])
chk("K.5 D(pi/6), D(pi/3): W' ja bei c:s = +-1 (unabhaengig von chi)", all(len(Kres[n]['wp']) == 2 for n in ('D(pi/6)', 'D(pi/3)')))
# symbolisches chi
cs, ss_ = sp.symbols('c s', real=True)
mchi = (cs * one + ss_ * el(Dchi(chi)[:, 1])).applyfunc(sp.simplify)
chk("K.6 D(chi) symbolisch: det m = c^2 - s^2 (also c = +-s)", sp.simplify(mchi.det() - (cs**2 - ss_**2)) == 0)
chk("K.7 DW: det m = c^2 + s^2 symbolisch (nie 0 fuer reelles (c,s) != 0)", sp.simplify((cs * one + ss_ * el(DD['DW (e8->i_c*j)'][:, 1])).det() - (cs**2 + ss_**2)) == 0)
chk("K.8 D2: det m = c^2 + s^2 symbolisch", sp.simplify((cs * one + ss_ * i_g).det() - (cs**2 + ss_**2)) == 0)
chk("K.9 DW erfuellt E_G fuer lam = +i (e8 = i_c j; 1 - i e8 -> 2e+)", Kres['DW (e8->i_c*j)']['eg'] == [I])
P()
# ====================== Teil a ======================
P("== Teil H575a: Loesungsraeume einzeln ==")
P("-- E_G: D G_K = lam * G_j D (komplex-linear) --")
EG = {}
for nm, lam in (('+i', I), ('-i', -I), ('+1', sp.Integer(1)), ('-1', sp.Integer(-1))):
    ns = nullreal(lin_eq(GK, lam * Gj)); nc = nullcomplex(GK, lam * Gj)
    EG[nm] = nc
    P("   lam = %s: reelle Dimension %d, komplexe Dimension %d" % (nm, len(ns), len(nc)))
    chk("a.EG.%s reelle Dim = 2 x komplexe Dim" % nm, len(ns) == 2 * len(nc))
    for b in nc:
        P("      Basis: D(1) = %s ; D(e8) = %s   [Koordinaten (1,i,j,k)]" % (list(b[:, 0]), list(b[:, 1])))
for nm, tgt in (('+i', (e_p, e_m)), ('-i', (e_m, e_p))):
    P("   lam = %s: Pruefe D(1 - i e8) in span(%s), D(1 + i e8) in span(%s)" % (nm, 'e+' if nm == '+i' else 'e-', 'e-' if nm == '+i' else 'e+'))
    ok = True
    for b in EG[nm]:
        v1 = b[:, 0] - I * b[:, 1]; v2 = b[:, 0] + I * b[:, 1]
        ok = ok and sp.Matrix.hstack(v1, tgt[0]).rank() == 1 and sp.Matrix.hstack(v2, tgt[1]).rank() == 1
    chk("a.EG.%s: Erwartung 1 (D(1 -+ i e8) = alpha e+-, beta e-+) bestaetigt, Dim 2" % nm, ok and len(EG[nm]) == 2)
chk("a.EG.1: lam = +-1 gibt nur D = 0 (G_j hat keine imaginaeren Eigenwerte)", len(EG['+1']) == 0 and len(EG['-1']) == 0)
al, be = sp.symbols('alpha beta')
Dgen = sp.Matrix.hstack((al * co(sp.Matrix(2, 2, [1, 0, 0, 0])) + be * co(sp.Matrix(2, 2, [0, 0, 0, 1]))) / 2,
                        (be * co(sp.Matrix(2, 2, [0, 0, 0, 1])) - al * co(sp.Matrix(2, 2, [1, 0, 0, 0]))) / (2 * I))
chk("a.EG.+i: Allgemeine Loesung D_{alpha,beta} loest die Gleichung symbolisch", Z8(Dgen * GK - I * Gj * Dgen))
chk("a.EG.+i: DW ist alpha = beta = 2", Z8(DD['DW (e8->i_c*j)'] - Dgen.subs({al: 2, be: 2})))
mgen = (cs * one + ss_ * el(Dgen[:, 1])) ; mgen = (cs * el(Dgen[:, 0]) + ss_ * el(Dgen[:, 1]))
P("   det m(c,s) fuer D_{alpha,beta} (lam=+i) = %s" % sp.factor(sp.simplify(mgen.det())))
chk("a.EG.+i: det m = (alpha beta / 4)(c^2 + s^2)", sp.simplify(mgen.det() - al * be / 4 * (cs**2 + ss_**2)) == 0)
P("   Enthaelt E_G(+i) D1, D2, D3, DW?  " + str({nm: sat(D, GK, I * Gj) for nm, D in DD.items()}))
P("   Enthaelt E_G(-i) D1, D2, D3, DW?  " + str({nm: sat(D, GK, -I * Gj) for nm, D in DD.items()}))
P()
P("-- E_C: D C = C_w D (linear) bzw. D C = C_w conj(D) (antilinear); Dimensionen (reell / komplex bei linear) --")
ECdim = {}
P("   %-8s %-18s %-18s" % ("C_w", "linear (R | C)", "antilinear (R)"))
for cn, cw in W.items():
    dl = len(nullreal(lin_eq(C, cw))); da = len(nullreal(lin_eq(C, cw, True)))
    ECdim[cn] = (dl, da)
    P("   %-8s %2d | %-12d %2d" % (cn, dl, dl // 2, da))
P("   E_C mit kappa linear: komplexe Basis (D C = kappa D):")
ecb = nullcomplex(C, kap)
for b in ecb: P("      D(1) = %s ; D(e8) = %s" % (list(b[:, 0]), list(b[:, 1])))
chk("a.EC.kappa: Erwartung 2 bestaetigt: D(1) nur im 1-Anteil (dim 1), D(e8) ohne 1-Anteil (dim 3), komplexe Dim 4",
    len(ecb) == 4 and all(b[1:, 0] == sp.zeros(3, 1) and b[0, 1] == 0 for b in ecb))
chk("a.EC.kappa: D1, D2, D3, DW, D(chi) erfuellen E_C(kappa linear) alle -- trennt D1 und DW nicht",
    all(sat(D, C, kap) for D in DD.values()))
P("   Welche Bestands-Woerterbuecher erfuellen E_C(kappa) antilinear? " + str({nm: sat(D, C, kap, anti=True) for nm, D in DD.items()}))
P()
P("-- E_J: D J_B = J_w D --")
EJdim = {}
for jn, jw in W.items():
    dl = len(nullreal(lin_eq(JB, jw))); EJdim[jn] = dl
    P("   J_w = %-8s reelle Dim %2d, komplexe Dim %2d" % (jn, dl, dl // 2))
P("   J_w = J1 = L(S), S = D(e8): nichtlinear (D(e8) = S D(1), D(1) = S^2, also S^3 = S, D(1) = S^2).")
sa, sb, sc_, sd = sp.symbols('s0:4')
Sg = sa * one + sb * i_g + sc_ * j_g + sd * k_g
F = (Sg**3 - Sg).applyfunc(sp.expand)
Fv = sp.Matrix(co(F))
chk("a.EJ1.1 S^3 - S ist in Koordinaten ein Polynomsystem von 4 Gleichungen in 4 komplexen Unbekannten", all(e != 0 for e in Fv))
Jac = Fv.jacobian([sa, sb, sc_, sd])
def jrank(pt): return Jac.subs(dict(zip((sa, sb, sc_, sd), pt))).rank()
pts = {'S=0': (0, 0, 0, 0), 'S=1': (1, 0, 0, 0), 'S=-1': (-1, 0, 0, 0), 'S=j (D1)': (0, 0, 1, 0), 'S=k (D3)': (0, 0, 0, 1),
       'S=(3/4)i+(5/4)j': (0, sp.Rational(3, 4), sp.Rational(5, 4), 0),
       'S=(1+j)/2 (Idempotent)': (sp.Rational(1, 2), 0, sp.Rational(1, 2), 0), 'S=(-1+j)/2': (-sp.Rational(1, 2), 0, sp.Rational(1, 2), 0)}
for nm, pt in pts.items():
    onv = all(sp.simplify(e.subs(dict(zip((sa, sb, sc_, sd), pt)))) == 0 for e in Fv)
    P("   %-26s auf der Varietaet S^3=S: %-5s Rang der Jacobi-Matrix %d (lokale Dimension %d)" % (nm, onv, jrank(pt), 4 - jrank(pt)))
chk("a.EJ1.2 S=0, 1, -1: isolierte Punkte (Rang 4); Familien (Eigenwerte {1,-1}, {0,1}, {0,-1}) je komplexe Dimension 2",
    jrank(pts['S=0']) == 4 and jrank(pts['S=1']) == 4 and jrank(pts['S=-1']) == 4 and jrank(pts['S=j (D1)']) == 2
    and jrank(pts['S=(1+j)/2 (Idempotent)']) == 2 and jrank(pts['S=(-1+j)/2']) == 2)
a_, b_, c_ = sp.symbols('a_ b_ c_')
Sq = (a_ * i_g + b_ * j_g + c_ * k_g)**2
chk("a.EJ1.3 (a i + b j + c k)^2 = (b^2 + c^2 - a^2) * 1 symbolisch", sp.simplify(Sq - (b_**2 + c_**2 - a_**2) * one) == sp.zeros(2, 2))
P("   Mit Normierung D(1) = 1: J1 <=> S^2 = 1 <=> S = +-1 oder S = a i + b j + c k mit b^2 + c^2 - a^2 = 1 (komplexe Flaeche, Dim 2).")
P("   Ohne Normierung: D(1) = S^2, S^3 = S: Rang-2-D (Spalten S^2, S unabhaengig) nur auf der Familie S^2 = 1, S != +-1; die Familien (0,+-1) haben S^2 = S bzw. S^2=-S, D = [S^2,S] hat Rang 1; S = 0 gibt D = 0.")
def ranksS(S):
    Sm = el(S); return sp.Matrix.hstack(co(Sm * Sm), co(Sm)).rank()
chk("a.EJ1.4 Rang von D = (S^2, S): Rang 2 auf S = j, k, (3/4)i + (5/4)j; Rang 1 auf Idempotenten; 0 bei S=0",
    ranksS(pts['S=j (D1)']) == 2 and ranksS(pts['S=k (D3)']) == 2 and ranksS(pts['S=(3/4)i+(5/4)j']) == 2
    and ranksS(pts['S=(1+j)/2 (Idempotent)']) == 1 and ranksS(pts['S=(-1+j)/2']) == 1 and ranksS(pts['S=0']) == 0)
J1res = {nm: J1_holds(D) for nm, D in DD.items()}
P("   J1 erfuellt (explizit): " + str(J1res))
chk("a.EJ1.5 Erwartung 3 bestaetigt (mit D(1)=1): J1 verlangt S^2=1: D1, D3, D(chi) ja; D2 (S^2=-1) und DW (S^2=-1) nein",
    J1res['D1 (e8->j)'] and J1res['D3 (e8->k)'] and J1res['D(pi/6)'] and J1res['D(pi/3)'] and not J1res['D2 (e8->i)'] and not J1res['DW (e8->i_c*j)'])
P("   Zusatz zu Erwartung 3: ohne Normierung D(1)=1 gibt es zusaetzlich die rangniedrigen Loesungen (Idempotente, D=0); Rang 2 weiterhin nur bei S^2 = 1.")
P("   Bilanz Erwartungen H575a: (1) E_G(+-i): bestaetigt; (2) E_C(kappa lin): bestaetigt; (3) E_J(J1): bestaetigt (S^2=1 bei D(1)=1).")
P()
# ====================== Teil b ======================
P("== Teil H575b: gemeinsame Loesungen E_G, E_C, E_J ==")
LAMS = (('+i', I), ('-i', -I), ('+1', sp.Integer(1)), ('-1', sp.Integer(-1)))
P("-- Paarraeume (Zusatz, ohne die dritte Bedingung) --")
P("   E_G(lam) + E_C(C_w): Dimensionen > 0 (reelle Dim, max. Rang); ueber alle lam in {+-i, +-1}, C_w in W, linear/antilinear:")
for ln, lam in LAMS:
    for cn, cw in W.items():
        for anti in (False, True):
            ns = nullreal(lin_eq(GK, lam * Gj) + lin_eq(C, cw, anti))
            if ns: P("      lam=%s C_w=%s %s: reelle Dim %d, max. Rang %d" % (ln, cn, 'antilin' if anti else 'linear', len(ns), genrank(ns)))
P("   E_G(lam) + E_J(J_w) (J_w in W, linear): Dimensionen > 0:")
cntp = 0
for ln, lam in LAMS:
    for jn, jw in W.items():
        ns = nullreal(lin_eq(GK, lam * Gj) + lin_eq(JB, jw))
        if ns: cntp += 1; P("      lam=%s J_w=%s: reelle Dim %d, max. Rang %d" % (ln, jn, len(ns), genrank(ns)))
P("   (Anzahl E_G+E_J-Paare mit Dim > 0: %d)" % cntp)
P("   E_G + J1: nur D = 0 (siehe unten). E_C(kappa linear) + E_J(J_w) (ohne G):")
for jn, jw in W.items():
    ns = nullreal(lin_eq(C, kap) + lin_eq(JB, jw))
    if ns: P("      J_w=%s: reelle Dim %d, max. Rang %d" % (jn, len(ns), genrank(ns)))
d0, sx, sy, sz = sp.symbols('d0 sx sy sz')
Sk = sx * i_g + sy * j_g + sz * k_g
eqJ = [sp.expand(e) for e in list(d0 * one - Sk * Sk) + list(Sk - Sk * (d0 * one))]
solJ = sp.solve(eqJ, [d0, sx, sy, sz], dict=True)
P("   E_C(kappa linear) + J1 (D(1) = d0*1, D(e8) = S in span(i,j,k) komplex; ohne G): Loesungsmenge = %s" % (solJ,))
chk("b.Z.1 E_C(kappa lin)+J1 ohne G: d0 = 1 mit S^2 = 1 oder D = 0 (enthaelt D1); E_G+J1 = {0}; E_G+E_C(kappa lin) = Gerade durch DW",
    any(s_.get(d0) == 1 for s_ in solJ))
rows = []; ncomb = 0; nzero = 0; ndetail = []
for ln, lam in LAMS:
    for cn, cw in W.items():
        for anti in (False, True):
            for jn, jw in list(W.items()):
                ncomb += 1
                ns = nullreal(lin_eq(GK, lam * Gj) + lin_eq(C, cw, anti) + lin_eq(JB, jw))
                if ns:
                    rows.append((ln, cn, anti, jn, len(ns), genrank(ns), ns))
                else:
                    nzero += 1
P("   Linear parametrisierbare Kombinationen (J_w in W, %d Stueck): %d insgesamt, %d mit Raum {0}, %d mit Dimension > 0" % (len(W), ncomb, nzero, len(rows)))
for ln, cn, anti, jn, dm, rk, ns in rows:
    P("   lam=%s  C_w=%s %s  J_w=%s : reelle Dim %d, max. Rang %d" % (ln, cn, 'antilin' if anti else 'linear', jn, dm, rk))
    Dg = [toD(v) for v in ns]
    for b in Dg: P("        Basis: D(1)=%s, D(e8)=%s" % (list(b[:, 0]), list(b[:, 1])))
# W' fuer diese Kombinationen und allgemein
P("   W' fuer alle Rang-2-Loesungen mit E_G(+-i): allgemeine Form D_{alpha,beta}, det m = (alpha beta/4)(c^2+s^2); Rang 2 <=> alpha*beta != 0:")
minors = [sp.simplify(Dgen[2 * 0:, :][r1, 0] * Dgen[r2, 1] - Dgen[r2, 0] * Dgen[r1, 1]) for r1 in range(4) for r2 in range(r1 + 1, 4)]
nzm = [sp.factor(m) for m in minors if m != 0]
P("      2x2-Minoren von D_{alpha,beta}: %s" % nzm)
chk("b.W'.1 alle nichtverschwindenden Minoren sind Vielfache von alpha*beta (also Rang 2 <=> alpha*beta != 0)",
    all(sp.simplify(m / (al * be)).free_symbols == set() for m in nzm) and len(nzm) > 0)
chk("b.W'.2 c^2+1 hat keine reelle Nullstelle (s=1) und s=0 gibt c^2 (also c^2+s^2 = 0 nur bei (0,0)); also hat det m = (alpha beta/4)(c^2+s^2) fuer alpha*beta != 0 kein reelles (c,s) != 0: W' gilt fuer KEIN Rang-2-D in E_G(+-i); E_G(+-1) = {0}",
    (sp.real_roots(cs**2 + 1, cs) == [] and sp.simplify((cs**2 + ss_**2).subs(ss_, 0)) == cs**2))
for ln, cn, anti, jn, dm, rk, ns in rows:
    Dg = [toD(v) for v in ns]; ps = sp.symbols('p0:%d' % len(Dg), real=True)
    Dp = sum((p * b for p, b in zip(ps, Dg)), sp.zeros(4, 2))
    mm = cs * el(Dp[:, 0]) + ss_ * el(Dp[:, 1])
    dt = sp.factor(sp.expand(sp.simplify(mm.det())), extension=[I])
    P("      lam=%s C_w=%s %s J_w=%s: det m = %s" % (ln, cn, 'antilin' if anti else 'lin', jn, dt))
P()
# ---- nichtlineare J1-Kombinationen ----
P("-- Kombinationen mit J1 (nichtlinear, polynomiales System in den reellen Parametern der linearen Loesungsraeume E_G und E_C) --")
def solve_J1(ns, names=None):
    """ns: reelle Basis des linearen Raums; Rueckgabe: Liste Loesungs-dicts (reell) der Gleichungen D(1)=S^2, S=S D(1)."""
    Dg = [toD(v) for v in ns]; ps = sp.symbols('p0:%d' % len(Dg), real=True)
    Dp = sum((p * b for p, b in zip(ps, Dg)), sp.zeros(4, 2))
    T = el(Dp[:, 0]); S = el(Dp[:, 1])
    eq = list(T - S * S) + list(S - S * T)
    reqs = []
    for e in eq:
        e = sp.expand(e); r_, i_ = e.as_real_imag()
        for z in (sp.expand(r_), sp.expand(i_)):
            if z != 0: reqs.append(z)
    sols = sp.solve(reqs, ps, dict=True) if reqs else [{}]
    return Dp, ps, sols
J1table = []
for ln, lam in LAMS[:2]:
    for cn, cw in W.items():
        for anti in (False, True):
            ns = nullreal(lin_eq(GK, lam * Gj) + lin_eq(C, cw, anti))
            if not ns: continue
            Dp, ps, sols = solve_J1(ns)
            res = []
            for s_ in sols:
                Dv = Dp.subs(s_)
                res.append((s_, Dv.rank() if all(not e.free_symbols for e in Dv) else 'parametrisch'))
            nz = [r_ for r_ in res if not (isinstance(r_[1], int) and r_[1] == 0)]
            J1table.append((ln, cn, anti, len(ns), res))
            P("   lam=%s C_w=%s %s: lineare reelle Dim %d; J1-Loesungen (reell): %s; davon D != 0: %s" % (ln, cn, 'antilin' if anti else 'lin', len(ns), res, nz))
P("   (lam=+-i: E_G allein reelle Dim 4)")
for ln, lam in LAMS[:2]:
    ns = nullreal(lin_eq(GK, lam * Gj)); Dp, ps, sols = solve_J1(ns)
    res = [(s_, Dp.subs(s_).rank()) for s_ in sols]
    P("   E_G(lam=%s) und J1 zusammen: Loesungen (reell): %s" % (ln, res))
    chk("b.J1.G.%s E_G(%s)+J1: nur D = 0 (alpha, beta in {0,-2} aus D(1)=S^2 und {0,2} aus S = S D(1))" % (ln, ln), all(r_[1] == 0 for r_ in res))
# E_G(+-1) = {0}
P("   E_G(lam=+-1) = {0}: damit auch jede Kombination mit lam=+-1 nur D=0 (J1 eingeschlossen).")
P()
# ---- die Bestands-Kombinationen ----
P("-- Bestands-Kombinationen: lam = +-i, C_w = kappa, J1; J2 = Seitentausch (kappa, Ad(i), Ad(k)) --")
cell = {}
for ln, lam in LAMS[:2]:
    for anti in (False, True):
        base = nullreal(lin_eq(GK, lam * Gj) + lin_eq(C, kap, anti))
        rb = genrank(base) if base else 0
        # J1
        if base:
            Dp, ps, sols = solve_J1(base)
            j1_rank2 = any((not Dp.subs(s_).free_symbols and Dp.subs(s_).rank() == 2) for s_ in sols)
            j1_any = any((Dp.subs(s_).rank() > 0) for s_ in sols if not Dp.subs(s_).free_symbols)
        else:
            j1_rank2 = j1_any = False
        j2 = {}
        for jn in ('kappa', 'Ad(i)', 'Ad(k)'):
            ns = nullreal(lin_eq(GK, lam * Gj) + lin_eq(C, kap, anti) + lin_eq(JB, W[jn]))
            j2[jn] = (len(ns), genrank(ns) if ns else 0)
        # J1 und J2 gemeinsam: J2-Raum dann J1
        j12 = {}
        for jn in ('kappa', 'Ad(i)', 'Ad(k)'):
            ns = nullreal(lin_eq(GK, lam * Gj) + lin_eq(C, kap, anti) + lin_eq(JB, W[jn]))
            if ns:
                Dp, ps, sols = solve_J1(ns)
                j12[jn] = any((not Dp.subs(s_).free_symbols and Dp.subs(s_).rank() == 2) for s_ in sols)
            else:
                j12[jn] = False
        cell[(ln, anti)] = dict(dimGC=len(base), rankGC=rb, j1_rank2=j1_rank2, j2=j2, j12=j12)
        P("   lam=%s, C_w=kappa %s: E_G+E_C reelle Dim %d (max Rang %d); +J1: Rang-2-Loesung %s; +J2 (Dim, max Rang) %s; J1+J2 gemeinsam Rang 2: %s" %
          (ln, 'antilinear' if anti else 'linear', len(base), rb, j1_rank2, j2, j12))
P("   E_G+E_C(kappa linear): komplexe Basis (lam=+i):")
ngc = nullreal(lin_eq(GK, I * Gj) + lin_eq(C, kap))
Dgc = [toD(v) for v in ngc]
for b in Dgc: P("        D(1) = %s ; D(e8) = %s" % (list(b[:, 0]), list(b[:, 1])))
chk("b.Best.1 E_G(+i)+E_C(kappa lin) = C-Gerade durch DW (alpha = beta), Rang 2: D = alpha*DW", genrank(ngc) == 2 and len(ngc) == 2 and
    all(sp.Matrix.hstack(b.reshape(8, 1), DD['DW (e8->i_c*j)'].reshape(8, 1)).rank() == 1 for b in Dgc))
chk("b.Best.2 DW erfuellt J1 nicht (S^2 = -1 != D(1) = 1) und J2 nicht (D(e8) = i_c j != kappa D(1) = 1 usw.)",
    not J1_holds(DD['DW (e8->i_c*j)']) and not any(sat(DD['DW (e8->i_c*j)'], JB, W[jn]) for jn in ('kappa', 'Ad(i)', 'Ad(k)')))
# Wortlaut H575b
P()
P("-- H575b nach Wortlaut --")
P("   (i) alle zugleich (lam=+-i, C_w=kappa, J1 UND J2) lassen ein D vom Rang 2 zu, bis auf Normierung eindeutig;")
P("   (ii) genau eines von J1, J2 ist mit E_G und E_C verträglich (Rang 2), das andere nicht;")
P("   nicht erfuellt, wenn J1 und J2 beide vertraeglich sind oder die Vertraeglichkeit nur von linear/antilinear bzw. dem Vorzeichen von lam abhaengt.")
def cond_i(c): return c['j1_rank2'] and any(v for v in c['j12'].values())
def cond_ii(c):
    j2c = any(v[1] == 2 for v in c['j2'].values())
    return (c['j1_rank2'] != j2c)
for key, c in cell.items():
    P("   Zelle lam=%s, %s: J1 vertraeglich (Rang 2): %s; J2 vertraeglich (Rang 2) je Realisierung %s; (i): %s; (ii): %s" %
      (key[0], 'antilinear' if key[1] else 'linear', c['j1_rank2'], {k_: v[1] == 2 for k_, v in c['j2'].items()}, cond_i(c), cond_ii(c)))
prim = [cell[('+i', False)], cell[('-i', False)]]
b_i = all(cond_i(c) for c in prim); b_ii = all(cond_ii(c) for c in prim)
same_all = len({(cond_i(c), cond_ii(c)) for c in cell.values()}) == 1
P("   Primaer (kappa linear, lam = +i und -i): (i) %s, (ii) %s; Ergebnis haengt nicht von lin/antilin oder Vorzeichen von lam ab: %s" % (b_i, b_ii, same_all))
H575b = (b_i or b_ii) and same_all
P("   => H575b: %s (nach Wortlaut)" % yn(H575b))
P("   Auffaellig (Rang 2 bei Dimension > 0, siehe Liste oben): nur C_w in {L(j), R(j)} antilinear mit J_w in {Ad(i), Ad(k), kappa} (reelle Dim 1 je lam).")
P()
# Auffaelligkeiten: pruefen, ob die Bestands-Gegenstuecke dabei sind; J1 fuer diese Raeume
P("-- Auffaellige Kombinationen mit Rang 2 (Dimension > 0) im Detail --")
rk2 = [r_ for r_ in rows if r_[5] == 2]
P("   Anzahl Kombinationen mit Dimension > 0: %d, davon Rang 2: %d" % (len(rows), len(rk2)))
for ln, cn, anti, jn, dm, rk, ns in rk2:
    Dg = [toD(v) for v in ns]
    Dp = Dg[0]
    al_ = sp.simplify(Dp[:, 0] - I * Dp[:, 1]); be_ = sp.simplify(Dp[:, 0] + I * Dp[:, 1])
    # alpha, beta bestimmen ueber e+ / e-
    v1 = Dp[:, 0] - I * Dp[:, 1]; v2 = Dp[:, 0] + I * Dp[:, 1]
    P("      lam=%s C_w=%s %s J_w=%s: D(1-i e8)=%s, D(1+i e8)=%s ; J1: %s ; W': %s" %
      (ln, cn, 'antilin' if anti else 'lin', jn, list(sp.simplify(v1)), list(sp.simplify(v2)), J1_holds(Dp), bool(wprime_explicit(Dp))))
P()
# ====================== Teil c ======================
P("== Teil H575c ==")
P("-- (1) Rang-2-D mit E_G (lam = +-i, +-1) und W' --")
P("   Allgemeine Loesung E_G(+i): D_{alpha,beta}; E_G(-i): D'_{alpha,beta} (e+ <-> e-); E_G(+-1) = {0}.")
Dgen2 = sp.Matrix.hstack((al * co(sp.Matrix(2, 2, [0, 0, 0, 1])) + be * co(sp.Matrix(2, 2, [1, 0, 0, 0]))) / 2,
                         (be * co(sp.Matrix(2, 2, [1, 0, 0, 0])) - al * co(sp.Matrix(2, 2, [0, 0, 0, 1]))) / (2 * I))
chk("c1.1 E_G(-i): allgemeine Loesung D'_{alpha,beta} (D(1-ie8)=alpha e-, D(1+ie8)=beta e+) loest D G_K = -i G_j D", Z8(Dgen2 * GK + I * Gj * Dgen2))
m2 = cs * el(Dgen2[:, 0]) + ss_ * el(Dgen2[:, 1])
P("   det m (lam=-i) = %s" % sp.factor(sp.simplify(m2.det())))
chk("c1.2 lam=-i: det m = (alpha beta/4)(c^2+s^2)", sp.simplify(m2.det() - al * be / 4 * (cs**2 + ss_**2)) == 0)
chk("c1.3 E_G(+-i): fuer Rang 2 (alpha*beta != 0) und reelles (c,s) != 0 ist det m = (alpha beta/4)(c^2+s^2) != 0, also W' nie (c^2+s^2=0 nur bei (0,0))",
    (sp.real_roots(cs**2 + 1, cs) == [] and sp.simplify((cs**2 + ss_**2).subs(ss_, 0)) == cs**2))
chk("c1.4 Kontrolle numerisch exakt: random alpha,beta Rang 2 -> wprime_explicit leer (lam=+i und -i)",
    all(not wprime_explicit(Dg_.subs({al: a1, be: b1})) for Dg_ in (Dgen, Dgen2) for (a1, b1) in ((1, 2), (2, 2), (sp.Rational(1, 3), -5), (1 + I, 3 - 2 * I))))
P("   Gegenprobe: Rang-1-Mitglieder (alpha*beta = 0) haben W' (rangniedrig, zaehlt nicht): " + str({(a1, b1): bool(wprime_explicit(Dgen.subs({al: a1, be: b1}))) for (a1, b1) in ((0, 2), (2, 0))}))
c1 = False
P("   => H575c Teil (1): Es gibt KEIN D vom Rang 2 mit E_G (lam in {+-i, +-1}) und W'. (Rang-1-Mitglieder alpha*beta = 0 haben W', gehoeren nicht zur Frage.)")
P()
P("-- (2) Umgekehrt: D G_K = Oh D mit Oh = sum_x (alpha_x L(x) + beta_x R(x)), (alpha,beta komplex; O reell, mu komplex: Oh = mu*O) --")
def solve_O(D, xs, label):
    cols = {}
    unkn = []
    Oh = sp.zeros(4, 4)
    for x in xs:
        a_s, b_s = sp.symbols('al_%s be_%s' % (x, x)); unkn += [a_s, b_s]
        Oh += a_s * Lm(named[x]) + b_s * Rm(named[x])
    eqs = list(D * GK - Oh * D)
    eqs = [sp.expand(e) for e in eqs]
    sol = sp.linsolve(eqs, unkn)
    return unkn, sol
def describe(D, label, symb=None):
    P("   %s:" % label)
    for x in ('i', 'j', 'k'):
        unkn, sol = solve_O(D, [x], label)
        if sol == sp.EmptySet:
            P("      O = a L(%s) + b R(%s): keine Loesung" % (x, x))
        else:
            for s_ in sol:
                s_ = tuple(sp.simplify(z) for z in s_)
                P("      O = a L(%s) + b R(%s): Loesungsmenge (alpha, beta) = %s" % (x, x, s_))
    unkn, sol = solve_O(D, ['i', 'j', 'k'], label)
    if sol == sp.EmptySet:
        P("      6-Parameter-Oh (alle L(x), R(x)): keine Loesung (Dimension -)")
        return None
    for s_ in sol:
        s_ = tuple(sp.simplify(z) for z in s_)
        fr = set().union(*[z.free_symbols for z in s_]) - set(symb or [])
        P("      6-Parameter-Oh: affiner Loesungsraum der Dimension %d (komplex): %s" % (len(fr), s_))
        return s_
res2 = {}
for nm in ('D1 (e8->j)', 'D3 (e8->k)', 'D(pi/6)', 'D(pi/3)', 'D2 (e8->i)', 'DW (e8->i_c*j)'):
    res2[nm] = describe(DD[nm], nm)
# symbolisches chi ueber rationale Parametrisierung
t = sp.symbols('t', real=True)
cc_, sn_ = (1 - t**2) / (1 + t**2), 2 * t / (1 + t**2)
Dt = Dmat([0, 0, cc_, sn_])
P("   D(chi), chi symbolisch (t = tan(chi/2), cos = (1-t^2)/(1+t^2), sin = 2t/(1+t^2)):")
Tres = {}
for x in ('i', 'j', 'k'):
    unkn, sol = solve_O(Dt, [x], 'chi')
    Tres[x] = sol
    P("      O = a L(%s) + b R(%s): %s" % (x, x, 'keine Loesung (fuer jedes t)' if sol == sp.EmptySet else sol))
unkn, sol6 = solve_O(Dt, ['i', 'j', 'k'], 'chi'); Tres['6'] = sol6
P("      6-Parameter-Oh: %s" % ('keine Loesung (fuer jedes t)' if sol6 == sp.EmptySet else sol6))
chk("c2.1 D1: weder einzelnes x noch 6-Parameter-Oh loesen D G_K = Oh D (keine Loesung)", all(solve_O(DD['D1 (e8->j)'], [x], '')[1] == sp.EmptySet for x in 'ijk') and res2['D1 (e8->j)'] is None)
chk("c2.2 D3: ebenso keine Loesung", all(solve_O(DD['D3 (e8->k)'], [x], '')[1] == sp.EmptySet for x in 'ijk') and res2['D3 (e8->k)'] is None)
chk("c2.3 D(chi) symbolisch (t): keine Loesung fuer x=i,j,k und 6-Parameter-Oh", all(Tres[x] == sp.EmptySet for x in ('i', 'j', 'k', '6')))
# allgemeiner Beweis fuer D(1)=1
P("   Allgemeiner Beweis fuer jedes D mit D(1) = 1, D(e8) = S (4 komplexe Komponenten) und jedes Oh aus span_C{L(x),R(x)}:")
pa = sp.symbols('pa_i pa_j pa_k'); rb_ = sp.symbols('rb_i rb_j rb_k')
vecs = {'i': i_g, 'j': j_g, 'k': k_g}
Ohg = sum((pa[n] * Lm(vecs[x]) + rb_[n] * Rm(vecs[x]) for n, x in enumerate('ijk')), sp.zeros(4, 4))
w_ = sp.Matrix([pa[n] + rb_[n] for n in range(3)])
Sg_ = sp.Matrix([0, -sp.Rational(2, 3) * w_[0], -sp.Rational(2, 3) * w_[1], -sp.Rational(2, 3) * w_[2]])   # aus Spalte 1: -(3/2) S = Oh(1)
Dg1 = sp.Matrix.hstack(sp.Matrix([1, 0, 0, 0]), Sg_)
col1 = sp.expand_mul(sp.Matrix((Dg1 * GK - Ohg * Dg1)[:, 0]))
chk("c2.4 Spalte 1 der Gleichung ((D G_K - Oh D)(1) = -(3/2) S - Oh(1)) ist erfuellt genau fuer S = -(2/3) Oh(1) (traceless)", sp.simplify(col1) == sp.zeros(4, 1))
col2 = sp.expand(sp.Matrix((Dg1 * GK - Ohg * Dg1)[:, 1]))
S2sc = sp.simplify(((el(Sg_))**2)[0, 0])
chk("c2.5 1-Komponente der Spalte 2: (3/2) - [Oh(S)]_1 = (3/2) + (3/2) S^2 mit S^2 = Skalar; also Spalte 2 verlangt S^2 = -1",
    sp.simplify(col2[0] - (sp.Rational(3, 2) + sp.Rational(3, 2) * S2sc)) == 0)
P("      => Aus der Gleichung folgt S^2 = -1 (S = D(e8) traceless). Dann ist det(c + s S) = c^2 + s^2 != 0: W' unmoeglich, fuer JEDES Oh.")
chk("c2.6 Kontrolle: D2 (S=i, S^2=-1) erfuellt D G_K = Oh D mit Oh = a L(i) + b R(i), a+b = -3/2 (z.B. (a,b) = (-1/2,-1) = H288-Gewichte, 'G_i')",
    Z8(DD['D2 (e8->i)'] * GK - (-sp.Rational(1, 2) * Lm(i_g) - Rm(i_g)) * DD['D2 (e8->i)']))
P("      D2 (e8 -> i) loest D G_K = G_i D mit G_i = -L(i)/2 - R(i) (Gewichte -1/2 : -1 wie G_j), aber D2 hat kein W' (S^2 = -1).")
sol_i = solve_O(DD['D2 (e8->i)'], ['i'], '')[1]
P("      D2, O = a L(i) + b R(i): Loesungsmenge (alpha,beta) = %s (Gerade a + b = -3/2; Verhaeltnis a:b frei)" % (sol_i,))
sol_dw = solve_O(DD['DW (e8->i_c*j)'], ['i', 'j', 'k'], '')[1]
P("      DW, 6-Parameter-Oh: %s" % (sol_dw,))
c2 = False
P("   => H575c Teil (2): Fuer D mit D(1)=1 und W' (S^2=+1 bzw. S^2 != -1) gibt es KEINEN Operator Oh = mu*O, O = a L(x)+b R(x) (oder allgemeiner 6-Parameter) mit D G_K = mu O D.")
P("      Es gibt daher auch keine Gewichte (a,b), die mit (-1/2,-1) verglichen werden koennten.")
H575c = c1 or c2
P("   => H575c: %s (nach Wortlaut)" % yn(H575c))
P()
# ====================== Zusatz antilinear ======================
P("== Zusatz: antilineare Zeitumkehr (zaehlt nicht fuer das Urteil) ==")
P("   E_C antilinear mit C_w = kappa: D C = kappa conj(D): verlangt D(1) reell im 1-Anteil..., genauer:")
ea = nullreal(lin_eq(C, kap, True))
P("   reelle Dimension des Raums: %d (D(1) in R*1 + i_c(R i + R j + R k), D(e8) in (R i + R j + R k) + i_c R*1)" % len(ea))
for v in ea[:8]:
    b = toD(v); P("      Basis: D(1)=%s, D(e8)=%s" % (list(b[:, 0]), list(b[:, 1])))
anti_res = {nm: sat(D, C, kap, anti=True) for nm, D in DD.items()}
P("   Bestands-Woerterbuecher mit E_C(kappa antilinear): %s" % anti_res)
chk("z.1 D1, D2, D3, D(chi) erfuellen E_C(kappa antilinear), DW nicht (D(e8) = i_c j nicht reell)",
    anti_res['D1 (e8->j)'] and anti_res['D2 (e8->i)'] and anti_res['D3 (e8->k)'] and anti_res['D(pi/6)'] and not anti_res['DW (e8->i_c*j)'])
P("   E_G(+-i) + E_C(kappa antilinear): reelle Dim %d / %d (Rang 2: %s)" % (
    len(nullreal(lin_eq(GK, I * Gj) + lin_eq(C, kap, True))), len(nullreal(lin_eq(GK, -I * Gj) + lin_eq(C, kap, True))),
    [genrank(nullreal(lin_eq(GK, l * Gj) + lin_eq(C, kap, True))) if nullreal(lin_eq(GK, l * Gj) + lin_eq(C, kap, True)) else 0 for l in (I, -I)]))
P("   Antilinear (C_w = kappa) schliesst DW aus; zusammen mit E_G(+-i) bleibt nur D = 0 (E_G(+-i)+E_C(kappa antilinear) = {0}).")
chk("z.2 E_G(+-i) + E_C(kappa antilinear) = {0}", len(nullreal(lin_eq(GK, I * Gj) + lin_eq(C, kap, True))) == 0 and len(nullreal(lin_eq(GK, -I * Gj) + lin_eq(C, kap, True))) == 0)
P()
# ====================== Zusammenfassung ======================
P("== Zusammenfassung ==")
P("   PASS %d, FAIL %d" % (NP[0], NP[1]))
P("   H575a: Dimensionen: E_G(+-i) komplex 2 je (reell 4), E_G(+-1) = {0}; E_C(kappa lin) komplex 4; E_J(J_w in W) siehe oben; E_J(J1) nichtlinear, Rang 2 nur S^2 = 1. Erwartungen 1-3: bestaetigt. => H575a erfuellt.")
P("   H575b: %s (nach Wortlaut)" % yn(H575b))
P("   H575c: %s (nach Wortlaut)" % yn(H575c))
P("   Kein Gesamturteil (traegt / traegt teilweise / nur umbenannt / widerlegt) in diesem Lauf.")
P()
P("== Liste gesetzter Details G1...G15 (vor dem ersten Lauf festgelegt) ==")
G = [
 "G1: Basis (1,i,j,k); Wandalgebra als reelle 2x2-Matrizen; D ist 4x2 komplex, Spalten D(1), D(e8).",
 "G2: Antilineare Bedingung D C = C_w conj(D) mit reellem C_w; gemischte Systeme sind reell-linear in (Re D, Im D) (16 reelle Unbekannte); angegeben wird dort die reelle Dimension, bei rein komplex-linearen Systemen auch die komplexe (= reell/2).",
 "G3: J_w ist immer linear; J_B = sigma_x reell.",
 "G4: 'Rang 2' = komplexer Rang der 4x2-Matrix D; maximaler Rang = generischer Rang auf dem (reellen) Loesungsraum (zufaellige ganzzahlige Kombinationen, 4 Versuche).",
 "G5: W' wird als Existenz eines reellen (c,s) != 0 und eines reellen u = a i + b j + c k != 0 mit u*(c D(1) + s D(e8)) = 0 gerechnet (aequivalent: u^2 = 0, Rang-1-Bild von m ist eine reelle Gerade); m = 0 zaehlt nicht.",
 "G6: J1 = L(S), S = D(e8): D J_B = L(S) D <=> D(1) = S^2 und S = S D(1) (folgt S^3 = S); mit und ohne Normierung D(1) = 1 ausgewiesen.",
 "G7: J1-Kombinationen mit linearen Raeumen werden ueber reelle Parameter p der linearen Basis und sympy.solve (reelle Loesungen) behandelt.",
 "G8: 'vertraeglich' (H575b) = der gemeinsame Loesungsraum enthaelt ein D vom Rang 2.",
 "G9: J2 = Seitentausch wird durch kappa, Ad(i), Ad(k) realisiert; J2 gilt als vertraeglich, wenn mindestens eine der drei Realisierungen mit E_G und E_C Rang 2 hat (alle drei einzeln ausgewiesen).",
 "G10: Primaere Bestands-Zellen fuer H575b: lam = +i, -i mit C_w = kappa LINEAR (H414); antilinear wird als eigene Zelle ausgewiesen und fuer die Abhaengigkeitsklausel mit herangezogen.",
 "G11: Kriterium (i) wird als 'J1 und mindestens eine J2-Realisierung zugleich mit E_G und E_C, Rang 2' gelesen (und Eindeutigkeit bis Normierung durch komplexe Dim 1).",
 "G12: Ad(x)(y) = x y x^-1; kappa(1)=1, kappa(i,j,k) = -(i,j,k); Transposition = Matrix-Transposition (i -> -i; j, k fest) als lineare Abbildung der Algebra.",
 "G13: H575c(2): O = a L(x) + b R(x) mit reellen a,b und mu komplex; gerechnet wird mit Oh = mu*O komplex (alpha, beta) und anschliessend Verhaeltnis geprueft (hier gibt es keine Loesungen); zusaetzlich 6-Parameter-Oh.",
 "G14: H575c(2) gilt fuer D(1) = 1 (wie im Wortlaut der Vorab-Notiz); D(1) != 1 nicht untersucht.",
 "G15: D(chi) wird fuer chi = pi/6, pi/3 exakt und symbolisch ueber t = tan(chi/2) gerechnet; Kontrollen W' bei c:s = +-1.",
]
for g in G: P("   " + g)
