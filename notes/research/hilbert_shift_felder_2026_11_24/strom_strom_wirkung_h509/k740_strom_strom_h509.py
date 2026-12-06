"""k740 (Test H509): Legt eine Strom-Strom-Wirkung W_J = g <J,J> den Winkel, das Vorzeichen und die Staerke der Kopplung fest?
Rechenteil K0-K3 gemaess Vorab_H509.md, OHNE Urteil.  Aufruf aus diesem Ordner: python3 k740_strom_strom_h509.py > k740_out.txt 2> k740_err.txt
Bausteine (relative Pfade, per exec, Ausgabe unterdrueckt): k737 (Sedenionen, U_k, Lagen, delta, Lmat, compress, transfer, LBAS, CIRC, vec).
EIGENE WAHLEN (offen):
 (W1) J^mu_ab antisymmetrisch reell => J^mu = sum c^_a c_b J_ab rein imaginaer = i X^mu mit X^mu = 2 sum_{a<b} Im(c^_a c_b) J^mu_ab reell.
      Reeller Strom j^mu = -i J^mu = X^mu; W_J = g sum_mu (j^mu)^2 = g |J|^2 (Hermitesche Form |J|^2, nicht J.J ohne Konjugation, das waere -g|J|^2).
      Hesse als Wirtinger-Ableitung d^2 W/(d c^_a d c_b) mit c^, c unabhaengig; j_mu(c^,c) = -i sum c^_c c_d J_cd.
 (W2) Teil 1 = 2g sum_mu j0_mu d j_mu/(dc^_a dc_b) = -2g i compress(L(u_theta(X))); Teil 2 = 2g sum_mu (dj/dc^_a)(dj/dc_b) = 2g sum_mu v_a conj(v_b), v = J_mu c.
      Uebertragung A -> iA (S8) wie k737/k738 (transfer): Teil 1 ist i * (reell antisymmetrisch).
 (W3) Klasse (a): c_k = o_k/|o|, o_k = cos(d + 2 pi k/3); (b): c_k = e^{+-2 pi i k/3}/sqrt3; (c): c_k = r_k e^{i(delta + s 2 pi k/3)}/|r|, r_k = 1 + sqrt2 cos(d + 2 pi k/3)
      (= sqrt m_k bis auf Faktor, Brannen), d = delta = Register-delta (= delta der Lage), s = +-1; (d) 1000 zufaellige komplexe, |c| = 1.
 (W4) Kopie c = Kante (a,b) mit c = 3 - a - b, kappa_c = 2 Im(c^_a c_b), Paar (a,b) zyklisch (a<b als (0,1),(1,2),(2,0)).
 (W5) Gemeinsames theta: W(theta) = g |X(theta)|^2; je Kopie eigenes theta_c: W = sum_c g |kappa_c J_ab(theta_c)|^2.
"""
import io, os, sys, math, contextlib
import numpy as np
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
N = run_part(os.path.join(HERE, "..", "c1_feldgleichung_h506", "k737_c1_feldgleichung_h506.py"), None, "k737")
mul, u, Lmat, Ufield, compress, transfer = (N[k] for k in ("mul", "u", "Lmat", "Ufield", "compress", "transfer"))
LAGEN, CIRC, LBAS, vec = (N[k] for k in ("LAGEN", "CIRC", "LBAS", "vec"))
E = np.eye(16); PHI0 = 0.0395773407; TOL = 1e-12; TWO3 = 2 * math.pi / 3
DEL = {"pi/12": math.pi / 12, "pi/12-phi": math.pi / 12 - PHI0}
PP = np.roll(np.eye(3), 1, axis=0)
EDGES = [(0, 1), (1, 2), (2, 0)]                       # Kante e <-> dritte Kopie c = 3 - a - b
def thab(a, b, dv): c = 3 - a - b; return 2 * math.pi * c / 3 + 2 * dv
def nab(trip, a, b): return mul(trip[a], trip[b])[:8]
AOP = [Lmat(E[m]) for m in range(1, 8)]; BOP = [Lmat(E[m + 8]) for m in range(1, 8)]; C8 = Lmat(E[8])

