"""k498 (Test H281): Sektortausch der Lepton-Sektoren und Seitentausch der Wand; Einbettung der Sektorkopplung in die Zwei-Wand-Algebra.
Vorab: Vorab_H281_Sektortausch_und_Seitentausch.md (Commit b816735). Aufruf ohne Argumente; Ausgabe nach stdout (k498_out.txt)."""
import itertools
import numpy as np
import mpmath as mp
import sympy as sp

mp.mp.dps = 30
LO, HI = mp.mpf("0.549074"), mp.mpf("0.549784")
MZ, SMZ = mp.mpf("91.1880"), mp.mpf("0.0020")
MW, SMW = mp.mpf("80.3625"), mp.mpf("0.0077")       # wie k358/k488/k492
BZ = mp.mpf("0.5494056")                             # Zaehlpostulat
P0 = mp.log(3) / 2
X = mp.pi / 12 - mp.mpf("0.2222220470731")           # 0,0395773
XNU, SXNU = mp.mpf("0.04336"), mp.mpf("0.00213")

# ---------- Wandalgebra (+1, -1) als 2x2-Matrizen ----------
I2 = np.eye(2)
J = np.diag([1.0, -1.0])
I = np.array([[0.0, -1.0], [1.0, 0.0]])
K = J @ I
UN = {"1": I2, "i": I, "j": J, "k": K}
EP, EM = (I2 + J) / 2, (I2 - J) / 2
FP, FM = (I2 + K) / 2, (I2 - K) / 2
NP, NM = EM @ I @ EP, EP @ I @ EM
BASIS = np.array([m.flatten() for m in (I2, I, J, K)]).T      # Spalten = vec(1, i, j, k)


def coords(m):
    return np.linalg.solve(BASIS, np.asarray(m, float).flatten())


def op_matrix(f):
    """4x4-Matrix einer linearen Abbildung psi -> f(psi) in Koordinaten (1, i, j, k)."""
    return np.array([coords(f(u)) for u in (I2, I, J, K)]).T


OPS = {}
for (nx, x), (ny, y) in itertools.product(UN.items(), UN.items()):
    for sg, sn in ((1, "+"), (-1, "-")):
        OPS[f"{sn}L_{nx} R_{ny}"] = op_matrix(lambda p, x=x, y=y, sg=sg: sg * x @ p @ y)
        OPS[f"{sn}L_{nx} R_{ny} o T"] = op_matrix(lambda p, x=x, y=y, sg=sg: sg * x @ p.T @ y)
ALIAS = {"-L_i R_i": "Ad(i)", "+L_j R_j": "Ad(j)", "+L_k R_k": "Ad(k)", "+L_j R_1": "L_j", "+L_k R_1": "L_k", "+L_i R_1": "L_i",
         "+L_1 R_j": "R_j", "+L_1 R_k": "R_k", "+L_1 R_i": "R_i", "+L_1 R_1": "id", "+L_1 R_1 o T": "T"}


def name(n):
    return ALIAS.get(n, n)


PAIRS = [("1", "j", I2, J), ("j", "1", J, I2), ("1", "k", I2, K), ("k", "1", K, I2),
         ("e+", "e-", EP, EM), ("e-", "e+", EM, EP), ("f+", "f-", FP, FM), ("f-", "f+", FM, FP)]
EMB = []
for (np_, nq, p, q), side in itertools.product(PAIRS, ("links", "rechts")):
    cols = []
    for vec in np.eye(4):                       # (a_Im, b_Im, a_Re, b_Re)
        ci, cr = vec[0] * I2 + vec[1] * I, vec[2] * I2 + vec[3] * I
        m = ci @ p + cr @ q if side == "links" else p @ ci + q @ cr
        cols.append(coords(m))
    EMB.append((f"({np_}, {nq}) {side}", np.array(cols).T))
