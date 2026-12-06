"""k738 (Test H507): Liefert ein Term des Bestands mit zwei Generationsfeldern verschiedener Kopien die Kopplung in der Lage der Daten?
Rechenteil K0-K2 gemaess Vorab_H507.md, OHNE Urteil.  Aufruf aus diesem Ordner: python3 k738_zwei_kopien_h507.py > k738_out.txt 2> k738_err.txt
Bausteine (relative Pfade, per exec, Ausgabe unterdrueckt): k737 (ganze Datei: Kompression, Zerlegung, Lagen, U_k, const_analysis, pair_analysis),
  k517 (bis zur Marke: PSI, autom, frame, both, aut_defect; Kopien-Umlauf tau = psi g).
Wahlen: (C) als reelle Operatoren auf R^16: H_theta(k) = sum_mu k_mu i Gamma_mu, Gamma reell antisymmetrisch; der Faktor i wird ausgeklammert:
  {H_a,H_b} = -{A,B}, [H_a,H_b] = -[A,B] mit A = sum k_mu Gamma_mu(theta_a), B = sum k'_mu Gamma_mu(theta_b) (reell). Kompression mit reellen U_a (identisch zur
  komplexen Kompression U^dagger Op U), danach wie k737: symm. Teil bleibt, antisymm. Teil A -> iA (S8).  Impulse (i) k = n_a, k' = n_b (Imaginaerteil des Feldes, 8. Komponente 0),
  (ii) feste Zufallsimpulse (|k| = 1 in R^8, mit 8. Komponente), je Paar (a,b) eigene Ziehung.  theta_a = 2 pi a/3 - delta.
Aequivarianz: Pi = zyklische Permutation Pi e_j = e_(j+1) (ohne Vorzeichen; das ist tau in der Basis U_k, wenn tau U_k = U_(k+1)); zusaetzlich mit Vorzeichen km.T (k737-Zirkulantenbasis).
"""
import io, os, sys, math, itertools, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
np.set_printoptions(linewidth=200, precision=6, suppress=False)
deg = np.degrees
def banner(s): print("\n" + "=" * 118 + "\n" + s + "\n" + "=" * 118, flush=True)
def run_part(path, marker=None, name="part", quiet=True):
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
N737 = run_part(P("c1_feldgleichung_h506", "k737_c1_feldgleichung_h506.py"), None, "k737")
N517 = run_part(P("bilder_zusammen_h300", "k517_test_h300.py"), 'print("=" * 110); print("H300 (k517)', "k517_aufbau")
g_ = lambda k: N737[k]
Lmat, compress, transfer, const_analysis, pair_analysis = (g_(k) for k in ("Lmat", "compress", "transfer", "const_analysis", "pair_analysis"))
LAGEN, DELTAS, Ufield, UKS, CIRC, km, mul, HS, nrm, E16 = (g_(k) for k in ("LAGEN", "DELTAS", "Ufield", "UKS", "CIRC", "km", "mul", "HS", "nrm", "E16"))
uf, fit, circcols, cols_general = g_("fit"), g_("fit"), g_("circcols"), g_("cols_general")
PSI, autom, both, aut_defect, unit = (N517[k] for k in ("PSI", "autom", "both", "aut_defect", "unit"))
PHI0 = 0.0395773407
TOL = 1e-12
LANES = list(LAGEN.keys())
DEL = {"pi/12": math.pi / 12, "pi/12-phi": math.pi / 12 - PHI0}
PP = np.roll(np.eye(3), 1, axis=0)                 # Pi e_j = e_(j+1): Spalte j hat die 1 in Zeile j+1
TS = km.T.astype(float)                           # k737-Zirkulantenbasis mit Vorzeichen
PIS = {"Pi (zykl., ohne Vorz.)": PP, "T=km.T (mit Vorz.)": TS, "T^-1": TS.T}
LAB = ["a", "b", "c"]
def conjx(x): y = -x.copy(); y[0] = x[0]; return y
def pr(*a, **k): print(*a, **k, flush=True)
E2 = np.eye(16)

# ---------------------------------------------------------------- Operatoren
def Gam(theta):                                    # Gamma_i = L(u_theta(e_i)), i = 1..7; Gamma_8 = L(e8); u(th,q) = (cos th q, sin th q)
    u = N737["u"] if "u" in N737 else None
    return [Lmat(u(theta, E2[i])) for i in range(1, 8)] + [Lmat(E2[8])]
def Hs(theta, kvec, GM=None):                      # reeller Anteil A = sum k_mu Gamma_mu (H = i A)
    GM = GM or Gam(theta); return sum(kvec[m] * GM[m] for m in range(8))
