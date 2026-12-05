"""k691 (H461): Legt die gemeinsame Hand +G die relative Orientierung sigma_rel = sigma_Re * sigma_Im fest?  Teile A-D gemaess Vorab_H461.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k691_hand_g_orientierung_h461.py > k691_out.txt
Importe (nichts kopiert, exec der Definitionen ohne deren Ausgaben):
  k690 (../psi_drehrichtung_h460/) bis vor dem Hauptteil: n17 (k517: u, rot, Imat, Gm, mul, cross, currents, resid_Y, loes, EDGES), PSI, PSIB, g_for, tau_ab, orbit, H293, U0_of, TRIPS, tN, gN, autom, both;
  k689 (../bahn_spiegel_h459/): W_, Kc, orbit_rest, CONF, Kfields; k664 (../chirale_kopplung_h434/) bis vor dem Hauptteil: G, L8, R8, Ure, fields_dc, rows, X, CASES-Bausteine.
Begriffe (Zusatz zu Vorab H461):
  Ein Sektor ist eine Menge {u(phi_m, n_m)} auf den drei Richtungen n_m des Tripels (physikalisch, ohne Etikett).  Drehsinn eps = +-1: phi_m = eps*2 pi m/3 + c.
  Im(eps_I): phi_m = eps_I 2 pi m/3 - delta  (H293 fuer eps_I = +1; tau_{a,b}-Bahn, sigma_Im = eps_I, H460).
  Re(eps_R, j, s): phi_m = 2 pi (eps_R m + j)/3 - s*delta0  (= W_(delta0, trip, s, order, j) mit order g <-> eps_R = +1, g^-1 <-> -1; sigma_Re = eps_R, H459).
  sigma_rel = eps_R * eps_I.  Vier Einzelorientierungen: sigma_rel = +1: (+,+), (-,-); sigma_rel = -1: (+,-), (-,+).
  Kopplung nach Richtung: Paarung R_m mit I_m (gleiche Richtung n_m); nach Etikett: Paarung nach Listenindex (gleich, solange beide Sektoren dieselbe Etikett-Richtung-Abbildung tragen).
"""
import contextlib, io, itertools, math, os, re, time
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
n690 = load_pre(os.path.join(base, "psi_drehrichtung_h460", "k690_psi_drehrichtung_h460.py"), 'print(HDR); print("H460 (k690)', "k690pre")
n689 = n690["n689"]; n17 = n690["n17"]
n664 = load_pre(os.path.join(base, "chirale_kopplung_h434", "k664_chirale_kopplung_h434.py"), 'print("=" * 128); print("H434 (k664)', "k664pre")
u, rot, Gm, mul, cross, currents, resid_Y, loes, EDGES = (n17[k] for k in ("u", "rot", "Gm", "mul", "cross", "currents", "resid_Y", "loes", "EDGES"))
PSI, PSIB, g_for, tau_ab, orbit, H293, U0_of, mx, TRIPS, tN, gN = (n690[k] for k in ("PSI", "PSIB", "g_for", "tau_ab", "orbit", "H293", "U0_of", "mx", "TRIPS", "tN", "gN"))
autom, both, aut_defect = n690["autom"], n690["both"], n690["aut_defect"]
W_, Kc, orbit_rest, CONF = n689["W_"], n689["Kc"], n689["orbit_rest"], n689["CONF"]
G16, L8, R8, Cm = n664["G"], n664["L8"], n664["R8"], n664["Cm"]
np.set_printoptions(linewidth=200, suppress=True, precision=6, legacy="1.25")
PI = math.pi; HDR = "=" * 150; DI = PI / 12; deg = np.degrees; R2 = math.sqrt(2.0)
OP = {"G": G16, "L(e8)": L8, "R(e8)": R8}
# komplexe Struktur wie k664 T3 (I = Phase e^{I pi/2} auf den Richtungen, e8-Drehung auf dem Kern), hermitesch <a,b> = a.b + i (I a).b
Imx = rot(PI / 2); Imx[0, 0] = Imx[8, 8] = 0.0; Imx[8, 0] = 1.0; Imx[0, 8] = -1.0
def herm(a, b): return complex(a @ b, (Imx @ a) @ b)
def Wsum(R, I, Op): return sum(herm(a, Op @ b) for a, b in zip(R, I))
def Im_f(eps, delta, trip): return [u(eps * 2 * PI * m / 3 - delta, trip[m]) for m in range(3)]
def Re_f(eps, j, s, d0, trip): return [u(2 * PI * (eps * m + j) / 3 - s * d0, trip[m]) for m in range(3)]
def order_of(eps): return "g" if eps > 0 else "g^-1"
COMB = [(+1, +1), (-1, -1), (+1, -1), (-1, +1)]            # (eps_R, eps_I); sigma_rel = Produkt
def srel(c): return c[0] * c[1]
def dirs_of(U): return [np.argmax(np.abs(f)) for f in U]
sedmul = mul
def kern_dir(P): return complex(P[0], P[8]), np.delete(P, [0, 8])
def pm(x): return f"{x:+d}"

