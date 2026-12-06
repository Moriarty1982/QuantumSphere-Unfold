"""k729 (Test H498): Strom -> Massenterm: additiv (C + P) oder Drehung (e^{iX} C0 e^{-iX})?  Rechenteil K0-K4 gemaess Vorab_H498.md, OHNE Urteil.
Aufruf aus diesem Ordner: python3 k729_strom_massenterm_h498.py > k729_out.txt
Bausteine (Cmat, E1, E2, Nhat, eig_sorted, angles, full_model, P0) aus k525_modell.py (relativer Pfad, wie k727).
Sympy: exakte Orthogonalitaeten; numpy/scipy: Zahlen (Doppelte Genauigkeit); mpmath-Kontrolle in k729c / Wolfram in k729b.
"""
import math, os, sys, itertools
import numpy as np
import sympy as sp
from scipy.linalg import expm
from scipy.optimize import brentq, least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as km

np.set_printoptions(linewidth=200, precision=8, suppress=False)
deg, rad = np.degrees, np.radians
P0 = km.P0
PHI = P0["phi"]; ME, MMU, MTAU = P0["me"], P0["mmu"], P0["mtau"]
R2, R3 = math.sqrt(2), math.sqrt(3)
HS = lambda A, B: np.trace(A.conj().T @ B)          # Hilbert-Schmidt-Skalarprodukt
nrm = lambda A: math.sqrt(abs(HS(A, A)))
def hd(t): return f"{t}"
def banner(s): print("\n" + "=" * 118 + "\n" + s + "\n" + "=" * 118)
print("=" * 118); print("H498 (k729)  Strom -> Massenterm: additiv oder Drehung?  K0-K4 (Rechenteil, ohne Urteil)"); print("=" * 118)

# ------------------------------------------------------------------ Messwerte (sigma): Quellen
MEAS = {   # (Wert, sigma, Quelle)
    "s12": (0.3036, 0.0064, "JUNO 2026 (k525 INPUTS f12, k370 S12/S12E)"),
    "s13": (0.02248, 0.00056, "NuFIT 6.1 (k525 INPUTS f13, k370 S13/S13E)"),
    "s23": (0.470, 0.017, "NU-Tabelle k257 (H126); reproduziert +1,44 sigma fuer 0,49449 aus H261/H263"),
    "dcp": (212.0, None, "NU-Tabelle k257 (H126): 212 +26 -41 Grad (asymmetrisch)"),
}
REG = dict(s12=0.30405, s13=0.02180, s23=0.49449, dcp=101.5)   # Register v5.11.0 (Voll), gedruckte Rundung

# ------------------------------------------------------------------ gemeinsame Bausteine
def kappa_of(phi, lam=None): return (P0["lam"] if lam is None else lam) * 6 * math.sqrt(2 / 3) * math.sin(phi / 2)
def a_of(phi): return math.radians(-P0["a0"]) - phi / 2           # edge = -1
def Pmat(phi, s=1, t=1.0): return t * s * kappa_of(phi) * (math.cos(a_of(phi)) * km.E1 + math.sin(a_of(phi)) * km.E2)
Tn = km.T.astype(complex)
def Un_of(x_nu, K=2.0/3.0): return km.eig_sorted(km.Nhat(math.pi / 6 - x_nu, 1, K))[1]
def mix_from_M(M, x_nu=PHI):
    Ue = km.eig_sorted(M)[1]
    A = km.angles(Ue.conj().T @ Un_of(x_nu)); return A
def fmt(A): return f"s12={A['s12']:.6f} s13={A['s13']:.6f} s23={A['s23']:.6f} dcp={A['dcp']:.4f} sin_d={A['sd']:+.6f} |Ue1|^2={A['Ue1']:.6f}"
def eigs(M): return np.sort(np.linalg.eigvalsh(M))

# ================================================================== K0
banner("K0  Kontrolle: Registerwerte und Seed-Fit aus H496")
rho_cf = lambda kap: math.sqrt(1 - kap ** 2 / 3)
KAP = kappa_of(PHI); A_ = a_of(PHI)
print(f"  P0: phi = {PHI}, kappa = {KAP:.12f} (kappa^2 = {KAP**2:.10e}), a = {deg(A_):.6f} Grad, s = +1")
FULL = km.full_model(P0)
print("  (i) full_model (Fit (rho, delta_e) an GEMESSENE Massen, solve_charged): ", fmt(FULL))
for k_, lab in (("s12", "sin^2 th12"), ("s13", "sin^2 th13"), ("s23", "sin^2 th23"), ("dcp", "delta_CP")):
    print(f"      {lab}: Register {REG[k_]} ; full_model {FULL[k_]:.6f} ; Abweichung {FULL[k_]-REG[k_]:+.2e}")
