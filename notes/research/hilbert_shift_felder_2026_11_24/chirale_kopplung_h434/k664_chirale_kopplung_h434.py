"""k664 (H434): Legt eine chirale Kopplung der Sektoren durch G die relative Orientierung B2 fest? T1-T4 gemaess Vorab_H434.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k664_chirale_kopplung_h434.py > k664_out.txt
Wiederverwendet (exec der Definitionen ohne deren Ausgaben): k552 (G, L8, R8, C, Fluss S), k661 (Modell ev, Lage edge_amp/lage_of, S8, Basis/B2), k517 (u, Imat, rot), k663-Aufbau (fields_dc, lage_gen).
Darstellung: reeller 16-dim Sedenionen-Vektor (Kern 1, e8; Richtungen = C^7), Feld u(phi, n) = (cos phi n, sin phi n); komplexe Struktur I = Phase e^{I pi/2} (rot(pi/2) auf den
  Richtungen, auf dem Kern e8-Drehung). Hermitesches Skalarprodukt <a,b> = a.b + i (I a).b (antilinear in a, linear in b; <a,Ib> = i<a,b>, geprueft).
Parametrisierung der 'Orientierungen' (T1):
  Flussrichtung Re sRe = +-1: Re-Feldphase dc = sRe * dc_Re/kappa' (Z01-Lesart: kappa' = 2, also dc = sRe*(pi/6 - x)/2 = Strom-Lesart kappa = 1 aus k662; Fluss-literal: dc = sRe*(pi/6 - x), kappa = 2).
  Flussrichtung Im sIm = +-1: Im-Kette delta_I = sIm * pi/12. Sie aendert die Lage a des Re-Sektors nicht; sie waehlt die S8-Paarung (sIm=+1: c>0, S8 = (SG,SD), sin dCP Zeit-Einheit +; sIm=-1: c<0 (Spiegel, H426/k662),
  S8 = (sg2,sd2), sin dCP mit Faktor c = -1). Annahme, siehe Bericht.
  Reihenfolge der Re-Felder (g: Orte 0,1,2; g^-1: Orte 0,2,1), Klasse j = 0,1,2.
Rolle: 'Basis' = Winkel auf 1e-4 gleich k661-Basis und sin dCP wie Basis; 'Partner' = Winkel gleich, sin dCP gedreht; 'passt(0,01)' = Winkel innerhalb 0,01 von den Daten, aber nicht exakt Basis-Winkel; 'keins'.
"""
import contextlib, io, math, os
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
p61 = os.path.join(base, "b2_bahn_woerterbuch_h431", "k661_b2_bahn_h431.py")
n61 = run(load(p61, 'print("\\nEnde k661.")'), "k661defs", p61)
p17 = os.path.join(base, "bilder_zusammen_h300", "k517_test_h300.py")
n17 = run(open(p17).read().split("rng = np.random")[0], "k517defs", p17)
G = n52["G"]; L8 = n52["L8"]; R8 = n52["R8"]; Cm = n52["C"]
u = n61["u"]; N3 = n61["N3"]; mul = n61["mul"]; DATA = n61["DATA"]; S8 = n61["S8"]; X = n61["X"]; A0 = n61["A0"]; SG, SD = n61["SG"], n61["SD"]
ev = n61["ev"]; aeff = n61["aeff"]; fits = n61["fits"]; line = n61["line"]; same_angles = n61["same_angles"]
edge_amp = n61["edge_amp"]; lage_of = n61["lage_of"]; wrap = n61["wrap"]; BAS = n61["BAS"]; B2 = n61["B2"]
rot = n17["rot"]
deg = np.degrees; sg2, sd2 = S8[-1]
POS = {"g": {0: 0, 1: 1, 2: 2}, "g^-1": {0: 0, 2: 1, 1: 2}}
D_IM = math.pi / 12
def dc_Re(x): return math.pi / 6 - x
def z01(x): return -30.0 - deg(x) / 2
def fields_dc(dc, order="g", j=0): return [u(2 * math.pi * (POS[order][m] + j) / 3 - dc, N3[m]) for m in range(3)]
def cv_of(U): return np.array([y[0] for y in edge_amp(U)])
def Ure(x, kap, sRe, order, j): return fields_dc(sRe * dc_Re(x) / (2.0 / kap), order, j)       # kap = 1: dc = dc_Re/2 (Z01-Lesart); kap = 2: dc = dc_Re (Fluss-literal)
def lage(kap, sRe, order, j): return lage_of(cv_of(Ure(X, kap, sRe, order, j)) - cv_of(Ure(0.0, kap, sRe, order, j)))[0]
def fam(a, tol=2e-3):
    out = []
    for k in range(3):
        if abs(wrap(a - (z01(X) + 120 * k))) < tol: out.append(f"Z01+{120*k}")
        if abs(wrap(a - (180 - z01(X) + 120 * k))) < tol: out.append(f"180-Z01+{120*k}")
    return out if out else ["sonst"]
