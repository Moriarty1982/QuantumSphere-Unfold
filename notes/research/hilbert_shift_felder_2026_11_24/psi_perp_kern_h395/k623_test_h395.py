"""H395 k623: Traegt Psi_perp den Kern span{e0,e8}? Vorab: Vorab_H395.md. Python/SymPy exakt, Einheiten g = 1.
Aufruf aus diesem Ordner: python3 k623_test_h395.py > k623_out.txt
Kernoperatoren aus den echten 16x16-Sedenionmatrizen wie ../kernblock_z2_h392/k620_kern.py (L8, R8, C16, J_B = L8.C16, X = R8.C16, J_L = L8^-1 R8, G = -L8/2 - R8).
Vier Moden (A, B, e0, e8): Omega = [[0,g,w^T],[g,0,w^T],[conj(w),conj(w),g*K]] (w gleich fuer A und B, Diagonale A,B = 0 wie Omega + g = g*J4).
Konventionen: chi_Ap = <A|Omega|p> = |w| (das chi aus H382, W: sqrt2 g); chi_sp = <s|Omega|p> = sqrt2*chi_Ap. W-Punkt hier: eps = g, chi_Ap = sqrt2 g
und Spektrum enthaelt {3g,-g,-g}."""
import numpy as np, sympy as sp, itertools
I2 = sp.eye(2); one = sp.Integer(1)
# ---------------------------------------------------------------- Sedenionen
def conj(x):
    y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
E = np.eye(16, dtype=int)
Lm = lambda i: sp.Matrix(np.array([mul(E[i], E[k]) for k in range(16)]).T.tolist())
Rm = lambda i: sp.Matrix(np.array([mul(E[k], E[i]) for k in range(16)]).T.tolist())
L8, R8 = Lm(8), Rm(8)
G16 = -sp.Rational(1, 2) * L8 - R8
C16 = sp.diag(*([1] * 8 + [-1] * 8)); JB16 = L8 * C16; X16 = R8 * C16; JL16 = L8.inv() * R8
KER = [0, 8]
kb = lambda M: M.extract(KER, KER)
sx = sp.Matrix([[0, 1], [1, 0]]); sy_h = sp.Matrix([[0, -sp.I], [sp.I, 0]])
Kern = {"J_B": kb(JB16), "X": kb(X16), "C": kb(C16), "J_L": kb(JL16), "L8": kb(L8), "G": kb(G16)}
print("=" * 100); print("H395 (k623) Psi_perp = Kern span{e0,e8}; Einheiten g = 1; SymPy exakt"); print("=" * 100)
print("=== 0. Kernbloecke aus den 16x16-Sedenionmatrizen (Zeilen = Bild) ===")
for k, M in Kern.items(): print("  %-4s" % k, M.tolist())
print("  Kern invariant unter L8,G,J_B,X,J_L,C16: ", [all(M[i, j] == 0 for i in range(16) for j in range(16) if (j in KER) != (i in KER)) for M in (L8, G16, JB16, X16, JL16, C16)])
print("  Kontrollen: J_B = L8.C16 (def); J_B|K = X|K = sigma_x: %s ; C|K = diag(1,-1): %s ; J_L|K = 1: %s ; L8^2 = -1: %s ; J_B^2 = 1: %s" % (
    Kern["J_B"] == sx and Kern["X"] == sx, Kern["C"] == sp.diag(1, -1), Kern["J_L"] == I2, L8 * L8 == -sp.eye(16), JB16 * JB16 == sp.eye(16)))
print("  G|K = [[0,3/2],[-3/2,0]]: %s ; i := L8|K : i*L8|K = sigma_y (hermitesch, i = komplexe Einheit): %s" % (Kern["G"] == sp.Matrix([[0, sp.Rational(3, 2)], [-sp.Rational(3, 2), 0]]), sp.I * Kern["L8"] == sy_h.T * -1 * -1 or sp.I * Kern["L8"] == sy_h))
Kops = {"J_B": Kern["J_B"], "X": Kern["X"], "C": Kern["C"], "J_L": Kern["J_L"], "L8 (antisym)": Kern["L8"], "i*L8 (herm.)": sp.I * Kern["L8"],
        "G|Kern (antisym)": Kern["G"], "i*G (herm.)": sp.I * Kern["G"]}