rho_m, Ue_m = km.solve_charged(Pmat(PHI), (ME, MMU, MTAU), km.START_D)
# delta_e des Fits: aus Matrixphase neu bestimmen (solve_charged gibt nur rho, U): nochmal den Fit machen
def fit_masses(P, masses, d0):
    sq = np.sqrt(np.array(masses)); tgt = sq / sq[2]
    f = lambda q: np.sort(abs(np.linalg.eigvalsh(km.Cmat(q[0], q[1]) + P)))
    res = lambda q: (f(q)[:2] / f(q)[2] - tgt[:2]) / tgt[:2]
    r = least_squares(res, [1.0, d0], xtol=1e-15, ftol=1e-15, gtol=1e-15); return r.x
rho_f, de_f = fit_masses(Pmat(PHI), (ME, MMU, MTAU), km.START_D)
print(f"      Massenfit: rho = {rho_f:.10f}, delta_e = {deg(de_f % (2*math.pi)):.6f} Grad")
# Seed-Massen: K = 2/3 exakt, theta aus m_e/m_mu (ungestoerte Form), lam_k = 1 + sqrt2 cos(theta + 2 pi k/3)
phi_seed = km.phi_from_masses(ME, MMU, 2.0 / 3.0); th_seed = math.pi / 12 - phi_seed
lam_seed = np.array([1 + R2 * math.cos(th_seed + 2 * math.pi * k / 3) for k in range(3)])
print(f"  Seed: phi_seed = {phi_seed:.12f} (P0 phi = {PHI}, Differenz {PHI-phi_seed:+.2e}); theta = {th_seed:.12f}; lam_k = {lam_seed}, Summe^2 = {np.sum(lam_seed**2):.12f}")
def seed_additive(phi_P, phi_nu):
    kap = kappa_of(phi_P); rho = rho_cf(kap); P = Pmat(phi_P)
    detT = float(np.prod(lam_seed))
    f = lambda d: np.linalg.det(km.Cmat(rho, d) + P).real - detT
    ds = np.linspace(0.5, 4.0, 4000); fv = [f(d) for d in ds]
    roots = [brentq(f, ds[i], ds[i+1], xtol=1e-15) for i in range(len(ds)-1) if fv[i]*fv[i+1] < 0]
    return rho, roots, P
for lab, pp in (("kappa, a aus P0 phi", PHI), ("kappa, a aus phi_seed", phi_seed)):
    rho, roots, P = seed_additive(pp, PHI)
    print(f"  (ii) Seed-additiv ({lab}): rho = sqrt(1-kappa^2/3) = {rho:.10f}; Nullstellen der Kubik det(M) = det(Seed) in delta (Grad, Bereich 0.5..4 rad): {[round(float(deg(r)),6) for r in roots]}")
rho_A, roots_A, P_A = seed_additive(PHI, PHI)
sel = [r for r in roots_A if abs(deg(r) - 132.637564) < 1.0]
DE_A = sel[0]
M_A = km.Cmat(rho_A, DE_A) + P_A
print(f"      gewaehlt delta_e = {deg(DE_A):.9f} Grad (Soll H496: 132,637564; rho Soll 0,9993036858 -> Differenz rho {rho_A-0.9993036858:+.2e}, delta {deg(DE_A)-132.637564:+.2e} Grad)")
print(f"      Eigenwerte M_A = {eigs(M_A)}; Seed (sortiert) = {np.sort(lam_seed)}; max Abw. = {np.max(abs(eigs(M_A)-np.sort(lam_seed))):.2e}; Spur(M_A^2)/Spur(M_A)^2 = {np.trace(M_A@M_A).real/np.trace(M_A).real**2:.12f}")
MIX_A = mix_from_M(M_A)
print("  Mischung M_A (additiv, Seed-Massen):", fmt(MIX_A))
print("  Mischung full_model (additiv, gemessene Massen):", fmt(FULL))
print(f"  Differenz M_A - full_model: " + ", ".join(f"{k}: {MIX_A[k]-FULL[k]:+.2e}" for k in ('s12','s13','s23','dcp','sd','Ue1')))

# ================================================================== K1
banner("K1  Orthogonalitaet, X, Drehungsform M_D = e^{iX} C0 e^{-iX}")
rho_s, d_s, kap_s, a_s, s_s = sp.symbols("rho delta kappa a s", real=True)
def Es(i, j): M = sp.zeros(3, 3); M[i, j] = 1; return M
R2s, R3s = sp.sqrt(2), sp.sqrt(3)
Ts = sp.Matrix([[0, 0, 1], [-1, 0, 0], [0, -1, 0]])
E1s = sp.I * (-Es(0, 1) + Es(1, 0) + Es(1, 2) - Es(2, 1)) / 2
E2s = sp.I * (Es(0, 1) - Es(1, 0) + Es(1, 2) - Es(2, 1)) / (2 * R3s) - sp.I * (Es(0, 2) - Es(2, 0)) / R3s
Ps = s_s * kap_s * (sp.cos(a_s) * E1s + sp.sin(a_s) * E2s)
simp = lambda x: sp.simplify(sp.expand_complex(sp.expand(x)))
print("  (sympy exakt) <A, P>_HS = Spur(A^dagger P) fuer A = 1, T, T^2 (allgemein in s, kappa, a):")
for nm, A in (("1", sp.eye(3)), ("T", Ts), ("T^2", Ts * Ts)):
    print(f"      Spur({nm}^dagger P) = {simp((A.H * Ps).trace())}")
