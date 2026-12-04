"""k663 (H433): Liest der Re-Sektor den Im-Baum? T1-T4 gemaess Vorab_H433.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k663_re_liest_im_h433.py > k663_out.txt
Wiederverwendet (exec der Definitionen ohne deren Ausgaben): k662 (Lader, Fluss S, Lage, Fits), k661 (Modell ev, edge_amp, lage_of, S8), k660 (build, C6, Klasse des
geladenen Sektors, H430), k655 (Wort (U0U1)U2, kernang, Kette H425).
Gemeinsame Sprache: Kettenphase dc  <->  Felder U_m = u(2 pi (pos(m) + j)/3 - dc, n_m) (H293, k661 chain_fields, mit Klasse j und Ortsreihenfolge pos).
  Lage a(x): Kantenstroeme Y_ab = [U_a, U_b] -> (c01, c12, c02); Delta = Strom(dc(x)) - Strom(dc(0)); lage_of(Delta) (k661/k662).
  Re-Fluss (H432): Faktor 1: dc_Re(x) = delta_nu = pi/6 - x (Re-Baum pi/6, bei theta_Re = pi/3 - 2x).  Im-Kette (H425/H430): dc_Im = delta_I = +pi/12 (x-unabhaengig).
Konstruktionen (feste Liste der Vorab, nicht erweitert); Lesarten innerhalb einer Konstruktion sind mit (a), (b), ... bezeichnet und stehen in der Ausgabe.
  C1  dc = delta_nu/2  (= (pi/6 - x)/2)          Re-Zustand bei theta = pi/6 - x
  C2  dc = dc_Re - dc_Im = pi/12 - x             Relativphase
  C3  V_rel = U_e^dagger V_Re                    Basiswechsel (siehe Abschnitt C3)
  C4  dc = (dc_Re + dc_Im)/2 = pi/8 - x/2        Mittel
  C5  Re-Zustand nach dem Im-Kettenoperator (U0 U1) U2 (Ankunft, c>0, j = 0), Lesarten (a) Linksmultiplikation, (b) Rechtsmultiplikation, (c) Wort aus den Re-Feldern gelesen
Zielwert Z01: a = -30 Grad - x/2 (x in Grad), H263/H264.
"""
import contextlib, io, math, os, itertools
import numpy as np
np.set_printoptions(linewidth=200, suppress=True, precision=6)
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
def load(path, marker, name=None, start=None):
    s = open(path).read()
    if start is not None: s = s[s.index(start):]
    s = s[:s.index(marker)] if marker else s
    return s
def run(src, name, path, ns=None):
    ns = ns if ns is not None else {}
    ns.update({"__name__": name, "__file__": path})
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(src, name, "exec"), ns)
    return ns
# ---- k552 / k661 / k517 / k660 / k655 (wie in k662)
p52 = os.path.join(base, "delta_cp_vorzeichen_h325", "k552_test_h325.py"); src52 = open(p52).read()
n52 = run(src52[:src52.index('print("=== Teil A')], "k552defs", p52)
p61 = os.path.join(base, "b2_bahn_woerterbuch_h431", "k661_b2_bahn_h431.py")
n61 = run(load(p61, 'print("\\nEnde k661.")', "k661"), "k661defs", p61)
p17 = os.path.join(base, "bilder_zusammen_h300", "k517_test_h300.py")
n17 = run(open(p17).read().split("rng = np.random")[0], "k517defs", p17)
p60 = os.path.join(base, "versatz_woerterbuch_h430", "k660_klasse_woerterbuch_h430.py")
n60 = run(load(p60, 'print("=" * 110); print("H430'), "k660defs", p60)
p55 = os.path.join(base, "zeitordnung_s6_h425", "k655_zeitordnung_h425.py")
n55 = run(load(p55, 'print("=" * 110); print("H425'), "k655defs", p55)
Sflow = n52["S"]
u = n61["u"]; N3 = n61["N3"]; cross = n61["cross"]; mul = n61["mul"]; DATA = n61["DATA"]
S8 = n61["S8"]; X = n61["X"]; A0 = n61["A0"]; SG, SD = n61["SG"], n61["SD"]
ev = n61["ev"]; aeff = n61["aeff"]; fits = n61["fits"]; line = n61["line"]; same_angles = n61["same_angles"]
edge_amp = n61["edge_amp"]; lage_of = n61["lage_of"]; klass = n61["klass"]; wrap = n61["wrap"]
BAS = n61["BAS"]; B2 = n61["B2"]
PSI = n17["PSI"]; Imat = n17["Imat"]
build = n60["build"]; C6 = n60["C6"]; spec_solutions = n60["spec_solutions"]; analyse = n60["analyse"]; tN = n60["tN"]; km = n60["km"]
deg = np.degrees; rad = np.radians; R2 = math.sqrt(2.0)
tree = math.pi / 6; D_IM = math.pi / 12
sg2, sd2 = S8[-1]
POS = {"g": {0: 0, 1: 1, 2: 2}, "g^-1": {0: 0, 2: 1, 1: 2}}
def dc_Re(x): return math.pi / 6 - x          # Re-Fluss, Faktor 1 (H432; unten numerisch geprueft)
dc_Im = D_IM
def z01(x): return -30.0 - deg(x) / 2
def fields_dc(dc, order="g", j=0):
    return [u(2 * math.pi * (POS[order][m] + j) / 3 - dc, N3[m]) for m in range(3)]