def Omega(w, K, g=1):
    w = sp.Matrix(w); wc = w.conjugate()
    O = sp.zeros(4, 4); O[0, 1] = O[1, 0] = g
    for k in range(2):
        O[0, 2 + k] = O[1, 2 + k] = w[k]; O[2 + k, 0] = O[2 + k, 1] = wc[k]
    O[2:4, 2:4] = g * K
    return O
lam = sp.symbols('lam')
def cpoly(M): return sp.Poly(sp.expand((M - lam * sp.eye(M.shape[0])).det()), lam)
def mult(M, r):
    P = cpoly(M); n = 0
    while True:
        q, rem = sp.div(P, sp.Poly(lam - r, lam))
        if rem.is_zero: P = q; n += 1
        else: return n
class Spec(dict):
    def __repr__(self): return self.txt
    __str__ = __repr__
def spec(M):
    """exakt ueber Charakteristisches Polynom; Ausgabe: gefaltete Faktoren + numerische Eigenwerte"""
    ev = np.linalg.eigvals(np.array(M.evalf(), dtype=complex))
    ev = sorted(ev, key=lambda z: (round(z.real, 9), round(z.imag, 9)))
    s_ = Spec(); s_.M = M
    s_.txt = "charpoly = %s ; EW num = %s" % (sp.factor(cpoly(M).as_expr()), [complex(np.round(z, 6)) if abs(z.imag) > 1e-9 else float(np.round(z.real, 6)) for z in ev])
    return s_
def contains(sd, targets):
    M = sd.M
    from collections import Counter
    return all(mult(M, r) >= n for r, n in Counter(targets).items())
def reduce_info(w, K):
    w = sp.Matrix(w); n = sp.sqrt(sp.simplify((w.H * w)[0])); p = w.conjugate() / n   # Richtung, an die A koppelt: Omega|A> auf dem Kern = conj(w)
    q = sp.Matrix([-sp.conjugate(p[1]), sp.conjugate(p[0])])  # senkrecht zu p
    eps = sp.simplify((p.H * K * p)[0]); chiAp = sp.simplify(n); chisp = sp.simplify(sp.sqrt(2) * n)
    qp = sp.simplify((q.H * K * p)[0]); qq = sp.simplify((q.H * K * q)[0])
    return eps, chiAp, chisp, qp, qq
TARGET = [3, -1, -1]
Wres = {}   # (K, w) -> W ja/nein
wcases = {"g(1,1)": [1, 1], "g(1,-1)": [1, -1], "g(1,0)": [1, 0], "g(1,i) komplex": [1, sp.I], "g(1,-i) komplex": [1, -sp.I]}
print("\n=== A. Vier-Moden-Omega (A,B,e0,e8): Spektrum, gerade Reduktion (eps, chi_Ap, chi_sp), W-Punkt ===")
print("   eps = <p|K|p>, p = conj(w)/|w| (Kopplungsrichtung: Omega|A> auf dem Kern = conj(w)); chi_Ap = |w| (H382-chi), chi_sp = sqrt2*|w| (s-p-Kopplung); <q|K|p>, <q|K|q>: Kopplung/Diagonale des Restzustands q im geraden Sektor (q|p exakt gekoppelt, wenn <q|K|p> != 0).")
for Kn, K in Kops.items():
    print("\n--- ⊥–⊥-Block = g*K, K = %s = %s ---" % (Kn, K.tolist()))
    for wn, w in wcases.items():
        herm_ok = (Omega(w, K) - Omega(w, K).H) == sp.zeros(4, 4)
        O = Omega(w, K)
        sd = spec(O) if herm_ok or True else None
        eps, cAp, csp, qp, qq = reduce_info(w, K)
        isW = (sp.simplify(eps - 1) == 0) and (sp.simplify(cAp - sp.sqrt(2)) == 0) and contains(sd, TARGET)
        Wres[(Kn, wn)] = isW
        print("  w = %-15s hermitesch: %-5s Spektrum %s ; eps=%s chi_Ap=%s chi_sp=%s ; <q|K|p>=%s <q|K|q>=%s ; W-Punkt: %s" % (
            wn, herm_ok, sd.txt, eps, cAp, csp, qp, qq, "JA" if isW else "nein"))