MAIN = {"E1": "(e+, e-) links", "E2": "(1, j) links"}
S = np.array([[0, 0, 1, 0], [0, 0, 0, -1], [1, 0, 0, 0], [0, -1, 0, 0]], float)   # (c_Im, c_Re) -> (conj c_Re, conj c_Im)
GC = np.array([[0, 2, 0, 0], [-2, 0, 0, 0], [0, 0, 0, 2], [0, 0, -2, 0]], float)  # d/dphi bei gemeinsamem phi (c -> e^{-2i phi} c)
GR = np.array([[0, 2, 0, 0], [-2, 0, 0, 0], [0, 0, 0, -2], [0, 0, 2, 0]], float)  # Im mit e^{-2i t}, Re mit e^{+2i t}


def fam(phi_im, phi_re=None):
    phi_re = phi_im if phi_re is None else phi_re
    ci = -1j * np.exp(-2j * phi_im)
    cr = -np.exp(-2j * phi_re)
    return np.array([ci.real, ci.imag, cr.real, cr.imag])


def in_family(v, tol=1e-10):
    ci, cr = complex(v[0], v[1]), complex(v[2], v[3])
    return abs(ci - 1j * cr) < tol and abs(abs(cr) - 1) < tol


def beta_of(q2):
    q2 = mp.mpf(q2)
    if not mp.isfinite(q2):
        return mp.nan
    if abs(q2) < mp.mpf(10) ** -24:
        return P0
    q = mp.sqrt(abs(q2))
    return mp.tanh(q * P0) / q if q2 > 0 else mp.tan(q * P0) / q


def q2_pair(c):
    s, t, mj, mk = [mp.mpf(float(v)) if not isinstance(v, mp.mpf) else v for v in c]
    cm, ct = mp.sqrt(mj**2 + mk**2), abs(t)
    n1 = 1 - ct**2 / cm**2 if cm > mp.mpf(10) ** -14 else -mp.inf
    n2 = (cm - ct) / (cm + ct) if cm + ct > mp.mpf(10) ** -14 else mp.nan
    return n1, n2


def mw(b):
    g = (1 + b**2) / (1 - b**2)
    m = MZ * g / mp.sqrt(1 + g**2)
    s = mp.sqrt(SMW**2 + (g / mp.sqrt(1 + g**2) * SMZ) ** 2)
    return m, (m - MW) / s


def inside(b):
    return mp.isfinite(b) and LO <= b <= HI


def fam_mp(E, phi_im, phi_re=None):
    phi_re = phi_im if phi_re is None else phi_re
    ci = -1j * mp.e ** (-2j * phi_im)
    cr = -mp.e ** (-2j * phi_re)
    v = [ci.real, ci.imag, cr.real, cr.imag]
    return [sum(mp.mpf(float(E[r, c])) * v[c] for c in range(4)) for r in range(4)]


print("=" * 100)
print("Kontrollen")
print("=" * 100)
rng = np.random.default_rng(281)
ms = [rng.normal(size=(2, 2)) for _ in range(3)]
print(f"  Einheiten: i^2 = {coords(I @ I)}, j^2 = {coords(J @ J)}, k^2 = {coords(K @ K)}, ij + k = {np.abs(I @ J + K).max():.1e}")
print(f"  Assoziator (Matrizen): {np.abs((ms[0] @ ms[1]) @ ms[2] - ms[0] @ (ms[1] @ ms[2])).max():.1e}")
print(f"  n+ - i e+ = {np.abs(NP - I @ EP).max():.1e}, n- - i e- = {np.abs(NM - I @ EM).max():.1e}, (i+j)^2 = {np.abs((I + J) @ (I + J)).max():.1e}")
worst = 0.0
for _ in range(200):
    d, ph, q, r = rng.uniform(-3, 3), rng.uniform(-3, 3), rng.uniform(-1, 1), rng.uniform(-1, 1)
    vim = -np.cos(2 * (d - np.pi / 4 - ph)) + q * np.cos(3 * d) + r * np.cos(6 * d)
    vre = np.cos(2 * (-d - (np.pi / 4 - ph))) + q * np.cos(-3 * d) + r * np.cos(-6 * d)
    v2 = -(complex(*fam(ph)[:2]) * np.exp(2j * d)).real + q * np.cos(3 * d) + r * np.cos(6 * d)
    worst = max(worst, abs(vim - vre), abs(vim - v2))
