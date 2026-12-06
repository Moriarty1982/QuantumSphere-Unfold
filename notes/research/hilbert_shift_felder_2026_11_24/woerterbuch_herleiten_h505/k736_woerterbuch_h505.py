"""k736 (Test H505): Folgt das Kanten-Woerterbuch (und "nur Stroeme") aus der Produktregel der Kopien?  Rechenteil K0-K3 gemaess Vorab_H505.md, OHNE Urteil.
Aufruf aus diesem Ordner: python3 k736_woerterbuch_h505.py > k736_out.txt 2> k736_err.txt
Bausteine (relative Pfade, per exec bis zu einer Marke, Ausgabe unterdrueckt):
  k481 (woerterbuch_g2_h264): mul, conj, u, E8, cross (Sedenionen, Kopienfelder), Formel H264.
  k510 (lage_generationen_h293): Strukturtensor-Produkt, u, Lagen (N), (G+), (G-), resid/loes (Pruefgleichung), bis vor "T1".
  k732 (gsym_ausschluss_h501): LBAS (S,T,C), Lval, Dd, T, abc, HS, nrm (Aufbau vor "# === K0").
  PR 790 (k735c/k735e, Zweig origin/claude/project-thread-wivypz, nicht auf main): Fassungen F1 (nur m*U~), F2 ({1,U~}), F3s (spurfrei, ohne Einheit),
  F3 (alle Zirkulanten), Basis Kantenbetrag s_ab / Orts-Kopplung Pi_a - Pi_b; Definitionen von Hand uebernommen (Zirkulanten 1, T+T^2, U~ = i(T-T^2)).
sympy: exakte Teile (K1 Formel mit symbolischen theta_a, theta_b und symbolischen Vektoren p, q); numpy: Zahlen.
"""
import io, os, sys, math, itertools, contextlib
import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
deg, rad = np.degrees, np.radians
np.set_printoptions(linewidth=200, precision=6, suppress=False)
R2, R3 = math.sqrt(2), math.sqrt(3)
PHI0 = 0.0395773407                      # Eingabe der Aufgabe (Registerwert)
def banner(s): print("\n" + "=" * 118 + "\n" + s + "\n" + "=" * 118, flush=True)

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
N481 = run_part(os.path.join(HERE, "..", "woerterbuch_g2_h264", "k481_test_h264.py"), '\nprint("=" * 100); print("H264 (k481)', "k481_aufbau")
N510 = run_part(os.path.join(HERE, "..", "lage_generationen_h293", "k510_test_h293.py"), '\nprint("\\nT1 (nicht blind)', "k510_aufbau")
N732 = run_part(os.path.join(HERE, "..", "gsym_ausschluss_h501", "k732_gsym_ausschluss_h501.py"), "# ================================================================== K0", "k732_aufbau")
mul481, u481, cross481 = N481["mul"], N481["u"], N481["cross"]
mul, u, e, resid, loes, ALL, TT = N510["mul"], N510["u"], N510["e"], N510["resid"], N510["loes"], N510["ALL"], N510["TT"]
LBAS, Lval, Dd, km, HS, nrm = (N732[k] for k in ("LBAS", "Lval", "Dd", "km", "HS", "nrm"))
Tn, T2n = km.T.astype(complex), (km.T @ km.T).astype(complex)
print("=" * 118); print("H505 (k736)  Kanten-Woerterbuch aus der Produktregel der Kopien?  K0-K3 (Rechenteil, ohne Urteil)"); print("=" * 118)
print(f"  Registerwert phi: Eingabe {PHI0}, k732/k525 P0['phi'] = {km.P0['phi']:.10f} (Differenz {abs(PHI0-km.P0['phi']):.1e}); Aufgabe benutzt {PHI0}.")
LAGEN = {"(N) e1,e2,e4": ALL["(N) e1, e2, e4"], "(G+) n2=+n0n1": ALL["(G) n2 = +n0 n1"], "(G-) n2=-n0n1": ALL["(G) n2 = -n0 n1"]}
D12 = math.pi / 12
DELTAS = {"0": 0.0, "pi/12": D12, "pi/12-phi": D12 - PHI0}
TOL = 1e-12            # Kriterium "exakt" (Rest)
TOCC = 1e-9            # ab hier "tritt auf" fuer den Aufbau von B (Rechenrauschen ~1e-16)
def Ufield(delta, trip): return [u(2 * math.pi * k / 3 - delta, trip[k]) for k in range(3)]
def split(v):
    """v (16) -> Kernteil (v[0], v[8]) und Nicht-Kern-Teil (x[1:], y[1:])."""
    nk = v.copy(); nk[0] = 0; nk[8] = 0
    return (v[0], v[8]), nk
