"""k689 (H459): Ist der Ausschluss der umgekehrten Reihenfolge g^-1 durch die Bahn robust?  Teile A-D gemaess Vorab_H459.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k689_bahn_spiegel_h459.py > k689_out.txt
Importe (nichts kopiert, exec ohne deren Ausgaben):
  k683 (../klasse_j_ohne_z5_h453/) bis vor Teil B1: W_, Kc, nprime, fields, lagefun, rows_a, fmt_rows, classify_hit, casesN, orient, autom, both, PSI, PSIB, Imat60, u60, n60 (= k660-Namensraum mit build(), n17 = k517), TABA, tj, build_re, g_op, X, z01, D0.
  k688 (../feld_lesart_t2_h458/) bis vor dem Hauptteil: run, dev, A2 (aus k684), P0, km (k525), REG.
Konventionen: "+G": s_Re = +1 im Feld UND Bahnoperator tau_{+G} = psi_{+G} g, psi_{sigma G} = exp((2 pi/3) I_{sigma G}), I_{sigma G} = -2 sigma Gm auf den Richtungen (k517: |I + 2 Gm| = 0).
  tau_{+G} = PSI @ g (= k683/k660), tau_{-G} = PSIB @ g (PSIB = rot(-2 pi/3) = K tau K).  K = Konjugation C = diag(1^8, -1^8) (u(a,n) -> u(-a,n)).
  Bahn-Rest := max_k |tau^k K_0 - K_k| (k = 0,1,2), K_k = 1/2 [W_(k+1), W_(k+2)] die echten Re-Strom-Kopien (k683), delta0 = pi/12.
  Konfiguration c = (s_Re, Reihenfolge, j); (t, eps) aus H454 gehoert zu (g, j = -t) (eps = +1) bzw. (g^-1, j = t) (eps = -1) (tj aus k683).
  K-Abbildung M(s, o, j) = (-s, flip(o), -j mod 3) (H447 T1: K Feld(s, o, j) = Feld(-s, flip o, -j)).
"""
import contextlib, io, math, os, sys, time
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
n683 = load_pre(os.path.join(base, "klasse_j_ohne_z5_h453", "k683_klasse_j_h453.py"), 'print("B1  Bahn', "k683pre")
n688 = load_pre(os.path.join(base, "feld_lesart_t2_h458", "k688_feld_t2_h458.py"), 'print(HDR); print("H458 (k688)', "k688pre")
g_ = lambda k: n683[k]
W_, Kc, nprime, casesN, lagefun, rows_a, fmt_rows, classify_hit = (g_(k) for k in ("W_", "Kc", "nprime", "casesN", "lagefun", "rows_a", "fmt_rows", "classify_hit"))
autom, both, PSI, PSIB, Imat, tj, TABA, D0, X, z01, tN, orient, deg = (g_(k) for k in ("autom", "both", "PSI", "PSIB", "Imat60", "tj", "TABA", "D0", "X", "z01", "tN", "orient", "deg"))
n60 = n683["n60"]; n17 = n60["n17"]; Gm = n17["Gm"]; build_im = n60["build"]
run, dev, A2, P0, km, REG = (n688[k] for k in ("run", "dev", "A2", "P0", "km", "REG"))
n684 = n688["n684"]
np.set_printoptions(linewidth=200, suppress=True, precision=6, legacy="1.25")
PI = math.pi; HDR = "=" * 150
Cm = np.diag([1.0] * 8 + [-1.0] * 8)                       # Konjugation K (antilinear: u(a, n) -> u(-a, n))
dirs_idx = [i for i in range(16) if i not in (0, 8)]
Pdir = np.diag([0.0 if i in (0, 8) else 1.0 for i in range(16)])
def g_for(trip):
    n8 = [x[:8] for x in trip]; return both(autom((n8[0], n8[1], n8[2]), (n8[1], n8[2], n8[0])))