print(HDR); print("H461 (k691)  Legt die gemeinsame Hand +G die relative Orientierung sigma_rel = sigma_Re*sigma_Im fest?  Teile A-D gemaess Vorab_H461.md (ohne Urteil)"); print(HDR)
print(f"Importzeit {time.time() - t_start:.0f} s; (N)-Tripel {len(TRIPS)}; kanonisch (e1,e2,e4); delta_Baum = pi/12.")
print("Bezeichnung: eps = Drehsinn der Phase um das Tripel (Im: H293 = +1; Re: Reihenfolge g = +1, g^-1 = -1); sigma_rel = eps_R*eps_I; Einzelorientierungen (eps_R, eps_I): sigma_rel = +1: (+,+), (-,-); -1: (+,-), (-,+).")

# ====================================================================================================================== Z  Aufbau-Kontrollen
print("\n" + HDR + "\nZ  Aufbau: Sektorfelder gegen die Bestandsfelder (W_ aus k682/k689, H293, tau_{a,b}-Bahn aus k690)\n" + HDR)
r_re = r_im = r_im2 = 0.0
for t in TRIPS:
    g = g_for(t)
    for d in (DI, 0.3):
        for s in (1, -1):
            for e in (1, -1):
                for j in range(3):
                    Wb = W_(d, t, s, order_of(e), j); Rf = Re_f(e, j, s, d, t)
                    r_re = max(r_re, max(mx(Wb[m], Rf[m]) for m in range(3)))
        Hf = H293(d, t); If = Im_f(+1, d, t); r_im = max(r_im, max(mx(Hf[m], If[m]) for m in range(3)))
        Fm = orbit(tau_ab(1, -1, g), U0_of(d, t)); Im1 = Im_f(-1, d, t)
        r_im2 = max(r_im2, max(mx(Fm[k], Im1[(-k) % 3]) for k in range(3)))
print(f"Z1  Re_f(eps, j, s) = W_(delta0, trip, s, Reihenfolge, j): max Rest ueber 1344 Tripel x 2 delta0 x s x eps x j: {r_re:.1e}")
print(f"Z2  Im_f(+1) = H293-Felder: {r_im:.1e}; Im_f(-1) = Menge tau_(+-)^k U_0 (Richtung n_(-k), Phase 2 pi k/3 - delta, H460): {r_im2:.1e}")
print("Z3  Folge: sigma = +1 (H460 Vertreter tau = psi g): Phase +2 pi m/3 an n_m; sigma = -1 (tau = psi g^-1): Phase -2 pi m/3 an n_m. Der Drehsinn eps ist die Invariante von H460.")

# ====================================================================================================================== A  Kandidatenwerte
print("\n" + HDR + "\nA  Wert je Kandidat bei sigma_rel = +1 / -1 (je beide Einzelorientierungen); alle 1344 (N)-Tripel x delta in {pi/12, 0,3} x Re-Klasse j x Re-Zeitvorzeichen s_Re\n" + HDR)

# ---- G2: W
print("G2  Kopplungsterm W = sum_m <R_m, Op I_m> (Paarung nach Richtung = nach Etikett, gleiche Abbildung), Op in {G, L(e8), R(e8)}")
print("    kanonisch (e1,e2,e4), delta = d0 = pi/12, s_Re = +1, j = 0:")
for c in COMB:
    R = Re_f(c[0], 0, +1, DI, tN); I = Im_f(c[1], DI, tN)
    print(f"      (eps_R, eps_I) = ({pm(c[0])},{pm(c[1])}) sigma_rel {pm(srel(c))}: " + "; ".join(f"W[{k}] = {Wsum(R, I, o):+.6f} ({abs(Wsum(R, I, o)):.6f})" for k, o in OP.items()))
agg = {+1: {k: [] for k in OP}, -1: {k: [] for k in OP}}
for t in TRIPS:
    for d in (DI, 0.3):
        for s in (1, -1):
            for j in range(3):
                for c in COMB:
                    R = Re_f(c[0], j, s, d, t); I = Im_f(c[1], d, t)
                    for k, o in OP.items(): agg[srel(c)][k].append(abs(Wsum(R, I, o)))
for sg in (+1, -1):
    print(f"    alle Faelle sigma_rel = {pm(sg)}: " + "; ".join(f"|W[{k}]| min {min(v):.6f}, max {max(v):.6f}" for k, v in agg[sg].items()) + f"  ({len(agg[sg]['G'])} Zeilen)")
print("    Phase von W (G) bei sigma_rel = +1 haengt an j, s_Re, delta (arg W = -90 Grad + (phi_Im - phi_Re)); Extremum/Re W/arg W waehlt nur unter sigma_rel = +1 (j, s), nicht zwischen +1 und -1.")
print("    Pro-Kopie-Beitraege (kanonisch, G): ", {pm(srel(c)) + str(c): np.round([herm(a, G16 @ b) for a, b in zip(Re_f(c[0], 0, 1, DI, tN), Im_f(c[1], DI, tN))], 4).tolist() for c in COMB})

