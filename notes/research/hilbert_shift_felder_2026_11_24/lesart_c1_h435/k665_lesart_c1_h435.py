"""k665 (H435): Warum liest die Lage Z01 den Re-Zustand beim halben Winkel? Lesart C1 begruenden. T1-T3 gemaess Vorab_H435.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k665_lesart_c1_h435.py > k665_out.txt
Wiederverwendet (exec der Definitionen ohne deren Ausgaben): k552 (Fluss S, G, loes), k661 (Modell, edge_amp, lage_of), k517 (u, rot), k660 (build, spec_solutions, analyse, H430),
  k655 (kernang, H425), k664 (Ure, lage, rows, fam: Basis/Partner-Tabelle).
Kandidaten (feste Liste der Vorab, nicht erweitert; Lesarten innerhalb eines Kandidaten sind unten ausgewiesen):
  L1 Feld/Strom (H293/H264)   L2 zweiter Spin-Lift (H247)   L3 Viertelphase W (v5-r09, Erkundung HC-Viertelphase)   L4 Abbildung delta_I <-> delta_R (H426/H325)
Zielwert Z01: a = -30 Grad - x/2 (x in Grad). Treffer = |a - Z01| < 2e-6 Grad auf dem x-Raster UND |da/dx + 1/2| < 2e-5 (Kriterium wie k663).
"""
import contextlib, io, math, os, re, glob
import numpy as np
np.set_printoptions(linewidth=200, suppress=True, precision=6)
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
def load(path, marker, start=None):
    s = open(path).read()
    if start is not None: s = s[s.index(start):]
    return s[:s.index(marker)] if marker else s
def run(src, name, path, ns=None):
    ns = ns if ns is not None else {}
    ns.update({"__name__": name, "__file__": path})
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(src, name, "exec"), ns)
    return ns
p52 = os.path.join(base, "delta_cp_vorzeichen_h325", "k552_test_h325.py"); src52 = open(p52).read()
n52 = run(src52[:src52.index('print("=== Teil A')], "k552defs", p52)
n52 = run(src52[src52.index("def com(a, b):"):src52.index('print(f"Lagen:')], "k552loes", p52, n52)
p61 = os.path.join(base, "b2_bahn_woerterbuch_h431", "k661_b2_bahn_h431.py")
n61 = run(load(p61, 'print("\\nEnde k661.")'), "k661defs", p61)
p17 = os.path.join(base, "bilder_zusammen_h300", "k517_test_h300.py")
n17 = run(open(p17).read().split("rng = np.random")[0], "k517defs", p17)
p60 = os.path.join(base, "versatz_woerterbuch_h430", "k660_klasse_woerterbuch_h430.py")
n60 = run(load(p60, 'print("=" * 110); print("H430'), "k660defs", p60)
p55 = os.path.join(base, "zeitordnung_s6_h425", "k655_zeitordnung_h425.py")
n55 = run(load(p55, 'print("=" * 110); print("H425'), "k655defs", p55)
p64 = os.path.join(base, "chirale_kopplung_h434", "k664_chirale_kopplung_h434.py")
n64 = run(load(p64, 'print("=" * 128); print("H434'), "k664defs", p64)
Sflow = n52["S"]; com = n52["com"]; CF = n52["CF"]; EDGES = n52["EDGES"]; NONCOL = n52["NONCOL"]; cases = n52["cases"]; KERN = n52["KERN"]; R8 = n52["R8"]
u = n61["u"]; N3 = n61["N3"]; mul = n61["mul"]; DATA = n61["DATA"]; S8 = n61["S8"]; X = n61["X"]; A0 = n61["A0"]; SG, SD = n61["SG"], n61["SD"]
ev = n61["ev"]; aeff = n61["aeff"]; fits = n61["fits"]; line = n61["line"]; same_angles = n61["same_angles"]
edge_amp = n61["edge_amp"]; lage_of = n61["lage_of"]; wrap = n61["wrap"]; BAS = n61["BAS"]; B2 = n61["B2"]
build = n60["build"]; spec_solutions = n60["spec_solutions"]; analyse = n60["analyse"]; tN = n60["tN"]
kernang = n55["kernang"]; n3_of = n55["n3_of"]
fields_dc = n64["fields_dc"]; cv_of = n64["cv_of"]; rows = n64["rows"]; lage64 = n64["lage"]; Ure = n64["Ure"]; fam64 = n64["fam"]; sinZ = n64["sinZ"]; SIN_BAS = n64["SIN_BAS"]
deg = np.degrees; rad = np.radians
tree = math.pi / 6; D_IM = math.pi / 12
sg2, sd2 = S8[-1]
def dc_Re(x): return math.pi / 6 - x                  # Re-Fluss, Faktor 1 (H432, k662)
def z01(x): return -30.0 - deg(x) / 2
def dadx(f, x, h=1e-6): return (f(x + h) - f(x - h)) / (2 * h) / (180 / math.pi)       # Grad/Grad
XGRID = sorted({round(float(v), 10) for v in list(np.linspace(0.030, 0.050, 9)) + [X, 0.04478, 0.0388, 0.0404]})
def lage_dc(dcfun, x, order="g", j=0): return lage_of(cv_of(fields_dc(dcfun(x), order, j)) - cv_of(fields_dc(dcfun(0.0), order, j)))[0]
def classify_hit(f, xs=XGRID, tol_val=2e-6, tol_der=2e-5):
    vals = [wrap(f(x) - z01(x)) for x in xs]; ders = [dadx(f, x) + 0.5 for x in xs]
    return (max(abs(v) for v in vals) < tol_val and max(abs(d) for d in ders) < tol_der), max(abs(v) for v in vals), max(abs(d) for d in ders)