def flip(o): return "g^-1" if o == "g" else "g"
def Mmap(c): s, o, j = c; return (-s, flip(o), (-j) % 3)
def Kfields(sRe, order, j, trip, d0=D0): return W_(d0, trip, sRe, order, j)
def orbit_rest(K, tau, kk=(0, 1, 2), sgn=+1):
    """max_k |tau^(sgn k) K_0 - K_(sgn k mod 3)|"""
    M = np.linalg.matrix_power(tau, 1)
    r = 0.0
    for k in kk:
        P = np.linalg.matrix_power(tau if sgn > 0 else tau.T, k)
        r = max(r, float(np.abs(P @ K[0] - K[(sgn * k) % 3]).max()))
    return r
def psi_of(sigma):          # aus G gebaut: exp((2 pi/3) I_{sigma G}) = cos + sin I (I^2 = -1 auf den Richtungen), Kern fest
    I_s = -2.0 * sigma * (Pdir @ Gm @ Pdir)
    return (np.eye(16) - Pdir) + math.cos(2 * PI / 3) * Pdir + math.sin(2 * PI / 3) * I_s
CONF = [(s, o, j) for s in (+1, -1) for o in ("g", "g^-1") for j in range(3)]
def teps(o, j): return ((-j) % 3, +1) if o == "g" else (j % 3, -1)

print(HDR); print("H459 (k689)  Ist der Ausschluss der umgekehrten Reihenfolge g^-1 durch die Bahn robust?  Teile A-D gemaess Vorab_H459.md (ohne Urteil)"); print(HDR)
print(f"x = phi = {X:.10f} rad = {deg(X):.5f} Grad; Z01(phi) = {z01(X):.6f} Grad; Re-Feldphase delta0 = pi/12, Richtungen tN = (e1,e2,e4); (N)-Tripel {len(casesN)}; Importzeit {time.time() - t_start:.0f} s.")
print("Konventionen: siehe Kopf der Datei (tau_{+G} = PSI g, tau_{-G} = PSIB g = K tau K; Konfiguration c = (s_Re, Reihenfolge, j); K-Abbildung M(s,o,j) = (-s, flip o, -j)).")

# ========================================================================================= C0 (zuerst, weil A den Operator braucht)
print("\n" + HDR + "\nC0  Wie wird der Bahnoperator tau gebaut? (zuerst, A und C benutzen es)\n" + HDR)
Ireg = Pdir @ Imat @ Pdir
print(f"C0.1 I = -2 Gm auf den Richtungen (k517): |I + 2 Gm| = {np.abs((Imat + 2 * Gm)[np.ix_(dirs_idx, dirs_idx)]).max():.1e}; |I - 2 Gm| = {np.abs((Imat - 2 * Gm)[np.ix_(dirs_idx, dirs_idx)]).max():.1e}; I^2 = -1 auf den Richtungen: {np.abs((Pdir @ Imat @ Imat @ Pdir) + Pdir).max():.1e}")
print(f"C0.2 psi_{{+G}} := exp((2pi/3) I_{{+G}}) aus Gm gebaut: |psi_{{+G}} - PSI| = {np.abs(psi_of(+1) - PSI).max():.1e}; psi_{{-G}} (G -> -G): |psi_{{-G}} - PSIB| = {np.abs(psi_of(-1) - PSIB).max():.1e}; PSIB = K PSI K: {np.abs(Cm @ PSI @ Cm - PSIB).max():.1e}")
print(f"     Beide nur durch das Vorzeichen von G verschieden; die Drehung +2 pi/3 (nicht -2 pi/3) als Faktor des Operators ist H300 (tau = psi g), nicht aus G hergeleitet.")
gN = g_for(tN)
print(f"C0.3 g = both(autom(n_k -> n_(k+1))) (k683 g_op, k660 build): |g(k683) - g_for(tN)| = {np.abs(g_('g_op') - gN).max():.1e}; g n'_k = n'_(k+1): {all(np.allclose(gN @ nprime(tN)[k], nprime(tN)[(k + 1) % 3]) for k in range(3))}; g^3 = 1: {np.allclose(np.linalg.matrix_power(gN, 3), np.eye(16))}; [g, psi] = 0: {np.abs(gN @ PSI - PSI @ gN).max():.1e}; K g K = g: {np.abs(Cm @ gN @ Cm - gN).max():.1e}")
cim = build_im(tN, 15.0)
print(f"C0.4 Im-Sektor (k660 build(tN, 15 Grad)): g_Im = g_Re: {np.abs(cim['g'] - gN).max():.1e}; tau_Im = tau_Re (PSI g): {np.abs(cim['ops']['tau'] - PSI @ gN).max():.1e}; Objekt PSI identisch (k660 gegen k683): {g_('PSI') is n60['PSI']}; Im-Bahn U_k = tau^k U_0: {max(np.abs(np.linalg.matrix_power(cim['ops']['tau'], k) @ cim['U'][0] - cim['U'][k]).max() for k in range(3)):.1e}")
tau_p, tau_m = PSI @ gN, PSIB @ gN
print(f"C0.5 tau^3 = 1: {np.allclose(np.linalg.matrix_power(tau_p, 3), np.eye(16))}, {np.allclose(np.linalg.matrix_power(tau_m, 3), np.eye(16))}; K tau_{{+G}} K = tau_{{-G}}: {np.abs(Cm @ tau_p @ Cm - tau_m).max():.1e}")
print(f"     In den Bahnoperator geht s_Re (das Vorzeichen der Zeitrichtung im Feld) NICHT ein: tau_{{+-G}} haengt nur von Gm (Vorzeichen in psi) und der Richtungsfolge g ab; s_Re steckt nur in den Feldern W_k (Phase -s_Re delta).")