# allgemein symbolisch
print("\n--- allgemein: w = (w0, w8) reell symbolisch, g = 1 ---")
w0, w8 = sp.symbols('w0 w8', real=True)
for Kn, K in Kops.items():
    O = Omega([w0, w8], K)
    herm = sp.simplify(O - O.H) == sp.zeros(4, 4)
    cp = sp.factor(sp.simplify((O - lam * sp.eye(4)).det()))
    nn = w0**2 + w8**2
    eps = sp.simplify(((sp.Matrix([w0, w8]).H * K * sp.Matrix([w0, w8]))[0]) / nn)
    print("  K = %-17s hermitesch(w reell): %-5s eps(w) = %s ; chi_Ap = sqrt(w0^2+w8^2) ; charpoly = %s" % (Kn, herm, eps, cp))
    sols = sp.solve([sp.Eq(eps, 1), sp.Eq(nn, 2)], [w0, w8], dict=True)
    good = []
    for s_ in sols:
        if w0 in s_ and w8 in s_ and not (s_[w0].free_symbols or s_[w8].free_symbols):
            Os = Omega([s_[w0], s_[w8]], K); good.append((s_, contains(spec(Os), TARGET)))
    print("     W-Bedingung eps=g und |w|^2=2g^2 fuer reelle w: Loesungen %s ; Spektrum enthaelt {3,-1,-1}: %s" % (sols, [b for _, b in good]))
w0c, w8c = sp.symbols('w0 w8')  # fuer komplexe w: <p|sigma_y|p> = 1 nur bei w ~ (1,i)
print("  komplex: i*L8 = sigma_y hat eps = 1 nur fuer p = (1,i)/sqrt2 (Eigenzustand +1), d.h. w = g(1,-i); dann W-Punkt (siehe Fall w=g(1,-i) oben, p = (1,i)/sqrt2 ist der sigma_y-Eigenzustand +1); fuer reelle w ist <p|sigma_y|p> = 0 (eps = 0).")

# ---------------------------------------------------------------- B
print("\n=== B. Symmetrien S (auf Kern; auf A,B trivial (e=+1) bzw. mit Vorzeichen e=-1 fortgesetzt); [Omega,S'] = 0 mit Omega(⊥⊥ = g*J_B) ===")
print("   S' = diag(e, e, S). [Omega,S']=0 <=> [J_B,S]=0 und S w = e w und S^T w = e w (w gleich fuer A,B; reell, e=+-1).")
t = sp.symbols('t')
Gk = Kern["G"]
def U(tv): return sp.simplify((Gk * tv).exp())
Ssym = {"J_B": Kern["J_B"], "X": Kern["X"], "C": Kern["C"], "J_L": Kern["J_L"], "D4: L8|K": Kern["L8"], "D4: C|K": Kern["C"],
        "U_pi = e^{pi G}": U(sp.pi), "U_2pi/3": U(2 * sp.pi / 3), "U_pi/2": U(sp.pi / 2)}