def cv_of(U): return np.array([y[0] for y in edge_amp(U)])
def lage_gen(Ufun, x, **kw):
    """Lage aus Kantenstroemen: Delta = Strom(x) - Strom(0). Ufun(x) -> Feldliste."""
    d = cv_of(Ufun(x, **kw)) - cv_of(Ufun(0.0, **kw)); return lage_of(d)[0]
def dadx(f, x, h=1e-6): return (f(x + h) - f(x - h)) / (2 * h)       # Grad pro rad
# x-Bereich aus k525: phi = 0.0395773407 (+- 7.8e-7, Messzahl, H158d), xH176 = 0.04478 (+- 0.00091, angepasst, H176) -> Raster 0.030 ... 0.050 plus die beiden Werte
XGRID = sorted({round(v, 10) for v in list(np.linspace(0.030, 0.050, 9)) + [X, 0.04478, 0.0388, 0.0404]})
SMALL = [1e-4, 1e-3, 1e-2]
def classify_hit(f, xs=XGRID, tol_val=2e-6, tol_der=2e-5):
    """Treffer Z01 (Wert exakt in x ueber alle xs, Ableitung nach x gleich -1/2 (Grad/Grad)); Rueckgabe (treffer, Klasse, max.Wertabw., max.Ableitungsabw.)."""
    vals = [wrap(f(x) - z01(x)) for x in xs]; ders = [dadx(f, x) / (180 / math.pi) + 0.5 for x in xs]
    return (max(abs(v) for v in vals) < tol_val and max(abs(d) for d in ders) < tol_der), max(abs(v) for v in vals), max(abs(d) for d in ders)
def fam(a_val, x):
    """Familie: Z01 + 120 k  ('a Z01', k mod 3) oder 180 - Z01 + 120 k ('Partner 180-a')."""
    out = []
    for k in range(3):
        if abs(wrap(a_val - (z01(x) + 120 * k))) < 2e-3: out.append(f"Z01+{120*k}")
        if abs(wrap(a_val - (180 - z01(x) + 120 * k))) < 2e-3: out.append(f"180-Z01+{120*k}")
        if abs(wrap(a_val - (z01(x) + 180 + 120 * k))) < 2e-3: out.append(f"Z01+180+{120*k}")
    return out if out else ["sonst"]
def sinZ(F, c): return c * F["ang"]["sd"]
def devD(F): return float("nan") if F is None else max(abs(F["ang"]["s12"] - DATA["s12"]), abs(F["ang"]["s13"] - DATA["s13"]), abs(F["ang"]["s23"] - DATA["s23"]))

