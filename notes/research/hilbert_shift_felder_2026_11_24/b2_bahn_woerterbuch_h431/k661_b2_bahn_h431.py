"""k661 (H431): Legt das Bahn-Woerterbuch den Zweig B2 fest? T1-T4 gemaess Vorab_H431.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k661_b2_bahn_h431.py > k661_out.txt
Wiederverwendet (exec der Definitionen ohne deren Ausgaben): k517 (g, psi, tau, u, cross, fields, N3, mul), k659 (-> k658 -> k525: model, Pmat, S8, Un_of, km), k525 (Nhat, Cmat, E1, E2, T).
Begriffe: Zweig (s_b, a): s_b = Vorzeichen von b in Nhat, a = Lage der Stoerung P = kappa (cos a E1 + sin a E2) (ohne das globale Vorzeichen s); effektive Lage a_eff = a + 180 Grad * [s = -1].
 Basis: s_b = +1, a = -30 - x/2; B2: s_b = -1, a -> 180 - a (H268, H428). s und sign delta_e kommen aus S8 (Kette), nicht aus dem Woerterbuch.
 Kantenstroeme: Y_ab = [U_a, U_b] (a < b nach Ortsindex), Amplitude c_ab = (1/2) Y_ab[:8] . (n_a x n_b)/|.| (Kopien-Anteil, H264); P = c01 j01 + c12 j12 + c02 j02, j_ab = i(E_ab - E_ba) (H263).
"""
import contextlib, io, math, os, itertools
import numpy as np
np.set_printoptions(linewidth=200, suppress=True, precision=6)
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
def load(path, marker, name):
    s = open(path).read(); s = s[:s.index(marker)]
    ns = {"__name__": name, "__file__": path}
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(s, name, "exec"), ns)
    return ns
n17 = load(os.path.join(base, "bilder_zusammen_h300", "k517_test_h300.py"), "rng = np.random", "k517defs")
n59 = load(os.path.join(base, "versatz_brannen_h429", "k659_versatz_h429.py"), "\n# =====", "k659defs")
km = n59["km"]; model = n59["model"]; S8 = n59["S8"]; Un_of = n59["Un_of"]; X = n59["X"]; DATA = n59["DATA"]
u = n17["u"]; cross = n17["cross"]; mul = n17["mul"]; N3 = n17["N3"]
deg = np.degrees; rad = np.radians; R2 = math.sqrt(2.0); R3 = math.sqrt(3.0)
wrap = lambda a: ((a + 180.0) % 360.0) - 180.0
P0 = dict(km.P0); KK = P0["K"]; E1, E2 = km.E1, km.E2; T = km.T; Tm2 = T @ T
KAP = P0["lam"] * 6 * math.sqrt(2 / 3) * math.sin(X / 2)
A0 = -30.0 - deg(X) / 2                                           # Z01 (H263): a = -30 Grad - x/2
SG, SD = S8[+1]                                                   # S8 kanonisch c>0: (s, sign delta_e)
Rrefl = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]], float); Dd = np.diag([1.0, -1.0, 1.0])
Smat = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], float)
def Pa(a_eff_deg): return KAP * (math.cos(rad(a_eff_deg)) * E1 + math.sin(rad(a_eff_deg)) * E2)
def aeff(a, s): return a + (180.0 if s < 0 else 0.0)
def ev(sb, a_eff, sd, K=False):
    try: return model(sd, +1, sb, "base", K, Pover=Pa(a_eff))
    except Exception as ex: return None
def jarl(V): return float(np.imag(V[0, 0] * V[1, 1] * np.conj(V[0, 1]) * np.conj(V[1, 0])))
def line(F):
    if F is None: return "kein Massenfit"
    a = F["ang"]; return f"s12={a['s12']:.5f} s23={a['s23']:.5f} s13={a['s13']:.5f} |Ue1|^2={a['Ue1']:.5f} sin dCP={a['sd']:+.5f} dCP={a['dcp']:.2f}"
