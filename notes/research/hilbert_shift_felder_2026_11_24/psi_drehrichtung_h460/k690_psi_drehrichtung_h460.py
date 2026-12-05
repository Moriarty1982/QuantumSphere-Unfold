"""k690 (H460): Folgt die Drehrichtung +2pi/3 im psi-Faktor der Bahn (H300) aus dem Bestand?  Teile A-D gemaess Vorab_H460.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k690_psi_drehrichtung_h460.py > k690_out.txt
Importe (nichts kopiert, exec der Definitionen ohne deren Ausgaben):
  k689 (../bahn_spiegel_h459/) bis vor Teil C0: orbit_rest, psi_of, g_for, CONF, Kfields, KS-Bausteine, Cm (= k683, k688, k660, k656, k517 darunter).
  k517 (../bilder_zusammen_h300/): Pruefgleichung (jab ... loes) und C-Operator (Cop, span6, restricted) per exec der Quellabschnitte in den k517-Namensraum.
  k660 (../versatz_woerterbuch_h430/) ueber k683: build, spec_solutions, analyse, matrix_eval (Spektrum, Elektron auf F, S8-Vorzeichen).
  k656 (../vorzeichen_c_h426/) ueber k660: NCASES, fields_from, n3_of, kernang, roots_direct (Kette H422-H427).
Begriffe:
  Orientierung sigma (Vorab H460) := a * b fuer tau_{a,b} = psi^a g^b (a, b = +-1; psi = rot(2 pi/3), I = -2 G auf den Richtungen). Die Gruppe <tau_{a,b}> haengt nur an sigma = a*b:
  Gamma_+ = <psi g> = <psi^-1 g^-1>, Gamma_- = <psi g^-1> = <psi^-1 g>. Umbenennung k -> -k: (psi, g) -> (psi^-1, g^-1).
  Felder F^{a,b}_k := tau_{a,b}^k U_0, U_0 = u(-delta, n_0); H293-Felder U_k = u(2 pi k/3 - delta, n_k), g n_k = n_{k+1} (mit Etikett).
  sigma_P ist das Vorzeichen des Woerterbuchs in der Pruefgleichung (H293), nicht die Orientierung sigma.
"""
import contextlib, io, itertools, math, os, re, sys, time
from collections import Counter
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
t_start = time.time()
def load_pre(path, marker, name):
    s = open(path).read(); s = s[:s.index(marker)]
    ns = {"__name__": name, "__file__": path}
    cwd = os.getcwd(); os.chdir(os.path.dirname(path))
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(s, name, "exec"), ns)
    os.chdir(cwd); return ns
