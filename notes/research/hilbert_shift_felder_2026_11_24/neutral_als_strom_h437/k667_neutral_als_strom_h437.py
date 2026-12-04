"""k667 (H437): Sind die neutralen Felder die Kantenstroeme des geladenen Sektors? T1-T4 gemaess Vorab_H437.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k667_neutral_als_strom_h437.py > k667_out.txt
Wiederverwendet (exec der Definitionen ohne deren Ausgaben): k552 (Fluss S, com, Pruefgleichung), k661 (Modell, edge_amp, lage_of, S8, Basis/B2), k517 (u, N3, mul, cross),
  k660 (build, tN), k655 (kernang, n3_of), k664 (fields_dc, cv_of, Ure; Basis/Partner-Logik wie rows()).
Begriffe:
  Geladene Kette (Im, H430/H427): U_k = u(2 pi (pos(k)+jI)/3 - dI, n_k), n_k = (e1, e2, e4), dI = +pi/12 (Baum), Reihenfolge g (pos = k), Klasse jI = 0 (Feldphasen-Etikett; die H430-Klasse
    der Matrixphase d = 225 Grad ist eine andere Ebene, siehe Bericht).
  Kantenstrom (Kopie k <-> Kante gegenueber Ort k, H263/H264): J_k = [U_{k+1}, U_{k+2}] = U_{k+1} U_{k+2} - U_{k+2} U_{k+1} (zyklisch, Reihenfolge g), roh, ohne Normierung.
  Re-Feld am Re-Baum (k662, Basis j = 0): V_k = u(2 pi (pos(k)+j)/3 - sRe*dcV, n_k); Fluss-literal dcV = pi/6 (Re-Baum theta = pi/3, kappa = 2), Z01-Lesart dcV = pi/12 (kappa = 1).
  Richtung des Stroms: n'_k = (n_{k+1} x n_k+2)/|.| (H264), n'_k ist im allgemeinen NICHT n_k. Deshalb zwei Vergleiche:
    (i)  roh im R^16: J_k gegen V_k (gleiche Richtung n_k verlangt);
    (ii) mit Richtungs-Etikett P (orthogonal, P n_k = n'_k; kein Automorphismus, siehe Ausgabe; P (+) P auf den beiden Haelften).
  Rest: nach bestmoeglicher positiver Normierung lam >= 0 (gemeinsam fuer k = 0,1,2) |J_k - lam V_k|, je Komponente (max) und relativ (Norm).
  Lage a(x) = lage_of(cv(U(x)) - cv(U(0))), cv = Kantenstrom-Amplituden c_ab = J-Komponente entlang n_a x n_b (k661, k663-Aufbau). Zielwert Z01: a = -30 Grad - x/2 (x in Grad).
"""
import contextlib, io, math, os
import numpy as np
np.set_printoptions(linewidth=220, suppress=True, precision=6)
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
com = n52["com"]; CF = n52["CF"]; EDGES = n52["EDGES"]; NONCOL = n52["NONCOL"]; cases = n52["cases"]; KERN = n52["KERN"]; R8 = n52["R8"]
u = n61["u"]; N3 = n61["N3"]; mul = n61["mul"]; cross = n61["cross"]; DATA = n61["DATA"]; S8 = n61["S8"]; X = n61["X"]; A0 = n61["A0"]; SG, SD = n61["SG"], n61["SD"]
ev = n61["ev"]; aeff = n61["aeff"]; fits = n61["fits"]; line = n61["line"]; same_angles = n61["same_angles"]
edge_amp = n61["edge_amp"]; lage_of = n61["lage_of"]; wrap = n61["wrap"]; BAS = n61["BAS"]; B2 = n61["B2"]
tN = n60["tN"]; kernang = n55["kernang"]; n3_of = n55["n3_of"]
fields_dc = n64["fields_dc"]; cv_of = n64["cv_of"]; sinZ = n64["sinZ"]; SIN_BAS = n64["SIN_BAS"]; fam64 = n64["fam"]
deg = np.degrees; rad = np.radians
D_IM = math.pi / 12; PI6 = math.pi / 6
sg2, sd2 = S8[-1]
def z01(x): return -30.0 - deg(x) / 2
def dadx(f, x, h=1e-6): return (f(x + h) - f(x - h)) / (2 * h) / (180 / math.pi)
XGRID = sorted({round(float(v), 10) for v in list(np.linspace(0.030, 0.050, 9)) + [X, 0.04478, 0.0388, 0.0404]})
POS = {"g": {0: 0, 1: 1, 2: 2}, "g^-1": {0: 0, 2: 1, 1: 2}}
nrm = np.linalg.norm

# ------------------------------------------------------------------------------------------------ Hilfsfunktionen
def Jcur(U, sh=0, rev=False, anti=False):
    """J_k = [U_{k+1+sh}, U_{k+2+sh}] (rev: Reihenfolge vertauscht; anti: Antikommutator), k = 0,1,2 (Index zyklisch)."""
    out = []
    for k in range(3):
        a, b = U[(k + 1 + sh) % 3], U[(k + 2 + sh) % 3]
        if rev: a, b = b, a
        out.append(mul(a, b) + mul(b, a) if anti else mul(a, b) - mul(b, a))
    return out