def same_angles(F, G): return F is not None and G is not None and all(abs(F["ang"][k] - G["ang"][k]) < 1e-4 for k in ("s12", "s13", "s23", "Ue1"))
def fits(F): return F is not None and max(abs(F["ang"]["s12"] - DATA["s12"]), abs(F["ang"]["s13"] - DATA["s13"]), abs(F["ang"]["s23"] - DATA["s23"])) < 0.01
print("=" * 110); print("H431 (k661)  Legt das Bahn-Woerterbuch den Zweig B2 fest? T1-T4 gemaess Vorab_H431.md (ohne Urteil)"); print("=" * 110)
print(f"S8 (aus k659): c>0: (s, sign delta_e) = {S8[+1]};  c<0 (Spiegel): {S8[-1]};  x = {X:.10f} rad = {deg(X):.5f} Grad;  kappa = {KAP:.6f};  Basis-Lage a = -30 - x/2 = {A0:.5f} Grad")
BAS = ev(+1, aeff(A0, SG), SD); B2 = ev(-1, aeff(180.0 - A0, SG), SD)
print(f"Kontrolle gegen k658: Basis (s_b=+1, a_eff={aeff(A0,SG):+.4f}): {line(BAS)}\n                      B2    (s_b=-1, a_eff={aeff(180-A0,SG):+.4f}): {line(B2)}")

# ================================================================================================= T1
print("\n" + "=" * 110 + "\nT1  N-hat(delta_nu), delta_nu = pi/6 - x, als Operator aus g, psi, tau, D (wie C(1,d) in H300)?\n" + "=" * 110)
dnu = math.pi / 6 - X
l = km.brannen(dnu, KK); l = l[np.argsort(abs(l))]
Np = km.Nhat(dnu, +1, KK); Nm = km.Nhat(dnu, -1, KK); N0 = km.Nhat(math.pi / 6, +1, KK)
Cc = km.Cmat(1.0, dnu)
A = np.array([[0, 0, -1], [0, 1, 0], [-1, 0, 0]], float)
b = Np[0, 1]; c = Np[0, 2]
print(f"(a) Eigenschaften: Spektrum N-hat = Brannen(delta_nu) = Spektrum C(1, delta_nu): {np.allclose(np.sort(np.linalg.eigvalsh(Np)), np.sort(l))}, {np.allclose(np.sort(np.linalg.eigvalsh(Np)), np.sort(np.linalg.eigvalsh(Cc)))}; "
      f"b = {b:.8f}, c = {c:.8f}; b^2 = cos(dnu) cos(dnu + pi/3) = {math.cos(dnu)*math.cos(dnu+math.pi/3):.8f} (b^2 = {b*b:.8f}) und = cos(pi/6 - x) sin x = {math.cos(math.pi/6-X)*math.sin(X):.8f}")
print(f"    c = -sqrt2 sin(dnu + pi/6): {-R2*math.sin(dnu+math.pi/6):.8f}; A = -D R: {np.allclose(A, -Dd @ Rrefl)}; A N A = N: {np.allclose(A.T @ Np @ A, Np)}; Diagonale gleich 1: {np.allclose(np.diag(Np), 1)}; N-hat reell symmetrisch: {np.allclose(Np, Np.T)}; N-hat(-b) = R N-hat(b) R: {np.allclose(Nm, Rrefl @ Np @ Rrefl)}")
print(f"    Wirkung der Konjugation auf N-hat: N-hat konjugiert gleich N-hat (reell): {np.allclose(np.conj(Np), Np)}")
# (b) Bahn-Woerterbuch-Algebra
def proj_dist(M, gens):
    Bm = np.array([g.ravel() for g in gens]).T.astype(complex); co, *_ = np.linalg.lstsq(Bm, M.ravel().astype(complex), rcond=None)
    return float(np.linalg.norm(Bm @ co - M.ravel()) / np.linalg.norm(M - np.eye(3))), co