def fam(a_val, x):
    out = []
    for k in range(3):
        if abs(wrap(a_val - (z01(x) + 120 * k))) < 2e-3: out.append(f"Z01+{120*k}")
        if abs(wrap(a_val - (180 - z01(x) + 120 * k))) < 2e-3: out.append(f"180-Z01+{120*k}")
    return out if out else ["sonst"]
def phase_of(V, k): return math.atan2(V[8:] @ N3[k][:8], V[:8] @ N3[k][:8])

print("=" * 124); print("H435 (k665)  Lesart C1 begruenden: T1-T3 gemaess Vorab_H435.md (ohne Urteil)"); print("=" * 124)
print(f"x = phi = {X:.10f} rad = {deg(X):.5f} Grad (k525-Messzahl); x-Raster {[round(v, 4) for v in XGRID]} (enthaelt [0,03; 0,05] und phi); Z01(phi) = {z01(X):.6f} Grad; da/dx_Z01 = -1/2")
print(f"S8: c>0 (s, sign delta_e) = {S8[+1]}; c<0 = {S8[-1]}; Kontrolle Aufbau: k661-Basis passt {fits(BAS)}, B2 passt {fits(B2)}")

# =============================================================================================================== V  Ebene von Z01 und des Re-Fluss-Objekts
print("\n" + "=" * 124 + "\nV  Auf welcher Ebene (Feld oder Strom) sind das Re-Fluss-Objekt (k662/H432) und Z01 (H263/H264) definiert?\n" + "=" * 124)
print("Zitate (Fundstellen relativ zu hilbert_shift_felder_2026_11_24/):")
print("  Z01, Ebene Strom: kopie_kante_h263/k480_test_h263.py Z. 1 + Basis der Stroeme: 'Basis der Stroeme (j01, j12, j02); Woerterbuch: j01 <- o2, j12 <- o0, j02 <- o1'; P = sum c_ab j_ab (Kantenstroeme in G_anti).")
print("  Z01, Ebene Strom, Phase delta_nu: b2_bahn_woerterbuch_h431/k661_b2_bahn_h431.py Z. 139: 'die H258-Ablesung o_k = cos(delta_nu + 2 pi k/3), Kopie k <-> Kante gegenueber Ort k, (+,+,+) gibt Z01'; Z. 129: Kantenstrom-Phase 2 pi c/3 + 2 dc.")
print("  H263 Ergebnis: 'Kopie k <-> Kante gegenueber Ort k ... Z01'; H264 Ergebnis: 'Kantenstrom j_ab <-> Kommutator [u_a, u_b]' (gesetzt), [u_a(p), u_b(q)] = 2 u_c(p x q) - 2 (p.q) sin(theta_b - theta_a) e8.")
print("  H293 Ergebnis (nachtraeglich (i)): 'Die Stroeme tragen die Phase delta' = -2 delta. Felder am Baum pi/12 des Im-Sektors haben Stroeme bei |delta'| = pi/6, der Baumphase des Re-Sektors aus H173.'")
print("  Re-Fluss-Objekt: re_sektor_woerterbuch_h432/k662_re_sektor_h432.py, flow_fields(): U_m = S(theta) u(2 pi (pos+j)/3, n_m) = FELD (16-dim Vektor, Richtungsphase theta/2); der Strom ist erst [U_a, U_b] (edge_amp).")
# numerische Pruefung
ok = lambda d_: np.array([math.cos(d_ + 2 * math.pi * k / 3) for k in range(3)])
dnu = math.pi / 6 - X
do = ok(dnu) - ok(tree); cv_o = np.array([do[2], do[0], do[1]])
print(f"(V1) Z01 auf Stromebene: H258-Ablesung o_k = cos(delta_nu + 2 pi k/3) als Kantenstrom-Koeffizienten (c01 <- o2, c12 <- o0, c02 <- o1), Delta = o(delta_nu) - o(Baum): Lage {lage_of(cv_o)[0]:+.6f} Grad; Z01 = {A0:+.6f}; gleich: {abs(wrap(lage_of(cv_o)[0] - A0)) < 1e-6}")
print("(V2) Kantenstrom-Phase aus Feldern (Rechnung, nicht angenommen): Koeffizienten c_ab = edge_amp(Felder mit Kettenphase dc) gegen s * cos(delta' + 2 pi c/3), delta' = Strom-Phase; Anpassung von s und delta':")
for dcv in (0.0, 0.1, 0.3, math.pi / 12, math.pi / 6 - X):
    cv = cv_of(fields_dc(dcv)); best = None
    for dp in np.linspace(-math.pi, math.pi, 7201):
        o_ = ok(dp); vec = np.array([o_[2], o_[0], o_[1]]); s_ = float(vec @ cv / (vec @ vec)); r_ = float(np.abs(cv - s_ * vec).max())
        if s_ > 0 and (best is None or r_ < best[0]): best = (r_, dp, s_)
    from scipy.optimize import minimize_scalar
    def _res(dp):
        o_ = ok(dp); vec = np.array([o_[2], o_[0], o_[1]]); s_ = float(vec @ cv / (vec @ vec)); return float(np.abs(cv - s_ * vec).max())
    rr = minimize_scalar(_res, bracket=(best[1] - 0.01, best[1], best[1] + 0.01), tol=1e-12); dp_ = float(rr.x); o_ = ok(dp_); vec = np.array([o_[2], o_[0], o_[1]]); best = (_res(dp_), dp_, float(vec @ cv / (vec @ vec)))
    print(f"    dc = {deg(dcv):9.5f} Grad: bester Strom-Phasenwinkel delta' = {deg(best[1]):+9.4f} Grad (2 dc = {deg(2*dcv):9.5f}; Anpassung verfeinert, Faktor s > 0 verlangt), Faktor s = {best[2]:+.4f}, Rest {best[0]:.1e}")