def dirs_cross():
    """n'_k = n_{k+1} x n_{k+2} / |.| (8-dim, H264)."""
    out = []
    for k in range(3):
        d = cross(N3[(k + 1) % 3], N3[(k + 2) % 3])[:8]; out.append(d / nrm(d))
    return out
NP = dirs_cross()
def field_params(Y, d):
    """Y (16) = A (cos ph d, sin ph d) + Rest; Rueckgabe (A, ph[Grad], Rest-Norm)."""
    c, s = Y[:8] @ d, Y[8:] @ d
    return math.hypot(c, s), deg(math.atan2(s, c)), nrm(Y - np.concatenate([c * d, s * d]))
def build_O():
    """Oktonion-Automorphismus O mit O n_k = n'_k (k = 0,1,2) ueber das Erzeugendensystem (a, b, c) = (n0, n1, n2), Worte 1, a, b, ab, c, ac, bc, (ab)c. None, falls kein Automorphismus."""
    def words(a, b, c):
        one = np.zeros(16); one[0] = 1.0
        ab = mul(a, b); return [one, a, b, ab, c, mul(a, c), mul(b, c), mul(ab, c)]
    n = [np.concatenate([x, np.zeros(8)]) for x in NP]; W0 = words(*[N3[k] for k in range(3)]); W1 = words(*n)
    B0 = np.array([w[:8] for w in W0]).T; B1 = np.array([w[:8] for w in W1]).T
    ok0 = np.allclose(B0.T @ B0, np.eye(8)); ok1 = np.allclose(B1.T @ B1, np.eye(8))
    O = B1 @ B0.T; rng = np.random.default_rng(1); err = 0.0
    for _ in range(20):
        x = np.concatenate([rng.normal(size=8), np.zeros(8)]); y = np.concatenate([rng.normal(size=8), np.zeros(8)])
        Ox = np.concatenate([O @ x[:8], np.zeros(8)]); Oy = np.concatenate([O @ y[:8], np.zeros(8)]); err = max(err, nrm(mul(Ox, Oy)[:8] - O @ mul(x, y)[:8]))
    return O, ok0, ok1, err
O8, okB0, okB1, errO = build_O()
def assoc_norm(a, b, c):
    a, b, c = [np.concatenate([x[:8], np.zeros(8)]) for x in (a, b, c)]
    return float(nrm(mul(mul(a, b), c) - mul(a, mul(b, c))))
NPf = [np.concatenate([x, np.zeros(8)]) for x in NP]
# Ersatz fuer den (nicht existierenden) Automorphismus: orthogonale Abbildung P8 mit P8 n_k = n'_k, identisch auf dem Orthogonalkomplement (nur Richtungs-Etikett, KEIN Algebra-Automorphismus)
P8 = sum(np.outer(NP[k], N3[k][:8]) for k in range(3)) + (np.eye(8) - sum(np.outer(N3[k][:8], N3[k][:8]) for k in range(3)))
O16 = np.block([[P8, np.zeros((8, 8))], [np.zeros((8, 8)), P8]])
def best_rest(Js, Vs, shared=True):
    """Beste positive Normierung lam >= 0 (gemeinsam): Rest |J_k - lam V_k|. Rueckgabe lam, rel. Rest, max Komponente, Rest je Kopie (relativ zu |J_k|)."""
    num = sum(J @ V for J, V in zip(Js, Vs)); den = sum(V @ V for V in Vs); lam = max(0.0, num / den) if den > 0 else 0.0
    res = [J - lam * V for J, V in zip(Js, Vs)]
    nJ = sum(J @ J for J in Js)
    if nJ < 1e-24: return lam, 0.0, 0.0, [0.0, 0.0, 0.0]          # J = 0 (z. B. Antikommutator): Rest absolut 0, relativ nicht definiert
    rel = math.sqrt(sum(r @ r for r in res) / nJ)
    return lam, rel, max(np.abs(r).max() for r in res), [nrm(r) / nrm(J) for r, J in zip(res, Js)]
def Vre(dcV, sRe=+1, order="g", j=0): return fields_dc(sRe * dcV, order, j)
def lage_I(sig, x, order="g", j=0):
    """Lage a(x) der Kantenstrom-Amplituden der geladenen Felder u(2 pi (pos+j)/3 - sig*(pi/6 - x)/2, n)."""
    f = lambda xx: cv_of(fields_dc(sig * (PI6 - xx) / 2, order, j))
    return lage_of(f(x) - f(0.0))[0]
def classify_hit(f, xs=XGRID, tol_val=2e-6, tol_der=2e-5):
    vals = [wrap(f(x) - z01(x)) for x in xs]; ders = [dadx(f, x) + 0.5 for x in xs]
    return (max(abs(v) for v in vals) < tol_val and max(abs(d) for d in ders) < tol_der), max(abs(v) for v in vals), max(abs(d) for d in ders)