# ========================================================================================= A
print("\n" + HDR + "\nA  Bahn-Rest fuer Reihenfolge g und g^-1, alle t (j = 0,1,2), s_Re = +-1; Operator tau_{+G} (PSI g) und tau_{-G} (PSIB g)\n" + HDR)
print("A1  Kanonisch (e1,e2,e4), delta0 = pi/12.  Spalten: s_Re | Reihenfolge | j | (t, eps) | Rest mit tau_{+G} | Rest mit tau_{-G}")
KS = {c: n683["Kc"](Kfields(*c, tN)) for c in CONF}
tabA = {}
for c in CONF:
    s, o, j = c; rp = orbit_rest(KS[c], tau_p); rm = orbit_rest(KS[c], tau_m); tabA[c] = (rp, rm)
    print(f"    {s:+d} | {o:4s} | {j} | t = {teps(o, j)[0]}, eps = {teps(o, j)[1]:+d} | {rp:.2e} | {rm:.2e}")
dec = lambda r: r < 1e-9
print("A2  Abhaengigkeit von s_Re (feste Reihenfolge, j, Operator): Bahn-Entscheidung (Rest < 1e-9) bei s_Re = +1 und -1 gleich in "
      f"{sum(dec(tabA[(1, o, j)][i]) == dec(tabA[(-1, o, j)][i]) for o in ('g', 'g^-1') for j in range(3) for i in (0, 1))} von 12 Faellen; "
      f"max Abweichung der bestandenen Reste {max(abs(tabA[(1, o, j)][i] - tabA[(-1, o, j)][i]) for o in ('g', 'g^-1') for j in range(3) for i in (0, 1) if dec(tabA[(1, o, j)][i])):.1e}; "
      "die Reste der durchgefallenen Faelle (1,50 oder 1,73) unterscheiden sich je j (beobachtet: 1,50/1,73 zwischen j = 1 und j = 2 vertauscht), die Entscheidung nicht. Die Bahn sieht s_Re nicht.")
print("A3  Die vier Paarungen (Reihenfolge x Operator), alle j und beide s_Re: kleinster / groesster Rest")
for o in ("g", "g^-1"):
    for nm, i in (("tau_{+G}", 0), ("tau_{-G}", 1)):
        v = [tabA[(s, o, j)][i] for s in (1, -1) for j in range(3)]
        print(f"    Reihenfolge {o:4s} mit {nm}: min {min(v):.2e}, max {max(v):.2e}  -> Bahn {'ja' if max(v) < 1e-9 else ('nein' if min(v) > 1e-3 else 'gemischt')}")
