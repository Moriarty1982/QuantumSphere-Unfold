"""k681 (Test H451): Folgt die Versatz-Lesart (Kopplung an Delta o) aus S3 und der Anteils-Lesart von Z4?
Vorab: Vorab_H451.md (Commit 92cae0c3). Maschinerie: k475 (12 Zuordnungen, ganzes Skript, Ausgabe unterdrueckt), k525 (mixing, Daten), k478 (dodd, force).
Aufruf aus diesem Ordner: python3 k681_versatz_kraft_h451.py > k681_out.txt
"""
import os, sys, io, contextlib
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
K475 = os.path.join(HERE, "..", "kopien_freiheitsgrad_h258", "k475_test_h258.py")
ns = {"__name__": "k475_import", "__file__": K475}
cwd = os.getcwd(); os.chdir(os.path.dirname(K475))
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(K475).read(), ns)
os.chdir(cwd)
sys.path.insert(0, os.path.join(HERE, "..", "..", "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as k5

rows, pairs, X, ganti, ip, JB, D, do_exact, ocopies, Sc, Rr, Sb = (ns[k] for k in ("rows", "pairs", "X", "ganti", "ip", "JB", "D", "do_exact", "ocopies", "Sc", "Rr", "Sb"))
angles, z, rep_e, T = (ns[k] for k in ("angles", "z", "rep_e", "T"))
ok_rows = [r for r in rows if r]
TOL = 1e-10
res = {}
o_B = ocopies(np.pi / 6)
def dodd(d): return np.array([-np.sin(d + 2 * np.pi * k / 3) for k in range(3)])      # d o / d delta (wie k478)
def force(d): return 6 * np.sin(6 * d) * dodd(d)                                        # F = -dV/dd * do/dd mit V = cos 6d (H261)
def knot(d): return (np.pi / 6 - d) * dodd(np.pi / 6)                                   # N = x * do/dd am Baum, x = pi/6 - d (H255/H258)

print("=" * 110)
print("H451 (k681)  Folgt die Versatz-Lesart (Kopplung an Delta o) aus S3 und der Anteils-Lesart von Z4?")
print("=" * 110)
print(f"x = phi (k525/k466) = {X!r};  o_Baum = o(pi/6) = {np.round(o_B, 6).tolist()}")

# ------------------------------------------------------------------ Teil A
print("\n" + "=" * 110); print("Teil A: Ist Kraft F bzw. Knotenkopie N als Funktion von delta affin in o(delta), also M o(delta) + b?"); print("=" * 110)
def OD(d): return np.array([ocopies(dd) for dd in np.atleast_1d(d)])                    # Zeilen: o(delta)
def affine_fit(dgrid, f):
    """kleinste Quadrate  f_i(d) ~ sum_j M_ij o_j(d) + b_i ; Rueckgabe max-Rest, RMS-Rest, RMS von f (nach Abzug des Mittels)"""
    O = OD(dgrid); Amat = np.hstack([O, np.ones((len(dgrid), 1))])
    F = np.array([f(d) for d in dgrid])
    sol = np.linalg.lstsq(Amat, F, rcond=None)[0]; R = F - Amat @ sol
    Fc = F - F.mean(axis=0)
    return np.abs(R).max(), np.sqrt((R ** 2).mean()), np.sqrt((Fc ** 2).mean())
targets = [("Delta o = o(d) - o_Baum (Kontrolle, affin)", lambda d: ocopies(d) - o_B),
           ("F = 6 sin(6d) do/dd (Kraft, V = cos 6d)", force),
           ("N = (pi/6 - d) do/dd|_Baum (Knotenkopie)", knot)]
Ng = 1440
grid = 2 * np.pi * np.arange(Ng) / Ng
print(f"\nA1: Fourier ueber delta in [0, 2pi), {Ng} Gitterpunkte (FFT); Harmonische n mit Betrag > 1e-10 (max ueber die 3 Komponenten), Energieanteil der ersten Harmonischen")
fouriers = {}
for nm, f in targets:
    Fv = np.array([f(d) for d in grid])                                               # (Ng, 3)
    C = np.fft.rfft(Fv, axis=0) / Ng; amp = np.abs(C); amp[1:] *= 2                   # Amplituden der Harmonischen n = 0,1,2,...
    mx = amp.max(axis=1); harm = [n for n in range(len(mx)) if mx[n] > 1e-10]
    e1h = (amp[1] ** 2).sum(); e0 = (amp[0] ** 2).sum(); e_all = (amp[1:] ** 2).sum() + e0
    frac = (e1h + e0) / e_all
    fouriers[nm] = (harm, frac)
    shown = harm if len(harm) <= 10 else harm[:10] + ["..."]
    print(f"  {nm}: Harmonische {shown}; Beitrag n = 0 und 1: {frac:.6f} der Energie; Amplituden n=1: {mx[1]:.3e}, n=5: {mx[5]:.3e}, n=7: {mx[7]:.3e}")
print("  Analytisch (siehe k681b): F_k = -3 [cos(5d - 2 pi k/3) - cos(7d + 2 pi k/3)] (nur 5. und 7. Harmonische), N linear in d (Saegezahn auf [0, 2pi): alle Harmonischen).")

print(f"\nA2: Affiner Ansatz M o(d) + b (M 3x3, b 3-Vektor), kleinste Quadrate")
print("  (a) Gitter ueber [0, 2pi) (1440 Punkte):")
resA = {}
for nm, f in targets:
    mxr, rms, scale = affine_fit(grid, f)
    resA[nm] = ("voll", mxr, rms, scale)
    print(f"    {nm}: max |Rest| = {mxr:.3e}, RMS-Rest = {rms:.3e}, RMS(f - Mittel) = {scale:.3e}, relativ {rms/scale if scale > 1e-14 else float('nan'):.3e}")
for w in (0.2, 0.1, 0.05, X):
    loc = np.pi / 6 + np.linspace(-w, w, 401)
    print(f"  (b) Intervall pi/6 +- {w} (401 Punkte):")
    for nm, f in targets:
        mxr, rms, scale = affine_fit(loc, f)
        if w == 0.2: resA[nm + " lokal"] = ("lokal", mxr, rms, scale)
        print(f"    {nm}: max |Rest| = {mxr:.3e}, RMS-Rest = {rms:.3e}, relativ zu RMS(f - Mittel) {rms/scale if scale > 1e-14 else float('nan'):.3e}")
print("  Skalierung des lokalen Rests von F und N mit der Intervallbreite w (max|Rest| / w^k):")
for nm, f in targets[1:]:
    rr = []
    for w in (0.2, 0.1, 0.05, 0.025):
        loc = np.pi / 6 + np.linspace(-w, w, 401); rr.append((w, affine_fit(loc, f)[0]))
    ex = [np.log(rr[i][1] / rr[i + 1][1]) / np.log(2) for i in range(len(rr) - 1)]
    print(f"    {nm}: max|Rest| bei w = {[w for w, _ in rr]}: {[f'{v:.2e}' for _, v in rr]}; Exponent k (Rest ~ w^k): {np.round(ex, 3).tolist()}")
print("  Erste Ordnung am Baum: F = 36 N + O(x^2) (sin 6d = -6 x ... mit x = pi/6 - d), N = -(o - o_Baum) + O(x^2): beide lokal bis auf Terme zweiter Ordnung affin in o.")
K1_full = resA[targets[1][0]][1] > 1e-6 and resA[targets[2][0]][1] > 1e-6
K1_loc = resA[targets[1][0] + " lokal"][1] > 1e-6 and resA[targets[2][0] + " lokal"][1] > 1e-6
K1_ctrl = resA[targets[0][0]][1] < 1e-12
res["K1"] = K1_full and K1_loc and K1_ctrl
print(f"  A: Kontrolle Delta o affin (Rest < 1e-12): {K1_ctrl};  F, N nicht affin (Rest > 1e-6): Gitter ganz {K1_full}, lokal +-0,2 {K1_loc}")

# ------------------------------------------------------------------ Teil B
print("\n" + "=" * 110); print("Teil B: affine, S3-aequivariante Kopplungen P(o) = A o + b mit P(o_Baum) = 0, je Zuordnung (12 aus k475)"); print("=" * 110)
I3 = np.eye(3)
def nullspace(A, tol=1e-10):
    u, s, vt = np.linalg.svd(A); s = np.r_[s, np.zeros(A.shape[1] - len(s))]
    return vt[s < tol].T
def eqA(Mt, Ms):                                    # A Sc = Mt A,  A Rr = Ms A  (vec spaltenweise: vec(AB) = (B^T kron I) vec A)
    return np.vstack([np.kron(Sc.T, I3) - np.kron(I3, Mt), np.kron(Rr.T, I3) - np.kron(I3, Ms)])
def eq_unknown(Mt, Ms, b_inv):
    """Unbekannte u = (vec A [9], b [3]); Aequivarianz von A; b invariant (b_inv) oder frei; P(o_B) = A o_B + b = 0"""
    n = 12; blocks = []
    EA = eqA(Mt, Ms); blocks.append(np.hstack([EA, np.zeros((EA.shape[0], 3))]))
    if b_inv: blocks.append(np.hstack([np.zeros((6, 9)), np.vstack([Mt - I3, Ms - I3])]))
    blocks.append(np.hstack([np.kron(o_B[None, :], I3), I3]))
    return np.vstack(blocks)
def eff_dim(Nb):
    """Dimension der von den Loesungen erzeugten FUNKTIONEN auf dem Datenraum (Summe der Kopien 0): (A D, b)"""
    if Nb.shape[1] == 0: return 0
    imgs = []
    for col in Nb.T:
        A = col[:9].reshape(3, 3, order="F"); b = col[9:]
        imgs.append(np.r_[(A @ D).ravel(), b])
    return int(np.linalg.matrix_rank(np.array(imgs), tol=1e-9))
print("  Unbekannte: A (3x3: Kopien -> Kantenstroeme (j01, j12, j02)) und b (3); raw = Dimension des Loesungsraums in (A, b); eff = Dimension der Funktionen auf dem Datenraum sum o = 0")
tabB = []
for n, ((gt, Kt, Mt), (gs, Ks, Ms)) in enumerate(pairs):
    N_strict = nullspace(eq_unknown(Mt, Ms, True)); N_lin = nullspace(eq_unknown(Mt, Ms, False))
    # nur A (ohne b, ohne Baum-Bedingung): Hom_S3
    N_hom = nullspace(np.vstack([np.hstack([eqA(Mt, Ms), np.zeros((18, 3))]), np.hstack([np.zeros((3, 9)), I3])]))   # b = 0
    tabB.append((n, N_strict.shape[1], eff_dim(N_strict), N_lin.shape[1], eff_dim(N_lin), N_hom.shape[1], eff_dim(N_hom)))
    print(f"  Z{n:02d}: (a) A aequivariant, b invariant, P(o_B) = 0: raw {N_strict.shape[1]}, eff {eff_dim(N_strict)}   "
          f"(b) A aequivariant, b frei, P(o_B) = 0: raw {N_lin.shape[1]}, eff {eff_dim(N_lin)}   "
          f"(c) nur A aequivariant (Hom_S3), b = 0, ohne Baum-Bedingung: raw {N_hom.shape[1]}, eff {eff_dim(N_hom)}")
print("  (a) streng: der Baum o_B ist unter der Kopien-S3 nicht fest; b muss invariant sein, A o_B ist Dublett: beide muessen einzeln verschwinden -> nur A_Singulett (wirkt auf Summe der Kopien = 0).")
print("  (b) A aequivariant, Baum-Abzug b = -A o_B frei gewaehlt (Kopplung 'Strom plus fester Bezug'): ")
# Vergleich (b) mit L(Delta o)
print("\n  Vergleich der Loesung (b) mit L(Delta o) (k475, Normierung ||L u|| = 2): Funktion P(o_vac(x)) gegen toP(Delta o(x))")
B_ok = True; maxang = 0
for r in ok_rows:
    n = r["n"]; Mt, Ms = pairs[n][0][2], pairs[n][1][2]
    Nb = nullspace(eq_unknown(Mt, Ms, False))
    # Loesungsvektoren mit nichttrivialer Wirkung auf dem Datenraum
    cand = []
    for col in Nb.T:
        A = col[:9].reshape(3, 3, order="F"); b = col[9:]
        if np.abs(A @ D).max() > 1e-9 or np.abs(b).max() > 1e-9: cand.append((A, b))
    ok_n = (len(cand) >= 1)
    # Projektion der Funktionsklasse (A D, b) auf eine Basis: Rang
    if len(cand) > 0:
        A, b = cand[0] if len(cand) == 1 else cand[int(np.argmax([np.abs(a @ D).max() for a, _ in cand]))]
    ang = 0
    for xx in [X, 0.3, -0.5, 1.0, 2.0]:
        ov = ocopies(np.pi / 6 - xx)
        Pv = A @ ov + b                                   # Koeffizienten (j01, j12, j02)
        Pv = sum(c * Jb for c, Jb in zip(Pv, JB)); Pr = r["toP"](ocopies(np.pi / 6 - xx) - o_B)
        denom = np.linalg.norm(Pv) * np.linalg.norm(Pr)
        cs = ip(Pv, Pr) / denom if denom > 1e-14 else np.nan
        ang = max(ang, abs(abs(cs) - 1) if not np.isnan(cs) else 1)
    maxang = max(maxang, ang)
    B_ok &= (ang < 1e-9)
    print(f"    Z{n:02d}: nichttriviale Loesungen: {len(cand)}, max |1 - |cos| zu L(Delta o(x))| ueber 5 Werte von x = {ang:.1e}")
B_dim1 = all(t[4] == 1 for t in tabB if t[0] in [r['n'] for r in ok_rows])
res["K2"] = B_dim1 and B_ok
print(f"  B: Variante (b) je Zuordnung eff. Dimension 1: {B_dim1}; P parallel zu L(Delta o): {B_ok}")
print(f"  Variante (a) streng: effektive Dimension je Zuordnung: {sorted(set(t[2] for t in tabB))} (Rohdimension {sorted(set(t[1] for t in tabB))})")
print(f"  Variante (c) Hom_S3 (nur A): effektive Dimension je Zuordnung: {sorted(set(t[6] for t in tabB))} (Rohdimension {sorted(set(t[5] for t in tabB))}; Rest = Singulett -> trivialer Anteil, wirkt nicht auf sum o = 0)")

# Zusatz: nur Baum-Stabilisator Sb (o_k -> -o_{1-k}) als Symmetrie; sigma = (0<->2) o K
gsig = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]], float); Msig = rep_e(gsig, True)
print("\n  Zusatz B3: nur der Baum-Stabilisator Sb (o_k -> -o_{1-k}) als Symmetrie, Bild +-sigma; P(o_B) = 0, b frei bzw. b symmetrisch")
for sgn in (+1, -1):
    Ms_ = sgn * Msig
    E1_ = np.hstack([np.kron(Sb.T, I3) - np.kron(I3, Ms_), np.zeros((9, 3))])
    Eb = np.hstack([np.zeros((3, 9)), Ms_ - I3])
    Eo = np.hstack([np.kron(o_B[None, :], I3), I3])
    for lab, EE in (("b frei", np.vstack([E1_, Eo])), ("b symmetrisch", np.vstack([E1_, Eb, Eo]))):
        Nb = nullspace(EE); print(f"    Bild {sgn:+d}*sigma, {lab}: raw {Nb.shape[1]}, eff {eff_dim(Nb)}")