def rows_a(a, sIm=+1):
    """wie k664 rows(): s_b-Fit zu gegebener Lage a; Liste (s_b, Rolle, F, sin dCP)."""
    sg_, sd_, cz = (SG, SD, +1) if sIm > 0 else (sg2, sd2, -1); out = []
    for sb in (+1, -1):
        F = ev(sb, aeff(a, sg_), sd_)
        if fits(F):
            sz = sinZ(F, cz); sa = same_angles(F, BAS)
            out.append((sb, ("Basis" if sz * SIN_BAS > 0 else "Partner") if sa else "passt(0,01)", F, sz))
    return out
def fmt_rows(rs):
    return "keins" if not rs else "; ".join(f"s_b {r[0]:+d}: {r[1]} (sin dCP {r[3]:+.5f}, Abw. {max(abs(r[2]['ang'][k] - DATA[k]) for k in ('s12','s13','s23')):.5f})" for r in rs)
def fam(a, x=X): return fam64(a) if abs(x - X) < 1e-12 else "-"

print("=" * 124); print("H437 (k667)  Neutrale Felder als Kantenstroeme des geladenen Sektors: T1-T4 gemaess Vorab_H437.md (ohne Urteil)"); print("=" * 124)
print(f"x = phi = {X:.10f} rad = {deg(X):.5f} Grad; Z01(phi) = {z01(X):.6f} Grad; S8: c>0 {S8[+1]}, c<0 {S8[-1]}; Kontrolle Basis passt {fits(BAS)}, B2 passt {fits(B2)}")
print(f"Kanonische Kopien n_k = (e1, e2, e4) = N3: {all(np.allclose(N3[k], tN[k]) for k in range(3))}. Strom-Richtungen n'_k = n_k+1 x n_k+2 (Einheitsvektoren, 8-dim): ")
for k in range(3): print(f"   n'_{k} = {np.round(NP[k], 3)}  (Index {int(np.argmax(np.abs(NP[k])))}, Vorzeichen {np.sign(NP[k][np.argmax(np.abs(NP[k]))]):+.0f}); n_{k} = Index {int(np.argmax(np.abs(N3[k][:8])))}; n'_k . n_k = {float(NP[k] @ N3[k][:8]):+.3f}")
print(f"Oktonion-Automorphismus O mit O n_k = n'_k: Erzeugendensystem (1,a,b,ab,c,ac,bc,(ab)c) orthonormal fuer n: {okB0}, fuer n': {okB1}; Defekt O(xy) - O(x)O(y) = {errO:.1e} -> {'existiert' if errO < 1e-9 else 'existiert NICHT'}")
print(f"  Grund: Assoziator |(a b) c - a (b c)| der Kopien (n0, n1, n2) = {assoc_norm(*N3):.4f} (nicht assoziativ); der Stroeme (n'_0, n'_1, n'_2) = {assoc_norm(*NPf):.4f}; n'_0 n'_1 = {np.round(mul(NPf[0], NPf[1])[:8], 3).tolist()} (n'_2 = {np.round(NP[2], 3).tolist()})")
print("  Die Stroeme liegen damit auf einer assoziativen Dreiergruppe (Quaternion-Linie), die Kopien auf einer nicht-assoziativen: keine Algebra-Abbildung n_k -> n'_k.")
print("  Ersatz fuer Vergleich (ii): orthogonale Abbildung P (P n_k = n'_k, sonst Identitaet, KEIN Automorphismus) -> der Rest misst nur noch die Phasen (und den Betrag), nicht die Algebra.")

# ======================================================================================================= T1
print("\n" + "=" * 124 + "\nT1  Baum x = 0: J_k = [U_k+1, U_k+2] der geladenen Felder (dI = +pi/12, g, jI = 0) gegen Re-Felder V_k am Re-Baum\n" + "=" * 124)
U0 = fields_dc(D_IM, "g", 0); J0 = Jcur(U0)
print("(a) Zerlegung J_k = A (cos ph n'_k, sin ph n'_k) + Rest (16-dim roh, Y = U_k+1 U_k+2 - U_k+2 U_k+1); Phase ph in Grad:")
for k in range(3):
    A, ph, rest = field_params(J0[k], NP[k])
    print(f"    k = {k}: |J_k| = {nrm(J0[k]):.6f}, A = {A:.6f}, Phase ph = {ph:+9.4f} Grad (2 pi k/3 + 2 dI = {(120*k + 2*deg(D_IM)):+.4f} -> mod 360 {wrap(120*k + 2*deg(D_IM)):+.4f}), Rest ausserhalb der Feldform {rest:.2e}")