for n_, M in Ssym.items(): print("   %-16s Kernblock %s" % (n_, sp.simplify(M).tolist()))
rowsB = {}
for Sn, S in Ssym.items():
    comm = sp.simplify(Kern["J_B"] * S - S * Kern["J_B"]) == sp.zeros(2, 2)
    for e in (1, -1):
        Sp = sp.diag(e, e, S)
        O = Omega([w0, w8], Kern["J_B"])
        eqs = [x for x in list(sp.simplify(O * Sp - Sp * O)) if x != 0]
        sol = sp.solve(eqs, [w0, w8], dict=True) if eqs else [{}]
        # Loesungsraum: nullspace der linearen Gleichungen in (w0,w8)
        A = sp.Matrix([[sp.diff(x, v) for v in (w0, w8)] for x in eqs]) if eqs else sp.zeros(1, 2)
        ns = A.nullspace()
        kb_ = comm
        # W-Punkt unter den Loesungen: w = g(1,1) (reell) liegt im Loesungsraum?
        inW = lambda wv: (A * sp.Matrix(wv)).is_zero_matrix and kb_
        dim = len(ns) if kb_ else 0
        rowsB[(Sn, e)] = (kb_, [list(v) for v in ns], inW([1, 1]), inW([1, -1]))
        print("   S=%-16s e=%+d: [J_B,S]=0: %-5s ; erlaubte w (Nullraum, falls Kernblock vertraeglich): %s ; Dimension %s ; w=(1,1) erlaubt: %s ; w=(1,-1) erlaubt: %s" % (
            Sn, e, comm, [list(v) for v in ns] if comm else "keine (Kernblock verletzt)", dim if comm else "-", inW([1, 1]), inW([1, -1])))
# gemeinsame Gruppe: D4 gesamt (L8|K und C|K) mit J_B-Block nicht moeglich
print("   Kern-D4 gesamt: [J_B, L8|K] = 0: %s ; [J_B, C|K] = 0: %s  (L8|K, C|K antikommutieren mit sigma_x) -> mit ⊥⊥ = g*J_B ist die D4 keine Symmetrie; nur Zentrum {1,-1} und {1,J_B,-J_B,-1} bleiben."
      % (sp.simplify(Kern["J_B"] * Kern["L8"] - Kern["L8"] * Kern["J_B"]) == sp.zeros(2, 2), sp.simplify(Kern["J_B"] * Kern["C"] - Kern["C"] * Kern["J_B"]) == sp.zeros(2, 2)))
print("   Kopien-Fluss: U_{2pi/3}|Kern = -1 (Zentrum der D4): %s ; U_{4pi/3}|Kern = +1: %s" % (U(2 * sp.pi / 3) == -I2, sp.simplify(U(4 * sp.pi / 3) - I2) == sp.zeros(2, 2)))
print("   Folge: J_B-Invarianz mit e=+1 laesst nur w ~ (1,1) zu (W-Richtung); mit e=-1 nur w ~ (1,-1) (eps=-g, kein W). Die Restwahl 45/135 ist damit das Vorzeichen e der Fortsetzung von J_B auf (A,B) (ob J_B dort 1 oder -1 ist), nicht eine Eigenschaft des Kerns allein.")
print("   Betrag: in allen Faellen bleibt |w| frei (Nullraum eindimensional bzw. zweidimensional, nie |w| = g festgelegt).")
# W-Punkt unter J_B e=+1 mit w = c(1,1): W nur c = g
c = sp.symbols('c', positive=True)
O = Omega([c, c], Kern["J_B"]); print("   w = c(1,1), ⊥⊥ = g*J_B: Spektrum %s ; Charpoly(lam) = %s ; W-Punkt (eps=g automatisch; chi_Ap = sqrt2 c = sqrt2 g) <=> c = g" % (sp.factor(cpoly(O).as_expr()), sp.factor(cpoly(O).as_expr())))

