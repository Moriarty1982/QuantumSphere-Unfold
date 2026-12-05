"""k694 (H464): Lassen sich Re- und Im-Sektor ohne Wahl auf Teilchen, Chiralitaet und Masse abbilden?  Teile A-C gemaess Vorab_H464.md (OHNE Urteil).
Aufruf aus diesem Ordner im Repo: python3 k694_woerterbuch_h464.py > k694_out.txt
Importe (exec der Definitionen ohne deren Ausgaben): k693 (../energiezweig_h463/) bis vor Teil D (Energiefunktionen Z-a, Z-b, Z-c; darin k691: Re_f, Im_f, Wsum, herm, G16, L8, R8, TRIPS ...).
Bezeichnung wie H461-H463: sigma_rel = eps_R*eps_I; J-Form F1 |W[G]|; Delta E = E(sigma_rel=+1) - E(sigma_rel=-1), bei -1 ist J = 0.
Zweige wie H463: Z-a positive Energie (H443 E++), Z-b Grundzustand (H440), Z-c1 Paarzweig (H443 E--).
Neu gegenueber H463: Spin-Zustand (Triplett s=+1, Singulett s=-3, Spinmittel 3:1), relative Chiralitaets-Rahmen (Winkel phi, Hand o) der beiden Sektoren,
Strukturpruefung der Bilder von X, Y, Z, Spin gegen Bestandsoperatoren auf den 2-Ebenen (e0,e8) und (e_a, e_{a+8}) von S.
"""
import contextlib, io, itertools, math, os, subprocess, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
t_start = time.time()
np.set_printoptions(linewidth=200, suppress=True, precision=6, legacy="1.25")

# ---------------------------------------------------------------- Import k693 (ohne dessen Ausgabe)
p93 = os.path.join(base, "energiezweig_h463", "k693_energiezweig_h463.py")
s93 = open(p93).read(); s93 = s93[:s93.index('print("\\n" + HDR + "\\nD  Kontrollen')]
ns = {"__name__": "k693pre", "__file__": p93}
cwd = os.getcwd(); os.chdir(os.path.dirname(p93))
with contextlib.redirect_stdout(io.StringIO()): exec(compile(s93, "k693pre", "exec"), ns)
os.chdir(cwd)
for k in ("Re_f", "Im_f", "Wsum", "herm", "COMB", "srel", "TRIPS", "tN", "G16", "DI", "PI", "XPHI", "D0Z", "Ea_avg", "Ea_trip", "Eb", "Ec1_avg"):
    globals()[k] = ns[k]
L8, R8 = ns["n664"]["L8"], ns["n664"]["R8"]
HDR = "=" * 150

# ---------------------------------------------------------------- eigene Sedenionen-Konstruktion (Cayley-Dickson, Konvention wie k517) fuer die Strukturpruefung
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
def basis(i): v = np.zeros(16); v[i] = 1.0; return v
E = [basis(i) for i in range(16)]
TT = np.array([[mul_rek(E[i], E[j]) for j in range(16)] for i in range(16)])
def Lop(x): return np.tensordot(x, TT, 1).T            # L(x) y = x y
def Rop(x): return np.einsum('ijk,j->ki', TT, x)       # R(x) y = y x
L8o, R8o = Lop(E[8]), Rop(E[8]); Gm = -0.5 * L8o - R8o
KC = np.diag([1.0] * 8 + [-1.0] * 8)                  # Konjugation w -> w^ auf C^7 (H290/H241), Kern: e8 -> -e8
KS = np.diag([1.0] + [-1.0] * 15)                     # Sedenionen-Konjugation x -> x^
I16 = np.eye(16)
def comm(A, B): return A @ B - B @ A
def acomm(A, B): return A @ B + B @ A
nrm = np.linalg.norm

print(HDR); print("H464 (k694)  Lassen sich Re- und Im-Sektor ohne Wahl auf Teilchen, Chiralitaet und Masse abbilden?  Teile A-C gemaess Vorab_H464.md (ohne Urteil)"); print(HDR)
print(f"Importzeit {time.time() - t_start:.0f} s; (N)-Tripel {len(TRIPS)}; delta_I = pi/12; delta_Re(Z01) = (pi/6 - x)/2 = {D0Z:.6f}.")

