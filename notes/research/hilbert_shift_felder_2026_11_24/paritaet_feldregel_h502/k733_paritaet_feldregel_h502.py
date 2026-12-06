"""k733 (Test H502): Folgt aus der Feldregel (J_B), dass die Kopplung der Kopien an die Massenmatrix unter der Zeitumkehr ungerade ist?
Rechenteil K0-K4 gemaess Vorab_H502.md, OHNE Urteil.
Aufruf aus diesem Ordner: python3 k733_paritaet_feldregel_h502.py > k733_out.txt 2> k733_err.txt
Bausteine (relative Pfade):
  - k732 (gsym_ausschluss_h501): der Aufbau-Teil vor dem Abschnitt K0 wird unveraendert ausgefuehrt (Ausgabe unterdrueckt): Kopplungen S, T, C
    (LBAS, EXc), Ortsgruppe G_s, act, Zuordnung Z01, Kopien-S3 (Sc, Rr), ocopies, do_exact.
  - k728 (z2_volle_matrix_h497): Sedenionen, L8, C, J_B = L8.C von Hand neu aufgebaut (nur Algebra-Seite, K0).
  - k525_modell (ueber k732): E1, E2, Cmat, Parameter phi.
sympy: exakte Rechnung (K0 J_B, K1, K2); numpy: Zahlen (K3, K4, Gegenpruefung der Dimensionen per SVD).
"""
import io, os, sys, math, itertools, contextlib
import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
K732 = os.path.join(HERE, "..", "gsym_ausschluss_h501", "k732_gsym_ausschluss_h501.py")
_src = open(K732, encoding="utf-8").read()
_cut = _src.index("# ================================================================== K0")
NS = {"__file__": os.path.abspath(K732), "__name__": "k732_aufbau"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(_src[:_cut], K732, "exec"), NS)
g_ = NS.get
km, LBAS, Lval, EXc, G_s, act = NS["km"], NS["LBAS"], NS["Lval"], NS["EXc"], NS["G_s"], NS["act"]
Dd, Sc, Rr, Dsp, pinvD, ocopies, do_exact = NS["Dd"], NS["Sc"], NS["Rr"], NS["Dsp"], NS["pinvD"], NS["ocopies"], NS["do_exact"]
pairs, Z01 = NS["pairs"], NS["Z"]
(gt01, Kt01, _), (gs01, Ks01, _) = pairs[Z01]
HS, nrm, PHI = NS["HS"], NS["nrm"], NS["PHI"]
deg, rad = np.degrees, np.radians
np.set_printoptions(linewidth=200, precision=6, suppress=False)
def banner(s): print("\n" + "=" * 118 + "\n" + s + "\n" + "=" * 118, flush=True)
print("=" * 118); print("H502 (k733)  Folgt die K-Paritaet der Kopplung aus der Feldregel J_B?  K0-K4 (Rechenteil, ohne Urteil)"); print("=" * 118)

LN = LBAS                                   # {"S": (L(e1), L(e2)), ...} in ON-Koordinaten u = Dd^T o, ||L(e_k)|| = 2
ZN = ("S", "T", "C")
uvec = lambda o: Dd.T @ o                   # ON-Koordinaten des Dubletts (o auf Sigma = 0)
S2n, S6n = 1 / math.sqrt(2), 1 / math.sqrt(6)

# ------------------------------------------------------------------ Wirkungen A auf M (antilinear: K und (g,K); zusaetzlich linear zum Vergleich)
perms = []
for p in itertools.permutations(range(3)):
    gm = np.zeros((3, 3)); [gm.__setitem__((p[i], i), 1) for i in range(3)]
    perms.append((p, gm))
def perm_name(p):  # Zyklenschreibweise der Permutation i -> p[i]
    return {(0, 1, 2): "1", (1, 2, 0): "(012)", (2, 0, 1): "(021)", (1, 0, 2): "(01)", (0, 2, 1): "(12)", (2, 1, 0): "(02)"}[p]
ACTS_PERM = [("K", np.eye(3), True)] + [(f"({perm_name(p)},K)", gm, True) for p, gm in perms if p != (0, 1, 2)]       # unsignierte Permutationen
ACTS_PERM_LIN = [(f"({perm_name(p)})", gm, False) for p, gm in perms]
# Ortsgruppe aus k732 (signierte Permutationen mit act(T) in der Familie); antilineare Elemente
ACTS_Z = [(f"Z[{i}]{np.round(gm).astype(int).tolist()}K", gm, True) for i, (gm, K_) in enumerate(G_s) if K_]
ACTS_Z_LIN = [(f"Z[{i}]{np.round(gm).astype(int).tolist()}", gm, False) for i, (gm, K_) in enumerate(G_s) if not K_]
def a_apply(A, M): return act(A[1], A[2], M)