print(f"      E1, E2 hermitesch: {E1s.is_hermitian}, {E2s.is_hermitian}; Spur(E1^2) = {simp((E1s*E1s).trace())}, Spur(E2^2) = {simp((E2s*E2s).trace())}, Spur(E1 E2) = {simp((E1s*E2s).trace())}")
D0 = 2 * math.pi / 3 + math.pi / 12 - PHI
C0 = km.Cmat(1.0, D0)
l0, V0 = np.linalg.eigh(C0)
print(f"  C0 = C(1, delta0), delta0 = 2pi/3 + pi/12 - phi = {deg(D0):.6f} Grad; Eigenwerte {l0}; paarweise verschieden: min |Delta| = {min(abs(l0[i]-l0[j]) for i in range(3) for j in range(i)):.6f}")
def solve_X(P, C):
    l, V = np.linalg.eigh(C); Pt = V.conj().T @ P @ V
    diag = np.max(abs(np.diag(Pt)))
    Xt = np.zeros((3, 3), complex)
    for m in range(3):
        for n in range(3):
            if m != n: Xt[m, n] = -1j * Pt[m, n] / (l[n] - l[m])   # i[X,C]_mn = i X_mn (l_n - l_m) = P_mn
    return V @ Xt @ V.conj().T, diag
P1 = Pmat(PHI)
X, pdiag = solve_X(P1, C0)
print(f"  Diagonale von P in der Eigenbasis von C0 (muss 0 sein, <=> P senkrecht auf Kommutant): max = {pdiag:.2e}")
print(f"  X hermitesch: {np.max(abs(X-X.conj().T)):.2e};  <1,X> = {HS(np.eye(3),X):.2e}, <T,X> = {abs(HS(Tn,X)):.2e}, <T^2,X> = {abs(HS(Tn@Tn,X)):.2e}")
print(f"  Probe i[X,C0] - P: {np.max(abs(1j*(X@C0-C0@X)-P1)):.2e};  ||X||_HS = {nrm(X):.8f}, ||P|| = {nrm(P1):.8f}, ||X||/||P|| = {nrm(X)/nrm(P1):.6f}")
print("  Vorzeichenkonvention: e^{iX} C0 e^{-iX} = C0 + i[X,C0] + O(X^2) = C0 + P  => i[X,C0] = P, keine -i-Konvention noetig (Probe oben).")
print("  Eindeutigkeit: Kommutant von C0 (verschiedene Eigenwerte) = span{1,T,T^2} = in der Eigenbasis die Diagonale; X senkrecht dazu => Diagonale 0 => X eindeutig.")
print("  Skalierung t*kappa (P_t = t P, a fest):  ||M_D - (C0+P_t)||_HS / (t kappa)^2")
for t in (1.0, 0.5, 0.25, 0.125):
    Pt_ = Pmat(PHI, t=t); Xt_, _ = solve_X(Pt_, C0); U = expm(1j * Xt_); MD = U @ C0 @ U.conj().T
    print(f"      t = {t:6.3f}: ||M_D - C0 - P_t|| = {nrm(MD-C0-Pt_):.6e};  Verhaeltnis zu (t kappa)^2 = {nrm(MD-C0-Pt_)/(t*KAP)**2:.6f};  Verhaeltnis zu (t kappa)^3 = {nrm(MD-C0-Pt_)/(t*KAP)**3:.4f}")
U = expm(1j * X); MD = U @ C0 @ U.conj().T
print(f"  M_D hermitesch: {np.max(abs(MD-MD.conj().T)):.1e}; Spektrum M_D = {eigs(MD)}; C0 = {l0}; max |Delta| = {np.max(abs(eigs(MD)-l0)):.2e}; K = Spur(M_D^2)/Spur(M_D)^2 = {np.trace(MD@MD).real/np.trace(MD).real**2:.14f} (2/3 = {2/3:.14f})")
print(f"  Spur(M_D) = {np.trace(MD).real:.12f}, Spur(M_D^2) = {np.trace(MD@MD).real:.12f}, Spur(C0^2) = {np.trace(C0@C0).real:.12f} ; rho = 1 gilt (Spur(C0^2) = 3 + 3 rho^2)/ ... {np.trace(C0@C0).real:.6f}")
print(f"  Zusatz: ||M_D - C0|| = {nrm(MD-C0):.6f} (= ||P|| in erster Ordnung: {nrm(P1):.6f})")

