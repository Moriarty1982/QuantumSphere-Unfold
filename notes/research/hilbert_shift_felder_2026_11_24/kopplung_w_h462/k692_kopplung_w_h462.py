"""k692 (H462): Folgt "Kopplung W != 0" zwischen Re- und Im-Sektor aus dem Bestand?  Teile A-D gemaess Vorab_H462.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k692_kopplung_w_h462.py > k692_out.txt
Importe (nichts kopiert, exec der Definitionen ohne deren Ausgaben): k691 (../hand_g_orientierung_h461/) bis vor dem Hauptteil (Re_f, Im_f, Wsum, herm, COMB, kern_dir, TRIPS, tN, gN, autom, both, G16, L8, R8,
  und darin k690/k664/k517: rows, lage_of, fields_dc, X, Cop, ...).  Qiskit nur fuer die H440-Kontrolle (SparsePauliOp).
Kandidaten: C1 Energie (H440-Form), C2 Mischung (k664/k661: rows), C3 Massenoperator (k517 Cop), C4 geladener Strom (Lesart), C5 Kernanteil (H290).
Bezeichnung wie H461: eps = Drehsinn, sigma_rel = eps_R*eps_I; Bezug eps_I = +1 (H293), also sigma_rel = eps_R.
"""
import contextlib, io, itertools, math, os, time
from collections import Counter
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
t_start = time.time()
p91 = os.path.join(base, "hand_g_orientierung_h461", "k691_hand_g_orientierung_h461.py")
s91 = open(p91).read(); s91 = s91[:s91.index('print(HDR); print("H461 (k691)')]
ns = {"__name__": "k691pre", "__file__": p91}
cwd = os.getcwd(); os.chdir(os.path.dirname(p91))
with contextlib.redirect_stdout(io.StringIO()): exec(compile(s91, "k691pre", "exec"), ns)
os.chdir(cwd)
globals().update({k: ns[k] for k in ("Re_f", "Im_f", "Wsum", "herm", "COMB", "srel", "pm", "kern_dir", "TRIPS", "tN", "gN", "autom", "both", "G16", "L8", "R8", "Imx", "DI", "PI", "deg", "sedmul", "rot", "n664", "n17")})
n61 = n664["n61"]; rows = n664["rows"]; fmt = n664["fmt"]; XPHI = n664["X"]; fam = n664["fam"]; cv_of = n664["cv_of"]; Ure = n664["Ure"]; lage_of = n664["lage_of"]
Cop = n17["Cop"]
np.set_printoptions(linewidth=200, suppress=True, precision=6, legacy="1.25")
HDR = "=" * 150
D0Z = (PI / 6 - XPHI) / 2          # Re-Phase der Z01-Lesart (kappa = 1): dc = (pi/6 - x)/2
PAIRS = [(DI, DI), (DI, D0Z)]      # (delta_Im, delta_Re): Baum-gleich und Z01-Lesart
def nm(p): return f"(dI={p[0]:.4f}, dR={p[1]:.4f})"
def ordname(e): return "g" if e > 0 else "g^-1"

print(HDR); print("H462 (k692)  Folgt Kopplung W != 0 zwischen Re- und Im-Sektor aus dem Bestand?  Teile A-D gemaess Vorab_H462.md (ohne Urteil)"); print(HDR)
print(f"Importzeit {time.time() - t_start:.0f} s; (N)-Tripel {len(TRIPS)}; kanonisch (e1,e2,e4); delta_I = pi/12 = {DI:.6f}; Z01-Lesart delta_Re = (pi/6 - x)/2 = {D0Z:.6f} (x = phi = {XPHI:.10f}).")
print("Bezeichnung wie H461: eps = Drehsinn der Phase an den Richtungen; sigma_rel = eps_R*eps_I; Bezug eps_I = +1 (H293), also sigma_rel = eps_R (Re: Reihenfolge g = +1, g^-1 = -1).")