# ---- G3: Produktformel
print("G3  Produktformel H290 (Sedenionenprodukt R_a * I_b): Kernanteil z = P[0] + i P[8], Richtungsanteil (14 Komponenten)")
print("    S_K = sum_m Kern(R_m I_m) (gleiche Richtung);  S_D = || sum_{a != b} Richtungsanteil(R_a I_b) || ( Paare verschiedener Richtungen);  K_all = sum_{a,b} Kern(R_a I_b)")
def g3_vals(R, I):
    SK = sum(kern_dir(sedmul(R[m], I[m]))[0] for m in range(3))
    SDv = sum(kern_dir(sedmul(R[a], I[b]))[1] for a in range(3) for b in range(3) if a != b)
    SDm = sum(kern_dir(sedmul(R[m], I[m]))[1] for m in range(3))
    return SK, float(np.linalg.norm(SDv)), float(np.linalg.norm(SDm))
for c in COMB:
    SK, SDn, SDm = g3_vals(Re_f(c[0], 0, 1, DI, tN), Im_f(c[1], DI, tN))
    print(f"      (eps_R, eps_I) = ({pm(c[0])},{pm(c[1])}) sigma_rel {pm(srel(c))}: S_K = {SK:+.6f} (|.| {abs(SK):.6f}); ||S_D|| = {SDn:.6f}; Richtungsanteil gleicher Richtung ||.|| = {SDm:.1e}")
aggK = {+1: [], -1: []}; aggD = {+1: [], -1: []}
for t in TRIPS:
    for d in (DI, 0.3):
        for s in (1, -1):
            for c in COMB:
                SK, SDn, _ = g3_vals(Re_f(c[0], 1, s, d, t), Im_f(c[1], d, t)); aggK[srel(c)].append(abs(SK)); aggD[srel(c)].append(SDn)
for sg in (+1, -1):
    print(f"    alle 1344 Tripel x 2 delta x 2 s_Re (j = 1) sigma_rel = {pm(sg)}: |S_K| min {min(aggK[sg]):.6f}, max {max(aggK[sg]):.6f}; ||S_D|| min {min(aggD[sg]):.6f}, max {max(aggD[sg]):.6f} ({len(aggK[sg])} Zeilen)")

# ---- G4: Kantenstroeme ueber Sektorgrenzen
print("G4  Kantenstroeme als Kommutatoren ueber Sektorgrenzen: Y^x_e = cross(R_a, I_b), e = (a, b) in EDGES (und Y^x'_e = cross(I_a, R_b)); Pruefgleichung [Y_e, Y_f] = lambda sigma_P (2G) Y_g, lambda > 0 (k517 resid_Y / loes)")
def pruef(Y):
    out = []
    for s in (1, -1):
        r, lam = resid_Y(Y, s); out.append((s, r, lam))
    return out
def crossY(R, I, swap=False): return [cross(I[a], R[b]) if swap else cross(R[a], I[b]) for (a, b) in EDGES]
print("    Kontrolle: gleicher Sektor (Im, Im) und (Re, Re): Y = currents(F) loest (sigma_P): ", loes(currents(Im_f(+1, DI, tN))), loes(currents(Re_f(+1, 0, 1, DI, tN))))
for c in COMB:
    R = Re_f(c[0], 0, +1, DI, tN); I = Im_f(c[1], DI, tN)
    for nm, Y in (("Y^x", crossY(R, I)), ("Y^x'", crossY(R, I, True))):
        pr = pruef(Y); nrm = max(float(np.linalg.norm(y)) for y in Y)
        print(f"      (eps_R, eps_I) = ({pm(c[0])},{pm(c[1])}) sigma_rel {pm(srel(c))} {nm:4s}: |Y| max {nrm:.4f}; " + "; ".join(f"sigma_P = {s:+d}: Rest {r:.4f}, lambda {lam:+.4f}" for s, r, lam in pr) + f"; loest {loes(Y)}")
cnt4 = {+1: Counter(), -1: Counter()}; cnt4b = {+1: Counter(), -1: Counter()}; rmin4 = {+1: 9.0, -1: 9.0}; nz4 = {+1: 0, -1: 0}
for t in TRIPS:
    for d in (DI, 0.3):
        for s in (1, -1):
            for c in COMB:
                R = Re_f(c[0], 0, s, d, t); I = Im_f(c[1], d, t); Y = crossY(R, I)
                sol = tuple(loes(Y)); cnt4[srel(c)][sol] += 1; cnt4b[srel(c)][(round(d, 4), s, sol)] += 1
                rmin4[srel(c)] = min(rmin4[srel(c)], min(resid_Y(Y, q)[0] for q in (1, -1)))