class Setup:
    def __init__(s, ln, dn):
        s.ln, s.dn, s.dv = ln, dn, DEL[dn]; s.trip = LAGEN[ln]; s.U = Ufield(s.dv, s.trip); Um = np.array(s.U).T; s.Um = Um
        s.A = np.array([Um.T @ o @ Um for o in AOP]); s.B = np.array([Um.T @ o @ Um for o in BOP]); s.J8 = Um.T @ C8 @ Um
    def J(s, th):                                       # (8,3,3) antisymmetrisch reell
        return np.concatenate([np.cos(th) * s.A + np.sin(th) * s.B, s.J8[None]], axis=0)
    def X(s, c, th):                                    # reeller Strom X^mu = -i sum c^_a c_b J_ab
        Jt = s.J(th); return np.real(-1j * np.einsum("a,mab,b->m", np.conj(c), Jt, c))
    def W(s, c, th, g=1.0): return g * float(np.sum(s.X(c, th) ** 2))
    def Mop(s, k, th):                                  # compress(L(u_th(k))), k in R^8 (7 + e8)
        Op = sum(k[m] * (np.cos(th) * AOP[m] + np.sin(th) * BOP[m]) for m in range(7)) + k[7] * C8; return compress(Op, s.U)
    def H1(s, c, th, g=1.0):                            # Teil 1 = -2 g i compress(L(u_th(X)))
        Xv = s.X(c, th); return -2 * g * 1j * s.Mop(Xv, th)
    def H1_direct(s, c, th, g=1.0):
        Jt = s.J(th); X = s.X(c, th); return 2 * g * np.einsum("m,mab->ab", X, -1j * Jt)
    def H2(s, c, th, g=1.0):
        Jt = s.J(th); V = np.einsum("mab,b->ma", Jt, c); return 2 * g * np.einsum("ma,mb->ab", V, np.conj(V))
    def Hfd(s, c, th, g=1.0, h=1.0):
        """Wirtinger d^2 W / (d c^_a d c_b) exakt (W Polynom Grad 2 in c^ und c): gemischte zentrale Differenz mit unabhaengigen c^, c."""
        Jt = s.J(th)
        def Wp(cb, cc): j = -1j * np.einsum("a,mab,b->m", cb, Jt, cc); return g * float(np.real(np.sum(j * j)))   # j reell? nicht fuer unabh. c^, c: j*j ohne Konjugation
        Hm = np.zeros((3, 3), complex); cb0 = np.conj(c)
        for a in range(3):
            for b in range(3):
                ea = np.eye(3)[a]; eb = np.eye(3)[b]; tot = 0
                for sa in (1, -1):
                    for sb in (1, -1):
                        for (ia, ib, w) in ((1, 1, 1),):
                            pass
                # c^_a, c_b Richtungen reell und imaginaer: d/dc = (d/dx - i d/dy)/2 haengt nur von der holomorphen Struktur ab; da W ein Polynom in c^, c ist, reicht Verschiebung in c^ und c als komplexe Variable
                def F(da, db): return sum_j2(Jt, cb0 + da * ea, c + db * eb)
                Hm[a, b] = g * (F(h, h) - F(h, -h) - F(-h, h) + F(-h, -h)) / (4 * h * h)
        return Hm
def sum_j2(Jt, cb, cc):
    j = -1j * np.einsum("a,mab,b->m", cb, Jt, cc); return complex(np.sum(j * j))

cols = []
for z in "STC":
    for k in range(2): cols.append(LBAS[z][k])
for m in CIRC: cols.append(m)
Bm = np.array([vec(m) for m in cols]).T; Bp = np.linalg.pinv(Bm, rcond=1e-12)
def split(H):
    n2 = float(np.sum(np.abs(H) ** 2))
    if n2 < 1e-24: return None
    y = vec(H); co = Bp @ y; part = lambda a, b: Bm[:, a:b] @ co[a:b]; sh = lambda v: float(v @ v / n2)
    return dict(n2=n2, S=sh(part(0, 2)), T=sh(part(2, 4)), C=sh(part(4, 6)), Z=sh(part(6, 9)), U=sh(part(8, 9)), rest=sh(y - Bm @ co), Svec=part(0, 2), co=co)