# ====================================================================================================================== Z
print("\n" + HDR + "\nZ  Aufbau-Kontrollen (H461): |W[G]| = 3/2 gegen 0, W = -(i/2) sum <R_m, I_m> (G wirkt auf den Richtungen als Phase -i/2), S_K\n" + HDR)
for c in COMB:
    R = Re_f(c[0], 0, +1, DI, tN); I = Im_f(c[1], DI, tN); W = Wsum(R, I, G16)
    ov = sum(herm(a, b) for a, b in zip(R, I))
    print(f"  (eps_R,eps_I)=({pm(c[0])},{pm(c[1])}) sigma_rel {pm(srel(c))}: W[G] = {W:+.6f} (|W| {abs(W):.6f}); -(i/2) sum <R_m,I_m> = {(-0.5j) * ov:+.6f}; Differenz {abs(W - (-0.5j) * ov):.1e}")
dmax = 0.0; ntot = 0
for t in TRIPS:
    for (dI, dR) in PAIRS:
        for s in (1, -1):
            for j in range(3):
                for c in COMB:
                    R = Re_f(c[0], j, s, dR, t); I = Im_f(c[1], dI, t)
                    W = Wsum(R, I, G16); ov = sum(herm(a, b) for a, b in zip(R, I)); dmax = max(dmax, abs(W - (-0.5j) * ov)); ntot += 1
print(f"  Z2  W[G] = -(i/2) sum_m <R_m, I_m> (hermitesches Skalarprodukt der Feld-Dreiergruppen): max Abweichung {dmax:.1e} ueber {ntot} Zeilen (1344 Tripel x 2 (dI,dR) x s_Re x j x 4 Kombinationen).")
print("  Folge: |W| = (1/2)|sum_m <R_m, I_m>|; die Hand G geht nur als feste Phase -i/2 ein; die Kopplung ist das Skalarprodukt zweier Z3-Phasentripel (Orthogonalitaet der Z3-Charaktere): 3 bei gleichem, 0 bei verschiedenem Drehsinn.")

# ====================================================================================================================== A
print("\n" + HDR + "\nA  Wert je Kandidat bei sigma_rel = +1 / -1\n" + HDR)
# ---------------------------------------------------------------- C1
print("C1  Energie, Form wie H440: H = -Gamma (X1 + X2) + J Z1 Z2, E0 = -sqrt(J^2 + 4 Gamma^2) (Gamma = 1 gesetzt, nur Ordnung zaehlt); J aus W: Formen F1 |W[G]|, F2 Re W[G], F3 Im W[G], F4 ov = sum_m R_m . I_m (reelles Skalarprodukt, H440 W = 4 p1.p2 + ...)")
def jforms(R, I):
    W = Wsum(R, I, G16); ov = sum(float(a @ b) for a, b in zip(R, I))
    return {"F1 |W|": abs(W), "F2 ReW": W.real, "F3 ImW": W.imag, "F4 ov": ov}
def E0(J, Gam=1.0): return -math.sqrt(J * J + 4 * Gam * Gam)
print("    kanonisch, physikalische Z01-Zeile (eps_I = +1, s_Re = +1, delta_I = pi/12, delta_Re = (pi/6-x)/2), alle j:")
print("      eps_R | sigma_rel | j | W[G]                     | |W|      | Re W      | Im W      | ov        | E0(F1) = -sqrt(|W|^2+4) | Mischung (k664 rows: s_b, Rolle)")
for eR in (+1, -1):
    for j in range(3):
        R = Re_f(eR, j, +1, D0Z, tN); I = Im_f(+1, DI, tN); W = Wsum(R, I, G16); f = jforms(R, I)
        a, rs = rows(1, +1, +1, ordname(eR), j)
        print(f"      {pm(eR)}    | {pm(eR):9s} | {j} | {W:+.5f}{'':8s} | {abs(W):.5f} | {W.real:+.5f} | {W.imag:+.5f} | {f['F4 ov']:+.5f} | {E0(abs(W)):+.6f}              | {fmt(a, rs)}")