for sg in (+1, -1):
    print(f"    alle 1344 Tripel x 2 delta x 2 s_Re (j = 0), sigma_rel = {pm(sg)}: Zaehlung loesender sigma_P {dict(cnt4[sg])}; kleinster Rest {rmin4[sg]:.4f}")
    print(f"       aufgeschluesselt (delta, s_Re, loesende sigma_P): {dict(cnt4b[sg])}")

# ---- G5: gemeinsamer Fluss
print("G5  Gemeinsame Zeitrichtung S6: Fluss e^{tG} auf beiden Sektoren zugleich (G = -I/2 auf den Richtungen), W(t) = sum <e^{tG} R_m, G e^{tG} I_m>; gegenlaeufig: Re mit e^{-tG}")
from math import cos, sin
def flow(t):                                  # e^{tG} aus Gm: I = -2 Gm auf den Richtungen => e^{tG} = rot(-t/2) auf den Richtungen
    return rot(-t / 2.0)
for c in COMB:
    R = Re_f(c[0], 0, +1, DI, tN); I = Im_f(c[1], DI, tN); w0 = Wsum(R, I, G16)
    vs = []; vg = []
    for t in (0.0, 0.7, 2.0, PI):
        F = flow(t); Fm = flow(-t)
        vs.append(Wsum([F @ a for a in R], [F @ b for b in I], G16)); vg.append(Wsum([Fm @ a for a in R], [F @ b for b in I], G16))
    print(f"      (eps_R, eps_I) = ({pm(c[0])},{pm(c[1])}) sigma_rel {pm(srel(c))}: W(t) gemeinsam t = 0,0.7,2,pi: |W| {[round(abs(x), 6) for x in vs]}, max |W(t) - W(0)| = {max(abs(x - w0) for x in vs):.1e}; gegenlaeufig |W|: {[round(abs(x), 6) for x in vg]}, arg {[round(float(np.degrees(np.angle(x))), 2) if abs(x) > 1e-9 else None for x in vg]}")

# ---- G1: ein Bahnoperator
print("G1  Eine Bahn fuer beide Sektoren: tau = psi_a g^b; Im auf der Bahn: max_k |tau^k I_0 - I_k| ueber Felder; Re auf der Bahn: max_k |tau^k R_0 - R_k| (Felder) und Strom-Bahn nach H459 (orbit_rest)")
print("    kanonisch, delta = d0 = pi/12, s_Re = +1, j = 0; Operator tau_(a,b) = psi^a g^b (a: Hand von G im psi, b: Richtung des g-Schritts); Bahn besteht genau fuer eps = a*b (Rest je Sektor; Vergleich nach Richtung: der g^-1-Schritt landet auf n_(-k)):")
tau_ops = {(a, b): tau_ab(a, b, gN) for a in (1, -1) for b in (1, -1)}
def orb_rest(tau, F, b=1): return max(mx(np.linalg.matrix_power(tau, k) @ F[0], F[(b * k) % 3]) for k in range(3))   # b = -1: g^-1-Schritt landet auf Richtung n_(-k) (Mengenvergleich nach Richtung)
print("      (a,b) | a*b | Im eps=+1 | Im eps=-1 | Re eps=+1 | Re eps=-1")
for ab, tau in tau_ops.items():
    print(f"      ({pm(ab[0])},{pm(ab[1])}) | {pm(ab[0] * ab[1])} | " + " | ".join(f"{orb_rest(tau, F, ab[1]):.2e}" for F in (Im_f(+1, DI, tN), Im_f(-1, DI, tN), Re_f(+1, 0, 1, DI, tN), Re_f(-1, 0, 1, DI, tN))))
print("    Gemeinsamer Operator (beide Sektoren auf derselben tau-Bahn): bestandene Paare (eps_R, eps_I) je Operator (alle 1344 Tripel x 2 delta x s_Re x j, Rest < 1e-9):")
pas = {ab: Counter() for ab in tau_ops}; tot = 0
for t in TRIPS:
    g = g_for(t)
    ops = {(a, b): tau_ab(a, b, g) for a in (1, -1) for b in (1, -1)}
    for d in (DI, 0.3):
        for s in (1, -1):
            for j in range(3):
                for c in COMB:
                    R = Re_f(c[0], j, s, d, t); I = Im_f(c[1], d, t); tot += 1
                    for ab, tau in ops.items():
                        if orb_rest(tau, R, ab[1]) < 1e-9 and orb_rest(tau, I, ab[1]) < 1e-9: pas[ab][c] += 1
for ab in tau_ops:
    print(f"      tau_({pm(ab[0])},{pm(ab[1])}): bestanden: {dict(pas[ab])}; sigma_rel der bestandenen: {sorted({srel(c) for c in pas[ab]})}")
print(f"    ({tot} Zeilen = 1344 x 2 x 2 x 3 x 4 Kombinationen)")
print("    Je Sektor eigener Operator (Hand a gemeinsam = +G, g je Sektor b_R, b_I): Bahn je Sektor besteht fuer eps_s = a*b_s  =>  sigma_rel = b_R * b_I  (Hand gemeinsam):")
for bR, bI in itertools.product((1, -1), repeat=2):
    print(f"      (b_R, b_I) = ({pm(bR)},{pm(bI)}) -> eps_R = {pm(bR)}, eps_I = {pm(bI)} -> sigma_rel = {pm(bR * bI)}; g gemeinsam: {bR == bI}")