def sinZ(F, c): return c * F["ang"]["sd"]
SIN_BAS = sinZ(BAS, +1)
def pair(sIm): return (SG, SD, +1) if sIm > 0 else (sg2, sd2, -1)
def rows(kap, sRe, sIm, order, j):
    """Liste von (s_b, Rolle, F, sin) fuer die s_b, die die Winkel (0,01) treffen; leer = keins."""
    a = lage(kap, sRe, order, j); sg_, sd_, cz = pair(sIm); out = []
    for sb in (+1, -1):
        F = ev(sb, aeff(a, sg_), sd_)
        if fits(F):
            sz = sinZ(F, cz); sa = same_angles(F, BAS)
            role = ("Basis" if sz * SIN_BAS > 0 else "Partner") if sa else "passt(0,01)"
            out.append((sb, role, F, sz))
    return a, out
def fmt(a, rs):
    if not rs: return "keins"
    return "; ".join(f"s_b {r[0]:+d}: {r[1]} (sin dCP {r[3]:+.5f}, max.Abw. {max(abs(r[2]['ang'][k] - DATA[k]) for k in ('s12','s13','s23')):.5f})" for r in rs)
def mirror(sRe, sIm, order, j): return (-sRe, -sIm, "g^-1" if order == "g" else "g", (-j) % 3)   # K = komplexe Konjugation der Felder (k -> -k, Phasen -> -Phasen)

print("=" * 128); print("H434 (k664)  Chirale Kopplung der Sektoren durch G: T1-T4 gemaess Vorab_H434.md (ohne Urteil)"); print("=" * 128)
print(f"S8 (k659): c>0: (s, sign delta_e) = {S8[+1]}; c<0: {S8[-1]}; x = phi = {X:.10f} rad = {deg(X):.5f} Grad; Z01 = {A0:.5f}; 180 - Z01 = {180 - A0:.5f}")
print(f"Kontrolle: Basis passt {fits(BAS)} (sin dCP {SIN_BAS:+.5f}), B2 passt {fits(B2)} (sin dCP {sinZ(B2, +1):+.5f}), gleiche Winkel {same_angles(BAS, B2)}")
print("Aufbau: Re-Felder U_m = u(2 pi (pos(m)+j)/3 - sRe*dc, n_m), m = 0,1,2 (Kopien n_m = e1, e2, e4), 16-dim reell; dc = (pi/6 - x)/2 (kappa = 1, Z01-Lesart) bzw. pi/6 - x (kappa = 2, Fluss-literal).")
print("Lage a = lage_of(Kantenstrom(x) - Kantenstrom(0)) wie k663; 'Flussrichtung Im' waehlt nur die S8-Paarung (c>0 / c<0) und das Vorzeichen c in sin dCP (Annahme).")

