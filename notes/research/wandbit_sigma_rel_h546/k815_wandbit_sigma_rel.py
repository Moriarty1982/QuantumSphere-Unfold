"""k815 (H546): Legt das Wand-Bit H540 die relative Orientierung sigma_rel (B4) fest?  Rechnung nach Vorab_H546_Wandbit_und_relative_Orientierung.md
(Schritte 1-6, V0).  OHNE Urteil.  Aufruf aus diesem Ordner:  python k815_wandbit_sigma_rel.py > k815_out.txt
Konstruktion der Wandalgebra und der 16 Einbettungen (Liste EMB) wie k498 (../hilbert_shift_felder_2026_11_24/sektor_seite_h281/k498_test_h281.py).
Vorzeichenkonvention (wie k498, dokumentiert): i = [[0,-1],[1,0]], j = diag(1,-1), k := j.i (= -i.j als Matrizen!), d.h. k498 hat i.j = -k;
die Vorab-Notiz schreibt 'ij = k'; hier gilt wie in k498 die Matrix-Definition k = j@i.  Die Klassifikation haengt davon nicht ab (k tritt nur in F2 = Ad(k) auf, Vorzeichen egal)."""
import contextlib, io, itertools, math, os, subprocess, time, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TOL = 1e-12
HDR = "=" * 140
np.set_printoptions(linewidth=200, suppress=True, precision=6)
print(HDR); print("H546 (k815)  Wand-Bit H540 und relative Orientierung sigma_rel  (Rechnung ohne Urteil)"); print(HDR)
print("RAM-Check vor dem Lauf (free -g):"); print(subprocess.run(["free", "-g"], capture_output=True, text=True).stdout)

# ---------------- Schritt 1: Wandalgebra ----------------
I2 = np.eye(2); J = np.diag([1.0, -1.0]); I = np.array([[0.0, -1.0], [1.0, 0.0]]); K = J @ I
UN = {"1": I2, "i": I, "j": J, "k": K}
EP, EM = (I2 + J) / 2, (I2 - J) / 2
FP, FM = (I2 + K) / 2, (I2 - K) / 2
BASIS = np.array([m.flatten() for m in (I2, I, J, K)]).T
def coords(m): return np.linalg.solve(BASIS, np.asarray(m, float).flatten())
def op_matrix(f): return np.array([coords(f(u)) for u in (I2, I, J, K)]).T
PAIRS = [("1", "j", I2, J), ("j", "1", J, I2), ("1", "k", I2, K), ("k", "1", K, I2),
         ("e+", "e-", EP, EM), ("e-", "e+", EM, EP), ("f+", "f-", FP, FM), ("f-", "f+", FM, FP)]
EMB = []
for (np_, nq, p, q), side in itertools.product(PAIRS, ("links", "rechts")):
    cols = []
    for vec in np.eye(4):                       # (a_Im, b_Im, a_Re, b_Re), c = a + b i (i = Matrix I)
        ci, cr = vec[0] * I2 + vec[1] * I, vec[2] * I2 + vec[3] * I
        m = ci @ p + cr @ q if side == "links" else p @ ci + q @ cr
        cols.append(coords(m))
    EMB.append((f"({np_}, {nq}) {side}", np.array(cols).T))
MAIN = {"E1": "(e+, e-) links", "E2": "(1, j) links"}
EDICT = dict(EMB)
def mat_of_c(a, b): return a * I2 + b * I

# ---------------- Operationen F ----------------
Ji, Ki, Ii = np.linalg.inv(J), np.linalg.inv(K), np.linalg.inv(I)
FOPS = {
    "F1 Ad(j)": lambda p: J @ p @ Ji,
    "F2 Ad(k)": lambda p: K @ p @ Ki,
    "F3 Adj.": lambda p: np.trace(p) * I2 - p,
    "F4 Transp.": lambda p: p.T,
    "F5 id": lambda p: p,
    "Ad(i)*": lambda p: I @ p @ Ii,
}
FM4 = {n: op_matrix(f) for n, f in FOPS.items()}