# ================================================================== K0
banner("K0  Kontrolle: S, T, C und K-Paritaeten (H501); J_B u(theta,n) = u(-theta - pi/2, n) (H497)")
Dl = rad(1.0)
dob = ocopies(math.pi / 6 - PHI) - ocopies(math.pi / 6)
print(f"  ||do_exact - Delta o|| (Delta o = o(pi/6 - phi) - o(pi/6), o_k(d) = cos(d + 2 pi k/3)) = {np.abs(dob - do_exact).max():.1e};  u(Delta o) = {uvec(do_exact)}")
print(f"  P0: ||(2/3) L_S(Delta o) - P0(km)|| = {nrm((2/3)*Lval(LN['S'], uvec(do_exact)) - km.P0['phi']*0 - NS['P1']):.2e}   (P1 = kappa (cos a E1 + sin a E2) aus k732)")
print(f"  ||L_Z(e_k)|| (Soll 2): " + ", ".join(f"{z}: {[round(nrm(x),12) for x in LN[z]]}" for z in ZN))
par = {}
for z in ZN:
    res = [min(nrm(np.conj(LN[z][j]) - s * LN[z][j]) for s in (1, -1)) for j in range(2)]
    s_ = [1 if nrm(np.conj(LN[z][j]) - LN[z][j]) < 1e-12 else -1 for j in range(2)]
    par[z] = s_[0]
    print(f"  K-Paritaet {z}: conj(L_{z}(u)) = {s_[0]:+d} L_{z}(u); Reste (e1, e2): {res[0]:.1e}, {res[1]:.1e}   (H501: S ungerade, T und C gerade)")
# Sedenionen (wie k728)
N16 = 16
def conj_i(x): y = -x.copy(); y[0] = x[0]; return y
def mul_i(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_i(a, c) - mul_i(conj_i(d), b), mul_i(d, a) + mul_i(b, conj_i(c))])
EI = np.eye(N16, dtype=np.int64)
TAB = [[None] * N16 for _ in range(N16)]
for i in range(N16):
    for j in range(N16):
        v = mul_i(EI[i], EI[j]); k = int(np.argmax(abs(v))); assert abs(v[k]) == 1 and np.count_nonzero(v) == 1
        TAB[i][j] = (k, int(v[k]))
def smul(x, y):
    out = [0] * N16
    for i in range(N16):
        if x[i] == 0: continue
        for j in range(N16):
            if y[j] == 0: continue
            k, s = TAB[i][j]; out[k] = out[k] + s * x[i] * y[j]
    return out
def e_(i): v = [0] * N16; v[i] = 1; return v
def JB(v): return smul(e_(8), [v[i] if i < 8 else -v[i] for i in range(N16)])      # J_B = L8 . C
def u_sed(theta, n): return [sp.cos(theta) * n[i] for i in range(8)] + [sp.sin(theta) * n[i - 8] for i in range(8, 16)]
th = sp.Symbol("theta", real=True)
for nm_, nv in (("n = e3", e_(3)), ("n = e5", e_(5)), ("n = e1", e_(1))):
    lhs = JB(u_sed(th, nv)); rhs = u_sed(-th - sp.pi / 2, nv)
    rest = max(abs(sp.simplify(sp.expand_trig(a - b))) for a, b in zip(lhs, rhs))
    print(f"  J_B u(theta, {nm_}) - u(-theta - pi/2, {nm_}): exakter Rest (sympy, max-Norm) = {rest}")
jj = JB(JB(u_sed(th, e_(3)))); print(f"  J_B^2 u(theta, e3) - u(theta, e3): Rest {max(abs(sp.simplify(sp.expand_trig(a - b))) for a, b in zip(jj, u_sed(th, e_(3))))}")

# ================================================================== K1
banner("K1  Induzierte Abbildung J_K von J_B (Feldphase theta -> -theta - pi/2) auf dem Kopien-Dublett")
print("""  Lesart des Bestands (k731/k732): Kopien-Amplituden o_k(d) = cos(d + 2 pi k/3), k = 0,1,2 (Summe 0, Dublett).  d ist ENTWEDER die Feldphase theta selbst
  ('theta direkt', Versatz Delta o = o(pi/6 - phi) - o(pi/6)) ODER die Brannen-Phase delta = theta/2 (H247/H455: delta = theta/2; Massen r_k = 1 + w cos(delta + 2 pi k/3)).
  Ausserdem zeigt die Feldrechnung k728: Feld der Kopie k = u(theta_k, n_k), theta_k = 2 pi k/3 - delta (Orientierung -; H429: k -> -k ist nur Schreibweise), Ströme Y_c = u(2 pi c/3 + 2 delta, .).
  J_B wirkt auf jedes Feld einzeln: u(theta_k, n_k) -> u(-theta_k - pi/2, n_k), n_k bleibt.  Zwei Arten, das auf die Amplituden o_k = cos(Phase der Kopie k) zu uebertragen:
    'f' (feldweise, Index k bleibt):   o'_k = cos(-theta_k + a),  theta_k = d + 2 pi k/3   (a = -pi/2 fuer theta direkt, -pi/4 fuer delta = theta/2 mit Halbwinkel)
    's' (Parameter-Einsetzung):        o'_k = o_k(-d + a) = cos(-d + a + 2 pi k/3)         (wortlich 'ersetze theta -> -theta - pi/2' in der Formel o_k(theta))
  Unterschied: 'f' kehrt die Orientierung der Phasenfolge um (k bleibt, die Folge geht 'rueckwaerts'), das sieht cos allein nicht; 's' fuehrt dieselbe Umkehr als k -> -k aus.""")