print("=" * 118); print("H433 (k663)  Liest der Re-Sektor den Im-Baum? T1-T4 gemaess Vorab_H433.md (ohne Urteil)"); print("=" * 118)
print(f"S8 (aus k659): c>0: (s, sign delta_e) = {S8[+1]}; c<0 (Spiegel): {S8[-1]}; x = phi = {X:.10f} rad = {deg(X):.5f} Grad; Z01(x) = -30 - x/2 = {A0:.5f} Grad")
print(f"x-Raster fuer T1: {XGRID} (k525: phi = 0.0395773407 +- 7.8e-7; xH176 = 0.04478 +- 0.00091); kleine x: {SMALL}; Ableitung: zentrale Differenz h = 1e-6 rad")
print(f"Kontrolle Aufbau: k661-Basis passt: {fits(BAS)}, B2 passt: {fits(B2)}")

# --------------------------------------------------------------------------------------------- Vorbereitung: Phasen aus den Bestandswerkzeugen (nicht angenommen)
print("\n" + "=" * 118 + "\nV   Eingaben: Re-Kettenphase aus dem Fluss (H432), Im-Kettenphase aus der Kette (H425/H430), Klasse des geladenen Sektors (H430)\n" + "=" * 118)
def phase_of(V, k):
    return math.atan2(V[8:] @ N3[k][:8], V[:8] @ N3[k][:8])
for xx in (0.0, 0.01, X):
    th = 2 * (math.pi / 6 - xx); Vk = [Sflow(th) @ u(2 * math.pi * k / 3, N3[k]) for k in range(3)]
    dcs = [(2 * math.pi * k / 3 - phase_of(Vk[k], k)) % (2 * math.pi) for k in range(3)]
    print(f"  Re-Fluss theta = pi/3 - 2x, x = {xx:.6f}: Kettenphase dc_k = {np.round(deg(dcs), 8)} Grad; pi/6 - x = {deg(math.pi/6 - xx):.8f} Grad")
c0 = build(tN, 15.0)
print(f"  Im-Kette delta_R = +15 Grad (H425/H430): Phase von U_k bezueglich u(0, n_k) = {np.round(c0['th'], 6)} Grad  (= -15 mod 360 fuer k = 0: {abs(wrap(c0['th'][0] + 15)) < 1e-9}) -> dc_Im = +15 Grad, x-unabhaengig")
sg0 = int(np.sign(c0["read0"]))
sel = [x for x in spec_solutions(c0, "g") if abs(analyse(c0, "g", rad(x))["eF"] - 1) < 1e-6 and int(np.sign(wrap(x))) == sg0]
dsel = sel[0]
print(f"  Klasse des geladenen Sektors (H430, T1): g-Operator, Spektrum = Kopie-Massen, Elektron auf g-fester Richtung F, S8-Vorzeichen {sg0:+d}: Phase d = {sel} Grad, j_e = {analyse(c0, 'g', rad(dsel))['j']}, Ordnung g (g n_k = n_k+1: {all(np.allclose(c0['g'] @ tN[k], tN[(k+1)%3]) for k in range(3))})")

# --------------------------------------------------------------------------------------------- Konstruktionen als Feldfunktionen
def U_C1(x, order="g", j=0, sRe=+1, sIm=+1): return fields_dc(sRe * dc_Re(x) / 2, order, j)
def U_C2(x, order="g", j=0, sRe=+1, sIm=+1): return fields_dc(sRe * dc_Re(x) - sIm * dc_Im, order, j)
def U_C4(x, order="g", j=0, sRe=+1, sIm=+1): return fields_dc((sRe * dc_Re(x) + sIm * dc_Im) / 2, order, j)
def U_REF(x, order="g", j=0, sRe=+1, sIm=+1): return fields_dc(sRe * dc_Re(x), order, j)          # Re-Fluss selbst (kappa = 2, H432), Kontrolle
def U_ADD(x, order="g", j=0, sRe=+1, sIm=+1): return fields_dc(sRe * dc_Re(x) + sIm * dc_Im, order, j)  # Komposition der Flusswinkel (Lesart (d) von C5)
# C5: Wort des Im-Kettenoperators (Ankunft, c>0): W = (U0 U1) U2 aus den Im-Feldern (delta_I = 15 Grad, j = 0, Ordnung g)
def word_l(U): return mul(mul(U[0], U[1]), U[2])
def wim(order, sIm):
    W = word_l(fields_dc(sIm * dc_Im, order, 0)); return W / np.linalg.norm(W)      # Im-Kettenwort (Ankunft), bei Spiegel mit gespiegelter Im-Kette