# =============================================================================== T1
print("\n" + "=" * 128 + "\nT1  Volle Tabelle: Flussrichtung Re, Flussrichtung Im, Reihenfolge (g, g^-1), j = 0,1,2\n" + "=" * 128)
T1 = {}
for kap, kname in ((1, "kappa = 1 (Z01-Lesart, dc = +-(pi/6-x)/2; Basis aus k662/k663 C1)"), (2, "kappa = 2 (Fluss-literal H432, dc = +-(pi/6-x); nur zur Kontrolle, trifft Z01 nicht)")):
    print(f"\n--- {kname} ---")
    print("  sRe | sIm | Reihenf. | j | Lage a [Grad] | Familie (Z01/Partner)      | Ergebnis (s_b: Rolle, sin dCP Zeit-Einheit)")
    for order in ("g", "g^-1"):
        for sRe in (+1, -1):
            for sIm in (+1, -1):
                for j in range(3):
                    a, rs = rows(kap, sRe, sIm, order, j); T1[(kap, sRe, sIm, order, j)] = (a, rs)
                    print(f"  {sRe:+d}  | {sIm:+d}  | {order:6s}   | {j} | {a:+12.5f}  | {str(fam(a)):26s} | {fmt(a, rs)}")
    nb = sum(1 for k_, (a, rs) in T1.items() if k_[0] == kap for r in rs if r[1] == "Basis"); npt = sum(1 for k_, (a, rs) in T1.items() if k_[0] == kap for r in rs if r[1] == "Partner")
    npt2 = sum(1 for k_, (a, rs) in T1.items() if k_[0] == kap for r in rs if r[1] == "passt(0,01)")
    print(f"  Zaehlung kappa = {kap}: Eintraege Basis {nb}, Partner {npt}, passt(0,01) mit anderen Winkeln {npt2} (von 48 Kombinationen)")
print("\nPartner-Eintraege (kappa = 1) im Klartext, alle Realisierungen (Winkel auf 1e-4 gleich k661-Basis, sin dCP gedreht):")
for k_, (a, rs) in T1.items():
    if k_[0] == 1:
        for r in rs:
            if r[1] == "Partner": print(f"    sRe {k_[1]:+d}, sIm {k_[2]:+d}, {k_[3]}, j = {k_[4]}: a = {a:+.5f} ({fam(a)}), s_b {r[0]:+d}, sin dCP {r[3]:+.5f}")
print("Basis-Eintraege (kappa = 1):")
for k_, (a, rs) in T1.items():
    if k_[0] == 1:
        for r in rs:
            if r[1] == "Basis": print(f"    sRe {k_[1]:+d}, sIm {k_[2]:+d}, {k_[3]}, j = {k_[4]}: a = {a:+.5f} ({fam(a)}), s_b {r[0]:+d}, sin dCP {r[3]:+.5f}")
print("Eintraege 'passt(0,01)' mit anderen Winkeln (kappa = 1):")
for k_, (a, rs) in T1.items():
    if k_[0] == 1:
        for r in rs:
            if r[1] == "passt(0,01)": print(f"    sRe {k_[1]:+d}, sIm {k_[2]:+d}, {k_[3]}, j = {k_[4]}: a = {a:+.5f} ({fam(a)}), s_b {r[0]:+d}, sin dCP {r[3]:+.5f}, Winkel: {line(r[2])}")

# =============================================================================== T2
print("\n" + "=" * 128 + "\nT2  Gemeinsame Hand: gleiches Flussvorzeichen beider Sektoren (sRe = sIm), Reihenfolge g (H432), j frei\n" + "=" * 128)
for kap in (1, 2):
    for s in (+1, -1):
        print(f"\n  kappa = {kap}, sRe = sIm = {s:+d}, Reihenfolge g ({'Fluss +G beider Sektoren' if s > 0 else 'Fluss -G beider Sektoren'}):")
        for j in range(3):
            a, rs = T1[(kap, s, s, "g", j)]
            print(f"    j = {j}: a = {a:+10.5f} {str(fam(a)):22s} -> {fmt(a, rs)}")
        ents = [(j, r) for j in range(3) for r in T1[(kap, s, s, "g", j)][1]]
        print(f"    Eintraege: {len(ents)}; davon Basis {sum(1 for e in ents if e[1][1]=='Basis')}, Partner {sum(1 for e in ents if e[1][1]=='Partner')}, passt(0,01) andere Winkel {sum(1 for e in ents if e[1][1]=='passt(0,01)')}; "
              f"verschiedene s_b: {sorted(set(e[1][0] for e in ents))}; verschiedene sin-dCP-Vorzeichen: {sorted(set(int(np.sign(e[1][3])) for e in ents))}")