print("    Folgerung: unter gemeinsamer Hand ist sigma_rel = +1  <=>  g gemeinsam (derselbe Schritt fuer beide Sektoren).  Ob der Bestand ein gemeinsames g hergibt:")
# gemeinsames g: Re-Dreier auf denselben Richtungen? zyklisch geschoben von g_Im?  Alle Paare (Im-Tripel t_I kanonisch, Re-Tripel t_R aus 1344)
def cyc_shift(g8, trip):
    """schiebt g8 die Richtungen von trip zyklisch (g n_k = n_(k+s), s = +-1)? Rueckgabe s oder 0"""
    img = [g8 @ x[:8] for x in trip]
    for s in (1, -1):
        if all(np.allclose(img[k], trip[(k + s) % 3][:8], atol=1e-9) for k in range(3)): return s
    return 0
g8N = gN[:8, :8]
res = Counter(); same_set = 0
for t in TRIPS:
    s_ = cyc_shift(g8N, t); res[s_] += 1
print(f"      Im-g (kanonisch) schiebt das Re-Tripel t_R aus den 1344 (N)-Tripeln zyklisch: Vorzeichen-Zaehlung {dict(res)} (+1 = n_k -> n_(k+1), -1 = rueckwaerts, 0 = nicht zyklisch)")
cnt_pairs = 0; ntest = 0
for t in TRIPS[::56]:
    g8_ = g_for(t)[:8, :8]
    for t2 in TRIPS:
        ntest += 1; cnt_pairs += (cyc_shift(g8_, t2) != 0)
print(f"      gleiche Zaehlung ueber 24 Im-Tripel x 1344 Re-Tripel: zyklisch geschoben in {cnt_pairs} von {ntest} Paaren ({cnt_pairs / ntest:.4f})")
same = [t for t in TRIPS if cyc_shift(g8N, t) != 0]
print(f"      Fuer dasselbe Tripel (t_R = t_I als Menge): g und g^-1 schieben beide Dreier zyklisch (g n_k = n_(k+1), g^-1 n_k = n_(k-1)): {cyc_shift(g8N, tN) == 1 and cyc_shift(g8N.T, tN) == -1}; "
      "also gibt es zu jedem Paar mit gleichem Tripel genau zwei gemeinsame Schritte, g und g^-1 (G2-Automorphismen, beide mit psi, G, I vertauschbar).")

# ====================================================================================================================== B  Invarianz
print("\n" + HDR + "\nB  Invarianz: gemeinsames Umbenennen (k -> -k in beiden Sektoren), gemeinsames A (Automorphismus n1 <-> n2), Umbenennen in einem Sektor allein\n" + HDR)
def relabel(F, perm): return [F[perm[k]] for k in range(3)]
neg = [0, 2, 1]
def cand_vals(R, I):
    """alle Kandidatenwerte (Paarung nach Listenindex = Etikett); gibt Dict zurueck"""
    SK, SDn, _ = g3_vals(R, I); Y = crossY(R, I); pr = {s: resid_Y(Y, s) for s in (1, -1)}
    return {"W[G]": Wsum(R, I, G16), "W[L]": Wsum(R, I, L8), "W[R]": Wsum(R, I, R8), "S_K": SK, "||S_D||": SDn, "Y^x Rest(min)": min(pr[1][0], pr[-1][0])}
def dirpair_W(R, I, Op, trip):
    """Paarung nach Richtung (physikalisch, unabhaengig vom Etikett): Feld f = (cos phi n, sin phi n) gehoert zur Richtung m mit groesstem |f[:8].n_m|+|f[8:].n_m|"""
    def idx(f): return int(np.argmax([abs(f[:8] @ trip[m][:8]) + abs(f[8:] @ trip[m][:8]) for m in range(3)]))
    tot = 0j
    for a in range(3):
        for b in range(3):
            if idx(R[a]) == idx(I[b]): tot += herm(R[a], Op @ I[b])
    return tot
# Basis kanonisch
maxd = {"common": {}, "A": {}}
rows_B = []
for c in COMB:
    R = Re_f(c[0], 1, +1, DI, tN); I = Im_f(c[1], DI, tN); base_v = cand_vals(R, I)
    Rn, In = relabel(R, neg), relabel(I, neg)                               # gemeinsames Umbenennen: Etikett k -> -k in beiden Sektoren
    v_c = cand_vals(Rn, In)
    Rn1 = relabel(R, neg)                                                  # nur Re umbenannt
    v_1 = cand_vals(Rn1, I)
    AA = both(autom((tN[0][:8], tN[1][:8], tN[2][:8]), (tN[0][:8], tN[2][:8], tN[1][:8])))
    RA, IA = [AA @ f for f in R], [AA @ f for f in I]; v_A = cand_vals(RA, IA)
    dW = {k: abs(v_c[k] - base_v[k]) for k in base_v}; dA = {k: abs(v_A[k] - base_v[k]) for k in base_v}
    d1 = {k: abs(v_1[k] - base_v[k]) for k in base_v}
    rows_B.append((c, base_v, dW, dA, d1, dirpair_W(R, I, G16, tN), dirpair_W(Rn1, I, G16, tN)))