# ---------------- V0 ----------------
print("\n" + HDR + "\nV0  Kontrollen (Schranke 1e-12; Abbruch bei Verletzung)\n" + HDR)
rng = np.random.default_rng(815)
v0 = {}
v0["i^2+1"] = np.abs(I @ I + I2).max(); v0["j^2-1"] = np.abs(J @ J - I2).max(); v0["k^2-1"] = np.abs(K @ K - I2).max()
v0["j.i - k"] = np.abs(J @ I - K).max(); v0["i.j + k (k498-Konvention)"] = np.abs(I @ J + K).max()
v0["(i+j)^2"] = np.abs((I + J) @ (I + J)).max()
v0["Raenge EMB (min)"] = float(min(np.linalg.matrix_rank(E) for _, E in EMB))
# S = Ad(k) in E1, S = L_j in E2: S aus k498 (c_Im, c_Re) -> (conj c_Re, conj c_Im)
S = np.array([[0, 0, 1, 0], [0, 0, 0, -1], [1, 0, 0, 0], [0, -1, 0, 0]], float)
E1m, E2m = EDICT[MAIN["E1"]], EDICT[MAIN["E2"]]
v0["E1: E S E^-1 - Ad(k)"] = np.abs(E1m @ S @ np.linalg.inv(E1m) - FM4["F2 Ad(k)"]).max()
LJ = op_matrix(lambda p: J @ p)
v0["E2: E S E^-1 - L_j"] = np.abs(E2m @ S @ np.linalg.inv(E2m) - LJ).max()
def fam(phi):
    ci = -1j * np.exp(-2j * phi); cr = -np.exp(-2j * phi); return np.array([ci.real, ci.imag, cr.real, cr.imag])
# Familie psi_phi = -e^{-2i phi}(i+j): als Matrix: c = -e^{-2i phi} -> a+bI; psi = c*I2*... in E2: c_Im + c_Re j mit c_Im = i c_Re, c_Re = -e^{-2i phi}
w_ = 0.0
for p in rng.uniform(-3, 3, 20):
    cre = -np.exp(-2j * p); cim = 1j * cre
    psi = mat_of_c(cim.real, cim.imag) + mat_of_c(cre.real, cre.imag) @ J
    psi2 = mat_of_c((-np.exp(-2j*p)).real, (-np.exp(-2j*p)).imag) @ (I + J)
    w_ = max(w_, np.abs(psi - psi2).max())
v0["Familie psi_phi = -e^{-2i phi}(i+j): Darstellung c_Im + c_Re j = c (i+j)"] = w_
# u^2 fuer u = c_Im + c_Re j
w_ = 0.0
for _ in range(50):
    a, b, c_, d = rng.normal(size=4)
    u = mat_of_c(a, b) + mat_of_c(c_, d) @ J
    cim, cre = complex(a, b), complex(c_, d)
    sc = cim ** 2 + abs(cre) ** 2; jc = 2 * cim.real * cre
    form = mat_of_c(sc.real, sc.imag) + mat_of_c(jc.real, jc.imag) @ J
    w_ = max(w_, np.abs(u @ u - form).max())
v0["u^2 = c_Im^2+|c_Re|^2 + 2Re(c_Im) c_Re j"] = w_
for kx, vx in v0.items(): print(f"  {kx:75s} {vx:.3e}")
bad = [k_ for k_, v_ in v0.items() if k_ not in ("Raenge EMB (min)", "i.j + k (k498-Konvention)") and v_ > TOL]
if v0["Raenge EMB (min)"] < 4: print("  Hinweis: nicht alle Einbettungen haben Rang 4")
if bad: print("V0 VERLETZT:", bad); sys.exit(1)
print("  V0 bestanden (i.j + k = 0: Konvention k = j@i wie k498, kein Test).")

# ---------------- Schritt 3: Klassifikation ----------------
def btype(b):
    if np.abs(b).max() < TOL: return "Z", 0
    x, y = (b[0, 0] + b[1, 1]) / 2, (b[1, 0] - b[0, 1]) / 2
    if np.abs(b - np.array([[x, -y], [y, x]])).max() < TOL: return "L", complex(x, y)
    x, y = (b[0, 0] - b[1, 1]) / 2, (b[0, 1] + b[1, 0]) / 2
    if np.abs(b - np.array([[x, y], [y, -x]])).max() < TOL: return "A", complex(x, y)
    return "M", 0
