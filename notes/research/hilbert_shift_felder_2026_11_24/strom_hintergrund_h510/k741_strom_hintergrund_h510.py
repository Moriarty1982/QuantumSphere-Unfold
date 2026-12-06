"""k741 (Test H510): Gibt der Bestand einen Grund, den Strom als festen Hintergrund zu nehmen (Teil 2 faellt weg)?
Rechenteil K0-K3 gemaess Vorab_H510.md, OHNE Urteil.  Aufruf aus diesem Ordner: python3 k741_strom_hintergrund_h510.py > k741_out.txt 2> k741_err.txt
Bausteine (relative Pfade, per exec, Ausgabe unterdrueckt): k740 (bis K0: Setup, Klassen, split, Hesse-Teile), k738 (bis K0: PSI, autom, both, unit), k512 (bis Banner: Sedenionen-Produkt,
  Gm, fields, tN, tG, tri-Definition nachgebaut).
EIGENE WAHLEN (offen):
 (W1) K_c := Y_ab = 1/2 [U_a, U_b] mit c = 3-a-b, Kanten (0,1),(1,2),(2,0) wie k740; k512 nennt K1 = Y12, K2 = Y02, K3 = Y01 (0-indiziert K[0] = Y12, K[1] = Y02, K[2] = Y01); K[1] = -Y_(2,0).
 (W2) Y-Strom: y_e^mu(theta) = <u_theta(e_mu), Y_e> (mu = 1..7), y_e^8 = <e8, Y_e>; J^Y_ab = y_e fuer Kante e = (a,b), antisymmetrisch fortgesetzt. Kontrolle: dieselbe Konstruktion mit
      1/2 (U_a conj(U_b) - U_b conj(U_a)) statt Y_e gibt exakt J_ab aus k740.
 (W3) 'Hintergrund' = Teil 1 allein (Strom X0 bei c0 festgehalten, Hesse = 2g sum X0 d^2X); 'Y gewichtet' = volle Hesse (Teil 1 + Teil 2) von W = g |sum_e kappa_e(c^,c) y_e|^2, kappa_e = 2 Im(c^_a c_b).
 (W4) Katalog K2: Identitaet, Konjugation, L(e_i), R(e_i) (i = 1..15), G = -L(e8)/2 - R(e8), psi (PSI), tau (= psi g, nur Loesungen mit tau U_k = U_(k+1), tau^3 = 1), tau^2;
      'benannt' = {L(e8), R(e8), G, psi, tau, tau^2, conj} und alle Produkte A@B mit A, B aus benannt + Identitaet; 'erweitert' = zusaetzlich alle L(e_i), R(e_i) in den Produkten.
      Ueberlapp |<O U_c, u>| / |O U_c| mit u = u(theta_ab, n_a x n_b / |.|) (Einheitsvektor); 'Min' = Minimum ueber die drei Kanten.
 (W5) K3: N gleich gebaute Beitraege, alle Kopien bei c0, Variation nur nach Kopie 1: W = g |X_1 + (N-1) X0|^2.
"""
import io, os, sys, math, contextlib
import numpy as np
from scipy.linalg import expm
HERE = os.path.dirname(os.path.abspath(__file__))
np.set_printoptions(linewidth=200, precision=6, suppress=False)
deg = np.degrees
def banner(s): print("\n" + "=" * 118 + "\n" + s + "\n" + "=" * 118, flush=True)
def pr(*a, **k): print(*a, **k, flush=True)
def run_part(path, marker=None, name="part"):
    src = open(path, encoding="utf-8").read()
    if marker is not None: src = src[:src.index(marker)]
    ns = {"__file__": os.path.abspath(path), "__name__": name}
    cwd = os.getcwd(); os.chdir(os.path.dirname(os.path.abspath(path)))
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(src, path, "exec"), ns)
    finally: os.chdir(cwd)
    return ns
