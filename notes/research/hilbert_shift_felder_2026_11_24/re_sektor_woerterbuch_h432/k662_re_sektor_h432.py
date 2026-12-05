"""k662 (H432): Legt ein Re-Sektor-Woerterbuch den Zweig B2 fest? T1-T4 gemaess Vorab_H432.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k662_re_sektor_h432.py > k662_out.txt
Wiederverwendet (exec der Definitionen ohne deren Ausgaben):
  k552 (Fluss S(theta) = exp(theta G), u, mul, Pruefgleichung loes, Lagen/Faelle), k517 (g, PSI, tau = PSI g), k661 (-> k659/k658/k525: Modell ev, Lage-Funktionen
  edge_amp/lage_of/chain_fields, S8, Basis/B2), k525 (Brannen, N-hat).
Konventionen (wie k661): Kopie-Feld U_m = u(2 pi k_m/3 - dc, n_m) (H293); Kantenstrom [U_a,U_b] hat Phase 2 pi c/3 + 2 dc.
  Fluss: S(theta) u(phi, n) = u(phi - theta/2, n)  => Feldphase dc = +theta/2 bei Start u(2 pi k/3, n_k) (k552 Teil A).
  Brannen-Phase des Re-Sektors: delta_nu = theta/2 (H247); Re-Baum delta_nu = pi/6 bei theta = pi/3 (H325 Teil A); Versatz delta_nu = pi/6 - x (H173).
  Allgemeiner Fluss-Parameter: theta(delta_nu) = kappa * delta_nu: kappa = 2 ist der Fluss (H325/H247); kappa = 1 ist die 'Strom-Lesart' (Strom-Phase = delta_nu).
  Lage a: Strom-Stoerung relativ zum Baum; Zweig (s_b, a) wie k661 (a_eff = a + 180 fuer s = -1).
"""
import contextlib, io, math, os, itertools
import numpy as np
np.set_printoptions(linewidth=200, suppress=True, precision=6)
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
def load(path, marker, name, start=None):
    s = open(path).read()
    if start is not None: s = s[s.index(start):]
    s = s[:s.index(marker)] if marker else s
    return s
def run(src, name, path, ns=None):
    ns = ns if ns is not None else {}
    ns.update({"__name__": name, "__file__": path})
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(src, name, "exec"), ns)
    return ns
p52 = os.path.join(base, "delta_cp_vorzeichen_h325", "k552_test_h325.py")
src52 = open(p52).read()
n52 = run(src52[:src52.index('print("=== Teil A')], "k552defs", p52)                      # S, G, u, mul, E, C, KERN, N
n52 = run(src52[src52.index("def com(a, b):"):src52.index('print(f"Lagen:')], "k552loes", p52, n52)  # com, algebra3, loes, LINES, NONCOL, cases
p61 = os.path.join(base, "b2_bahn_woerterbuch_h431", "k661_b2_bahn_h431.py")
n61 = run(load(p61, 'print("\\nEnde k661.")', "k661"), "k661defs", p61)
n17 = run(open(os.path.join(base, "bilder_zusammen_h300", "k517_test_h300.py")).read().split("rng = np.random")[0], "k517defs", os.path.join(base, "bilder_zusammen_h300", "k517_test_h300.py"))
Sflow = n52["S"]; Iop = n52["R8"]; u52 = n52["u"]; loes = n52["loes"]; cases = n52["cases"]; NONCOL = n52["NONCOL"]; KERN = n52["KERN"]; Nn = n52["N"]
u = n61["u"]; N3 = n61["N3"]; cross = n61["cross"]; mul = n61["mul"]; km = n61["km"]; DATA = n61["DATA"]
S8 = n61["S8"]; X = n61["X"]; A0 = n61["A0"]; SG, SD = n61["SG"], n61["SD"]
ev = n61["ev"]; aeff = n61["aeff"]; fits = n61["fits"]; line = n61["line"]; same_angles = n61["same_angles"]
edge_amp = n61["edge_amp"]; lage_of = n61["lage_of"]; chain_fields = n61["chain_fields"]; klass = n61["klass"]; wrap = n61["wrap"]
BAS = n61["BAS"]; B2 = n61["B2"]
PSI = n17["PSI"]; both = n17["both"]; autom = n17["autom"]
deg = np.degrees; rad = np.radians; R2 = math.sqrt(2.0)
dnu = math.pi / 6 - X; tree = math.pi / 6
sg2, sd2 = S8[-1]
print("=" * 110); print("H432 (k662)  Legt ein Re-Sektor-Woerterbuch den Zweig B2 fest? T1-T4 gemaess Vorab_H432.md (ohne Urteil)"); print("=" * 110)
print(f"S8 (aus k659): c>0: (s, sign delta_e) = {S8[+1]}; c<0 (Spiegel): {S8[-1]}; x = {X:.10f} rad = {deg(X):.5f} Grad; delta_nu = pi/6 - x = {deg(dnu):.5f} Grad; Basis-Lage a_Z01 = -30 - x/2 = {A0:.5f} Grad")
chk_u = max(np.abs(u52(0.7, N3[k]) - u(0.7, N3[k])).max() for k in range(3))
print(f"Kontrollen Aufbau: u(k552) = u(k517): {chk_u:.1e}; Iop = R(e8) = Imat auf den Richtungen: {np.allclose(Iop @ u(0.3, N3[0]), n17['Imat'] @ u(0.3, N3[0]))}; k661-Basis passt: {fits(BAS)}, B2 passt: {fits(B2)}")