n689 = load_pre(os.path.join(base, "bahn_spiegel_h459", "k689_bahn_spiegel_h459.py"), 'print(HDR); print("H459 (k689)', "k689pre")
n683 = n689["n683"]; n60 = n683["n60"]; n17 = n60["n17"]; n56 = n60["n56"]
# k517: Abschnitte exec (Pruefgleichung, C-Operator) in den k517-Namensraum (dort stehen mul, Gm, EDGES, rot, Imat, ...)
src17 = open(os.path.join(base, "bilder_zusammen_h300", "k517_test_h300.py")).read()
def sl(a, b): return src17[src17.index(a): src17.index(b, src17.index(a))]
exec(compile(sl("def jab(a, b)", 'for name, g16, trip in (("(N)", gN, N3), ("(G)", gGs[max(gGs)], G3)):\n    tau = PSI'), "k517_pruef", "exec"), n17)
exec(compile(sl("def Cop(g16, d)", "Tm = np.array"), "k517_cop", "exec"), n17)
exec(compile(sl("def span6(trip)", 'for name, g16, trip in (("(N)", gN, N3),) + tuple'), "k517_span", "exec"), n17)
resid_Y, loes, currents, Cop, span6, restricted = (n17[k] for k in ("resid_Y", "loes", "currents", "Cop", "span6", "restricted"))
u, rot, Imat, Gm, mul, both, autom, aut_defect = (n17[k] for k in ("u", "rot", "Imat", "Gm", "mul", "both", "autom", "aut_defect"))
PSI = n17["PSI"]; PSIB = rot(-2 * math.pi / 3); Cm = n689["Cm"]; g_for = n689["g_for"]; orbit_rest = n689["orbit_rest"]
orbit_rest = n689["orbit_rest"]; CONF = n689["CONF"]; Kfields = n689["Kfields"]; Kc = n689["Kc"]; W_ = n689["W_"]; casesN = n689["casesN"]; tN = n689["tN"]
NC = n56["NCASES"]; fields_from = n56["fields_from"]; n3_of = n56["n3_of"]; kernang = n56["kernang"]; roots_direct = n56["roots_direct"]; chain_order = n56["chain_order"]
amp_order_signed = n56["amp_order_signed"]; psi_cos2 = n56["psi_cos2"]; kern_rest = n56["kern_rest"]
build = n60["build"]; spec_solutions = n60["spec_solutions"]; analyse = n60["analyse"]; matrix_eval = n60["matrix_eval"]; S8 = n60["S8"]; wrap = n60["wrap"]; C6 = n60["C6"]
np.set_printoptions(linewidth=200, suppress=True, precision=6, legacy="1.25")
PI = math.pi; HDR = "=" * 150; DI = PI / 12; PHI = n17["PHI"]; DS = DI - PHI; R2 = math.sqrt(2.0)
deg = np.degrees; rad = np.radians
GRP = {"+": (+1, +1), "-": (+1, -1)}                     # Vertreter: sigma = +1: (a, b) = (+,+); sigma = -1: (a, b) = (+,-)
def psi_a(a): return PSI if a > 0 else PSIB
def tau_ab(a, b, g): return psi_a(a) @ (g if b > 0 else g.T)
def U0_of(delta, t): return u(-delta, t[0])
def orbit(tau, U0): return [np.linalg.matrix_power(tau, k) @ U0 for k in range(3)]
def H293(delta, t): return [u(2 * PI * k / 3 - delta, t[k]) for k in range(3)]
def mx(a, b): return float(np.max(np.abs(np.array(a) - np.array(b))))
dirs_idx = [i for i in range(16) if i not in (0, 8)]
gN = g_for(tN)
TRIPS = list(casesN)                                      # 1344 (N)-Tripel, enthaelt alle 6 Reihenfolgen jedes Basis-Tripels und alle Vorzeichenmuster

print(HDR); print("H460 (k690)  Folgt die Drehrichtung +2pi/3 im psi-Faktor der Bahn (H300) aus dem Bestand?  Teile A-D gemaess Vorab_H460.md (ohne Urteil)"); print(HDR)
print(f"Importzeit {time.time() - t_start:.0f} s; (N)-Tripel {len(TRIPS)}; delta_Baum = pi/12 = {deg(DI):.4f} Grad, Registerpunkt delta* = pi/12 - phi = {deg(DS):.5f} Grad.")
print("Bezeichnung: sigma = a*b (Orientierung, Vorab H460) fuer tau_{a,b} = psi^a g^b; sigma_P = Vorzeichen des Woerterbuchs in der Pruefgleichung (H293). Vertreter: sigma = +1: tau = psi g, sigma = -1: tau = psi g^-1.")

# ====================================================================================================================== A
print("\n" + HDR + "\nA  Umbenennungs-Invarianz (psi, g) -> (psi^-1, g^-1) unter k -> -k; sigma als einzige Invariante\n" + HDR)
tau = {(a, b): tau_ab(a, b, gN) for a in (1, -1) for b in (1, -1)}
print(f"A0  Kontrolle Operatoren: psi^3 = 1 {np.allclose(np.linalg.matrix_power(PSI, 3), np.eye(16))}; g^3 = 1 {np.allclose(np.linalg.matrix_power(gN, 3), np.eye(16))}; [g, psi] = 0: {np.abs(gN @ PSI - PSI @ gN).max():.1e}; "
      f"tau_(++)^-1 = tau_(--): {np.abs(np.linalg.inv(tau[(1, 1)]) - tau[(-1, -1)]).max():.1e}; tau_(+-)^-1 = tau_(-+): {np.abs(np.linalg.inv(tau[(1, -1)]) - tau[(-1, 1)]).max():.1e}; "
      f"K tau_(++) K = tau_(-+) (G -> -G, kein Umbenennen): {np.abs(Cm @ tau[(1, 1)] @ Cm - tau[(-1, 1)]).max():.1e}; tau_(++) != tau_(+-): {np.abs(tau[(1, 1)] - tau[(1, -1)]).max():.2f}")
