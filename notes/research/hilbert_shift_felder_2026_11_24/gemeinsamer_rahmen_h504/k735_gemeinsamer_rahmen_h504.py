"""k735 (Test H504): Gibt der Bestand einen gemeinsamen Rahmen der Sektoren (S statt T), und schliesst er C aus?
Rechenteil K0-K3 gemaess Vorab_H504.md, OHNE Urteil (K3 (c) steht in k735_fundstellen.md).
Aufruf aus diesem Ordner: python3 k735_gemeinsamer_rahmen_h504.py > k735_out.txt 2> k735_err.txt
Bausteine (relative Pfade): Aufbau-Teil von k734 (sektor_versatz_h503; dieser laedt per exec den Aufbau von k732 und k525_modell) bis zum Abschnitt K0,
Ausgabe unterdrueckt: LBAS (S,T,C), Lval, UN, UN_O, VB, Dm, WE, abc, ucoord, Dd, km, mixP, fit_masses, Dgen ...
sympy: exakte Teile (K1, K3 (a)); numpy/scipy: Zahlen.
"""
import io, os, sys, math, itertools, contextlib
import numpy as np
import sympy as sp
from scipy.optimize import least_squares, minimize_scalar

HERE = os.path.dirname(os.path.abspath(__file__))
K734 = os.path.join(HERE, "..", "sektor_versatz_h503", "k734_sektor_versatz_h503.py")
_src = open(K734, encoding="utf-8").read()
_cut = _src.index("\n# ================================================================== K0\n")
NS = {"__file__": os.path.abspath(K734), "__name__": "k734_aufbau"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(_src[:_cut], K734, "exec"), NS)
for _k in ("km", "LBAS", "Lval", "UN", "UN_O", "VB", "Dm", "eb", "abc", "HS", "nrm", "PHI", "P1", "ucoord", "WE", "Dchi", "Dgen", "mixP", "fit_masses", "sig",
           "PS", "Pjs", "SECT", "ang_diff", "Anum", "pinvD", "Sc", "Dd", "Tn", "T2n", "Lk", "nhat", "Ln_", "e1v", "e2v", "Lx_", "Ly_"):
    if _k in NS: globals()[_k] = NS[_k]
deg, rad = np.degrees, np.radians
R2, R3 = math.sqrt(2), math.sqrt(3)
np.set_printoptions(linewidth=200, precision=6, suppress=False)
def banner(s): print("\n" + "=" * 118 + "\n" + s + "\n" + "=" * 118, flush=True)
print("=" * 118); print("H504 (k735)  Gemeinsamer Rahmen der Sektoren?  K0-K3 (Rechenteil, ohne Urteil)"); print("=" * 118)
MV = [0, 1, -1]                                   # m-Werte der Spalten von WE
HSr = lambda A, B: np.trace(A.conj().T @ B).real
Tn, T2n = km.T.astype(complex), (km.T @ km.T).astype(complex)
pD = np.array(NS["NS"]["pinvD"].tolist(), float)
uk = [np.diag([R2, math.sqrt(6)]) @ pD @ np.eye(3)[:, k] for k in range(3)]       # Kopie-Richtungen wie k732 Zeile 274
UTILDE = 1j * (Tn - T2n)                                                             # = sqrt3 * UN_O
Z = lambda s: s

# ================================================================== K0
banner("K0  Kontrolle: S, T, C (H501), Formel H503 K1, Registerwerte des S-Modells, Eigenbasis")
EXACT_ABC = {"S": (2, 2, 0), "T": (2, -2, 0), "C": (0, 0, 2 * R2 * 1j)}
for k in "STC":
    a, b, c, r = abc(LBAS[k][0] + 1j * LBAS[k][1]); ea, eb_, ec = EXACT_ABC[k]
    print(f"  {k}: (a, b, c) = ({a:.6f}, {b:.6f}, {c:.6f}), Rest ausserhalb {r:.1e}; max Abweichung gegen exakt {max(abs(a-ea), abs(b-eb_), abs(c-ec)):.2e}")
print(f"  WE (Spalten m = 0, +1, -1): WE^+ WE - 1: {np.abs(WE.conj().T @ WE - np.eye(3)).max():.1e}; WE[:,0] = {np.round(WE[:,0], 6)}; WE[:,-] + conj(WE[:,+]): {np.abs(WE[:,2] + WE[:,1].conj()).max():.1e}; |WE|^2 = {np.round(np.abs(WE)**2, 6).tolist()}")
print(f"  U = n.L (Orig) Eigenwerte {np.round(np.linalg.eigvalsh(UN_O), 12)}; sqrt3 UN_O - i(T - T^2): {nrm(R3 * UN_O - UTILDE):.1e}")
maxF = 0.0
for chi in (0.3, math.pi / 2, 2.0):
    D = Dchi(chi); R90 = np.array([[0, -1.0], [1.0, 0]])
    for j in range(2):
        lhs = D @ LBAS["S"][j] @ D.conj().T
        rhs = math.cos(chi) * LBAS["S"][j] + math.sin(chi) * sum(R90[k, j] * LBAS["T"][k] for k in range(2))
        maxF = max(maxF, nrm(lhs - rhs))
print(f"  Formel H503 K1  D L_S(e_j) D^+ = cos chi L_S(e_j) + sin chi L_T(R(90) e_j): max Rest ueber chi in (0.3, pi/2, 2.0), j = 1, 2: {maxF:.1e}")
Afull = km.full_model(km.P0)
Anum, qnum, enum = mixP(PS)
print(f"  Registerwerte (full_model): s12 {Afull['s12']:.6f} s13 {Afull['s13']:.6f} s23 {Afull['s23']:.6f} dCP {Afull['dcp']:.4f}")
print(f"  S-Modell (mixP, PS): s12 {Anum['s12']:.6f} s13 {Anum['s13']:.6f} s23 {Anum['s23']:.6f} dCP {Anum['dcp']:.4f}; Rest zu full_model {max(abs(Anum[k]-Afull[k]) for k in SECT):.2e}")
print(f"  Isotropie ||L_Z(e_k)|| = 2: " + ", ".join(f"{z}: {[round(nrm(x), 12) for x in LBAS[z]]}" for z in "STC"))