# ================================================================================================================ C  Kontrollen
print("\n" + HDR + "\nC  Kontrollen (zuerst, damit Teil A/B auf geprueftem Boden steht)\n" + HDR)
print(f"C0  Aufbau: eigenes Cayley-Dickson L(e8), R(e8), G = -L/2 - R gegen k691-Operatoren: max |Delta| L {np.abs(L8o - L8).max():.1e}, R {np.abs(R8o - R8).max():.1e}, G {np.abs(Gm - G16).max():.1e}")
evG = np.sort(np.linalg.eigvals(Gm).imag)
print(f"C1  H290 A5 / H247 A3: Eigenwerte von G/i: {np.round(evG, 6).tolist()}  (erwartet -3/2, -1/2 x7, +1/2 x7, +3/2); G^2 = -9/4 auf Kern {{e0,e8}}, -1/4 sonst: {np.allclose(np.diag(Gm @ Gm)[[0, 8]], -2.25)} / {np.allclose(np.diag(Gm @ Gm)[[i for i in range(16) if i not in (0, 8)]], -0.25)}")
x_ = 1.5
dza = Ea_avg(x_, 2.0) - Ea_avg(0.0, 2.0); dzb = Eb(x_) - Eb(0.0)
print(f"C2  H463: Delta E Z-a (F1 = 1,5, M = 2) = {dza:+.6f} gegen (sqrt(97)-1)/8 = {(math.sqrt(97) - 1) / 8:+.6f}; Z-b = {dzb:+.6f} (erwartet -0,5); Z-c1 = {Ec1_avg(x_, 2.0) - Ec1_avg(0.0, 2.0):+.6f}")
sx_ = np.array([[0, 1], [1, 0]], complex); sy_ = np.array([[0, -1j], [1j, 0]]); sz_ = np.array([[1, 0], [0, -1]], complex); I2 = np.eye(2, dtype=complex)
def kr(*a):
    o = np.array([[1]], complex)
    for m in a: o = np.kron(o, m)
    return o
mH = 0.7
Hc = mH * kr(sx_, I2); mxrel = 0.0
for sg in (sx_, sy_, sz_):
    Ei = -kr(sy_, sg); Bi = kr(sx_, sg)
    mxrel = max(mxrel, nrm(comm(Hc, Bi)), nrm(acomm(Hc, Ei)))
print(f"C3  H443 T1: E_i = -Y (x) sigma_i, B_i = X (x) sigma_i, H = mX: max |[H,B_i]|, |{{H,E_i}}| = {mxrel:.1e}; X^2 = Y^2 = 1, {{X,Y}} = 0: {nrm(sx_ @ sx_ - I2):.0e} {nrm(sy_ @ sy_ - I2):.0e} {nrm(acomm(sx_, sy_)):.0e}")
R = Re_f(+1, 0, +1, DI, tN); I = Im_f(+1, DI, tN); Rm = Re_f(-1, 0, +1, DI, tN)
W1 = Wsum(R, I, G16); W2 = Wsum(Rm, I, G16)
sumov = sum(complex(a @ b, 0) for a, b in zip(R, I)); sumH = sum(herm(a, b) for a, b in zip(R, I))
print(f"C4  H462: W[G] = {W1:.6f} (|W| = {abs(W1):.6f}) bei sigma_rel = +1, |W| = {abs(W2):.1e} bei -1; -(i/2) sum <R_m, I_m> = {-0.5j * sumH:.6f}; Abweichung {abs(W1 - (-0.5j * sumH)):.1e}")

# ================================================================================================================ A  Woerterbuch je Eintrag
print("\n" + HDR + "\nA  Strukturpruefung der Bilder (E1-E7)\n" + HDR)
# ---- A1 / E1: Was unterscheidet Re- und Im-Feld im Bestand?
print("A-E1  Sektoren Re/Im (Neutrino-Familie / geladene Familie) und Generation = Kopie")
def kernel_weight(f): return float((f[0] ** 2 + f[8] ** 2) / (f @ f))
kw_R = [kernel_weight(f) for f in R]; kw_I = [kernel_weight(f) for f in I]
gR = [herm(f, Gm @ f) for f in R]; gI = [herm(f, Gm @ f) for f in I]
print(f"  Kernanteil von R_m: {np.round(kw_R, 6).tolist()}, von I_m: {np.round(kw_I, 6).tolist()}  (Re und Im liegen beide auf den Richtungen, nicht im Kern)")
print(f"  <R_m, G R_m> = {np.round(gR, 6).tolist()}, <I_m, G I_m> = {np.round(gI, 6).tolist()}: dieselbe G-Ladung -i/2 in beiden Sektoren")
print("  Folge: Der Unterschied neutral/geladen sitzt nicht im Feldtyp, sondern im Baumwinkel (delta_Re gegen delta_I = pi/12), in Reihenfolge g/g^-1 und Klasse j (H432, H170).")
# Vertauschung Re <-> Teilchen 1: Spektrum des 2-Teilchen-Operators haengt nur von M = m1 + m2 und D^2 ab
def chir_ops(phi=0.0, o=+1):
    X1 = kr(sx_, I2, I2); Y1 = kr(sy_, I2, I2); X2 = kr(I2, sx_, I2); Y2 = kr(I2, sy_, I2)
    X2p = math.cos(phi) * X2 + math.sin(phi) * Y2; Y2p = o * (-math.sin(phi) * X2 + math.cos(phi) * Y2)
    return X1, Y1, X2, Y2, X2p, Y2p