def plane(nk):
    """Liegt nk in genau einer Ebene span{u(theta, .)}?  Rueckgabe: Rest (zweiter Singulaerwert), theta mod 180 Grad, Amplitude."""
    Mx = np.array([nk[1:8], nk[9:16]]).T
    U_, s_, Vt = np.linalg.svd(Mx, full_matrices=False)
    cth, sth = Vt[0]
    th = math.degrees(math.atan2(sth, cth)) % 180.0
    return s_[1], th, s_[0]
def modpi(x): return x % 180.0

# ================================================================== K0
banner("K0  Kontrolle: Formel H264 (k481), Produktformel fuer allgemeine Winkel, U_k und Y_ab aus k510, Loesbarkeit der Pruefgleichung (k510 T2)")
rng = np.random.default_rng(736)
def rim():
    q = rng.normal(size=8); q[0] = 0; return q
TH = [0, 2 * math.pi / 3, 4 * math.pi / 3]
worst = 0.0
for a in range(3):
    for b in range(3):
        if a == b: continue
        c = 3 - a - b
        for _ in range(200):
            p, q = rim(), rim()
            com = mul481(u481(TH[a], p), u481(TH[b], q)) - mul481(u481(TH[b], q), u481(TH[a], p))
            pred = 2 * u481(TH[c], cross481(p, q)) - 2 * (p @ q) * math.sin(TH[b] - TH[a]) * N481["E8"]
            worst = max(worst, np.abs(com - pred).max())
print(f"  (a) H264: [u_a(p), u_b(q)] = 2 u_c(p x q) - 2 (p.q) sin(th_b - th_a) e8: max Rest ueber 6 Paare x 200 Stichproben: {worst:.1e}   (Schwelle {TOL:g}; k481 mul)")
worst = 0.0
for _ in range(1000):
    ta, tb = rng.uniform(0, 2 * math.pi, 2); p, q = rim(), rim()
    P = mul481(u481(ta, p), u481(tb, q))
    pred = u481(-(ta + tb), cross481(p, q)); pred[0] += -(p @ q) * math.cos(ta - tb); pred[8] += -(p @ q) * math.sin(tb - ta)
    worst = max(worst, np.abs(P - pred).max())
print(f"  (b) Produktformel (aus Cayley-Dickson hergeleitet) u(ta,p) u(tb,q) = -(p.q)(cos(ta-tb) + sin(tb-ta) e8) + u(-(ta+tb), p x q), beliebige ta, tb: max Rest 1000 Stichproben: {worst:.1e}")
mulchk = 0.0
for _ in range(50):
    x, y = rng.normal(size=16), rng.normal(size=16); mulchk = max(mulchk, np.abs(mul(x, y) - mul481(x, y)).max())
print(f"  (c) Produkt k510 (Strukturtensor) gegen k481 (rekursiv), 50 Zufallspaare: {mulchk:.1e}")
print("  (d) U_k = u(2 pi k/3 - delta, n_k) (k510) und Y_ab = 1/2 [U_a, U_b] gegen u(2 pi c/3 + 2 delta, n_a n_b), c = dritte Kopie; Rest je Lage und delta (max ueber Kanten); k510 T2: loesendes sigma bei delta = pi/12:")
for ln, trip in LAGEN.items():
    row = []
    for dn, dv in DELTAS.items():
        U = Ufield(dv, trip); rr = 0.0
        for (a, b) in ((0, 1), (1, 2), (0, 2)):
            Y = 0.5 * (mul(U[a], U[b]) - mul(U[b], U[a])); c = 3 - a - b
            rr = max(rr, np.abs(Y - u(2 * math.pi * c / 3 + 2 * dv, mul(trip[a], trip[b]))).max())
        row.append(f"delta={dn}: {rr:.1e}")
    print(f"     {ln}: " + "; ".join(row) + f";  loesend sigma bei pi/12: {loes(D12, trip)}  (k510 T2: (N) [1], (G) [-1])  bei pi/12 - phi: {loes(D12 - PHI0, trip)}")