print("    Zum Vergleich Re-Feld V_k = u(2 pi k/3 - dcV, n_k): Phase 2 pi k/3 - dcV (Fluss-literal dcV = +30 Grad: 120k - 30; Z01-Lesart dcV = 15 Grad: 120k - 15).")
print("    -> Der Strom traegt die Phase +2 dI (mod 2 pi k/3), das Re-Feld des Flusses -dcV: gleiches Vorzeichen nur fuer sRe = -1 (Orientierung des Re-Flusses entgegen dem des geladenen Flusses).")
print("\n(b) Vergleich (i) roh im R^16 und (ii) mit Richtungsidentifikation O (O V_k, O (+) O), gemeinsame positive Normierung lam, Rest relativ / max Komponente / je Kopie:")
print("    dcV-Lesart                  | sRe | (i) roh: lam   rel.Rest  max|Komp| | (ii) mit O: lam   rel.Rest  max|Komp|  je Kopie")
T1 = {}
for lab, dcV in (("Fluss-literal dcV = pi/6 (kappa 2)", PI6), ("Z01-Lesart dcV = pi/12 (kappa 1)", D_IM), ("dcV = pi/3 (zum Test)", math.pi / 3)):
    for sRe in (+1, -1):
        V = Vre(dcV, sRe); r1 = best_rest(J0, V)
        r2 = best_rest(J0, [O16 @ v for v in V]) 
        T1[(lab, sRe)] = (r1, r2)
        print(f"    {lab:36s}| {sRe:+d}  | {r1[0]:.5f}  {r1[1]:.6f}  {r1[2]:.2e}   | {r2[0]:.5f}  {r2[1]:.3e}  {r2[2]:.2e}  {np.round(r2[3], 6).tolist()}")
print("    Kontrolle der Normierung: |J_k| = 2 |sin(pi/3)|... : |U_a||U_b| = 1 fuer Einheitsfelder, [u(p), u(q)] = 2 u_c(p x q) (H264) -> Betrag |J_k| = 2 (Rest-Anteil e8-Term entfaellt wegen p.q = 0)")
print("\n(c) Phasen der Re-Felder (Feldform bezueglich n_k) gegen Phase der Stroeme (bezueglich n'_k), Differenz Strom - Re (Grad):")
for lab, dcV, sRe in (("Fluss-literal sRe = +1", PI6, +1), ("Fluss-literal sRe = -1", PI6, -1), ("Z01-Lesart sRe = +1", D_IM, +1)):
    V = Vre(dcV, sRe); dif = []
    for k in range(3):
        _, phV, _ = field_params(V[k], N3[k][:8]); _, phJ, _ = field_params(J0[k], NP[k]); dif.append(wrap(phJ - phV))
    print(f"    {lab:26s}: Phasen V = {[float(round(field_params(V[k], N3[k][:8])[1], 3)) for k in range(3)]}, Phasen J = {[float(round(field_params(J0[k], NP[k])[1], 3)) for k in range(3)]}, Differenz {np.round(dif, 4).tolist()}")
print("\n(d) Zweite Ebene (Strom der Stroeme) als Kontrolle: K_k = [J_k+1, J_k+2] gegen [V_k+1, V_k+2], jeweils mit Fluss-literal dcV = pi/6, sRe = -1 (Phase passend) und sRe = +1; Rest nach bester positiver Normierung (roh):")
for sRe in (-1, +1):
    V = Vre(PI6, sRe); KJ = Jcur(J0); KV = Jcur(V); r = best_rest(KJ, KV); print(f"    sRe = {sRe:+d}: |K_k|(J) = {[float(round(nrm(k_), 4)) for k_ in KJ]}, |K_k|(V) = {[float(round(nrm(k_), 4)) for k_ in KV]}; lam {r[0]:.4f}, rel. Rest {r[1]:.4f}")
print("    (J_k liegt nicht in einer assoziativen Richtung zu n_k; die Stroeme der Stroeme sind eine zweite Ebene ohne eigene Rolle in H437 und nur zur Kontrolle.)")

# ======================================================================================================= T2
print("\n" + "=" * 124 + "\nT2  Klasse j des Re-Sektors: Re-Basis (Reihenfolge, j, sRe) mit Rest 0 gegen J_k (mit O)\n" + "=" * 124)
print("Re-Felder V_k = u(2 pi (pos(k) + j)/3 - sRe*dcV, n_k), alle Reihenfolgen g/g^-1, j = 0..2, sRe = +-1, dcV = pi/6 (Fluss-literal) und pi/12 (Z01-Lesart); Rest (ii) mit O:")
print("  dcV   | Reihenf. | sRe | j | lam      | rel.Rest   | Rest 0?")
zero = []
for dlab, dcV in (("pi/6 ", PI6), ("pi/12", D_IM)):
    for order in ("g", "g^-1"):
        for sRe in (+1, -1):
            for j in range(3):
                V = Vre(dcV, sRe, order, j); r = best_rest(J0, [O16 @ v for v in V])
                z = r[1] < 1e-9 and r[0] > 1e-9
                if z: zero.append((dlab, order, sRe, j, r[0]))
                print(f"  {dlab} | {order:6s}   | {sRe:+d}  | {j} | {r[0]:.5f}  | {r[1]:.3e}  | {z}")