print("    => Der Strom (Kommutator) traegt die doppelte Feldphase: delta'_Strom = 2 dc (H264/H293). Z01 verlangt delta'_Strom = delta_nu, also dc = delta_nu/2.")
fl = lambda th: [Sflow(th) @ u(2 * math.pi * k / 3, N3[k]) for k in range(3)]
dcflow = [(2 * math.pi * k / 3 - phase_of(V, k)) % (2 * math.pi) for k, V in enumerate(fl(2 * dnu))]
print(f"(V3) Re-Fluss S(theta) bei theta = 2 delta_nu (= pi/3 - 2x, H325/H432): Feld-Kettenphase dc = {np.round(deg(dcflow), 6)} Grad; delta_nu = {deg(dnu):.6f} Grad (Faktor 1); Strom-Phase 2 dc = {2*deg(dcflow[0]):.6f} Grad = 2 delta_nu")
print("     Es gibt im Re-Fluss kein Objekt, das ein Strom ist, ausser dem Kommutator [U_a, U_b] der Felder; dessen Phase ist 2 delta_nu, nicht delta_nu.")
print("     Befund Ebenen: Re-Fluss-Objekt = Feld (Phase delta_nu); Z01 = Strom (Phase delta_nu). Gleiche Zahl, verschiedene Ebenen: Der Fluss liefert FELD delta_nu (Strom 2 delta_nu), Z01 braucht STROM delta_nu (Feld delta_nu/2).")