print("  Orthonormalitaet der n_k (Gram, max Abweichung von 1): " + "; ".join(f"{ln}: {np.abs(np.array([[a @ b for b in t] for a in t]) - np.eye(3)).max():.1e}" for ln, t in LAGEN.items()))

# ================================================================== K1 exakt
banner("K1 exakt (sympy)  Produkt u(ta,p) u(tb,q) mit symbolischen ta, tb und symbolischen imaginaeren Oktonionen p, q (je 7 Komponenten), Cayley-Dickson")
def sconj(x): y = [-t for t in x]; y[0] = x[0]; return y
def smul(x, y):
    n = len(x)
    if n == 1: return [x[0] * y[0]]
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    ac = smul(a, c); db = smul(sconj(d), b); da = smul(d, a); bc = smul(b, sconj(c))
    return [ac[i] - db[i] for i in range(h)] + [da[i] + bc[i] for i in range(h)]
ta_, tb_ = sp.symbols("ta tb", real=True)
ps = [0] + list(sp.symbols("p1:8", real=True)); qs = [0] + list(sp.symbols("q1:8", real=True))
def su(th, q8): return [sp.cos(th) * t for t in q8] + [sp.sin(th) * t for t in q8]
P_ex = smul(su(ta_, ps), su(tb_, qs))
cr = smul(ps, qs); cr[0] = 0                         # p x q (Imaginaerteil des Oktonionprodukts)
pq = sum(ps[i] * qs[i] for i in range(8))
pred_ex = [sp.Integer(0)] * 16
pu = su(-(ta_ + tb_), cr)
for i in range(16): pred_ex[i] = pu[i]
pred_ex[0] += -pq * sp.cos(ta_ - tb_); pred_ex[8] += -pq * sp.sin(tb_ - ta_)
rest_ex = [sp.simplify(sp.expand(P_ex[i] - pred_ex[i])) for i in range(16)]
print(f"  u(ta,p) u(tb,q) - [-(p.q)(cos(ta-tb) e0 + sin(tb-ta) e8) + u(-(ta+tb), p x q)] = 0 fuer alle 16 Komponenten (exakt, ta, tb, p, q symbolisch): {all(r == 0 for r in rest_ex)}")
print(f"  Folgerungen (exakt): p.q = 0  =>  Kernteil null und U_a U_b = u(-(ta+tb), p x q) = -U_b U_a (sym. Teil -(p.q)(...) faellt weg); a = b, |p| = 1: u(t,p)^2 = -|p|^2 e0 (kern, t-unabhaengig).")
sq = [sp.simplify(sp.expand(x)) for x in smul(su(ta_, ps), su(ta_, ps))]
print(f"  Kontrolle a = b symbolisch: u(t,p)^2 - (-(p.p)) e0 = 0: {all(sp.simplify(sq[i] - (-sum(ps[j]**2 for j in range(8)) if i == 0 else 0)) == 0 for i in range(16))}")