def kfield(Un): return np.concatenate([Un[1:8], [0.0]])      # Imaginaerteil des Feldes als Impuls (8. Komponente 0)
def ops_for(U, trip, a, b, rng, th_a, th_b):
    La, Lb = Lmat(U[a]), Lmat(U[b]); Uab = mul(U[a], U[b]); Lab = Lmat(Uab)
    ops = {"A  L(Ua)L(Ub)": La @ Lb, "L(UaUb)": Lab, "B  L(Ua)L(Ub)-L(UaUb)": La @ Lb - Lab}
    A_, B_ = Hs(th_a, kfield(trip[a]) * 1.0), Hs(th_b, kfield(trip[b]) * 1.0)
    ops["C+ {Ha,Hb} k=n"] = -(A_ @ B_ + B_ @ A_); ops["C- [Ha,Hb] k=n"] = -(A_ @ B_ - B_ @ A_)
    k1, k2 = rng.normal(size=8), rng.normal(size=8); k1 /= np.linalg.norm(k1); k2 /= np.linalg.norm(k2)
    A2, B2 = Hs(th_a, k1), Hs(th_b, k2)
    ops["C+ {Ha,Hb} k zuf."] = -(A2 @ B2 + B2 @ A2); ops["C- [Ha,Hb] k zuf."] = -(A2 @ B2 - B2 @ A2)
    return ops
OPNAMES = ["A  L(Ua)L(Ub)", "L(UaUb)", "B  L(Ua)L(Ub)-L(UaUb)", "C+ {Ha,Hb} k=n", "C- [Ha,Hb] k=n", "C+ {Ha,Hb} k zuf.", "C- [Ha,Hb] k zuf."]
EQOPS = OPNAMES[:5]                                # fuer k zuf. keine Aequivarianz erwartet (Impulse werden nicht mitgedreht), wird dennoch berichtet

def support(M, tol=TOL): return [(i, j) for i in range(3) for j in range(3) if abs(M[i, j]) > tol]
def where(R, a, b):
    """Anteil von ||R||^2 auf: Kante {a,b} (Nichtdiagonale), andere Kanten (Nichtdiagonale), Diagonale a,b, Diagonale c."""
    n2 = float(np.real(np.sum(np.abs(R) ** 2)))
    if n2 < 1e-24: return None
    c = 3 - a - b; w = np.abs(R) ** 2
    return dict(kante_ab=(w[a, b] + w[b, a]) / n2, andere_kanten=(w[a, c] + w[c, a] + w[b, c] + w[c, b]) / n2, diag_ab=(w[a, a] + w[b, b]) / n2, diag_c=w[c, c] / n2)
def circ_split(H):
    cc = [HS(m, H) for m in CIRC]; circ = sum(c * m for c, m in zip(cc, CIRC)); return circ, H - circ

# ---------------------------------------------------------------- tau
def find_tau(trip, delta, label):
    n = [t[:8] for t in trip]; U = Ufield(delta, trip)
    out = []
    try_g = []
    if label.startswith("(N)"):
        try_g.append(("autom e1->e2->e4", both(autom((n[0], n[1], n[2]), (n[1], n[2], n[0])))))
    else:
        n0, n1, n2 = n
        Hperp = [E2[i][:8] for i in range(1, 8) if abs(np.dot(E2[i][:8], n0)) + abs(np.dot(E2[i][:8], n1)) + abs(np.dot(E2[i][:8], n2)) < 1e-12]
        m0 = Hperp[0]
        gG = lambda c: both(autom((n0, n1, m0), (n1, n2, unit(sum(ci * h for ci, h in zip(c, Hperp))))))
        from scipy.optimize import minimize
        rr = np.random.default_rng(738); seen = {}
        for _ in range(120):
            r = minimize(lambda c: np.sum((np.linalg.matrix_power(gG(c), 3) - np.eye(16)) ** 2), rr.normal(size=len(Hperp)), method="BFGS", options={"gtol": 1e-12})
            if r.fun < 1e-16:
                g16 = gG(r.x); w = np.linalg.eigvals(g16[:8, :8][1:, 1:]); fx = int(np.sum(np.abs(w - 1) < 1e-6))
                seen.setdefault(fx, g16)
        for fx, g16 in sorted(seen.items()): try_g.append((f"g mit festem Raum dim {fx}", g16))
        if not try_g: pr(f"    {label}: keine Loesung g der Ordnung 3 gefunden")
    for nm, g16 in try_g:
        tau = PSI @ g16
        # Delta-Abhaengigkeit: U_k = u(2 pi k/3 - delta, n_k); tau u(th, n_k) = u(th + 2pi/3, g n_k)
        res = max(np.abs(tau @ U[k] - U[(k + 1) % 3]).max() for k in range(3))
        out.append((nm, res, aut_defect(tau), np.allclose(np.linalg.matrix_power(tau, 3), np.eye(16))))
    return out