# ================================================================== K2
banner("K2  Zerlegung von X nach G_anti, G_sym, Rest")
def jm(a, b): M = np.zeros((3, 3), complex); M[a, b] = 1j; M[b, a] = -1j; return M
J01, J12, J02 = jm(0, 1), jm(1, 2), jm(0, 2)
chkE1 = (-J01 + J12) / 2; chkE2 = (J01 + J12) / (2 * R3) - J02 / R3
print(f"  Basis j_ab = i(E_ab - E_ba): E1 = (-j01+j12)/2: Abw. {np.max(abs(chkE1-km.E1)):.1e}; E2 = (j01+j12)/(2 sqrt3) - j02/sqrt3: Abw. {np.max(abs(chkE2-km.E2)):.1e}; Spur(j_ab j_cd) = 2 delta: {np.max(abs(np.array([[np.trace(p@q).real for q in (J01,J12,J02)] for p in (J01,J12,J02)])-2*np.eye(3))):.1e}")
Ja = [J01, J12, J02]
xab = np.array([HS(j, X).real / 2 for j in Ja])
Xanti = sum(c * j for c, j in zip(xab, Ja))
print(f"  Koeffizienten X_anti = sum x_ab j_ab: x = (j01, j12, j02) = {xab};  Summe x = {xab.sum():.2e} (Zirkulant-Richtung i(T-T^2) = j01+j12+j02, X senkrecht dazu)")
# G_sym: reelle symmetrische, spurfreie, nicht zirkulante Matrizen
symb = []
for i in range(3):
    for j in range(i + 1, 3):
        M = np.zeros((3, 3), complex); M[i, j] = M[j, i] = 1; symb.append(M)
for dvec in ([1, -1, 0], [1, 1, -2]):
    symb.append(np.diag(np.array(dvec, float)).astype(complex))
circ_s = Tn + Tn @ Tn                                           # symmetrischer Zirkulant
B = [m / nrm(m) for m in symb]
# orthonormalisieren und den symmetrischen Zirkulanten herausnehmen
Q = []
for m in [circ_s / nrm(circ_s)] + B:
    v = m.copy()
    for q in Q: v = v - HS(q, v) * q
    if nrm(v) > 1e-10: Q.append(v / nrm(v))
Gsym_basis = Q[1:]                                              # Q[0] = Zirkulant
Xsym = sum(HS(q, X) * q for q in Gsym_basis)
Xcirc_sym = HS(Q[0], X) * Q[0]
Xrest = X - Xanti - Xsym
nx2 = nrm(X) ** 2
print(f"  dim G_sym (reell symmetrisch, spurfrei, nicht zirkulant) = {len(Gsym_basis)}; Spur der Elemente: {max(abs(np.trace(q)) for q in Gsym_basis):.1e}")
print(f"  Normquadrat-Bruchteile von X: G_anti {nrm(Xanti)**2/nx2:.12f} ; G_sym {nrm(Xsym)**2/nx2:.12f} ; zirkulant-symmetrisch {nrm(Xcirc_sym)**2/nx2:.2e} ; Rest {nrm(Xrest)**2/nx2:.3e}  (Summe {(nrm(Xanti)**2+nrm(Xsym)**2+nrm(Xcirc_sym)**2+nrm(Xrest)**2)/nx2:.12f})")
print(f"  ||X||^2 = {nx2:.10e}; ||X_anti||^2 = {nrm(Xanti)**2:.10e}; ||X_sym||^2 = {nrm(Xsym)**2:.10e}")
print(f"  X reell-symmetrischer Teil Re(X) = {np.real(X).round(6).tolist()};  Im(X) antisymmetrisch: {np.max(abs(np.imag(X)+np.imag(X).T)):.1e}")
# Stromanteil allein
Pcomm = 1j * (Xanti @ C0 - C0 @ Xanti)
print(f"  i[X_anti, C0] = P_anti-Bild: ||i[X_anti,C0] - P|| = {nrm(Pcomm-P1):.6e} (||P|| = {nrm(P1):.6e}); i[X_sym, C0] reproduziert den Rest: ||i[X_sym,C0] - (P - i[X_anti,C0])|| = {nrm(1j*(Xsym@C0-C0@Xsym)-(P1-Pcomm)):.2e}")
print(f"  Anteil von P in G_anti-Richtung durch X_anti: <P, i[X_anti,C0]>/||P||^2 = {HS(P1,Pcomm).real/nrm(P1)**2:.8f}; senkrechter Anteil {nrm(Pcomm-HS(P1,Pcomm).real/nrm(P1)**2*P1)/nrm(P1):.6f}")
print(f"  i[X_anti, C0] liegt in G_anti? Anteil von i[X_anti,C0] ausserhalb span{{j_ab}}: {math.sqrt(max(0,nrm(Pcomm)**2-sum(abs(HS(j,Pcomm))**2/4 for j in Ja)))/nrm(Pcomm):.3e}")
# X' = c X_anti mit i[X',C0] am naechsten an P
c_opt = HS(P1, Pcomm).real / nrm(Pcomm) ** 2
Xprime = c_opt * Xanti
print(f"  X' = c X_anti, c = <P,i[X_anti,C0]>/||i[X_anti,C0]||^2 = {c_opt:.8f}; ||i[X',C0] - P|| = {nrm(1j*(Xprime@C0-C0@Xprime)-P1):.6e} ({nrm(1j*(Xprime@C0-C0@Xprime)-P1)/nrm(P1):.4f} von ||P||)")