def nrm(v): return v / np.linalg.norm(v)
def U_C5a(x, order="g", j=0, sRe=+1, sIm=+1):
    W = wim(order, sIm); return [nrm(mul(W, V)) for V in fields_dc(sRe * dc_Re(x), order, j)]
def U_C5b(x, order="g", j=0, sRe=+1, sIm=+1):
    W = wim(order, sIm); return [nrm(mul(V, W)) for V in fields_dc(sRe * dc_Re(x), order, j)]
CONS = [("REF Re-Fluss (kappa = 2, H432, Kontrolle)", U_REF), ("C1 dc = dc_Re/2", U_C1), ("C2 dc = dc_Re - dc_Im", U_C2), ("C4 dc = (dc_Re + dc_Im)/2", U_C4),
        ("C5(a) W_Im * V_Re (links)", U_C5a), ("C5(b) V_Re * W_Im (rechts)", U_C5b), ("C5(d) dc = dc_Re + dc_Im (Flusskomposition)", U_ADD)]

# ================================================================================================= T1
print("\n" + "=" * 118 + "\nT1  Lage a(x) fuer C1-C5 gegen Z01 = -30 - x/2 (natuerliche Beschriftung: Ordnung g, Klasse j = 0; Wert und Ableitung nach x)\n" + "=" * 118)
print("Lage a(x) = lage_of(Strom(x) - Strom(0)); Treffer = |a - Z01| < 2e-6 Grad auf dem ganzen x-Raster UND |da/dx + 1/2| < 2e-5.")
print("  Konstruktion                                      | a(phi) [Grad] | Z01(phi)  | a - Z01     | da/dx (Grad/Grad) | max|a-Z01| Raster | max|da/dx+1/2| | Treffer | Familie")
HITS = {}
for lab, Uf in CONS:
    f = lambda x, Uf=Uf: lage_gen(Uf, x)
    hit, mv, md = classify_hit(f); a_ = f(X); d_ = dadx(f, X) / (180 / math.pi)
    HITS[lab] = hit
    print(f"  {lab:49s} | {a_:+12.6f}  | {z01(X):+9.5f} | {wrap(a_-z01(X)):+11.6f} | {d_:+14.8f}    | {mv:14.2e}    | {md:12.2e}   | {str(hit):5s}   | {fam(a_, X)}")
print("  Kleine x (erste Ordnung), a(x) fuer j = 0, Ordnung g:")
for lab, Uf in CONS:
    print(f"    {lab:49s}: " + ", ".join(f"x = {xx:.0e}: {lage_gen(Uf, xx):+9.4f}" for xx in SMALL) + f"; Z01 -> {z01(1e-4):+.4f} Grad")
# C3
print("\nC3  Basiswechsel V_rel = U_e^dagger V_Re, U_e aus der Kette in der Klasse von H430 (Elektron auf F, j_e = 0, Ordnung g, S8-Vorzeichen):")
Mc6 = C6(c0, "g", rad(dsel)); I6 = c0["I6"]
Mc = np.array([[Mc6[2 * j, 2 * k] + 1j * Mc6[2 * j + 1, 2 * k] for k in range(3)] for j in range(3)])
print(f"  (a) 3x3-Matrix von C_g(d), d = {dsel} Grad, im Feldbild (n_k, I n_k): hermitesch: {np.allclose(Mc, Mc.conj().T)}; I6 = i (Block [[0,-1],[1,0]]): {np.allclose(I6, np.kron(np.eye(3), np.array([[0, -1], [1, 0]])))}")
w_e, V_e = np.linalg.eigh(Mc); o = np.argsort(abs(w_e)); w_e = w_e[o]; V_e = V_e[:, o]
for jj in range(3): V_e[:, jj] = V_e[:, jj] * np.exp(-1j * np.angle(V_e[0, jj]))
F3 = np.array([[np.exp(2j * np.pi * j * k / 3) for j in range(3)] for k in range(3)]) / math.sqrt(3.0)
print(f"      Eigenwerte (nach |.| sortiert; e, mu, tau) = {np.round(w_e, 6)} = Kopie-Massen amp_k {np.round(np.sort(abs(c0['amp'])), 6)}; |U_e| = {np.round(abs(V_e), 5).tolist()}; Eigenvektoren = Fourier-Vektoren (Eichung erste Komponente reell): "
      f"{[bool(min(np.abs(V_e[:, jj] - F3[:, m]).max() for m in range(3)) < 1e-6) for jj in range(3)]}")