print(f"  Tausch V_Re(-d; pi/4-phi) - V_Im(d; phi) und Form -Re(c e^(2id)): groesster Rest {worst:.1e} (Schranke 1e-12)")
worst = max(np.abs(S @ fam(p) - fam(np.pi / 4 - p)).max() for p in rng.uniform(-3, 3, 50))
print(f"  S fam(phi) - fam(pi/4 - phi): {worst:.1e};  Raenge der 16 Einbettungen: {sorted({int(np.linalg.matrix_rank(E)) for _, E in EMB})}")

print("\n" + "=" * 100)
print("Teil A  Welche Operation der Wandalgebra ist der Sektortausch S? (Liste: +-L_x R_y, auch mit Transposition T)")
print("=" * 100)
resA = {}
for nm_, E in EMB:
    Tm = E @ S @ np.linalg.inv(E)
    hits = [name(n) for n, M in OPS.items() if np.abs(M - Tm).max() < 1e-12]
    closed = {}
    for an in ("-L_i R_i", "+L_j R_j", "+L_k R_k"):
        A = np.linalg.inv(E) @ OPS[an] @ E
        closed[ALIAS[an]] = all(in_family(A @ fam(p)) for p in rng.uniform(-3, 3, 20))
    resA[nm_] = hits
    tag = [k_ for k_, v in MAIN.items() if v == nm_]
    print(f"  {nm_:18s} {('[' + tag[0] + ']') if tag else '':5s} S = {hits if hits else 'keine Operation der Liste'};"
          f"  Familie bleibt in sich unter: {[a for a, ok in closed.items() if ok]}")
k1 = {k_: bool(resA[v]) for k_, v in MAIN.items()}
side = {k_: [h for h in resA[v] if h in ("Ad(i)", "Ad(k)")] for k_, v in MAIN.items()}
print(f"  K1: E1 {k1['E1']} (Seitentausch: {side['E1']}), E2 {k1['E2']} (Seitentausch: {side['E2']})")

print("\n" + "=" * 100)
print("Teil B  Familie psi_phi je Einbettung: Skalar s, Verdrehung c_t, Spiegelstaerke c_m, Norm; q^2 in N1 und N2")
print("=" * 100)
ph = sp.symbols("phi", real=True)
civ = sp.expand_complex(-sp.I * sp.exp(-2 * sp.I * ph))
crv = sp.expand_complex(-sp.exp(-2 * sp.I * ph))
vsym = sp.Matrix([sp.re(civ), sp.im(civ), sp.re(crv), sp.im(crv)])
for nm_, E in EMB:
    c = (sp.Matrix(E).applyfunc(sp.nsimplify) * vsym).applyfunc(sp.trigsimp)
    s_, t_, cm2 = sp.trigsimp(c[0]), sp.trigsimp(c[1]), sp.trigsimp(c[2] ** 2 + c[3] ** 2)
    norm = sp.trigsimp(c[0] ** 2 + c[1] ** 2 - c[2] ** 2 - c[3] ** 2)
    n1 = sp.trigsimp(sp.simplify(1 - t_**2 / cm2)) if cm2 != 0 else sp.oo
    cx = fam_mp(E, X)
    a1, a2 = q2_pair(cx)
    b1, b2 = beta_of(a1), beta_of(a2)
    tag = [k_ for k_, v in MAIN.items() if v == nm_]
    print(f"  {nm_:18s} {('[' + tag[0] + ']') if tag else '':5s} s = {s_}, c_t = {t_}, c_m^2 = {cm2}, Norm = {norm}, q^2(N1) = {n1}")
    row = []
    for lab, a, b in (("N1", a1, b1), ("N2", a2, b2)):
        if mp.isfinite(b):
            m, z = mw(b)
            row.append(f"{lab}: q^2 = {mp.nstr(a, 8)}, beta = {mp.nstr(b, 9)}, m_W = {mp.nstr(m, 7)}, z = {mp.nstr(z, 4)}, im Korridor: {'ja' if inside(b) else 'nein'}")
        else:
            row.append(f"{lab}: nicht definiert (kein Spiegelanteil)")
    print(f"  {'':24s} bei phi = x: " + ";  ".join(row))