def fmt(c): return f"{c.real:+.4g}{c.imag:+.4g}i"
def classify(M):
    A, B, C, D = M[:2, :2], M[:2, 2:], M[2:, :2], M[2:, 2:]
    tA, cA = btype(A); tB, cB = btype(B); tC, cC = btype(C); tD, cD = btype(D)
    if tB == "Z" and tC == "Z":
        if np.abs(M - np.eye(4)).max() < TOL: return "T", "c -> +c"
        if np.abs(M + np.eye(4)).max() < TOL: return "T", "c -> -c"
        s = f"Im: c -> {fmt(cA)}{'conj(c)' if tA=='A' else ' c'}; Re: c -> {fmt(cD)}{'conj(c)' if tD=='A' else ' c'}"
        if tA == "A" and tD == "A": return "G", s
        if {tA, tD} == {"A", "L"}: return "E", s
        if tA == "L" and tD == "L": return "L", s
        return "O", f"Diag {tA},{tD}: " + str(np.round(M, 4).tolist())
    if tA == "Z" and tD == "Z" and tB in "LA" and tC in "LA":
        nm = lambda t: "lin" if t == "L" else "anti"
        s = f"Im <- Re: {fmt(cB)}{'conj(c_Re)' if tB=='A' else ' c_Re'}; Re <- Im: {fmt(cC)}{'conj(c_Im)' if tC=='A' else ' c_Im'}"
        return f"S({nm(tB)},{nm(tC)})", s
    return "O", str(np.round(M, 4).tolist())
def induced(E, F4):
    """F4 4x4 in Koordinaten (1,i,j,k); gibt (Klasse X?, induzierte 4x4 auf c-Raum)."""
    Fe = F4 @ E
    sol, *_ = np.linalg.lstsq(E, Fe, rcond=None)
    if np.abs(E @ sol - Fe).max() > TOL: return None
    return sol
print("\n" + HDR + "\nSchritt 3  Klasse je (Einbettung, F)  [T gleich, G beide antilinear, E einseitig, S Sektortausch, L beide linear, O sonstige, X Bild nicht invariant]\n" + HDR)
TAB = {}; IND = {}
fnames = list(FOPS)
print(f"{'Einbettung':20s}" + "".join(f"{n:>18s}" for n in fnames))
for nm_, E in EMB:
    row = []
    for fn in fnames:
        M = induced(E, FM4[fn])
        if M is None: TAB[(nm_, fn)] = ("X", "Bild nicht invariant"); IND[(nm_, fn)] = None
        else: TAB[(nm_, fn)] = classify(M); IND[(nm_, fn)] = M
        row.append(TAB[(nm_, fn)][0])
    tag = [k_ for k_, v in MAIN.items() if v == nm_]
    print(f"{nm_:20s}" + "".join(f"{r:>18s}" for r in row) + (f"   [{tag[0]}]" if tag else ""))
print("\nDetails (Formeln der induzierten Abbildungen) fuer alle Paare:")
for nm_, E in EMB:
    for fn in fnames:
        print(f"  {nm_:18s} {fn:11s} {TAB[(nm_, fn)][0]:7s} {TAB[(nm_, fn)][1]}")
print("\nInduzierte 4x4-Matrizen auf (Re c_Im, Im c_Im, Re c_Re, Im c_Re) fuer E1 und E2:")
for k_ in ("E1", "E2"):
    print(f"  {k_} = {MAIN[k_]};  E-Matrix (Spalten = Bilder von a_Im,b_Im,a_Re,b_Re in Koordinaten 1,i,j,k):\n{EDICT[MAIN[k_]]}")
    for fn in fnames:
        print(f"   {k_} {fn}: Klasse {TAB[(MAIN[k_], fn)][0]}\n{IND[(MAIN[k_], fn)]}")
cnt = {fn: sum(TAB[(n_, fn)][0] == "E" for n_, _ in EMB) for fn in fnames}
nE = sum(cnt[f] for f in fnames if f != "Ad(i)*")
print(f"\nKlasse E: Treffer je F: {cnt}; Paare (Einbettung x F1..F5) mit Klasse E: {nE} von 80 = {nE/80:.4f}; mit Kontrolle Ad(i): {nE + cnt['Ad(i)*']} von 96")
print("Klassenzaehlung F1..F5 (80 Paare):", {c: sum(TAB[(n_, f)][0] == c for n_, _ in EMB for f in fnames if f != 'Ad(i)*') for c in sorted({TAB[k_][0] for k_ in TAB})})
print("E1 Klassen:", {fn: TAB[(MAIN['E1'], fn)][0] for fn in fnames}, "| E2 Klassen:", {fn: TAB[(MAIN['E2'], fn)][0] for fn in fnames})
print("F5 auf der reellen Algebra = Identitaet (Klasse T fuer alle Einbettungen):", all(TAB[(n_, 'F5 id')][0] == 'T' for n_, _ in EMB))