# ================================================================== K1 numerisch
banner("K1  Neun Produkte U_a U_b (beide Reihenfolgen): Kernteil (Komponenten 0, 8), Antisymmetrie, Ebene des Nicht-Kern-Teils, Kopie/Versatz")
SUM = {}      # fuer Zusammenfassung
PRODS = {}    # (delta-name, Lage) -> dict (a,b) -> Produktvektor
for dn, dv in DELTAS.items():
    for ln, trip in LAGEN.items():
        U = Ufield(dv, trip); Pm = {(a, b): mul(U[a], U[b]) for a in range(3) for b in range(3)}
        PRODS[(dn, ln)] = Pm
        print(f"\n  delta = {dn} ({deg(dv):.6f} Grad), Lage {ln}:")
        print("   a != b (je Kante a < b; c = dritte Kopie):  |Kern(U_aU_b)|, |Kern(U_bU_a)|, ||U_aU_b + U_bU_a||, ||NK(sym)||, Ebene-Rest (2. SW) des Nicht-Kern-Teils, theta mod 180 Grad, Betrag")
        wk = {"kern": 0.0, "antisym": 0.0, "plane": 0.0, "sym": 0.0}
        for (a, b) in ((0, 1), (1, 2), (0, 2)):
            c = 3 - a - b; Pab, Pba = Pm[(a, b)], Pm[(b, a)]
            ka, _ = split(Pab); kb, _ = split(Pba)
            kn_ab = math.hypot(*ka); kn_ba = math.hypot(*kb)
            anti = np.linalg.norm(Pab + Pba)
            sym_nk = np.linalg.norm(split(0.5 * (Pab + Pba))[1])
            _, nk = split(Pab); pr, th, amp = plane(nk)
            th_a, th_b = 2 * math.pi * a / 3 - dv, 2 * math.pi * b / 3 - dv
            cand_c = modpi(deg(2 * math.pi * c / 3 - dv)); cand_prod = modpi(deg(-(th_a + th_b))); cand_2d = modpi(deg(2 * math.pi * c / 3 + 2 * dv))
            versatz = ((th - deg(2 * math.pi * c / 3) + 90) % 180) - 90      # theta - 2 pi c/3 in (-90, 90]
            print(f"     ({a},{b}) c={c}: {kn_ab:.1e}, {kn_ba:.1e}, {anti:.1e}, {sym_nk:.1e}, {pr:.1e}, theta = {th:.6f}, |.| = {amp:.6f}  |  2pi c/3 - delta = {cand_c:.6f}; -(th_a+th_b) = {cand_prod:.6f}; 2pi c/3 + 2 delta = {cand_2d:.6f}; theta - 2pi c/3 = {versatz:+.6f} Grad = {versatz/deg(dv) if dv else float('nan'):+.4f} delta")
            wk["kern"] = max(wk["kern"], kn_ab, kn_ba); wk["antisym"] = max(wk["antisym"], anti); wk["plane"] = max(wk["plane"], pr); wk["sym"] = max(wk["sym"], sym_nk)
        print("   a = b: Kernteil (Komp 0, Komp 8) je k; max Differenz ueber k; ||Nicht-Kern||:")
        kd, nkr = [], 0.0
        for k in range(3):
            kk, nk = split(Pm[(k, k)]); kd.append(kk); nkr = max(nkr, np.linalg.norm(nk))
        kd = np.array(kd); dif = np.abs(kd - kd[0]).max()
        print(f"     Kern = {[tuple(float(t) for t in np.round(x, 12)) for x in kd]}; max Differenz ueber k {dif:.1e}; max ||Nicht-Kern|| {nkr:.1e}")
        SUM[(dn, ln)] = dict(wk, kdiff=dif, nkr=nkr)
print("\n  Zusammenfassung (max ueber die drei Kanten bzw. drei k): (a) Kern a!=b, Antisymmetrie-Rest, sym. Nicht-Kern, Ebene-Rest;  (b) Kern-Differenz ueber k, Nicht-Kern-Rest a=b")
for key, s in SUM.items():
    print(f"   delta {key[0]:9s} {key[1]:14s}: (a) {s['kern']:.1e}, {s['antisym']:.1e}, {s['sym']:.1e}, {s['plane']:.1e};  (b) {s['kdiff']:.1e}, {s['nkr']:.1e}")
print(f"  Schwelle {TOL:g}: (a) und (b) erfuellt in allen {len(SUM)} Faellen: {all(max(s.values()) < TOL for s in SUM.values())}")