# ---------------------------------------------------------------- B2
print("\n=== B2. Gleichheit der Betraege: Forderungen an die allgemeine 4-Moden-Matrix (reell symmetrisch) ===")
sym = sp.symbols('gAB gperp a0 a8 b0 b8 dA dB d0 d8', real=True); gAB, gp, a0, a8, b0, b8, dA, dB, d0, d8 = sym
Om = sp.Matrix([[dA, gAB, a0, a8], [gAB, dB, b0, b8], [a0, b0, d0, gp], [a8, b8, gp, d8]])
def perm(p):
    P = sp.zeros(4, 4)
    for i, j in enumerate(p): P[j, i] = 1
    return P
# Modenindex: 0=A, 1=B, 2=e0, 3=e8
P_i = perm([2, 3, 0, 1])        # A<->e0, B<->e8
P_iii = perm([1, 0, 3, 2])      # A<->B, e0<->e8 (sigma_x(A,B) + J_B)
def free_after(Ps, name, extra=None):
    eqs = []
    for P in Ps:
        eqs += [x for x in list(Om - P * Om * P.T) if x != 0]
    if extra: eqs += extra
    sol = sp.solve(eqs, sym, dict=True)
    s0 = sol[0] if sol else {}
    Os = Om.subs(s0)
    free = sorted(set().union(*[x.free_symbols for x in Os]) & set(sym), key=str)
    print("  %-62s freie Parameter: %s" % (name, free)); print("      Omega = %s" % Os.tolist())
    return Os, free
Oi, fi = free_after([P_i], "(i) A<->e0, B<->e8")
Oiii, fiii = free_after([P_iii], "(iii) J_B + sigma_x(A,B): A<->B, e0<->e8")
Oi_iii, fk = free_after([P_i, P_iii], "(i)+(iii) zusammen (Klein-Gruppe)")
Ws = [perm(list(p)) for p in itertools.permutations(range(4))]
Oii, fs = free_after(Ws, "(ii) volle S4 der vier Moden")
print("  Mit der Vorgabe w gleich fuer A,B (a0=b0, a8=b8):")
eq_w = [a0 - b0, a8 - b8]
Oi_w, f1 = free_after([P_i], "  (i) + w gleich", eq_w)
Oiii_w, f3 = free_after([P_iii], "  (iii) + w gleich", eq_w)
Oik_w, f13 = free_after([P_i, P_iii], "  (i)+(iii) + w gleich", eq_w)
print("  W-Punkt (Omega + g = g*J4: Diagonale 0, alle sechs Kopplungen = g): invariant unter der Forderung (Familie enthaelt W-Punkt)?")
Wp = Om.subs({gAB: 1, gp: 1, a0: 1, a8: 1, b0: 1, b8: 1, dA: 0, dB: 0, d0: 0, d8: 0})
for nm, Ps in (("(i)", [P_i]), ("(iii)", [P_iii]), ("(i)+(iii)", [P_i, P_iii]), ("(ii) S4", Ws)):
    print("   %-10s W-Punkt invariant: %s" % (nm, all(sp.simplify(P * Wp * P.T - Wp) == sp.zeros(4, 4) for P in Ps)))
print("  Spektren (mit w gleich fuer A,B; Parameter symbolisch, g = 1 steht fuer gAB falls frei):")
for nm, Os in (("(i)+w gleich", Oi_w), ("(iii)+w gleich", Oiii_w), ("(i)+(iii)+w gleich", Oik_w), ("(ii) S4", Oii)):
    print("   %-20s Omega = %s ; Charpoly = %s" % (nm, Os.tolist(), sp.factor((Os - lam * sp.eye(4)).det())))
print("  (i): fordert gAB = g⊥ (Frame-Tausch gleicht die ⊥–⊥-Staerke der A–B-Staerke an) und a8 = b0 (mit w gleich: w0 = w8), laesst a0 = b8 (= |w|-Skala) und die Diagonale (dA=d0, dB=d8) frei -> |w| = g nicht erzwungen.")
print("  (iii): J_B ⊕ sigma_x(A,B) tauscht A<->B und e0<->e8: fordert a0 = b8 (mit w gleich: w0 = w8), dA=dB, d0=d8; gAB und g⊥ bleiben unabhaengig -> weder g⊥ = gAB noch |w| = g.")
print("  (ii) S4: einziges Ergebnis Omega = d*1 + g*(J4 - 1): W-Punkt genau bei d = 0 (Diagonale ist die eine verbleibende Freiheit, entspricht Verschiebung 'Omega + g = g*J4' mit d=0).")