# ---------------- Schritt 4: sigma_rel ----------------
print("\n" + HDR + "\nSchritt 4  sigma_rel vor/nach F  (Kopienphasen c_k = c e^{i eps 2 pi k/3}; w = sum_k conj(c_Re,k) c_Im,k)\n" + HDR)
def copies(cI, cR, eI, eR): return [(cI * np.exp(1j * eI * 2 * np.pi * k / 3), cR * np.exp(1j * eR * 2 * np.pi * k / 3)) for k in range(3)]
def apply(M, cps):
    out = []
    for ci, cr in cps:
        v = M @ np.array([ci.real, ci.imag, cr.real, cr.imag]); out.append((complex(v[0], v[1]), complex(v[2], v[3])))
    return out
def wsum(cps): return sum(np.conj(cr) * ci for ci, cr in cps)
def sig_w(cps):
    w = abs(wsum(cps)); n = 3 * np.mean([abs(ci) for ci, _ in cps]) * np.mean([abs(cr) for _, cr in cps])
    if n < 1e-12: return 0
    return +1 if abs(w - n) < 1e-9 else (-1 if w < 1e-9 else 9)
def dir_of(cs):
    ds = []
    for k in range(3):
        if abs(cs[k]) < 1e-12 or abs(cs[(k + 1) % 3]) < 1e-12: return 0
        ds.append(np.angle(cs[(k + 1) % 3] / cs[k]))
    if all(abs(d - 2 * np.pi / 3) < 1e-9 for d in ds): return +1
    if all(abs(d + 2 * np.pi / 3) < 1e-9 for d in ds): return -1
    return 0
def sig_dir(cps):
    a, b = dir_of([c[0] for c in cps]), dir_of([c[1] for c in cps])
    return a * b if a and b else 0
amps = [(0.7 * np.exp(0.3j), 1.3 * np.exp(-1.1j)), (0.4 * np.exp(2.0j), 0.9 * np.exp(0.5j))]
COMBS = [(+1, +1), (-1, -1), (+1, -1), (-1, +1)]       # (eps_R, eps_I)
print("Vorher (Kontrolle): sigma_rel aus |w| bzw. Drehsinn: ", [(eR, eI, sig_w(copies(*amps[0], eI, eR)), sig_dir(copies(*amps[0], eI, eR))) for eR, eI in COMBS])
dev = []; sigrows = {}
for nm_, E in EMB:
    for fn in fnames:
        cl = TAB[(nm_, fn)][0]; M = IND[(nm_, fn)]
        if M is None: continue
        res = []
        for eR, eI in COMBS:
            for cI, cR in amps:
                cp = copies(cI, cR, eI, eR); cp2 = apply(M, cp)
                res.append((eR * eI, sig_w(cp2), sig_dir(cp2), sig_w(cp), sig_dir(cp)))
        # Zusammenfassung
        outs = set((r[0], r[1], r[2]) for r in res)
        sigrows[(nm_, fn)] = outs
        if cl in ("T", "G", "L"): exp = lambda s: s
        elif cl == "E": exp = lambda s: -s
        else: exp = None
        for s, sw, sd, _, _ in res:
            if exp is not None and (sw != exp(s) or sd != exp(s)): dev.append((nm_, fn, cl, s, sw, sd)); break
print("sigma_rel nach F fuer E1 und E2 (je Zeile: Tripel (vorher, nach nach |w|, nach nach Drehsinn) ueber alle vier (eps_R, eps_I) x 2 Amplitudensaetze):")
for k_ in ("E1", "E2"):
    for fn in fnames:
        print(f"  {k_} {fn:11s} Klasse {TAB[(MAIN[k_], fn)][0]:7s} {sorted(sigrows[(MAIN[k_], fn)])}")
print("\nAlle 16 x 6: (vorher, |w|, Drehsinn) Menge:")
for nm_, E in EMB:
    for fn in fnames:
        print(f"  {nm_:18s} {fn:11s} {TAB[(nm_, fn)][0]:7s} {sorted(sigrows[(nm_, fn)])}")