# (Chiralitaet 1) x (Chiralitaet 2) x (Spin-Index als Zahl s); hier 4x4 je s: Basis chi1 x chi2
def H4(m1, m2, a, phi=0.0, o=+1):
    X1 = np.kron(sx_, I2); Y1 = np.kron(sy_, I2); X2 = np.kron(I2, sx_); Y2 = np.kron(I2, sy_)
    X2p = math.cos(phi) * X2 + math.sin(phi) * Y2; Y2p = o * (-math.sin(phi) * X2 + math.cos(phi) * Y2)
    return m1 * X1 + m2 * X2 + a * (X1 @ X2p + Y1 @ Y2p)
sw = max(np.abs(np.sort(np.linalg.eigvalsh(H4(1.0, 2.5, a))) - np.sort(np.linalg.eigvalsh(H4(2.5, 1.0, a)))).max() for a in (0.3, -1.1, 4.0))
print(f"  E1-Symmetrie Re <-> Teilchen 1: Spektrum von H4(m1, m2, a) gegen H4(m2, m1, a) (a = 0,3, -1,1, 4,0; m = 1 / 2,5): max Differenz {sw:.1e}; in H443 T3 geht die Masse in E++ nur als Summe M ein (H443:25 T3, :27 T4) -> Vertauschung ist eine Symmetrie, die Delta E nicht aendert")
print("  Generation = Kopie (H265, B4): Kopienfelder sind R_m, I_m an den drei Richtungen des Tripels (Z1/Z2 aus k691); die Zuordnung t in Z3 (B4) laeuft ueber die Massenreihenfolge (H456) - Wahl innerhalb B4.")
print("  Dixon- gegen Kopien-Woerterbuch (H342:20): Kopien-Woerterbuch gewaehlt, weil R_m/I_m Kopienfelder sind; beide zugleich sind in S ausgeschlossen -> hier nicht gemischt.")

# ---- A2 / E2: Chiralitaets-Doublett (X, Y, Z) auf den 2-Ebenen von S
print("\nA-E2  Chiralitaet X/Y: Kandidat Pauli-Tripel aus Bestandsoperatoren auf den 2-Ebenen (e0,e8) und (e_a, e_{a+8}), a = 1..7")
def plane_idx(a): return [0, 8] if a == 0 else [a, a + 8]
def restrict(A, ix): return A[np.ix_(ix, ix)]
def closed(A, ix):
    sub = np.zeros(16, bool); sub[ix] = True
    return float(np.abs(A[~sub][:, ix]).max()) if (~sub).any() else 0.0
rows = []
for a in range(8):
    ix = plane_idx(a)
    clo = max(closed(KC, ix), closed(L8o, ix), closed(R8o, ix), closed(Gm, ix))
    Xp = restrict(KC, ix); Zp = restrict(L8o, ix); Yp = Xp @ Zp
    rel = (nrm(Xp @ Xp - np.eye(2)), nrm(Yp @ Yp - np.eye(2)), nrm(acomm(Xp, Yp)), nrm(Zp @ Zp + np.eye(2)), nrm(comm(Xp, Zp)))
    gk = restrict(Gm, ix); ratio = (gk @ np.linalg.inv(Zp))[0, 0] if abs(np.linalg.det(Zp)) > 1e-12 else float("nan")
    rows.append((a, clo, rel, ratio))
    print(f"  Ebene {a}: geschlossen unter K_C, L(e8), R(e8), G (Abweichung {clo:.0e}); X = K_C, Z = L(e8), Y = X Z: |X^2-1| {rel[0]:.0e}, |Y^2-1| {rel[1]:.0e}, |{{X,Y}}| {rel[2]:.0e}, |Z^2+1| {rel[3]:.0e}; |[X,Z]| = {rel[4]:.2f} (antikommutiert: {nrm(acomm(Xp, Zp)):.0e}); G|Ebene = ({ratio:+.3f}) * L(e8)|Ebene")