print("\nErreichbarkeit des Partners (kappa = 1, Winkel exakt gleich Basis, sin dCP gedreht) mit gleicher Hand:")
for s in (+1, -1):
    partners = [(j, r[0]) for j in range(3) for r in T1[(1, s, s, "g", j)][1] if r[1] == "Partner"]
    print(f"    sRe = sIm = {s:+d}, g: Partner ueber irgendein j: {partners if partners else 'nein'}")
print("  Toleranzweite (0,01) statt exakt: Eintraege 'passt(0,01)' mit gedrehtem sin dCP unter gleicher Hand (+,+,g):")
for j in range(3):
    for r in T1[(1, +1, +1, "g", j)][1]:
        if r[1] == "passt(0,01)": print(f"    j = {j}, s_b {r[0]:+d}: sin dCP {r[3]:+.5f} (Basis {SIN_BAS:+.5f}); Winkelabweichung von der Basis: " + ", ".join(f"{k}: {r[2]['ang'][k]-BAS['ang'][k]:+.5f}" for k in ('s12','s13','s23','Ue1')))
print("Konjugation K (komplexe Konjugation der Felder, k -> -k): Abbildung (sRe, sIm, Reihenf., j) -> (-sRe, -sIm, andere Reihenf., -j mod 3); Kontrolle: K = C = diag(1^8,-1^8) auf den Feldern:")
Cm_ok = True
for order in ("g", "g^-1"):
    for j in range(3):
        for sRe in (+1, -1):
            Ua = Ure(X, 1, sRe, order, j); _, _, o2, j2 = mirror(sRe, +1, order, j)
            Ub = Ure(X, 1, -sRe, o2, j2)
            Cm_ok &= max(np.abs(Cm @ Ua[m] - Ub[m]).max() for m in range(3)) < 1e-12
print(f"    C U_m(sRe, order, j) = U_m(-sRe, flip(order), -j) fuer alle 12 Faelle: {Cm_ok}")
print("  K-Bild der Basis- und Partner-Eintraege (kappa = 1):")
for k_, (a, rs) in T1.items():
    if k_[0] == 1:
        for r in rs:
            if r[1] in ("Basis", "Partner"):
                sRe, sIm, order, j = k_[1:]; m_ = mirror(sRe, sIm, order, j); a2, rs2 = T1[(1,) + m_]
                same_s = [(q[0], q[1]) for q in rs2]
                print(f"    {r[1]:7s} (sRe {sRe:+d}, sIm {sIm:+d}, {order}, j {j}, s_b {r[0]:+d}) --K--> (sRe {m_[0]:+d}, sIm {m_[1]:+d}, {m_[2]}, j {m_[3]}): Lage {a2:+.4f} (gleich: {abs(wrap(a2 - a)) < 1e-9}), Eintraege {same_s}")

# =============================================================================== T3
print("\n" + "=" * 128 + "\nT3  W = <V_Re, G V_Im> (dazu L(e8), R(e8) statt G) fuer Basis und Partner-Realisierungen\n" + "=" * 128)
Imx = rot(math.pi / 2); Imx[0, 0] = Imx[8, 8] = 0.0; Imx[8, 0] = 1.0; Imx[0, 8] = -1.0   # I = e^{I pi/2} auf den Richtungen, e8-Drehung auf dem Kern
print(f"Komplexe Struktur I: I^2 = -1: {np.allclose(Imx @ Imx, -np.eye(16))}, I antisymmetrisch: {np.allclose(Imx, -Imx.T)}; I u(phi,n) = u(phi+pi/2,n): {np.allclose(Imx @ u(0.3, N3[0]), u(0.3 + math.pi/2, N3[0]))}")
def herm(a, b): return complex(a @ b, (Imx @ a) @ b)
print(f"Hermitesch <a,Ib> = i<a,b> (Stichprobe): {abs(herm(u(0.3, N3[0]), Imx @ u(0.7, N3[1])) - 1j * herm(u(0.3, N3[0]), u(0.7, N3[1]))) < 1e-12}")
for nm, Op in (("G", G), ("L(e8)", L8), ("R(e8)", R8)):
    print(f"  {nm}: antisymmetrisch (G, L, R sind es auf den Richtungen): {np.allclose(Op, -Op.T)}; [Op, I] = {np.abs(Op @ Imx - Imx @ Op).max():.3f} (0 = komplex-linear); Op u(phi, n) = ? G u = (1/2) L(e8) u auf Richtungen: |G u - L8 u/2| = {np.abs(G @ u(0.3, N3[0]) - 0.5 * L8 @ u(0.3, N3[0])).max():.1e}")