def edge_shares(H):
    w = np.abs(H) ** 2; n2 = w.sum()
    if n2 < 1e-24: return None
    return [float((w[a, b] + w[b, a]) / n2) for (a, b) in EDGES] + [float(np.trace(w * np.eye(3)) / n2)]

# ---------------------------------------------------------------- Amplitudenklassen
def d_brannen(dn): return DEL[dn]
def cls(name, S, rng=None, s=1):
    d = S.dv
    if name == "a": o = np.array([math.cos(d + TWO3 * k) for k in range(3)], complex); return o / np.linalg.norm(o)
    if name == "b": c = np.array([np.exp(1j * s * TWO3 * k) for k in range(3)]); return c / np.linalg.norm(c)
    if name == "c":
        r = np.array([1 + math.sqrt(2) * math.cos(d + TWO3 * k) for k in range(3)]); c = r * np.exp(1j * (d + s * TWO3 * np.arange(3))); return c / np.linalg.norm(c)
    if name == "d": c = rng.normal(size=3) + 1j * rng.normal(size=3); return c / np.linalg.norm(c)
SETS = [(ln, dn) for ln in LAGEN for dn in DEL]
G0 = 3.0 / 16.0

# ================================================================== K0
banner("K0  Hesse bei c0: Gesamt (Wirtinger, exakte gemischte Differenz) = Teil 1 + Teil 2; Teil 1 = -2g i compress(L(u_theta(X))) ('Symbol = Strom'); J antisymm.; J^mu imaginaer")
pr("  Pruefung: (i) J_ab^mu antisymmetrisch, (ii) J^mu = i X^mu rein imaginaer, (iii) Hfd - (H1 + H2), (iv) H1 - compress-Form, (v) Hermitezitaet.")
rng = np.random.default_rng(740); w = dict(asym=0.0, imag=0.0, tot=0.0, sym1=0.0, herm=0.0, W=0.0)
for ln, dn in SETS:
    S = Setup(ln, dn)
    for _ in range(20):
        th = rng.uniform(0, 2 * math.pi); c = rng.normal(size=3) + 1j * rng.normal(size=3); g = rng.normal()
        Jt = S.J(th); w["asym"] = max(w["asym"], np.abs(Jt + np.transpose(Jt, (0, 2, 1))).max())
        Jc = np.einsum("a,mab,b->m", np.conj(c), Jt, c); w["imag"] = max(w["imag"], np.abs(Jc.real).max())
        H1, H2, Hf = S.H1(c, th, g), S.H2(c, th, g), S.Hfd(c, th, g)
        w["tot"] = max(w["tot"], np.abs(Hf - H1 - H2).max()); w["sym1"] = max(w["sym1"], np.abs(H1 - S.H1_direct(c, th, g)).max())
        w["herm"] = max(w["herm"], np.abs(Hf - Hf.conj().T).max())
        w["W"] = max(w["W"], abs(S.W(c, th, g) - g * float(np.sum(np.abs(Jc) ** 2))))
pr(f"  max |J + J^T| = {w['asym']:.1e}; max |Re J^mu| = {w['imag']:.1e} (J^mu rein imaginaer); max |Hfd - (Teil1 + Teil2)| = {w['tot']:.1e}; max |Teil1 - compress-Form| = {w['sym1']:.1e}; "
   f"max Hermitezitaet-Rest {w['herm']:.1e}; |W - g|J|^2| {w['W']:.1e}   (3 Lagen x 2 delta x 20 Zufallspunkte (c, theta, g))")
pr("  Rest der Zerlegung insgesamt (Schwelle 1e-12): %.1e" % max(w["tot"], w["sym1"]))
pr("  Aenderung gegenueber 'Symbol = Strom': Teil 1 hat den Faktor -2g relativ zu i * compress(L(u_theta(X))), X = Strom (Vorzeichen aus |J|^2 = -J J ohne Konjugation).")