I3 = np.eye(3)
print("(b) Abstand von N-hat - 1 zur komplexen Algebra, die g, psi, tau, I und D im Ortsbild liefern (Zirkulanten span{1, T, T^2}; mit D-Konjugation span{1, S, S^2}; R-Konjugation liefert dieselbe Algebra, R T R = T^T):")
for lab, M in (("N-hat(+b)", Np), ("N-hat(-b)", Nm), ("N-hat Baum (b = 0, delta = pi/6)", N0)):
    dT, _ = proj_dist(M, [I3, T, Tm2]); dS, _ = proj_dist(M, [I3, Smat, Smat @ Smat])
    print(f"    {lab:34s}: relativer Abstand zu span{{1,T,T^2}} = {dT:.5f}; zu span{{1,S,S^2}} = {dS:.5f}")
dC, _ = proj_dist(Cc, [I3, T, Tm2]); print(f"    Kontrolle C(1, delta_nu) selbst: Abstand {dC:.1e} (liegt in der Algebra)")
print("    Reell-symmetrische Elemente der Algebra haben (S-Form) gleiche Nebendiagonalen (a1, a1, a1); N-hat hat (b, c, -b) = "
      f"({b:+.5f}, {c:+.5f}, {-b:+.5f}); D N-hat D hat ({-b:+.5f}, {c:+.5f}, {b:+.5f}).")
# (c) Basiswechsel W mit N-hat = W C W^dagger
wk, Vk = np.linalg.eig(T); Fe = []
for j in range(3):
    idx = int(np.argmin(abs(wk - np.exp(2j * np.pi * j / 3)))); Fe.append(Vk[:, idx])
Fe = np.array(Fe).T
cj = np.array([1 + R2 * math.cos(dnu + 2 * np.pi * j / 3) for j in range(3)]); oc = np.argsort(abs(cj)); Fe = Fe[:, oc]
_, UN = km.eig_sorted(Np); Wm = Fe.conj().T @ UN
print(f"(c) Basiswechsel W = F^dagger U_N (Fourier-Eigenbasis von T gegen Eigenbasis von N-hat, nach |Eigenwert| sortiert): |W|^2 =\n{np.round(abs(Wm)**2, 5)}")
print(f"    Die Dictionary-Unitaeren (Phase, T^k, D, Diagonalphasen) sind monomial (eine Eins je Zeile); W hat vollbesetzte Beitraege: kleinster |W|^2-Eintrag {np.min(abs(Wm)**2):.5f}; monomial: {bool(np.all(np.sort(abs(Wm)**2, axis=1)[:, 1] < 1e-9))}")
Un_c = km.eig_sorted(Cc)[1]; Vc = BAS["U"].conj().T @ Un_c; angc = km.angles(Vc)
print(f"    Re-Baum als Zirkulant C(1, delta_nu) (Eigenbasis = Fourier): Mischung mit U_e der Basis: s12 {angc['s12']:.5f}, s23 {angc['s23']:.5f}, s13 {angc['s13']:.5f} (Daten {DATA['s12']}, {DATA['s23']}, {DATA['s13']}), |Ue1|^2 {angc['Ue1']:.5f}")
# (d) Struktur von N-hat: Block in (w, u, v)
w_ = np.array([1, 0, 1]) / R2; u_ = np.array([1, 0, -1]) / R2; v_ = np.array([0, 1, 0.0]); Q = np.array([w_, u_, v_]).T
Nb = Q.T @ Np @ Q
print(f"(d) In der Basis w = (e0+e2)/sqrt2, u = (e0-e2)/sqrt2, v = e1 (det Q = {np.linalg.det(Q):+.1f}): N-hat = diag(1+c) (+) [[1-c, sqrt2 b],[sqrt2 b, 1]]: {np.allclose(Nb, np.array([[1+c,0,0],[0,1-c,R2*b],[0,R2*b,1]]))}")
phi_blk = 0.5 * math.atan2(2 * R2 * b, (1 - c) - 1)
psi_ = dnu + 2 * math.pi / 3; phi_cl = 0.5 * math.atan(math.sqrt(3 * math.tan(psi_) ** 2 - 1)); s13_cl = math.sin(phi_cl) ** 2 / 3
print(f"    Drehwinkel im (u, v)-Block: tan 2 phi = 2 sqrt2 b/(-c): phi_blk = {deg(phi_blk):+.5f} Grad; geschlossene Form aus k368: phi = 1/2 arctan sqrt(3 tan^2(dnu + 2pi/3) - 1) = {deg(phi_cl):.5f} Grad (sin^2 phi / 3 = {s13_cl:.6f})")
print(f"    Vorzeichen: sign(phi_blk) = sign(b) * sign(-c) = {int(np.sign(phi_blk)):+d} bei b = {b:+.5f}, c = {c:+.5f}; N-hat(-b) dreht den Block in die andere Richtung (R: u -> -u).")
# (e) Analytizitaet: b ist keine trigonometrische Polynomfunktion von delta_nu
print("(e) Abhaengigkeit von x (Dictionary-Operatoren sind trigonometrische Polynome in e^{i delta}, rot(d) = cos d + sin d I):")
for xx in (1e-2, 1e-3, 1e-4, 1e-6):
    Nx = km.Nhat(math.pi / 6 - xx, +1, KK)
    print(f"    x = {xx:.0e}: b = {Nx[0,1]:.6e}, b/sqrt(x) = {Nx[0,1]/math.sqrt(xx):.6f}, b^2/x = {Nx[0,1]**2/xx:.6f}, c = {Nx[0,2]:.6f}")