# ================================================================== K3
banner("K3  Mischung: Register, M_A (additiv, Seed), M_D (Drehung), Stromanteil von X")
MIX = {}
MIX["Register (full_model, gemessene Massen)"] = FULL
MIX["M_A additiv, Seed-Massen"] = MIX_A
MIX["M_D = e^{iX} C0 e^{-iX}"] = mix_from_M(MD)
MIX["C0 allein (kein P)"] = mix_from_M(C0)
def rot_form(Xg): Ug = expm(1j * Xg); return Ug @ C0 @ Ug.conj().T
MD_anti = rot_form(Xanti); MD_prime = rot_form(Xprime)
MIX["M(X_anti) (nur Stromanteil exponiert)"] = mix_from_M(MD_anti)
MIX["M(X') (X' = c X_anti)"] = mix_from_M(MD_prime)
print("  verwendete sigma: s12 0,0064 (JUNO 2026), s13 0,00056 (NuFIT 6.1), s23 0,017 (k257/H126; passt zu +1,44 sigma aus H261), delta_CP 212 +26 -41 Grad (k257/H126; Schranke 'gleichwertig': 1 Grad)")
sg = {"s12": 0.0064, "s13": 0.00056, "s23": 0.017}
print("  Spektren: " + "; ".join(f"{k}: {eigs(M)}" for k, M in (("M_A", M_A), ("M_D", MD), ("M(X_anti)", MD_anti), ("M(X')", MD_prime))))
for nm, A in MIX.items():
    print(f"  {nm:42s}: {fmt(A)}")
print("\n  Tabelle: Abweichung zum Register (voll) absolut und in sigma; Abstand zur Messung in sigma")
hdr = f"  {'Variante':42s} | " + " | ".join(f"{q:^30s}" for q in ("sin2 th12", "sin2 th13", "sin2 th23"))+ " | d_CP (Grad)       | sin d    | |Ue1|^2"
print(hdr)
def row(nm, A):
    cells = []
    for q in ("s12", "s13", "s23"):
        d = A[q] - FULL[q]; cells.append(f"{A[q]:.6f} Dr {d:+.2e} ({d/sg[q]:+.3f}s) M {(A[q]-MEAS[q][0])/sg[q]:+.2f}s")
    dd = A["dcp"] - FULL["dcp"]
    return f"  {nm:42s} | " + " | ".join(cells) + f" | {A['dcp']:.4f} Dr {dd:+.3f} | {A['sd']:+.6f} (Dr {A['sd']-FULL['sd']:+.1e}) | {A['Ue1']:.6f} (Dr {A['Ue1']-FULL['Ue1']:+.1e})"
for nm, A in MIX.items(): print(row(nm, A))
print(f"  (Dr = Differenz zum Register-full_model; (..s) = in sigma; M = Abstand zur Messung in sigma; delta_CP Messung {MEAS['dcp'][0]} Grad)")
def window(A):
    ok = all(abs((A[q]-MEAS[q][0])/sg[q]) <= 2 for q in sg)
    return ok
for nm, A in MIX.items():
    gl = all(abs(A[q]-FULL[q]) < 0.1*sg[q] for q in sg) and abs(A["dcp"]-FULL["dcp"]) < 1.0
    quad = (A["dcp"] > 90 and A["dcp"] < 180) == (FULL["dcp"] > 90 and FULL["dcp"] < 180)
    print(f"  {nm:42s}: 'gleichwertig' (< 0,1 sigma und < 1 Grad zum Register) {gl}; in 2-sigma-Fenster der Messung (s12,s13,s23) {window(A)}; selber Quadrant/gleiches Intervall wie Register {quad}")
print("  Abstand der Register-Werte zur Messung in sigma (zum Vergleich): " + ", ".join(f"{q}: {(FULL[q]-MEAS[q][0])/sg[q]:+.2f}" for q in sg))