# =============================================================================================================== Konstruktionen
sc = 1.0
CONS = []   # (Name, Re-dc-Funktion, Gruppe)
CONS += [("L1a Re-Fluss = Feld, Strom = Kommutator (2 x Feldphase); Z01 auf Stromebene", lambda x: dc_Re(x), "L1")]
CONS += [("L1b Re-Fluss-Objekt als STROM gelesen (Strom-Phase delta_nu, Feld = delta_nu/2)", lambda x: dc_Re(x) / 2, "L1")]
CONS += [("L1c Z01 auf FELDebene gelesen (o_k als Feldphase delta_nu)", lambda x: dc_Re(x), "L1")]
CONS += [("L2a ein Spin-Lift: dc = theta/2 (H247, Bestand), theta = 2 delta_nu", lambda x: 2 * dc_Re(x) / 2, "L2")]
CONS += [("L2b zweiter Spin-Lift: dc = theta/4", lambda x: 2 * dc_Re(x) / 4, "L2")]
CONS += [("L3a W additiv +pi/2 auf der Feldphase (W = diag(1,-i), Faktor -i = e^{-i pi/2}; Vorzeichen +)", lambda x: dc_Re(x) + math.pi / 2, "L3")]
CONS += [("L3b W additiv -pi/2 auf der Feldphase", lambda x: dc_Re(x) - math.pi / 2, "L3")]
CONS += [("L3c W auf der Stromphase (+pi/2 = +pi/4 Feld)", lambda x: dc_Re(x) + math.pi / 4, "L3")]
CONS += [("L3d W auf der Stromphase (-pi/2 = -pi/4 Feld)", lambda x: dc_Re(x) - math.pi / 4, "L3")]
CONS += [("L4a Vorzeichen-Abbildung delta_I = sign(c) delta_R (H426): dc = +- delta_nu", lambda x: dc_Re(x), "L4")]
CONS += [("L4b Baum-Verhaeltnis pi/12 : pi/6 als lineare Abbildung delta_Re -> delta_Im: dc = delta_nu/2", lambda x: dc_Re(x) / 2, "L4")]
CONS += [("L4c Baum-Differenz pi/6 - pi/12 als Verschiebung: dc = delta_nu - pi/12", lambda x: dc_Re(x) - math.pi / 12, "L4")]

print("\n" + "=" * 124 + "\nT1  dc(x) und Lage a(x) fuer L1-L4 gegen Z01 = -30 - x/2 (Ordnung g, Klasse j = 0, sRe = +1; Wert und Ableitung da/dx)\n" + "=" * 124)
print("Lage a(x) = lage_of(Strom(x) - Strom(0)), Strom = Kommutatoren der Felder u(2 pi k/3 - dc, n_k) (wie k663). dc(x) in Grad bei x = phi und Ableitung d(dc)/dx:")
print("  Kandidat / Lesart                                                                 | dc(phi) [Grad] | d dc/dx | a(phi) [Grad] | Z01(phi)  | a - Z01     | da/dx (phi) | da/dx Mittel [0,03;0,05] | max|a-Z01| Raster | Treffer | Familie")
HIT = {}
for nm, dcf, grp in CONS:
    f = lambda x, dcf=dcf: lage_dc(dcf, x); hit, mv, md = classify_hit(f); a_ = f(X); d_ = dadx(f, X)
    dm = float(np.mean([dadx(f, x) for x in np.linspace(0.03, 0.05, 9)])); ddc = (dcf(X + 1e-6) - dcf(X - 1e-6)) / 2e-6
    HIT[nm] = hit
    print(f"  {nm:82s} | {deg(dcf(X)):13.5f} | {ddc:+.3f}  | {a_:+12.6f} | {z01(X):+9.5f} | {wrap(a_-z01(X)):+11.6f} | {d_:+11.7f} | {dm:+11.7f}              | {mv:11.2e}       | {str(hit):5s}   | {fam(a_, X)}")