# ================================================================== K0
banner("K0  Kontrolle: tau U_k = U_(k+1); L(U_a)L(U_b) gegen k737 (K3-Tabelle)")
TAUOK = {}
for ln in LANES:
    for dn, dv in DEL.items():
        res = find_tau(LAGEN[ln], dv, ln)
        TAUOK[(ln, dn)] = min([r[1] for r in res]) if res else None
        for nm, r, d, o3 in res:
            pr(f"  {ln}, delta {dn}: tau = psi * ({nm}): max|tau U_k - U_(k+1)| = {r:.1e}, Automorphismus-Defekt tau {d:.1e}, tau^3 = 1: {o3}")
K3 = N737["K3"]
dmax = 0.0; shares = []
for ln in LANES:
    for dn, dv in DEL.items():
        U = Ufield(dv, LAGEN[ln]); rng0 = np.random.default_rng(1)
        for a in range(3):
            for b in range(3):
                M = compress(Lmat(U[a]) @ Lmat(U[b]), U); H = transfer(M)[0]
                ref = K3[(ln, dn, "LL", a, b)]
                with contextlib.redirect_stdout(io.StringIO()): mine = const_analysis("x", H)
                if ref.get("n2", 0) < 1e-24 and mine.get("n2", 0) < 1e-24: continue
                for k_ in ("n2", "S", "T", "C", "Z", "rest"):
                    dmax = max(dmax, abs(ref[k_] - mine[k_]))
print(f"  Nachrechnung aller L(U_a)L(U_b) (3 Lagen, 2 delta, 9 Paare) gegen K3 aus k737: max Abweichung von ||H||^2 und Anteilen S,T,C,Z,Rest: {dmax:.1e}")
U = Ufield(math.pi / 12, LAGEN["(N) e1,e2,e4"]); M01 = compress(Lmat(U[0]) @ Lmat(U[1]), U)
print(f"  Bezug k737_out.txt Zeile 448/449: (N), delta pi/12: L(U_0)L(U_1): ||M_sym|| {np.linalg.norm(0.5*(M01+M01.T)):.3e}, ||M_anti|| {np.linalg.norm(0.5*(M01-M01.T)):.3e}, ||H||^2 = {np.real(HS(*(2*[transfer(M01)[0]]))):.6e}  (k737: 0, 1.414e+00, 2.000000e+00)")

# ================================================================== K1 / K2 Paare
banner("K1  Kandidaten (A)-(C), alle Paare (a,b), Lagen, delta: Kompression, Traeger, Symmetrie, Zerlegung, Lage des Nicht-Zirkulanten-Teils")
RES = {}; EQ = {}
for ln in LANES:
    trip = LAGEN[ln]
    for dn, dv in DEL.items():
        U = Ufield(dv, trip); th = [2 * math.pi * k / 3 - dv for k in range(3)]
        pr(f"\n--- Lage {ln}, delta = {dn} ({deg(dv):.6f} Grad) ---")
        Hall = {}
        for a in range(3):
            for b in range(3):
                rng = np.random.default_rng(7380 + 3 * a + b)
                ops = ops_for(U, trip, a, b, rng, th[a], th[b])
                for on in OPNAMES:
                    M = compress(ops[on], U); H, ns_, na_ = transfer(M); Hall[(a, b, on)] = (M, H)
                    ctrl = "  [Kontrolle a=b]" if a == b else ""
                    pr(f" ({a},{b}) {on}{ctrl}: ||M_sym|| {ns_:.3e}, ||M_anti|| {na_:.3e}; Traeger M (|.|>1e-12): {support(M)}")
                    if ns_ ** 2 + na_ ** 2 < 1e-24: pr("      H = 0"); RES[(ln, dn, a, b, on)] = dict(n2=0.0); continue
                    r = const_analysis(f"({a},{b}) {on}", H); RES[(ln, dn, a, b, on)] = r
                    circ, R = circ_split(H); wh = where(R, a, b) if a != b else None
                    if wh: pr(f"      Nicht-Zirkulanten-Teil R = H - Zirk.: Anteil ||R||^2 auf Kante {{a,b}} (Nichtdiag.) {wh['kante_ab']:.4f}, auf anderen Kanten (Nichtdiag.) {wh['andere_kanten']:.4f}, Diagonale a,b {wh['diag_ab']:.4f}, Diagonale c {wh['diag_c']:.4f}; Traeger R: {support(R)}")
        # --- K2 Paar-Aequivarianz
        pr(f"\n  K2 Paar-Aequivarianz  ||H[Op_(a+1,b+1)] - Pi H[Op_ab] Pi^T|| / ||H[Op_ab]||  (max ueber alle 9 Paare (a,b), a,b in Z3; Rest 0 wenn H[Op_ab]=0 und Nachbar 0)")
        for on in OPNAMES:
            row = []
            for pn, Pi in PIS.items():
                worst = 0.0
                for a in range(3):
                    for b in range(3):
                        H0 = Hall[(a, b, on)][1]; H1 = Hall[((a + 1) % 3, (b + 1) % 3, on)][1]
                        n0 = np.linalg.norm(H0); d = np.linalg.norm(H1 - Pi @ H0 @ Pi.T)
                        worst = max(worst, d / n0 if n0 > 1e-12 else d)
                row.append(f"{pn}: {worst:.2e}")
            EQ[(ln, dn, on)] = row; pr(f"   {on}: " + "; ".join(row))