print(f"\nH546b Abweichungen (T,G,L: sigma gleich; E: sigma wechselt): {len(dev)}")
for d_ in dev: print("   ", d_)
print("Klassen S/O: sigma_rel nach F nicht vorab festgelegt; Werte oben (9 = |w| weder 3|c||c| noch 0, 0 = Drehsinn nicht definiert).")

# ---------------- u^2 Zusatz ----------------
print("\n" + HDR + "\nZusatz H546a  u^2 fuer u_k = c_Im,k + c_Re,k j in E2 (k = 0,1,2), beide Orientierungen (eps_I = +1, eps_R = +-1)\n" + HDR)
cI, cR = amps[0]
for eR in (+1, -1):
    cps = copies(cI, cR, +1, eR)
    print(f"  eps_R = {eR:+d} (sigma_rel = {eR:+d}):")
    for k, (ci, cr) in enumerate(cps):
        u = mat_of_c(ci.real, ci.imag) + mat_of_c(cr.real, cr.imag) @ J
        u2 = u @ u; sc = ci ** 2 + abs(cr) ** 2; jc = 2 * ci.real * cr
        print(f"    k={k}: u^2 = ({sc.real:+.6f}{sc.imag:+.6f}i) + ({jc.real:+.6f}{jc.imag:+.6f}i) j ; ||u^2||_F = {np.linalg.norm(u2):.6f}; |skalar| = {abs(sc):.6f}; |j-Teil| = {abs(jc):.6f}; Rest gegen Formel {np.abs(u2 - (mat_of_c(sc.real, sc.imag) + mat_of_c(jc.real, jc.imag) @ J)).max():.1e}")
nsp = sorted(round(np.linalg.norm((lambda u: u @ u)(mat_of_c(ci.real, ci.imag) + mat_of_c(cr.real, cr.imag) @ J)), 9) for ci, cr in copies(cI, cR, +1, +1))
nsm = sorted(round(np.linalg.norm((lambda u: u @ u)(mat_of_c(ci.real, ci.imag) + mat_of_c(cr.real, cr.imag) @ J)), 9) for ci, cr in copies(cI, cR, +1, -1))
print(f"  sortierte ||u_k^2||_F: sigma=+1 {nsp}; sigma=-1 {nsm}; gleich: {nsp == nsm}")
print(f"  Abstand der Menge der Skalar-Anteile: sigma=+1 {[round(abs(ci**2+abs(cr)**2),9) for ci,cr in copies(cI,cR,1,1)]}, sigma=-1 {[round(abs(ci**2+abs(cr)**2),9) for ci,cr in copies(cI,cR,1,-1)]}")
print("  (Betrag und Skalar-Anteil von u_k^2 haengen nur an c_Im,k und |c_Re|; die Phase des j-Teils c_Re,k tragt eps_R.)")

# ---------------- Schritt 5: Sedenionen-Kontrolle ----------------
print("\n" + HDR + "\nSchritt 5  Sedenionen-Kontrolle: |W| = |<V_Re, G V_Im>| der Bestandsfelder (k691) nach C bzw. J_B\n" + HDR)
t0 = time.time()
try:
    K691 = os.path.join(HERE, "..", "hilbert_shift_felder_2026_11_24", "hand_g_orientierung_h461", "k691_hand_g_orientierung_h461.py")
    s_ = open(K691).read(); s_ = s_[:s_.index('print(HDR); print("H461 (k691)')]
    ns = {"__name__": "k691pre", "__file__": os.path.abspath(K691)}
    cwd = os.getcwd(); os.chdir(os.path.dirname(os.path.abspath(K691)))
    try:
        with contextlib.redirect_stdout(io.StringIO()): exec(compile(s_, "k691pre", "exec"), ns)
    finally: os.chdir(cwd)
    Re_f, Im_f, Wsum, G16, L8k, Cm, DI, tN = (ns[k] for k in ("Re_f", "Im_f", "Wsum", "G16", "L8", "Cm", "DI", "tN"))
    JBk = L8k @ Cm
    print(f"Import ok in {time.time()-t0:.0f} s. C^2-1: {np.abs(Cm@Cm-np.eye(16)).max():.1e}; J_B^2-1: {np.abs(JBk@JBk-np.eye(16)).max():.1e}; [C,G]: {np.abs(Cm@G16-G16@Cm).max():.1e}; {{C,L8}}: {np.abs(Cm@L8k+L8k@Cm).max():.1e}")
    print("Basis-Konfiguration: Tripel tN (kanonisch), delta = pi/12, s_Re = +1, j = 0; (eps_R, eps_I) wie angegeben.")
    ops = {"1": np.eye(16), "C": Cm, "J_B": JBk}
    for eR, eI in [(+1, +1), (-1, -1), (+1, -1), (-1, +1)]:
        R = Re_f(eR, 0, +1, DI, tN); Iv = Im_f(eI, DI, tN)
        base = abs(Wsum(R, Iv, G16))
        line = f"  (eps_R,eps_I)=({eR:+d},{eI:+d}) sigma_rel={eR*eI:+d}: |W| unveraendert {base:.6f}"
        for on, O in (("C", Cm), ("J_B", JBk)):
            gem = abs(Wsum([O @ a for a in R], [O @ b for b in Iv], G16))
            nI = abs(Wsum(R, [O @ b for b in Iv], G16)); nR = abs(Wsum([O @ a for a in R], Iv, G16))
            line += f";  {on}: gemeinsam {gem:.6f}, nur Im {nI:.6f}, nur Re {nR:.6f}"
        print(line)
    # Operator-Beziehungen im Kopplungsterm
    print(f"  Zeit {time.time()-t0:.0f} s")