print("A4  Exponent umgekehrt (tau^-k K_0 = K_(-k)) statt tau^k K_0 = K_k, g^-1 mit tau_{+G}/tau_{-G}, g mit tau_{+G}/tau_{-G} (s_Re = +1, j = 0,1,2): max Rest")
for o in ("g", "g^-1"):
    for nm, tau in (("tau_{+G}", tau_p), ("tau_{-G}", tau_m)):
        print(f"    {o:4s} {nm}: tau^k K_0 = K_k: {max(orbit_rest(KS[(1, o, j)], tau) for j in range(3)):.2e}; tau^-k K_0 = K_(-k): {max(orbit_rest(KS[(1, o, j)], tau, sgn=-1) for j in range(3)):.2e}")
print("A5  Alle (N)-Tripel (1344), delta0 = pi/12 und 0.3, 12 Konfigurationen (s_Re, Reihenfolge, j) x Operator tau_{+-G} (g aus dem eigenen Tripel gebaut): Rest-Verteilung je (Reihenfolge, Operator)")
t0 = time.time(); R5 = {(o, nm): [] for o in ("g", "g^-1") for nm in ("+G", "-G")}
for trip in casesN:
    gt = g_for(trip); tp, tm = PSI @ gt, PSIB @ gt
    for d0 in (D0, 0.3):
        for c in CONF:
            s, o, j = c
            K = Kc(W_(d0, trip, s, o, j))
            R5[(o, "+G")].append(orbit_rest(K, tp)); R5[(o, "-G")].append(orbit_rest(K, tm))
for k, v in R5.items():
    v = np.array(v); print(f"    Reihenfolge {k[0]:4s} mit tau_{{{k[1]}}}: {len(v)} Zeilen, min {v.min():.2e}, max {v.max():.2e}; Anteil Rest < 1e-9: {np.mean(v < 1e-9):.4f}; Anteil Rest >= 1: {np.mean(v >= 1.0):.4f}")
print("A6  Sechs (t, eps) wie H454 Teil C1 (s_Re = +1, tau_{+G}) und deren G-Spiegel (s_Re = -1, tau_{-G}, gleiche (t, eps)):")
Rpm = {}
for eps in (+1, -1):
    for t in range(3):
        o, j = tj(t, eps); rp = tabA[(1, o, j)][0]; rm = tabA[(-1, o, j)][1]; Rpm[(t, eps)] = (rp, rm)
        print(f"    t = {t}, eps = {eps:+d} ({o}, j = {j}): +G (s_Re = +1, tau_{{+G}}) Rest {rp:.2e} -> {'Bahn' if rp < 1e-9 else 'keine Bahn'}; -G (s_Re = -1, tau_{{-G}}) Rest {rm:.2e} -> {'Bahn' if rm < 1e-9 else 'keine Bahn'}")
a_pass_p = [k for k, v in Rpm.items() if v[0] < 1e-9]; a_pass_m = [k for k, v in Rpm.items() if v[1] < 1e-9]
print(f"    Bahn laesst zu: mit +G {a_pass_p} (alle eps = +1: {all(k[1] == 1 for k in a_pass_p)}); mit -G {a_pass_m} (alle eps = -1: {all(k[1] == -1 for k in a_pass_m)})")
print("A7  Gemischte Lesarten (nur zur Einordnung): s_Re = -1 mit tau_{+G} (Operator nicht umgebaut) und s_Re = +1 mit tau_{-G}:")
for nm, s, i in (("s_Re = -1, tau_{+G}", -1, 0), ("s_Re = +1, tau_{-G}", +1, 1)):
    print(f"    {nm}: Reihenfolge g: max Rest {max(tabA[(s, 'g', j)][i] for j in range(3)):.2e}; Reihenfolge g^-1: min Rest {min(tabA[(s, 'g^-1', j)][i] for j in range(3)):.2e}")