# ================================================================== K1
banner("K1  Kandidaten als Rahmen-Bedingungen an D = WE diag(e^{i a0}, e^{i a+}, e^{i a-}) WE^+ (Kopienbasis = Original-Basis)")
print("  Invariante psi = a+ + a- - 2 a0 (H503: S bleibt S bei psi = 0, wird T bei psi = 180 Grad).")
# ---- exakter WE (sympy)
def Es(i, j): M = sp.zeros(3, 3); M[i, j] = 1; return M
eps = lambda a, b, c: sp.LeviCivita(a, b, c)
Lks = [sp.Matrix(3, 3, lambda a, b, k=k: -sp.I * eps(k, a, b)) for k in range(3)]
nvs = sp.Matrix([1, 1, 1]) / sp.sqrt(3); e1s = sp.Matrix([1, -1, 0]) / sp.sqrt(2); e2s = nvs.cross(e1s)
Lps = sum((e1s[k] * Lks[k] for k in range(3)), sp.zeros(3, 3)) + sp.I * sum((e2s[k] * Lks[k] for k in range(3)), sp.zeros(3, 3))
Lms = sum((e1s[k] * Lks[k] for k in range(3)), sp.zeros(3, 3)) - sp.I * sum((e2s[k] * Lks[k] for k in range(3)), sp.zeros(3, 3))
v0s = nvs; vps = (Lps * v0s / sp.sqrt(2)).applyfunc(sp.simplify); vms = (Lms * v0s / sp.sqrt(2)).applyfunc(sp.simplify)
VBs = sp.Matrix.hstack(v0s, vps, vms); Dms = sp.diag(1, -1, 1); WEs = (Dms * VBs).applyfunc(sp.simplify)
WEn = np.array(WEs.evalf(30).tolist(), dtype=complex)
print(f"  exaktes WE (sympy) gegen numerisches WE: {np.abs(WEn - WE).max():.1e}")
print("  WE exakt (Zeilen):"); 
for i in range(3): print("     " + " | ".join(str(sp.nsimplify(sp.simplify(WEs[i, j]))) for j in range(3)))
print(f"  exakt: WE^+ WE = 1: {sp.simplify(WEs.H * WEs) == sp.eye(3)}; conj(WE) = WE Sigma mit Sigma = [[1,0,0],[0,0,-1],[0,-1,0]]: " +
      str(sp.simplify(WEs.conjugate() - WEs * sp.Matrix([[1, 0, 0], [0, 0, -1], [0, -1, 0]])) == sp.zeros(3, 3)))
z = sp.symbols("z0 z1 z2")
Dsym = (WEs * sp.diag(*z) * WEs.H).applyfunc(sp.simplify)
print("  D(z) = WE diag(z0, z+, z-) WE^+ (exakt, linear in z):")
for i in range(3): print("     " + " | ".join(str(sp.simplify(Dsym[i, j])) for j in range(3)))

print("\n  (F1) 'Kopie = Generation' in beiden Sektoren: D monomial (Permutationsmuster).  Fuer jede der 6 Permutationen: lineares System D_ij = 0 (j != pi(i)) in z (exakt), Nullraum, Betrag-Eins-Bedingung.")
F1sol = []
for perm in itertools.permutations(range(3)):
    eqs = [Dsym[i, j] for i in range(3) for j in range(3) if j != perm[i]]
    Amat = sp.Matrix([[sp.diff(e, zz) for zz in z] for e in eqs])
    ns = Amat.nullspace()
    desc = f"    Permutation i -> {perm}: Nullraum-Dimension {len(ns)}"
    if len(ns) == 1:
        w = ns[0].applyfunc(sp.simplify); w = (w / w[0]).applyfunc(sp.simplify)
        mods = [sp.simplify(sp.Abs(x)) for x in w]
        unit = all(sp.simplify(m_ - 1) == 0 for m_ in mods)
        psi = sp.simplify(w[1] * w[2] / w[0] ** 2)       # e^{i psi}
        desc += f", z/z0 = {list(w)}, alle |z_i| = 1: {unit}"
        if unit:
            desc += f", e^(i psi) = {psi}"
            F1sol.append((perm, w, psi))
            Dsol = Dsym.subs({z[0]: w[0], z[1]: w[1], z[2]: w[2]}).applyfunc(sp.simplify)
            desc += f"; D = {Dsol.tolist()}"
    elif len(ns) > 1: desc += " (mehrdimensional)"
    print(desc)
print(f"  -> Torus ∩ monomial (exakt): {len(F1sol)} Permutationsmuster mit Betrag-Eins-Loesung; e^(i psi) je Loesung: {[str(s[2]) for s in F1sol]}")
print("     Lesart: monomiale D (mod globaler Phase) = Potenzen des Zyklus mal Phase; psi = 0 (mod 360 Grad) fuer alle; die nicht-zyklischen Permutationen (Transpositionen) liefern keine Loesung im Torus (siehe oben).")
# numerische Gegenprobe: Zufallsstichprobe: monomial nur wenn psi = 0
rng = np.random.default_rng(735)
mono = lambda D: sum(1 for i in range(3) for j in range(3) if abs(D[i, j]) > 1e-9) == 3
cnt = 0; viol = 0
for a0_ in (0.0,):
    for t in range(3):
        for s in range(3):
            pass