print("\n  K1 (c)  Kontrolle mit nicht orthonormalen n_k (delta = pi/12; je Familie 20 Stichproben; Mittelwert / Maximum; Groessen wie oben):")
def randtrip(kind, rr):
    t = []
    for _ in range(3):
        v = np.zeros(16); v[1:8] = rr.normal(size=7)
        if kind == "einheit": v /= np.linalg.norm(v)
        t.append(v)
    return tuple(t)
for kind, lab in (("einheit", "zufaellige Einheitsvektoren (nicht orthogonal, |n_k| = 1)"), ("gauss", "zufaellige Gauss-Vektoren (weder orthogonal noch normiert)")):
    rr = np.random.default_rng(7360 if kind == "einheit" else 7361); acc = {k: [] for k in ("kern", "anti", "sym", "plane", "kdiff", "nkr", "gram")}
    for _ in range(20):
        trip = randtrip(kind, rr); U = Ufield(D12, trip); Pm = {(a, b): mul(U[a], U[b]) for a in range(3) for b in range(3)}
        acc["gram"].append(np.abs(np.array([[x @ y for y in trip] for x in trip]) - np.eye(3)).max() if kind == "einheit" else np.abs(np.array([[x @ y for y in trip] for x in trip])[np.triu_indices(3, 1)]).max())
        kn = max(math.hypot(*split(Pm[(a, b)])[0]) for (a, b) in ((0, 1), (1, 2), (0, 2)))
        an = max(np.linalg.norm(Pm[(a, b)] + Pm[(b, a)]) for (a, b) in ((0, 1), (1, 2), (0, 2)))
        sy = max(np.linalg.norm(split(0.5 * (Pm[(a, b)] + Pm[(b, a)]))[1]) for (a, b) in ((0, 1), (1, 2), (0, 2)))
        pl = max(plane(split(Pm[(a, b)])[1])[0] for (a, b) in ((0, 1), (1, 2), (0, 2)))
        kd = np.array([split(Pm[(k, k)])[0] for k in range(3)]); nk = max(np.linalg.norm(split(Pm[(k, k)])[1]) for k in range(3))
        for key, val in zip(("kern", "anti", "sym", "plane", "kdiff", "nkr"), (kn, an, sy, pl, np.abs(kd - kd[0]).max(), nk)): acc[key].append(val)
    print(f"   {lab}:")
    print("     " + "; ".join(f"{k}: {np.mean(v):.2e} / {np.max(v):.2e}" for k, v in acc.items()) + "   (kern = |Kern(U_aU_b)|, anti = ||U_aU_b + U_bU_a||, sym = ||NK(sym)||, plane = Ebenen-Rest, kdiff = Kern-Differenz ueber k bei a=b, nkr = Nicht-Kern bei a=b, gram = Abweichung der Gram-Matrix)")

# ================================================================== K2
banner("K2  Woerterbuch W: Produkte -> Matrizen; Bildraum B; Reste von L_Z(u_k) (Z = S, T, C) in (i) B, (ii) B + Zirkulanten-Fassungen, (iii) kantenweise/aequivariant")
def jm(a, b):
    M = np.zeros((3, 3), complex); M[a, b] = 1j; M[b, a] = -1j; return M
def smm(a, b):
    M = np.zeros((3, 3), complex); M[a, b] = M[b, a] = 1; return M
def Pi(a):
    M = np.zeros((3, 3), complex); M[a, a] = 1; return M
ONE = np.eye(3, dtype=complex); CS = Tn + T2n; UT = 1j * (Tn - T2n)      # Zirkulanten 1, T+T^2, U~ = i(T-T^2)
opp = lambda k: tuple(i for i in range(3) if i != k)
vec = lambda M: np.concatenate([np.asarray(M).real.ravel(), np.asarray(M).imag.ravel()])
def rest_real(P, mats):
    if not mats: return np.linalg.norm(vec(P)), None
    Bm = np.array([vec(m) for m in mats]).T; y = vec(P); c, *_ = np.linalg.lstsq(Bm, y, rcond=1e-12)
    return np.linalg.norm(y - Bm @ c), c