# ------------------------------------------------------------------ Teil C
print("\n" + "=" * 110); print("Teil C: Kopplung ans ganze o (keine Subtraktion), P = lam (2/3) L(o), Baum bei x = 0 gegen TM1"); print("=" * 110)
pr = k5.P0; masses = (pr["me"], pr["mmu"], pr["mtau"]); Kk = pr["K"]
from scipy.optimize import least_squares
def solve_multi(P, masses, nstart=(6, 24)):
    """Massenfit der geladenen Leptonen wie k525.solve_charged, aber mit Mehrfachstart (rho0 in {0.5, 1, 2}, delta0 auf 24 Werten): erste/alle Loesungen"""
    sq = np.sqrt(np.array(masses)); tgt = sq / sq[2]
    f = lambda q: np.sort(abs(np.linalg.eigvalsh(k5.Cmat(q[0], q[1]) + P)))
    resf = lambda q: (f(q)[:2] / f(q)[2] - tgt[:2]) / tgt[:2]
    sols = []
    for r0 in (0.5, 1.0, 2.0):
        for d0 in np.linspace(0, 2 * np.pi, 24, endpoint=False):
            r = least_squares(resf, [r0, d0], xtol=1e-15, ftol=1e-15, gtol=1e-15)
            if np.max(abs(r.fun)) < 1e-9: sols.append(r.x)
    return sols