# ================================================================== K1
banner("K1  ||J0|| = ||X|| (normiertes c, |c| = 1) fuer Klassen (a)-(d); je Lage, delta; theta-Gitter 360 Punkte [0,2pi) und bei theta_ab")
ths = np.linspace(0, 2 * math.pi, 360, endpoint=False)
K1 = {}
for ln, dn in SETS:
    S = Setup(ln, dn); tabs = [thab(a, b, S.dv) for (a, b) in EDGES]
    for cn, sg in (("a", 1), ("b", 1), ("b", -1), ("c", 1), ("c", -1)):
        c = cls(cn, S, s=sg); nx = np.array([np.linalg.norm(S.X(c, t)) for t in ths]); nt = [np.linalg.norm(S.X(c, t)) for t in tabs]
        kap = [2 * np.imag(np.conj(c[a]) * c[b]) for (a, b) in EDGES]
        lab = cn + ("" if cn in "ad" else ("+" if sg > 0 else "-"))
        K1[(ln, dn, lab)] = (nx.min(), nx.mean(), nx.max(), kap)
        pr(f"  {ln:14s} delta {dn:9s} Klasse ({lab:2s}): ||X|| min/mittel/max ueber theta = {nx.min():.6f} / {nx.mean():.6f} / {nx.max():.6f}; bei theta_ab(c=2,0,1: Kanten (0,1),(1,2),(2,0)) = {[round(x,6) for x in nt]}; kappa_e = 2 Im(c^_a c_b) = {[round(float(k),6) for k in kap]}")
    rr = np.random.default_rng(7400); mn, me, mx, nz = [], [], [], 0
    for _ in range(1000):
        c = cls("d", S, rr); t = rr.uniform(0, 2 * math.pi); x = np.linalg.norm(S.X(c, t)); mn.append(x)
    mnx = np.array(mn); pr(f"  {ln:14s} delta {dn:9s} Klasse (d) 1000 zufaellige komplexe (|c|=1, theta zufaellig): ||X|| min/mittel/max = {mnx.min():.6f} / {mnx.mean():.6f} / {mnx.max():.6f}; Anteil ||X|| > 1e-12: {np.mean(mnx > 1e-12):.4f}")
pr("\n  Abhaengigkeit von delta (Klassen (b),(c): ||X|| max ueber theta; Differenz pi/12 gegen pi/12 - phi):")
for ln in LAGEN:
    for lab in ("a", "b+", "b-", "c+", "c-"):
        v1 = K1[(ln, "pi/12", lab)]; v2 = K1[(ln, "pi/12-phi", lab)]
        pr(f"   {ln:14s} Klasse ({lab:2s}): max||X|| {v1[2]:.9f} vs {v2[2]:.9f} (Differenz {v2[2]-v1[2]:+.3e}); mittel ||X|| {v1[1]:.9f} vs {v2[1]:.9f}")
S = Setup("(N) e1,e2,e4", "pi/12-phi"); c = cls("c", S)
pr("  Zusatz: Klasse (c) Phase delta unabhaengig? Im(c^_a c_b) haengt nur von r_a r_b sin(2 pi (b-a)/3) ab; Test globale Phase e^{i alpha}: max Abweichung ||X|| ueber alpha =", f"{max(abs(np.linalg.norm(S.X(c*np.exp(1j*al), 0.7)) - np.linalg.norm(S.X(c, 0.7))) for al in (0.1, 1.0, 2.5)):.1e}")