print("  Befund: Auf jeder der 8 Ebenen liefern K_C und L(e8) ein Pauli-Tripel (X, Y, Z), H = mX, {H,Y} = 0, [H,X] = 0 trivial; G = g_k Z mit g = -3/2 auf dem Kern und +1/2 auf den Richtungsebenen (bezogen auf Z = L(e8)): der G-Fluss ist die Drehung exp(theta_chir Z) mit Rate 3/2 bzw. 1/2, auf dem Kern mit entgegengesetzter Hand zu den Richtungsebenen. Re- und Im-Feld liegen beide auf Richtungsebenen (A-E1), haben also dieselbe Hand.")
# Eindeutigkeit des Tripels: alle (X, Y) mit X, Y in span{1, K_C, L8, K_C L8} auf der Ebene
def pauli_pairs(ix):
    basisops = [np.eye(2), restrict(KC, ix), restrict(L8o, ix), restrict(KC, ix) @ restrict(L8o, ix)]
    rng = np.random.default_rng(1); sols = 0; tot = 0
    # alle reellen 2x2-Involutionen X mit X^2 = 1, X != +-1 (symmetrisch): Kreis in span{K_C, K_C L8}; Y antikommutierend: ebenfalls
    angs = np.linspace(0, 2 * np.pi, 36, endpoint=False)
    def Xof(t): return math.cos(t) * basisops[1] + math.sin(t) * basisops[3]
    for t in angs:
        for t2 in angs:
            Xc, Yc = Xof(t), Xof(t2)
            tot += 1
            if nrm(Xc @ Xc - np.eye(2)) < 1e-9 and nrm(Yc @ Yc - np.eye(2)) < 1e-9 and nrm(acomm(Xc, Yc)) < 1e-9: sols += 1
    return sols, tot
s_, t_ = pauli_pairs(plane_idx(1))
print(f"  Eindeutigkeit (Ebene 1): von 36 x 36 Winkelpaaren (X, Y) auf dem Kreis span{{K_C, K_C L8}} erfuellen {s_} X^2 = Y^2 = 1, {{X,Y}} = 0: nur Paare mit Winkeldifferenz +-90 Grad (eine Schar, 2 x 36), d. h. das Tripel ist bis auf die Drehung um Z (exp(phi Z), phi = G-Fluss) und Spiegelung festgelegt")
print("  Symmetrie dieser Schar: gemeinsame Drehung/Spiegelung von (X, Y) beider Sektoren laesst (X1X2 + Y1Y2) invariant; die RELATIVE Drehung phi und Hand o der zwei Sektoren tut es nicht (Teil B: Tests auf Delta E).")
# Kern-/Richtungsverhaeltnis
print(f"  Dimension: Kern 1 Ebene (G-Gewicht 3/2), Richtungen 7 Ebenen (G-Gewicht 1/2); ein H443-Teilchen hat EIN Chiralitaets-Doublett, ein Sektor-Tripel R_m belegt DREI Richtungsebenen (m = 1..3): Teilchen <-> 3 Doublette, nicht 1 Doublett (Massenwerte l_k = 1 + sqrt2 cos(d + 2 pi k/3) je Kopie, H300:20).")
# Kern-/Richtungs-Zerlegung als Chiralitaets-Grading: Dimensionen
print(f"  Kandidat 'Kern gegen Richtung' als Grading (P_K - P_D): reelle Dimensionen 2 : 14 (komplex 1 : 7), also kein Zwei-Zustands-Chiralitaetsraum (L : R = 1 : 1 in H443). L(e8)/R(e8): auf dem Kern R = L, auf den Richtungen R = -L:")
print(f"    Kern: |R(e8) - L(e8)| auf (e0,e8) = {nrm(restrict(R8o - L8o, [0, 8])):.1e}; Richtungen: |R(e8) + L(e8)| auf (e1,e9) = {nrm(restrict(R8o + L8o, [1, 9])):.1e}  (G = -3/2 L(e8) auf dem Kern, +1/2 L(e8) auf den Richtungen)")
print("  J_B-Paar (M, T) (H436, H438, H440): wirkt auf (E, B)-Felder bzw. Frames, nicht auf die Sedenionenfelder R_m, I_m; kein Bild in den 2-Ebenen (H463 A). Spiegelung E<->B, nicht die Masse-Chiralitaets-Kopplung (H442:13). In H442 ist [H, O] != 0 (|[H,O]| = 2,83 m, 'Kein fester Faktor').")
# H442-artige Kontrolle: J_B als Vertauschung X <-> Y im Chiralitaetsraum (Hadamard-artig), H = mX
Oj = (sx_ + sy_) / math.sqrt(2)
print(f"  Kontrolle (Chiralitaetsraum): O = (X+Y)/sqrt2 (E<->B als X<->Y): O^2 = 1: {nrm(Oj @ Oj - I2):.0e}; O X O = Y: {nrm(Oj @ sx_ @ Oj - sy_):.0e}; |[H,O]|/m = {nrm(comm(sx_, Oj)):.4f} ungleich 0: J_B-Sprung und Masse-Sprung sind verschieden (H442).")