# ----------------------------------------------------------------------------------------- Hilfsfunktionen
POS = {"g": {0: 0, 1: 1, 2: 2}, "g^-1": {0: 0, 2: 1, 1: 2}}
def flow_fields(theta, order="g", j=0):
    """Fluss-Zustand: U_m = S(theta) u(2 pi (pos(m)+j)/3, n_m); pos = Ortsreihenfolge der Bahn (g: Orte 0,1,2; g^-1: 0,2,1), j = Z3-Klasse (Umbeschriftung)."""
    return [Sflow(theta) @ u(2 * math.pi * (POS[order][m] + j) / 3, N3[m]) for m in range(3)]
def cvec(theta, order="g", j=0): return np.array([y[0] for y in edge_amp(flow_fields(theta, order, j))])
def lage_flow(kappa, order="g", j=0, dn=None):
    dn = dnu if dn is None else dn
    d = cvec(kappa * dn, order, j) - cvec(kappa * tree, order, j); return lage_of(d)
def phase_of(V, k):
    """Feldphase phi von V = u(phi, n_k) (cos phi q, sin phi q), q = N3[k][:8]."""
    return math.atan2(V[8:] @ N3[k][:8], V[:8] @ N3[k][:8])
def sinZ(F, c): return c * F["ang"]["sd"]
def devD(F): return float("nan") if F is None else max(abs(F["ang"]["s12"] - DATA["s12"]), abs(F["ang"]["s13"] - DATA["s13"]), abs(F["ang"]["s23"] - DATA["s23"]))