SINGLE_FAIL = []
def mixrow(lab, P, xnu, multi=True):
    """Mischung; zuerst k525 (Einzelstart wie H258/H261), bei Misserfolg Mehrfachstart"""
    try:
        out = k5.mixing(P, xnu, masses, Kk, 1); tag = ""
    except Exception as e:
        out = None; SINGLE_FAIL.append(lab)
        if multi:
            sols = solve_multi(P, masses)
            if sols:
                q = sols[0]; Un = k5.eig_sorted(k5.Nhat(np.pi / 6 - xnu, 1, Kk))[1]
                out = k5.angles(k5.eig_sorted(k5.Cmat(q[0], q[1]) + P)[1].conj().T @ Un)
                tag = f" [Mehrfachstart: {len(sols)} Loesungen, erste (rho, delta) = ({q[0]:.4f}, {q[1] % (2*np.pi):.4f})]"
        if out is None:
            print(f"    {lab}: kein Massenfit (Einzelstart wie k525 und {'Mehrfachstart 72 Starts' if multi else 'kein Mehrfachstart'})"); return None
    S12, S23, S13, dcp = out["s12"], out["s23"], out["s13"], out["dcp"]; zz = z(S12, S23, S13)
    print(f"    {lab}: th13 {S13:.5f} ({zz[0]:+.2f}s), th12 {S12:.5f} ({zz[1]:+.2f}s), th23 {S23:.5f} ({zz[2]:+.2f}s), dCP {dcp:.2f}{tag}")
    return dict(S12=S12, S23=S23, S13=S13, dl=dcp, z=np.array(zz))