hh = 1e-8; fb = lambda xx: km.Nhat(math.pi / 6 - xx, +1, KK)[0, 1]
print(f"    Differenzenquotient (b(2h) - b(h))/h fuer h = 1e-8: {(fb(2*hh)-fb(hh))/hh:.3e} (divergiert wie 1/sqrt(h)); b^2 ist trigonometrisch (cos dnu cos(dnu + pi/3)), b = +-sqrt(b^2) hat bei x = 0 einen Verzweigungspunkt, das Vorzeichen s_b ist die Wahl des Zweigs.")
print("    Der Teil c(delta_nu) = -sqrt2 sin(delta_nu + pi/6) ist dagegen linear in e^{i delta} (eine Kante, ein Strom); b und der Drehwinkel phi sind es nicht.")
print("(f) Was fehlt: Das Dictionary (g, psi, tau, D, i, R ausgeschlossen) liefert nur Zirkulanten (Z3-symmetrisch); N-hat ist nur invariant unter A = -D R (Z2, Orientierungsumkehr) und braucht (1) eine Basis-Drehung phi(delta_nu) ~ sqrt(x) im (u, v)-Block mit (2) einem Drehsinn (Vorzeichen s_b). Eine Bauvorschrift dafuer steht im Bestand nicht (H173 baut N-hat aus dem Spektrum + Ein-Feld-Form + A-Invarianz).")

# ================================================================================================= T2
print("\n" + "=" * 110 + "\nT2  Lage a aus den Kantenstroemen der Kettenfelder (Ortsreihenfolge aus der Bahn)\n" + "=" * 110)
j_ = {}
for (a_, b_) in ((0, 1), (1, 2), (0, 2)):
    M = np.zeros((3, 3), complex); M[a_, b_] = 1j; M[b_, a_] = -1j; j_[(a_, b_)] = M
EDG = [(0, 1), (1, 2), (0, 2)]
def chain_fields(order, dc):
    """Feld U_m am Ort m: Phase 2 pi k/3 - dc, k = Position von m in der Bahn-Reihenfolge (g: Orte 0,1,2; g^-1: Orte 0,2,1)."""
    pos = {0: 0, 1: 1, 2: 2} if order == "g" else {0: 0, 2: 1, 1: 2}
    return [u(2 * math.pi * pos[m] / 3 - dc, N3[m]) for m in range(3)]