Bk = sp.Matrix(3, 2, lambda k, j: sp.cos(2 * sp.pi * k / 3) if j == 0 else -sp.sin(2 * sp.pi * k / 3))
Bp = (Bk.T * Bk).inv() * Bk.T                                 # o(d) = Bk (cos d, sin d)^T ;  Bp = Pseudoinverse (Dublett-Ebene)
Dsp_s = sp.Matrix([[1, 1], [-1, 1], [0, -2]]); pinvDs = (Dsp_s.T * Dsp_s).inv() * Dsp_s.T
Scs, Rrs = sp.Matrix(Sc.astype(int).tolist()), sp.Matrix(Rr.astype(int).tolist())
Sw, Rw = pinvDs * Scs * Dsp_s, pinvDs * Rrs * Dsp_s          # Dublett-Wirkung der Kopien-S3 in w-Koordinaten (o_perp = Dsp w)
Won = sp.diag(1 / sp.sqrt(2), 1 / sp.sqrt(6))                 # w = Won u
def Msub(a): return sp.Matrix([[sp.cos(a), sp.sin(a)], [sp.sin(a), -sp.cos(a)]])
def Mfld(a): return sp.Matrix([[sp.cos(a), sp.sin(a)], [-sp.sin(a), sp.cos(a)]])
dsym = sp.Symbol("d", real=True)
def okf(d, a, kind, k):                 # o'_k als Funktion von d
    return sp.cos(-d + a + 2 * sp.pi * k / 3) if kind == "s" else sp.cos(-(d + 2 * sp.pi * k / 3) + a)
VARS = [("V1s", "theta direkt, Einsetzung", -sp.pi / 2, "s"), ("V1f", "theta direkt, feldweise", -sp.pi / 2, "f"),
        ("V2s", "Brannen delta=theta/2, Einsetzung (delta -> -delta - pi/4)", -sp.pi / 4, "s"), ("V2f", "Brannen delta=theta/2, feldweise (+45 Grad)", -sp.pi / 4, "f"),
        ("V4s", "reines theta -> -theta (C, H455), Einsetzung", sp.Integer(0), "s"), ("V4f", "reines theta -> -theta, feldweise", sp.Integer(0), "f")]
JW, JU = {}, {}
print(f"\n  {'Var':5s} {'Lesart':62s} | wohldefiniert (Rest o'(d) - J o(d), exakt) | J_K in ON-Koordinaten u (exakt)           | det | Eigenwerte | Ordnung | = S3-Element / Drehung?")
S3W = {"1": sp.eye(2), "S": Sw, "S2": Sw * Sw, "R": Rw, "RS": Rw * Sw, "RS2": Rw * Sw * Sw}
def ident(Jw):
    hits = []
    for nm, Mx in S3W.items():
        for sg in (1, -1):
            if sp.simplify(Jw - sg * Mx) == sp.zeros(2, 2): hits.append(("+" if sg > 0 else "-") + nm)
    return hits
def order_of(Jw):
    P_ = sp.eye(2)
    for n in range(1, 25):
        P_ = (P_ * Jw).applyfunc(sp.simplify)
        if P_ == sp.eye(2): return n
    return None
for nm, txt, a, kind in VARS:
    M = Msub(a) if kind == "s" else Mfld(a)
    J3 = (Bk * M * Bp).applyfunc(sp.simplify)
    o_new = sp.Matrix([okf(dsym, a, kind, k) for k in range(3)]); o_old = Bk * sp.Matrix([sp.cos(dsym), sp.sin(dsym)])
    rest = max(abs(sp.simplify(x)) for x in (o_new - J3 * o_old))
    Jw = (pinvDs * J3 * Dsp_s).applyfunc(sp.simplify); Ju = (Won.inv() * Jw * Won).applyfunc(sp.simplify)
    JW[nm], JU[nm] = Jw, Ju
    ev = sp.Matrix(Ju).eigenvals()
    Jn_ = np.array(Ju.evalf(30), float); ang_ = deg(math.atan2(Jn_[1, 0], Jn_[0, 0]))
    geo_ = (f"Drehung um {ang_:+.2f} Grad" if sp.simplify(Ju.det()) == 1 else f"Spiegelung, 2*Achsenwinkel = {ang_:+.2f} Grad (S3-Spiegelungen: 60, 180, -60 Grad)")
    print(f"      {nm}: {geo_}")
    print(f"  {nm:5s} {txt:62s} | {str(rest):6s}                                    | {str(Ju.tolist()):46s} | {sp.simplify(Ju.det())} | {[sp.simplify(x) for x in ev]} | {order_of(Jw)} | {ident(Jw)}")
print("""  Lesart der Tabelle: 'wohldefiniert' = 0 heisst: es gibt EINE feste lineare Abbildung J_K des Dubletts (Ebene Sigma o = 0) mit o'(d) = J_K o(d) fuer alle d (exakt, sympy trigsimp).
  Die Ebene wird von o(d) fuer alle d aufgespannt (Rang 2), also ist J_K durch die Wirkung auf die Kurve d -> o(d) eindeutig; es gibt keinen affinen Anteil (Rest 0).""")
# numerische affine Gegenprobe
rng = np.random.default_rng(3)
ds = rng.uniform(0, 2 * math.pi, 40)
for nm, txt, a, kind in VARS:
    Ou = np.array([uvec(np.array([float(sp.cos(d + 2 * sp.pi * k / 3)) for k in range(3)])) for d in ds]); Ov = np.array([uvec(np.array([float(okf(d, a, kind, k)) for k in range(3)])) for d in ds])
    X = np.hstack([Ou, np.ones((len(ds), 1))]); coef, resid, *_ = np.linalg.lstsq(X, Ov, rcond=None)
    print(f"  {nm}: affiner Fit u'(d) = J u(d) + b ueber 40 Zufallsphasen: max Rest {np.abs(X @ coef - Ov).max():.1e}, |b| = {np.abs(coef[2]).max():.1e}, ||J_fit - J_exakt|| = {np.abs(coef[:2].T - np.array(JU[nm].evalf(), float)).max():.1e}")