def Vim(sIm, order_im="g"): return fields_dc(sIm * D_IM, order_im, 0)
def Wval(VR, VI, Op): return sum(herm(a, Op @ b) for a, b in zip(VR, VI))
def Wper(VR, VI, Op): return [herm(a, Op @ b) for a, b in zip(VR, VI)]
print("V_Re = (U_0, U_1, U_2) wie T1 (kappa = 1); V_Im = Im-Kette (H425/H430): U_m = u(2 pi pos(m)/3 - sIm*pi/12, n_m), Reihenfolge g, j = 0 (Basis: sIm = +1). W = sum_m <V_Re,m, Op V_Im,m>.")
print("Variante (i): V_Im immer Ordnung g, j = 0 (Im-Sektor natuerlich, Spiegel des Im-Sektors = sIm -> -sIm, Ordnung g^-1);  Variante (ii): V_Im mit derselben Reihenfolge wie V_Re.")
def real_cases():
    out = []
    for k_, (a, rs) in T1.items():
        if k_[0] == 1:
            for r in rs:
                if r[1] in ("Basis", "Partner"): out.append((r[1], k_[1], k_[2], k_[3], k_[4], r[0], a))
    return out
CASES = real_cases()
print("  Rolle   | sRe | sIm | Reihenf. | j | s_b | Op     | Var | W = Re + i Im                 | |W|      | Phase [Grad] | Pro-Kopie (m = 0,1,2)")
W_STORE = {}
for role, sRe, sIm, order, j, sb, a in CASES:
    VR = Ure(X, 1, sRe, order, j)
    for var, VI in (("i", Vim(sIm, "g" if sIm > 0 else "g^-1")), ("ii", Vim(sIm, order))):
        for nm, Op in (("G", G), ("L(e8)", L8), ("R(e8)", R8)):
            w = Wval(VR, VI, Op); W_STORE[(role, sRe, sIm, order, j, var, nm)] = w
            print(f"  {role:7s} | {sRe:+d}  | {sIm:+d}  | {order:6s}  | {j} | {sb:+d}  | {nm:6s} | {var:3s} | {w.real:+9.6f} {w.imag:+9.6f}i | {abs(w):.6f} | {deg(np.angle(w)) if abs(w)>1e-12 else float('nan'):+9.3f}  | {np.round(Wper(VR, VI, Op), 5).tolist()}")
print("\nKurzfassung W[G] (Variante i): Basis und Partner")
for role, sRe, sIm, order, j, sb, a in CASES:
    w = W_STORE[(role, sRe, sIm, order, j, "i", "G")]; wL = W_STORE[(role, sRe, sIm, order, j, "i", "L(e8)")]; wR = W_STORE[(role, sRe, sIm, order, j, "i", "R(e8)")]
    print(f"    {role:7s} (sRe {sRe:+d}, sIm {sIm:+d}, {order}, j {j}): W[G] = {w:.6f}, W[L] = {wL:.6f}, W[R] = {wR:.6f}")