P = lambda *a: os.path.join(HERE, "..", *a)
K740 = run_part(P("strom_strom_wirkung_h509", "k740_strom_strom_h509.py"), "# ================================================================== K0", "k740_aufbau")
K738 = run_part(P("zwei_kopien_term_h507", "k738_zwei_kopien_h507.py"), "# ================================================================== K0", "k738_aufbau")
K512 = run_part(P("lage_vertraeglich_h295", "k512_test_h295.py"), '\nprint("=" * 100); print("H295 (k512)', "k512_aufbau")
N = K740["N"]
mul, u, Lmat, Ufield, compress, transfer = (K740[k] for k in ("mul", "u", "Lmat", "Ufield", "compress", "transfer")); Rmat = N["Rmat"]
LAGEN, CIRC, LBAS, vec = (K740[k] for k in ("LAGEN", "CIRC", "LBAS", "vec"))
Setup, cls, SETS, EDGES, thab, nab, split, edge_shares, G0, PP, TWO3, E, DEL, PHI0 = (K740[k] for k in ("Setup", "cls", "SETS", "EDGES", "thab", "nab", "split", "edge_shares", "G0", "PP", "TWO3", "E", "DEL", "PHI0"))
Gop = N["Gop"]; conjx = N["conjx"]
PSI, autom, both, unit = (K738[k] for k in ("PSI", "autom", "both", "unit"))
E16 = np.eye(16)
def com(a, b): return mul(a, b) - mul(b, a)
def Y(U, a, b): return 0.5 * com(U[a], U[b])
def sh_str(s): return "H = 0" if s is None else f"n2 {s['n2']:.3e}: S {s['S']:.4f}, T {s['T']:.2e}, C {s['C']:.2e}, U~ {s['U']:.4f}, Zirk {s['Z']:.4f}, Rest {s['rest']:.1e}"
def mkJt_from(S, th, xfun):
    """J^mu_ab aus Vektor x_e = xfun(a,b) in R^16: J^mu = <u_th(e_mu), x> (mu=1..7), J^8 = <e8, x>; antisymmetrisch in (a,b)."""
    Jt = np.zeros((8, 3, 3))
    for (a, b) in EDGES:
        x = xfun(a, b)
        y = np.array([np.cos(th) * x[m] + np.sin(th) * x[m + 8] for m in range(1, 8)] + [x[8]])
        Jt[:, a, b] = y; Jt[:, b, a] = -y
    return Jt
def Xvec(Jt, c): return np.real(-1j * np.einsum("a,mab,b->m", np.conj(c), Jt, c))
def hess_parts(Jt, c, g):
    X = Xvec(Jt, c); H1 = 2 * g * np.einsum("m,mab->ab", X, -1j * Jt); V = np.einsum("mab,b->ma", Jt, c); H2 = 2 * g * np.einsum("ma,mb->ab", V, np.conj(V)); return H1, H2
def sum_j2(Jt, cb, cc): j = -1j * np.einsum("a,mab,b->m", cb, Jt, cc); return complex(np.sum(j * j))
def hfd_N(Jt, c, g, Ncop, h=1.0):
    """Wirtinger-Hesse nach (c^_1, c_1) von W = g sum_mu (j_1 + (Ncop-1) j_0)^2, j = -i c^ J c (c^, c unabhaengig)."""
    cb0 = np.conj(c); Hm = np.zeros((3, 3), complex)
    j0 = -1j * np.einsum("a,mab,b->m", cb0, Jt, c)
    def F(cb, cc): j = -1j * np.einsum("a,mab,b->m", cb, Jt, cc) + (Ncop - 1) * j0; return complex(np.sum(j * j))
    for a in range(3):
        for b in range(3):
            ea, eb = np.eye(3)[a], np.eye(3)[b]
            Hm[a, b] = g * (F(cb0 + h * ea, c + h * eb) - F(cb0 + h * ea, c - h * eb) - F(cb0 - h * ea, c + h * eb) + F(cb0 - h * ea, c - h * eb)) / (4 * h * h)
    return Hm
def tc(H): s = split(H); return None if s is None else (s["T"], s["C"], s["S"], s["U"])
def fmt_tc(H):
    s = split(H); return "0" if s is None else f"[|H|^2 {s['n2']:.3e} S {s['S']:.3f} T {s['T']:.3f} C {s['C']:.3f} U~ {s['U']:.3f}]"