print("  Kontrolle: L1b/L2b/L4b sind als Feldphase dieselbe Funktion dc = delta_nu/2 (die Zeilen sind durch die Lesart verschieden, nicht durch die Zahl).")
# Kontrolle ueber den echten Fluss Sflow (nicht nur fields_dc)
for lab, thf in (("Fluss theta = 2 delta_nu (L1a, L2a)", lambda x: 2 * dc_Re(x)), ("Fluss theta = delta_nu (L1b, L2b, L4b: Re-Zustand beim Im-Winkel pi/6 - x)", lambda x: dc_Re(x))):
    def fS(x, thf=thf):
        U = lambda xx: [Sflow(thf(xx)) @ u(2 * math.pi * k / 3, N3[k]) for k in range(3)]
        return lage_of(cv_of(U(x)) - cv_of(U(0.0)))[0]
    h, mv, md = classify_hit(fS); print(f"  Kontrolle mit S(theta) statt fields_dc: {lab}: a(phi) = {fS(X):+.6f}, Treffer {h}, max|a-Z01| {mv:.1e}, da/dx(phi) = {dadx(fS, X):+.7f}")
print("  Kleine x (erste Ordnung), a(x):")
for nm, dcf, grp in CONS:
    print(f"    {nm[:60]:60s}: " + ", ".join(f"x = {xx:.0e}: {lage_dc(dcf, xx):+9.4f}" for xx in (1e-4, 1e-3, 1e-2)) + f"; Z01 -> {z01(1e-4):+.4f}")
print("  Ueberblick Treffer je Kandidat (Wert und Ableitung): " + "; ".join(f"{k.split(' ')[0]}: {v}" for k, v in HIT.items()))

# =============================================================================================================== T2
print("\n" + "=" * 124 + "\nT2  Gleiche Regel im Im-Sektor: Im-Baum pi/12 (Feld), Kettenbaum (H425/H427), Klasse (H430)\n" + "=" * 124)
print("Regel je Kandidat, auf den Im-Sektor angewandt (Im-Feldphase des Bestands: dc_Im = delta_R = pi/12 = 15 Grad, H325 Teil A: Fluss theta = pi/6, Feld theta/2; Strom pi/6, H293):")
def pg_resid(delta, stride=1):
    """Pruefgleichung (H293/H269, k552 Teil D) mit Flavor-i = R(e8) auf den Richtungen: relativer Rest je Lage-(N)-Fall; Rueckgabe (min, max Rest, Zahl loesbar mit sg in {+1,-1}, Zahl Faelle)."""
    Ia = R8 @ np.diag([0.0 if i in KERN else 1.0 for i in range(16)]); rs = []; sol = 0
    for ci, trip in enumerate(cases(NONCOL)):
        if ci % stride: continue
        U = [u(2 * math.pi * k / 3 - delta, trip[k]) for k in range(3)]
        Y = [0.5 * com(U[a], U[b]) for (a, b) in EDGES]; best = None; okc = False
        for sg in (1, -1):
            Ls, Rs = [], []
            for (x_, y_), coef in CF.items():
                Ls.append(com(Y[x_], Y[y_])); Rs.append(sg * sum(c * (Ia @ Y[g]) for g, c in enumerate(coef)))
            Ls, Rs = np.array(Ls), np.array(Rs); lam = np.sum(Ls * Rs) / np.sum(Rs * Rs)
            r = float(np.sqrt(np.sum((Ls - lam * Rs) ** 2) / np.sum(Ls ** 2)))
            if best is None or r < best[0]: best = (r, sg, lam)
            okc = okc or (r < 1e-9 and lam > 0)
        rs.append(best[0]); sol += int(okc)
    return min(rs), max(rs), sol, len(rs)