# ---- A3 / E3: Masse
print("\nA-E3  Masse M, Gamma (Brannen-Massen je Kopie, Gamma = m aus H443):")
def lam(d): return np.array([1 + math.sqrt(2) * math.cos(d + 2 * math.pi * k / 3) for k in range(3)])
lI = lam(DI); lR = lam(D0Z)
print(f"  Massenwerte l_k (Im, d = pi/12): {np.round(lI, 6).tolist()}; (Re, d = delta_Re): {np.round(lR, 6).tolist()}  (m_k ~ l_k^2: Im {np.round(lI**2, 5).tolist()}, Re {np.round(lR**2, 5).tolist()}; Skala/Einheit gesetzt)")
print("  Gamma = m folgt aus dem Chiralitaetssprung (H443); Bestand gibt Verhaeltnisse (Koide-Lage, Brannen), keinen absoluten Wert; welches l_k zu welcher Generation und welche Paarung (k, l) der Sektoren: Wahl innerhalb B4/H456 (Massenrang).")
# ---- A4 / E4: Spin
print("\nA-E4  Spin s = sigma1.sigma2: Strukturpruefung (su(2) aus Bestandsoperatoren, vertraeglich mit X, Y, Z der Chiralitaet?)")
lines = []
for a in range(1, 8):
    for b in range(a + 1, 8):
        pr = mul_rek(E[a], E[b]); c = int(np.argmax(np.abs(pr))); sg = float(np.sign(pr[c]))
        if 1 <= c <= 7 and (sorted((a, b, c)) not in [sorted(l[:3]) for l in lines]): lines.append((a, b, c, sg))
best = {}
Xs, Zs = KC, L8o; Ys = Xs @ Zs
for kind, OPf in (("L", Lop), ("R", Rop)):
    res_q = []; res_c = []; res_a = []
    for (a, b, c, sg) in lines:
        A, B, C = OPf(E[a]), OPf(E[b]), OPf(sg * E[c])
        # Quaternion-Relationen: A^2 = -1, AB = C, [A,B] = 2C (bis auf die Hand)
        rq = max(nrm(A @ A + I16), nrm(B @ B + I16), min(nrm(comm(A, B) - 2 * C), nrm(comm(A, B) + 2 * C)))
        rc = max(nrm(comm(op, Z)) for op in (A, B, C) for Z in (Xs, Ys, Zs))
        ra = max(nrm(comm(op, Z)) for op in (A, B, C) for Z in (Xs,))
        res_q.append(rq); res_c.append(rc); res_a.append(ra)
    best[kind] = (res_q, res_c, res_a)
    print(f"  {kind}(e_a) auf den 7 Quaternion-Geraden: min/max Rest der su(2)-Relationen {min(res_q):.3f}/{max(res_q):.3f}; Vertauschung mit X, Y, Z (K_C, K_C L8, L8): min/max {min(res_c):.3f}/{max(res_c):.3f}; mit X allein {min(res_a):.1e}/{max(res_a):.1e}")
# Mischoperator L+R und ad
print("  Kommentar: Die Operatoren L(e_a), R(e_a) bilden wegen Nichtassoziativitaet kein su(2) auf S (Rest > 0); ihre Vertauschung mit Y, Z (also der Hand G) ist verletzt. Ein Spin-su(2), das mit X, Y, Z vertauscht, fehlt in diesem Operatorensatz.")
# G-Fluss als Spinor-Holonomie
def expm_antisym(A, t):
    w, V = np.linalg.eig(A); return (V @ np.diag(np.exp(t * w)) @ np.linalg.inv(V)).real
hol = nrm(expm_antisym(Gm, 2 * math.pi) + I16)
print(f"  Spinor-Holonomie: exp(2 pi G) = -1: Abweichung {hol:.1e} (H247 A2); das ist ein Z2-Vorzeichen (Spin 1/2 als Holonomie), kein Pauli-Tripel sigma_i und kein Skalarprodukt sigma1.sigma2 mit Zustaenden Triplett/Singulett.")
print("  Befund E4: Kein Gegenstueck fuer sigma1.sigma2; der Spin-Zustand (Triplett s = +1, Singulett s = -3, Spinmittel) ist eine Zustandswahl (Teil B: sie aendert das Vorzeichen von Delta E im Zweig Z-a).")
# ---- A5 / E5: Ladung
print("\nA-E5  Ladung c = 0/1, Ladungsachse (H407-H411, CT-003): welche Wahlen bleiben, aendern sie |J| oder das Vorzeichen von Delta E?")
rows5 = []
for opname, Op in (("G", G16), ("L(e8)", L8), ("R(e8)", R8)):
    for sgOp in (+1, -1):
        for swap in (False, True):
            Wp = Wsum(I, R, sgOp * Op) if swap else Wsum(R, I, sgOp * Op)
            Wm = Wsum(I, Rm, sgOp * Op) if swap else Wsum(Rm, I, sgOp * Op)
            rows5.append((opname, sgOp, swap, abs(Wp), abs(Wm)))