# ================================================================== K0
banner("K0  Kontrolle: k740 Teil 1/Teil 2 reproduziert; k512-Relation K_aK_b = l exp(6 delta 2G) K_c reproduziert; Konventionen k512 gegen k737-k740")
rng = np.random.default_rng(741); w = dict(tot=0.0, sym1=0.0, herm=0.0, asym=0.0)
for ln, dn in SETS:
    S = Setup(ln, dn)
    for _ in range(20):
        th = rng.uniform(0, 2 * math.pi); c = rng.normal(size=3) + 1j * rng.normal(size=3); g = rng.normal()
        Jt = S.J(th); H1, H2 = hess_parts(Jt, c, g); Hf = S.Hfd(c, th, g)
        w["tot"] = max(w["tot"], np.abs(Hf - H1 - H2).max()); w["sym1"] = max(w["sym1"], np.abs(H1 - S.H1(c, th, g)).max()); w["herm"] = max(w["herm"], np.abs(Hf - Hf.conj().T).max())
        w["asym"] = max(w["asym"], np.abs(Jt + np.transpose(Jt, (0, 2, 1))).max())
pr(f"  (a) k740 K0 neu: max|Hfd - (Teil1+Teil2)| = {w['tot']:.1e}; max|Teil1 - compress-Form| = {w['sym1']:.1e}; Hermitezitaet {w['herm']:.1e}; |J + J^T| {w['asym']:.1e}   (Schwelle 1e-12)")
pr("  (a') k740-Teil-1/Teil-2-Zerlegungen (c = Klasse b+/c+, theta = theta_(0,1), g = 3/16): Wiederholung als Vergleich mit k740_out.txt:")
for ln, dn in SETS[:2]:
    S = Setup(ln, dn); tabs = [thab(a, b, S.dv) for (a, b) in EDGES]
    for lab in ("b", "c"):
        c = cls(lab, S, s=1); H1, H2 = S.H1(c, tabs[0], G0), S.H2(c, tabs[0], G0)
        pr(f"     {ln}, {dn}, Klasse ({lab}+): Teil 1 {sh_str(split(H1))}  |  Teil 2 {sh_str(split(H2))}")
# k512-Konventionen
diffmul = max(np.abs(K512["mul"](E16[i], E16[j]) - mul(E16[i], E16[j])).max() for i in range(16) for j in range(16))
rr = np.random.default_rng(5); dm2 = max(np.abs(K512["mul"](x, y) - mul(x, y)).max() for x, y in ((rr.normal(size=16), rr.normal(size=16)) for _ in range(20)))
pr(f"  (b) Konventionen: max|mul_k512 - mul_k737| auf Basis {diffmul:.1e}, auf 20 Zufallspaaren {dm2:.1e}; max|Gm_k512 - Gop_k737| = {np.abs(K512['Gm'] - Gop).max():.1e}; "
   f"max|u_k512 - u_k737| (Zufall) = {max(np.abs(K512['u'](t, q) - u(t, q)).max() for t, q in ((0.3, rr.normal(size=16)), (1.9, rr.normal(size=16)))):.1e}")
trk512 = {"(N) e1,e2,e4": K512["tN"], "(G+) n2=+n0n1": K512["tG"]}
for ln, tr in trk512.items():
    pr(f"      Lage {ln}: max|trip_k512 - trip_k737| = {max(np.abs(np.asarray(a) - np.asarray(b)).max() for a, b in zip(tr, LAGEN[ln])):.1e}  (Felder k512: u(2 pi k/3 - delta, n_k) = k737 Ufield: "
       f"{max(np.abs(np.array(K512['fields'](0.3, tr)) - np.array(Ufield(0.3, LAGEN[ln]))).ravel()):.1e})")
pr("      Lage (G-): k512 hat nur tG mit s12 aus dem Produkt e1 e2 (G+ der k740-Nummerierung bzw. -); (G-) nicht in k512 verwendet (ausser T3 'alle 336 Faelle (G)').")
def tri(U):  # k512: K[0] = Y12, K[1] = Y02, K[2] = Y01
    return [Y(U, 1, 2), Y(U, 0, 2), Y(U, 0, 1)]