print("A1  Felder F^{a,b}_k = tau_{a,b}^k U_0 (kanonisch, delta = pi/12): Rest gegen die Umbenennung F^{-a,-b}_k = F^{a,b}_{-k} und gegen die H293-Felder U_k (Etikett k):")
U0c = U0_of(DI, tN); Uh = H293(DI, tN); Fc = {ab: orbit(tau[ab], U0c) for ab in tau}
for (a, b) in tau:
    ren = max(mx(Fc[(-a, -b)][k], Fc[(a, b)][(-k) % 3]) for k in range(3))
    lab = max(mx(Fc[(a, b)][k], Uh[k]) for k in range(3))
    print(f"    (a, b) = ({a:+d}, {b:+d}), sigma = {a * b:+d}: |F^(-a,-b)_k - F^(a,b)_-k| = {ren:.1e}; |F_k - U_k (H293, Etikett)| = {lab:.3e}")
print("A2  Alle 1344 (N)-Tripel x delta in {pi/12, 0.3}: gleiche Groessen (Maximum):")
r_ren = {1: 0.0, -1: 0.0}; r_lab = {1: [], -1: []}; r_set = {1: 0.0, -1: 0.0}; r_cop = 0.0
for t in TRIPS:
    g = g_for(t)
    for d in (DI, 0.3):
        U0 = U0_of(d, t); Uh_ = H293(d, t)
        for sg in (1, -1):
            for a in (1, -1):
                ta = tau_ab(a, sg * a, g); tb = tau_ab(-a, -sg * a, g)
                Fa = orbit(ta, U0); Fb = orbit(tb, U0)
                r_ren[sg] = max(r_ren[sg], max(mx(Fb[k], Fa[(-k) % 3]) for k in range(3)))
                if a == 1:
                    r_lab[sg].append(max(mx(Fa[k], Uh_[k]) for k in range(3)))
                    # Mengenvergleich: kleinster Rest ueber alle Zuordnungen der drei Felder gegen die H293-Felder
                    r_set[sg] = max(r_set[sg], min(max(mx(Fa[k], Uh_[p[k]]) for k in range(3)) for p in itertools.permutations(range(3))))
                    A_ = np.eye(16) + (rot(d + 2 * PI / 3) @ (g if sg > 0 else g.T) + (rot(d + 2 * PI / 3) @ (g if sg > 0 else g.T)).T) / R2
                    Cop_ = Cop(g if sg > 0 else g.T, d + 2 * PI / 3); r_cop = max(r_cop, mx(A_, Cop_))
print(f"    Umbenennung exakt (F^(-a,-b)_k = F^(a,b)_-k), sigma = +1: {r_ren[1]:.1e}; sigma = -1: {r_ren[-1]:.1e}   <- K1-Zahl (Schwelle 1e-12)")
for sg in (1, -1):
    v = np.array(r_lab[sg]); print(f"    Rest gegen H293-Felder MIT Etikett, sigma = {sg:+d}: min {v.min():.3e}, max {v.max():.3e}; Anteil Rest < 1e-12: {np.mean(v < 1e-12):.4f}; Anteil Rest >= 0,1: {np.mean(v >= 0.1):.4f}")
    print(f"    Rest gegen die H293-Felder als MENGE (beliebige Zuordnung k -> k'), sigma = {sg:+d}: max ueber alle Faelle {r_set[sg]:.1e}")
print(f"    C-Operator Cop(g^b, d) = 1 + (e^(Id) g^b + Inverse)/sqrt2 stimmt mit direkter Formel ueberein: {r_cop:.1e}")
print("A3  Weitere Invarianten gesucht (Die vier Paare (a, b) bilden Z2 x Z2; Umbenennen = (a,b) -> (-a,-b); K (G -> -G) = (a,b) -> (-a,b)):")
print("    Gruppenorbit F-Menge je Paar gleich unter Umbenennung (A1/A2), C-Operator C_tau = 1 + (tau + tau^-1)/sqrt2 mit e^(I delta*) ist unter tau -> tau^-1 gleich (Definition);")
for (a, b) in ((1, 1), (1, -1)):
    d = 135.0; X = (rot(rad(d)) @ (gN if b > 0 else gN.T)); Xr = (rot(rad(d)) @ (gN if b > 0 else gN.T))
    Cx = np.eye(16) + (X + X.T) / R2; Cy = np.eye(16) + (X.T + X) / R2
    print(f"    (a,b) = ({a:+d},{b:+d}): C(X) - C(X^-1) = {np.abs(Cx - Cy).max():.1e} (trivial); ", end="")
    print(f"Spektrum auf den 14 Richtungen: " + str(np.round(np.sort(np.linalg.eigvalsh(((Cx + Cx.T) / 2)[np.ix_(dirs_idx, dirs_idx)]))[::4], 5)))