print("B1  Kandidatenwerte (Paarung nach Etikett) kanonisch, j = 1, s_Re = +1, delta = pi/12; Aenderung unter (a) gemeinsames Umbenennen, (b) gemeinsames A, (c) Umbenennen nur im Re-Sektor")
for c, bv, dW, dA, d1, dp0, dp1 in rows_B:
    print(f"    ({pm(c[0])},{pm(c[1])}) sigma_rel {pm(srel(c))}: Werte {', '.join(f'{k} {abs(v):.4f}' for k, v in bv.items())}")
    print(f"        (a) gemeinsam umbenannt max Aenderung {max(dW.values()):.1e}; (b) gemeinsames A {max(dA.values()):.1e}; (c) nur Re umbenannt {max(d1.values()):.3f} (|W[G]| {abs(bv['W[G]']):.4f} -> {abs(bv['W[G]'] + 0) if d1['W[G]'] == 0 else abs(cand_vals(relabel(Re_f(c[0], 1, 1, DI, tN), neg), Im_f(c[1], DI, tN))['W[G]']):.4f}); "
          f"Paarung nach Richtung: |W| {abs(dp0):.4f} vor, {abs(dp1):.4f} nach Umbenennen nur Re")
print("B2  Alle 1344 Tripel x 2 delta x j = 0..2 x s_Re x 4 Kombinationen: max Aenderung unter (a) gemeinsames Umbenennen und (b) gemeinsames A (Etikett-Paarung, W[G], S_K, ||S_D||, Y^x Rest +-):")
mxa = {}; mxb = {}; nA = 0
for t in TRIPS:
    AAt = both(autom((t[0][:8], t[1][:8], t[2][:8]), (t[0][:8], t[2][:8], t[1][:8])))
    for d in (DI, 0.3):
        for s in (1, -1):
            for j in range(3):
                for c in COMB:
                    R = Re_f(c[0], j, s, d, t); I = Im_f(c[1], d, t)
                    v0 = cand_vals(R, I); va = cand_vals(relabel(R, neg), relabel(I, neg)); vb = cand_vals([AAt @ f for f in R], [AAt @ f for f in I])
                    [mxa.__setitem__(k, max(mxa.get(k, 0), abs(va[k] - v0[k]))) for k in v0]; [mxb.__setitem__(k, max(mxb.get(k, 0), abs(vb[k] - v0[k]))) for k in v0]; nA += 1
print(f"    {nA} Zeilen; max Aenderung je Kandidat (a) gemeinsames Umbenennen: " + ", ".join(f"{k} {v:.1e}" for k, v in mxa.items()) + "; (b) gemeinsames A: " + ", ".join(f"{k} {v:.1e}" for k, v in mxb.items()) + "   <- Schwelle 1e-12")
print("B3  Das etikettdefinierte sigma_rel = eps_R*eps_I (eps relativ zur Etikett-Reihenfolge): (a) gemeinsam k -> -k: eps_R, eps_I beide -> -eps: Produkt gleich; (b) gemeinsames A: dito; (c) nur Re umbenannt: eps_R -> -eps_R, Produkt wechselt.")
print("    Aber: die Kandidaten mit Paarung nach RICHTUNG (physikalisch) sehen eine Umbenennung nur eines Sektors nicht (gleiche Felder); dann ist sigma_rel die Drehsinn-Korrelation der Phasen an denselben Richtungen, W(Richtung) = (3/2)|.| fuer eps_R = eps_I, 0 sonst (B1, rechts).")
# K, Zeitumkehr beider Sektoren
R = Re_f(+1, 0, +1, DI, tN); I = Im_f(+1, DI, tN); wb = Wsum(R, I, G16)
print(f"B4  Konjugation K (u(a,n) -> u(-a,n)) auf beiden Sektoren: eps -> -eps in beiden, sigma_rel gleich, |W| {abs(Wsum([Cm @ f for f in R], [Cm @ f for f in I], G16)):.6f} (vorher {abs(wb):.6f}); K nur auf Re: |W| {abs(Wsum([Cm @ f for f in R], I, G16)):.1e}")