K1_p = max(tabA[(1, "g", j)][0] for j in range(3)) < 1e-12 and min(R5[("g^-1", "+G")]) >= 1.0 - 1e-9 and max(R5[("g", "+G")]) < 1e-12
K1_m = max(tabA[(-1, "g^-1", j)][1] for j in range(3)) < 1e-12 and min(R5[("g", "-G")]) >= 1.0 - 1e-9 and max(R5[("g^-1", "-G")]) < 1e-12
print(f"    (kanonisch: +G: g exakt 0 (<1e-12), g^-1 >= 1 in allen {len(R5[('g^-1', '+G')])} Zeilen: {K1_p}; -G: umgekehrt: {K1_m})")

# ========================================================================================= B
print("\n" + HDR + "\nB  Ist (t, eps, s_b) = (2, -, -1) das Bild von (0, +, +1) unter K o (G -> -G) o (j -> -j)?\n" + HDR)
print("B1  Identitaet H447 T1: C . Feld(s, o, j) = Feld(-s, flip o, -j mod 3) und C . Strom = Strom, 12 Konfigurationen x 1344 Tripel x 2 delta0 (Rest max), sowie C PSI C = PSIB, C g C = g:")
r_f = r_k = 0.0
for trip in casesN:
    for d0 in (D0, 0.3):
        for c in CONF:
            Wa = W_(d0, trip, *c); Wb = W_(d0, trip, *Mmap(c))
            r_f = max(r_f, max(float(np.abs(Cm @ Wa[k] - Wb[k]).max()) for k in range(3)))
            Ka, Kb = Kc(Wa), Kc(Wb); r_k = max(r_k, max(float(np.abs(Cm @ Ka[k] - Kb[k]).max()) for k in range(3)))
print(f"    max |C W_k(c) - W_k(M c)| = {r_f:.1e}; max |C K_k(c) - K_k(M c)| = {r_k:.1e}; |C PSI C - PSIB| = {np.abs(Cm @ PSI @ Cm - PSIB).max():.1e}")
print("    Folge: Bahn-Rest(c; tau_{+G}) = Bahn-Rest(M c; tau_{-G}) exakt: max Abweichung ueber 12 Konfigurationen " +
      f"{max(abs(tabA[c][0] - tabA[Mmap(c)][1]) for c in CONF):.1e}")
print("B2  Lage a(phi) (Ebene S) und s_b fuer die 12 Konfigurationen (kanonisch, delta0 = pi/12), K-Bild M(c):")
print("    c = (s_Re, o, j) | (t, eps) | a(phi) [Grad] | a - Z01 | Z01 exakt | Klasse (rows_a, sIm = +1) | M(c) | a(M c) | Klasse(M c)")
LAGE, KLS = {}, {}
for c in CONF:
    fS = lagefun("S", D0, c[0], c[1], c[2], tN); a = fS(X); LAGE[c] = a; rows = rows_a(a, +1)
    KLS[c] = "; ".join(f"s_b {r[0]:+d} {r[1]}" for r in rows) if rows else "keiner"
for c in CONF:
    m = Mmap(c); print(f"    {str(c):18s} | t={teps(c[1], c[2])[0]},eps={teps(c[1], c[2])[1]:+d} | {LAGE[c]:+11.6f} | {((LAGE[c] - z01(X) + 180) % 360) - 180:+9.4f} | {str(abs(((LAGE[c] - z01(X) + 180) % 360) - 180) < 1e-6):5s} | {KLS[c]:34s} | {str(m):18s} | {LAGE[m]:+11.6f} | {KLS[m]}")