# ================================================================== K4(b)
banner("K4(b)  Algebra-Seite: Sedenionen (wie k517/k728), ad(sigma Y_ab), L(sigma Y_ab) auf dem Spann der drei Richtungen")
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
def basis(i): v = np.zeros(16); v[i] = 1.0; return v
e = [basis(i) for i in range(16)]
TT = np.array([[mul_rek(e[i], e[j]) for j in range(16)] for i in range(16)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
def Lm(x): return np.tensordot(x, TT, 1).T
def Rm(x): return np.einsum('ijk,j->ki', TT, x)
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
def cross(a, b): return 0.5 * (mul(a, b) - mul(b, a))
def o8(a, b): return mul(np.concatenate([a, np.zeros(8)]), np.concatenate([b, np.zeros(8)]))[:8]
def unit(v): return v / np.linalg.norm(v)
def idx(v): k = int(np.argmax(np.abs(v))); return k, int(np.sign(v[k]))
k12, s12 = idx(mul(e[1], e[2]))
N3 = (e[1], e[2], e[4]); G3 = (e[1], e[2], s12 * e[k12])
SIGMA = {"(N)": 1, "(G)": -1}                                    # H293 T2 (bei delta = +pi/12)
EDGES = [(0, 1), (1, 2), (0, 2)]
def rot(d):
    M = np.eye(16)
    for i in range(1, 8):
        M[i, i] = np.cos(d); M[i + 8, i + 8] = np.cos(d); M[i + 8, i] = np.sin(d); M[i, i + 8] = -np.sin(d)
    return M
Imat = rot(np.pi / 2) - np.diag([1.0 if i in (0, 8) else 0.0 for i in range(16)])
Gm = -0.5 * Lm(e[8]) - Rm(e[8])
dirs = [i for i in range(16) if i not in (0, 8)]
print(f"  I = -2G auf den Richtungen: |I - 2G|_max = {np.abs((Imat-2*Gm)[np.ix_(dirs,dirs)]).max():.1e}; |I + 2G|_max = {np.abs((Imat+2*Gm)[np.ix_(dirs,dirs)]).max():.1e} (k517: I = -2G)")
def span6(trip): return np.array([x for n in trip for x in (n, np.concatenate([np.zeros(8), n[:8]]))]).T      # 16x6: (n_k,0), (0,n_k)
I6 = np.kron(np.eye(3), np.array([[0, -1], [1, 0]]))          # komplexe Struktur I (u(th,q) -> u(th+pi/2,q)) in den Koordinaten ((n_k,0),(0,n_k))
def split6(M6):
    """reelle 6x6 -> (C-linearer Anteil als komplexe 3x3 Mc, antilinearer Anteil als Ac mit z -> Ac conj(z), beide Normen)"""
    Lp = (M6 - I6 @ M6 @ I6) / 2; Ap = (M6 + I6 @ M6 @ I6) / 2
    Mc = np.zeros((3, 3), complex); Ac = np.zeros((3, 3), complex)
    for i in range(3):
        for j in range(3):
            Mc[i, j] = Lp[2*i, 2*j] + 1j * Lp[2*i+1, 2*j]; Ac[i, j] = Ap[2*i, 2*j] + 1j * Ap[2*i+1, 2*j]
    return Mc, Ac, np.linalg.norm(Lp), np.linalg.norm(Ap)
def to_complex(M6):
    Mc, Ac, nl, na = split6(M6); return Mc, na
Dsig = np.diag([1.0, -1.0, 1.0])
def make_Y(trip, delta, phasefree):
    U = [u(2 * np.pi * k / 3 - delta, trip[k]) for k in range(3)]
    if phasefree: return {ab: mul(trip[ab[0]], trip[ab[1]]) for ab in EDGES}      # theta_c := 0 (Wahl, wie k728 D3)
    return {ab: cross(U[ab[0]], U[ab[1]]) for ab in EDGES}
def run_alg(lage, trip, dname, delta, phasefree=False):
    sig = SIGMA[lage]; Bs = span6(trip)
    Y = make_Y(trip, delta, phasefree)
    print(f"\n  --- Lage {lage}, delta = {dname}, sigma = {sig:+d}, {'PHASENFREI (theta_c = 0, Wahl)' if phasefree else 'Y_ab = 1/2[U_a,U_b] (mit Phase theta_c = 2 pi c/3 + 2 delta)'};  |Y_ab| = {[round(float(np.linalg.norm(Y[ab])),6) for ab in EDGES]} ---")
    out = {}
    for opn, opf in (("ad", lambda y: Lm(y) - Rm(y)), ("L", Lm), ("R", Rm)):
        parts = []
        for ab, jab in zip(EDGES, Ja):
            Op = sig * opf(Y[ab]); M6 = Bs.T @ Op @ Bs
            leak = np.linalg.norm(Op @ Bs - Bs @ M6) / max(np.linalg.norm(Op @ Bs), 1e-300)
            Mc, Ac, nl, na = split6(M6)
            cl = HS(jab, Mc) / HS(jab, jab); ca = HS(jab, Ac) / HS(jab, jab)
            skew = np.linalg.norm(M6 + M6.T) / max(np.linalg.norm(M6), 1e-300)
            parts.append(f"{ab}: ||C-linear||={nl:.4f}, ||antilinear||={na:.4f}; Mc = c j_ab? c={cl:.4f} Rest {nrm(Mc-cl*jab):.1e}; Ac = c j_ab? |c|={abs(ca):.4f} arg {np.degrees(np.angle(ca)):+.1f}d Rest {nrm(Ac-ca*jab):.1e}; Leck rel. {leak:.3f}; Schiefheit der 6x6 {skew:.1e}")
        print(f"   {opn:3s}: " + "\n        ".join(parts))
        out[opn] = parts
    return out
print("  Lesehilfe: 'Rest' = ||i*Mc - c j_ab||_HS fuer den C-linearen Anteil Mc der Projektion; c = <j,iMc>/<j,j> (komplex, je Kante); Leck = Anteil von Op*B ausserhalb des Spanns; antilinear = Norm des nicht-C-linearen Anteils der reellen 6x6-Projektion, relativ.")
ALG = {}
for lage, trip in (("(N)", N3), ("(G)", G3)):
    for dname, delta in (("pi/12", math.pi / 12), ("pi/12 - phi", math.pi / 12 - PHI)):
        for pf in (False, True):
            ALG[(lage, dname, pf)] = run_alg(lage, trip, dname, delta, pf)

print("\n  K4(b), Teil 2: Konjugation des H300-Operators C_op = 1 + (A + A^-1)/sqrt2, A = e^{I d} g (d = delta* + 2pi/3 = delta0), g: n_k -> n_{k+1} (Lage (N), eindeutig; Lage (G) braucht eine Wahl von g und wird nicht gerechnet)")
def frame(n0, n1, m):
    q = o8(n0, n1); return np.array([e[0][:8], n0, n1, q, m, o8(n0, m), o8(n1, m), o8(q, m)])
def autom(src, dst): return frame(*dst).T @ frame(*src)
def both(P8): P = np.zeros((16, 16)); P[:8, :8] = P8; P[8:, 8:] = P8; return P
gN = both(autom((e[1][:8], e[2][:8], e[4][:8]), (e[2][:8], e[4][:8], e[1][:8])))
DE = (math.pi / 12 - PHI) + 2 * math.pi / 3
def Cop(g16, d): A = rot(d) @ g16; return np.eye(16) + (A + np.linalg.inv(A)) / math.sqrt(2)
BN = span6(N3); C16 = Cop(gN, DE); Mop6 = BN.T @ C16 @ BN
print(f"  Spann invariant unter C_op: Rest {np.abs(C16@BN - BN@Mop6).max():.1e}")
Cc, Cc_anti, nlC, naC = split6(Mop6)
CmatDE = km.Cmat(1.0, DE)
print(f"  C_c (komplexe 3x3 aus C_op, Basis n_k): antilinearer Anteil {naC:.1e}; hermitesch {np.abs(Cc-Cc.conj().T).max():.1e}")
print(f"  |C_c - Cmat(1,DE)|_max = {np.abs(Cc-CmatDE).max():.3e};  |D C_c D - Cmat(1,DE)|_max = {np.abs(Dsig@Cc@Dsig-CmatDE).max():.3e}  (D = diag(1,-1,1) = Vorzeichen von n_1; k517: T = D S D^-1)")
print(f"  C0 aus K1 = Cmat(1, DE): |Cmat(1,DE) - C0|_max = {np.abs(CmatDE-C0).max():.1e}")
Dr = np.kron(Dsig, np.eye(2))                                     # D auf den reellen 6x6-Koordinaten
def realify(Mc):
    M6 = np.zeros((6, 6))
    for i in range(3):
        for j in range(3):
            a, b = Mc[i, j].real, Mc[i, j].imag
            M6[2*i:2*i+2, 2*j:2*j+2] = np.array([[a, -b], [b, a]])
    return M6
MD6 = realify(MD)                                                  # M_D in der Basis D n_k, in der C_c = Cmat ist
C6_D = Dr @ Mop6 @ Dr
print(f"  Kontrolle: realify(C0) gegen D C_op D: {np.abs(realify(C0) - C6_D).max():.1e}")
B6D = BN @ Dr                                                      # Basis D n_k im 16-dim Raum
def conj_variants(opf, Y, sig, x):
    G16 = sum(xi * sig * opf(Y[ab]) for xi, ab in zip(x, EDGES))
    # (a) Erzeuger im Spann projiziert, 6x6-Konjugation
    Gp = B6D.T @ G16 @ B6D; Ua = expm(Gp); Ma = Ua @ C6_D @ Ua.T
    # (b) Erzeuger voll (16x16), danach auf den Spann eingeschraenkt
    Ub = expm(G16); Mb = B6D.T @ Ub @ C16 @ Ub.T @ B6D
    return Ma, Mb
res_ab = {}
for dname, delta, pf in (("pi/12", math.pi / 12, False), ("pi/12 - phi", math.pi / 12 - PHI, False), ("phasenfrei", 0.0, True)):
    Y = make_Y(N3, delta, pf)
    for opn, opf in (("ad", lambda y: Lm(y) - Rm(y)), ("L", Lm), ("R", Rm)):
        for vname, vidx in (("projiziert (6x6)", 0), ("voll 16x16, eingeschraenkt", 1)):
            f = lambda x: (conj_variants(opf, Y, 1, x)[vidx] - MD6).flatten()
            best = None
            for x0 in (np.zeros(3), np.array([0.05, -0.05, 0.0]), np.array([-0.05, 0.05, 0.0]), np.array([0.0, 0.02, -0.02]), np.array([0.0, -0.02, 0.02])):
                rr = least_squares(f, x0, xtol=1e-15, ftol=1e-15, gtol=1e-15)
                if best is None or rr.cost < best.cost: best = rr
            M0 = conj_variants(opf, Y, 1, np.zeros(3))[vidx]
            print(f"   Y: {dname:12s} op = {opn:2s}, Erzeuger {vname:28s}: x = 0 gibt ||C_c - M_D||_F = {np.linalg.norm(M0-MD6):.4e}; freie Anpassung x (3 reelle): min ||U C U^T - M_D||_F = {math.sqrt(2*best.cost):.4e} bei x = {best.x.round(5)}")
print(f"   (Referenz: ||C0 + P - M_D||_HS = {nrm(C0+P1-MD):.4e} (komplex 3x3); die 6x6-Frobenius-Norm ist sqrt(2) mal die HS-Norm der 3x3)")

print("\n  Diagnose zu Teil 2 (op = ad, Y phasenfrei und Y mit Phase pi/12; Erzeuger projiziert):")
rng = np.random.default_rng(729)
for dname, delta, pf in (("phasenfrei", 0.0, True), ("pi/12", math.pi / 12, False)):
    Y = make_Y(N3, delta, pf); opf = lambda y: Lm(y) - Rm(y)
    G1 = [B6D.T @ opf(Y[ab]) @ B6D for ab in EDGES]
    first = [G @ C6_D - C6_D @ G for G in G1]
    lin_part = lambda M6: np.linalg.norm((M6 - I6 @ M6 @ I6) / 2); anti_part = lambda M6: np.linalg.norm((M6 + I6 @ M6 @ I6) / 2)
    print(f"   [{dname}] erste Ordnung [G_ab, C_6]: C-linearer Anteil {[round(float(lin_part(f_)),3) for f_ in first]}, antilinearer Anteil {[round(float(anti_part(f_)),3) for f_ in first]}  (M_D - C_c ist C-linear: {lin_part(MD6-C6_D):.4f} gegen antilinear {anti_part(MD6-C6_D):.1e})")
    xs_try = [xab * sc for sc in (0.5, -0.5, 0.25, -0.25, 1.0, -1.0)]
    for xt in xs_try[:2]:
        G = sum(xi * g_ for xi, g_ in zip(xt, G1)); Uu = expm(G); Mx = Uu @ C6_D @ Uu.T
        print(f"   [{dname}] x = {np.round(xt,5)} (= +-x_ab(X_anti)/2): ||U C U^T - M_D|| = {np.linalg.norm(Mx-MD6):.4e}, antilinearer Anteil des Ergebnisses {anti_part(Mx):.4e}, Spektrum erhalten: {np.abs(np.sort(np.linalg.eigvalsh((Mx+Mx.T)/2)) - np.sort(np.linalg.eigvalsh(C6_D))).max():.1e}")
    bestd = min(np.linalg.norm(expm(sum(xi*g_ for xi, g_ in zip(xr, G1))) @ C6_D @ expm(sum(xi*g_ for xi, g_ in zip(xr, G1))).T - MD6) for xr in rng.uniform(-0.3, 0.3, size=(4000, 3)))
    print(f"   [{dname}] Zufallsscan 4000 x in [-0.3,0.3]^3: kleinster Abstand zu M_D = {bestd:.4e} (x = 0: {np.linalg.norm(C6_D-MD6):.4e})")
print("\nFertig.")