print("  Baum ohne Stoerung (TM1): P = 0, neutrinoseitig x = 0")
tm1 = mixrow("TM1 (P = 0, x = 0)", np.zeros((3, 3), complex), 0.0)
vac0 = mixrow("zum Vergleich: P = 0, x = phi (nur Neutrino-Seite verschoben)", np.zeros((3, 3), complex), X)
print("  Kopplung ans ganze o bei x = 0: P = lam (2/3) toP(o_Baum), alle 12 Zuordnungen, beide Vorzeichen")
Cout = []
for r in ok_rows:
    n = r["n"]
    for lam in (+1, -1):
        P = lam * (2 / 3) * r["toP"](o_B); a, kap = ganti(P)[:2]
        lab = f"Z{n:02d} lam {lam:+d} (kappa {kap:.4f}, Lage {np.degrees(a):+8.2f})"
        mm = mixrow(lab, P, 0.0)
        dev = None if (mm is None or tm1 is None) else np.abs(mm["z"] - tm1["z"]).max()
        Cout.append((n, lam, kap, mm, dev))
print(f"  Zuordnungen/Vorzeichen: {len(Cout)}; Einzelstart-Massenfit (k525-Weg) scheitert: {sum(1 for l in SINGLE_FAIL if l.startswith('Z') and 'ganzes' not in l)}; Mehrfachstart ohne Loesung: {sum(1 for c in Cout if c[3] is None)}; max Abweichung von TM1 in sigma (nur gelungene Fits): "
      f"{max([c[4] for c in Cout if c[4] is not None], default=float('nan')):.2f}")