# Gitter ueber (a+, a-) mit a0 = 0, Schritt 5 Grad, Anzahl monomialer D
grid = np.arange(0, 360, 5); monos = []
for ap in grid:
    for am in grid:
        D = Dgen(0, rad(ap), rad(am))
        if mono(D): monos.append((ap, am, (ap + am) % 360))
print(f"  numerische Gegenprobe: Gitter (a+, a-) in 5 Grad, a0 = 0: {len(monos)} monomiale D; psi = a+ + a- (mod 360) dort: {sorted(set(m[2] for m in monos))}")
print(f"     Beispiele (a+, a-): {[(m[0], m[1]) for m in monos[:6]]}")

print("\n  (F2) S8 'ein i', Lesart 'eine Konjugation K der Kopienbasis fuer beide Sektoren': conj(D) = e^{i theta} D.")
print("     Exakt: conj(WE) = WE Sigma (oben), also conj(D) = WE Sigma diag(conj z) Sigma^+ WE^+ = WE diag(conj z0, conj z-, conj z+) WE^+.  Bedingung <=> conj z0 = e^{i th} z0, conj z- = e^{i th} z+, conj z+ = e^{i th} z-.")
a0s, aps, ams, ths = sp.symbols("a0 ap am th", real=True)
zz0, zz1, zz2 = [sp.exp(sp.I * t) for t in (a0s, aps, ams)]
Sig = sp.Matrix([[1, 0, 0], [0, 0, -1], [0, -1, 0]])
Dz = WEs * sp.diag(zz0, zz1, zz2) * WEs.H
Dcz = WEs * Sig * sp.diag(sp.conjugate(zz0), sp.conjugate(zz1), sp.conjugate(zz2)) * Sig.H * WEs.H
chk = (WEs.conjugate() * sp.diag(sp.conjugate(zz0), sp.conjugate(zz1), sp.conjugate(zz2)) * WEs.T - Dcz).applyfunc(lambda t_: sp.simplify(sp.expand_complex(t_)))
print(f"     Kontrolle: conj(D) = conj(WE) diag(conj z) WE^T = WE Sigma diag(conj z) Sigma^+ WE^+ (exakt): {chk == sp.zeros(3, 3)}")
print("     Gleichungen in den Phasen (mod 2 pi): -a0 = th + a0;  -a- = th + a+;  -a+ = th + a-   =>  2 a0 = a+ + a- = -th (mod 2 pi)  =>  psi = a+ + a- - 2 a0 = 0 (mod 2 pi).")
print("     Loesungsmenge exakt: {psi = 0 mod 360}, 2-parametrige Schar (a0 und a+ - a- frei), th = -2 a0; psi = 180 Grad ist NICHT zugelassen (th ist dort nicht eindeutig loesbar: Widerspruch 2 a0 = -th, a+ + a- = -th + 180).")
def f2rest(a0, ap, am):
    D = Dgen(a0, ap, am); Dc = D.conj()
    t = np.trace(D.conj().T @ Dc)                 # min_theta ||conj(D) - e^{i th} D||^2 = 6 - 2|tr(D^+ conj(D))|
    return math.sqrt(max(6 - 2 * abs(t), 0.0))
print("     Numerisch min_theta ||conj(D) - e^{i th} D|| (Frobenius) als Funktion von psi (a0 und a+ - a- zufaellig, 6 Stichproben je psi; Maximum/Minimum ueber die Stichproben):")
for psi_d in (0, 30, 60, 90, 120, 150, 180, 210, 270, 330):
    vals = []
    for _ in range(6):
        a0 = rng.uniform(0, 2 * math.pi); dd = rng.uniform(0, 2 * math.pi); ps = rad(psi_d)
        ap = (ps + 2 * a0) / 2 + dd / 2; am = (ps + 2 * a0) / 2 - dd / 2
        vals.append(f2rest(a0, ap, am))
    print(f"        psi = {psi_d:3d}: Rest min {min(vals):.3e}, max {max(vals):.3e}")
print("     Gitter (a0, a+, a- je in 15-Grad-Schritten, 13824 Punkte): psi (mod 360) aller Punkte mit Rest < 1e-9: ", end="")
g15 = np.arange(0, 360, 15); hits = set()
for a0 in g15:
    for ap in g15:
        for am in g15:
            if f2rest(rad(a0), rad(ap), rad(am)) < 1e-9: hits.add((ap + am - 2 * a0) % 360)
print(sorted(hits))

print("\n  (F3) H273 gemeinsamer Versatz ueber die Spektren: Spektren von C0 + P und N^ unter D (Kontrolle)")
D0_ = 2 * math.pi / 3 + math.pi / 12 - PHI; C0 = km.Cmat(1.0, D0_); Nh = km.Nhat(math.pi / 6 - PHI, 1, 2.0 / 3.0)
mx1 = mx2 = mx3 = 0.0
for _ in range(10):
    D = Dgen(*rng.uniform(0, 2 * math.pi, 3))
    mx1 = max(mx1, np.abs(np.linalg.eigvalsh(D @ (C0 + P1) @ D.conj().T) - np.linalg.eigvalsh(C0 + P1)).max())
    mx2 = max(mx2, np.abs(np.sort(np.linalg.eigvals(D @ Nh @ D.conj().T).real) - np.linalg.eigvalsh(Nh)).max())
    mx3 = max(mx3, nrm(D @ C0 @ D.conj().T - C0))
print(f"     10 Zufalls-D des Torus: max |Spektrum(D (C0+P) D^+) - Spektrum(C0+P)| = {mx1:.1e}; max |Spektrum(D N D^+) - Spektrum(N)| = {mx2:.1e}; ||D C0 D^+ - C0|| (Kommutant) = {mx3:.1e}")
print(f"     Spektrum von C0 + P: {np.round(np.linalg.eigvalsh(C0 + P1), 9)}; Spektrum von N^: {np.round(np.linalg.eigvalsh(Nh), 9)}")
print("     -> (F3) ist fuer jedes D erfuellt (Aehnlichkeit): die Bedingung sieht psi nicht (blind).")