# ================================================================================================= T1
print("\n" + "=" * 110 + "\nT1  Phase des Re-Sektors aus dem Fluss bei theta = +pi/3 als Bahn tau^k V0\n" + "=" * 110)
t0 = Nn  # k552: N = 16 (Dimension), nicht benutzt
g = both(autom((N3[0][:8], N3[1][:8], N3[2][:8]), (N3[1][:8], N3[2][:8], N3[0][:8]))); tau = PSI @ g
print(f"(a) Bahn: g n_k = n_k+1: {all(np.allclose(g @ N3[k], N3[(k+1)%3]) for k in range(3))}; tau = PSI g, PSI = Drehung der Phase um 2pi/3: PSI u(phi,n) = u(phi+2pi/3,n): {np.allclose(PSI @ u(0.4, N3[1]), u(0.4 + 2*math.pi/3, N3[1]))}")
for lab, th in (("Re-Baum theta = pi/3", math.pi / 3), ("Re mit Versatz theta = 2 delta_nu = pi/3 - 2x", 2 * dnu), ("Im-Baum theta = pi/6 (Kontrolle)", math.pi / 6)):
    Vk = flow_fields(th); V0 = Vk[0]
    orb = max(np.abs(np.linalg.matrix_power(tau, k) @ V0 - Vk[k]).max() for k in range(3))
    flo = max(np.abs(Vk[k] - u(2 * math.pi * k / 3 - th / 2, N3[k])).max() for k in range(3))
    dc = [(2 * math.pi * k / 3 - phase_of(Vk[k], k)) % (2 * math.pi) for k in range(3)]
    print(f"    {lab:46s}: Orbit-Rest |tau^k V0 - V_k| = {orb:.1e}; |V_k - u(2pi k/3 - theta/2, n_k)| = {flo:.1e}; Kettenphase dc_k = {np.round(deg(dc), 6)} Grad (theta/2 = {deg(th/2):.6f}); "
          f"Kern S(theta)1 = cos(3theta/2) - sin(3theta/2) e8: Re z = {(Sflow(th) @ np.eye(16)[0])[0]:+.6f}")
print("(b) Faktor und Vorzeichen der Kettenphase gegen delta_nu (Fluss: theta = 2 delta_nu, H247):")
for xx in (0.0, 1e-3, 1e-2, X):
    dn = math.pi / 6 - xx; th = 2 * dn; Vk = flow_fields(th)
    dc0 = (-phase_of(Vk[0], 0)) % (2 * math.pi)
    print(f"    x = {xx:.6f}: delta_nu = {deg(dn):.5f} Grad, theta = {deg(th):.5f}, Kettenphase dc = {deg(dc0):.5f} Grad, dc/delta_nu = {dc0/dn:.9f}; Aenderung gegen Baum: d(dc)/d(delta_nu) = {(dc0 - math.pi/6)/(dn - tree) if xx > 0 else float('nan'):.9f}")
phJ = lambda th: [math.atan2(y[1], y[0]) for y in edge_amp(flow_fields(th))]
th_a, th_b = 2 * tree, 2 * dnu
dJ = [wrap(deg(b_ - a_)) for a_, b_ in zip(phJ(th_a), phJ(th_b))]
print(f"(c) Kantenstrom-Phase der Flusszustaende: Aenderung beim Uebergang Baum -> delta_nu = pi/6 - x: {np.round(dJ, 5)} Grad; 2 * (Aenderung der Kettenphase) = {2 * deg(-(X)):.5f} Grad (Strom-Phase 2 dc, x = {deg(X):.5f})")
print(f"    => Faktor: Kettenphase dc = 1 * delta_nu (Fluss), Strom-Phase = 2 * delta_nu. Fuer Z01 (H431 T2) wird dc = +delta_nu/2 gebraucht, also Strom-Phase = delta_nu.")
# Lage aus dem Fluss
print("(d) Lage a aus den Kantenstroemen des Flusszustands (g, j = 0, 1, 2), Delta = Strom(delta_nu) - Strom(Baum); Fluss-literal kappa = 2 (theta = 2 delta_nu), Z01-Lesart kappa = 1 (theta = delta_nu):")
print("    kappa | Beschreibung                                  | Lage a (j=0)  | (j=1)    | (j=2)    | Klassen")
for kap, desc in ((2, "Fluss (H325/H247): Re-Baum bei theta = pi/3"), (1, "Strom-Lesart: Re-Zustand bei theta = pi/6 - x"), (-2, "Gegenrichtung theta = -pi/3"), (-1, "Gegenrichtung, Strom-Lesart")):
    La = [lage_flow(kap, "g", jj)[0] for jj in range(3)]
    print(f"    {kap:+d}     | {desc:46s}| {La[0]:+9.4f}     | {La[1]:+8.3f} | {La[2]:+8.3f} | {[klass(a_) for a_ in La]}")