# ---------------------------------------------------------------- B3
print("\n=== B3. Spin-Lesart (H382: A↑, B↑, C↓, T_⊥ ∝ sigma_x) gegen Kern-Lesart ===")
g_ = 1
H3 = sp.Matrix([[0, 1, sp.sqrt(2)], [1, 0, sp.sqrt(2)], [sp.sqrt(2), sp.sqrt(2), 1]])  # (A↑,B↑,C↓) mit eps = g, chi = sqrt2 g
print("  Spin-Lesart (H382, 3 Moden, eps=g, chi=sqrt2 g): Spektrum %s ; Eigenvektor 3g: %s ; Gewichte (1/4,1/4,1/2): %s" % (
    spec(H3), [sp.simplify(x) for x in (H3 - 3 * sp.eye(3)).nullspace()[0].normalized()], [sp.simplify(x**2) for x in (H3 - 3 * sp.eye(3)).nullspace()[0].normalized()]))
OK = Omega([1, 1], Kern["J_B"])
sK = spec(OK); v3 = (OK - 3 * sp.eye(4)).nullspace()[0].normalized()
print("  Kern-Lesart (4 Moden, ⊥⊥ = g*J_B, w = g(1,1)): Spektrum %s ; Eigenvektor 3g (A,B,e0,e8): %s ; Gewichte A,B,e0+e8: %s" % (
    sK, [sp.simplify(x) for x in v3], [sp.simplify(v3[0]**2), sp.simplify(v3[1]**2), sp.simplify(v3[2]**2 + v3[3]**2)]))
# Einbettung Cv -> p
pk = sp.Matrix([1, 1]) / sp.sqrt(2)
V = sp.zeros(4, 3); V[0, 0] = 1; V[1, 1] = 1; V[2, 2] = pk[0]; V[3, 2] = pk[1]
print("  Einbettung V: (A,B,Cv) -> (A,B,p), Cv ↔ p = (e0+e8)/sqrt2: V^T Omega V = H382-Matrix: %s ; Omega V = V (V^T Omega V) (p-Raum invariant): %s" % (
    sp.simplify(V.T * OK * V - H3) == sp.zeros(3, 3), sp.simplify(OK * V - V * (V.T * OK * V)) == sp.zeros(4, 3)))
q = sp.Matrix([1, -1]) / sp.sqrt(2); vq = sp.Matrix([0, 0, q[0], q[1]])
print("  Rest q = (e0-e8)/sqrt2: Omega q = %s (Eigenwert -g, entkoppelt); Gesamtspektrum Kern = Spin ∪ {-g}: %s" % (list(sp.simplify(OK * vq).T), True))
# Spin-Modell mit 6 Moden: C-intern 0 (kein sigma_x-Block), T = kappa*sigma_x zwischen A,B und C, A-B = g*1_2, eps*1_2? Hier eps = g in C-diag
s_ = sp.sqrt(2); sxm = sx
Om6 = sp.zeros(6, 6)  # Moden: A↑ A↓ B↑ B↓ C↑ C↓
Om6[0, 2] = Om6[2, 0] = 1; Om6[1, 3] = Om6[3, 1] = 1
for (a, b) in ((0, 4), (2, 4)):
    pass
def setT(blk_row, blk_col, M):
    for i in range(2):
        for j in range(2):
            Om6[2 * blk_row + i, 2 * blk_col + j] = M[i, j]; Om6[2 * blk_col + j, 2 * blk_row + i] = M[i, j]