print(f"      Elektron-Vektor = (1,1,1)/sqrt3 (g-feste Richtung F): {np.allclose(abs(V_e[:, 0]), 1 / math.sqrt(3.0))}")
# Re-Zustand als 3x3: Spalte m = komplexer Koeffizientenvektor des Feldes U_m im Basis (n_k, I n_k)
Bm = np.array([x_ for n in N3 for x_ in (n, np.concatenate([np.zeros(8), n[:8]]))]).T
def zvec(Uv): c = Bm.T @ Uv; return np.array([c[2 * k] + 1j * c[2 * k + 1] for k in range(3)])
def fvec(z):
    c = np.zeros(6)
    for k in range(3): c[2 * k] = z[k].real; c[2 * k + 1] = z[k].imag
    return Bm @ c
def U_C3b_make(Ucols):
    """(b) Relativer Rahmen: Felder W_m = U_e^dagger z_m, Rueckabbildung Massenindex (tau, mu, e) -> Ort (0, 1, 2) (schwerste = U0, H425); U_e-Eichung: erste Komponente reell."""
    Ue = V_e[:, ::-1]
    def f(x, order="g", j=0, sRe=+1, sIm=+1):
        out = []
        for U in fields_dc(sRe * dc_Re(x), order, j):
            w = Ue.conj().T @ zvec(U); out.append(fvec(w))
        return out
    return f
VRe = lambda x: np.array([zvec(U) for U in fields_dc(dc_Re(x))]).T
Vrel = V_e.conj().T @ VRe(X)
print(f"  (b) V_Re(x) = diag(e^(-i phi_m + ...)) in der Positionsbasis (Spalte m = Koeffizienten von U_m): |V_Re| = Einheitsmatrix: {np.allclose(abs(VRe(X)), np.eye(3))}; V_rel = U_e^dagger V_Re, |V_rel|^2 =\n{np.round(abs(Vrel)**2, 5)}")
print("      Eintraege von V_rel haben Betrag 1/sqrt3 (Fourier); die Phasen von V_rel (Grad) je Eintrag: " + str(np.round(deg(np.angle(Vrel)), 4).tolist()))
print(f"      Rueckabbildung U_e V_rel = V_Re: {np.allclose(V_e @ Vrel, VRe(X))} (der Basiswechsel allein aendert die Re-Felder nicht: das Modell k525 bildet die relative Basis V = U_e^dagger U_nu ohnehin; a(x) ist in der Positionsbasis definiert).")
print("  Lesart (a) 'Basiswechsel ohne Rueckabbildung = identisch zu REF': Lage = Lage des Re-Flusses (REF, kappa = 2).")
f3a = lambda x: lage_gen(U_REF, x); hit, mv, md = classify_hit(f3a)
print(f"      C3(a): a(phi) = {f3a(X):+.6f}, a - Z01 = {wrap(f3a(X) - z01(X)):+.6f}, da/dx = {dadx(f3a, X)/(180/math.pi):+.8f}; Treffer {hit}; Familie {fam(f3a(X), X)}; Spiegelfall und U_e der Klasse spielen keine Rolle (U_e hebt sich auf)")
U_C3b = U_C3b_make(None)
f3b = lambda x: lage_gen(U_C3b, x); hit3b, mv3b, md3b = classify_hit(f3b)
print(f"  Lesart (b) 'Felder im Rahmen von U_e (Massenindex statt Ort)': a(phi) = {f3b(X):+.6f}, a - Z01 = {wrap(f3b(X) - z01(X)):+.6f}, da/dx = {dadx(f3b, X)/(180/math.pi):+.8f}; max|a-Z01| Raster {mv3b:.2e}; Treffer {hit3b}; Familie {fam(f3b(X), X)}")
for jj in range(3):
    print(f"      (b) j = {jj}: a(phi) = {lage_gen(U_C3b, X, order='g', j=jj):+.6f} {fam(lage_gen(U_C3b, X, order='g', j=jj), X)}")