# (c) Wirkung auf den Versatz
print("\n  (c) Wirkung auf den Register-Versatz Delta o(phi) = o(pi/6 - phi) - o(pi/6)  (Dublett-Vektor u = Dd^T Delta o, exakt in phi):")
def du(ph): return uvec(ocopies(math.pi / 6 - ph) - ocopies(math.pi / 6))
SD = np.array(Sw.evalf(), float); RD = np.array(Rw.evalf(), float)
SD_u = np.array((Won.inv() * Sw * Won).evalf(), float); RD_u = np.array((Won.inv() * Rw * Won).evalf(), float)
JUn = {k: np.array(v.evalf(30), float) for k, v in JU.items()}
# exakte lineare Abbildung J*, die den Versatz spiegelt: Delta u(-phi) = J* Delta u(phi) fuer alle phi (aus zwei phi bestimmt, mit drittem geprueft)
_p1, _p2, _p3 = 0.0395773407, 0.3, -0.71
_X = np.array([du(_p1), du(_p2)]).T; _Y = np.array([du(-_p1), du(-_p2)]).T
JSTAR = _Y @ np.linalg.inv(_X)
print(f"  J* (Delta u(-phi) = J* Delta u(phi), aus phi = {_p1}, {_p2} bestimmt) = {np.round(JSTAR, 9).tolist()}; Probe bei phi = {_p3}: Rest {np.linalg.norm(JSTAR @ du(_p3) - du(-_p3)):.1e}; det {np.linalg.det(JSTAR):+.6f}")
print(f"      J* ist eine Spiegelung: 2*Achsenwinkel = {deg(math.atan2(JSTAR[1,0], JSTAR[0,0])):+.4f} Grad; Vergleich mit -R_j (R_j = S3-Spiegelungen): " + ", ".join(f"-{n}: Abstand {np.abs(JSTAR + M_).max():.1e}" for n, M_ in (("R", RD_u), ("RS", RD_u @ SD_u), ("RS^2", RD_u @ SD_u @ SD_u))) + "  -> Delta o(-phi) = -R_j Delta o(phi) exakt fuer alle phi (Reflexion der Kurve o(d) an der Achse d = pi/6 ist -R_j wegen o_k(d + pi) = -o_k(d))")
print(f"      Abstand J* gegen jedes J_K aus K1: " + ", ".join(f"{k}: {np.abs(JSTAR - v).max():.3f}" for k, v in JUn.items()) + f";  gegen +1: {np.abs(JSTAR-np.eye(2)).max():.3f}, gegen -1: {np.abs(JSTAR+np.eye(2)).max():.3f}")
CASES = list(JUn.items()) + [("+1", np.eye(2)), ("-1", -np.eye(2)), ("R", RD_u), ("Rot90", np.array([[0, -1], [1, 0.]]))]
phis = [1e-1, 1e-2, 1e-3, 1e-4]; preg = PHI
def comp(J, ph):
    x = J @ du(ph)
    return {"+D(phi)": np.linalg.norm(x - du(ph)), "-D(phi)": np.linalg.norm(x + du(ph)), "R D(phi)": np.linalg.norm(x - RD_u @ du(ph)),
            "-R D(phi)": np.linalg.norm(x + RD_u @ du(ph)), "D(-phi)": np.linalg.norm(x - du(-ph)), "-D(-phi)": np.linalg.norm(x + du(-ph))}
print(f"  ||Delta u(phi)|| bei phi = {preg}: {np.linalg.norm(du(preg)):.6e};  Delta u(phi) + Delta u(-phi) (zweite Ordnung): {np.linalg.norm(du(preg)+du(-preg)):.3e}")
print(f"  {'J_K':6s} | Vergleich ||J_K D(phi) - X|| bei phi_Register [Steigung log-log ueber phi = 1e-1..1e-4; 'Steigung 1' = Rest ~ phi (fuehrende Ordnung ungleich), 2 = Rest ~ phi^2]")
for nm, J in CASES:
    cv = comp(J, preg); line = []
    for key in cv:
        vals = [comp(J, p)[key] for p in phis]
        sl = np.polyfit(np.log(phis), np.log(np.maximum(vals, 1e-300)), 1)[0]
        line.append(f"{key}: {cv[key]:.3e} [{sl:+.2f}]")
    print(f"  {nm:6s} | " + "; ".join(line))
print("  Hinweis: J_K D(phi) = o(F(pi/6 - phi)) - o(F(pi/6)): das Bild ist wieder eine DIFFERENZ zweier Punkte der Kurve, aber um den Basispunkt F(pi/6) statt pi/6.")

# ================================================================== K2
banner("K2  Verträglichkeit: Raum der Kopplungen L = alpha S + beta T + gamma C mit A(L(u)) = L(J_K u) fuer alle u im Dublett (exakt, sympy; Gegenprobe SVD)")
EXs = {z: EXc[z] for z in ZN}               # exakte (unnormierte) Linien in w-Koordinaten: L(w=e_j)
def Lw_exact(z, w): return w[0] * EXs[z][0] + w[1] * EXs[z][1]
def build_rows_exact(A, Jw):
    gm = sp.Matrix(np.round(A[1]).astype(int).tolist()); Kf = A[2]
    rows = []
    for j in range(2):
        cols = []
        for z in ZN:
            Lj = EXs[z][j]
            lhs = gm * (Lj.conjugate() if Kf else Lj) * gm.T
            rhs = Jw[0, j] * EXs[z][0] + Jw[1, j] * EXs[z][1]
            D_ = (lhs - rhs).applyfunc(sp.simplify)
            cols.append(sp.Matrix([sp.re(x) for x in D_] + [sp.im(x) for x in D_]).applyfunc(sp.simplify))
        rows.append(sp.Matrix.hstack(*cols))
    return sp.Matrix.vstack(*rows)