def rel_test(U, dv):
    Kk = tri(U); out = []
    for sgn in (+1, -1):
        Rt = expm(sgn * 6 * dv * 2 * Gop)
        for (a, b, c) in ((0, 1, 2), (1, 2, 0), (2, 0, 1), (1, 0, 2), (2, 1, 0), (0, 2, 1)):
            P_ = mul(Kk[a], Kk[b]); T = Rt @ Kk[c]; l = float(P_ @ T / (T @ T)); out.append((sgn, (a, b, c), l, float(np.linalg.norm(P_ - l * T))))
    return out
worst = 0.0; lines = []
for ln in LAGEN:
    for dn, dv in DEL.items():
        U = Ufield(dv, LAGEN[ln]); res = rel_test(U, dv)
        # Vorzeichen des Exponenten, bei dem Rest klein und l = +-1
        for sgn in (+1, -1):
            rr_ = [r for r in res if r[0] == sgn]; mx = max(r[3] for r in rr_); ls = sorted({round(r[2], 9) for r in rr_})
            lines.append(f"      {ln}, delta {dn}: exp({'+' if sgn > 0 else '-'}6 delta 2G): max Rest ueber 6 Ordnungen {mx:.1e}, l-Werte {ls}")
            if sgn == +1: worst = max(worst, mx)
for l in lines: pr(l)
for ln in LAGEN:
    for dn, dv in DEL.items():
        U = Ufield(dv, LAGEN[ln]); cyc = [(r[1], round(r[2], 9)) for r in rel_test(U, dv) if r[0] == +1 and r[1] in ((0, 1, 2), (1, 2, 0), (2, 0, 1))]
        pr(f"      l (zyklisch, exp(+6 delta 2G)) {ln}, delta {dn}: {cyc}")
pr(f"  (c) K_aK_b = l exp(+6 delta 2G) K_c (6 Ordnungen, 3 Lagen, delta pi/12 und pi/12 - phi): max Rest {worst:.1e} (Schwelle 1e-12); l = +1 fuer zyklisch (K1K2, K2K3, K3K1) bei (N), -1 bei (G+) laut k512 (hier gemessen: siehe l-Werte oben)")
# Zusatz: beliebiges delta
rg = np.random.default_rng(9); wg = 0.0
for ln in LAGEN:
    for _ in range(5):
        dv = rg.uniform(0, math.pi); U = Ufield(dv, LAGEN[ln]); wg = max(wg, max(r[3] for r in rel_test(U, dv) if r[0] == +1))
pr(f"  (c') beliebiges delta (je Lage 5 Zufallswerte): max Rest {wg:.1e}")