print(f"    (Z01 = {A0:.4f}; 180 - Z01 = {180 - A0:.4f}). Erste Ordnung (x -> 0): ", end="")
for kap in (2, 1):
    print(f"kappa = {kap}: Lage {lage_flow(kap, 'g', 0, dn=tree - 1e-6)[0]:+.4f}; ", end="")
print()
# Spektrum
print("(e) Spektrum der Fluss-Wurzeln (Re z + cos(.)) gegen Spektrum von N-hat (Brannen mit 1, w = sqrt2, H173), am Baum und beim Versatz:")
for lab, dn in (("Baum delta_nu = pi/6", tree), ("delta_nu = pi/6 - x", dnu)):
    th = 2 * dn; z = Sflow(th) @ np.eye(16)[0]
    ak = np.sort(np.array([z[0] + math.cos(dn + 2 * math.pi * k / 3) for k in range(3)])) * R2
    Nh = np.sort(np.linalg.eigvalsh(km.Nhat(dn, +1, km.P0["K"])))
    print(f"    {lab:22s}: R2*(Re z + cos(delta + 2pi k/3)) = {np.round(ak, 5)}; Spektrum N-hat = {np.round(Nh, 5)}; (Re z = cos(3 delta) = {z[0]:+.5f}, N-hat braucht Re z = 1/sqrt2 = {1/R2:.5f})")
print("    Das Spektrum des Re-Zustands aus dem Fluss ist nicht das Spektrum von N-hat (Re z = 0 gegen 1/sqrt2 am Baum); k552 Teil A: K = nan am Re-Baum.")

# ================================================================================================= T2
print("\n" + "=" * 110 + "\nT2  Ortsreihenfolge und Z3-Klasse im Re-Sektor aus der Bahn (wie H430 im Im-Sektor)\n" + "=" * 110)
print("(a) Ortsreihenfolge: V_k = tau^k V0 mit tau = psi g und g n_k = n_k+1 (g, nicht g^-1); der Fluss S(theta) ist ein Automorphismus, der g-Orbit bleibt erhalten:")
th = 2 * dnu; Vk = flow_fields(th, "g")
comm = max(np.abs(Sflow(th) @ g - g @ Sflow(th)).max() for _ in (0,))
print(f"    [S(theta), g] = {comm:.1e} (Fluss vertauscht mit g: aendert die Ortsreihenfolge nicht); [S(theta), PSI] = {np.abs(Sflow(th) @ PSI - PSI @ Sflow(th)).max():.1e}; Orbit g: |tau^k V0 - V_k| = {max(np.abs(np.linalg.matrix_power(tau, k) @ Vk[0] - Vk[k]).max() for k in range(3)):.1e}")
Vr = flow_fields(th, "g^-1")
print(f"    g^-1-Reihenfolge: |tau^k V0 - V_k| = {max(np.abs(np.linalg.matrix_power(tau, k) @ Vr[0] - Vr[k]).max() for k in range(3)):.2e} (Bahn mit g gibt k -> -k nicht her); Bahn mit tau^-1: {max(np.abs(np.linalg.matrix_power(tau.T, k) @ Vr[0] - Vr[k]).max() for k in range(3)):.2e}")
print("(b) Z3-Klasse j: Umbeschriftung der Orte relativ zur Massenordnung (U_m = S(theta) u(2 pi (m + j)/3, n_m)). Der Fluss laesst j offen (S vertauscht mit Z3-Zyklus). Natuerliche Beschriftung der Kette: j = 0 (Start u(2 pi k/3, n_k), H293).")
for jj in range(3):
    La = lage_flow(2, "g", jj)[0]; Lb = lage_flow(1, "g", jj)[0]
    print(f"    j = {jj}: Lage Fluss-literal (kappa 2) {La:+9.4f} ({klass(La)}); Strom-Lesart (kappa 1) {Lb:+9.4f} ({klass(Lb)})")