z01 = [c for c in Cout if c[0] == 1]
print("  Z01 (H258-Normierung, Faktor 2/3), Winkel gegen TM1 in sigma:")
for c in z01:
    if c[3] is None: print(f"    lam {c[1]:+d}: kein Massenfit")
    else: print(f"    lam {c[1]:+d}: Abweichung von TM1 (th13, th12, th23) in sigma = {np.round(c[3]['z'] - tm1['z'], 3).tolist()}; Differenz dCP = {c[3]['dl'] - tm1['dl']:+.2f} Grad")
print(f"  Zusatz: Stoerungs-Betrag |L(o_Baum)| = {np.linalg.norm((2/3)*ok_rows[1]['toP'](o_B)):.4f} gegen kappa(Delta o) = {4*np.sqrt(2/3)*np.sin(X/2):.6f} (Faktor {np.linalg.norm((2/3)*ok_rows[1]['toP'](o_B))/(4*np.sqrt(2/3)*np.sin(X/2)):.1f})")
fails = sum(1 for c in Cout if c[3] is None)
anyone_ok = [c for c in Cout if c[3] is not None and c[4] is not None and c[4] <= 1.0]
res["K4"] = (len(anyone_ok) == 0)
print(f"  C: Zuordnungen/Vorzeichen, die S3 (TM1 innerhalb 1 sigma in jedem Winkel) bei x = 0 erhalten: {len(anyone_ok)} von {len(Cout)}; K4-Bedingung (keine): {res['K4']}")
print("  Zusatz (Vergleich H258 C5): ganzes o am Vakuum x = phi, Z01 (lam +-1, Faktor 2/3), neutrinoseitig x = phi:")
for lam in (+1, -1):
    P = lam * (2 / 3) * rows[1]["toP"](ocopies(np.pi / 6 - X)); mixrow(f"Z01 lam {lam:+d}, ganzes o_vac", P, X)