def edge_amp(U):
    out = []
    for (a_, b_) in EDG:
        Y = mul(U[a_], U[b_]) - mul(U[b_], U[a_]); d = cross(N3[a_], N3[b_])[:8]; dn = np.linalg.norm(d)
        out.append((0.5 * Y[:8] @ d / dn, 0.5 * Y[8:] @ d / dn))
    return out
def lage_of(cvec):
    al = cvec[1] - cvec[0]; be = (cvec[0] + cvec[1] - 2 * cvec[2]) / R3
    Pm = sum(ci * j_[e_] for ci, e_ in zip(cvec, EDG))
    a_e1 = float(np.real(np.trace(Pm @ E1))) / float(np.real(np.trace(E1 @ E1))); a_e2 = float(np.real(np.trace(Pm @ E2))) / float(np.real(np.trace(E2 @ E2)))
    assert abs(a_e1 - al) < 1e-9 and abs(a_e2 - be) < 1e-9, (a_e1, al, a_e2, be)
    return deg(math.atan2(be, al)), math.hypot(al, be)
print("Kontrolle (E1, E2 in der j_ab-Basis): E1 = (-j01 + j12)/2, E2 = (j01 + j12 - 2 j02)/(2 sqrt3): alpha = c12 - c01, beta = (c01 + c12 - 2 c02)/sqrt3 (assert gegen Spur-Projektion)")
c_dc = 0.3; Yt = edge_amp(chain_fields("g", c_dc))
print(f"Kantenstrom-Phase (Rechnung): [U_a, U_b] hat Phase -(theta_a + theta_b) = 2 pi c/3 + 2 dc (c = dritte Kopie), nicht theta_c = 2 pi c/3 - dc: "
      + ", ".join(f"({a_},{b_}): {deg(math.atan2(y[1], y[0])):+.3f} gegen {deg(2*math.pi*(3-a_-b_)/3 + 2*c_dc) % 360:.3f}" for (a_, b_), y in zip(EDG, Yt)) + f" (dc = {c_dc})")
print("\nVarianten (Bahn-Reihenfolge, Kettenphase dc des Re-Sektors in Bezug auf delta_nu, Z3-Klasse j: dc -> dc - 2 pi j/3); Delta = Strom(delta_nu = pi/6 - x) - Strom(Baum pi/6):")
print("  Reihenfolge | dc            | j | Delta c (c01, c12, c02)            | Lage a [Grad] | a - a_Z01 | Gruppe")
tree = math.pi / 6
def chain_c(order, fac, jz, dn): return np.array([y[0] for y in edge_amp(chain_fields(order, fac * dn - 2 * math.pi * jz / 3))])
res = []
for order in ("g", "g^-1"):
    for lab, fac in (("+dnu/2", 0.5), ("-dnu/2", -0.5), ("+dnu", 1.0), ("-dnu", -1.0)):
        for jz in range(3):
            dcv = chain_c(order, fac, jz, dnu) - chain_c(order, fac, jz, tree); a_, mag = lage_of(dcv); res.append((order, lab, jz, dcv, a_, mag))
def klass(a_):
    for nm, ref in (("a (Z01)", A0), ("a + 180", A0 + 180), ("180 - a", 180 - A0), ("-a", -A0), ("a + 120", A0 + 120), ("a + 240", A0 + 240), ("a + 300", A0 + 300), ("a + 60", A0 + 60), ("-a + 120", -A0 + 120), ("-a + 240", -A0 + 240)):
        if abs(wrap(a_ - ref)) < 2e-3: return nm
    return "sonst"
for order, lab, jz, dcv, a_, mag in res:
    print(f"  {order:10s}  | {lab:6s}        | {jz} | ({dcv[0]:+.5f}, {dcv[1]:+.5f}, {dcv[2]:+.5f}) | {a_:+10.4f}    | {wrap(a_ - A0):+9.3f} | {klass(a_)}")