agg = {sg: {k: [] for k in ("F1 |W|", "F2 ReW", "F3 ImW", "F4 ov")} for sg in (+1, -1)}
for t in TRIPS:
    for (dI, dR) in PAIRS:
        for s in (1, -1):
            for j in range(3):
                for c in COMB:
                    R = Re_f(c[0], j, s, dR, t); I = Im_f(c[1], dI, t); f = jforms(R, I)
                    for k, v in f.items(): agg[srel(c)][k].append(v)
for sg in (+1, -1):
    print(f"    alle Zeilen sigma_rel = {pm(sg)} ({len(agg[sg]['F1 |W|'])}): " + "; ".join(f"{k}: |J| min {min(abs(x) for x in v):.6f}, max {max(abs(x) for x in v):.6f}, Anteil J = 0 {sum(1 for x in v if abs(x) < 1e-9) / len(v):.3f}" for k, v in agg[sg].items()))
for k in ("F1 |W|", "F2 ReW", "F3 ImW", "F4 ov"):
    vp = np.array(agg[+1][k]); vm = np.array(agg[-1][k])
    e_p = np.array([E0(x) for x in vp]); e_m = np.array([E0(x) for x in vm])
    print(f"    {k}: E0(sigma_rel=+1) - E0(sigma_rel=-1 = -2): min {np.min(e_p + 2):+.6f}, max {np.max(e_p + 2):+.6f} (alle <= 0: {bool(np.all(e_p + 2 <= 1e-12))}); E0(-1) = {e_m.min():+.6f}..{e_m.max():+.6f}; Anteil der +1-Zeilen mit E0 strikt tiefer {np.mean(e_p + 2 < -1e-9):.3f}")
print("    Aussage C1(Ground): fuer jede Form ist E0(sigma_rel=-1) = -2 Gamma (J = 0 exakt), E0(+1) <= -2 Gamma: das Energieminimum waehlt nie sigma_rel = -1; strikt tiefer ist +1 nur dort, wo J != 0 (Form F1: immer, F2/F3/F4: nicht fuer jede Phase).")
# positiver Zweig (H443): E++ = sqrt(M^2 + J^2) (spingemittelt), Verschiebung +J^2/(2M)
print("    Gegenstueck H443 (Zweig positiver Energie): Block [[M + sx, -sx], [-sx, -M + sx]], E_pm = sx +- sqrt(M^2 + s^2 x^2); spingemittelt (s = sigma1.sigma2, Mittel 0) Verschiebung des positiven Zweigs +s^2x^2/(2M) > 0 (abstossend).")
for M in (1.0,):
    for J in (0.0, 1.5, 3.0):
        print(f"      M = {M}, x = J = {J}: E_+(sx=0-Anteil) = sqrt(M^2+J^2) = {math.sqrt(M * M + J * J):.6f} (Verschiebung {math.sqrt(M * M + J * J) - M:+.6f}); E_- = -sqrt(M^2+J^2) = {-math.sqrt(M * M + J * J):.6f}; H440-Grundenergie -sqrt(J^2+4) = {E0(J):.6f}")
print("    => Die Richtung der Energie haengt vom Zweig ab: Grundzustand des ganzen Spektrums (negativer Zweig/Sprungform H440) senkt sich mit |J|; der Zweig positiver Energie (H443) hebt sich mit |J|, J = 0 ist dort das Minimum.")
# H440 Kontrolle mit Qiskit
try:
    from qiskit.quantum_info import SparsePauliOp
    ok = True
    for J in (0.0, 0.5, 1.5, 2.0, 3.0):
        Hq = SparsePauliOp.from_list([("IX", -1.0), ("XI", -1.0), ("ZZ", J)]).to_matrix()
        ev = np.sort(np.linalg.eigvalsh(Hq)); ex = np.sort([-J, J, -math.sqrt(J * J + 4), math.sqrt(J * J + 4)])
        print(f"    Kontrolle H440 (Qiskit SparsePauliOp, Gamma = 1) J = {J}: E0 = {ev[0]:.10f} gegen -sqrt(J^2+4) = {E0(J):.10f}; Spektrum {np.round(ev, 6).tolist()}; max Abw. gegen {{+-J, +-sqrt(J^2+4)}} {np.max(np.abs(ev - ex)):.1e}")