print("(c) Analogon zu H430: Massenoperator C_X(x) = 1 + (1/sqrt2)(e^{I x} X + inv) auf dem Re-Zustand; leichtester Eigenwert und Fourier-Klasse j_e (T-Eigenwert w^j) fuer die Kopie-Massen amp_k = 1 + sqrt2 cos(Phase) (K = 2/3-Form, wie k660):")
B = np.array([x_ for n in N3 for x_ in (n, np.concatenate([np.zeros(8), n[:8]]))]).T
I6 = B.T @ n17["Imat"] @ B; M6 = {k_: B.T @ v @ B for k_, v in {"g": g, "tau": tau}.items()}
def C6(X_, xx):
    R = math.cos(xx) * np.eye(6) + math.sin(xx) * I6; A = R @ M6[X_]; return np.eye(6) + (A + A.T) / R2
Vk = flow_fields(2 * tree); thk = np.array([phase_of(Vk[k], k) for k in range(3)])
amp = 1 + R2 * np.cos(thk)
print(f"    Re-Baum: Feldphasen phi_k (Grad) = {np.round(deg(thk) % 360, 4)}, Kopie-Massen amp = 1 + sqrt2 cos(phi_k) = {np.round(amp, 5)} (nicht die Fluss-Wurzeln, siehe T1 (e))")
ampsorted = np.sort(np.repeat(amp, 2)); sols = []
for X_ in ("g", "tau"):
    for xx in np.arange(0, 360, 0.5):
        if np.abs(np.sort(np.linalg.eigvalsh(C6(X_, rad(xx)))) - ampsorted).max() < 1e-7:
            w, V = np.linalg.eigh(C6(X_, rad(xx))); o = np.argsort(abs(w)); v = V[:, o[0]]; MX = M6[X_]
            al = deg(math.atan2((I6 @ v) @ (MX @ v), v @ (MX @ v))) % 360; sols.append((X_, xx, int(round(al / 120)) % 3))
print(f"    Spektrum-Loesungen (Variante, x [Grad], j_e): {sols}")
print("    -> Die Phase des Operators ist durch das Spektrum nur bis auf diese Menge bestimmt; wie bei H430 braucht es ein zusaetzliches Kriterium (Elektron/Neutrino-Eigenvektor auf der g-festen Richtung, Vorzeichen S8). Fuer den Re-Sektor liegt kein solches Kriterium im Bestand (H174 ist Aussage ueber den geladenen Sektor).")
# S8-Vorzeichen s (Strom-Vorzeichen) im Re-Zustand: Pruefgleichung wie k552 Teil D
print("(d) Strom-Vorzeichen s = sigma aus der Pruefgleichung (k552 Teil D, Faelle (N), Flavor-i = +I = R(e8)) fuer verschiedene Fluss-Winkel:")
sigtab = {}
for lab, th in (("theta = +pi/6 (Im-Baum, Kontrolle H325: -1)", math.pi / 6), ("theta = +pi/3 (Re-Baum)", math.pi / 3), ("theta = pi/3 - 2x (Re mit Versatz)", math.pi / 3 - 2 * X), ("theta = pi/6 - x (Strom-Lesart)", math.pi / 6 - X), ("theta = -pi/3 (Gegenrichtung)", -math.pi / 3), ("theta = -pi/6", -math.pi / 6)):
    cnt = {}
    for trip in cases(NONCOL):
        U = [Sflow(th) @ u(2 * math.pi * k / 3, trip[k]) for k in range(3)]
        key = str(loes(U, Iop @ np.diag([0.0 if i in KERN else 1.0 for i in range(16)]))); cnt[key] = cnt.get(key, 0) + 1
    sigtab[lab] = cnt; print(f"    {lab:48s}: {cnt}")
print("    (S8 des Bestands: c>0 -> s = %+d; Pruefgleichung am Im-Zustand theta = +pi/6)" % S8[+1][0])