print("\n  Haupt-Einbettungen bei phi = x und beim Tauschpartner pi/4 - x:")
k2 = {}
for k_, v in MAIN.items():
    E = dict(EMB)[v]
    for lab, p in (("x", X), ("pi/4 - x", mp.pi / 4 - X)):
        a1, a2 = q2_pair(fam_mp(E, p))
        b1, b2 = beta_of(a1), beta_of(a2)
        if lab == "x":
            k2[k_] = inside(b1) and inside(b2)
        print(f"    {k_} phi = {lab:8s}: N1 q^2 = {mp.nstr(a1, 10)}, beta = {mp.nstr(b1, 10)} ({'ja' if inside(b1) else 'nein'}), z = {mp.nstr(mw(b1)[1], 4)};"
              f"  N2 q^2 = {mp.nstr(a2, 10)}, beta = {mp.nstr(b2, 10)} ({'ja' if inside(b2) else 'nein'}), z = {mp.nstr(mw(b2)[1], 4)}")
print(f"  Vergleich: (1/2) ln 3 = {mp.nstr(P0, 10)} (z = {mp.nstr(mw(P0)[1], 4)}), Zaehlpostulat {BZ} (z = {mp.nstr(mw(BZ)[1], 4)})")
E2 = dict(EMB)[MAIN["E2"]]
for lab in (0, 1):
    b = beta_of(q2_pair(fam_mp(E2, X))[lab])
    print(f"  E2 N{lab+1}: beta - Zaehlpostulat = {mp.nstr(b - BZ, 4)} (Treffer nur bei |.| < 1e-6: {'ja' if abs(b - BZ) < 1e-6 else 'nein'}); beta - (1/2)ln3 = {mp.nstr(b - P0, 4)}")
print(f"  E2 geschlossen: sin^2(2x) = {mp.nstr(mp.sin(2*X)**2, 10)}, tan^2(x) = {mp.nstr(mp.tan(X)**2, 10)}; K/2 = cos 2x = {mp.nstr(mp.cos(2*X), 10)}, K = {mp.nstr(2*mp.cos(2*X), 10)} (Fenster H280: [1,99579; 2,00862])")
print(f"  K2 (beide Normierungen im Korridor): E1 {k2['E1']}, E2 {k2['E2']}")

print("\n" + "=" * 100)
print("Teil C  Gemeinsamer Winkel, Winkelabstand und die Wirkung von G_X = -1/2 L_X - R_X")
print("=" * 100)
GEN = {n: M for n, M in OPS.items() if "o T" not in n}
k3 = {}
for k_, v in MAIN.items():
    E = dict(EMB)[v]
    Ei = np.linalg.inv(E)
    hc = [(name(n), f) for n, M in GEN.items() for f in (2.0,) if np.abs(E @ GC @ Ei - f * M).max() < 1e-12]
    hr = [(name(n), f) for n, M in GEN.items() for f in (2.0,) if np.abs(E @ GR @ Ei - f * M).max() < 1e-12]
    print(f"  {k_}: d/dphi (gemeinsam) = 2 x {[h[0] for h in hc]};  d/dDelta (Im gegen Re) = 2 x {[h[0] for h in hr]}")
    for xn in ("i", "j"):
        G = Ei @ (-0.5 * OPS[f"+L_{xn} R_1"] - OPS[f"+L_1 R_{xn}"]) @ E
        # Zerlegung nach GC, GR (falls moeglich)
        A = np.array([GC.flatten(), GR.flatten()]).T
        co, res, *_ = np.linalg.lstsq(A, G.flatten(), rcond=None)
        rest = np.abs(A @ co - G.flatten()).max()
        out = []
        for lab, p_im, p_re in (("Familie bei x", float(X), float(X)), ("Datenpunkt (x, x_nu)", float(X), float(XNU))):
            v0 = fam(p_im, p_re)
            dv = G @ v0
            ci, cr = complex(v0[0], v0[1]), complex(v0[2], v0[3])
            di, dr = complex(dv[0], dv[1]), complex(dv[2], dv[3])
            dphi_im, dphi_re = -0.5 * (di / ci).imag, -0.5 * (dr / cr).imag
            dln_im, dln_re = (di / ci).real, (dr / cr).real
            out.append(f"{lab}: dphi_Im/dt = {dphi_im:+.6f}, dphi_Re/dt = {dphi_re:+.6f}, dln|c_Im|/dt = {dln_im:+.6f}, dln|c_Re|/dt = {dln_re:+.6f}")
        dec = f"= {co[0]:+.4f} d/dphi {co[1]:+.4f} d/dDelta (Rest {rest:.1e})" if rest < 1e-12 else f"nicht aus d/dphi, d/dDelta allein (Rest {rest:.2f})"
        print(f"     G_{xn} {dec}")
        for o in out:
            print(f"        {o}")
        if xn == "i":
            k3[k_] = (rest < 1e-12, co)
    GJ = Ei @ (-0.5 * OPS["+L_j R_1"] - OPS["+L_1 R_j"]) @ E
    Rswap = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]], float)
    CONJ = np.diag([1.0, -1.0, 1.0, -1.0])
    SIG = np.diag([1.0, 1.0, -1.0, -1.0])
    cand = {"S": S, "Tausch ohne Konjugation": Rswap, "Konjugation": CONJ, "Vorzeichen Re": SIG, "Einheit": np.eye(4)}
    A = np.array([m.flatten() for m in cand.values()]).T
    co, *_ = np.linalg.lstsq(A, GJ.flatten(), rcond=None)
    print(f"     G_j in Sektorsprache = " + " ".join(f"{c:+.3f} [{n}]" for c, n in zip(co, cand) if abs(c) > 1e-12) + f" (Rest {np.abs(A @ co - GJ.flatten()).max():.1e})")