except Exception as ex_:
    print("    Qiskit nicht verfuegbar:", ex_)

# ---------------------------------------------------------------- C2
print("\nC2  Mischung (TM1-Baum H173, Richtung K2 H206, Staerke phi H207, U_e^dagger U_nu): was geht von Re/Im in die Mischungsgroessen ein?")
import inspect
print(f"    Signatur der Mischungs-Funktion rows{inspect.signature(rows)}: Argumente (kappa, s_Re, s_Im, Reihenfolge, j); kein eps_I und kein Im-Feld. Re-Sektor geht ueber Ure(x,kappa,s_Re,Reihenfolge,j) (nur Re-Felder) und die Lage a = lage_of(Kantenstrom(x) - Kantenstrom(0)) ein; der Im-Sektor nur ueber s_Im (S8-Paarung c > 0 / c < 0) und delta_I = pi/12 im Massenmodell.")
print("    Re-Sektor-Kantenstroeme (c01, c12, c02) und Lage a, |P| je Reihenfolge und Klasse j (s_Re = +1, kappa = 1):")
for order in ("g", "g^-1"):
    for j in range(3):
        U = Ure(XPHI, 1, +1, order, j); U0 = Ure(0.0, 1, +1, order, j)
        dc = cv_of(U) - cv_of(U0); a_, mag = lage_of(dc)
        print(f"      {order:5s} j={j}: Delta c = {np.round(dc, 6).tolist()}, Lage a = {a_:+.5f} Grad {fam(a_)}, |P|-Betrag (alpha,beta) = {mag:.6f}")
print("    Mischungsergebnis (s_Re = s_Im = +1, +G beider Sektoren), nach sigma_rel (= eps_R bei eps_I = +1):")
cnt = {}
for eR in (+1, -1):
    for j in range(3):
        a, rs = rows(1, +1, +1, ordname(eR), j)
        print(f"      sigma_rel {pm(eR)} ({ordname(eR)}, j = {j}): a = {a:+.5f} {fam(a)}: {fmt(a, rs)}")
# Baum: P = 0
try:
    model = n61["model"]; E1 = n61["E1"]; SGv, SDv = n61["SG"], n61["SD"]
    F0 = model(SDv, +1, +1, "base", False, Pover=0.0 * E1); F1_ = model(SDv, +1, -1, "base", False, Pover=0.0 * E1)
    print(f"    Baum (P = 0, keine Re-Stroeme): s_b = +1: s12 {F0['ang']['s12']:.5f}, s13 {F0['ang']['s13']:.5f}, s23 {F0['ang']['s23']:.5f}; s_b = -1: s12 {F1_['ang']['s12']:.5f}, s13 {F1_['ang']['s13']:.5f}, s23 {F1_['ang']['s23']:.5f}: unabhaengig von sigma_rel (P = 0, kein Feld eingeht).")
except Exception as ex_:
    print("    Baum-Auswertung nicht moeglich:", repr(ex_)[:200])
print("    Querbezug: eine Re-Im-Kopplung W oder ein Skalarprodukt <R_m, I_m> kommt in rows/ev/model nicht vor (Python-Quelltext k664 Zeilen 'Ure', 'lage', 'rows', k661 'ev', 'model').")