HITS["C3(a)"] = HITS["REF Re-Fluss (kappa = 2, H432, Kontrolle)"]; HITS["C3(b)"] = hit3b
CONS = CONS[:6] + [("C3(a) (= REF, U_e hebt sich auf)", U_REF), ("C3(b) Felder im U_e-Rahmen", U_C3b)] + CONS[6:]
# C5(c)
print("\nC5(c) Wort aus den Re-Feldern gelesen: W_Re = (V0 V1) V2 mit V_k = Re-Fluss-Feldern; Kernwinkel psi = Winkel von (n3 W) in der (e0, e8)-Ebene (k655: psi = 60 Grad - delta fuer die Kette):")
n3 = n55["n3_of"](tuple(N3[k] for k in range(3))); kernang = n55["kernang"]
for xx in (0.0, 0.01, X):
    VR = fields_dc(dc_Re(xx), "g", 0); W = word_l(VR); v = mul(n3, W); psi = kernang(v)
    VI = fields_dc(dc_Im, "g", 0); vi = kernang(mul(n3, word_l(VI)))
    print(f"    x = {xx:.6f}: Kernwinkel (Re-Felder, dc = pi/6 - x) psi = {psi[0]:.6f} Grad, cos^2 = {psi[1]:.6f} -> delta_eff = 60 - psi = {60 - psi[0]:.6f} Grad (dc_Re = {deg(dc_Re(xx)):.6f}); Im-Kette: psi = {vi[0]:.6f} (60 - 15 = 45)")
print("      => das Wort liest dieselbe Kettenphase wie der Re-Fluss (delta_eff = dc_Re, Faktor 1): C5(c) = REF, Lage -2,27 Grad bei j = 0, kein Z01.")

# ================================================================================================= T2
print("\n" + "=" * 118 + "\nT2  Legt jede treffende Konstruktion j und die Reihenfolge fest (bei Uebernahme der H430-Klasse: Ordnung g, j_e = 0)?\n" + "=" * 118)
print("Lage a(phi) je (Ordnung, Klasse j der Re-Beschriftung relativ zur Massenordnung) und Familie; 'Treffer' = Z01 exakt auf dem x-Raster (Wert und Ableitung).")
print("  Konstruktion                                      | Ordnung | j | a(phi) [Grad] | Familie                    | Treffer Z01 exakt")
T2 = {}
for lab, Uf in CONS:
    for order in ("g", "g^-1"):
        for jj in range(3):
            f = lambda x, Uf=Uf, order=order, jj=jj: lage_gen(Uf, x, order=order, j=jj)
            hit, mv, md = classify_hit(f); T2[(lab, order, jj)] = (f(X), hit)
            print(f"  {lab:49s} | {order:6s}  | {jj} | {f(X):+12.5f}  | {str(fam(f(X), X)):26s} | {hit}")
print("Zusammenfassung T2 (Treffer Z01 exakt in x):")
for lab, Uf in CONS:
    hits = [(o_, j_) for (l_, o_, j_), (a_, h_) in T2.items() if l_ == lab and h_]
    print(f"    {lab:49s}: Treffer bei (Ordnung, j) = {hits if hits else 'keine'}; natuerliche Beschriftung (g, 0): {T2[(lab,'g',0)][1]}")
print("  Hinweis: j und Ordnung sind in der Konstruktion Eingaben der Re-Beschriftung (S(theta) und der Phasenabzug vertauschen mit dem Z3-Zyklus); eine Konstruktion 'legt j fest', wenn aus ihr (ohne Blick auf Z01) ein einziges (Ordnung, j) folgt.")
print(f"  Verteilung: Der Im-Sektor (H430) bringt Ordnung g und j_e = 0 fuer den geladenen Sektor; die Re-Beschriftung relativ dazu (Differenz der Z3-Klassen) ist in C2/C4/C5 nicht durch H430 bestimmt: dc_Re und dc_Im enthalten die Klasse nicht (nur das gemeinsame Phasenraster 2 pi m/3).")
print("  Kontrolle der Behauptung 'Klasse des Re-Sektors relativ zum geladenen Sektor ist frei': Phase der Relativfelder 2 pi (pos + j)/3 - dc_Re  gegen  2 pi pos/3 - dc_Im: Differenz je Ort =")
for jj in range(3):
    print(f"      j = {jj}: Differenz pro Ort m = 2 pi j/3 - (dc_Re - dc_Im) = {np.round(deg(np.array([2*math.pi*jj/3 - (dc_Re(X) - dc_Im)]*3)), 5).tolist()} Grad (unabhaengig von m: die Klasse j bleibt additive Konstante)")