print("  |W[Op]| bei sigma_rel = +1 / -1 fuer Op in {G, L(e8), R(e8)}, Vorzeichen +-, Re<->Im vertauscht (Etikett):")
for r_ in rows5: print(f"    Op {r_[0]:6s} Vorzeichen {r_[1]:+d} vertauscht {str(r_[2]):5s}: |W| = {r_[3]:.6f} / {r_[4]:.1e}")
vals = sorted(set(round(r_[3], 6) for r_ in rows5))
print(f"  verschiedene |W| bei +1: {vals}; bei -1 immer 0. Die Ladungs-Wahlen (Typ L/R, Vorzeichen der Achse, Etikett) aendern die Staerke (1,5 oder 3), nicht 'J != 0' und nicht das Vorzeichen von Delta E (Teil B, Staerken-Scan).")
print("  Fundstellen: H407:24 (Ladung bindet je Sektor nicht, Q* nur fuer q = 0, 1), H409:14,26 (Typ L/R, Vorzeichen der Achse: Konvention bzw. Bit), H411:14,25 (geladenes Lepton im Kern: ungestuetzt; Ruhe-Rate |G| als Masse scheitert).")
# ---- A6 / E6: Abstand
print("\nA-E6  Abstand r bzw. kappa/r: homogene Felder (H440:20, 'Bestand hat kein solches Profil'); kein Gegenstueck. Einfluss auf das Vorzeichen von Delta E: siehe B3 (x in [1e-3, 1e3]).")
# ---- A7 / E7: Kopplungsformen: Aequivalenz
print("\nA-E7  Kopplungsform: (i) H440 J = 4 q1.q2 mit Sprung X (ZZ-Kopplung), (ii) H443 (kappa/r)(X1X2 + Y1Y2)(sigma1.sigma2), (iii) W[G] (nur Staerke).")
def spec_H440(J, G): return np.sort(np.linalg.eigvalsh(-G * (np.kron(sx_, I2) + np.kron(I2, sx_)) + J * np.kron(sz_, sz_)))
def spec_H443(M, a): return np.sort(np.linalg.eigvalsh(H4(M / 2, M / 2, a)))
bestd = 1e9
for M_, a_ in ((2.0, 1.5), (2.0, 0.3), (1.0, 1.0), (2.0, -1.5)):
    s443 = spec_H443(M_, a_); dmin = 1e9
    for G_ in np.linspace(0.01, 5, 120):
        for J_ in np.linspace(-6, 6, 241):
            dmin = min(dmin, np.abs(spec_H440(J_, G_) - s443).max())
    bestd = min(bestd, dmin)
    print(f"  (M, a) = ({M_}, {a_}): H443-Spektrum {np.round(s443, 4).tolist()}; kleinster Abstand zu irgendeinem H440-Spektrum (G in [0,01; 5], J in [-6; 6]): {dmin:.4f}")
print(f"  Befund E7: Die Formen (i) und (ii) sind keine Umbenennung voneinander (kleinster Spektrumsabstand {bestd:.3f} > 0); H440-Spektrum ist symmetrisch {{+-J, +-sqrt(J^2+4G^2)}}, das H443-Spektrum (a != 0) nicht. (iii) hat keine Energieform, nur die Staerke.")

# ================================================================================================================ B
print("\n" + HDR + "\nB  Energiezweig und Delta E mit dem Woerterbuch; Vorzeichen-Test fuer jede verbleibende Wahl\n" + HDR)
def Hs(m1, m2, s, x, phi=0.0, o=+1): return H4(m1, m2, s * x, phi, o)
def track(m1, m2, s, xf, phi, o, branch="++", nstep=400):
    """verfolgt das Niveau, das bei x = 0 zu '++' (Energie +M, oben) bzw. '--' (-M, unten) gehoert, stetig bis x = xf (Ueberlappung)"""
    xs = np.linspace(0.0, xf, nstep + 1)
    w, V = np.linalg.eigh(Hs(m1, m2, s, 0.0, phi, o)); k = (len(w) - 1) if branch == "++" else 0
    v = V[:, k]; En = [w[k]]
    for xx in xs[1:]:
        w, V = np.linalg.eigh(Hs(m1, m2, s, xx, phi, o))
        ov = np.abs(V.conj().T @ v) ** 2; k = int(np.argmax(ov)); v = V[:, k]; En.append(w[k])
    return En[-1]
# B1: Kontrolle gegen Formeln
chk = 0.0
for (m1, m2) in ((1.0, 1.0), (1.0, 2.5)):
    for s in (+1, -3):
        for x in (0.3, 1.5):
            M = m1 + m2
            chk = max(chk, abs(track(m1, m2, s, x, 0.0, +1) - (s * x + math.sqrt(M * M + s * s * x * x))), abs(track(m1, m2, s, x, 0.0, +1, "--") - (s * x - math.sqrt(M * M + s * s * x * x))))