def dim_exact(A, Jw):
    Mx = build_rows_exact(A, Jw)
    ns_ = Mx.nullspace(simplify=True)
    return len(ns_), ns_
def dim_num(A, Ju):
    rows = []
    for j in range(2):
        u = np.eye(2)[:, j]
        cols = []
        for z in ZN:
            lhs = act(A[1], A[2], Lval(LN[z], u)); rhs = Lval(LN[z], Ju @ u)
            D_ = lhs - rhs; cols.append(np.concatenate([D_.real.ravel(), D_.imag.ravel()]))
        rows.append(np.array(cols).T)
    Am = np.vstack(rows); U_, s_, vt = np.linalg.svd(Am)
    r = int(np.sum(s_ > 1e-9)); null = vt[r:]
    gap = (min([x for x in s_ if x > 1e-9] or [np.nan]), max([x for x in s_ if x <= 1e-9] or [0.0]))
    return 3 - r, null, gap
JCASES = [(nm, JW[nm], JUn[nm]) for nm in JW] + [("+1", sp.eye(2), np.eye(2)), ("-1", -sp.eye(2), -np.eye(2)), ("R", Rw, RD_u),
          ("Rot+90", Won * sp.Matrix([[0, -1], [1, 0]]) * Won.inv(), np.array([[0, -1], [1, 0.]])), ("Rot-90", Won * sp.Matrix([[0, 1], [-1, 0]]) * Won.inv(), np.array([[0, 1], [-1, 0.]])),
          ("S", Sw, SD_u), ("RS", Rw * Sw, RD_u @ SD_u), ("J*", None, JSTAR)]
_cand = {"-R": -Rw, "-RS": -(Rw * Sw), "-RS2": -(Rw * Sw * Sw)}
_jn = {k: np.array((Won.inv() * v * Won).evalf(), float) for k, v in _cand.items()}
_jk = min(_jn, key=lambda k: np.abs(_jn[k] - JSTAR).max()); assert np.abs(_jn[_jk] - JSTAR).max() < 1e-9
JCASES = [(nm, _cand[_jk] if Jw is None else Jw, Ju) for nm, Jw, Ju in JCASES]
print(f"  J* = {_jk} (exakt, S3-Spiegelung mit Vorzeichen)")
def basis_str(null):
    return "; ".join("(" + ", ".join(f"{x:+.4f}" for x in (v * (1 if abs(v).max() == 0 else np.sign(v[np.argmax(abs(v))])))) + ")" for v in null)
print("  (alpha, beta, gamma) zu den normierten Linien S, T, C (||L(e_k)|| = 2, Vorzeichen wie k732); Dimension exakt (sympy, Linien EXc) | numerisch (SVD, Lücke).")
print("  A-Wirkungen: 'K' = reine Konjugation; '(g,K)' mit g in der Orts-S3 als UNSIGNIERTE Permutationsmatrix; 'Z[i]' = signierte Ortsgruppen-Elemente aus k732 (G_s, darunter die Z01-Spiegel).")
print(f"  Z01 aus k732: Ks (Spiegel) = {Ks01}, gs = {np.round(gs01).astype(int).tolist()}")
DIMTAB = {}
for grp_name, ACTS in (("unsignierte Permutationen", ACTS_PERM), ("Ortsgruppe k732 (signiert)", ACTS_Z)):
    print(f"\n  --- A aus {grp_name}")
    print(f"  {'A':32s} | " + " | ".join(f"{nm:>5s}" for nm, _, _ in JCASES) + "   (Dimension exakt/numerisch)")
    for A in ACTS:
        cells = []
        for nm, Jw, Ju in JCASES:
            de, nsp_ = dim_exact(A, Jw); dn, nul, gap = dim_num(A, Ju)
            DIMTAB[(A[0], nm)] = (de, dn, nul)
            cells.append(f"{de}/{dn}" + ("" if de == dn else "!"))
        print(f"  {A[0]:32s} | " + " | ".join(f"{c:>5s}" for c in cells))
print("\n  Kontrolle Orientierung (k728: theta_k = 2 pi k/3 - delta statt + ): Umnummerierung k -> -k ersetzt J_K durch R J_K R (J^-1 bei Drehungen).  Dimensionen fuer J' = R J R, A = alle Wirkungen:")
chg = 0
for A in ACTS_PERM + ACTS_Z:
    for nm in ("V1s", "V1f", "V2s", "V2f", "V4s", "V4f"):
        Jp = (Rw * JW[nm] * Rw).applyfunc(sp.simplify)
        d1 = dim_exact(A, JW[nm])[0]; d2 = dim_exact(A, Jp)[0]
        if A[0] == "K": print(f"      A = K, J_K = R {nm} R: Dimension {d2} (gegen {d1} fuer {nm})")
        chg += (d1 != d2)