# ================================================================== K2
banner("K2  Stationaere Punkte von W_J(theta) (g = +1): (ii) gemeinsames theta, (i) je Kopie eigenes theta_c; Lage relativ zu theta_ab mod pi")
def stationary(f, n=7200):
    t = np.linspace(0, math.pi, n, endpoint=False); v = np.array([f(x) for x in t]); d = np.roll(v, -1) - v; out = []
    if np.ptp(v) < 1e-13: return [], v
    for i in range(n):
        if d[i] == 0 or d[i] * d[(i - 1) % n] < 0 or (d[i] > 0 and d[(i - 1) % n] < 0) or (d[i] < 0 and d[(i - 1) % n] > 0):
            lo, hi = t[i] - 0.5 * math.pi / n, t[i] + 0.5 * math.pi / n
            for _ in range(60):
                m = 0.5 * (lo + hi); a = (f(m + 1e-7) - f(m - 1e-7))
                if (f(lo + 1e-7) - f(lo - 1e-7)) * a <= 0: hi = m
                else: lo = m
            out.append(0.5 * (lo + hi) % math.pi)
    return sorted(set(round(x, 9) for x in out)), v
for ln, dn in SETS:
    S = Setup(ln, dn); tabs = [thab(a, b, S.dv) for (a, b) in EDGES]
    pr(f"\n--- {ln}, delta {dn}: theta_ab (Kanten (0,1),(1,2),(2,0)) = {[round(deg(t) % 180, 5) for t in tabs]} Grad mod 180 ---")
    for lab, sg in (("b", 1), ("c", 1), ("c", -1), ("b", -1)):
        c = cls(lab, S, s=sg); f = lambda t: S.W(c, t); pts, v = stationary(f)
        kap = np.array([2 * np.imag(np.conj(c[a]) * c[b]) for (a, b) in EDGES])
        # exakt: W = g sum kappa^2 |n x n|^2 cos^2(theta - theta_e) + const (J8) ; stationaer bei 2 theta = arg(sum kappa^2 e^{2 i theta_e})
        zs = np.sum(kap ** 2 * np.exp(2j * np.array(tabs))); th_ex = (0.5 * np.angle(zs)) % math.pi if abs(zs) > 1e-12 else None
        ptsd = [(round(deg(p), 5), "Max" if f(p) > f(p + 0.05) and f(p) > f(p - 0.05) else "Min") for p in pts]
        pr(f"  Klasse ({lab}{'' if lab=='a' else ('+' if sg>0 else '-')}): W(theta) in [{v.min():.6f}, {v.max():.6f}] (g = +1); stationaere Punkte (Grad mod 180, Typ fuer g>0): {ptsd}; exakt (arg sum kappa^2 e^(2i theta_e))/2 = {None if th_ex is None else round(deg(th_ex),5)} Grad, |sum| = {abs(zs):.6f}; "
           f"fuer g<0 Max<->Min vertauscht; Abstand zu theta_ab mod 180: " + str([[round(((deg(p) - deg(t) + 90) % 180) - 90, 4) for t in tabs] for p in pts]))
    # (i) je Kopie eigenes theta_c: W_c(theta_c) = g |kappa_c J_ab(theta_c)|^2 (Kopie c = Kante (a,b))
    c = cls("c", S); res = []
    for e, (a, b) in enumerate(EDGES):
        kp = 2 * np.imag(np.conj(c[a]) * c[b])
        def Wc(t, a=a, b=b, kp=kp): Jt = S.J(t); return float(np.sum((kp * Jt[:, a, b]) ** 2))
        pts, v = stationary(Wc)
        res.append((e, (a, b), round(kp, 6), [(round(deg(p), 5), "Max" if Wc(p) > Wc(p + 0.05) else "Min") for p in pts], round(deg(thab(a, b, S.dv)) % 180, 5)))
    cb = cls("b", S); resb = []
    for e, (a, b) in enumerate(EDGES):
        kp = 2 * np.imag(np.conj(cb[a]) * cb[b])
        def Wb(t, a=a, b=b, kp=kp): Jt = S.J(t); return float(np.sum((kp * Jt[:, a, b]) ** 2))
        pts, v = stationary(Wb)
        resb.append((e, (a, b), round(kp, 6), [(round(deg(p), 5), "Max" if Wb(p) > Wb(p + 0.05) else "Min") for p in pts], round(deg(thab(a, b, S.dv)) % 180, 5)))
    pr("  (i) je Kopie eigenes theta_c, Klasse (b+): " + "; ".join(f"Kante {r[1]} kappa {r[2]}: stat. {r[3]} (theta_ab {r[4]})" for r in resb))
    pr("  (i) je Kopie eigenes theta_c, Klasse (c+): " + "; ".join(f"Kante {r[1]} kappa {r[2]}: stat. {r[3]} (theta_ab {r[4]})" for r in res))