c0, cm = (1, "g", 0), (1, "g^-1", 2)
print(f"B3  Quelle Z01: c0 = {c0} = (t = 0, eps = +); gespiegelte Loesung: cm = {cm} = (t = 2, eps = -) (H458: Lage -148,87 Grad = Z09, s_b = -1).")
print(f"    M(c0) = {Mmap(c0)} (a = {LAGE[Mmap(c0)]:+.6f}, {KLS[Mmap(c0)]}); M(cm) = {Mmap(cm)} (a = {LAGE[Mmap(cm)]:+.6f}, {KLS[Mmap(cm)]}).")
print(f"    Ist M(c0) = cm? {Mmap(c0) == cm}.  Ist cm = M(c) fuer c = {Mmap(cm)} (j = 1, s_Re = -1)? {Mmap(Mmap(cm)) == cm}; Feld-Rest |C W(c) - W(cm)| = {max(float(np.abs(Cm @ a_ - b_).max()) for a_, b_ in zip(W_(D0, tN, *Mmap(cm)), W_(D0, tN, *cm))):.1e}")
dz_img = ((LAGE[Mmap(c0)] - LAGE[c0] + 180) % 360) - 180; dz_m = ((LAGE[cm] + LAGE[c0] + 180 + 180) % 360) - 180
print(f"    Lage: a(M c0) - a(c0) = {dz_img:+.2e} Grad (K-Bild von Z01 liegt auf Z01); Spiegelrelation a(cm) = -180 - a(c0): Rest {((LAGE[cm] - (-180 - LAGE[c0]) + 180) % 360) - 180:+.2e} Grad.")
def obs(a, sb):
    o = km.full_model(dict(P0, a0=-float(a)), s=1, sb=sb, edge=0); return o
def sbof(c): rs = rows_a(LAGE[c], +1); return rs[0][0] if rs else None
oZ = obs(LAGE[c0], sbof(c0)); oK = obs(LAGE[Mmap(c0)], sbof(Mmap(c0))); oM = obs(LAGE[cm], sbof(cm)); oKm = obs(LAGE[Mmap(cm)], sbof(Mmap(cm)))
print("    Observable (Registerpunkt, k525-Modell, s_b aus rows_a): Konfiguration | s_b | sin2 th12 | sin2 th13 | sin2 th23 | delta_CP [Grad]")
for nm, o, sb in (("Z01 = c0", oZ, sbof(c0)), ("K-Bild M(c0)", oK, sbof(Mmap(c0))), ("gespiegelt cm = (2,-)", oM, sbof(cm)), ("M(cm) = (-,g,1)", oKm, sbof(Mmap(cm)))):
    print(f"      {nm:24s} | {sb:+d} | {o['s12']:.7f} | {o['s13']:.7f} | {o['s23']:.7f} | {o['dcp']:9.4f}")
print(f"    Rest K-Bild gegen Z01 (Winkel, delta_CP): {max(abs(oK[k] - oZ[k]) for k in ('s12', 's13', 's23', 'dcp')):.1e}; Rest gespiegelt gegen K-Bild von Z01: Winkel {max(abs(oM[k] - oK[k]) for k in ('s12', 's13', 's23')):.1e}, delta_CP {abs(oM['dcp'] - oK['dcp']):.4f} Grad.")
print(f"    Spiegelung delta -> 360 - delta: gespiegelt gegen Z01: Winkel {max(abs(oM[k] - oZ[k]) for k in ('s12', 's13', 's23')):.1e}, |delta_m - (360 - delta_Z01)| = {abs(oM['dcp'] - (360 - oZ['dcp'])):.1e} Grad")
K2_wort = max(abs(oM[k] - oK[k]) for k in ('s12', 's13', 's23', 'dcp')) < 1e-12
print(f"    K2 wortgemaess (Rest < 1e-12): gespiegelte Loesung = K-Bild von Z01 (c0)?  {K2_wort}   (Rest delta_CP {abs(oM['dcp'] - oK['dcp']):.2f} Grad)")
print(f"    exakt gilt dagegen (Feld-Rest 1e-15, Lage und Observable gleich): gespiegelte Loesung cm = K-Bild der -G-Konfiguration {Mmap(cm)} (Klasse {cls_m if (cls_m := ('Partner' if 'Partner' in KLS[Mmap(cm)] else '-')) else ''}), nicht von Z01.")
print("B4  Klassen der 12 Konfigurationen und K-Bahnen (M ist Involution): Basis = Z01-Lage mit s_b = +1, Partner = Spiegel-Lage mit s_b = -1 (rows_a)")
cls = {c: ("Basis" if "Basis" in KLS[c] else ("Partner" if "Partner" in KLS[c] else "-")) for c in CONF}
orbits = sorted({tuple(sorted([c, Mmap(c)])) for c in CONF})
for ob in orbits: print(f"    K-Bahn {ob[0]} <-> {ob[1]}: Klassen {cls[ob[0]]}, {cls[ob[1]]}; Lagen {LAGE[ob[0]]:+.4f}, {LAGE[ob[1]]:+.4f}")
print(f"    Basis-Konfigurationen: {[c for c in CONF if cls[c] == 'Basis']}; Partner: {[c for c in CONF if cls[c] == 'Partner']}; M bildet Basis auf Basis und Partner auf Partner ab: {all(cls[Mmap(c)] == cls[c] for c in CONF)}")
bp = [c for c in CONF if cls[c] == "Partner"]
print(f"    Bahn (A): Partner-Konfigurationen mit tau_{{+G}} / tau_{{-G}}: " + "; ".join(f"{c}: {tabA[c][0]:.2e} / {tabA[c][1]:.2e}" for c in bp))