# ---------------------------------------------------------------- C3
print("\nC3  Massenoperator aus der Bahn (H300 T2): C(1, d) = 1 + (1/sqrt2)(A + A^-1), A = e^{Id} g; ein Operator auf dem Spann der drei Richtungen; Kreuzterme Re-Im")
def gram(Fa, Fb, Cm): return np.array([[herm(a, Cm @ b) for b in Fb] for a in Fa])
for dname, dval in (("delta_I = pi/12", DI), ("delta_nu = pi/6 - x", PI / 6 - XPHI)):
    Cm = Cop(gN, dval)
    spec = np.sort(1 + math.sqrt(2) * np.cos(dval + 2 * PI * np.arange(3) / 3))
    print(f"    d = {dname}: Spektrum 1 + sqrt2 cos(d + 2 pi k/3) = {np.round(spec, 6).tolist()}")
    for c in COMB:
        R = Re_f(c[0], 0, +1, D0Z, tN); I = Im_f(c[1], DI, tN)
        AR = gram(R, R, Cm); AI = gram(I, I, Cm); Xm = gram(R, I, Cm); S = gram(R, I, np.eye(16))
        sv = np.sort(np.linalg.svd(Xm, compute_uv=False)); evX = np.linalg.eigvals(Xm)
        print(f"      (eps_R,eps_I)=({pm(c[0])},{pm(c[1])}) sigma_rel {pm(srel(c))}: EW(A^R) {np.round(np.sort(np.linalg.eigvalsh(AR)), 6).tolist()}, EW(A^I) {np.round(np.sort(np.linalg.eigvalsh(AI)), 6).tolist()}; "
              f"SW(X) {np.round(sv, 6).tolist()}; |EW(X)| {np.round(np.sort(np.abs(evX)), 6).tolist()}; tr X = {np.trace(Xm):+.6f} (|tr X| {abs(np.trace(Xm)):.6f}); |tr S| = {abs(np.trace(S)):.6f}; ||X_offdiag||_F = {np.linalg.norm(Xm - np.diag(np.diag(Xm))):.6f}")
print("    Formale Verdoppelung H2(lam) = [[A^R, lam X], [lam X^dagger, A^I]] (6x6, NEUE Konstruktion: der Bestand hat einen Operator auf einem Spann, keinen auf Re (+) Im); max |Eigenwert-Verschiebung| gegen lam = 0, lam = 0.1, d = delta_nu:")
Cm = Cop(gN, PI / 6 - XPHI)
for c in COMB:
    R = Re_f(c[0], 0, +1, D0Z, tN); I = Im_f(c[1], DI, tN)
    AR = gram(R, R, Cm); AI = gram(I, I, Cm); Xm = gram(R, I, Cm)
    e0 = np.sort(np.linalg.eigvalsh(np.block([[AR, 0 * Xm], [0 * Xm, AI]])))
    e1 = np.sort(np.linalg.eigvalsh(np.block([[AR, 0.1 * Xm], [0.1 * Xm.conj().T, AI]])))
    print(f"      sigma_rel {pm(srel(c))} ({pm(c[0])},{pm(c[1])}): max |dE| = {np.max(np.abs(e1 - e0)):.5f}")

# ---------------------------------------------------------------- C4
print("\nC4  Lesart: W = Amplitude des geladenen Stroms nu <-> e (Hand G = linkshaendige Kopplung)")
print("    Zahlen: |W[G]| = 3/2 (sigma_rel = +1, jede Klasse j, jedes Tripel), 0 (sigma_rel = -1); L(e8) = 2W, R(e8) = -2W; arg W haengt an j, s_Re, delta (H461 G2).  Die Zuordnung 'W = geladener Strom' ist keine Rechnung, sondern eine Lesart; Bestand siehe Ergebnis (git grep).")
print("    Kontrolle der Bestandsbedeutung 'geladene Stroeme' (H437/H447): Kommutator-Kantenstroeme Y = [U_a, U_b] der Im-Felder (Fano-Gerade); Re-Felder sind nicht diese Stroeme (H437 T1: Rest != 0).")
R = Re_f(+1, 0, +1, D0Z, tN); I = Im_f(+1, DI, tN)
Yim = [sedmul(I[a], I[b]) - sedmul(I[b], I[a]) for (a, b) in n17["EDGES"]]
print(f"    Norm der Im-Kantenstroeme |Y_ab| = {[round(float(np.linalg.norm(y)), 6) for y in Yim]}; Skalarprodukt W' = sum <R_m, G Y_m> haengt von der Zuordnung Strom -> Kopie ab (nicht gerechnet; Auswahl).")