print("\n  Tabelle: Bedingung (F1)-(F3) im S-, T-, C-Modell (Kopplung in Kopienbasis, Neutrinos UN in Kopienbasis).")
print("  Lesart A (relativ zum S-Modell, H503): Modell Z = S-Modell mit Neutrino-Seite D^+ U_nu; T: D = D_chi mit chi = 90 Grad (psi = 180 Grad, a0 = 90, a+ = a- = 0); C: kein D erzeugt L_C aus L_S.")
rowsA = {}
for Zn, chi in (("S", 0.0), ("T", math.pi / 2)):
    D = Dchi(chi)
    r1 = min(nrm(D - np.diag(np.diag(D))) if False else 0.0, 0.0)
    # F1: Abstand zum naechsten monomialen Muster (Permutation): Summe der Beitraege ausserhalb des besten Permutationsmusters
    best = min(math.sqrt(sum(abs(D[i, j]) ** 2 for i in range(3) for j in range(3) if j != p[i])) for p in itertools.permutations(range(3)))
    r2 = min(nrm(D.conj() - np.exp(1j * th) * D) for th in np.linspace(0, 2 * math.pi, 7201))
    r2 = f2rest(chi, 0, 0)
    spec = np.abs(np.linalg.eigvalsh(D @ (C0 + P1) @ D.conj().T) - np.linalg.eigvalsh(C0 + P1)).max()
    rowsA[Zn] = (best, r2, spec)
# C: bester Rest ueber Torus und J (Minimierung von ||D L_S(e_j) D^+ - sum_k J_kj L_C(e_k)||)
def crest(x):
    D = Dgen(x[0], x[1], x[2]); r = []
    Jm = x[3:7].reshape(2, 2)
    for j in range(2):
        d = D @ LBAS["S"][j] @ D.conj().T - sum(Jm[k, j] * LBAS["C"][k] for k in range(2)); r += list(d.real.ravel()) + list(d.imag.ravel())
    return r
bestC = 1e9
for _ in range(60):
    r = least_squares(crest, np.concatenate([rng.uniform(0, 2 * math.pi, 3), rng.normal(size=4)]), xtol=1e-14, ftol=1e-14, gtol=1e-14)
    bestC = min(bestC, math.sqrt(2 * r.cost))
print(f"    Lesart A:  S-Modell (D = 1, psi = 0):      F1 Rest {rowsA['S'][0]:.2e}  F2 Rest {rowsA['S'][1]:.2e}  F3 Rest {rowsA['S'][2]:.1e}")
print(f"               T-Modell (D_90, psi = 180):     F1 Rest {rowsA['T'][0]:.4f}  F2 Rest {rowsA['T'][1]:.4f}  F3 Rest {rowsA['T'][2]:.1e}")
print(f"               C-Modell: es gibt kein D im Torus mit D L_S D^+ = L_C(J .): kleinster Rest ueber (a0, a+, a-, J) (60 Starts) = {bestC:.4f}; F1-F3 sind fuer C gegenstandslos (D nicht definiert).")
print("  Lesart B (direkt an den Objekten der Kopienbasis): K-Parität der Kopplung conj(L_Z) = +-L_Z, Realitaet von N^ und der Neutrino-Seite des Modells:")
KP = {}
for Zn in "STC":
    res = {s_: max(nrm(np.conj(LBAS[Zn][j]) - s_ * LBAS[Zn][j]) for j in range(2)) for s_ in (+1, -1)}
    KP[Zn] = min(res, key=res.get)
    print(f"     {Zn}: conj(L_{Zn}(u)) = {KP[Zn]:+d} L_{Zn}(u)  (Rest {res[KP[Zn]]:.1e}; Gegenzeichen {res[-KP[Zn]]:.2f})")
print(f"     N^ in der Kopienbasis: ||Im N^|| = {nrm(Nh.imag):.1e} (reell symmetrisch); UN reell: {np.abs(UN.imag).max():.1e}")
for Zn, chi in (("S", 0.0), ("T", math.pi / 2)):
    Un2 = Dchi(chi).conj().T @ UN
    print(f"     {Zn}-Modell: Neutrino-Seite D^+ U_nu: max |Im| = {np.abs(Un2.imag).max():.4f}; Modell als Ganzes ist K-invariant bis auf Phase (Kopplung K-Paritaet {KP[Zn]:+d}, Neutrinos {'reell' if np.abs(Un2.imag).max()<1e-12 else 'nicht reell'})")
print("     Wirkung von K auf P = (2/3) L_Z(Delta u) (Kopplung der geladenen Seite) und C0: conj(C(rho,delta)) = C(rho,-delta): ||conj(C0) - C(1,-delta0)|| = " + f"{nrm(np.conj(C0) - km.Cmat(1.0, -D0_)):.1e}")