# ================================================================== K3
banner("K3  Zerlegung von M (Teil 1, Teil 2, Summe) in S, T, C, U~ (Zirkulanten); Aequivarianz unter Pi; Traeger; Vorzeichen und Staerke (g = +3/16, kappa = 1)")
def Hall(S, c, th, g): return S.H1(c, th, g), S.H2(c, th, g), S.H1(c, th, g) + S.H2(c, th, g)
def frm(s): return "H = 0" if s is None else f"n2 {s['n2']:.4e}: S {s['S']:.4f}, T {s['T']:.1e}, C {s['C']:.1e}, Zirk {s['Z']:.4f} (davon U~ {s['U']:.4f}), Rest {s['rest']:.1e}"
for ln, dn in SETS:
    S = Setup(ln, dn); tabs = [thab(a, b, S.dv) for (a, b) in EDGES]; pr(f"\n--- {ln}, delta {dn} ---")
    for lab, sg in (("a", 1), ("b", 1), ("c", 1)):
        c = cls(lab, S, s=sg)
        for tn, th in (("theta = theta_(0,1)", tabs[0]), ("theta = 0.7", 0.7)):
            H1, H2, Hs = Hall(S, c, th, G0)
            pr(f"  Klasse ({lab}{'+' if lab!='a' else ''}), {tn}: ||M||^2 = {np.sum(np.abs(Hs)**2):.4e}")
            for nm, H in (("Teil 1", H1), ("Teil 2", H2), ("Summe ", Hs)):
                pr(f"     {nm}: {frm(split(H))}; Traeger Kanten (0,1),(1,2),(2,0)/Diag: {None if edge_shares(H) is None else [round(x,4) for x in edge_shares(H)]}")
    # Aequivarianz: M(Pi c, theta + 2pi/3) = Pi M(c, theta) Pi^T; und M(c, theta + 2 pi/3) fuer Pi-invariante Klasse (b)
    wst = 0.0; wst1 = 0.0; wst_b = 0.0; wst_c_inv = 0.0
    for _ in range(40):
        rg = np.random.default_rng(); c = rg.normal(size=3) + 1j * rg.normal(size=3); th = rg.uniform(0, 2 * math.pi)
        for nm in ("H1", "H2"):
            Ha = getattr(S, nm)(PP @ c, th + TWO3, G0); Hb = PP @ getattr(S, nm)(c, th, G0) @ PP.T
            wst = max(wst, np.abs(Ha - Hb).max())
        Hs0 = S.H1(c, th, G0); Hs1 = S.H1(PP @ c, th, G0); wst1 = max(wst1, np.abs(Hs1 - PP @ Hs0 @ PP.T).max())      # theta fest
    cb = cls("b", S)
    for th in (0.3, 1.1):
        for nm in ("H1", "H2"):
            wst_b = max(wst_b, np.abs(getattr(S, nm)(cb, th + TWO3, G0) - PP @ getattr(S, nm)(cb, th, G0) @ PP.T).max())
    pr(f"  Aequivarianz (Zufalls-c, theta): M(Pi c, theta + 2pi/3) = Pi M(c,theta) Pi^T: max Rest {wst:.1e} (Teil 1 und 2); gleiche Gleichung bei festem theta: {wst1:.2f}; Klasse (b) (Pi-invariant bis Phase) M(c, theta + 2pi/3) = Pi M(c, theta) Pi^T: max Rest {wst_b:.1e}")