# ---------------------------------------------------------------- C5
print("\nC5  Kernanteil der Produktformel H290 (Sedenionenprodukt R_a * I_b), Kernanteil z = P[0] + i P[8]")
def SK(R, I): return sum(kern_dir(sedmul(R[m], I[m]))[0] for m in range(3))
for c in COMB:
    R = Re_f(c[0], 0, +1, D0Z, tN); I = Im_f(c[1], DI, tN)
    print(f"      (eps_R,eps_I)=({pm(c[0])},{pm(c[1])}) sigma_rel {pm(srel(c))}: S_K(R*I) = {SK(R, I):+.6f} (|.| {abs(SK(R, I)):.6f}); gleicher Sektor: S_K(R*R) = {SK(R, R):+.6f}, S_K(I*I) = {SK(I, I):+.6f}; einzelnes Feld Kern: {[round(abs(complex(f[0], f[8])), 6) for f in R]}")
aggK = {+1: [], -1: []}
for t in TRIPS:
    for (dI, dR) in PAIRS:
        for s in (1, -1):
            for j in range(3):
                for c in COMB:
                    aggK[srel(c)].append(abs(SK(Re_f(c[0], j, s, dR, t), Im_f(c[1], dI, t))))
for sg in (+1, -1):
    print(f"    alle Zeilen sigma_rel = {pm(sg)} ({len(aggK[sg])}): |S_K| min {min(aggK[sg]):.6f}, max {max(aggK[sg]):.6f}")
print("    H290: (F/sqrt2)^3 = -1 genau bei Kern 45 Grad ist eine Aussage ueber das Kernelement EINES Feldes F (Einzel-Kern oben = 0: die Feld-Richtungen tragen keinen Kern); der Kernanteil des gemischten Produkts R*I kommt im Bestand nicht als Vorgabe vor.")

# ====================================================================================================================== B
print("\n" + HDR + "\nB  Invarianz: gemeinsames Umbenennen (k -> -k in beiden Sektoren), gemeinsames A (Automorphismus n1 <-> n2), Umbenennen nur in einem Sektor (Kontrolle)\n" + HDR)
def relabel(F, perm): return [F[perm[k]] for k in range(3)]
neg = [0, 2, 1]
def cands(R, I, Cm):
    f = jforms(R, I); f["S_K"] = abs(SK(R, I)); f["|trX|"] = abs(np.trace(gram(R, I, Cm)))
    f["|W[L]|"] = abs(Wsum(R, I, L8)); return f
Cm_d = Cop(gN, PI / 6 - XPHI)
mx_c = {}; mx_A = {}; mx_1 = {}
nrow = 0
for t in TRIPS:
    Cm_t = Cm_d if False else None
    for c in COMB:
        R = Re_f(c[0], 1, +1, D0Z, t); I = Im_f(c[1], DI, t)
        g16 = ns["g_for"](t); Ct = Cop(g16, PI / 6 - XPHI)
        v0 = cands(R, I, Ct)
        vc = cands(relabel(R, neg), relabel(I, neg), Ct)
        v1 = cands(relabel(R, neg), I, Ct)
        AA = both(autom(tuple(x[:8] for x in t), (t[0][:8], t[2][:8], t[1][:8])))
        RA, IA = [AA @ f for f in R], [AA @ f for f in I]
        CA = AA @ Ct @ AA.T                       # Massenoperator im umbenannten Rahmen (gleicher Operator, Basis gedreht)
        vA = cands(RA, IA, CA)
        for k in v0:
            mx_c[(srel(c), k)] = max(mx_c.get((srel(c), k), 0.0), abs(vc[k] - v0[k]))
            mx_A[(srel(c), k)] = max(mx_A.get((srel(c), k), 0.0), abs(vA[k] - v0[k]))
            mx_1[(srel(c), k)] = max(mx_1.get((srel(c), k), 0.0), abs(v1[k] - v0[k]))
        nrow += 1