print("\n  Daten gegen das Verhaeltnis aus G_i (Kriterium K3, zweiter Teil): (x - phi0) : (x_nu - phi0)")
for k_, (ok, co) in k3.items():
    if ok:
        rI, rR = co[0] + co[1], co[0] - co[1]
        print(f"    {k_}: G_i dreht phi_Im mit {rI:+.4f}, phi_Re mit {rR:+.4f}, Verhaeltnis phi_Im : phi_Re = {rI/rR:+.4f}")
        for p0n, p0 in (("0", mp.mpf(0)), ("pi/8", mp.pi / 8)):
            ratio = (X - p0) / (XNU - p0)
            pred = (X - p0) / mp.mpf(rI / rR) + p0
            print(f"       phi0 = {p0n:5s}: Daten {mp.nstr(ratio, 6)}; aus G waere x_nu = {mp.nstr(pred, 6)}, Abstand {mp.nstr((pred - XNU) / SXNU, 5)} sigma")

print("\n" + "=" * 100)
print("Teil D  (blind) Trefferdichte, ausgezeichnete Punkte, Fenster fuer phi, getrennte Winkel")
print("=" * 100)
tot = hit = 0
vals = []
for nm_, E in EMB:
    for lab, a in zip(("N1", "N2"), q2_pair(fam_mp(E, X))):
        b = beta_of(a)
        if mp.isfinite(b):
            tot += 1
            hit += inside(b)
            vals.append((nm_, lab, b))
print(f"  Lesarten bei phi = x: {tot} definierte, davon im Korridor {hit}: {[(n, l, mp.nstr(b, 8)) for n, l, b in vals if inside(b)]}")
print(f"  verschiedene beta-Werte (auf 8 Stellen): {sorted({mp.nstr(b, 8) for _, _, b in vals})}")
pts = [("0", mp.mpf(0)), ("x", X), ("pi/24", mp.pi / 24), ("pi/12 (Im frei)", mp.pi / 12), ("pi/8 (Fixpunkt)", mp.pi / 8), ("pi/6 (Re frei)", mp.pi / 6),
       ("5pi/24", 5 * mp.pi / 24), ("pi/4", mp.pi / 4), ("7pi/24 (Fixpunkt)", 7 * mp.pi / 24), ("3pi/8", 3 * mp.pi / 8)]