# ================================================================== K1
banner("K1 (M1)  (i) K_c = Y_ab gegen u(theta_ab, n_a x n_b);  (ii) Kompression von L(K_c) gegen Teil 1 (k740);  (iii) Y-gewichtete Hesse gegen Hintergrund-Hesse")
SGN512 = {(0, 1): +1, (1, 2): +1, (2, 0): -1}   # k512: K[0] = Y12 = Y_(1,2), K[2] = Y01, K[1] = Y02 = -Y_(2,0)
for ln, dn in SETS:
    S = Setup(ln, dn); U = S.U; dv = S.dv; pr(f"\n--- {ln}, delta {dn} ---")
    Ms = {}
    for (a, b) in EDGES:
        c = 3 - a - b; Kc = Y(U, a, b); q = nab(LAGEN[ln], a, b)[:8]; qn = float(np.linalg.norm(q)); q = q / qn; tab = thab(a, b, dv)
        pp, ss = float(Kc[:8] @ q), float(Kc[8:] @ q); par = np.concatenate([pp * q, ss * q]); perp = float(np.linalg.norm(Kc - par)); nk = float(np.linalg.norm(Kc))
        ang = math.atan2(ss, pp); dev = ((ang - tab + math.pi / 2) % math.pi) - math.pi / 2
        uab = np.concatenate([math.cos(tab) * q, math.sin(tab) * q]); lam = float(Kc @ uab); rest = float(np.linalg.norm(Kc - lam * uab))
        UaUb, UbUa = mul(U[a], U[b]), mul(U[b], U[a])
        # Winkel von U_bU_a
        qq = float(UbUa[:8] @ q), float(UbUa[8:] @ q); ang_ba = math.atan2(qq[1], qq[0])
        pr(f"  Kante ({a},{b}), K_c mit c = {c}: |K_c| = {nk:.9f}; Richtungsanteil |P(K)|/|K| (Raum span{{(q,0),(0,q)}}, q = n_a x n_b/|.|): {1 - perp**2 / nk**2:.12f} (Senkrechtanteil {perp:.1e}); "
           f"Winkel arg(K) = {deg(ang) % 180:.9f} Grad mod 180, theta_ab = {deg(tab) % 180:.9f}, Abweichung {deg(dev):+.1e} Grad; K = lam u(theta_ab, q) mit lam = {lam:+.9f}, Rest |K - lam u| = {rest:.1e}; "
           f"|n_a n_b| = {qn:.6f}; Winkel von U_bU_a: {deg(ang_ba) % 360:.6f} Grad (U_aU_b: {deg(tab) % 360:.6f})")
        R = transfer(compress(Lmat(mul(U[a], U[b])), U))[0]
        Mc = transfer(compress(Lmat(Kc), U))[0]; Mu = transfer(compress(Lmat(uab), U))[0]
        Ms[(a, b)] = (Mc, Mu, R)
        for nm, M in (("L(K_c)", Mc), ("L(u(theta_ab, q))", Mu)):
            lamM = float(np.real(np.sum(np.conj(R) * M)) / np.real(np.sum(np.conj(R) * R))); rM = float(np.abs(M - lamM * R).max()); rrel = float(np.linalg.norm(M - lamM * R) / max(np.linalg.norm(M), 1e-300))
            pr(f"       Kompression {nm}: bester Faktor gegen R_ab = transfer(compress L(U_aU_b)) lam = {lamM:+.9f}, Rest max {rM:.1e}, relativ {rrel:.1e}; {sh_str(split(M))}")
    # Aequivarianz der K-Familie: Pi M_(a,b) Pi^T = M_(a+1,b+1)
    for nm, idx_ in (("L(K_c)", 0), ("L(u)", 1)):
        w_ = 0.0
        for i, (a, b) in enumerate(EDGES):
            e2 = EDGES[(i + 1) % 3]; w_ = max(w_, np.abs(PP @ Ms[(a, b)][idx_] @ PP.T - Ms[e2][idx_]).max())
        pr(f"  Aequivarianz {nm}: max |Pi M_e Pi^T - M_(e+1)| = {w_:.1e} (Kanten (0,1)->(1,2)->(2,0), K_c = Y_ab mit Kantenorientierung wie k740)")
    # (iii) K_c ist aus U_a, U_b gebildet (Kommutator der Generationsfelder, nicht aus Amplituden): Ableitung nach c
    pr("  (iii) K_c = 1/2 [U_a, U_b] ist der Kommutator der Basisfelder U_a, U_b (c-unabhaengiger Vektor). Y-gewichteter Strom Xi(c^,c) = sum_e kappa_e(c^,c) K_e haengt von den Amplituden ueber kappa_e = 2 Im(c^_a c_b) ab.")
    for lab in ("b", "c"):
        c = cls(lab, S, s=1); tabs = [thab(a, b, dv) for (a, b) in EDGES]
        for tn, th in (("theta_(0,1)", tabs[0]), ("theta = 0.7", 0.7)):
            JY = mkJt_from(S, th, lambda a, b: Y(U, a, b)); J0 = S.J(th)
            ctrl = mkJt_from(S, th, lambda a, b: 0.5 * (mul(U[a], conjx(U[b])) - mul(U[b], conjx(U[a])))); ctl = np.abs(ctrl - J0).max()
            H1o, H2o = hess_parts(J0, c, G0); H1y, H2y = hess_parts(JY, c, G0)
            nrmY = float(np.linalg.norm(JY)); nrmO = float(np.linalg.norm(J0))
            pr(f"   Klasse ({lab}+), {tn}: Kontrolle Konstruktion (U conj U) gegen k740-J: {ctl:.1e}; |J^Y|/|J| = {nrmY / nrmO:.6f}; |X_Y| = {np.linalg.norm(Xvec(JY, c)):.6f}, |X| = {np.linalg.norm(Xvec(J0, c)):.6f}")
            pr(f"        original J:  Teil 1 (= Hintergrund) {fmt_tc(H1o)};  Teil 2 {fmt_tc(H2o)};  Summe {fmt_tc(H1o + H2o)}")
            pr(f"        Y-gewichtet: Teil 1 (= Hintergrund) {fmt_tc(H1y)};  Teil 2 {fmt_tc(H2y)};  Summe {fmt_tc(H1y + H2y)}")