def rest_cplx(P, mats):
    if not mats: return np.linalg.norm(P), None
    Bm = np.array([m.ravel() for m in mats]).T; y = P.ravel(); c, *_ = np.linalg.lstsq(Bm, y, rcond=1e-12)
    return np.linalg.norm(y - Bm @ c), c
def rank_real(mats):
    return int(np.linalg.matrix_rank(np.array([vec(m) for m in mats]), tol=1e-9)) if mats else 0

print("  Woerterbuch W (fuer den Test gesetzt, aus H263/H264/S8): Kante {a,b} (a<b) = gegenueber c.  antisymmetrischer Nicht-Kern-Teil von U_aU_b -> J_ab = i(E_ab - E_ba);  symmetrischer Nicht-Kern-Teil -> s_ab = E_ab + E_ba;")
print("  Kernteil: Komponente 0 -> Einheit; Komponente 8 (e8) -> U~ = i(T - T^2) (Kontrolle: auch T + T^2);  a = b, Nicht-Kern -> Pi_a.  Auftreten ab Betrag > %g.\n" % TOCC)
IMG = {}   # Name -> Matrix
occ = {}
for (dn, ln), Pm in PRODS.items():
    if dn == "0": continue
    for a in range(3):
        for b in range(3):
            P = Pm[(a, b)]; (c0, c8), nk = split(P)
            tag = f"{dn}|{ln}|U{a}U{b}"
            if a != b:
                Pba = Pm[(b, a)]; A = split(0.5 * (P - Pba))[1]; S_ = split(0.5 * (P + Pba))[1]; lo, hi = min(a, b), max(a, b)
                if np.linalg.norm(A) > TOCC: IMG[f"J{lo}{hi}"] = jm(lo, hi); occ.setdefault(f"J{lo}{hi}", []).append(tag)
                if np.linalg.norm(S_) > TOCC: IMG[f"s{lo}{hi}"] = smm(lo, hi); occ.setdefault(f"s{lo}{hi}", []).append(tag)
            else:
                if np.linalg.norm(nk) > TOCC: IMG[f"Pi{a}"] = Pi(a); occ.setdefault(f"Pi{a}", []).append(tag)
            if abs(c0) > TOCC: IMG["1"] = ONE; occ.setdefault("1", []).append(tag)
            if abs(c8) > TOCC: IMG["U~"] = UT; IMG["T+T2 (Kontrolle e8)"] = CS; occ.setdefault("U~", []).append(tag)