print(f"Rest-0-Faelle (positive Normierung): {zero}")
print("Zusammenhang Klasse jI der geladenen Kette -> Klasse jRe des Stroms: Phase J_k = 2 pi k/3 + 2 pi jI/3 + 2 dI (aus theta_m = 2 pi (m+jI)/3 - dI, J_k Phase = -(theta_k+1 + theta_k+2)); Kontrolle numerisch:")
for jI in range(3):
    UJ = fields_dc(D_IM, "g", jI); JJ = Jcur(UJ); ph = [field_params(JJ[k], NP[k])[1] for k in range(3)]
    found = [(order, j) for order in ("g", "g^-1") for j in range(3) if best_rest(JJ, [O16 @ v for v in Vre(PI6, -1, order, j)])[1] < 1e-9]
    print(f"    jI = {jI}: Phasen J_k = {np.round(ph, 3).tolist()} Grad; passende Re-Basis (dcV = pi/6, sRe = -1): {found}")

# ======================================================================================================= T3
print("\n" + "=" * 124 + "\nT3  x != 0: geladene Felder bei Feldphase dI(x) = sig (pi/6 - x)/2 (Strom-Phase delta_nu = pi/6 - x), Lage der Kantenstroeme gegen Z01\n" + "=" * 124)
print("Strom(x) = Kantenstroeme [U_a, U_b] der geladenen Felder u(2 pi k/3 - dI(x), n_k) (= die Re-Felder J_k selbst); Lage a(x) = lage_of(Strom(x) - Strom(0)), Strom(0) bei dI = sig pi/12.")
print("x-Raster:", [round(v, 4) for v in XGRID])
print("  sig | j  | a(phi) [Grad] | Z01(phi)    | a - Z01      | da/dx(phi)  | da/dx Mittel [0,03;0,05] | max|a-Z01| Raster | Treffer | Familie")
T3 = {}
for sig in (+1, -1):
    for j in range(3):
        f = lambda x, sig=sig, j=j: lage_I(sig, x, "g", j); hit, mv, md = classify_hit(f); a_ = f(X); d_ = dadx(f, X)
        dm = float(np.mean([dadx(f, x) for x in np.linspace(0.03, 0.05, 9)])); T3[(sig, j)] = (a_, hit)
        print(f"  {sig:+d}  | {j}  | {a_:+12.6f}  | {z01(X):+10.5f}  | {wrap(a_ - z01(X)):+11.6f} | {d_:+10.7f} | {dm:+10.7f}               | {mv:10.2e}        | {str(hit):5s}   | {fam64(a_)}")
print("  Kleine x: " + "; ".join(f"x = {xx:.0e}: a = {lage_I(+1, xx):+9.4f} (Z01 {z01(xx):+9.4f})" for xx in (1e-4, 1e-3, 1e-2)))
sigO = lambda x: fields_dc((PI6 - x) / 2, "g", 0); kont = max(np.abs(np.array(sigO(X)) - np.array(fields_dc((PI6 - X) / 2, "g", 0))).max(), 0.0)
print("  Kontrolle: die geladenen Felder bei dI(x) = (pi/6 - x)/2 (sig = +1) sind dieselbe Feldkonfiguration wie k664 Ure(kappa = 1, sRe = +1, g, j) und k665 L1b; k665 L1b: a(phi) = -31.1338072932, Treffer ja.")
print("\ns_b-Fit und B2-Partner (wie k664: Basis = Winkel auf 1e-4 gleich k661-Basis; Partner = Winkel gleich, sin dCP gedreht; passt(0,01)); sIm = +1 (Kette c > 0, dI = +pi/12, S8 = (SG, SD)); Reihenfolge g:")
print("  sig | j | Lage a [Grad] | Familie                | Ergebnis")
for sig in (+1, -1):
    for j in range(3):
        a_ = T3[(sig, j)][0]; rs = rows_a(a_, +1)
        print(f"  {sig:+d}  | {j} | {a_:+12.5f}  | {str(fam64(a_)):22s} | {fmt_rows(rs)}")
print(f"  Zum Vergleich Basis: {line(BAS)}\n  B2                 : {line(B2)}")
print("  Gemeinsame Hand: das geladene Feld hat dI = +pi/12 (H427 Kettenbaum, Fluss vorwaerts), also sig = +1 (+G beider Sektoren, S6). sig = -1 waere Spiegelung der geladenen Kette (H426: dI = sign(c) dR, sIm = -1, g^-1); der Spiegel gibt dieselben Lagen:")
a_m = lage_I(-1, X, "g", 0); a_m2 = lage_I(+1, X, "g^-1", 0)
print(f"    sig = -1, g, j = 0: a = {a_m:+.5f}; sig = +1, g^-1, j = 0: a = {a_m2:+.5f}; S8-Paarung c<0 (sIm = -1): {fmt_rows(rows_a(a_m, -1))}")
print("\nHerkunft der x-Verschiebung: Suche im Bestand und Pruefung, ob die geladene Kette bei dI(x) = pi/12 - x/2 intakt bleibt:")
def pg_resid(delta, stride=1):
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
    U = [u(2 * math.pi * k / 3 - delta, tN[k]) for k in range(3)]; W = mul(mul(U[0], U[1]), U[2]); psi = kernang(mul(n3_of(tuple(tN)), W))
    return psi[0], psi[1]