print(f"      Anzahl (A, J_K)-Paare mit anderer Dimension nach Umnummerierung (von {len(ACTS_PERM+ACTS_Z)*6}): {chg}  (alle 12 Wirkungen A: Dimensionen unveraendert)")
print("\n  Basen (normierte Linien S,T,C; (alpha,beta,gamma)) fuer ALLE Faelle mit Dimension >= 1 (numerischer Nullraum):")
Aspiegel = ("Z01-Spiegel(gs,K)", gs01, Ks01)
for A in ACTS_PERM + ACTS_Z + [Aspiegel]:
    for nm, Jw, Ju in JCASES:
        dn, nul, gap = dim_num(A, Ju)
        if dn >= 1: print(f"    A = {A[0]:40s} J_K = {nm:6s}: dim {dn}, Basis {basis_str(nul)}")
print("  Kontrolle H501: J_K = +1 mit A = K: dim 2 (T, C); J_K = -1 mit A = K: dim 1 (S); J_K = R mit A = K: 0; J_K = R mit Z01-Spiegel: 3.")
c1 = [DIMTAB.get(("K", "+1"), (None,))[0], DIMTAB.get(("K", "-1"), (None,))[0], DIMTAB.get(("K", "R"), (None,))[0]]
print(f"  Kontrolle: A = K: J = +1 -> {c1[0]}, J = -1 -> {c1[1]}, J = R -> {c1[2]}; Z01-Spiegel mit J = R: {dim_exact(Aspiegel, Rw)[0]}")

# ================================================================== K3
banner("K3  Nur der Versatz: A(L_Z(Delta o(phi))) = L_Z(Delta o(-phi)); und volles M(phi)")
Alist = ([("1 (keine Wirkung)", np.eye(3), False)] + [("K", np.eye(3), True)] + [(f"({perm_name(p)})", gm, False) for p, gm in perms if p != (0, 1, 2)] + [(f"({perm_name(p)},K)", gm, True) for p, gm in perms if p != (0, 1, 2)]
         + [(f"Z[{i}]{'K' if K_ else ''}{np.round(gm).astype(int).tolist()}", gm, K_) for i, (gm, K_) in enumerate(G_s)])
def Lop(z, ph): return Lval(LN[z], du(ph))
def res3(A, z, ph, sign=1): return nrm(sign * act(A[1], A[2], Lop(z, ph)) - Lop(z, -ph))
print("  (i) Rest r(A, Z, phi) = ||A(L_Z(Delta o(phi))) - L_Z(Delta o(-phi))||  (wortlich, Vorzeichen +; A = nur K, mit Ortsoperation, mit und ohne K; 'exakt' = Rest < 1e-12 bei allen phi = 1e-1..1e-4 und phi_Register)")
print(f"      ||L_Z(Delta o(phi_Reg))|| = " + ", ".join(f"{z}: {nrm(Lop(z, preg)):.4e}" for z in ZN))
def slope_of(f):
    vals = [f(p) for p in phis]
    return "exakt (alle phi)" if max(vals + [f(preg)]) < 1e-12 else f"Steigung {np.polyfit(np.log(phis), np.log(np.maximum(vals, 1e-300)), 1)[0]:+.3f}"
BEST = {}
print(f"      {'Z':2s} {'A':44s} | Rest(phi_Reg) | relativ    | Ordnung")
for z in ZN:
    rows = sorted([(res3(A, z, preg), A) for A in Alist], key=lambda t: t[0])
    BEST[z] = rows
    sel = [("A = 1", [r for r in rows if r[1][0].startswith("1 (")][0]), ("A = K (reine Konjugation)", [r for r in rows if r[1][0] == "K"][0]),
           ("bestes linear (ohne K)", [r for r in rows if not r[1][2]][0]), ("bestes antilinear (mit K)", [r for r in rows if r[1][2]][0])]
    for lab, (r0, A) in sel:
        print(f"      {z:2s} {lab + ': ' + A[0]:44s} | {r0:.4e}  | {r0/nrm(Lop(z, preg)):.3e} | {slope_of(lambda p: res3(A, z, p))}")
    ex = [A[0] for r0, A in rows if r0 < 1e-12 and max(res3(A, z, p) for p in phis) < 1e-12]
    print(f"      {z:2s} alle A (der {len(Alist)}) mit exaktem Rest 0 fuer alle phi: {ex}")
print("  (ii) Hintergrund: Delta o(-phi) = J* Delta o(phi) mit J* = -R_j (exakt, K1(c)).  Z01-Aequivarianz: (g_j, K)(L_Z(u)) = L_Z(R_j u) fuer alle Z, also (g_j, ohne K)(L_Z(u)) = e_Z L_Z(R_j u) mit e_Z = K-Paritaet von Z (S: -1, T, C: +1).")
print("      Die Gleichung A(L(Delta o(phi))) = L(Delta o(-phi)) = -L_Z(R_j Delta o(phi)) ist daher mit A = (g_j, ohne K) genau fuer e_Z = -1, also nur fuer S, exakt erfuellt; mit A = (g_j, K) nie (waere +L(R_j u)).")
print(f"      Probe: e_Z (aus K0) = {par}; R_j hier = RS^2 (J* = -RS2), zugehoeriges g aus der Tabelle: bestes lineares A fuer S oben.")
print("      Fuer reines K (ohne Ortsoperation) bleibt der Rest in erster Ordnung (T, C) bzw. in zweiter Ordnung (S) stehen (Zahlen oben).")