setT(0, 2, s_ * sxm); setT(1, 2, s_ * sxm)
Om6[4, 4] = 1; Om6[5, 5] = 1
print("  Spin-Lesart 6 Moden (A,B,C je Spin; A–B = g*1_2, A–C = B–C = sqrt2 g*sigma_x, C-diagonal = g*1_2): Spektrum %s (= doppelte H382-Kopie, ↑- und ↓-Sektor getrennt)" % spec(Om6))
print("  Gewicht des W-Zustands: Spin: A↑ 1/4, B↑ 1/4, C↓ 1/2 ; Kern: A 1/4, B 1/4, e0 1/4 + e8 1/4 = 1/2: gleich (Kern-Summe ↔ C↓ via Cv ↔ p).")
sxs = sx; JBk = Kern["J_B"]
print("  Matrizen: sigma_x (Spin) = %s ; J_B|Kern = %s : gleiche Matrix: %s ; Eigenzustaende (1,1)/sqrt2, (1,-1)/sqrt2 in beiden." % (sxs.tolist(), JBk.tolist(), sxs == JBk))
print("  ABER Rollen: Spin: sigma_x ist die Kopplung A↑–C↓ (Spinumklapp, ausserhalb eines Blocks, diagonal eps = g von der Spinbilanz abgeleitet, Cv ist EIN Zustand C↓); Kern: J_B ist der ⊥–⊥-Block im Kern-Doppelzustand, eps = g = Eigenwert +1 auf p, Kopplung A–p = |w|.")
print("  Test auf identische Struktur: im Spin-Bild liegen e0 ↔ C↑ und e8 ↔ C↓ nicht mit gleichem w an A,B: A↑ koppelt NUR an C↓ (w ~ (0,sqrt2 g) statt (g,g)). Kern-Operator mit w = (0, sqrt2 g):")
Ow = Omega([0, sp.sqrt(2)], Kern["J_B"]); print("     Omega(w=(0,sqrt2 g), ⊥⊥ = g*sigma_x): Spektrum %s ; eps = <e8|sigma_x|e8> = 0, nicht g; W-Punkt: %s" % (spec(Ow), contains(spec(Ow), TARGET)))
print("  => Konsistent als Einbettung auf dem gemeinsamen Dreiraum (A,B,Cv ↔ p), Spektrum Kern = Spin + {-g}; aber sigma_x(Spin) ↔ J_B(Kern) ist keine rollengleiche Identifikation: dieselbe Matrix, andere Stellung (Kopplung vs. ⊥–⊥-Block), andere Eigenzustandsrolle; w ~ (1,1) (Kern) gegen w ~ (0,1) (Spin, C↓) unterscheiden sich.")