except Exception as ex:
    print(f"Schritt 5 entfallen: Import/Berechnung scheiterte ({type(ex).__name__}: {ex})")

# ---------------- Schritt 6: Sedenionen / Kern ----------------
print("\n" + HDR + "\nSchritt 6  Kern span{e0,e8}: (i,j,k) = (L8, C, J_B); d(theta) = exp(-theta L8/2) gegen S(t) = exp(t G)\n" + HDR)
from scipy.linalg import expm
def conj16(x): y = -x.copy(); y[0] = x[0]; return y
def mul16(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul16(a, c) - mul16(conj16(d), b), mul16(d, a) + mul16(b, conj16(c))])
Eb = np.eye(16)
L8 = np.array([mul16(Eb[8], Eb[k]) for k in range(16)]).T; R8 = np.array([mul16(Eb[k], Eb[8]) for k in range(16)]).T
G = -0.5 * L8 - R8; C16 = np.diag([1.0] * 8 + [-1.0] * 8); JB = L8 @ C16
KER = [0, 8]; kb = lambda M: M[np.ix_(KER, KER)]
print(f"Konstruktion: L8^2+1 {np.abs(L8@L8+np.eye(16)).max():.1e}; [L8,R8] {np.abs(L8@R8-R8@L8).max():.1e}; J_B^2-1 {np.abs(JB@JB-np.eye(16)).max():.1e}")
print("Kernbloecke (e0,e8): L8 =", kb(L8).tolist(), "R8 =", kb(R8).tolist(), "C =", kb(C16).tolist(), "J_B =", kb(JB).tolist(), "G =", kb(G).tolist())
print(f"Kern-Algebra: L8 C - (-C L8) (i j = -j i): {np.abs(kb(L8)@kb(C16)+kb(C16)@kb(L8)).max():.1e};  J_B = i.j = L8 C auf dem Kern; G|Kern = -(3/2) L8: {np.abs(kb(G)+1.5*kb(L8)).max():.1e}")
print("Kern invariant unter L8, R8, C, J_B, G:", [bool(np.abs(M @ np.diag([1.0 if k in KER else 0 for k in range(16)]) - np.diag([1.0 if k in KER else 0 for k in range(16)]) @ M @ np.diag([1.0 if k in KER else 0 for k in range(16)])).max() < 1e-12) for M in (L8, R8, C16, JB, G)])
def d_(th, ker=True): M = expm(-th * L8 / 2); return kb(M) if ker else M
def S_(t, ker=True): M = expm(t * G); return kb(M) if ker else M
print("\n(a) d(theta) gegen S(t) auf dem Kern: S(t) = exp(-3t/2 L8) = d(theta) mit theta = 3 t")
for th in (0.3, 1.0, 2.5):
    print(f"   theta={th}: max|d(theta)-S(t=theta/3)| = {np.abs(d_(th)-S_(th/3)).max():.2e};  max|d(theta)-S(t=theta)| = {np.abs(d_(th)-S_(th)).max():.2e}")