# ================================================================== K2
banner("K2  Gemeinsamer Erzeuger: dN^/d delta bei delta = pi/6 - phi, X_nu aus i[X_nu, N^] = ausserdiagonaler Teil, X aus H499")
dnu0 = math.pi / 6 - PHI
def Nh_of(d): return km.Nhat(d, 1, 2.0 / 3.0)
h = 1e-6
dN_num = (Nh_of(dnu0 + h) - Nh_of(dnu0 - h)) / (2 * h)
# analytisch: sympy ueber brannen (Reihenfolge nach |l| am Punkt festhalten)
dl = sp.symbols("dl", real=True)
wK = sp.sqrt(6 * sp.Rational(2, 3) - 2)
lvals = km.brannen(dnu0, 2.0 / 3.0); order_ = np.argsort(abs(lvals))
lsym = [1 + wK * sp.cos(dl + 2 * sp.pi * k / 3) for k in range(3)]
ls = [lsym[i] for i in order_]
c_s = ls[0] - 1; b_s = sp.sqrt(((ls[1] - ls[2]) ** 2 - c_s ** 2) / 8)
Nsym = sp.Matrix([[1, b_s, c_s], [b_s, 1, -b_s], [c_s, -b_s, 1]])
dNsym = Nsym.diff(dl)
dN_an = np.array(dNsym.subs(dl, dnu0).evalf(30).tolist(), dtype=float)
print(f"  Punkt: delta_nu = pi/6 - phi = {deg(dnu0):.9f} Grad (phi = {PHI}); Reihenfolge der Brannen-Wurzeln nach |l|: {list(order_)}; l = {np.round(lvals, 9)}")
print(f"  N^ = \n{np.round(Nh, 9)}\n  dN^/d delta numerisch (zentral, h = 1e-6) = \n{dN_num}\n  analytisch (sympy, brannen) = \n{dN_an}\n  Differenz num/analytisch {np.abs(dN_num - dN_an).max():.2e}; dN^ reell symmetrisch: Rest {np.abs(dN_an - dN_an.T).max():.1e}")
dN = dN_an
lam, V = np.linalg.eigh(Nh)
print(f"  Eigenwerte von N^: {lam} (Abstaende {lam[1]-lam[0]:.6f}, {lam[2]-lam[1]:.6f}); V reell: {np.abs(V.imag).max():.1e}")
dNt = V.conj().T @ dN @ V
Diag = np.diag(np.diag(dNt)); Off = dNt - Diag
print(f"  dN^ in der Eigenbasis von N^: Diagonale (d lambda_k/d delta) = {np.diag(dNt).real}; ||Diagonalteil|| = {nrm(Diag):.6f}, ||Aussendiagonalteil|| = {nrm(Off):.6f}; Brannen d l_k/d delta = {np.sort([-km.weight(2/3)*math.sin(dnu0 + 2*math.pi*k/3) for k in range(3)])} (sortiert) vs {np.sort(np.diag(dNt).real)}")
def solve_Xg(Pm, C):
    l, W = np.linalg.eigh(C); Pt = W.conj().T @ Pm @ W; Xt = np.zeros((3, 3), complex)
    for m in range(3):
        for n in range(3):
            if m != n: Xt[m, n] = -1j * Pt[m, n] / (l[n] - l[m])
    return W @ Xt @ W.conj().T
print("  Konvention H499 (k730 solve_X): i[X, C0] = P, Xt_mn = -i Pt_mn / (l_n - l_m); hier gleich: i[X_nu, N^] = Aussendiagonalteil von dN^ (in der Eigenbasis), X_nu in der Eigenbasis ohne Diagonale.")
Off_orig = V @ Off @ V.conj().T
Xnu = solve_Xg(Off_orig, Nh)
print(f"  Probe: ||i[X_nu, N^] - Off|| = {nrm(1j*(Xnu@Nh - Nh@Xnu) - Off_orig):.2e}; X_nu hermitesch: {nrm(Xnu - Xnu.conj().T):.1e}; ||X_nu|| = {nrm(Xnu):.8f}")
print(f"  X_nu: Realteil ||Re|| = {nrm(Xnu.real):.2e}, Imaginaerteil ||Im|| = {nrm(Xnu.imag):.8f}; Im antisymmetrisch: {np.abs(Xnu.imag + Xnu.imag.T).max():.1e}; Re symmetrisch/null: {np.abs(Xnu.real).max():.1e}  (N^ reell symmetrisch -> X_nu rein imaginaer antisymmetrisch, d.h. ein reiner Strom X_nu = c.L)")
print(f"  X_nu = Sum c_k J_k: c = {[HSr(J_, Xnu)/2 for J_ in ([ (lambda M: M)(np.array([[0,1j,0],[-1j,0,0],[0,0,0]],complex)), np.array([[0,0,0],[0,0,1j],[0,-1j,0]],complex), np.array([[0,0,1j],[0,0,0],[-1j,0,0]],complex) ])]} in (J01, J12, J02)")
# geladenes X aus H499
KAP = 2.0 / 3.0 * 6 * math.sqrt(2 / 3) * math.sin(PHI / 2)
C0c = km.Cmat(1.0, D0_)
Xc = solve_Xg(P1, C0c)
print(f"  Geladenes X (H499: C0 = Cmat(1, delta0), delta0 = {deg(D0_):.6f} Grad, P = P1 aus k732): ||X|| = {nrm(Xc):.8f} (H499: 0.08687099); ||i[X, C0] - P|| = {nrm(1j*(Xc@C0c - C0c@Xc) - P1):.2e}; X hermitesch {nrm(Xc - Xc.conj().T):.1e}")
Ja = [np.array([[0,1j,0],[-1j,0,0],[0,0,0]],complex), np.array([[0,0,0],[0,0,1j],[0,-1j,0]],complex), np.array([[0,0,1j],[0,0,0],[-1j,0,0]],complex)]
symb = []
for i in range(3):
    for j in range(i + 1, 3):
        M = np.zeros((3, 3), complex); M[i, j] = M[j, i] = 1; symb.append(M)
for dv in ([1, -1, 0], [1, 1, -2]): symb.append(np.diag(np.array(dv, float)).astype(complex))
circ_s = Tn + T2n; Qs = []
for m in [circ_s / nrm(circ_s)] + [m / nrm(m) for m in symb]:
    v = m.copy()
    for q in Qs: v = v - HS(q, v) * q
    if nrm(v) > 1e-10: Qs.append(v / nrm(v))