# ================================================================================================= T3
print("\n" + "=" * 110 + "\nT3  s_b (+-1) gegen die gemessenen Winkel; sin delta_CP bezueglich der Zeit-Einheit (c>0 kanonisch, S8 aus dem Im-Fluss)\n" + "=" * 110)
print(f"Basis (k661): (s_b +1, a_Z01): {line(BAS)}\n B2 (k661): (s_b -1, 180 - a_Z01): {line(B2)}")
print("Fluss-Zustand des Re-Sektors (g, kappa, j) -> Lage a -> beide s_b; 'passt' = alle drei Winkel innerhalb 0.01 von den Daten; 'Basis/B2' = Winkel auf 1e-4 gleich der k661-Basis:")
print("  kappa | Beschreibung              | j | Lage a [Grad]  | s_b | a_eff    | passt | Basis | max.Abw.Daten | sin dCP (Zeit-Einheit) | Zeile")
T3rows = {}
for kap, desc in ((2, "Fluss (theta = 2 dnu)"), (1, "Strom-Lesart (theta = dnu)")):
    for jj in range(3):
        a_ = lage_flow(kap, "g", jj)[0]
        for sb in (+1, -1):
            F = ev(sb, aeff(a_, SG), SD); T3rows[(kap, jj, sb)] = F
            szd = "-" if F is None else f"{sinZ(F, +1):+.5f}"
            print(f"  {kap:+d}    | {desc:25s} | {jj} | {a_:+10.4f}     | {sb:+d}  | {aeff(a_, SG):+9.3f} | {str(fits(F)):5s} | {str(same_angles(F, BAS)):5s} | {devD(F):.5f}       | {szd:22s} | {line(F)}")
print("Zusammenfassung T3 (Zahl der passenden s_b je (kappa, j), c>0):")
for kap in (2, 1):
    for jj in range(3):
        ps = [sb for sb in (+1, -1) if fits(T3rows[(kap, jj, sb)])]
        print(f"    kappa = {kap}, j = {jj}: passende s_b = {ps}" + (f"; sin dCP = {[round(sinZ(T3rows[(kap, jj, sb)], +1), 5) for sb in ps]}" if ps else ""))
# Spiegel c < 0 (K auf dem Ladungssektor und Zeit-Einheit) fuer die Strom-Lesart
print("Spiegel c<0 (S8: s = %+d, sign delta_e = %+d), Zeit-Einheit -I: Fluss-Zustand bei theta -> -theta mit Umbeschriftung k -> -k (C-Bild, k552 Teil A): Lage und sin dCP bezueglich Zeit-Einheit (sin * sign c):" % (sg2, sd2))
for kap in (2, 1):
    for jj in range(3):
        a_ = lage_flow(-kap, "g^-1", jj)[0]
        for sb in (+1, -1):
            F = ev(sb, aeff(a_, sg2), sd2)
            if fits(F): print(f"    kappa = {kap} (theta -> -theta, g^-1), j = {jj}, s_b = {sb:+d}: Lage {a_:+.4f}, passt; sin dCP (Zeit-Einheit) = {sinZ(F, -1):+.5f}")
print("Kontrolle C-Bild: Lage(theta, g, j) und Lage(-theta, g^-1, j) in der Spiegel-Beschriftung (a_c<0 gegen a_c>0 mod S8-Verschiebung):")
for kap in (2, 1):
    print(f"    kappa = {kap}: " + "; ".join(f"j = {jj}: {lage_flow(kap, 'g', jj)[0]:+.4f} gegen {lage_flow(-kap, 'g^-1', jj)[0]:+.4f}" for jj in range(3)))