print("   auf R^16 (G = -L8/2 - R8, R8 != L8 ausserhalb des Kerns): max|d(theta)-S(theta/3)| (voll) =", [f"{np.abs(d_(th,False)-S_(th/3,False)).max():.2e}" for th in (0.3, 1.0)], "; Rest ausserhalb des Kerns: Eigenwerte G (verschiedene):", sorted({complex(round(z.real,6), round(z.imag,6)) for z in np.linalg.eigvals(G)}, key=lambda c: (c.real, c.imag))[:6])
print("\n(b) Ad_d(theta) auf C und J_B (Kern, Matrixrechnung d X d^-1):")
for th in (0.3, 1.0, 2.5):
    d = d_(th); di = np.linalg.inv(d); Cb, Jb = kb(C16), kb(JB)
    adC, adJ = d @ Cb @ di, d @ Jb @ di
    print(f"   theta={th}: Ad_d C - (cos th C + sin th s J_B) mit s=+1: {np.abs(adC-(math.cos(th)*Cb+math.sin(th)*Jb)).max():.1e}, mit s=-1: {np.abs(adC-(math.cos(th)*Cb-math.sin(th)*Jb)).max():.1e};"
          f"  Ad_d J_B - (cos th J_B + s sin th C): s=-1: {np.abs(adJ-(math.cos(th)*Jb-math.sin(th)*Cb)).max():.1e}, s=+1: {np.abs(adJ-(math.cos(th)*Jb+math.sin(th)*Cb)).max():.1e}")
print("   => Ad_d(theta) dreht (C, J_B) um den Winkel theta (Vorzeichen siehe Reste); Kraeuselung Ad_d(K l) = Fluss e^{tG} mit t = K l/3.")
print("\n(c) Ersetzungen:  d(theta) -> d(-theta)?")
for th in (0.3, 1.0):
    # G -> -G bei festem ell (t = theta/3): S(t) mit G' = -G
    Gm = expm(-(th / 3) * G); lg = np.abs(kb(Gm) - d_(-th)).max()
    # ell -> -ell bei fester G: t -> -t
    Gl = expm((-th / 3) * G); ll = np.abs(kb(Gl) - d_(-th)).max()
    # Umlaufsinn via L8 -> -L8 (d = exp(-theta (-L8)/2))
    dl = expm(-th * (-L8) / 2); ld = np.abs(kb(dl) - d_(-th)).max()
    print(f"   theta={th}: (G->-G, ell fest) Rest {lg:.1e}; (ell->-ell, G fest) Rest {ll:.1e}; (beide) Rest vs d(theta): {np.abs(kb(expm((th/3)*(-1)*(-G)))-d_(th)).max():.1e}; (L8 -> -L8) vs d(-theta): {ld:.1e}; unter G->-G oder ell->-ell steht vorher/nachher als Operator gleich (nur Produkt t G zaehlt): {np.abs(kb(Gm)-kb(Gl)).max():.1e}")
print("\n(d) Konjugation von d(theta):")
for nm, O in (("C", C16), ("J_B", JB)):
    for th in (0.3, 1.0):
        for ker in (True, False):
            Oi = np.linalg.inv(O); full = O @ d_(th, False) @ Oi
            A = kb(full) if ker else full
            print(f"   {nm} d({th}) {nm}^-1 {'(Kern)' if ker else '(R^16)'}: Rest gegen d(-theta) {np.abs(A-d_(-th,ker)).max():.1e}; gegen d(+theta) {np.abs(A-d_(th,ker)).max():.1e}")
print(f"   Kommutatoren: ||[C,L8]|| {np.abs(C16@L8-L8@C16).max():.2e}, ||{{C,L8}}|| {np.abs(C16@L8+L8@C16).max():.2e}, ||[J_B,L8]|| {np.abs(JB@L8-L8@JB).max():.2e}, ||{{J_B,L8}}|| {np.abs(JB@L8+L8@JB).max():.2e}; [C,G] {np.abs(C16@G-G@C16).max():.2e}, {{C,G}} {np.abs(C16@G+G@C16).max():.2e}, [J_B,G] {np.abs(JB@G-G@JB).max():.2e}, {{J_B,G}} {np.abs(JB@G+G@JB).max():.2e}")
print("\nFERTIG")