print("  Pruefgleichung (H293: Rest^2 = cos^2(6 delta), loesbar nur bei delta = pi/12 + n pi/6; alle 1344 (N)-Faelle) und Kettenbaum (H425: K = 1/(3 cos^2 psi), Baum K = 2/3):")
for lab, dI in (("Bestand dI = pi/12", D_IM), ("dI(x = 0,03) = pi/12 - x/2", (PI6 - 0.03) / 2), ("dI(x = phi) = pi/12 - phi/2", (PI6 - X) / 2), ("dI(x = 0,05)", (PI6 - 0.05) / 2)):
    rmin, rmax, sol, n = pg_resid(dI, 1); psi, c2 = kette(dI)
    print(f"    {lab:30s} dI = {deg(dI):9.5f} Grad: Pruefgleichung Rest min/max {rmin:.5f}/{rmax:.5f} (|cos 6 dI| = {abs(math.cos(6 * dI)):.5f}), loesbar in {sol}/{n}; Kettenbaum psi = {psi:9.5f}, cos^2 psi = {c2:.6f}, K = {1 / (3 * c2):.6f} (Baum 2/3: {abs(1 / (3 * c2) - 2 / 3) < 1e-9})")
print("  Textsuche im Bestand, ob die geladene (Im-)Feldphase von x abhaengt (Treffer je Muster, Dateien unter hilbert_shift_felder_2026_11_24/ und v5_r*/ ohne H437):")
import glob, re
files = [f for f in glob.glob(os.path.join(base, "**", "*.md"), recursive=True) + glob.glob(os.path.join(base, "..", "v5_r*", "**", "*.md"), recursive=True) if "H437" not in f and "neutral_als_strom" not in f]
for pt in (r"Im-Sektor.{0,80}Versatz", r"Versatz.{0,80}Im-Sektor", r"geladen.{0,60}Versatz", r"delta_I\s*=\s*\+?pi/12\s*-", r"Versatz.{0,40}delta_nu.{0,60}Im-Feld"):
    hits = []
    for f in files:
        try: txt = open(f, encoding="utf-8").read()
        except Exception: continue
        for m in re.finditer(pt, txt): hits.append((os.path.relpath(f, base), txt[max(0, m.start() - 50):m.end() + 50].replace("\n", " ")))
    print(f"    Muster {pt!r}: {len(hits)} Treffer" + ("" if not hits else "; erste: " + " | ".join(f"{h[0]}: ...{h[1]}..." for h in hits[:2])))
print("  Im Bestand ist die geladene Feldphase pi/12 (H325 Teil A, fest; k660/k664: Im-Kette dI = +-pi/12 ohne x); x steht nur im Re-Versatz delta_nu = pi/6 - x (H173).")

# ======================================================================================================= T4
print("\n" + "=" * 124 + "\nT4  Fallen\n" + "=" * 124)
Uc = fields_dc(D_IM, "g", 0)
print("(a) Reihenfolge [U_k+2, U_k+1] = -J_k (Orientierung):")
Jr = Jcur(Uc, rev=True)
print(f"    Kontrolle [U_k+2, U_k+1] + [U_k+1, U_k+2] = 0: {max(nrm(a + b) for a, b in zip(Jr, J0)):.1e}; Phase J_rev,k = Phase J_k + 180 Grad (A -> -A): {[round(field_params(Jr[k], NP[k])[1], 3) for k in range(3)]}")
for lab, dcV in (("Fluss-literal dcV = pi/6", PI6), ("Z01-Lesart dcV = pi/12", D_IM)):
    for sRe in (+1, -1):
        r = best_rest(Jr, [O16 @ v for v in Vre(dcV, sRe)]); r0 = best_rest(J0, [O16 @ v for v in Vre(dcV, sRe)])
        print(f"    gegen V({lab}, sRe {sRe:+d}, g, j 0) mit O: Rest [U_k+2, U_k+1]: lam {r[0]:.4f} rel.Rest {r[1]:.4f}; Rest [U_k+1, U_k+2]: lam {r0[0]:.4f}, rel.Rest {r0[1]:.4f}")
print("    Lage bei x: Strom -> -Strom, also a -> a + 180 Grad (lage_of(-Delta)); B2 ist a -> 180 - a (H268/H428), nicht a + 180:")
a_f = lage_I(+1, X); a_r = wrap(a_f + 180.0); cvr = lambda xx: -cv_of(fields_dc((PI6 - xx) / 2, "g", 0)); a_rr = lage_of(cvr(X) - cvr(0.0))[0]
print(f"       a(J) = {a_f:+.6f}; a(-J) = {a_rr:+.6f} (= a + 180: {abs(wrap(a_rr - a_f - 180)) < 1e-9}); Z01 = {z01(X):+.6f}, 180 - Z01 = {180 - z01(X):+.6f}, Z01 + 180 = {wrap(z01(X) + 180):+.6f}; Familie {fam64(a_rr)}")
for sIm in (+1, -1):
    print(f"       s_b-Fit fuer a(-J) = {a_rr:+.4f} (sIm {sIm:+d}): {fmt_rows(rows_a(a_rr, sIm))}")