def kette(delta):
    """H425: Wort (U0 U1) U2 der Im-Kette; Kernwinkel psi = 60 Grad - delta, K = 1/(3 cos^2 psi) (K = 2/3 <=> cos^2 psi = 1/2)."""
    U = [u(2 * math.pi * k / 3 - delta, tN[k]) for k in range(3)]; W = mul(mul(U[0], U[1]), U[2]); psi = kernang(mul(n3_of(tuple(tN)), W))
    return psi[0], psi[1]
def klasse430(dR):
    c = build(tN, dR); sg0 = int(np.sign(c["read0"])); sols = spec_solutions(c, "g")
    allsel = [(x, analyse(c, "g", rad(x))["j"], round(analyse(c, "g", rad(x))["eF"], 3)) for x in sols]
    sel = [(x, j, eF) for (x, j, eF) in allsel if abs(eF - 1) < 1e-6 and int(np.sign(wrap(x))) == sg0]
    return c, sg0, sols, sel
IMV = [("Bestand: dc_Im = pi/12 (Feld; keine Regel)", D_IM), ("Halbierung der Im-Feldphase (L1b/L2b/L4b als Regel 'delta/2' auch im Im-Sektor): dc_Im = pi/24", D_IM / 2),
       ("L3a/b W additiv +-pi/2 auf der Feldphase: dc_Im = pi/12 + pi/2", D_IM + math.pi / 2), ("                                       dc_Im = pi/12 - pi/2", D_IM - math.pi / 2),
       ("L3c/d W auf der Stromphase: dc_Im = pi/12 + pi/4", D_IM + math.pi / 4), ("                              dc_Im = pi/12 - pi/4", D_IM - math.pi / 4)]
print("  (a) Pruefgleichung (H293: Rest^2 = cos^2(6 delta), loesbar genau bei delta = pi/12 + n pi/6) fuer die Im-Feldphase, alle 1344 (N)-Faelle fuer die beiden ersten Zeilen, sonst jeder 8. Fall (168):")
T2 = {}
for nm, dcI in IMV:
    st = 1 if abs(dcI - D_IM) < 1e-12 or abs(dcI - D_IM / 2) < 1e-12 else 8
    rmin, rmax, sol, n = pg_resid(dcI, st); T2[nm] = (rmin, rmax, sol, n)
    print(f"      {nm:112s} delta = {deg(dcI):8.3f} Grad: Rest min/max {rmin:.4f}/{rmax:.4f} (Formel |cos 6 delta| = {abs(math.cos(6*dcI)):.4f}), loesbar in {sol}/{n} Faellen")
print("  (b) Kettenbaum (H425: Kernwinkel psi = 60 Grad - delta, K = 1/(3 cos^2 psi), Baum K = 2/3 <=> cos^2 psi = 1/2):")
for nm, dcI in IMV:
    psi, c2 = kette(dcI); print(f"      {nm:112s} delta = {deg(dcI):8.3f}: psi = {psi:9.4f} Grad (60 - delta = {60 - deg(dcI):9.4f}), cos^2 psi = {c2:.6f}, K = {1/(3*c2):.6f}, K = 2/3: {abs(1/(3*c2) - 2/3) < 1e-9}")
print("  (c) Klasse (H430): Kopie-Massen amp_k = 1 + sqrt2 cos(Phase von U_k), g-Operator mit Spektrum = Kopie-Massen (Suche Schritt 0,05 Grad, Rest < 1e-6), Elektron auf g-fester Richtung F (eF = 1), S8-Vorzeichen; Basis: d = 225 Grad, j_e = 0:")
T2c = {}
for nm, dcI in IMV:
    c = build(tN, deg(dcI)); sg0 = int(np.sign(c["read0"])); xs = np.arange(0, 360, 0.05); r = np.array([n60["resid"](c, "g", rad(x)) for x in xs])
    hits = sorted({round(float(xs[i]), 2) for i in range(len(xs)) if r[i] < 1e-6}); det = []
    for x_ in hits:
        a_ = analyse(c, "g", rad(x_)); det.append((x_, a_["j"], round(a_["eF"], 3)))
    sel = [d_ for d_ in det if abs(d_[2] - 1) < 1e-6 and int(np.sign(wrap(d_[0]))) == sg0]; T2c[nm] = sel
    print(f"      {nm:112s} delta = {deg(dcI):8.3f}: Kopie-Massen {np.round(np.sort(c['amp']), 5)}, Ablesung Kopie 0 {c['read0']:+.3f} (S8-Vorz. {sg0:+d}); g-Spektrum-Loesungen (x, j_e, eF) {det if det else 'keine'}; mit eF = 1 und S8-Vorzeichen: {sel if sel else 'keine'}")