# G2-Automorphismus, der g umkehrt, ohne psi und G zu aendern
n8 = [x[:8] for x in tN]
A8 = autom((n8[0], n8[1], n8[2]), (n8[0], n8[2], n8[1])); AA = both(A8)
print(f"A4  Oktonion-Automorphismus A (n0 -> n0, n1 -> n2, n2 -> n1), A_both = diag(A, A): Defekt {aut_defect(AA):.1e}; A g A^-1 = g^-1: {np.abs(AA @ gN @ AA.T - gN.T).max():.1e}; [A, psi] = {np.abs(AA @ PSI - PSI @ AA).max():.1e}; "
      f"[A, G] = {np.abs(AA @ Gm - Gm @ AA).max():.1e}; [A, I] = {np.abs(AA @ Imat - Imat @ AA).max():.1e}; A tau_(++) A^-1 = tau_(+-): {np.abs(AA @ tau[(1, 1)] @ AA.T - tau[(1, -1)]).max():.1e}")
print(f"    A U_0 = U_0: {mx(AA @ U0c, U0c):.1e}; A F^(++)_k = F^(+-)_k fuer k = 0, 1, 2: {max(mx(AA @ Fc[(1, 1)][k], Fc[(1, -1)][k]) for k in range(3)):.1e}; "
      f"F^(+-) = H293-Felder des umgekehrten Tripels (n0, n2, n1): {max(mx(Fc[(1, -1)][k], H293(DI, (tN[0], tN[2], tN[1]))[k]) for k in range(3)):.1e}")
print("    Folge: Jede Bedingung, die unter Automorphismen A mit [A, G] = 0 (G2-Konjugation) invariant ist, gibt fuer sigma = +1 (Tripel T) und sigma = -1 (Tripel A T) dieselben Zahlen.")
nA = 0; mA = 0.0
for t in TRIPS:
    n8_ = [x[:8] for x in t]; A_ = both(autom((n8_[0], n8_[1], n8_[2]), (n8_[0], n8_[2], n8_[1]))); g_ = g_for(t)
    mA = max(mA, np.abs(A_ @ g_ @ A_.T - g_.T).max(), np.abs(A_ @ PSI - PSI @ A_).max(), np.abs(A_ @ Gm - Gm @ A_).max(), aut_defect(A_)); nA += 1
print(f"    Fuer alle {nA} (N)-Tripel gibt es ein solches A (Maximum der Rest-Normen {mA:.1e}); die Tripel-Menge ist unter der Umkehr der Reihenfolge abgeschlossen (H293 T3 zaehlt 6 Reihenfolgen).")

# ====================================================================================================================== B
print("\n" + HDR + "\nB  Im-Sektor mit sigma = +1 (tau = psi g) und sigma = -1 (tau = psi g^-1): jede Bedingung getrennt\n" + HDR)
# ----- B1 Bahnrest gegen H293-Felder
print("B1  Bahnrest: max_k |tau^k U_0 - U_k| gegen die H293-Felder U_k = u(2 pi k/3 - delta, n_k) (Etikett k = Ort), delta = pi/12 (Baum) und delta* (Registerpunkt)")
for nm, d in (("Baum", DI), ("Registerpunkt", DS)):
    U0 = U0_of(d, tN); Uh_ = H293(d, tN)
    for sg, ab in ((+1, (1, 1)), (-1, (1, -1))):
        F = orbit(tau[ab], U0)
        print(f"    {nm:13s} sigma = {sg:+d}: Rest je k = {[float(f'{mx(F[k], Uh_[k]):.2e}') for k in range(3)]}; gegen k -> -k: {[float(f'{mx(F[k], Uh_[(-k) % 3]):.2e}') for k in range(3)]}")
# ----- B2 Pruefgleichung
print("B2  Pruefgleichung (H293: [sY_e, sY_f] = lambda c s (2G) Y_g, gemeinsames lambda > 0) fuer die Felder F^sigma_k, Ströme Y_ab = 1/2 [F_a, F_b]")
def pruef(F):
    Y = currents(F); out = []
    for s in (1, -1):
        r, lam = n17["resid_Y"](Y, s); out.append((s, r, lam))
    return out
for nm, d in (("Baum pi/12", DI), ("Registerpunkt", DS), ("Baum -pi/12", -DI)):
    for sg, ab in ((+1, (1, 1)), (-1, (1, -1))):
        F = orbit(tau[ab], U0_of(d, tN)); pr = pruef(F)
        print(f"    {nm:13s} sigma = {sg:+d} (kanonisch): " + "; ".join(f"sigma_P = {s:+d}: Rest {r:.4f}, lambda {lam:.4f}" for s, r, lam in pr) + f"; loesende sigma_P {loes(currents(F))}")