# ================================================================== K2
banner("K2 (M2)  Katalog von Operatoren O auf S (16): Ueberlapp |<O U_c, u(theta_ab, n_a x n_b)>| / |O U_c|; c = 3 - a - b; 'Min' = Minimum ueber die drei Kanten")
def get_taus(trip, label):
    n = [t[:8] for t in trip]; res = []
    if label.startswith("(N)"):
        res.append(("tau(autom e1->e2->e4)", PSI @ both(autom((n[0], n[1], n[2]), (n[1], n[2], n[0])))))
    else:
        from scipy.optimize import minimize
        n0, n1, n2 = n
        Hperp = [E16[i][:8] for i in range(1, 8) if abs(np.dot(E16[i][:8], n0)) + abs(np.dot(E16[i][:8], n1)) + abs(np.dot(E16[i][:8], n2)) < 1e-12]
        m0 = Hperp[0]
        gG = lambda c: both(autom((n0, n1, m0), (n1, n2, unit(sum(ci * h for ci, h in zip(c, Hperp))))))
        rr_ = np.random.default_rng(738); seen = {}
        for _ in range(120):
            r = minimize(lambda c: np.sum((np.linalg.matrix_power(gG(c), 3) - np.eye(16)) ** 2), rr_.normal(size=len(Hperp)), method="BFGS", options={"gtol": 1e-12})
            if r.fun < 1e-16:
                g16 = gG(r.x); wv = np.linalg.eigvals(g16[:8, :8][1:, 1:]); fx = int(np.sum(np.abs(wv - 1) < 1e-6)); seen.setdefault(fx, g16)
        for fx, g16 in sorted(seen.items()): res.append((f"tau(g fester Raum dim {fx})", PSI @ g16))
    return res
TAUS = {ln: get_taus(LAGEN[ln], ln) for ln in LAGEN}
CONJ = np.diag([1.0] + [-1.0] * 15)
LB = {i: Lmat(E16[i]) for i in range(1, 16)}; RB = {i: Rmat(E16[i]) for i in range(1, 16)}
def named_ops(S, ln):
    ops = {"L(e8)": LB[8], "R(e8)": RB[8], "G": Gop, "psi": PSI, "conj": CONJ}
    for nm, t in TAUS[ln]:
        ok = max(np.abs(t @ S.U[k] - S.U[(k + 1) % 3]).max() for k in range(3)) < 1e-9
        if ok and np.allclose(np.linalg.matrix_power(t, 3), np.eye(16)): ops[nm] = t; ops[nm + "^2"] = t @ t
    return ops
def best_overlaps(S, ln, ops_left, ops_right):
    U = S.U; dv = S.dv; tgt = []
    for (a, b) in EDGES:
        q = nab(LAGEN[ln], a, b)[:8]; q = q / np.linalg.norm(q); tb = thab(a, b, dv); tgt.append((3 - a - b, np.concatenate([math.cos(tb) * q, math.sin(tb) * q])))
    out = []
    for ln1, A in list(ops_left.items()):
        for ln2, B in list(ops_right.items()):
            O = A @ B; ov = []
            for c, t in tgt:
                v = O @ U[c]; nv = np.linalg.norm(v); ov.append(abs(float(v @ t)) / nv if nv > 1e-12 else 0.0)
            out.append(((ln1 + " . " + ln2) if ln2 != "1" else ln1, min(ov), max(ov), ov))
    return out