print("      Anmerkung: Fuer pi/24 bleibt eine formale Loesung (x = 232,5 Grad, j_e = 0, eF = 1) der g-Form; ihre Kopie-Massen sind aber nicht die des Baums (kleinste Masse 0,139 statt 0; K = 0,899 statt 2/3, Rest der Pruefgleichung 0,707). Die Klasse j_e = 0 ist nur als Etikett erhalten, der Baum nicht.")
print("  (d) Zusammenfassung T2 (konkret nachgerechnet): Regel 'Phase delta ist Strom-Phase, Feld = delta/2' in beiden Sektoren: Im-Feld pi/24, Pruefgleichung Rest, Kettenbaum K, H430-Klasse siehe oben.")
print("      Regel nur im Re-Sektor (Re: Strom-Ebene, Im: Feld-Ebene): Im-Befunde bleiben trivial unveraendert (dc_Im = pi/12, Bestand), aber das ist eine Zuordnung, die nur im Re-Sektor gilt.")
print("      Regel 'Phase delta ist Feld-Phase in beiden Sektoren' (Bestand von H325/H247/k662): Re bleibt bei kappa = 2 (L1a/L2a/L4a), a = -2,27 Grad, kein Z01.")

# Bestandssuche L2: gibt es eine Stelle, die dem Re-Sektor eine Spin-Lift-Stufe mehr gibt als dem Im-Sektor?
print("\n  Bestandssuche L2 (zweiter Spin-Lift im Re-Sektor), Textsuche in notes/research/hilbert_shift_felder_2026_11_24/**/*.md und v5_r*/ (Trefferzahl je Muster, ohne Vorab_H435/Ergebnis_H435):")
pats = ["zweiter Spin-Lift", "zweiten Spin-Lift", "zweite Spin-Lift", "Spin-Lift.{0,80}Re-Sektor", "Re-Sektor.{0,80}Spin-Lift", "doppelter Spin", "Spin-Lift.{0,60}Viertel", "Viertelwinkel"]
files = [f for f in glob.glob(os.path.join(base, "**", "*.md"), recursive=True) + glob.glob(os.path.join(base, "..", "v5_r*", "**", "*.md"), recursive=True) if "H435" not in f and "lesart_c1" not in f]
for pt in pats:
    hits = []
    for f in files:
        try: txt = open(f, encoding="utf-8").read()
        except Exception: continue
        for m in re.finditer(pt, txt):
            hits.append((os.path.relpath(f, base), txt[max(0, m.start() - 60):m.end() + 60].replace("\n", " ")))
    print(f"    Muster {pt!r}: {len(hits)} Treffer" + ("" if not hits else "; erste: " + "; ".join(f"{h[0]}: ...{h[1]}..." for h in hits[:2])))
print("  Im Bestand tragen beide Baeume genau einen Spin-Lift: Im theta = pi/6 -> Feld pi/12; Re theta = pi/3 -> Feld pi/6 (H325 Teil A, k552/k662). L2b (zwei Stufen) haette fuer den Re-Sektor eine Stufe mehr als fuer den Im-Sektor.")