print("  Tatsaechlich auftretende Bilder (delta = pi/12 und pi/12 - phi, drei Lagen, 9 Produkte je Fall); Anzahl der Faelle je Bild:")
for k, v in occ.items(): print(f"     {k:22s}: {len(v)} Faelle")
print("  nicht aufgetreten: " + ", ".join(n for n in ["J01", "J12", "J02", "s01", "s12", "s02", "Pi0", "Pi1", "Pi2", "1", "U~"] if n not in IMG) + "  (Kontroll-Bild e8 -> T+T^2 nur gebaut, falls e8 vorkommt)")
Bmats = [IMG[k] for k in IMG if k != "T+T2 (Kontrolle e8)"]; Bnames = [k for k in IMG if k != "T+T2 (Kontrolle e8)"]
print(f"  Bildraum B (ohne Kontrollbild): {Bnames}; reelle Dimension {rank_real(Bmats)}")
Bno1 = [IMG[k] for k in Bnames if k != "1"]
Bjs = [IMG[k] for k in Bnames if k[0] in "Js"]
FASS = {
    "(i)   B": Bmats,
    "(ii-a) B + U~  ('nur mU~', F1)": Bmats + [UT],
    "(ii-b) B + {1, U~} (F2)": Bmats + [ONE, UT],
    "(ii-c) B ohne 1 + {T+T^2, U~} (spurfrei, F3s)": Bno1 + [CS, UT],
    "(ii-d) B + {1, T+T^2, U~} (alle Zirkulanten, F3)": Bmats + [ONE, CS, UT],
}
UKS = [Dd.T @ np.eye(3)[k] for k in range(3)]
LZ = {z: [Lval(LBAS[z], UKS[k]) for k in range(3)] for z in "STC"}
print("\n  ||L_Z(u_k)|| (HS): " + ", ".join(f"{z}: " + ", ".join(f"{nrm(LZ[z][k]):.6f}" for k in range(3)) for z in "STC") + f";  ||L_Z(e_j)|| = 2 (K0 von k735); ||u_k|| = {np.linalg.norm(UKS[0]):.6f} (u_k = Dd^T e_k, ||u_k||^2 = 2/3)")
print("  Gram der Bilder (reell, Rang) und Lage von L_Z(u_k) in den Zirkulanten: " + ", ".join(f"{z}: HS(1, L) = {[float(round(HS(ONE, LZ[z][k]).real, 12)) for k in range(3)]}" for z in "STC"))
print("\n  (i), (ii)  Rest von L_Z(u_k) nach HS-Projektion auf den reellen Spann: absolut (relativ zu ||L_Z(u_k)||) je k = 0, 1, 2;  danach komplexer Spann (Kommas: reell | komplex)")
RESTAB = {}
for fn, mats in FASS.items():
    print(f"   {fn}  (reelle Dim {rank_real(mats)}):")
    for z in "STC":
        rr = [rest_real(LZ[z][k], mats)[0] for k in range(3)]; rc = [rest_cplx(LZ[z][k], mats)[0] for k in range(3)]
        RESTAB[(fn, z)] = (rr, rc)
        print(f"      {z}: reell " + ", ".join(f"{r:.6f} ({r / nrm(LZ[z][k]):.6f})" for k, r in enumerate(rr)) + " | komplex " + ", ".join(f"{r:.6f} ({r / nrm(LZ[z][k]):.6f})" for k, r in enumerate(rc)))
print("   Hinweis: komplexer Spann enthaelt i*J_ab (antihermitesch) usw.; hermitesche Matrix kann durch komplexe Koeffizienten naeher kommen.")
print("\n   Kantenbetrag / Orts-Kopplung (PR 790, k735c K3): zusaetzliche Bilder, die das Woerterbuch aus orthonormalen Produkten NICHT liefert (Diagnose, nicht Teil von W):")
SALL = [smm(*opp(k)) for k in range(3)]; DALL = [Pi(opp(k)[0]) - Pi(opp(k)[1]) for k in range(3)]; PALL = [Pi(k) for k in range(3)]
EXTRA = {"(ii-d) + Kantenbetrag s_ab (3 Kanten)": Bmats + [ONE, CS, UT] + SALL, "(ii-d) + Orts-Kopplung Pi_a (3 Orte)": Bmats + [ONE, CS, UT] + PALL,
         "(ii-d) + Kantenbetrag + Orts-Kopplung (= alles Hermitesche)": Bmats + [ONE, CS, UT] + SALL + PALL}
for fn, mats in EXTRA.items():
    print(f"   {fn} (reelle Dim {rank_real(mats)}): " + "; ".join(f"{z}: " + ", ".join(f"{rest_real(LZ[z][k], mats)[0]:.2e}" for k in range(3)) for z in "STC"))

print("\n  (iii)  kantenweise: L_Z(u_k) - b_k, b_k im Bild der Kante gegenueber k (aus B: J_opp(k) [und s_opp(k), falls aufgetreten]) + Zirkulanten-Fassung; Koeffizienten je k frei  |  gemeinsam: ein Koeffizient c (Stromanteil) und ein gemeinsamer Zirkulant fuer alle k")
def edge_img(k):
    a, b = opp(k); return [IMG[n] for n in (f"J{a}{b}", f"s{a}{b}") if n in IMG]