cnt = {sg: Counter() for sg in (1, -1)}; rmax = {sg: 0.0 for sg in (1, -1)}
t0 = time.time()
for t in TRIPS:
    g = g_for(t)
    for sg, ab in ((+1, (1, 1)), (-1, (1, -1))):
        F = orbit(tau_ab(ab[0], ab[1], g), U0_of(DI, t)); Y = currents(F)
        sol = tuple(loes(Y)); cnt[sg][sol] += 1
        rmax[sg] = max(rmax[sg], min(n17["resid_Y"](Y, s)[0] for s in (1, -1)))
for sg in (1, -1): print(f"    alle 1344 Tripel, Baum pi/12, sigma = {sg:+d}: loesende sigma_P -> Anzahl {dict(cnt[sg])}; groesster kleinster Rest {rmax[sg]:.1e}  ({time.time() - t0:.0f} s)")
cnt2 = {sg: Counter() for sg in (1, -1)}
for t in TRIPS[::7]:
    g = g_for(t)
    for sg, ab in ((+1, (1, 1)), (-1, (1, -1))):
        F = orbit(tau_ab(ab[0], ab[1], g), U0_of(-DI, t)); cnt2[sg][tuple(loes(currents(F)))] += 1
for sg in (1, -1): print(f"    Stichprobe jedes 7. Tripel ({len(TRIPS[::7])}), Baum -pi/12 (Spiegel von delta), sigma = {sg:+d}: loesende sigma_P -> Anzahl {dict(cnt2[sg])}")
# ----- B3 / B4 Spektrum und Elektron auf der g-festen Richtung
print("B3  C-Operator (H300 T2): C_X(x) = 1 + (e^(Ix) X + inverse)/sqrt2 auf dem Spann der drei Richtungen; Spektrum = Kopienmassen amp_k = 1 + sqrt2 cos(Phase von F_k bezueglich I)?")
c0 = build(tN, 15.0)
for sg, X in ((+1, "g"), (-1, "g^-1")):
    # Kopienmassen aus den Phasen von F^sigma_k (Richtung g^(sigma k) n_0)
    F = orbit(tau[(1, sg)], U0_of(DI, tN)); dirn = [np.linalg.matrix_power(gN if sg > 0 else gN.T, k) @ tN[0] for k in range(3)]
    th = [math.atan2(F[k] @ (Imat @ u(0.0, dirn[k])), F[k] @ u(0.0, dirn[k])) for k in range(3)]
    amp = np.array([1 + R2 * math.cos(x) for x in th])
    print(f"    sigma = {sg:+d}: Phasen der Kopien (Grad) {np.round(deg(th) % 360.0, 4)}, Massen amp_k = {np.round(amp, 5)}; gegen build()['amp'] (k660): {np.abs(np.sort(amp) - np.sort(c0['amp'])).max():.1e}")
    sols = spec_solutions(c0, X)
    print(f"      Operator X = {X}: x mit Spektrum = Massen (Raster 5 Grad): {sols}")
    for x in sols:
        a_ = analyse(c0, X, rad(x)); sok = int(np.sign(wrap(x))) == int(np.sign(c0["read0"]))
        print(f"        x = {x:6.1f}: j_e = {a_['j']}, Gewicht des Elektrons auf der g-festen Richtung F eF = {a_['eF']:.3f}, S8-Vorzeichen ok: {sok}")
print("B3b Operator aus tau (H300: e^(I d) g = e^(I delta*) tau): C_tau(delta*) mit delta* = x - 120 Grad gegen C_g(x) und gegen die Massen, sigma = +1 und sigma = -1")
for sg, X in ((+1, "g"), (-1, "g^-1")):
    for x in (135.0, 225.0):
        ds = (x - 120.0) % 360.0; Xg = gN if sg > 0 else gN.T; tsg = PSI @ Xg
        Ct = np.eye(16) + ((rot(rad(ds)) @ tsg) + (rot(rad(ds)) @ tsg).T) / R2; Cg = np.eye(16) + ((rot(rad(x)) @ Xg) + (rot(rad(x)) @ Xg).T) / R2
        ev = np.sort(np.linalg.eigvalsh(((Cg + Cg.T) / 2)[np.ix_(dirs_idx, dirs_idx)]))
        print(f"    sigma = {sg:+d}, x = {x:.0f}, delta* = {ds:.0f}: |C_tau(delta*) - C_X(x)| = {np.abs(Ct - Cg).max():.1e}; Eigenwerte (verschieden, auf den 14 Richtungen) {sorted({round(float(v), 5) for v in ev})}")