# ================================================================================================= T4
print("\n" + "=" * 110 + "\nT4  Alternativen: theta = -pi/3, voller Winkel gegen Halbwinkel, Reihenfolge g^-1, eigener Fluss / eigene Zeitrichtung\n" + "=" * 110)
print("Je Alternative (Reihenfolge, kappa): Lagen fuer j = 0, 1, 2; passende (j, s_b) mit c>0-Paarung (S8: s = %+d, sign delta_e = %+d) und c<0-Paarung (s = %+d, sign delta_e = %+d), sowie sin dCP bezueglich Zeit-Einheit:" % (SG, SD, sg2, sd2))
print("  Reihenfolge | kappa | Beschreibung                                    | Lagen j=0,1,2 [Grad]            | passend c>0: (j, s_b) -> sin dCP(Zeit)        | passend c<0: (j, s_b) -> sin dCP(Zeit)")
allfit = []
for order in ("g", "g^-1"):
    for kap, desc in ((2, "Fluss +pi/3 (Vorab-Hauptfall)"), (-2, "Gegenrichtung theta = -pi/3"), (1, "Strom-Lesart +"), (-1, "Strom-Lesart -"), (4, "doppelter Winkel (theta = 4 dnu)"), (0.5, "halber Fluss-Winkel (theta = dnu/2)")):
        La = [lage_flow(kap, order, jj)[0] for jj in range(3)]
        pc, pm = [], []
        for jj in range(3):
            for sb in (+1, -1):
                F = ev(sb, aeff(La[jj], SG), SD)
                if fits(F): pc.append(f"({jj},{sb:+d})->{sinZ(F, +1):+.3f}")
                Fm = ev(sb, aeff(La[jj], sg2), sd2)
                if fits(Fm): pm.append(f"({jj},{sb:+d})->{sinZ(Fm, -1):+.3f}")
        allfit.append((order, kap, pc, pm))
        print(f"  {order:11s} | {kap:+5.1f} | {desc:47s} | {La[0]:+8.2f} {La[1]:+8.2f} {La[2]:+8.2f}   | {', '.join(pc) if pc else 'keine':45s} | {', '.join(pm) if pm else 'keine'}")
print("Eigener Fluss des Re-Sektors mit beliebigem Winkelfaktor kappa: Abtastung kappa in [-3, 3] (Schritt 0.05), Reihenfolge g und g^-1, j = 0..2: alle kappa, bei denen irgendein (j, s_b) die Winkel trifft (c>0-Paarung):")
hits = []; hits_t = []
for order in ("g", "g^-1"):
    for kap in np.arange(-3, 3.0001, 0.05):
        if abs(kap) < 1e-9: continue
        for jj in range(3):
            a_ = lage_flow(float(kap), order, jj)[0]
            for sb in (+1, -1):
                F = ev(sb, aeff(a_, SG), SD)
                if fits(F): hits.append((order, round(float(kap), 2), jj, sb))
                if F is not None and devD(F) < 0.003: hits_t.append((order, round(float(kap), 2), jj, sb, round(a_, 3), round(devD(F), 5)))
print(f"    lockeres Kriterium (max.Abw. < 0.01): {len(hits)} Treffer bei {len(set(h[1] for h in hits))} verschiedenen kappa (Beispiele kappa: {sorted(set(h[1] for h in hits))[:6]} ...) (die Daten-Toleranz ist weit: Treffer bilden Fenster in kappa, keine Einzelpunkte).")
print(f"    engeres Kriterium (max.Abw. < 0.003 gegen die Daten): (Reihenfolge, kappa, j, s_b, Lage, Abw.) = {hits_t}")
exact = []
for order in ("g", "g^-1"):
    for kap in (2.0, -2.0, 1.0, -1.0):
        for jj in range(3):
            for sb in (+1, -1):
                F = ev(sb, aeff(lage_flow(kap, order, jj)[0], SG), SD)
                if same_angles(F, BAS): exact.append((order, kap, jj, sb))
print(f"Exakte Registerwinkel (auf 1e-4 gleich der k661-Basis) bei kappa in {{+-2, +-1}}: (Reihenfolge, kappa, j, s_b) = {exact}")
print("Hinweis: Die Z01-Familien {a_Z01 + 120 k} und {180 - a_Z01 + 120 k} entstehen nur bei kappa = +-1 (Strom-Phase = +-delta_nu); der Fluss selbst (kappa = 2) gibt die Lagen -2.27/+117.73/-122.27, die die Registerwinkel nicht exakt treffen.")
print("\nEnde k662.")
print("\nStartwerte fuer die Wolfram-Gegenprobe: x = %.12f, a_Z01 = %.10f Grad, Lage kappa=2 j=0: %.10f Grad, Lage kappa=1 j=0: %.10f Grad" % (X, A0, lage_flow(2, "g", 0)[0], lage_flow(1, "g", 0)[0]))