print(f"B0  Kontrolle: stetig verfolgtes E++ / E-- aus der 4x4-Matrix gegen H443 T3 sx +- sqrt(M^2+s^2x^2): max Abweichung {chk:.1e}")
# B1: Spin-Zustand im Zweig Z-a (phi = 0, o = +1) exakt
print("B1  Delta E_a(s) = s x + sqrt(M^2 + s^2 x^2) - M je Spin-Zustand (x > 0), exakt (Wolfram: k694b):")
print(f"    {'M':>5s} {'x':>5s} | {'Triplett s=+1':>14s} {'Singulett s=-3':>15s} {'Spinmittel 3:1':>15s} {'Mittel 1:1':>11s} | tiefer bei sigma_rel =")
for M_ in (1.0, 2.0, 5.0):
    for x_ in (0.3, 1.5, 3.0):
        dT = x_ + math.sqrt(M_ ** 2 + x_ ** 2) - M_; dS = -3 * x_ + math.sqrt(M_ ** 2 + 9 * x_ ** 2) - M_
        print(f"    {M_:5.1f} {x_:5.1f} | {dT:+14.6f} {dS:+15.6f} {(3 * dT + dS) / 4:+15.6f} {(dT + dS) / 2:+11.6f} | Tripl. {'-1' if dT > 0 else '+1'}, Singul. {'-1' if dS > 0 else '+1'}, 3:1 {'-1' if (3 * dT + dS) > 0 else '+1'}, 1:1 {'-1' if (dT + dS) > 0 else '+1'}")
# B2: Scan relative Rahmen (phi, o) und Massenpaare
print("\nB2  Scan: relativer Chiralitaets-Rahmen der Sektoren (Winkel phi in 24 Schritten, Hand o = +-1), Massenpaare, x in {0,3; 1,5}, je Spin-Zustand; Vorzeichen von Delta E = E_a(x) - E_a(0) (Zweig Z-a, stetig verfolgt)")
phis = [2 * math.pi * k / 24 for k in range(24)]
mp = [(1.0, 1.0), (1.0, 2.5), (0.3, 7.0)]
cnt = {"T": [0, 0, 0], "S": [0, 0, 0], "A": [0, 0, 0], "A11": [0, 0, 0], "T-": [0, 0, 0], "S-": [0, 0, 0]}   # [<0, =0, >0]
def bump(key, d):
    cnt[key][0 if d < -1e-9 else (2 if d > 1e-9 else 1)] += 1
t0 = time.time(); rowsB2 = []
for (m1, m2) in mp:
    M = m1 + m2
    for phi in phis:
        for o in (+1, -1):
            for xf in (0.3, 1.5):
                dT = track(m1, m2, +1, xf, phi, o) - M; dS = track(m1, m2, -3, xf, phi, o) - M
                dTn = track(m1, m2, +1, -xf, phi, o) - M; dSn = track(m1, m2, -3, -xf, phi, o) - M
                bump("T", dT); bump("S", dS); bump("A", (3 * dT + dS) / 4); bump("A11", (dT + dS) / 2)
                bump("T-", dTn); bump("S-", dSn)
                rowsB2.append((m1, m2, phi, o, xf, dT, dS))
print(f"    ({len(rowsB2)} Zeilen, {time.time() - t0:.0f} s; Spalten: Anteil Delta E < 0 / = 0 / > 0)")
nrow = len(rowsB2)
for key, lab in (("T", "Triplett s=+1, x>0"), ("S", "Singulett s=-3, x>0"), ("A", "Spinmittel 3:1, x>0"), ("A11", "Spinmittel 1:1 (nicht physikalisch gewichtet), x>0"), ("T-", "Triplett s=+1, x<0 (relatives Vorzeichen der Kopplung)"), ("S-", "Singulett s=-3, x<0")):
    c = cnt[key]; print(f"    {lab:58s}: {c[0] / nrow:6.3f} / {c[1] / nrow:6.3f} / {c[2] / nrow:6.3f}")
# Teilmenge phi = 0, o = +1 und die Winkelabhaengigkeit
sub = [r for r in rowsB2 if abs(r[2]) < 1e-12 and r[3] == +1]
print(f"    nur phi = 0, o = +1 ({len(sub)} Zeilen): Triplett Delta E in [{min(r[5] for r in sub):+.4f}, {max(r[5] for r in sub):+.4f}], Singulett in [{min(r[6] for r in sub):+.4f}, {max(r[6] for r in sub):+.4f}]")
for o in (+1, -1):
    for xf in (1.5,):
        d = [(r[2], r[5], r[6]) for r in rowsB2 if r[3] == o and r[0] == 1.0 and r[1] == 1.0 and r[4] == xf]
        print(f"    (m1, m2) = (1, 1), x = {xf}, Hand o = {o:+d}: Delta E_Triplett(phi) min/max = {min(t[1] for t in d):+.4f}/{max(t[1] for t in d):+.4f}; Singulett min/max = {min(t[2] for t in d):+.4f}/{max(t[2] for t in d):+.4f}")