# Vorzeichen und Staerke: Kante (a,b), c = (e_a + i e_b)/sqrt2 (kappa = 2 Im(c^_a c_b) = +1), theta = theta_ab (+ pi)
pr("\n  Vorzeichen/Staerke: c = (e_a + i e_b)/sqrt2 (kappa = +1), g = +3/16 (kappa_Spannung = 1), Referenz R_ab = transfer(compress(L(U_aU_b)))[0] (k738-Konvention A -> iA).")
for ln, dn in SETS:
    S = Setup(ln, dn); out = []
    for (a, b) in EDGES:
        c = np.zeros(3, complex); c[a] = 1 / math.sqrt(2); c[b] = 1j / math.sqrt(2); kap = 2 * np.imag(np.conj(c[a]) * c[b])
        R = transfer(compress(Lmat(mul(S.U[a], S.U[b])), S.U))[0]; sR = split(R)
        for tnm, th in (("theta_ab", thab(a, b, S.dv)), ("theta_ab+pi", thab(a, b, S.dv) + math.pi)):
            H1 = S.H1(c, th, G0); s1 = split(H1)
            lam = np.real(np.sum(np.conj(R) * H1)) / np.real(np.sum(np.conj(R) * R))     # H1 = lam R ?
            resid = np.abs(H1 - lam * R).max(); sd = float(np.dot(s1["Svec"], sR["Svec"]) / (np.linalg.norm(s1["Svec"]) * np.linalg.norm(sR["Svec"])))
            out.append(f"({a},{b}) {tnm}: H1 = {lam:+.6f} R (Rest {resid:.1e}), cos(S1, S_R) = {sd:+.6f}, lam/(2 g kappa) = {lam/(2*G0*kap):+.6f}, S-Anteil H1 {s1['S']:.4f}")
    pr(f"  {ln:14s} delta {dn:9s}: " + " | ".join(out[:2]) + " ...")
    for o in out[2:]: pr("      " + o)
pr("  Staerke: H1 = 2 g kappa_e cos^2(theta - theta_ab) R_ab (Teil 1 aendert sich unter theta -> theta + pi nicht: X und Gamma wechseln beide das Vorzeichen; das Vorzeichen folgt aus kappa_e = 2 Im(c^_a c_b), also aus der Phasen-Orientierung des Zustands; kappa_e = 2 Im(c^_a c_b), |kappa_e| <= |c|^2); weitere feste Zahl ausser 2 (aus der Quadrierung) und der Normierung von R_ab ist im Ergebnis nicht enthalten (Pruefung unten).")
bad = 0.0
for ln, dn in SETS:
    S = Setup(ln, dn)
    for _ in range(30):
        rg = np.random.default_rng(); th = rg.uniform(0, 2 * math.pi); a, b = EDGES[rg.integers(3)]; c = np.zeros(3, complex); c[a] = rg.normal() + 1j * rg.normal(); c[b] = rg.normal() + 1j * rg.normal()
        kap = 2 * np.imag(np.conj(c[a]) * c[b]); R = transfer(compress(Lmat(mul(S.U[a], S.U[b])), S.U))[0]
        bad = max(bad, np.abs(S.H1(c, th, G0) - 2 * G0 * kap * math.cos(th - thab(a, b, S.dv)) ** 2 * R).max())
pr(f"  Probe Zwei-Kopien-Zustaende, beliebiges c, theta: max |H1 - 2 g kappa cos^2(theta - theta_ab) R_ab| = {bad:.1e}  (3 Lagen x 2 delta x 30)")
banner("Eigene Wahlen und Grenzen")
pr("  W1: |J|^2 mit Hermitescher Form (positiv); J^mu ist rein imaginaer, J.J ohne Konjugation wuerde -g|J|^2 geben (Vorzeichen von g und Teil 1 kehrt um).\n  W3: Brannen-Amplitude r_k = 1 + sqrt2 cos(d + 2pi k/3), d = delta der Lage; Klasse (a) o_k = cos(d + 2 pi k/3). Keine Rueckwaerts-Anpassung; Schwellen unveraendert.\n  Teil 2 ist nicht Teil der 'Symbol = Strom'-Regel; Teil 2 hat positive Hermitesche Form 2g sum v v^dagger.")
pr("Fertig.")