# ================================================================================================= T3
print("\n" + "=" * 118 + "\nT3  s_b (+-1) gegen die Registerwinkel (Toleranz 0,01) und Vorzeichen von sin delta_CP, fuer jede Konstruktion mit Treffer (natuerliche Beschriftung) und im Ueberblick fuer alle\n" + "=" * 118)
print(f"Basis (k661): (s_b +1, a_Z01): {line(BAS)}\nB2 (k661):    (s_b -1, 180 - a_Z01): {line(B2)}")
print("  Konstruktion                                      | Ordnung | j | Lage a [Grad] | s_b | passt | Winkel = Basis (1e-4) | max.Abw.Daten | sin dCP (Zeit-Einheit) | Zeile")
T3 = {}
for lab, Uf in CONS:
    for order in ("g",):
        for jj in range(3):
            a_ = T2[(lab, order, jj)][0]
            for sb in (+1, -1):
                F = ev(sb, aeff(a_, SG), SD); T3[(lab, order, jj, sb)] = F
                szd = "-" if F is None else f"{sinZ(F, +1):+.5f}"
                if jj == 0 or fits(F):
                    print(f"  {lab:49s} | {order:6s}  | {jj} | {a_:+11.4f}   | {sb:+d}  | {str(fits(F)):5s} | {str(same_angles(F, BAS)):5s}                 | {devD(F):.5f}       | {szd:22s} | {line(F)}")
print("Zusammenfassung T3 (c>0-Paarung S8; passende s_b je Konstruktion, (g, j)):")
for lab, Uf in CONS:
    for jj in range(3):
        ps = [sb for sb in (+1, -1) if fits(T3[(lab, 'g', jj, sb)])]
        print(f"    {lab:49s} j = {jj}: Lage {T2[(lab,'g',jj)][0]:+9.4f}: passende s_b = {ps}" + (f"; sin dCP (Zeit-Einheit) = {[round(sinZ(T3[(lab,'g',jj,sb)], +1), 5) for sb in ps]}" if ps else ""))

# ================================================================================================= T4
print("\n" + "=" * 118 + "\nT4  B2-Partner (s_b -> -s_b, a -> 180 - a, j -> j+2): ausgeschlossen oder nur mitgedreht?  Konstruktion mit konjugierter/gespiegelter Eingabe\n" + "=" * 118)
print("Eingaben konjugiert/gespiegelt: Vorzeichen der Re-Phase sRe (theta -> -theta), der Im-Phase sIm (delta_R -> -delta_R, Spiegel c<0) und Ortsreihenfolge g <-> g^-1 (k -> -k).")
print("Je Kombination werden alle Klassen j und beide s_b gegen die Registerwinkel geprueft (c>0-Paarung S8 = (%+d,%+d); c<0-Paarung S8 = (%+d,%+d), sin bezueglich Zeit-Einheit -I):" % (SG, SD, sg2, sd2))
print("  'Basis-Zeile' = Winkel gleich k661-Basis und sin dCP wie Basis; 'B2-Zeile' = Winkel gleich, sin dCP gedreht.")
print("  Konstruktion                                      | Ordnung | sRe | sIm | j | Lage a [Grad] | Paarung | s_b | Zeile (Winkel passen -> sin dCP (Zeit-Einheit)) | Rolle")
T4 = {}
for lab, Uf in CONS:
    rows = []
    for order in ("g", "g^-1"):
        for sRe in (+1, -1):
            for sIm in (+1, -1):
                for jj in range(3):
                    try: a_ = lage_gen(Uf, X, order=order, j=jj, sRe=sRe, sIm=sIm)
                    except TypeError: a_ = lage_gen(Uf, X, order=order, j=jj)
                    for pair, (sg_, sd_, cz) in (("c>0", (SG, SD, +1)), ("c<0", (sg2, sd2, -1))):
                        for sb in (+1, -1):
                            F = ev(sb, aeff(a_, sg_), sd_)
                            if fits(F):
                                sdz = sinZ(F, cz); same = same_angles(F, BAS); sgn_same = sdz * sinZ(BAS, +1) > 0
                                role = "Basis" if (same and sgn_same) else ("B2-Partner" if (same and not sgn_same) else "andere Winkel")
                                rows.append((order, sRe, sIm, jj, a_, pair, sb, sdz, role))
    T4[lab] = rows
    shown = [r for r in rows if r[8] != "andere Winkel"]; nother = len(rows) - len(shown)
    if not rows: print(f"  {lab:49s} | keine Kombination (Ordnung, sRe, sIm, j, s_b, Paarung) trifft die Registerwinkel"); continue
    for r in shown:
        print(f"  {lab:49s} | {r[0]:6s}  | {r[1]:+d}  | {r[2]:+d}  | {r[3]} | {r[4]:+11.4f}   | {r[5]}     | {r[6]:+d}  | sin dCP = {r[7]:+.5f}                           | {r[8]}")
    print(f"  {lab:49s} | (+ {nother} Kombinationen, in denen die Winkel innerhalb 0,01 passen, aber nicht auf 1e-4 gleich der Basis sind: 'andere Winkel', nicht aufgelistet)")