print("\n  (iii) volles M(phi) = C(rho=1, delta(phi)) + (2/3) L_Z(Delta o(phi)),  delta(phi) = 2 pi/3 + pi/12 - phi")
def Mfull(z, ph): return km.Cmat(1.0, 2 * math.pi / 3 + math.pi / 12 - ph) + (2 / 3) * Lop(z, ph)
def Mmirror(z, ph):      # gespiegelte Gesamtphase: pi/12 - phi -> -(pi/12 - phi), Klasse 2pi/3 -> -2pi/3, Versatz-Phasen pi/6 - phi -> -(pi/6 - phi)
    dm = -(2 * math.pi / 3 + math.pi / 12 - ph)
    Dm_ = ocopies(-(math.pi / 6 - ph)) - ocopies(-math.pi / 6)
    return km.Cmat(1.0, dm) + (2 / 3) * Lval(LN[z], uvec(Dm_))
print(f"      Probe: Mmirror(S, phi) - [C(1, -delta) + (2/3) L_S(R Delta o)]: {nrm(Mmirror('S', preg) - km.Cmat(1.0, -(2*math.pi/3+math.pi/12-preg)) - (2/3)*Lval(LN['S'], RD_u@du(preg))):.1e}  (gespiegelte Phase gibt R Delta o am Versatz)")
for z in ZN:
    for tgt_name, tgt in (("M(-phi)", lambda ph: Mfull(z, -ph)), ("M_gespiegelt(phi)", lambda ph: Mmirror(z, ph))):
        rows = sorted([(nrm(act(A[1], A[2], Mfull(z, preg)) - tgt(preg)), A) for A in Alist], key=lambda t: t[0])
        ra = [r for r in rows if r[1][2]][0]; rl = [r for r in rows if not r[1][2]][0]; kk = [r for r in rows if r[1][0] == "K"][0]; idn = [r for r in rows if r[1][0].startswith("1 (")][0]
        print(f"      Z = {z}: A(M(phi)) gegen {tgt_name:18s} bei phi_Reg (||M|| = {nrm(Mfull(z, preg)):.4f}): A = 1: {idn[0]:.3e}; A = K: {kk[0]:.3e}; bestes antilinear: {ra[1][0]} {ra[0]:.3e}; bestes linear: {rl[1][0]} {rl[0]:.3e}")
# Zerlegung Zirkulant / Versatz fuer M_gespiegelt und M(-phi)
print("      Zerlegung des Rests in Zirkulant-Teil und Versatz-Teil (A = K bzw. bestes antilinear):")
for z in ZN:
    rows = sorted([(nrm(act(A[1], A[2], Mfull(z, preg)) - Mmirror(z, preg)), A) for A in Alist if A[2]], key=lambda t: t[0])
    for lab, A in (("K", ("K", np.eye(3), True)), ("bestes antilinear " + rows[0][1][0], rows[0][1])):
        cD = 2 * math.pi / 3 + math.pi / 12 - preg
        rc = nrm(act(A[1], A[2], km.Cmat(1.0, cD)) - km.Cmat(1.0, -cD)); rv = nrm((2 / 3) * (act(A[1], A[2], Lop(z, preg)) - Lval(LN[z], uvec(Rr @ do_exact))))
        print(f"        Z = {z}, A = {lab}: Zirkulant-Rest ||A(C(1,delta)) - C(1,-delta)|| = {rc:.2e}; Versatz-Rest ||(2/3)(A(L(Delta o)) - L(R Delta o))|| = {rv:.3e}")
print("\n  (iv) P(-phi) gegen -(Spiegelung der Lage a an -30 Grad) von P(phi);  P(phi) = kappa(phi) (cos a E1 + sin a E2), kappa = (2/3) 6 sqrt(2/3) sin(phi/2), a = -30 Grad - phi/2")
def Pphi(ph):
    kap = 2 / 3 * 6 * math.sqrt(2 / 3) * math.sin(ph / 2); a = rad(-30.0) - ph / 2
    return kap * (math.cos(a) * km.E1 + math.sin(a) * km.E2), kap, a
def Pmir(ph):         # -(Spiegelung der Lage a -> -60 Grad - a) von P(ph)
    P_, kap, a = Pphi(ph); am = rad(-60.0) - a
    return -kap * (math.cos(am) * km.E1 + math.sin(am) * km.E2)
print(f"      ||P(-phi) - [-Mirror(P(phi))]|| bei phi_Reg = {nrm(Pphi(-preg)[0] - Pmir(preg)):.2e};  kappa(-phi) = {Pphi(-preg)[1]:+.6e} = -kappa(phi) = {-Pphi(preg)[1]:+.6e};  a(-phi) = {deg(Pphi(-preg)[2]):.6f} Grad, Spiegelbild von a(phi) = {deg(rad(-60)-Pphi(preg)[2]):.6f} Grad")
print(f"      Vergleich P(phi) = (2/3) L_S(Delta o(phi)): ||P(phi) - (2/3)L_S|| = {nrm(Pphi(preg)[0] - (2/3)*Lop('S', preg)):.1e};  P(-phi) gegen (2/3) L_S(Delta o(-phi)): {nrm(Pphi(-preg)[0] - (2/3)*Lop('S', -preg)):.2e}  (S allein trifft die Lage nur bei phi_Reg; Differenz = Abweichung von Lage/Staerke bei -phi)")
print("      Welche Ortsoperation (Wirkung A auf M) bildet die (E1,E2)-Ebene auf sich ab, und was ist ihre 2x2-Matrix?  Spiegelung an -30 Grad: (c1,c2) -> (cos(-60) c1 + sin(-60) c2, sin(-60) c1 - cos(-60) c2):")
Mir2 = np.array([[math.cos(rad(-60)), math.sin(rad(-60))], [math.sin(rad(-60)), -math.cos(rad(-60))]])
E12 = [km.E1, km.E2]
def plane_matrix(A):
    Mx = np.zeros((2, 2)); lecks = 0.0
    for j in range(2):
        Y = act(A[1], A[2], E12[j])
        for i in range(2): Mx[i, j] = HS(E12[i], Y).real / HS(E12[i], E12[i]).real
        lecks = max(lecks, nrm(Y - sum(Mx[i, j] * E12[i] for i in range(2))))
    return Mx, lecks