# ------------------------------------------------------------------ Teil D
print("\n" + "=" * 110); print("Teil D: Kontrolle gegen H261 V1 (Versatz Z01, Faktor 2/3)"); print("=" * 110)
P1 = (2 / 3) * rows[1]["toP"](do_exact); a1, k1 = ganti(P1)[:2]
print(f"  Z01 Versatz: Lage {np.degrees(a1):+.6f} Grad (H261: -31,1338), kappa {k1:.8f} (H261: 0,064625)")
Dk = abs(np.degrees(a1) + 31.1338) < 5e-5 and abs(k1 - 0.064625) < 5e-7
mm = mixrow("Z01 Versatz (k525.mixing, x = phi)", P1, X)
print(f"  (k478: th13 0.02180 (-1.22s), th12 0.30405 (+0.07s), th23 0.49449 (+1.44s), dCP +101.51)")
ok_m = mm is not None and abs(mm["S13"] - 0.02180) < 6e-5 and abs(mm["S12"] - 0.30405) < 6e-5 and abs(mm["S23"] - 0.49449) < 6e-5
print(f"  D: Lage und kappa wie H261 V1: {Dk}; Mischung wie k478 V1 (5e-5): {ok_m}")
res["D"] = Dk and ok_m

# ------------------------------------------------------------------ Kriterien
print("\n" + "=" * 110); print("Kriterien (Vorab_H451)"); print("=" * 110)
print(f"  K1 Kraft und Knotenkopie nicht affin in o(delta_Vak): {res['K1']}   (Fourier: F nur n = 5, 7; N Saegezahn; Rest siehe A2)")
print(f"  K2 affine aequivariante P mit P(o_Baum) = 0: je Zuordnung eindimensional, gleich L(Delta o): {res['K2']}   [nur in Lesart (b); streng (a): Raum null-wirksam]")
print("  K3 Textpruefung (Anteils-Lesart linear in o; V = cos 6d und Knotenkopie-Regel in keiner Seed-Zeile): siehe Ergebnis_H451.md")
print(f"  K4 Kopplung ans ganze o verletzt S3 bei x = 0: {res['K4']}")
print(f"  D  Kontrolle H261 V1: {res['D']}")
print("Ende k681.")