# Spinmittel (3:1) Vorzeichen: Anteile
print("    Folge: Im Zweig Z-a haengt das Vorzeichen von Delta E am Spin-Zustand und am relativen Vorzeichen der Kopplung (Rahmen/Hand der Sektoren), nicht am Abstand und nicht an der Masse.")
# B3: Staerke / Abstand / Masse (analytische Formeln, grosse Gitter)
print("\nB3  Staerke x (Abstand r), Masse M: Vorzeichen je Zweig und Spin-Zustand ueber ein Gitter M, x in [1e-3, 1e3] (log, 61 x 61), phi = 0, o = +1")
Ms = np.logspace(-3, 3, 61); xs_ = np.logspace(-3, 3, 61); MM, XX = np.meshgrid(Ms, xs_)
dT = XX + np.sqrt(MM ** 2 + XX ** 2) - MM; dS = -3 * XX + np.sqrt(MM ** 2 + 9 * XX ** 2) - MM; dA = (3 * dT + dS) / 4
dB = -np.sqrt(XX ** 2 + 4) + 2.0                      # Z-b mit G = 1: E(J) - E(0) = -sqrt(J^2+4) + 2
dB2 = np.array([[Eb(x_, g_) - Eb(0.0, g_) for g_ in Ms] for x_ in xs_])
dC1 = (3 * (XX - np.sqrt(MM ** 2 + XX ** 2)) + (-3 * XX - np.sqrt(MM ** 2 + 9 * XX ** 2))) / 4 - (-MM)
print(f"    Z-a Triplett: min Delta E = {dT.min():.2e} (>0 im ganzen Gitter: {bool((dT > 0).all())}); Singulett: max = {dS.max():.2e} (<0 im ganzen Gitter: {bool((dS < 0).all())}); Spinmittel 3:1: min {dA.min():.2e} (>0: {bool((dA > 0).all())})")
print(f"    Z-b (G = M-Gitter, x = J): max Delta E = {dB2.max():.2e} (<0 im ganzen Gitter: {bool((dB2 < 0).all())}); Z-c1 (Spinmittel): max Delta E = {dC1.max():.2e} (<0: {bool((dC1 < 0).all())})")
print("    Folge: Masse M und Staerke x (also Abstand r, E6) aendern das Vorzeichen nicht; die Wahl Spin-Zustand (E4), das relative Vorzeichen der Kopplung (Rahmen/Hand, E2/E7) und die Zweig-/Formwahl (E7) tun es.")
# B4: Delta E mit den Bestandswerten, Wahl je Form
print("\nB4  Delta E bei den Bestandswerten x = F1 = 1,5 (sigma_rel = +1 gegen J = 0 bei -1), M = 2 (E3 gesetzt), nach Dictionary-Variante:")
variants = [
    ("V1  Chiralitaet (H443), Zweig positive Energie Z-a, Spinmittel 3:1, Rahmen gleich", Ea_avg(1.5, 2.0) - Ea_avg(0.0, 2.0)),
    ("V2  wie V1, Triplett s = +1", Ea_trip(1.5, 2.0) - Ea_trip(0.0, 2.0)),
    ("V3  wie V1, Singulett s = -3", -3 * 1.5 + math.sqrt(4 + 9 * 1.5 ** 2) - 2.0),
    ("V4  Chiralitaet (H443), Paarzweig Z-c1, Spinmittel", Ec1_avg(1.5, 2.0) - Ec1_avg(0.0, 2.0)),
    ("V5  J_B-Paar (H440), Grundzustand Z-b, Gamma = 1", Eb(1.5) - Eb(0.0)),
    ("V6  wie V1 mit gespiegeltem Rahmen (x -> -x), Triplett", -1.5 + math.sqrt(4 + 1.5 ** 2) - 2.0),
]
for lab, d in variants: print(f"    {lab:92s}: Delta E = {d:+.6f}  -> sigma_rel = {'+1' if d < 0 else '-1'} tiefer")
print("    Das Vorzeichen wechselt zwischen V1/V2/V6/V3-V5: Das Woerterbuch (E2, E4, E7) legt es nicht fest.")
# B5: Welcher Zweig unter dem Woerterbuch?
print("\nB5  Energiezweig unter dem Woerterbuch: positive Energie (V1-V3), Paarzweig (V4) oder Grundzustand der J_B-Form (V5)?")
print("    Lepton-Familien sind im Bestand Spektren der Operatoren C(1, d) (H300:20, Massen l_k^2 >= 0) -> 'positive Energie' ist die einzige Lesart mit Gegenstueck fuer ein massives Teilchen; der Paarzweig ist der H443-Antiteilchen-Zweig (H444 Lesart A/C: C tauscht nicht Re <-> Im); die H440-Form hat kein Sedenionen-Bild. Ein Bestandssatz, der 'Leptonen = Zweig positiver Energie' sagt, fehlt jedoch (H463 C: 0 Treffer).")
print(f"\nLaufzeit {time.time() - t_start:.0f} s.  Ende k694.")