print(f"B1  ({nrow} Zeilen = 1344 Tripel x 4 Kombinationen, j = 1, s_Re = +1, delta_I = pi/12, delta_Re = (pi/6-x)/2):")
for k in ("F1 |W|", "F2 ReW", "F3 ImW", "F4 ov", "S_K", "|trX|", "|W[L]|"):
    print(f"    {k:8s}: max Aenderung gemeinsam umbenannt: sigma_rel +1 {mx_c[(1, k)]:.1e}, -1 {mx_c[(-1, k)]:.1e}; gemeinsames A: +1 {mx_A[(1, k)]:.1e}, -1 {mx_A[(-1, k)]:.1e}; nur Re umbenannt (Etikettpaarung, keine physikalische Aenderung): +1 {mx_1[(1, k)]:.2e}, -1 {mx_1[(-1, k)]:.2e}")
print("B2  C2 (Mischung): rows() haengt nur von den Re-Feldern als Menge nach Richtung ab; gemeinsames Umbenennen aendert die Feldmenge nicht. Die Mischung ignoriert eps_I, ist also fuer sigma_rel nicht definiert, sondern nur fuer eps_R (mit eps_I = +1 als Bezug):")
for eR in (+1, -1):
    a, rs = rows(1, +1, +1, ordname(eR), 0); a2, rs2 = rows(1, +1, +1, ordname(eR), 0)
    print(f"      eps_R = {pm(eR)}, j = 0 (zweimal gerechnet): {fmt(a, rs)}  ==  {fmt(a2, rs2)}")

# ====================================================================================================================== D
print("\n" + HDR + "\nD  Kontrollen\n" + HDR)
R = Re_f(+1, 0, +1, DI, tN); I = Im_f(+1, DI, tN)
print(f"D1  H461: |W[G]| = {abs(Wsum(R, I, G16)):.6f} bei sigma_rel = +1; {abs(Wsum(Re_f(-1, 0, 1, DI, tN), Im_f(+1, DI, tN), G16)):.2e} bei -1 (H461: 3/2 gegen 0); S_K {abs(SK(R, I)):.6f} gegen {abs(SK(Re_f(-1, 0, 1, DI, tN), Im_f(+1, DI, tN))):.1e} (3 gegen 0).")
print("D2  H440 (E0 = -sqrt(J^2+4 Gamma^2)) siehe C1 (Qiskit).")
Rb = n664["fields_dc"](+1 * (PI / 6 - XPHI) / 2, "g", 0)
print(f"D3  H434 T3: W[G] Basis (+,+,g,j0) = {Wsum(Rb, Im_f(+1, DI, tN), G16):+.4f} (H434: -0,0297 - 1,4997i); L(e8) = 2W: {abs(Wsum(Rb, Im_f(+1, DI, tN), L8) - 2 * Wsum(Rb, Im_f(+1, DI, tN), G16)):.1e}; R(e8) = -2W: {abs(Wsum(Rb, Im_f(+1, DI, tN), R8) + 2 * Wsum(Rb, Im_f(+1, DI, tN), G16)):.1e}")
print(f"\nLaufzeit {time.time() - t_start:.0f} s.  Ende k692.")