print("    Der aeff-Mechanismus: aeff(a, s) = a + 180 fuer s = -1; die Lage a + 180 mit s = -1 ist dieselbe effektive Lage wie a mit s = +1 -> der Fit-Raum enthaelt a + 180 nur ueber das globale Vorzeichen s (S8):")
for sIm in (+1, -1):
    sg_, sd_, cz = (SG, SD, +1) if sIm > 0 else (sg2, sd2, -1)
    print(f"       sIm {sIm:+d}: S8-Paarung (s, sign delta_e) = ({sg_:+d}, {sd_:+d}); aeff(a(J)) = {aeff(a_f, sg_):+.4f}, aeff(a(-J)) = {aeff(a_rr, sg_):+.4f}")
print("    Reihenfolge-Festlegung durch g: g n_k = n_k+1 legt die zyklische Folge (k, k+1, k+2) fest; J_k = [U_k+1, U_k+2] = [g U_k, g^2 U_k]-Folge; die umgekehrte Reihenfolge ist J(g^-1): Test, ob [U_k+2, U_k+1] der geladenen g-Kette dem J_k einer g^-1-Kette entspricht:")
Ug = fields_dc(D_IM, "g^-1", 0); Jg = Jcur(Ug)
print(f"       g^-1-Kette U'_m = u(2 pi pos'(m)/3 - dI, n_m) (pos' = 0,2,1): J'_k = [U'_k+1, U'_k+2]; |J'_k| = {[round(nrm(j_), 4) for j_ in Jg]}; Phasen J'_k bezueglich n'_k: {[round(field_params(Jg[k], NP[k])[1], 3) for k in range(3)]}; J'_k gegen -J_k (Rest rel.): {best_rest(Jg, [-j_ for j_ in J0])[1]:.4f} (lam 0 = vorzeichengebunden)")
print("       Die Reihenfolge ist durch die Ortsfolge g der Kette (H430: T <-> g, Bahn U_k = tau^k U_0) festgelegt, wenn Kommutator-Reihenfolge = Ortsfolge (k+1, k+2) gesetzt ist; diese Zuordnung (Kommutator zyklisch) ist selbst die Setzung H264/H263 (Kante gegenueber, Orientierung) und folgt aus g nur, wenn 'Strom j_ab <-> [u_a, u_b] mit a vor b in der g-Folge' mitgesetzt wird.")
print("\n(b) Antikommutator {U_k+1, U_k+2} statt Kommutator:")
Ja = Jcur(Uc, anti=True)
print(f"    |{{U_k+1,U_k+2}}| fuer k = 0,1,2: {[float(nrm(j_)) for j_ in Ja]} (max Komponente {max(np.abs(j_).max() for j_ in Ja):.1e}) -> der Antikommutator verschwindet identisch (die Felder u(phi, n) mit n_a, n_b orthogonal antikommutieren: Imaginaerteile, p.q = 0)")
print("    Antikommutator k = 0: Komponenten > 1e-9: " + (", ".join(f"{i}: {v:+.5f}" for i, v in enumerate(Ja[0]) if abs(v) > 1e-9) or "keine"))
print("      Kommutator J_0: " + ", ".join(f"{i}: {v:+.5f}" for i, v in enumerate(J0[0]) if abs(v) > 1e-9))
cva = np.array([0.5 * Ja[k][:8] @ NP[k] for k in range(3)])
print(f"    Strom-Amplituden entlang n'_k (0,5*Y.n'): Antikommutator {[float(v) for v in np.round(cva, 6)]}; Kommutator {[float(round(0.5 * J0[k][:8] @ NP[k], 6)) for k in range(3)]}")
print("    Der Antikommutator ist 0: kein Vergleich mit V_k moeglich (Rest = |V| bei lam = 0, 100 %); er gibt keinen Strom, nur der Kommutator traegt (H264 gesetzt).")
print("    Lage aus dem Antikommutator: die Kantenamplituden entlang n'_k verschwinden (Wert oben); eine Lage a(x) = lage_of(Delta) ist damit nicht definiert (Delta = 0).")
print("\n(c) Zuordnung Kopie k <-> Kante k (statt gegenueber): J^c_k = [U_k, U_k+1] (Kante zwischen Ort k und k+1) statt [U_k+1, U_k+2]:")
Jc = Jcur(Uc, sh=-1)
for k in range(3): print(f"    k = {k}: J^c_k = [U_{k}, U_{(k+1)%3}] = J_{(k+2)%3}: Richtung n'_{(k+2)%3} (n_k . n'_(k+2) = {float(N3[k][:8] @ NP[(k+2)%3]):+.3f}), Phase {field_params(Jc[k], NP[(k+2)%3])[1]:+.3f} Grad")
for sh, lab in ((0, "Kopie k <-> gegenueber: J_k = [U_k+1, U_k+2]"), (1, "Kopie k <-> J_k+1 = [U_k+2, U_k]"), (2, "Kopie k <-> Kante k: [U_k, U_k+1] = J_k+2")):
    Jsh = Jcur(Uc, sh=sh)      # Jsh[k] = [U_k+1+sh, U_k+2+sh] = J_{k+sh}
    r = best_rest(Jsh, [O16 @ v for v in Vre(PI6, -1)]); r2 = best_rest(Jsh, Vre(PI6, -1))
    print(f"    {lab:46s}: Rest gegen O V(dcV pi/6, sRe -1, g, j 0): lam {r[0]:.4f}, rel. Rest {r[1]:.4f}; roh: {r2[1]:.4f}")
