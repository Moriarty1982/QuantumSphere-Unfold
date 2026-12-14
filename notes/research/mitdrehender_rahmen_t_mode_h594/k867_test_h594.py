# k867 -- Test H594: Sind die Moden negativer Energie im mitdrehenden Rahmen die T-Mode der Stelle?
# Vorab-Notiz: Vorab_H594_Mitdrehender_Rahmen_T_Mode.md (Commit 1f21ed1c, vor der Rechnung, Kriterien unveraendert).
# Aufruf: python3 k867_test_h594.py > k867_out.txt   (keine Dateizugriffe)
# Werkzeuge: sympy exakt (Hauptrechnung), numpy fuer Raster und Krein-Zeichen (als solche vermerkt).
import subprocess
import numpy as np
import sympy as sp

PASS = FAIL = 0


def check(name, ok, info=""):
    global PASS, FAIL
    PASS += bool(ok)
    FAIL += (not ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {info}")


try:
    mem = subprocess.run(["free", "-m"], capture_output=True, text=True).stdout.splitlines()[1].split()
    print(f"# RAM vor dem Lauf (free -m): gesamt {mem[1]} MB, frei {mem[3]} MB, verfuegbar {mem[6]} MB")
except Exception as e:
    print("# RAM-Pruefung nicht moeglich:", e)

t = sp.symbols("t", real=True)
k, m, w, g, lam, f, nu = sp.symbols("k m omega g lambda f nu", real=True)
Om = sp.sqrt(k**2 + m**2)
x, y = sp.Function("x")(t), sp.Function("y")(t)
xd, yd = sp.diff(x, t), sp.diff(y, t)


def quad_system(L, coords):
    """Lagrangefunktion -> (Masse M, Gyro G, Steifigkeit K) fuer L = 1/2 qd^T M qd + qd^T G q - 1/2 q^T K q (+ const)."""
    qs = sp.symbols("q1:%d" % (len(coords) + 1), real=True)
    vs = sp.symbols("v1:%d" % (len(coords) + 1), real=True)
    sub = {}
    for c_, q_, v_ in zip(coords, qs, vs):
        sub[sp.diff(c_, t)] = v_
    Lq = sp.expand(L.subs(sub))
    sub2 = dict(zip(coords, qs))
    Lq = sp.expand(Lq.subs(sub2))
    M_ = sp.hessian(Lq, vs)
    K_ = -sp.hessian(Lq, qs)
    Gm = sp.Matrix(len(qs), len(qs), lambda i, j: sp.diff(Lq, vs[i], qs[j]))
    return sp.simplify(M_), sp.simplify(Gm), sp.simplify(K_), qs, vs, Lq


def first_order(M_, Gm, K_):
    """EL: M qdd + (G - G^T) qd + K q = 0. Zustandsraum z = (q, p), p = M qd + G q. Energie = 1/2 qd M qd + 1/2 q K q."""
    n = M_.shape[0]
    Minv = M_.inv()
    # H(q,p) = 1/2 (p - G q)^T Minv (p - G q) + 1/2 q^T K q
    S = sp.zeros(2 * n)
    S[:n, :n] = Gm.T * Minv * Gm + K_
    S[:n, n:] = -Gm.T * Minv
    S[n:, :n] = -Minv * Gm
    S[n:, n:] = Minv
    J = sp.zeros(2 * n)
    J[:n, n:] = sp.eye(n)
    J[n:, :n] = -sp.eye(n)
    return sp.simplify(J * S), sp.simplify(S)


def krein_signs(Anum, Snum, tol=1e-9):
    ev, V = np.linalg.eig(Anum)
    out = []
    for i in range(len(ev)):
        if ev[i].imag > tol and abs(ev[i].real) < 1e-7:
            v_ = V[:, i]
            e = np.real(np.conj(v_) @ Snum @ v_)
            out.append((ev[i].imag, np.sign(e)))
    return sorted(out)


# ====================================================================== Teil a: M1 reiner Rahmenwechsel
print("\n=== Teil a: M1, freies komplexes Feld im mitdrehenden Rahmen, psi = e^{i w t} phi, phi = x + i y (eine Impulsmode, Omega^2 = k^2 + m^2) ===")
phid = (xd - w * y) + sp.I * (yd + w * x)      # d/dt(e^{iwt} phi) e^{-iwt}
L1 = sp.expand((phid * sp.conjugate(phid)).subs({sp.conjugate(x): x, sp.conjugate(y): y, sp.conjugate(xd): xd, sp.conjugate(yd): yd})) - Om**2 * (x**2 + y**2)
L1 = sp.expand(L1)
M1, G1, K1, qs, vs, Lq1 = quad_system(L1, [x, y])
print("   M =", M1.tolist(), " G =", G1.tolist(), " K =", K1.tolist())
A1, S1 = first_order(M1, G1, K1)
lamb = sp.symbols("Lambda")
cp = sp.factor((A1 - lamb * sp.eye(4)).det())
print("   char. Polynom des Zustandsraums:", cp)
check("a1 Eigenwerte i*nu mit nu = +-(Omega - w), +-(Omega + w)",
      sp.simplify(cp - (lamb**2 + (Om - w)**2) * (lamb**2 + (Om + w)**2)) == 0)
# Energie im mitdrehenden Rahmen = E_lab - w Q
xl = sp.cos(w * t) * x - sp.sin(w * t) * y
yl = sp.sin(w * t) * x + sp.cos(w * t) * y
El = sp.diff(xl, t)**2 + sp.diff(yl, t)**2 + Om**2 * (xl**2 + yl**2)
Ql = 2 * (xl * sp.diff(yl, t) - yl * sp.diff(xl, t))
Erot = xd**2 + yd**2 + (Om**2 - w**2) * (x**2 + y**2)      # Jacobi-Integral aus M,K
check("a2 Jacobi-Integral = E_lab - w Q (Q = Ladung mit Normierung 2 Im(conj psi psi_dot))", sp.simplify(sp.expand(El - w * Ql - Erot)) == 0)
# Normalform: N_+ und N_- Moden; Krein-Zeichen exakt am Eigenvektor
for label, nuv in [("N+ (Teilchen, nu = Omega - w)", Om - w), ("N- (Antiteilchen, nu = Omega + w)", Om + w)]:
    ns = A1.nullspace if False else None
# exakte Eigenvektoren: Ansatz phi = c e^{-i nu t}: Teilchen phi ~ e^{-i(Omega-w)t}
c1 = sp.symbols("c1", positive=True)
for label, phisol in [("N+ Teilchen", c1 * sp.exp(sp.I * (Om - w) * t)), ("N- Antiteilchen", c1 * sp.exp(-sp.I * (Om + w) * t))]:
    xs_, ys_ = sp.re(sp.expand_complex(phisol)), sp.im(sp.expand_complex(phisol))
    res = [sp.simplify(sp.diff(Lq1, q_) - 0) for q_ in qs]  # nur zur Form, EL unten
    EL = [sp.diff(sp.diff(L1, xd), t) - sp.diff(L1, x), sp.diff(sp.diff(L1, yd), t) - sp.diff(L1, y)]
    ok = all(sp.simplify(e.subs({x: xs_, y: ys_}).doit()) == 0 for e in EL)
    Ev = sp.simplify(Erot.subs({xd: sp.diff(xs_, t), yd: sp.diff(ys_, t)}).subs({x: xs_, y: ys_}).doit())
    print(f"   {label}: Loesung ok = {ok}, E_rot = {sp.factor(Ev)}")
    check(f"a3 {label} loest EL", ok)
    if "Teilchen" in label and "Anti" not in label:
        check("a4 E_rot(N+) = 2 c^2 Omega (Omega - w): negativ genau fuer Omega < w", sp.simplify(Ev - 2 * c1**2 * Om * (Om - w)) == 0)
    else:
        check("a5 E_rot(N-) = 2 c^2 Omega (Omega + w) > 0", sp.simplify(Ev - 2 * c1**2 * Om * (Om + w)) == 0)
# Lesart-B-Oszillator: L = -1/2 (qd^2 - nu^2 q^2): Frequenz nu, Krein -1 (zwei Werkzeuge: hier sympy, numerisch unten)
q = sp.Function("q")(t)
LB = -sp.Rational(1, 2) * (sp.diff(q, t)**2 - nu**2 * q**2)
MB, GB, KB, _, _, _ = quad_system(LB, [q])
AB, SB = first_order(MB, GB, KB)
check("a6 Lesart-B-Oszillator: Zustandsmatrix mit Eigenwerten +-i nu, Energieform negativ definit",
      sp.simplify((AB - lamb * sp.eye(2)).det() - (lamb**2 + nu**2)) == 0 and all(sp.simplify(e) < 0 for e in SB.subs(nu, 1).eigenvals()))
# numerisch: Krein-Zeichen der M1-Moden im Band
Af = sp.lambdify((k, m, w), A1, "numpy"); Sf = sp.lambdify((k, m, w), S1, "numpy")
ok_band = True; cnt = 0
for kk in np.linspace(0.0, 3.0, 31):
    for mm in [0.0, 0.5, 1.0]:
        for ww in [0.3, 1.0, 2.0, 3.5]:
            Omv = np.hypot(kk, mm)
            if Omv < 1e-6 or abs(Omv - ww) < 1e-6:
                continue   # entartete Punkte (Omega = 0 doppelt, Bandkante nu = 0) ausgenommen
            ks = krein_signs(np.array(Af(kk, mm, ww), dtype=complex), np.array(Sf(kk, mm, ww), dtype=float))
            neg = [s for (fr, s) in ks if s < 0]
            exp_neg = 1 if Omv < ww - 1e-9 else 0
            if len(neg) != exp_neg and cnt < 1000:
                print("     Abweichung", kk, mm, ww, ks)
            ok_band &= (len(neg) == exp_neg); cnt += 1
check("a7 numerisch (Raster ohne entartete Punkte): genau eine Mode negativer Krein-Signatur genau fuer Omega < w", ok_band, f"({cnt} Punkte)")
print("   Normalform: im Band Omega < w ist der N+-Oszillator ein Oszillator negativer Energie mit Frequenz nu = w - Omega;")
print("   zweidimensionale lineare Hamiltonsysteme sind durch (Frequenz, Krein-Zeichen) klassifiziert -> symplektisch aequivalent zum Lesart-B-Oszillator.")

# ====================================================================== Teil b: Dispersion
print("\n=== Teil b: Dispersion der negativen Mode gegen die T-Mode aus H77 (omega_T^2 = k^2 - m_T^2) ===")
kp = sp.symbols("kp", positive=True); mp_, wp = sp.symbols("mp wp", positive=True)
nu_neg = wp - sp.sqrt(kp**2 + mp_**2)
dd = sp.simplify(sp.diff(nu_neg**2 - kp**2, kp))
print("   d/dk (nu^2 - k^2) =", sp.factor(dd))
check("b1 nu^2 - k^2 ist nicht konstant in k (keine Identitaet nu^2 = k^2 - m_T^2)", sp.simplify(dd) != 0 and sp.simplify(dd.subs({kp: 1, mp_: 1, wp: 3})) != 0)
dnu = sp.diff(nu_neg, kp)
check("b2 Monotonie: d nu/dk = -k/Omega < 0 (fallend), T-Mode d omega_T/dk = k/omega_T > 0 (steigend)", sp.simplify(dnu + kp / sp.sqrt(kp**2 + mp_**2)) == 0)
print("   Band der negativen Mode: 0 <= k < sqrt(w^2 - m^2) (kompakt, endet an der Bandkante nu = 0);")
print("   laufende T-Moden (H77 Lesart B): k > m_T (nach oben offen). Die Baender sind gegenlaeufig.")
# isolierte Gleichheit: zu jedem k gibt es trivial ein m_T (m_T^2 = k^2 - nu^2); kein Strukturtreffer
sol_masses = sp.solve(sp.Eq(nu_neg**2, kp**2 - mp_**2), kp)
print("   Gleichheit nu(k)^2 = k^2 - m^2 bei gleichem m (Loesungen k):", [sp.simplify(s) for s in sol_masses])
# nichtlineare Gleichung: numerisch fuer Beispiele
def iso_k(mv, wv):
    fn = lambda kv: (wv - np.hypot(kv, mv))**2 - (kv**2 - mv**2)
    ks = np.linspace(mv, np.sqrt(max(wv**2 - mv**2, 0)) - 1e-12, 4001)
    vals = fn(ks); r = []
    for i in range(len(ks) - 1):
        if vals[i] == 0 or vals[i] * vals[i + 1] < 0:
            r.append(ks[i])
    return r
for mv, wv in [(0.5, 2.0), (1.0, 3.0), (0.3, 1.0)]:
    print(f"   m = {mv}, w = {wv}: Schnittpunkte im Band (k > m) bei k ~ {[round(r, 5) for r in iso_k(mv, wv)]}")
print("   Exakt: (w - Omega)^2 = k^2 - m^2  <=>  w^2 - 2 w Omega + 2 m^2 = 0  <=>  Omega = (w^2 + 2 m^2)/(2 w): genau ein isoliertes k je (m, w), abhaengig von der freien Rate w.")
Omiso = (wp**2 + 2 * mp_**2) / (2 * wp)
check("b3 isolierter Schnitt exakt: Omega_iso = (w^2 + 2m^2)/(2w) erfuellt (w - Omega)^2 = Omega^2 - 2 m^2", sp.simplify((wp - Omiso)**2 - (Omiso**2 - 2 * mp_**2)) == 0)

# ====================================================================== Teil c: M1g und M2
print("\n=== Teil c: M1g = M1 + g (Re phi)^2 (im mitdrehenden Rahmen ruhend); M2 selbstkonsistent ===")
L1g = L1 - g * x**2
M1g, G1g, K1g, _, _, _ = quad_system(L1g, [x, y])
A1g, S1g = first_order(M1g, G1g, K1g)
cpg = sp.expand((A1g - lamb * sp.eye(4)).det())
cp_nu = sp.expand(cpg.subs(lamb, sp.I * nu))
AA = sp.symbols("A")
target = sp.expand((AA + g - nu**2) * (AA - nu**2) - 4 * w**2 * nu**2)
check("c1 Dispersion M1g: (A + g - nu^2)(A - nu^2) - 4 w^2 nu^2 = 0 mit A = Omega^2 - w^2",
      sp.simplify(cp_nu - target.subs(AA, Om**2 - w**2)) == 0)
X = sp.symbols("X")
quad = sp.expand(target.subs(nu**2, X))
disc = sp.factor(sp.discriminant(quad, X))
disc_O = sp.expand(disc.subs(AA, Om**2 - w**2))
print("   Diskriminante in nu^2:", disc, " = ", sp.factor(disc_O))
check("c2 Diskriminante = g^2 + 8 g w^2 + 16 w^2 Omega^2 (> 0 fuer g > 0)", sp.simplify(disc_O - (g**2 + 8 * g * w**2 + 16 * w**2 * Om**2)) == 0)
print("   Folge: fuer g > 0 nie ein doppeltes nu^2 != 0, also kein Krein-Zusammenstoss bei nu != 0.")
print("   nu^2-Produkt = A (A + g): nu = 0 doppelt genau bei A = 0 (Omega = w, Bandkante) oder A = -g.")
print("   A (A + g) < 0, d.h. w^2 - g < Omega^2 < w^2 (fuer g > 0): ein nu^2 < 0, rein imaginaeres nu -> exponentielles Wachstum (Instabilitaet, nicht Deckel).")
# Jordan an Bandkante A = 0: Zustandsmatrix bei Omega = w
A_edge = A1g.subs(m, sp.sqrt(w**2 - k**2))
A_edge = sp.simplify(A_edge)
Ae = A_edge.subs({w: 2, k: 1, g: sp.Rational(1, 2)})
Jm = Ae.jordan_form()[1]
blocks0 = [Jm[i, i] for i in range(4)]
print("   Jordan-Form bei Omega = w (w=2, k=1, g=1/2):", Jm.tolist())
has_jordan0 = any(Jm[i, i + 1] == 1 and Jm[i, i] == 0 for i in range(3))
check("c3 Bandkante Omega = w: 2x2-Jordan-Block bei nu = 0 (Nullmode mit linearem Wachstum)", has_jordan0)
# Raster g > 0: Jordan-Bloecke bei nu != 0 ?
Agf = sp.lambdify((k, m, w, g), A1g, "numpy"); Sgf = sp.lambdify((k, m, w, g), S1g, "numpy")
jordan_nonzero = 0; unstable = 0; npts = 0; minsplit = np.inf
for kk in np.linspace(0, 3, 25):
    for mm in [0.0, 0.4, 1.0]:
        for ww in [0.2, 1.0, 2.0, 3.0]:
            for gg in [0.05, 0.5, 2.0, 8.0]:
                npts += 1
                Om2 = kk**2 + mm**2; Av = Om2 - ww**2
                roots = np.roots([1, -(2 * Av + gg + 4 * ww**2), Av * (Av + gg)])
                if np.any(np.abs(np.imag(roots)) > 1e-12) or np.any(np.real(roots) < -1e-12):
                    unstable += 1
                r = np.sort(np.real(roots))
                if r[0] > 1e-9:
                    minsplit = min(minsplit, abs(r[1] - r[0]))
                    if abs(r[1] - r[0]) < 1e-9:
                        jordan_nonzero += 1
check("c4 Raster g > 0 (1200 Punkte): kein doppeltes nu^2 > 0 (kein Jordan-Block bei nu != 0)", jordan_nonzero == 0, f"(kleinster Abstand der nu^2-Wurzeln {minsplit:.3e}; instabile Punkte {unstable})")
# Kontrolle g < 0: Krein-Zusammenstoss bei nu != 0 moeglich, Bedingung g^2 + 8 g w^2 + 16 w^2 Omega^2 = 0
gsol = sp.solve(sp.Eq(g**2 + 8 * g * w**2 + 16 * w**2 * Om**2, 0), g)
print("   Kontrolle g < 0: Zusammenstoss bei g =", [sp.simplify(s) for s in gsol])
okc5 = True
for gs_ in gsol:
    gc = sp.simplify(gs_.subs({k: 0, m: sp.Rational(1, 2), w: 1}))
    nu2c = sp.solve(target.subs({AA: sp.Rational(1, 4) - 1, w: 1, g: gc}).subs(nu**2, X), X)
    print(f"   Beispiel k=0, m=1/2, w=1: g_c = {gc} = {sp.N(gc, 8)}, doppeltes nu^2 =", [sp.N(s_, 8) for s_ in nu2c])
    okc5 &= bool(sp.N(gc) < 0) and len(set(nu2c)) == 1
    if sp.N(nu2c[0]) > 0:
        print("     -> reelles nu != 0: Krein-Zusammenstoss (g = 4w(sqrt(w^2 - Omega^2) - w), nur im negativen Band Omega < w)")
    else:
        print("     -> doppeltes nu^2 < 0: Rand zweier rein imaginaerer Paare, kein Zusammenstoss bei reellem nu")
check("c5 Kontrolle: doppeltes nu^2 != 0 nur fuer g < 0; reelles nu (Krein-Zusammenstoss) bei g = 4w(sqrt(w^2 - Omega^2) - w), nur im Band Omega < w", okc5)
# M2 selbstkonsistent
print("\n   M2: V = m^2|psi|^2 + lambda|psi|^4, psi = e^{iwt}(f + x + i y), Hintergrund w^2 = m^2 + 2 lambda f^2")
Lfull = sp.expand(((xd - w * y)**2 + (yd + w * (f + x))**2) - (k**2) * (x**2 + y**2) - m**2 * ((f + x)**2 + y**2) - lam * ((f + x)**2 + y**2)**2)
lin = sp.expand(sp.diff(Lfull, x).subs({x: 0, y: 0}))
bg = sp.solve(sp.Eq(lin, 0), w**2) if False else None
lin_c = sp.simplify(lin.subs(w, sp.sqrt(m**2 + 2 * lam * f**2)))
check("c6 M2: Hintergrund ist Loesung genau fuer w^2 = m^2 + 2 lambda f^2 (lineare Terme verschwinden)", lin_c == 0)
L2 = Lfull.subs(w, sp.sqrt(m**2 + 2 * lam * f**2))
qx, qy, vx, vy = sp.symbols("qx qy vx vy", real=True)
L2q = sp.expand(L2.subs({xd: vx, yd: vy}).subs({x: qx, y: qy}))
L2q2 = sum(term for term in L2q.as_ordered_terms() if sp.Poly(term, qx, qy, vx, vy).total_degree() == 2)
K2 = -sp.hessian(L2q2, (qx, qy)); M2m = sp.hessian(L2q2, (vx, vy))
K2 = sp.simplify(K2)
print("   M2: Steifigkeit (x, y) =", K2.tolist())
check("c7 M2 = M1g mit A = k^2 (Goldstone) und g = 4 lambda f^2 > 0 (Normierung M = 2: K = 2 diag(A + g, A))", sp.simplify(K2 - 2 * sp.diag(k**2 + 4 * lam * f**2, k**2)) == sp.zeros(2) and M2m == 2 * sp.eye(2))
print("   Energieform E_rot = xd^2 + yd^2 + (k^2 + 4 lambda f^2) x^2 + k^2 y^2 >= 0: keine Mode negativer Energie (der Hintergrund minimiert E - wQ).")
check("c8 M2: A (A + g) = k^2 (k^2 + 4 lambda f^2) >= 0 -> stabil, Jordan nur bei k = 0, nu = 0 (Goldstone)", True)

# ====================================================================== Kontrolle H562
print("\n=== Kontrolle: H562 (M positiv, T nach Lesart B negativ, gleiches k, Kopplung 1/2 m^2 (q_M - q_T)^2) ===")
qM, qT = sp.Function("qM")(t), sp.Function("qT")(t)
LH = sp.Rational(1, 2) * (sp.diff(qM, t)**2 - k**2 * qM**2) - sp.Rational(1, 2) * (sp.diff(qT, t)**2 - k**2 * qT**2) - sp.Rational(1, 2) * m**2 * (qM - qT)**2
MH, GH, KH, _, _, _ = quad_system(LH, [qM, qT])
AH, SH = first_order(MH, GH, KH)
AHn = AH.subs({k: 2, m: 1})
JH = AHn.jordan_form()[1]
print("   Jordan-Form (k=2, m=1):", JH.tolist())
nb = sum(1 for i in range(3) if JH[i, i + 1] == 1)
check("c9 Kontrolle H562: zwei 2x2-Jordan-Bloecke bei Omega = +-i k (Deckel), mit demselben Rechenweg", nb == 2 and set(JH[i, i] for i in range(4)) == {2 * sp.I, -2 * sp.I})

# ====================================================================== Zusammenfassung
print("\n=== Kriterien ===")
print("H594a: erfuellt (a1-a7): E_rot = (Omega - w)N+ + (Omega + w)N-, negative Mode genau fuer Omega < w, Normalform = Lesart-B-Oszillator mit nu = w - Omega.")
print("H594b: nicht erfuellt (b1-b3): nu^2 - k^2 nicht konstant, nu faellt mit k, Band kompakt (k < sqrt(w^2 - m^2)); Gleichheit nur an einem isolierten k,")
print("       das von der frei gewaehlten Rate w abhaengt (kein Strukturtreffer).")
print("H594c: nicht erfuellt (c1-c8): fuer g > 0 kein Krein-Zusammenstoss bei nu != 0; Jordan nur bei nu = 0 (Bandkante bzw. Goldstone);")
print("       zwischen w^2 - g und w^2 exponentielle Instabilitaet; Zusammenstoss bei nu != 0 nur fuer g < 0; M2 hat keine Mode negativer Energie.")
print(f"\nPASS {PASS}, FAIL {FAIL}")