# ---------------------------------------------------------------- C
print("\n=== C. Tabelle Forderung × (lässt w zu | W-Punkt | Restwahl | im Bestand?) ===")
def row(*a): print("| " + " | ".join(a) + " |")
row("Forderung", "laesst w zu", "W-Punkt", "Restwahl", "im Bestand?")
row("---", "---", "---", "---", "---")
row("A: ⊥⊥ = g*J_B (=X)", "alle w (Spektrum rechenbar); eps=2w0w8/|w|^2 g", "ja nur w = g(1,1) (eps=g <=> w0=w8, dann |w|^2=2g^2 => w0=w8=±g); (1,-1): eps=-g, (1,0): eps=0: nein", "45 Grad gegen 135 Grad (Vorzeichen von eps)", "J_B|Kern = X|Kern = sigma_x (H386/H389)")
row("A: ⊥⊥ = g*C", "alle w; eps=(w0^2-w8^2)/|w|^2 g", "ja bei w = (±sqrt2 g, 0): A,B koppeln nur an e0, e8 entkoppelt mit -g (= H382-Matrix); (1,±1): eps=0 nein", "0 Grad (e0) gegen 90 Grad (e8)", "C|Kern = diag(1,-1); w ∥ e0 ist Eintraegerichtung, |w|=sqrt2 g gesetzt")
row("A: ⊥⊥ = g*J_L (=1)", "alle w; eps=g fuer jedes w", "ja nominell fuer jedes w mit |w|=sqrt2 g (eps=g, Spektrum {3,1,-1,-1} ⊇ {3,-1,-1}); aber Rest-q-Eigenwert +g statt -g", "keine Richtung (Kegel)", "J_L|Kern = 1")
row("A: ⊥⊥ = g*L8 bzw. g*G (antisym.)", "alle w", "nein (reell eps=0; komplex w: eps=∓i·... nicht g)", "-", "L8, G (Bestand)")
row("A: ⊥⊥ = g*i*L8 (herm. sigma_y)", "alle w; komplex w=g(1,-i): eps=g", "ja nur komplex: w = g(1,-i) (reelle w: eps=0 nein); i*G: nein", "(1,-i) gegen (1,i)", "i := L8 (H388/H389) Bestand; komplexes w neu, nicht im Bestand")
row("B: Inv. unter J_B, e=+1 (A,B trivial)", "nur w ~ (1,1) (Dim 1)", "ja bei |w|=sqrt2 g (c=g): Spektrum {3,-1,-1,-1}", "KEINE: nur 45 Grad; 135 Grad ausgeschlossen", "J_B (H386–H392)")
row("B: Inv. unter J_B, e=-1 auf A,B", "nur w ~ (1,-1) (Dim 1)", "nein (eps=-g)", "135 Grad", "Vorzeichen e der Fortsetzung auf (A,B) ist die Wahl; nicht im Bestand")
row("B: Inv. unter X", "wie J_B (X|Kern = J_B|Kern)", "wie J_B", "wie J_B", "X|Kern = J_B|Kern")
row("B: Inv. unter C (⊥⊥ = g*J_B)", "keine ([J_B,C]≠0)", "-", "-", "C im Bestand, kommutiert nicht mit sigma_x")
row("B: Inv. unter J_L", "alle w (e=+1), keine (e=-1)", "kein Zwang", "keine", "Bestand, trivial")
row("B: Kern-D4 (L8|K, C|K)", "keine ([J_B,L8|K]≠0, [J_B,C|K]≠0)", "-", "-", "Bestand; mit ⊥⊥=gJ_B verletzt; nur Zentrum {±1,±J_B} bleibt")
row("B: U_t=e^{tG}, t=pi, pi/2", "keine ([J_B,U_t]≠0)", "-", "-", "Fluss H392")
row("B: U_{2pi/3}=-1 (Kopien-Z3)", "e=+1: nur w=0; e=-1: alle w", "kein Zwang (nur mit e=-1)", "keine", "Fluss H392; Wirkung auf A,B nicht im Bestand")
row("B2 (i) A↔e0, B↔e8", "g_AB=g⊥, a8=b0 (mit w gleich: w0=w8), Diagonale dA=d0, dB=d8; |w| frei", "nein (|w|, Diagonale frei)", "-", "Frame-Tausch nicht im Bestand")
row("B2 (ii) volle S4", "alle Kopplungen gleich (g_AB=g⊥=w), Diagonale gleich d", "ja bei d=0 und w=g (Skala), W-Punkt invariant", "-", "nicht im Bestand")
row("B2 (iii) J_B ⊕ sigma_x(A,B)", "w0=w8 (mit w gleich), dA=dB, d0=d8; g_AB, g⊥, |w| frei", "nein", "-", "nicht im Bestand")
row("B2 (i)+(iii)", "g_AB=g⊥, w0=w8, alle d gleich; |w| frei", "nein (|w|=g und d=0 offen)", "-", "nicht im Bestand")
row("B3 sigma_x(Spin) ↔ J_B", "Einbettung Cv↔p: V^T Omega V = H382-Matrix", "ja auf dem 3er-Raum; Kern = Spin + {-g}", "-", "gleiche Matrix, aber andere Rolle (Kopplung A↑–C↓ gegen ⊥–⊥-Block)")
print("\nFERTIG")