def strom_tensor(X):
    Xa = sum(HSr(J_, X) / 2 * J_ for J_ in Ja); Xs = sum(HS(q, X) * q for q in Qs[1:])
    n2 = nrm(X) ** 2
    return nrm(Xa) ** 2 / n2, nrm(Xs) ** 2 / n2, nrm(X - Xa - Xs) ** 2 / n2
fa_c, fs_c, fr_c = strom_tensor(Xc); fa_n, fs_n, fr_n = strom_tensor(Xnu)
print(f"  Strom/Tensor (Antisymmetrisch G_anti = Strom, Symmetrisch G_sym = Tensor; Rest = Zirkulante/Spur): X (geladen): Strom {fa_c:.6f} Tensor {fs_c:.6f} Rest {fr_c:.1e}  (H499: 0.280873 / 0.719127); X_nu: Strom {fa_n:.6f} Tensor {fs_n:.6f} Rest {fr_n:.1e}")
print(f"  Verhaeltnis Strom/Tensor: X {fa_c/fs_c:.6f}; X_nu {'unendlich (Tensor = %.1e)' % fs_n if fs_n < 1e-12 else fa_n/fs_n}")
def classes(X):
    B = WE.conj().T @ X @ WE; tot = HSr(B, B); out = {}
    for q in (0, 1, -1, 2, -2):
        out[q] = sum(abs(B[i, j]) ** 2 for i in range(3) for j in range(3) if MV[i] - MV[j] == q) / tot
    A1 = np.zeros((3, 3), complex)
    for (i, j) in ((1, 0), (0, 2), (2, 1)): A1[i, j] = B[i, j]
    AZ = {"S": np.zeros((3, 3), complex), "T": np.zeros((3, 3), complex), "C": np.zeros((3, 3), complex)}
    AZ["S"][1, 0], AZ["S"][0, 2] = 2, 2; AZ["T"][1, 0], AZ["T"][0, 2] = 2, -2; AZ["C"][2, 1] = 2 * R2 * 1j
    kap = {Zn: np.trace(AZ[Zn].conj().T @ A1) / np.trace(AZ[Zn].conj().T @ AZ[Zn]) for Zn in "STC"}
    sh = {Zn: abs(kap[Zn]) ** 2 * 8 / HSr(A1, A1) if HSr(A1, A1) > 1e-30 else float("nan") for Zn in "STC"}
    ab = {"S": abs(B[1, 0] + B[0, 2]) ** 2 / 2, "T": abs(B[1, 0] - B[0, 2]) ** 2 / 2}
    return out, sh, HSr(A1, A1) / tot, kap, B, ab
def report_classes(nm, X):
    out, sh, a1, kap, B, ab = classes(X)
    print(f"  {nm}: Normanteile je Klasse q = m - m' (Betragsquadrate der Eintraege |m><m'|, relativ zu ||X||^2): q=0 {out[0]:.6f}; q=+1 {out[1]:.6f}; q=-1 {out[-1]:.6f}; q=+2 {out[2]:.6f}; q=-2 {out[-2]:.6f}; Summe {sum(out.values()):.12f}")
    print(f"      Z3-Klasse +1 (= q=+1 und q=-2: Positionen (+,0), (0,-), (-,+)): Anteil an ||X||^2 = {a1:.6f}; Zerlegung dort nach A_S = (2,2,0), A_T = (2,-2,0), A_C = (0,0,2 sqrt2 i): S {sh['S']:.6f} T {sh['T']:.6f} C {sh['C']:.6f} (Summe {sum(sh.values()):.9f}); |kappa_Z| = {abs(kap['S']):.6f}, {abs(kap['T']):.6f}, {abs(kap['C']):.6f}")
    q1 = abs(B[1, 0]) ** 2 + abs(B[0, 2]) ** 2
    print(f"      nur literal q = +1 (Positionen (+,0), (0,-); ohne c): S:T = {(ab['S'])/(ab['S']+ab['T']) if ab['S']+ab['T']>1e-30 else float('nan'):.6f} : {(ab['T'])/(ab['S']+ab['T']) if ab['S']+ab['T']>1e-30 else float('nan'):.6f}; B[+,0] = {B[1,0]:.6f}, B[0,-] = {B[0,2]:.6f}, B[-,+] = {B[2,1]:.6f}")
    return B, sh
report_classes("X (geladen, H499)", Xc)
report_classes("X_nu            ", Xnu)
def angle(A, B_): return math.acos(max(-1, min(1, HSr(A, B_) / (nrm(A) * nrm(B_)))))
def del0(X):
    B = WE.conj().T @ X @ WE; B = B - np.diag(np.diag(B)); return WE @ B @ WE.conj().T
print(f"  HS-Winkel zwischen X_nu und X (normiert): {angle(Xnu, Xc):.9f} rad = {deg(angle(Xnu, Xc)):.6f} Grad; cos = {HSr(Xnu, Xc)/(nrm(Xnu)*nrm(Xc)):.9f}")
print(f"  nach Entfernen von Klasse 0 (Diagonale in der Umlauf-Eigenbasis): Winkel {angle(del0(Xnu), del0(Xc)):.9f} rad = {deg(angle(del0(Xnu), del0(Xc))):.6f} Grad; Normen {nrm(del0(Xnu)):.6f}, {nrm(del0(Xc)):.6f}")
Xa_c = sum(HSr(J_, Xc) / 2 * J_ for J_ in Ja)
print(f"  Winkel X_nu gegen den Strom-Teil von X (Vektorteil b.L): {deg(angle(Xnu, Xa_c)):.6f} Grad; Winkel nach Klasse-0-Abzug {deg(angle(del0(Xnu), del0(Xa_c))):.6f} Grad")
report_classes("Strom-Teil von X ", Xa_c)
print("  Kriterien der Vorab-Notiz (nur Messwerte): 'X_nu parallel X' = Winkel < 1e-6 rad: " + ("erfuellt" if angle(Xnu, Xc) < 1e-6 else "nicht erfuellt") + f"; gleicher S:T-Anteil (Abweichung < 1e-6): S-Anteil X_nu {classes(Xnu)[1]['S']:.6f} gegen X {classes(Xc)[1]['S']:.6f} (Differenz {abs(classes(Xnu)[1]['S']-classes(Xc)[1]['S']):.2e}); 'Neutrino-Drehung reiner Strom' = T- und C-Anteil < 1e-9 relativ: T {classes(Xnu)[1]['T']:.3e}, C {classes(Xnu)[1]['C']:.3e}")