print(f"  (Z01 = -30 - x/2 = {A0:.4f}; die H258-Ablesung o_k = cos(delta_nu + 2 pi k/3), Kopie k <-> Kante gegenueber Ort k, (+,+,+) gibt {A0:.4f} (k480))")
allA = [a_ for (_, _, _, _, a_, _) in res]
print(f"  Mit globalem Strom-Vorzeichen s (L <-> R, j_ab <-> -[u_a,u_b]) kommt zu jeder Zeile a + 180 hinzu. Kleinster Abstand der Lagen {{a_i, a_i + 180}} zu 180 - a_Z01 = {180-A0:.4f}: {min(min(abs(wrap(a_-(180-A0))), abs(wrap(a_+180-(180-A0)))) for a_ in allA):.4f} Grad; zu a_Z01: {min(min(abs(wrap(a_-A0)), abs(wrap(a_+180-A0))) for a_ in allA):.5f} Grad")
print("  Lagen-Mengen je (Bahn-Reihenfolge, Vorzeichen der Kettenphase dc); jede Menge ist ein Z3-Orbit (j = 0, 1, 2), das globale Vorzeichen s addiert 180 Grad:")
for order in ("g", "g^-1"):
    for lab in ("+dnu/2", "-dnu/2"):
        As = [r_[4] for r_ in res if r_[0] == order and r_[1] == lab]; print(f"    {order:5s} dc = {lab:7s}: Lagen {[round(float(a_), 4) for a_ in As]} -> Klassen {[klass(a_) for a_ in As]}")
print("  Reihenfolge g^-1 mit dc ist dieselbe Menge wie g mit -dc (Zeilen oben: g^-1, +dnu/2, j = g, -dnu/2, -j): die Ortsreihenfolge und das Vorzeichen der Kettenphase sind ein und dieselbe Wahl.")
print("  Faktor 1/2: Nur dc = +-dnu/2 (Halbwinkel, Strom-Phase 2 dc = +-dnu) liefert Z01 bzw. die Spiegel-Familie; die volle Phase dc = +-dnu (Zeilen 'sonst') trifft das Fenster nicht.")
# Analytisch: erste Ordnung
x1 = 1e-4
for nm, dd in (("H258-Ablesung (o_k = cos(dnu + 2 pi k/3), c01 <- o2, c12 <- o0, c02 <- o1)", None),):
    ok = lambda d_: np.array([math.cos(d_ + 2 * math.pi * k / 3) for k in range(3)])
    do = ok(dnu) - ok(tree); cv = np.array([do[2], do[0], do[1]]); print(f"  {nm}: Lage {lage_of(cv)[0]:+.5f} (= Z01: {abs(lage_of(cv)[0]-A0)<1e-3}); mit s = -1: {lage_of(-cv)[0]:+.5f}; erste Ordnung (x/2, x/2, -x): c = (-x, x/2, x/2)? -> alpha = 3x/2, beta = -3x/(2 sqrt3): Lage -30 Grad")
print("  Ergebnis T2 (Zahlen oben): globales Strom-Vorzeichen s: a -> a + 180 (nicht 180 - a). 180 - a (+120 k) ist die Spiegel-Familie: sie entsteht bei Umkehr der Ortsreihenfolge (g <-> g^-1) oder des Vorzeichens der Kettenphase dc (dieselbe Wahl), nicht durch s.")