print(f"      {'A':34s} | Matrix auf (E1,E2) | Leck aus der Ebene | = +Mirror? (Rest) | = -Mirror? (Rest)")
for A in Alist:
    Mx, lk = plane_matrix(A)
    print(f"      {A[0]:34s} | {np.round(Mx,4).tolist()} | {lk:.1e} | {np.abs(Mx-Mir2).max():.1e} | {np.abs(Mx+Mir2).max():.1e}")

# ================================================================== K4
banner("K4  Welche Phasenabbildung bewirkt jede Wirkung A auf dem Zirkulanten C(rho, delta)?  Vergleich mit J_B auf der Feldphase")
dtests = [0.37, 1.1, 2.3, 4.0]
def phase_map(A, rho=1.0):
    out = []
    for d0 in dtests:
        C0_ = km.Cmat(rho, d0); Y = act(A[1], A[2], C0_)
        t = HS(km.T.astype(complex), Y) / 3 * math.sqrt(2) / rho          # = e^{i delta'} wenn Y = C(rho, delta')
        dd = np.angle(t); leck = nrm(Y - km.Cmat(rho, dd)); out.append((d0, dd, leck))
    # s und Verschiebung:  delta' = s delta + c  (mod 2 pi)
    res = {}
    for s in (1, -1):
        cs = [(dd - s * d0) % (2 * math.pi) for d0, dd, _ in out]
        if max(abs(((c - cs[0] + math.pi) % (2 * math.pi)) - math.pi) for c in cs) < 1e-9: res[s] = cs[0]
    return res, max(l for _, _, l in out)
print("  delta' = s*delta + c (mod 360 Grad), fuer 4 Testphasen bestimmt; 'Leck' = Abstand des Bildes von der Zirkulantenfamilie C(rho, .)")
print(f"  {'A':36s} | s | c (Grad) | Leck")
PH = {}
for grp in (ACTS_PERM, ACTS_Z, ACTS_PERM_LIN, ACTS_Z_LIN):
    for A in grp:
        res, lk = phase_map(A); PH[A[0]] = (res, lk, A)
        print(f"  {A[0]:36s} | " + (", ".join(f"{s:+d}" for s in res) or "?") + f" | " + (", ".join(f"{deg(c):9.4f}" for c in res.values()) or "-") + f" | {lk:.1e}" + ("   (linear, nur zum Vergleich)" if not A[2] else ""))
print("""
  Zielabbildungen aus J_B auf der Feldphase (J_B u(theta,n) = u(-theta - pi/2, n)):
    (T-) theta -> -theta - pi/2   : s = -1, c = -90 Grad (270) falls delta = theta ist
    (D-) Brannen delta = theta/2  : delta -> -delta - pi/4: s = -1, c = -45 Grad (315)
    (C0) reine Zeitumkehr C       : theta -> -theta: s = -1, c = 0   (H455)""")
anti = [(k, v) for k, v in PH.items() if v[2][2]]
print("  Antilineare A mit s = -1 (Umkehr der Phase):")
shifts = {}
for k, (res, lk, A) in anti:
    if -1 in res: shifts[k] = res[-1]
print("     " + ", ".join(f"{k}: c = {deg(c):.2f} Grad" for k, c in shifts.items()))
print("  Antilineare A mit s = +1 (Phase fest): " + ", ".join(f"{k}: c = {deg(v[0][1]):.2f}" for k, v in anti if 1 in v[0]))
tg = {"T- (theta direkt)": -math.pi / 2, "D- (Brannen delta = theta/2)": -math.pi / 4, "C0 (reines theta -> -theta)": 0.0}
for tn, c in tg.items():
    ab = {k: abs(((s_ - c + math.pi) % (2 * math.pi)) - math.pi) for k, s_ in shifts.items()}
    kmin = min(ab, key=ab.get)
    print(f"  Ziel {tn:30s}: kleinste Abweichung der Verschiebung unter den A mit s = -1: {deg(ab[kmin]):.4f} Grad  (A = {kmin}; Anzahl A mit Abweichung < 1e-9: {sum(1 for v in ab.values() if v < 1e-9)})")
print("  Hinweis: Verschiebungen um Vielfache von 2 pi/3 (Z3-Klassen von delta) sind NICHT gleichwertig (H429/H430: D-Konjugation erhaelt C, nicht P); die Tabelle zeigt, welche Verschiebungen die A selbst bewirken.")
print("  Passende Paare (A, J_K): A mit s = -1 und c = 0 (theta -> -theta, ohne Verschiebung) gegen J_K aus K1 (V4s: R, V4f: +1), und die K2-Dimensionen oben.")
ASEL = [k for k, c in shifts.items() if abs(c) < 1e-9]
print(f"  A mit (s = -1, c = 0): {ASEL}")
for nm in ("V4s", "V4f", "V1s", "V1f", "V2s", "V2f"):
    print(f"     J_K = {nm}: Dimensionen fuer " + ", ".join(f"{a}: {DIMTAB[(a, nm)][0]}" for a in ASEL if (a, nm) in DIMTAB))
print("\nFERTIG")