# ====================================================================================================================== C  Bestandsregeln
print("\n" + HDR + "\nC  Welche Bestandsregel verlangt welchen Wert von sigma_rel?\n" + HDR)
print("C1  Regeln im Im-Sektor allein (H460) trennen eps_I nicht (S3, S6, H174, Prüfgleichung, Spektrum: gleiche Zahlen); hier fuer den RE-Sektor: Prüfgleichung (Re-Strom-Kopien K_k = 1/2 [W_{k+1}, W_{k+2}]) und Bahn je eps_R, s_Re, j")
for e in (+1, -1):
    for s in (+1, -1):
        sols = []; rest = []
        for j in range(3):
            K = Kc(W_(DI, tN, s, order_of(e), j)); sols.append(tuple(loes(K)))
        tp = PSI @ gN; tm = PSIB @ gN
        rp = max(orbit_rest(Kc(W_(DI, tN, s, order_of(e), j)), tp) for j in range(3)); rm = max(orbit_rest(Kc(W_(DI, tN, s, order_of(e), j)), tm) for j in range(3))
        print(f"      Re eps_R = {pm(e)} (Reihenfolge {order_of(e)}), s_Re = {pm(s)}: Prüfgleichung loest (sigma_P) je j = 0,1,2: {sols}; Bahn-Rest mit tau_(+G) {rp:.2e}, mit tau_(-G) {rm:.2e}")
print("    Ergebnis C1: Die Prüfgleichung loest im Re-Sektor fuer beide eps_R gleich (siehe oben); nur die Bahn (H459) trennt eps_R, und zwar nur ueber das Vorzeichen von G in psi (tau_(+G): eps_R = +1, tau_(-G): eps_R = -1), nicht ueber s_Re.")
print("C2  Eingaben zu sigma_rel:  sigma_rel = eps_R * eps_I; Bahn Re: eps_R = a (Hand von G in psi) mal b_R (g-Schritt des Re-Operators); Bahn Im: eps_I = a * b_I.  Gemeinsame Hand a (S6: +G in beiden Sektoren, H434): sigma_rel = b_R*b_I.")
print("    b_R = b_I (gleicher g-Schritt) ist keine Folge der Bahn, S3, S6, S8, H174 oder der Prüfgleichung: alle sind unter g <-> g^-1 je Sektor (b_s -> -b_s mit eps_s -> -eps_s) invariant, ausser der Bahn selbst, die dann mit dem anderen b_s besteht (G1-Tabelle).")

# ====================================================================================================================== K3: Lage / s_b / sin dCP
print("\n" + HDR + "\nK3  sigma_rel und Observable: k664-Modell (Re-Reihenfolge g <-> eps_R = +1 mit Im-Reihenfolge g, kappa = 1, Z01-Lesart), H434 T1-Zeilen mit s_Im = +1\n" + HDR)
print("    Spalten: eps_R (Reihenfolge) | s_Re | j | Lage a [Grad] | Familie | Ergebnis  (sigma_rel = eps_R bei eps_I = +1)")
rowsK = {}
for order in ("g", "g^-1"):
    for sRe in (+1, -1):
        for j in range(3):
            a, rs = n664["rows"](1, sRe, +1, order, j); rowsK[(order, sRe, j)] = (a, rs)
            print(f"    {pm(1 if order == 'g' else -1)} ({order:4s}) | {pm(sRe)} | {j} | {a:+10.5f} | {str(n664['fam'](a)):20s} | {n664['fmt'](a, rs)}")
print("    Exakte Basis/Partner-Eintraege bei s_Re = +1 (S6 = +G): ")
for (order, sRe, j), (a, rs) in rowsK.items():
    if sRe == +1:
        for r in rs:
            if r[1] in ("Basis", "Partner"): print(f"      sigma_rel = {pm(1 if order == 'g' else -1)} ({order}), j = {j}: {r[1]}, s_b {r[0]:+d}, sin dCP {r[3]:+.5f}")
print("    Mit gemeinsamer Hand -G (s_Re = -1, Operatoren psi_{-G}, beide Sektoren; K-Bild): sigma_rel gleich, Observable gespiegelt (H459 B3): hier die s_Re = -1-Zeilen mit sigma_rel = +1 (g^-1 fuer Re bei eps_I = -1 entspricht sigma_rel = +1; k664 fuehrt Im nur mit g):")
for (order, sRe, j), (a, rs) in rowsK.items():
    if sRe == -1:
        for r in rs:
            if r[1] in ("Basis", "Partner"): print(f"      s_Re = -1, Re {order}, j = {j}: {r[1]}, s_b {r[0]:+d}, sin dCP {r[3]:+.5f}")