# ========================================================================================= C
print("\n" + HDR + "\nC  Was geht in den Bahnoperator des Re-Sektors ein? (Zusammenfassung der Rechnung C0 und A)\n" + HDR)
print("C1  Aufbau: tau_Re = PSI g_Re mit demselben Code und denselben Objekten wie im Im-Sektor (k660 build): g = both(autom(n_k -> n_(k+1))) aus dem Richtungstripel, PSI = rot(2 pi/3) aus k517 (C0.3, C0.4: Differenz 0). Es wird nichts aus dem Im-Sektor uebertragen (kein H455-Transport, kein Winkelabbild); beide Sektoren benutzen dieselbe Matrix.")
print("C2  Eingang G: psi_{sigma G} = exp((2 pi/3) I_{sigma G}) mit I = -2 Gm (k517, auf den Richtungen exakt, C0.1/C0.2). Nur das Vorzeichen von G wechselt zwischen PSI und PSIB; K tau_{+G} K = tau_{-G} (C0.5). Das ist abgeleitet (Rechnung), soweit man tau = psi g (H300) hat.")
print("C3  Was ausser dem Vorzeichen von G eintritt (aus A und C0, keine Rechnung zusaetzlich):")
print("     (a) Das Vorzeichen s_Re der Zeitrichtung im Feld geht NICHT in tau ein und aendert die Bahn-Entscheidung nicht (A2, A7): Die Bahn unterscheidet g und g^-1 nur ueber das Vorzeichen von G in psi (A3). Ein 'nur-Zeit-umgekehrt'-Re-Sektor (s_Re = -1, tau_{+G}) hat dieselbe Bahn wie +G (A7).")
print("     (b) 'Mit -G' heisst deshalb nur dann 'umgekehrt', wenn der Operator mit umgebaut wird (psi_{-G}); K1 gilt in dieser Lesart (A3, A5, A6), nicht mit s_Re allein (A7).")
print("     (c) Die Bahn-Bedingung selbst (tau^k K_0 = K_k) und die Reihenfolge-Familie fields(order) (Phasenvorschub +-2 pi/3 je Kopie k) sind die Re-Analoga der Im-Kette U_k = psi^k U_0 (k682 A1, k683 N1/N2, H263/H264): Gesetzt bleibt, dass die Re-Felder dem Muster des Im-Sektors folgen; der Ausschluss besagt dann genau: 'der Vorschub der Re-Felder laeuft in Richtung von psi_{+G}'. Mit -G in psi wuerde g^-1 passen und g ausfallen (A3).")
print("     (d) Die Zaehlrichtung des Exponenten ist keine zusaetzliche Wahl: tau^3 = 1, daher gleichwertig tau^k K_0 = K_k und tau^-k K_0 = K_(-k) (A4: gleiche Entscheidung in allen vier Paarungen).")
print("     (e) Die Drehung +2 pi/3 als Faktor von psi (statt -2 pi/3) ist H300 (tau = psi g, am Im-Sektor gefunden); nach meiner Einordnung (Urteil, keine Rechnung) ist das dieselbe Festlegung wie 'Vorschub +2 pi/3 je Kopie in Richtung g' und folgt nicht allein aus dem Vorzeichen von G (C0.2).")
print("     (f) Nicht von der Wahl abhaengig: Richtungstripel (alle 1344 (N)-Tripel, A5), Klasse j (A1: alle j gleich), delta0 (pi/12 und 0.3, A5), Kopien-Index t (alle drei bei fester Reihenfolge).")