# ================================================================== K2 Dublett-Summe
banner("K2  Dublett-Summe Op(u) = sum_c <u,u_c> Op_(a(c),b(c)): Zerlegung S/T/C/Zirkulanten/Rest; Aequivarianz H(Ru) = Pi H(u) Pi^T mit R u_c = u_(c+1)")
UKm = np.array([UKS[c] for c in range(3)])
Rrot = np.array([UKS[(c + 1) % 3] for c in range(3)]).T @ np.linalg.pinv(UKm.T)
pr(f"  R u_c = u_(c+1): Rest {np.abs(Rrot @ UKm.T - np.array([UKS[(c+1)%3] for c in range(3)]).T).max():.1e}, det R = {np.linalg.det(Rrot):+.6f}")
ASSIGN = {"Kante gegenueber c: (a,b) = (c+1,c+2)": lambda c: ((c + 1) % 3, (c + 2) % 3), "Kante durch c, feste Orientierung: (a,b) = (c,c+1)": lambda c: (c, (c + 1) % 3)}
DUB = {}
for ln in LANES:
    for dn, dv in DEL.items():
        U = Ufield(dv, LAGEN[ln]); th = [2 * math.pi * k / 3 - dv for k in range(3)]
        Hs_ = {}
        for a in range(3):
            for b in range(3):
                rng = np.random.default_rng(7380 + 3 * a + b); ops = ops_for(U, LAGEN[ln], a, b, rng, th[a], th[b])
                for on in EQOPS: Hs_[(a, b, on)] = transfer(compress(ops[on], U))[0]
        pr(f"\n--- Lage {ln}, delta = {dn} ---")
        for an, fa in ASSIGN.items():
            for on in EQOPS:
                Hc = [Hs_[(*fa(c), on)] for c in range(3)]
                Hp = [sum(UKS[c][j] * Hc[c] for c in range(3)) for j in range(2)]
                Hf = lambda uu: uu[0] * Hp[0] + uu[1] * Hp[1]
                eqs = {}
                for pn, Pi in PIS.items():
                    w = 0.0
                    for e_ in (np.array([1.0, 0]), np.array([0, 1.0])): w = max(w, np.abs(Hf(Rrot @ e_) - Pi @ Hf(e_) @ Pi.T).max())
                    eqs[pn] = w
                nrmH = max(np.abs(Hp[0]).max(), np.abs(Hp[1]).max())
                pr(f" [{an}] {on}:  max|H(e)| = {nrmH:.3e};  Aequivarianz-Rest max|H(R e_j) - Pi H(e_j) Pi^T|: " + ", ".join(f"{k}: {v:.2e}" for k, v in eqs.items()))
                DUB[(ln, dn, an, on)] = (Hp, eqs)
                pair_analysis("Dublett-Summe", Hp)
banner("Benutzte Eingaben")
print("""  Aus dem Bestand: Sedenionen, U_k, Lagen (N),(G+),(G-), delta (k737/k736/H505), tau = psi g (k517/H300), Gamma_i(theta) = L(u_theta(e_i)), Gamma_8 = L(e8) (k487/H270),
  Kompression <U_a, Op U_b> und Uebertragung A -> iA (k737/H506, S8), Zerlegung S, T, C, Zirkulanten (k732/k737).  Neu benannt fuer den Test: Op = L(U_a)L(U_b), L(U_a)L(U_b) - L(U_aU_b),
  {H_a,H_b}, [H_a,H_b] als Kandidaten, Dublett-Summen mit zwei Zuordnungen Kante <-> c, Pi = zyklische Permutation (mit und ohne Vorzeichen).
  Schwellen: 1e-12 (Traeger, T/C-Anteile, Aequivarianz), S-Anteil > 0.1 (Vorab); keine Schwelle geaendert.""")
print("Fertig.")