# ====================================================================================================================== D  Kontrollen
print("\n" + HDR + "\nD  Kontrollen: H434 T3/T4, H459 Teil A, H460 K1\n" + HDR)
Ure, fields_dc, rows_fn, Xk = n664["Ure"], n664["fields_dc"], n664["rows"], n664["X"]
def Vim(sIm, order_im="g"): return fields_dc(sIm * PI / 12, order_im, 0)
def Wval(VR, VI, Op): return sum(herm(a, Op @ b) for a, b in zip(VR, VI))
VRb = Ure(Xk, 1, +1, "g", 0); VIb = Vim(+1, "g"); wB = Wval(VRb, VIb, G16)
VRp = Ure(Xk, 1, -1, "g", 1); wP = Wval(VRp, VIb, G16)
print(f"D1  H434 T3: W[G] Basis (+,+,g,j0) = {wB:.4f} (H434: -0,0297 - 1,4997i), arg {deg(np.angle(wB)):.2f} (H434 -91,13); Partner (-,+,g,j1) = {wP:.4f} (H434: -0,7756 + 1,2839i), arg {deg(np.angle(wP)):.2f} (H434 +121,13); |W| = {abs(wB):.6f}, {abs(wP):.6f} (3/2)")
print(f"    L(e8): W = {Wval(VRb, VIb, L8):.4f} (= 2W: {abs(Wval(VRb, VIb, L8) - 2 * wB):.1e}); R(e8): {Wval(VRb, VIb, R8):.4f} (= -2W: {abs(Wval(VRb, VIb, R8) + 2 * wB):.1e})")
CF = lambda V: [Cm @ f for f in V]
print(f"    H434 T4: gemeinsamer Spiegel W = {Wval(CF(VRb), CF(VIb), G16):.4f} (= -conj W: {abs(Wval(CF(VRb), CF(VIb), G16) + np.conj(wB)):.1e}; |W| {abs(Wval(CF(VRb), CF(VIb), G16)):.6f}); nur Re gespiegelt {abs(Wval(CF(VRb), VIb, G16)):.1e}; nur Im gespiegelt {abs(Wval(VRb, CF(VIb), G16)):.1e}  (H434: 0)")
vals434 = []
for order in ("g", "g^-1"):
    for sRe in (+1, -1):
        for j in range(3):
            a, rs = rows_fn(1, sRe, +1, order, j)
            if rs and any(r[1] in ("Basis", "Partner") for r in rs): vals434.append(abs(Wval(Ure(Xk, 1, sRe, order, j), Vim(+1, "g" ), G16)))
print(f"    |W| in den exakten Basis/Partner-Zeilen mit Im-Reihenfolge g (sIm = +1): {sorted(set(np.round(vals434, 6)))}; Zeilen {len(vals434)}; (|W| = 3/2 bei gleichem Drehsinn der Phasen an gleichen Richtungen; Reihenfolge g^-1 im Re-Sektor mit Im g: Wert siehe oben)")
print("    Anmerkung: k664 Variante (i) fuehrt V_Im immer mit Reihenfolge g; fuer Re mit g^-1 gibt Variante (i) W = 0 (Z3-Mittelung), (ii) mit gleicher Reihenfolge |W| = 3/2.")
print("    Re g^-1 (j = 2, s_Re = +1) mit Im g (i):", f"|W| = {abs(Wval(Ure(Xk, 1, +1, 'g^-1', 2), Vim(+1, 'g'), G16)):.1e}", "; mit Im g^-1 (ii):", f"|W| = {abs(Wval(Ure(Xk, 1, +1, 'g^-1', 2), Vim(+1, 'g^-1'), G16)):.6f}")
# D2 H459 Teil A
tabA = {}
tau_p, tau_m = PSI @ gN, PSIB @ gN
print("D2  H459 Teil A: Bahn-Rest je (Reihenfolge, Operator) ueber 12 Konfigurationen (kanonisch):")
ref = {}
for o in ("g", "g^-1"):
    for nm, tau in (("tau_(+G)", tau_p), ("tau_(-G)", tau_m)):
        v = [orbit_rest(Kc(n689["Kfields"](s, o, j, tN)), tau) for s in (1, -1) for j in range(3)]
        print(f"    Reihenfolge {o:4s} mit {nm}: min {min(v):.2e}, max {max(v):.2e} -> Bahn {'ja' if max(v) < 1e-9 else ('nein' if min(v) > 1e-3 else 'gemischt')}")
txt = open(os.path.join(base, "bahn_spiegel_h459", "k689_out.txt")).read()
ref_line = [l for l in txt.splitlines() if "Reihenfolge g    mit tau_{+G}" in l or "Reihenfolge g^-1 mit tau_{+G}" in l]
print("    k689_out.txt (Teil A3):", [l.strip()[:110] for l in ref_line])
# D3 H460 K1
mr = 0.0
for t in TRIPS[::6]:
    g = g_for(t)
    for d in (DI, 0.3):
        U0 = U0_of(d, t)
        for a in (1, -1):
            Fa = orbit(tau_ab(a, a, g), U0); Fb = orbit(tau_ab(-a, -a, g), U0)
            mr = max(mr, max(mx(Fb[k], Fa[(-k) % 3]) for k in range(3)))
print(f"D3  H460 K1: Umbenennung (psi, g) -> (psi^-1, g^-1), k -> -k: F^(-a,-b)_k = F^(a,b)_-k, Rest {mr:.1e} (jedes 6. (N)-Tripel; H460: 6,4e-16 ueber alle 1344)")
print(f"Gesamtrechenzeit {time.time() - t_start:.0f} s.\nEnde k691.")