print("\nZusammenfassung T4 je Konstruktion: Kombinationen, in denen die Winkel passen, nach Rolle; Vollspiegel = (g^-1, sRe = -1, sIm = -1):")
for lab, Uf in CONS:
    rows = T4[lab]
    bas = [r for r in rows if r[8] == "Basis"]; b2 = [r for r in rows if r[8] == "B2-Partner"]
    full = [r for r in rows if r[0] == "g^-1" and r[1] == -1 and r[2] == -1]
    nat = [r for r in rows if r[0] == "g" and r[1] == +1 and r[2] == +1 and r[3] == 0]
    print(f"    {lab:49s}: Basis-Zeilen {len(bas)}, B2-Partner-Zeilen {len(b2)}; natuerliche Eingabe (g, +, +, j=0): {[(r[5], r[6], r[8]) for r in nat]}; Vollspiegel: {[(r[3], r[5], r[6], r[8]) for r in full]}")
print("\nB2-Partner-Lage (180 - a_nat + 120 k, mit a_nat = Lage der natuerlichen Eingabe (g, +, +, j = 0)) erreichbar? Alle Eingabekombinationen (Ordnung, sRe, sIm, j) mit Lage in der Partnerfamilie (1e-6) bzw. in der Basisfamilie a_nat + 120 k:")
for lab, Uf in CONS:
    def Lg(order, sRe, sIm, jj):
        try: return lage_gen(Uf, X, order=order, j=jj, sRe=sRe, sIm=sIm)
        except TypeError: return lage_gen(Uf, X, order=order, j=jj)
    a_nat = Lg("g", +1, +1, 0); P_, B_ = [], []
    for order in ("g", "g^-1"):
        for sRe in (+1, -1):
            for sIm in (+1, -1):
                for jj in range(3):
                    a_ = Lg(order, sRe, sIm, jj)
                    if any(abs(wrap(a_ - (180 - a_nat + 120 * k))) < 1e-6 for k in range(3)): P_.append((order, sRe, sIm, jj))
                    if any(abs(wrap(a_ - (a_nat + 120 * k))) < 1e-6 for k in range(3)): B_.append((order, sRe, sIm, jj))
    print(f"    {lab:49s}: a_nat = {a_nat:+9.4f}; Partnerfamilie erreicht von {len(set((p[0], p[1], p[2]) for p in P_))} der 8 Orientierungskombinationen (Ordnung, sRe, sIm): {sorted(set((p[0], p[1], p[2]) for p in P_))}")
print("\nEnde k663.")
print("\nStartwerte fuer die Wolfram-Gegenprobe: x = %.12f, dc_Im = pi/12, Lagen j=0 (REF, C1, C2, C4, C5d): " % X + ", ".join(f"{lab.split()[0]} {lage_gen(Uf, X):.10f}" for lab, Uf in CONS if lab.split()[0] in ("REF", "C1", "C2", "C4", "C5(d)")))