# =============================================================================================================== T3
print("\n" + "=" * 124 + "\nT3  Basis/Partner-Pruefung wie k664 fuer die Treffer (dc = delta_nu/2, kappa = 1): +G, S6 (Zeitrichtung), Reihenfolge g, j = 0..2; exakt (Winkel 1e-4) und Toleranz 0,01\n" + "=" * 124)
hits_names = [k for k, v in HIT.items() if v]
print("Treffer aus T1: " + "; ".join(hits_names))
chk = max(np.abs(np.array(Ure(X, 1, +1, "g", 0)) - np.array(fields_dc(dc_Re(X) / 2, "g", 0))).max(), 0.0)
print(f"Kontrolle: Ure(kappa = 1, sRe = +1, g, j = 0) aus k664 = fields_dc(dc_Re/2): {chk:.1e}; alle Treffer sind als Feldkonfiguration identisch (dc = delta_nu/2), die T3-Tabelle gilt daher fuer jeden von ihnen einzeln.")
print("Rollen: Basis = Winkel auf 1e-4 gleich k661-Basis und sin dCP wie Basis; Partner = Winkel gleich, sin dCP gedreht; passt(0,01) = Winkel innerhalb 0,01, nicht exakt Basis-Winkel.")
print(f"Basis: {line(BAS)}\n B2  : {line(B2)}")
print("  sRe | sIm | Reihenf. | j | Lage a [Grad] | Familie                | Ergebnis (s_b: Rolle, sin dCP bezueglich Zeit-Einheit, max.Abw. Winkel)")
T3 = {}
for order in ("g", "g^-1"):
    for sRe in (+1, -1):
        for sIm in (+1, -1):
            for j in range(3):
                a, rs = rows(1, sRe, sIm, order, j); T3[(sRe, sIm, order, j)] = (a, rs)
                es = "keins" if not rs else "; ".join(f"s_b {r[0]:+d}: {r[1]} (sin dCP {r[3]:+.5f}, Abw. {max(abs(r[2]['ang'][k] - DATA[k]) for k in ('s12','s13','s23')):.5f})" for r in rs)
                print(f"  {sRe:+d}  | {sIm:+d}  | {order:6s}   | {j} | {a:+12.5f}  | {str(fam64(a)):22s} | {es}")
nb = sum(1 for v in T3.values() for r in v[1] if r[1] == "Basis"); npt = sum(1 for v in T3.values() for r in v[1] if r[1] == "Partner"); npp = sum(1 for v in T3.values() for r in v[1] if r[1] == "passt(0,01)")
print(f"Zaehlung (48 Kombinationen): exakt Basis {nb}, exakt Partner {npt}, passt(0,01) mit anderen Winkeln {npp}")
print("Gemeinsame Hand und Zeitrichtung (+G in beiden Sektoren: sRe = sIm = +1; S6 schliesst -G aus, k664/H434), Reihenfolge g (H432):")
for s in (+1, -1):
    for j in range(3):
        a, rs = T3[(s, s, "g", j)]
        print(f"    sRe = sIm = {s:+d} (g), j = {j}: a = {a:+10.5f} {fam64(a)} -> " + ("keins" if not rs else "; ".join(f"s_b {r[0]:+d}: {r[1]} (sin dCP {r[3]:+.5f})" for r in rs)))
ex_partner = [(j, r[0]) for j in range(3) for r in T3[(+1, +1, "g", j)][1] if r[1] == "Partner"]
nb_band = [(j, int(r[0]), round(float(r[3]), 5)) for j in range(3) for r in T3[(+1, +1, "g", j)][1] if r[1] == "passt(0,01)"]
print(f"Exakter Partner mit +G, S6 (sRe = sIm = +1), g ueber irgendein j: {ex_partner if ex_partner else 'nein (ausgeschlossen)'}")
print(f"Im Toleranzband 0,01 (kein exakter Partner, Winkelabweichung gegen Basis ~1e-3) bei +G, g: (j, s_b, sin dCP) = {nb_band}")
print("Partner mit gespiegeltem Fluss (nicht +G): " + "; ".join(f"(sRe {k[0]:+d}, sIm {k[1]:+d}, {k[2]}, j {k[3]}, s_b {r[0]:+d})" for k, v in T3.items() for r in v[1] if r[1] == "Partner"))
print("\nEnde k665.")
print("\nStartwerte fuer die Wolfram-Gegenprobe: x = %.12f; a(L1a) = %.10f; a(L1b) = %.10f; a(L3a) = %.10f; a(L3c) = %.10f; a(L4c) = %.10f" % (X, lage_dc(CONS[0][1], X), lage_dc(CONS[1][1], X), lage_dc(CONS[5][1], X), lage_dc(CONS[7][1], X), lage_dc(CONS[11][1], X)))