print("B4  Elektron auf der g-festen Richtung F = (n0 + n1 + n2)/sqrt3 (H174/H300): fuer beide sigma gleich (g und g^-1 haben denselben festen Raum):")
sv_g = np.linalg.svd(gN[1:8, 1:8] - np.eye(7), compute_uv=False); sv_gi = np.linalg.svd(gN.T[1:8, 1:8] - np.eye(7), compute_uv=False)
_, svv, Vt = np.linalg.svd(gN[:8, :8][1:, 1:] - np.eye(7)); Q = Vt[svv < 1e-8].T
_, svv2, Vt2 = np.linalg.svd(gN.T[:8, :8][1:, 1:] - np.eye(7)); Q2 = Vt2[svv2 < 1e-8].T
print(f"    Dimension des festen Raums: g {int(np.sum(sv_g < 1e-8))}, g^-1 {int(np.sum(sv_gi < 1e-8))}; Projektor gleich: {np.abs(Q @ Q.T - Q2 @ Q2.T).max():.1e}")
print("    Matrixmodell (k660 matrix_eval, T <-> X): Klasse delta_e und Platz-Versatz j-k bei x = 225 Grad (S8-Vorzeichen), sigma = +1 (X = g) und sigma = -1 (X = g^-1) [Operator-Spektrum gleich, daher gleiche Zahl]:")
for sg, X in ((+1, "g"), (-1, "g^-1")):
    ev = matrix_eval(225.0, S8[+1][0], 15.0)
    print(f"      sigma = {sg:+d}: delta_e(Fit) = {ev['de']:.4f}, rho = {ev['rho']:.5f}, max. Abweichung Winkel {ev['dev']:.5f}, j-k je Platz {ev['offs']}   (matrix_eval haengt nur an x, nicht an X)")
# ----- B5 Kette
print("B5  Baumwert der Kette H422-H427 (Klammerung, Lesart 'Ankunft', Fenster (0, 60) Grad in delta_R, c > 0): Treffer cos^2 = 1/2 fuer die Felder F^sigma_k")
def chain_hits(t, lo, hi, order, step=0.05):
    """Treffer cos^2 = 1/2 des Worts ((U_o0 U_o1) U_o2) mit U_k = u(2 pi k/3 - delta, n_k)"""
    n3 = n3_of(t)
    def f(dl):
        U = fields_from(dl, t); v = mul(n3, mul(mul(U[order[0]], U[order[1]]), U[order[2]])); k = kernang(v); return np.nan if k[1] is None else k[1] - 0.5
    grid = np.radians(np.arange(lo + step / 2, hi, step)); vals = [f(x) for x in grid]; roots = []
    for i in range(len(grid) - 1):
        if np.isnan(vals[i]) or np.isnan(vals[i + 1]): continue
        if vals[i] * vals[i + 1] < 0:
            a_, b_ = grid[i], grid[i + 1]
            for _ in range(50):
                m_ = 0.5 * (a_ + b_)
                if f(a_) * f(m_) <= 0: b_ = m_
                else: a_ = m_
            roots.append(round(float(deg(0.5 * (a_ + b_))), 4))
    return roots
ORD_A, ORD_F = (0, 1, 2), (0, 2, 1)           # Ankunft (c > 0) bzw. Fluss (c > 0)
t_minus = lambda t: (t[0], t[2], t[1])        # Felder F^(sigma=-1)_k(T) = H293-Felder des umgekehrten Tripels
chk = max(mx(orbit(tau[(1, -1)], U0_of(0.3, tN))[k], fields_from(0.3, t_minus(tN))[k]) for k in range(3))
print(f"    Kontrolle: F^(-)_k(T) = fields_from(delta, (n0, n2, n1)): {chk:.1e}")
tab = {}
for sg in (1, -1):
    cc = Counter()
    for t in TRIPS:
        tt = t if sg > 0 else t_minus(t)
        cc[("Ankunft", tuple(chain_hits(tt, 0.0, 60.0, ORD_A, 1.0))), ("Fluss", tuple(chain_hits(tt, -60.0, 60.0, ORD_F, 1.0)))] += 1
    tab[sg] = cc
    print(f"    sigma = {sg:+d}: alle 1344 Tripel: {dict(cc)}")