# =============================================================================== T4
print("\n" + "=" * 128 + "\nT4  W unter gemeinsamem Spiegel (beide Sektoren, K = C = diag(1^8,-1^8) auf den Feldern) und unter Spiegel eines Sektors allein\n" + "=" * 128)
print("Spiegel eines Sektors = Neuaufbau mit (s -> -s, Reihenfolge gedreht, j -> -j) = Anwendung von C auf die Felder dieses Sektors (oben geprueft). G wird beim Spiegel (a) festgehalten, (b) zu -G (Fluss theta -> -theta) gemacht; beide Faelle gelistet.")
base_case = [c for c in CASES if c[0] == "Basis" and c[1:5] == (+1, +1, "g", 0)][0]
role, sRe, sIm, order, j, sb, a = base_case
VR = Ure(X, 1, sRe, order, j); VI = Vim(+1, "g")
def CF(V): return [Cm @ f for f in V]
print("  Ausgangspunkt Basis (sRe +, sIm +, g, j 0):")
for nm, Op in (("G", G), ("L(e8)", L8), ("R(e8)", R8)):
    w0 = Wval(VR, VI, Op); wj = Wval(CF(VR), CF(VI), Op); wr = Wval(CF(VR), VI, Op); wi = Wval(VR, CF(VI), Op)
    wj_m = Wval(CF(VR), CF(VI), -Op)
    print(f"    Op = {nm:6s}: W(Basis) = {w0:.6f}; gemeinsamer Spiegel W(CV_Re, Op CV_Im) = {wj:.6f}; mit -Op: {wj_m:.6f}; nur Re gespiegelt = {wr:.6f}; nur Im gespiegelt = {wi:.6f}")
    print(f"             |W|: Basis {abs(w0):.6f}, gemeinsam {abs(wj):.6f}, nur Re {abs(wr):.6f}, nur Im {abs(wi):.6f};  W(gemeinsam) = W(Basis)? {abs(wj - w0) < 1e-9}; = conj(W)? {abs(wj - np.conj(w0)) < 1e-9}; = -W? {abs(wj + w0) < 1e-9}; = -conj(W)? {abs(wj + np.conj(w0)) < 1e-9} (Im W und |W| invariant, Re W wechselt); mit -Op gleich W? {abs(wj_m - w0) < 1e-9}")
print("  Per Neuaufbau (T1-Parameter) statt C: Spiegel = (sRe,sIm,order,j) -> mirror: ")
for role_, sRe_, sIm_, order_, j_, sb_, a_ in CASES:
    m_ = mirror(sRe_, sIm_, order_, j_); VRm = Ure(X, 1, m_[0], m_[2], m_[3]); VIm = Vim(m_[1], "g" if m_[1] > 0 else "g^-1")
    VR_ = Ure(X, 1, sRe_, order_, j_); VI_ = Vim(sIm_, "g" if sIm_ > 0 else "g^-1")
    print(f"    {role_:7s} (sRe {sRe_:+d}, sIm {sIm_:+d}, {order_}, j {j_}): W[G] = {Wval(VR_, VI_, G):.6f} -> W[G] nach K beider Sektoren (Neuaufbau, G fest) = {Wval(VRm, VIm, G):.6f}; Rolle des K-Bildes in T1: {[q[1] for q in T1[(1,) + m_][1]]}")
print("  Spiegel eines Sektors allein: Basis -> Partner? (T1, kappa = 1, nur Re gespiegelt: (sRe -> -sRe, order g -> g^-1 ... ) aus H433: Partner = (g, sRe = -1, j = 1) und (g^-1, +, j = 2) ueber sIm = +1):")
for lab, (sRe_, sIm_, order_, j_) in (("Re allein, (g, -, +, j 1)", (-1, +1, "g", 1)), ("Re allein, (g^-1, +, +, j 2)", (+1, +1, "g^-1", 2))):
    a_, rs_ = T1[(1, sRe_, sIm_, order_, j_)]; VR_ = Ure(X, 1, sRe_, order_, j_); VI_ = Vim(sIm_, "g")
    print(f"    {lab}: Lage {a_:+.4f}, Rolle {[q[1] for q in rs_]}, W[G] = {Wval(VR_, VI_, G):.6f}, W[L] = {Wval(VR_, VI_, L8):.6f}, W[R] = {Wval(VR_, VI_, R8):.6f}")
print("\nHinweis T3/T4: W = -(3/2) i exp(i (phi_Im - phi_Re)), phi = Feldphase u(phi,n) (G = (1/2) L(e8) auf den Richtungen, komplex-linear), Summe ueber die drei Kopien; sie verschwindet, wenn die Orts-Reihenfolgen beider Sektoren verschieden sind (Z3-Mittel), Einzelspiegel gibt daher 0 (Z3-Mittelung, nicht Orientierungs-Unterscheidung).")
print("\nEnde k664.")
print("\nStartwerte fuer die Wolfram-Gegenprobe: x = %.12f; W[G] Basis (i) = %s; Lagen kappa=1 (g, sRe +, j 0..2): %s" % (X, np.round(W_STORE[("Basis", 1, 1, "g", 0, "i", "G")], 12), [round(lage(1, +1, "g", j), 8) for j in range(3)]))