# ================================================================== K3
banner("K3  C ausschliessen: (a) Elektron-Eigenvektor unter C, (b) Kanten-Woerterbuch H263, (c) Fundstellen -> k735_fundstellen.md")
print("  (a) exakt (sympy): m = 0-Vektor w0 = WE[:,0] = (1,-1,1)/sqrt3 ist Eigenvektor von C0(rho, delta) + s L_C(u) fuer alle rho, delta, s, u.")
rho_, del_, s_, u1_, u2_ = sp.symbols("rho delta s u1 u2", real=True)
Tsp = sp.Matrix([[0, 0, 1], [-1, 0, 0], [0, -1, 0]])
C0sp = sp.eye(3) + rho_ / sp.sqrt(2) * (sp.exp(sp.I * del_) * Tsp + sp.exp(-sp.I * del_) * Tsp * Tsp)
AC = sp.zeros(3, 3); AC[2, 1] = 2 * sp.sqrt(2) * sp.I
LC1 = (AC + AC.H) / 2; LC2 = (AC - AC.H) / (2 * sp.I)
LCo = lambda u1, u2: WEs * (u1 * LC1 + u2 * LC2) * WEs.H
Msp = C0sp + s_ * LCo(u1_, u2_)
w0s = WEs[:, 0]
resv = (Msp * w0s - ((w0s.H * Msp * w0s)[0, 0]) * w0s).applyfunc(lambda t_: sp.simplify(sp.expand_complex(t_)))
print(f"      (C0 + s L_C(u)) w0 - <w0|M|w0> w0 = {resv.T.tolist()} (symbolisch, exakt)")
print(f"      Eigenwert <w0|M|w0> = {sp.simplify(sp.expand_complex((w0s.H * Msp * w0s)[0, 0]))} (= 1 + sqrt2 rho cos delta, unabhaengig von s und u); L_C(u) w0 = {sp.simplify(LCo(u1_, u2_) * w0s).T.tolist()}")
# numerisch: LBAS C = LC in Eigenbasis exakt?
print(f"      numerisch: L_C(e_j) (LBAS) - exakte WE LC_j WE^+: {max(nrm(LBAS['C'][j] - np.array((WEs*(LC1 if j==0 else LC2)*WEs.H).evalf(30).tolist(), dtype=complex)) for j in range(2)):.1e}")
dmax = 0.0; row_dev = 0.0; nreorder = 0; n_ok = 0
w0n = WE[:, 0]
for _ in range(200):
    rho = rng.uniform(0.2, 1.8); dl_ = rng.uniform(0, 2 * math.pi); st = rng.uniform(-2, 2); uu = rng.normal(size=2)
    M = km.Cmat(rho, dl_) + st * Lval(LBAS["C"], uu)
    dmax = max(dmax, np.linalg.norm(M @ w0n - (w0n.conj() @ M @ w0n) * w0n))
    v_, U_ = km.eig_sorted(M)
    # Zeile des Index, dessen Eigenvektor w0 ist
    idx = int(np.argmax([abs(np.vdot(U_[:, i], w0n)) for i in range(3)]))
    row = abs(U_[:, idx].conj() @ UN) ** 2; row0 = abs(w0n.conj() @ UN) ** 2
    row_dev = max(row_dev, np.abs(row - row0).max())
    if idx != 0: nreorder += 1
print(f"      numerisch, 200 Zufallspunkte (rho in (0.2, 1.8), delta, s in (-2, 2), u Zufall): max ||M w0 - lambda w0|| = {dmax:.1e}; max Abweichung der Zeile |<w0|U_nu,j>|^2 (Zeile des Eigenvektors w0) von dem von C0 allein = {row_dev:.1e}; Punkte, in denen w0 nicht der kleinste |Eigenwert| (also nicht 'Elektron') ist: {nreorder}")
print("      Erste Zeile der Mischung (Index kleinster |Eigenwert|, wenn dies w0 ist): (|<w0|nu_j>|^2)_j = " + str(np.round(abs(w0n.conj() @ UN) ** 2, 9)) + " (hier fest durch UN, unabhaengig von rho, delta, s, u).")
# C0 allein (Massenfit), C-Modell, S-, T-Modell
A0, q0, e0 = mixP(np.zeros((3, 3), complex))
print("  Zahlen am Registerpunkt (Massenfit frei in rho, delta_e wie k734):")
def mixrow(lbl, P):
    A, q, e = mixP(P); print(f"      {lbl:32s}: s12 {A['s12']:.9f} s13 {A['s13']:.9f} s23 {A['s23']:.6f} dCP {A['dcp']:.3f}  | rho {q[0]:.6f} de {deg(q[1])%360:.4f} (Massenrest {e:.1e})"); return A