for sg in (1, -1):
    tt = tN if sg > 0 else t_minus(tN)
    print(f"    sigma = {sg:+d} kanonisch (Raster 0.01): Ankunft (U0U1)U2 im Fenster (0,60): {chain_hits(tt, 0.0, 60.0, ORD_A, 0.01)}; (-60,0): {chain_hits(tt, -60.0, 0.0, ORD_A, 0.01)}; Fluss (U0U2)U1 im Fenster (0,60): {chain_hits(tt, 0.0, 60.0, ORD_F, 0.01)}; (-60,0): {chain_hits(tt, -60.0, 0.0, ORD_F, 0.01)}")
print("    Lesart: delta_I = c delta_R; 'Ankunft' c > 0 -> (U0U1)U2, Treffer delta_R = +15 -> delta_I = +15; 'Fluss' c > 0 -> (U0U2)U1, Treffer delta_R = -15 -> delta_I = -15 (H425 T3, H426 T1):")
print("    Die Kette trennt also die Lesart (Ankunftsschritt gegen den psi-Vorschub bezueglich I_t), nicht die Orientierung sigma von g gegen psi: beide sigma geben dieselben Treffer.")
print("B5b Verknuepfung Pruefgleichung - Baum: sigma_P * sign(delta) * eps * ell = +1 (H293 T5): bei delta = +pi/12, (N): sigma_P = +1 fuer beide sigma (B2); bei delta = -pi/12: sigma_P = -1 (B2 Stichprobe), SÂ/S8 verlangt s = +1 -> delta_R > 0 (c > 0).")

# ====================================================================================================================== C
print("\n" + HDR + "\nC  Welche Bedingung trennt sigma? Zusammenfassung der Rechnung A, B (keine neue Rechnung ausser den Zeilen C1-C3)\n" + HDR)
sepB1 = np.min([mx(orbit(tau_ab(1, -1, g_for(t)), U0_of(DI, t))[k], H293(DI, t)[k]) for t in TRIPS[:20] for k in (1, 2)])
keyT = lambda t: tuple(tuple(np.round(x, 9)) for x in t); setT = {keyT(t) for t in TRIPS}
r_rev = max(max(mx(orbit(tau_ab(1, -1, g_for(t)), U0_of(DI, t))[k], H293(DI, (t[0], t[2], t[1]))[k]) for k in range(3)) for t in TRIPS)
print(f"C0  Stock-Abschluss: F^(sigma=-1)(T) = H293-Felder des Tripels (n0, n2, n1): max Rest ueber alle 1344 Tripel {r_rev:.1e}; (n0, n2, n1) liegt wieder unter den 1344 Tripeln: {all(keyT((t[0], t[2], t[1])) in setT for t in TRIPS)}")
print(f"C1  Trennt eine Bedingung im Im-Sektor? Nur 'Bahnrest gegen die H293-Felder mit Etikett': sigma = -1 verletzt um >= {sepB1:.3f} (K2 wortgemaess), sigma = +1 exakt 0. Gegen die H293-Felder des umgekehrten Tripels (das im Bestand liegt, C0) ist der Rest fuer sigma = -1 ebenfalls < 1e-12; als Menge gegen das gleiche Tripel nicht (A2: 0,98).")
print("    Pruefgleichung, Spektrum (mit Elektron auf F, S8-Vorzeichen) und Baumwert der Kette: gleiche Zahlen fuer beide sigma (B2-B5), wie es der Automorphismus A aus A4 erzwingt.")
print("C2  Wo steckt das Etikett im Bestand?  U_k = u(2 pi k/3 - delta, n_k) mit g n_k = n_(k+1): 'Kopie k = Generation k' (H265), Phase +2 pi k/3 gegen I (H247/H300), Ortsreihenfolge n_k (H263/H264, B4), g als Schrittoperator (H300 T1).")
print("    Im Im-Sektor ist g DURCH das Etikett definiert (Schritt n_k -> n_(k+1)); sigma = +1 ist dort eine Benennung. Physikalisch wird sigma erst, wenn ein zweites Objekt dieselbe Ortsreihenfolge benutzt: der Re-Sektor (H459, D) und die Matrix-Verschiebung T <-> g (H430).")
print("C3  Der Ausschluss von g^-1 in H430 (T3: 'Bahn nur mit k -> -k, Ortsreihenfolge gegen H263/H300') ist genau dieses Etikett; B4 nennt ihn ('die Bahn aus H430 schliesst die gespiegelten Zuordnungen (eps = -) aus').")