# ========================================================================================= D
print("\n" + HDR + "\nD  Kontrolle: H454 Teil C (Bahnreste) und H458-Tabelle reproduzieren\n" + HDR)
import re
txt = open(os.path.join(base, "z5_zuordnung_h454", "k684_out.txt")).read()
ref = [float(m.group(1)) for m in re.finditer(r"Orbit-Rest ([0-9.e+-]+) ->", txt)]
mine = [Rpm[(t, e)][0] for e in (+1, -1) for t in range(3)]
print(f"D1  H454 C1 (k684_out.txt): Orbit-Reste {ref}; hier (s_Re = +1, tau_{{+G}}): {[float(f'{x:.2e}') for x in mine]}")
print(f"    gleiche Bahn-Entscheidung: {[(a < 1e-9) == (b < 1e-9) for a, b in zip(mine, ref)]}; grosse Reste (>= 1) gleich bis {max(abs(a - b) for a, b in zip(mine, ref) if b > 1):.1e}; Bahn-Zaehlung nach H454: {sum(a < 1e-9 for a in mine)} von 6 (nur eps = +1) wie H454")
print(f"    k684 BAHN (aus dem Namensraum): {[bool(n684['BAHN'][(t, e)]) for e in (+1, -1) for t in range(3)]}")
v = A2[(0, 1)]; ctl = run(v["a0"], v["edge"], 1, 1); std = km.full_model(P0)
print(f"D2  H458 K1: t = 0, eps = +1, s = +1, s_b = +1: |Maschine - k525-Standard| = {max(abs(ctl[k] - std[k]) for k in ('s12', 's13', 's23', 'dcp')):.1e} (H458: 8,5e-14); Lage a = {(-v['a0'] - v['edge'] * n688['Xdeg'] / 2 + 180) % 360 - 180:+.4f}")
print("D3  H458-Tabelle t = 2 (s = +1): eps, s_b | sin2 th12 | sin2 th13 | sin2 th23 | dCP | z12 | z13 | chi2_2 | max|z12,z13|")
for eps in (+1, -1):
    w = A2[(2, eps)]
    for sb in (+1, -1):
        o = run(w["a0"], w["edge"], 1, sb)
        print(f"    eps {eps:+d}, s_b {sb:+d}: {o['s12']:.5f} | {o['s13']:.5f} | {o['s23']:.5f} | {o['dcp']:.1f} | {o['z12']:+.2f} | {o['z13']:+.2f} | {o['c2']:.2f} | {o['g']:.2f}")
print("    (H458: eps = +1: >= 7,5 sigma, theta13 bei s_b = +1 -7,47; eps = -1, s_b = -1: chi2_2 1,49, delta_CP 258,5 Grad.)")
oo = run(A2[(2, -1)]["a0"], A2[(2, -1)]["edge"], 1, -1)
print(f"    Spiegel-Kontrolle (H458): (t, eps, s_b) = (2, -1, -1) gegen (0, +1, +1): Winkel-Abweichung {max(abs(oo[k] - ctl[k]) for k in ('s12', 's13', 's23')):.1e}, |delta_CP + delta_CP' - 360| = {abs(oo['dcp'] + ctl['dcp'] - 360):.1e}")
print(f"Gesamtrechenzeit {time.time() - t_start:.0f} s.\nEnde k689.")