# ================================================================================================= T3
print("\n" + "=" * 110 + "\nT3  Zweig (s_b, a), Winkel, sin dCP bezueglich der Zeit-Einheit\n" + "=" * 110)
print(f"Kanonisch c > 0: S8: s = {SG:+d}, sign delta_e = {SD:+d}; P = s kappa (cos a E1 + sin a E2); a_eff = a + 180 fuer s = -1.")
print("  Punkt (s_b, a)                 | a_eff [Grad] | Winkel passen (Daten, <0.01) | gleich Basis (1e-4) | max.Abw. zur Basis | Zeile")
mxd = lambda F: float("nan") if F is None else max(abs(F["ang"][k_] - BAS["ang"][k_]) for k_ in ("s12", "s13", "s23", "Ue1"))
cands = [("Basis: (+1, Z01)", +1, A0), ("(-1, Z01) nur s_b gedreht", -1, A0), ("B2: (-1, 180 - a)", -1, 180 - A0), ("(+1, 180 - a) nur a gedreht", +1, 180 - A0),
         ("(+1, a + 120)", +1, A0 + 120), ("(+1, a + 240)", +1, A0 + 240), ("(-1, a + 120)", -1, A0 + 120), ("(-1, a + 240)", -1, A0 + 240),
         ("(+1, a + 180) (s innen umgedreht)", +1, A0 + 180), ("(-1, a + 180)", -1, A0 + 180)]
OUT3 = {}
for lab, sb, a_ in cands:
    F = ev(sb, aeff(a_, SG), SD); OUT3[lab] = F
    print(f"  {lab:32s} | {aeff(a_, SG):+10.4f}   | {str(fits(F)):6s}                       | {str(same_angles(F, BAS)):5s}               | {mxd(F):.5f}            | {line(F)}")
print("  Reichweite des Woerterbuchs (T2): Lagen a_Z01 + 120 k (dc = +dnu/2, g) oder die Spiegel-Familie 180 - a_Z01 + 120 k (dc = -dnu/2, g; gleich g^-1 mit +dnu/2), s-Bit aus S8, Klasse j und s_b frei. Die Menge {a + 120 k} mit s_b = -1 enthaelt (-1, a + 240) als Naeherung an B2 (max.Abw. 0.001, siehe Zeile).")
sinZ = lambda F, sc: sc * F["ang"]["sd"]
print(f"\nsin dCP bezueglich Flavor-i = fest I / Zeit-Einheit (sign(c) I):")
print(f"  c > 0 (kanonisch), Basis (s_b +1, a): sin dCP(fest I) = {BAS['ang']['sd']:+.6f}; bez. Zeit-Einheit (c = +1) {sinZ(BAS, +1):+.6f}; dCP = {BAS['ang']['dcp']:.2f} Grad")
print(f"  c > 0, B2: sin dCP(fest I) = {B2['ang']['sd']:+.6f}; bez. Zeit-Einheit {sinZ(B2, +1):+.6f}; dCP = {B2['ang']['dcp']:.2f} Grad")
sg2, sd2 = S8[-1]
BASm = ev(+1, aeff(A0, sg2), sd2); B2m = ev(-1, aeff(180 - A0, sg2), sd2)
print(f"  Spiegel c < 0 (S8: s = {sg2:+d}, sign delta_e = {sd2:+d}), Basis-Form (s_b +1, a): {line(BASm)}; bez. Zeit-Einheit (c = -1): sin = {sinZ(BASm, -1):+.6f}")
print(f"  Spiegel c < 0, B2-Form: {line(B2m)}; bez. Zeit-Einheit: sin = {sinZ(B2m, -1):+.6f}")
print(f"  Winkel gleich zwischen kanonischer Basis und Spiegel-Basis: {same_angles(BAS, BASm)}; sin dCP bez. Zeit-Einheit gleich: {abs(sinZ(BAS,+1)-sinZ(BASm,-1))<1e-6}")

# ================================================================================================= T4
print("\n" + "=" * 110 + "\nT4  Offene Wahlen einzeln umgedreht (kanonisch c > 0, Basis = (s_b +1, a_Z01, s = S8))\n" + "=" * 110)
print("  Wahl (einzeln)                                          | Punkt (s_b, a_eff)         | Winkel passen | = B2 (Winkel gleich, sin gedreht) | Bestand: S8 / Dictionary-Reichweite")
def rowT4(lab, F, sb, a_eff, note):
    isB2 = F is not None and same_angles(F, BAS) and F["ang"]["sd"] * BAS["ang"]["sd"] < 0
    print(f"  {lab:56s} | ({sb:+d}, {a_eff:+9.4f})         | {str(fits(F)):6s}        | {str(isB2):5s}                              | {note}")
    return isB2