for ln, dn in SETS:
    S = Setup(ln, dn); nm_ops = named_ops(S, ln); nm_with1 = dict(nm_ops); nm_with1["1"] = np.eye(16)
    r_ben = best_overlaps(S, ln, nm_with1, nm_with1)
    ext = dict(nm_with1); ext.update({f"L(e{i})": LB[i] for i in range(1, 16)}); ext.update({f"R(e{i})": RB[i] for i in range(1, 16)})
    r_ext = best_overlaps(S, ln, ext, ext)
    pr(f"\n--- {ln}, delta {dn}: benannte Operatoren {list(nm_ops)} (+ Identitaet), {len(r_ben)} Produkte; erweitert {len(r_ext)} Produkte ---")
    for lab, r in (("benannt", r_ben), ("erweitert", r_ext)):
        r_s = sorted(r, key=lambda t: -t[1])
        top = r_s[:3]; hi = [t for t in r if t[1] > 0.99]
        pr(f"  {lab}: bestes O = {top[0][0]!r}: Min {top[0][1]:.12f}, Max {top[0][2]:.12f}, je Kante {[round(x, 9) for x in top[0][3]]}; weitere: " + "; ".join(f"{t[0]!r} Min {t[1]:.6f}" for t in top[1:]) + f";  Anzahl Min > 0,99: {len(hi)}"
           + (f" -> {sorted({t[0] for t in hi})[:12]}" if hi else "") + f";  Anzahl Max > 0,99 (eine Kante): {len([t for t in r if t[2] > 0.99])};  Min = 1 (Rest < 1e-12): {len([t for t in r if t[1] > 1 - 1e-12])}")
    # Referenz: Identitaet / L(e8) einzeln
    pr("  Referenz Einzelwerte (Min ueber Kanten): " + ", ".join(f"{t[0]} {t[1]:.6f}" for t in r_ben if t[0] in ("1", "L(e8)", "R(e8)", "G", "psi", "conj")))

# ================================================================== K3
banner("K3 (M3)  J als Summe von Ncop gleichen Beitraegen (alle Kopien bei c0, Variation nur nach Kopie 1): |Teil 2|/|Teil 1|, T/C-Anteil der Summe; g = +3/16")
ns_ = [1, 2, 4, 8, 16]; slopes = []
for ln, dn in SETS:
    S = Setup(ln, dn); tabs = [thab(a, b, S.dv) for (a, b) in EDGES]
    for lab in ("b", "c"):
        c = cls(lab, S, s=1); th = tabs[0]; Jt = S.J(th); X0 = Xvec(Jt, c); H1_, H2_ = hess_parts(Jt, c, G0)
        rows = []; chk = 0.0
        for n_ in ns_:
            H1n = n_ * H1_; H2n = H2_; Hs = H1n + H2n
            if n_ in (2, 4): chk = max(chk, np.abs(hfd_N(Jt, c, G0, n_) - Hs).max())
            s = split(Hs); rows.append((n_, np.linalg.norm(H2n) / np.linalg.norm(H1n), s["T"], s["C"]))
        sl = np.polyfit(np.log([r[0] for r in rows]), np.log([r[1] for r in rows]), 1)[0]; slopes.append(sl)
        pr(f"  {ln}, {dn}, Klasse ({lab}+), theta_(0,1): fd-Kontrolle Hesse(N=2,4) vs analytisch {chk:.1e}; " + "; ".join(f"N={r[0]}: |T2|/|T1| {r[1]:.4f}, T {r[2]:.2e}, C {r[3]:.2e}" for r in rows) + f"; Exponent (log-log) {sl:+.6f}")
pr(f"  Exponent: min/max ueber alle {len(slopes)} Faelle: {min(slopes):+.9f} / {max(slopes):+.9f}")
pr("  Hinweis: Bei Mittelwert-Normierung J/N statt Summe bleibt das Verhaeltnis |Teil 2|/|Teil 1| gleich (Teil 1 -> /N, Teil 2 -> /N^2 relativ zu N=1... siehe Rechnung: Verhaeltnis ~ 1/N), exakt ~ 1/N; T/C der Summe nehmen mit N ab, verschwinden nur im Limes.")
banner("Eigene Wahlen und Grenzen")
pr("  W1-W5 siehe Kopf des Skripts. Y-Strom ist eine Konstruktion (W2); 'Hintergrund' = Teil 1 (W3). Katalog (W4) ist endlich; Operatoren mit kontinuierlichem Winkel (z. B. exp(a G)) sind nicht enthalten.\nFertig.")