print("    Lage fuer die Zuordnung: Kopien-Vektor o_k = Strom-Amplitude der der Kopie zugeordneten Kante; die Zuordnung 'Kante k' statt 'gegenueber' ist eine zyklische Umordnung von o, also eine Z3-Verschiebung der Lage:")
f_shift = lambda x: cv_of(fields_dc((PI6 - x) / 2, "g", 0))
cv0 = f_shift(0.0); cvx = f_shift(X); d_ = cvx - cv0
print(f"    Delta-Amplituden (c01, c12, c02) bei phi: {np.round(d_, 8).tolist()}; Kopien-Vektor o_k = (c12, c02', c01) fuer 'gegenueber' (k480: c01 <- o2, c12 <- o0, c02 <- o1) -> o = ({d_[1]:+.6f}, {d_[2]:+.6f}, {d_[0]:+.6f})")
for nm, perm in (("gegenueber (Bestand, Z01): c01 <- o2, c12 <- o0, c02 <- o1", (1, 2, 0)), ("Kante k: c01 <- o0, c12 <- o1, c02 <- o2", (0, 1, 2)), ("Kante k verschoben: c01 <- o1, c12 <- o2, c02 <- o0", (2, 0, 1))):
    # o_k Kopienvektor, dann c = Umordnung: Lage der Kantenamplituden bei gegebener Zuordnung; hier: Lage von cv' mit cv'[e] = o[perm-Zuordnung]
    o = np.array([d_[1], d_[2], d_[0]]) if True else None
    c_ = np.array([o[perm[0]] if False else o[(perm[0] + 0) % 3], 0, 0])
    # explizit: o_k = Kantenwert der Kante gegenueber (o = (c12, c02, c01)); Zuordnung 'Kante k' ordnet o_k der Kante (k,k+1) = (c01, c12, c20) zu
    if nm.startswith("gegenueber"): cvv = np.array([o[2], o[0], o[1]])
    elif nm.startswith("Kante k:"): cvv = np.array([o[0], o[1], o[2]])
    else: cvv = np.array([o[1], o[2], o[0]])
    print(f"      {nm:62s}: Lage a = {lage_of(cvv)[0]:+10.4f} (Z01 = {z01(X):+.4f}; 180-Z01 {180 - z01(X):+.4f}; Familie {fam64(lage_of(cvv)[0])}), Betrag {lage_of(cvv)[1]:.6f}; s_b-Fit (sIm +1): {fmt_rows(rows_a(lage_of(cvv)[0], +1))}")
print("\n(d) Klasse des geladenen Sektors um 120 Grad verschoben (jI -> jI + 1; Feldphase 2 pi (k+jI)/3 - dI):")
print("  jI | Phasen J_k [Grad]                  | Re-Basis mit Rest 0 (dcV = pi/6, sRe = -1) | a(phi) (sig +1) | Familie                | s_b-Ergebnis")
for jI in range(3):
    UJ = fields_dc(D_IM, "g", jI); JJ = Jcur(UJ); ph = [field_params(JJ[k], NP[k])[1] for k in range(3)]
    found = [(order, j) for order in ("g", "g^-1") for j in range(3) if best_rest(JJ, [O16 @ v for v in Vre(PI6, -1, order, j)])[1] < 1e-9]
    a_ = lage_I(+1, X, "g", jI)
    print(f"  {jI}  | {np.round(ph, 3).tolist()} | {found} | {a_:+12.5f} | {str(fam64(a_)):22s} | {fmt_rows(rows_a(a_, +1))}")
print("    Ablesung (aus der Tabelle): jI -> jI + 1 verschiebt die passende Re-Klasse gleichsinnig (jRe = jI) und die Lage um +120 Grad (Familie Z01 + 120 j).")
print("\nEnde k667.")
print("\nStartwerte fuer die Wolfram-Gegenprobe: x = %.12f; a(sig +1, g, j 0) = %.10f; a(sig -1, g, j 0) = %.10f; Z01(phi) = %.10f" % (X, lage_I(+1, X), lage_I(-1, X), z01(X)))