ZF = {"keine Zirkulante": [], "+ U~": [UT], "+ {1, U~}": [ONE, UT], "+ {T+T^2, U~} (spurfrei)": [CS, UT], "+ {1, T+T^2, U~}": [ONE, CS, UT]}
for zf, zm in ZF.items():
    print(f"   Zirkulanten: {zf}")
    for z in "STC":
        per_k = []
        for k in range(3):
            r, c = rest_real(LZ[z][k], edge_img(k) + zm); per_k.append(r)
        # gemeinsam: ein Koeffizient c fuer J_opp(k) in allen Bloecken und je ein gemeinsamer Zirkulant
        # Spalten: 1 Spalte fuer c (J_opp(k) in Block k), dazu je Zirkulant eine Spalte (gleiche Matrix in allen Bloecken)
        colJ = np.concatenate([vec(jm(*opp(k))) for k in range(3)])
        colZ = [np.concatenate([vec(m)] * 3) for m in zm]
        Bm = np.array([colJ] + colZ).T; y = np.concatenate([vec(LZ[z][k]) for k in range(3)])
        c_, *_ = np.linalg.lstsq(Bm, y, rcond=1e-12); rj = np.linalg.norm(y - Bm @ c_)
        print(f"      {z}: je k frei (abs, rel): " + ", ".join(f"{r:.6f} ({r / nrm(LZ[z][k]):.6f})" for k, r in enumerate(per_k)) + f"  | gemeinsam: Rest {rj:.6f} (rel {rj / np.linalg.norm(y):.6f}), c = {np.round(c_, 6).tolist()}")
print("\n  Kontrolle (iii) mit der PR-790-Basis je Kante {j, s, Pi_a - Pi_b} + Zirkulanten (F3s wie k735c R6; zeigt, welche Teile T, C auf der Kante brauchen):")
for z in "STC":
    for nm, extra in (("{j,s,Pi_a-Pi_b} + {T+T^2, U~}", [CS, UT]), ("{j,s,Pi_a-Pi_b} + {1, T+T^2, U~}", [ONE, CS, UT])):
        rs = [rest_real(LZ[z][k], [jm(*opp(k)), smm(*opp(k)), Pi(opp(k)[0]) - Pi(opp(k)[1])] + extra)[0] for k in range(3)]
        print(f"   {z} {nm}: rel Rest k = 0,1,2: " + ", ".join(f"{r / nrm(LZ[z][k]):.6f}" for k, r in enumerate(rs)))

# ================================================================== K3
banner("K3  Benutzte Eingaben")
print("""  Aus dem Bestand (Quelle): Kopienfelder u(theta, q) = (cos theta q, sin theta q), Kern span{1, e8}, Sedenionen (Cayley-Dickson) (k481, H264); Kopie = Generation (H265; Winkel 2 pi k/3);
  U_k = u(2 pi k/3 - delta, n_k), Y_ab = 1/2 [U_a, U_b] (H293, k510); orthonormale n_k (H298: Pruefgleichung); Lagen (N) e1,e2,e4 und (G) n2 = +- n0 n1 (k510); delta = pi/12 (Registerbaum), pi/12 - phi (phi = 0.0395773407, Eingabe);
  Matrixseite S, T, C = LBAS, Lval, u_k = Dd^T e_k, Zirkulanten 1, T+T^2, U~ = i(T-T^2) (k732, k735; H500/H501/H504); J_ab = i(E_ab - E_ba) (k510/k732); Kante {a,b} = gegenueber c (H263/H264).
  Fuer den Test gesetzt (nicht aus einem einzelnen Bestandssatz uebernommen): Woerterbuch W als lineare Abbildung der Produktanteile auf Matrizen (antisym -> J_ab, sym -> s_ab, e0 -> 1, e8 -> U~ bzw. T+T^2), mit e8 <-> i (S8/H295);
  ob die Kopplung (theta12-Stoerung, Kantenstroeme) als Produkt oder Kommutator der Generationsfelder gebaut ist: Eingabe des Tests (Fundstellen in k736_fundstellen.md);
  Fassungen des gemeinsamen Anteils (nur mU~, spurfrei, alle Zirkulanten) und Basis Kantenbetrag / Orts-Kopplung: aus PR 790 (k735c, k735e), von Hand uebernommen.
  Schwellen: exakt = Rest < 1e-12 (K1), 'tritt auf' ab 1e-9 (Aufbau von B), 'trennt' T, C > 1e-6 (Vorab); keine Schwelle geaendert.""")
print("Fertig.")