Z0 = mixrow("C0 allein (P = 0)", np.zeros((3, 3), complex))
ZS = mixrow("S: P = (2/3) L_S(Delta u)", Pjs("S", ucoord)); ZT = mixrow("T: P = (2/3) L_T(Delta u)", Pjs("T", ucoord)); ZC = mixrow("C: P = (2/3) L_C(Delta u)", Pjs("C", ucoord))
print(f"      C-Modell gegen C0 allein: |Delta s12| = {abs(ZC['s12']-Z0['s12']):.1e}, |Delta s13| = {abs(ZC['s13']-Z0['s13']):.1e}")
print("  Erste Ordnung am Registerpunkt: P(eps) = eps (2/3) L_Z(Delta u), Massenfit frei; d s/d eps bei eps = 0 (zentral, h = 1e-4) und Gesamtaenderung (eps = 1) - (eps = 0):")
for Zn in "STC":
    hh = 1e-4
    Ap = mixP(hh * Pjs(Zn, ucoord))[0]; Am = mixP(-hh * Pjs(Zn, ucoord))[0]; A1_ = mixP(Pjs(Zn, ucoord))[0]
    d12 = (Ap["s12"] - Am["s12"]) / (2 * hh); d13 = (Ap["s13"] - Am["s13"]) / (2 * hh)
    print(f"      {Zn}: d s12/d eps = {d12:+.6f}, d s13/d eps = {d13:+.6f}; Gesamt: Delta s12 = {A1_['s12']-Z0['s12']:+.6f}, Delta s13 = {A1_['s13']-Z0['s13']:+.6f} (Register 0.304046 / 0.021797; C0 allein {Z0['s12']:.6f} / {Z0['s13']:.6f})")
# Staerke s in Einheiten: finite Differenz in s fuer feste Richtung  (Delta u) -- Delta s12(s) fuer s = 0.05, 0.1, 0.2 (relativ zu 2/3)
print("  Zusatz: Delta s12, Delta s13 gegen C0 allein fuer Staerken eps = 0.25, 0.5, 1, 2 (P = eps (2/3) L_Z(Delta u)):")
for Zn in "STC":
    out = []
    for ep in (0.25, 0.5, 1.0, 2.0):
        r = mixP(ep * Pjs(Zn, ucoord))
        out.append("--" if r[0] is None else f"({r[0]['s12']-Z0['s12']:+.5f}, {r[0]['s13']-Z0['s13']:+.5f})")
    print(f"      {Zn}: " + "  ".join(out))

print("\n  (b) Kanten-Woerterbuch H263: P_k = L_Z(u_k) + m U~ (U~ = i(T - T^2) = sqrt3 U), u_k = ON-Koordinaten der Kopie k (k732 Zeile 274); 'wirkt nur auf der Kante gegenueber k': Zeile k und Spalte k von P_k + m U~ null.")
print(f"      u_k = {[np.round(u, 6).tolist() for u in uk]}; Summe u_k = {np.round(sum(uk), 12).tolist()}")
def edge_vec(M, k):
    idx = [(k, j) for j in range(3)] + [(i, k) for i in range(3) if i != k]
    return np.array([M[i, j] for (i, j) in idx])
bestm = {}
print(f"      {'Z':2s} {'k':2s} {'Rest(m=0)':>12s} {'bestes reelles m':>18s} {'Rest(m_reell)':>14s} {'rel.':>9s} {'bestes komplexes m':>26s} {'Rest(m_kompl)':>14s}")
for Zn in "STC":
    for k in range(3):
        Pk = Lval(LBAS[Zn], uk[k]); v0 = edge_vec(Pk, k); v1 = edge_vec(UTILDE, k)
        A_r = np.concatenate([v1.real, v1.imag]); b_r = -np.concatenate([v0.real, v0.imag])
        mr = float(np.dot(A_r, b_r) / np.dot(A_r, A_r)) if np.dot(A_r, A_r) > 0 else 0.0
        rr_ = np.linalg.norm(v0 + mr * v1)
        mc = complex(np.vdot(v1, -v0) / np.vdot(v1, v1)); rc = np.linalg.norm(v0 + mc * v1)
        bestm[(Zn, k)] = (mr, rr_, mc, rc)
        print(f"      {Zn:2s} {k:2d} {np.linalg.norm(v0):12.6f} {mr:+18.9f} {rr_:14.3e} {rr_/np.linalg.norm(Pk):9.2e} {mc.real:+13.6f}{mc.imag:+11.6f}i {rc:14.3e}")
for Zn in "STC":
    print(f"      kleinster Rest je Z (reelles m): {Zn}: min_k {min(bestm[(Zn,k)][1] for k in range(3)):.3e}, max_k {max(bestm[(Zn,k)][1] for k in range(3)):.3e}; komplexes m: min {min(bestm[(Zn,k)][3] for k in range(3)):.3e}, max {max(bestm[(Zn,k)][3] for k in range(3)):.3e}")
# Kontrolle S: Rest gegen sqrt2 J_edge
JA3 = [Ja[0], Ja[1], Ja[2]]   # J01, J12, J02
Pk_true = [R2 * Ja[1], R2 * Ja[2], R2 * Ja[0]]
for Zn in "S":
    print(f"      Kontrolle S: ||(L_S(u_k) + m U~) - sqrt2 J_edge|| = {[round(nrm(Lval(LBAS['S'], uk[k]) + bestm[('S',k)][0]*UTILDE - Pk_true[k]),12) for k in range(3)]} (m = {[round(bestm[('S',k)][0],6) for k in range(3)]}); {[round(nrm(Lval(LBAS['S'], uk[k]) - bestm[('S',k)][0]*UTILDE*0 - Pk_true[k]),6) for k in range(3)]} ohne m")
print("      Hinweis zur Normierung: Rest absolut (HS-artige Euklidnorm der Zeile-k/Spalte-k-Eintraege, ohne Doppelzaehlung von (k,k)); ||L_Z(e_k)|| = 2; relativ = Rest/||P_k||.")
print("      Gleiches Programm mit m ueber beide Vorzeichen: das beste reelle m ist das Minimum der quadratischen Funktion (exakt, lineare kleinste Quadrate); keine Schwelle angepasst.")
print("\n  (c) Fundstellen: siehe k735_fundstellen.md")
print("\nFertig.")