for k_, v in MAIN.items():
    E = dict(EMB)[v]
    print(f"  {k_}: ausgezeichnete Punkte (gemeinsamer Winkel)")
    for lab, p in pts:
        c = fam_mp(E, p)
        a1, a2 = q2_pair(c)
        print(f"     phi = {lab:18s} s = {mp.nstr(c[0], 6):>10s}, c_t = {mp.nstr(c[1], 6):>10s}, c_m = {mp.nstr(mp.sqrt(c[2]**2 + c[3]**2), 6):>9s};"
              f" q^2 N1 = {mp.nstr(a1, 6):>10s} (K = {mp.nstr(2*abs(c[1])/mp.sqrt(c[2]**2+c[3]**2), 6) if mp.isfinite(a1) else '-'}), N2 = {mp.nstr(a2, 6):>10s};"
              f" beta N1 = {mp.nstr(beta_of(a1), 7)}, N2 = {mp.nstr(beta_of(a2), 7)}")
print("  Fenster fuer phi nahe 0, das die W-Masse in E2 laesst (beta >= untere Korridorgrenze):")
for lab, idx in (("N1", 0), ("N2", 1)):
    f = lambda p, idx=idx: beta_of(q2_pair(fam_mp(E2, p))[idx]) - LO
    pm = mp.findroot(f, mp.mpf("0.03"))
    print(f"     {lab}: |phi| <= {mp.nstr(pm, 8)}  (x = {mp.nstr(X, 8)}, x/Grenze = {mp.nstr(X / pm, 5)}); q^2 an der Grenze = {mp.nstr(q2_pair(fam_mp(E2, pm))[idx], 6)}")
print("  Getrennte Winkel (phi_Im, phi_Re): Abhaengigkeit der Lesart")
for k_, v in MAIN.items():
    E = dict(EMB)[v]
    for lab, pi_, pr_ in (("(x, x)", X, X), ("(x, x_nu)", X, XNU), ("(x_nu, x)", XNU, X), ("(x, pi/6)", X, mp.pi / 6), ("(pi/12, x)", mp.pi / 12, X)):
        c = fam_mp(E, pi_, pr_)
        a1, a2 = q2_pair(c)
        nrm = c[0] ** 2 + c[1] ** 2 - c[2] ** 2 - c[3] ** 2
        print(f"     {k_} {lab:12s}: Norm = {mp.nstr(nrm, 4):>10s}, q^2 N1 = {mp.nstr(a1, 8):>12s}, N2 = {mp.nstr(a2, 8):>12s}, beta N1 = {mp.nstr(beta_of(a1), 8)}, N2 = {mp.nstr(beta_of(a2), 8)}")

print("\n  K3, erster Teil: Anteil des Winkelabstands d/dDelta in den Kopplungen des Bestands (Frobenius-Projektion)")
k3ok = {}
for k_, v in MAIN.items():
    E = dict(EMB)[v]
    Ei = np.linalg.inv(E)
    lst = {"L_i": OPS["+L_i R_1"], "L_j": OPS["+L_j R_1"], "L_k": OPS["+L_k R_1"],
           "G_i": -0.5 * OPS["+L_i R_1"] - OPS["+L_1 R_i"], "G_j": -0.5 * OPS["+L_j R_1"] - OPS["+L_1 R_j"]}
    comp = {n: float(np.sum((Ei @ M @ E) * GR) / np.sum(GR * GR)) for n, M in lst.items()}
    k3ok[k_] = all(abs(c) < 1e-12 for c in comp.values())
    print(f"    {k_}: " + ", ".join(f"{n}: {c:+.4f}" for n, c in comp.items()) + f"  -> kommt nicht vor: {k3ok[k_]}")

print("\n" + "=" * 100)
print("Urteil nach den vorab festen Kriterien")
print("=" * 100)
for k_ in MAIN:
    print(f"  {k_}: K1 {k1[k_]}, K2 {k2[k_]}, K3 (Winkelabstand kommt in Feldregel, G_i, G_j nicht vor) {k3ok[k_]}")
full = any(k1[k_] and k2[k_] and k3ok[k_] for k_ in MAIN)
print("  Gesamt:", "traegt" if full else ("traegt teilweise" if any(k1.values()) else "widerlegt"))