# ====================================================================================================================== D
print("\n" + HDR + "\nD  Kontrolle: H459 Teil A (Bahnreste g/g^-1 mit tau_{+-G}) und H300 T1/T2 reproduzieren\n" + HDR)
tau_p, tau_m = PSI @ gN, PSIB @ gN
KS = {c: Kc(Kfields(*c, tN)) for c in CONF}
print("D1  H459 A1 (Re-Sektor, kanonisch, delta0 = pi/12): s_Re | Reihenfolge | j | Rest mit tau_{+G} = psi g | Rest mit tau_{-G} = psi^-1 g   [sigma_Re = Reihenfolge-Vorzeichen * Drehrichtung]")
tabA = {}
for c in CONF:
    rp = orbit_rest(KS[c], tau_p); rm = orbit_rest(KS[c], tau_m); tabA[c] = (rp, rm)
    print(f"    {c[0]:+d} | {c[1]:4s} | {c[2]} | {rp:.2e} | {rm:.2e}")
for o in ("g", "g^-1"):
    for nm, i in (("psi_{+G} g", 0), ("psi_{-G} g", 1)):
        v = [tabA[(s, o, j)][i] for s in (1, -1) for j in range(3)]
        print(f"    Reihenfolge {o:4s} mit {nm}: min {min(v):.2e}, max {max(v):.2e} -> Bahn {'ja' if max(v) < 1e-9 else 'nein'}")
print("    Die Bahn besteht genau fuer sigma_Re = (Vorzeichen der Reihenfolge) * (Vorzeichen von psi) = +1: Das ist die physikalische Orientierung (Re-Phasen gegen Im-psi); sie haengt an G in psi (K1 von H459) und an dem Etikett (a).")
ref = open(os.path.join(base, "bahn_spiegel_h459", "k689_out.txt")).read()
ok_ref = all(f"{tabA[(1, o, j)][0]:.2e} | {tabA[(1, o, j)][1]:.2e}" in ref for o in ("g", "g^-1") for j in range(3))
print(f"    gleiche Zeilen wie k689_out.txt (s_Re = +1, 6 Zeilen): {ok_ref}")
print("D2  H300 T1 (nicht blind, exakt): tau = psi g Automorphismus der Ordnung 3, U_k = tau^k U_0:")
print(f"    Defekt tau {aut_defect(tau[(1, 1)]):.1e}; tau^3 = 1: {np.allclose(np.linalg.matrix_power(tau[(1, 1)], 3), np.eye(16))}; |tau^k U_0 - U_k| (delta = delta*) = {max(mx(orbit(tau[(1, 1)], U0_of(DS, tN))[k], H293(DS, tN)[k]) for k in range(3)):.1e}; "
      f"H247-Bild g = 1: |psi^k u(-delta, e1) - u(2 pi k/3 - delta, e1)| = {max(mx(np.linalg.matrix_power(PSI, k) @ u(-DS, tN[0]), u(2 * PI * k / 3 - DS, tN[0])) for k in range(3)):.1e}")
print("D3  H300 T2: C(1, d = delta* + 2 pi/3) auf dem Spann der drei Richtungen gegen den Zirkulanten des Modells (Eigenwerte, Verhaeltnisse):")
DE = DS + 2 * PI / 3
M, leak = restricted(gN, tN, DE); ev = np.sort(np.linalg.eigvalsh((M + M.T) / 2))
Tm = np.array([[0, 0, 1], [-1, 0, 0], [0, -1, 0]], float)
Cmod = np.eye(3) + 1.0 / R2 * (np.exp(1j * DE) * Tm + np.exp(-1j * DE) * Tm @ Tm); ev_mod = np.sort(np.linalg.eigvalsh(Cmod))
ev_abs = np.sort(np.abs(ev_mod))
print(f"    Spann invariant (Rest {leak:.1e}); Eigenwerte {np.round(ev, 6)} (je doppelt); Zirkulant {np.round(ev_mod, 6)}; Verhaeltnisse {ev_abs[0] / ev_abs[2]:.6f}, {ev_abs[1] / ev_abs[2]:.6f} (H300: 0,016958 und 0,243844)")
# sigma = -1: gleiches Spektrum
Mm, leakm = restricted(gN.T, tN, DE); evm = np.sort(np.linalg.eigvalsh((Mm + Mm.T) / 2))
print(f"    sigma = -1 (X = g^-1): Eigenwerte {np.round(evm, 6)}; gleich: {np.abs(ev - evm).max():.1e}")
F = unit = None
print(f"Gesamtrechenzeit {time.time() - t_start:.0f} s.\nEnde k690.")