F = ev(-1, aeff(A0, SG), SD); rowT4("Wurzelvorzeichen s_b = -1 (N-hat(-b))", F, -1, aeff(A0, SG), "T1: im Dictionary nicht festgelegt; Winkel verfehlt (H268)")
F = ev(+1, aeff(A0, -SG), SD); rowT4("Strom-Vorzeichen s -> -s (L <-> R, a + 180)", F, +1, aeff(A0, -SG), "a + 180 liegt in der Dictionary-Menge; widerspricht S8 (s = %+d)" % SG)
Fc = ev(+1, aeff(A0, SG), SD); print(f"  {'Konjugation von N-hat (N-hat reell)':56s} | ({+1:+d}, {aeff(A0,SG):+9.4f})         | {str(fits(Fc)):6s}        | {'False':5s}                              | exakt wirkungslos (N-hat = conj N-hat); keine freie Wahl")
FK = ev(+1, aeff(A0, SG), -SD, K=True)
# Konjugation des Ladungssektors samt Stoerung (K): k658 model(K=True) auf demselben Punkt, delta_e -> -delta_e
FK2 = model(SD, SG, +1, "base", True)
isB2 = same_angles(FK2, BAS) and FK2["ang"]["sd"] * BAS["ang"]["sd"] < 0
print(f"  {'Konjugation des Ladungssektors C+P (K, H268)':56s} | (+1, Basis, K an)          | {str(fits(FK2)):6s}        | {str(isB2):5s}                              | sign delta_e -> {-SD:+d} gegen S8 ({SD:+d}); K ist die antilineare Seite von R K (H428)")
resd = {(r_[0], r_[1], r_[2]): r_ for r_ in res}
for lab_, key_ in (("Re-Sektor g^-1 statt g (gleiche Kettenphase dc = +dnu/2, Klasse j = 0)", ("g^-1", "+dnu/2", 0)),
                   ("Re-Sektor g^-1 statt g (dc = +dnu/2) und Klasse j = 2 (Z3-Bit mitgedreht)", ("g^-1", "+dnu/2", 2)),
                   ("Vorzeichen der Kettenphase dc -> -dc (g, Klasse j = 0)", ("g", "-dnu/2", 0)),
                   ("Vorzeichen der Kettenphase dc -> -dc (g) und Klasse j = 1", ("g", "-dnu/2", 1))):
    rr = resd[key_]; a_eff_ = aeff(rr[4], SG)
    for sb in (+1, -1):
        Fv = ev(sb, a_eff_, SD)
        rowT4(f"{lab_}, s_b = {sb:+d}", Fv, sb, a_eff_, f"Lage {rr[4]:+.3f} = {klass(rr[4])}; Bahn-Reihenfolge und Vorzeichen von dc sind dieselbe Wahl, im Bestand fuer den Re-Sektor nicht festgelegt")
# Ortsspiegelung R (Im- und Re-Sektor) = B2-Punkt
rowT4("Ortsspiegelung R auf beiden Sektoren (B2 = R K, H428)", B2, -1, aeff(180 - A0, SG), "a -> 180 - a: Spiegel-Familie des Re-Sektors (T2), mit s_b = -1 und Klasse j; fuer den Im-Sektor ist R durch die Bahn ausgeschlossen (H430)")
print("\nEnde k661.")
print("\nStartwerte fuer die Wolfram-Gegenprobe (Basis): rho = %.12f, delta_e(Cmat) = %.12f rad, a_eff = %.10f Grad, x = %.12f" % (BAS["rho"], BAS["de"], aeff(A0, SG), X))
