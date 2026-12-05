"""k693 (H463): Welcher Energiezweig gilt fuer die Kopplung von Re- und Im-Sektor?  Teile A-D gemaess Vorab_H463.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k693_energiezweig_h463.py > k693_out.txt
Importe (exec der Definitionen ohne deren Ausgaben): k691 (../hand_g_orientierung_h461/) bis vor dem Hauptteil (Re_f, Im_f, Wsum, herm, COMB, srel, pm, TRIPS, tN, gN, G16, DI, PI, n664 ...).
Bezeichnung wie H461/H462: eps = Drehsinn, sigma_rel = eps_R*eps_I, Bezug eps_I = +1, also sigma_rel = eps_R.  J-Formen F1 |W[G]|, F2 Re W, F3 Im W, F4 ov = sum_m R_m.I_m (wie k692).
Zweige: Z-a positive Energie (H443 E++), Z-b Grundzustand (H440), Z-c Paarzweig/See (H443 E--, H444 Lesart A), Z-d keine Energie (Spektrum, H462 C3).
"""
import contextlib, io, math, os, subprocess, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
t_start = time.time()
p91 = os.path.join(base, "hand_g_orientierung_h461", "k691_hand_g_orientierung_h461.py")
s91 = open(p91).read(); s91 = s91[:s91.index('print(HDR); print("H461 (k691)')]
ns = {"__name__": "k691pre", "__file__": p91}
cwd = os.getcwd(); os.chdir(os.path.dirname(p91))
with contextlib.redirect_stdout(io.StringIO()): exec(compile(s91, "k691pre", "exec"), ns)
os.chdir(cwd)
globals().update({k: ns[k] for k in ("Re_f", "Im_f", "Wsum", "herm", "COMB", "srel", "pm", "TRIPS", "tN", "gN", "G16", "DI", "PI", "n664", "n17")})
XPHI = n664["X"]; Cop = n17["Cop"]
np.set_printoptions(linewidth=200, suppress=True, precision=6, legacy="1.25")
HDR = "=" * 150
D0Z = (PI / 6 - XPHI) / 2
PAIRS = [(DI, DI), (DI, D0Z)]
print(HDR); print("H463 (k693)  Welcher Energiezweig gilt fuer die Kopplung von Re- und Im-Sektor?  Teile A-D gemaess Vorab_H463.md (ohne Urteil)"); print(HDR)
print(f"Importzeit {time.time() - t_start:.0f} s; (N)-Tripel {len(TRIPS)}; delta_I = pi/12; Z01-Lesart delta_Re = (pi/6 - x)/2 = {D0Z:.6f} (x = phi = {XPHI:.10f}); sigma_rel = eps_R*eps_I (Bezug eps_I = +1).")

# ================================================================================================================ Energiefunktionen
def Ea_avg(x, M):   # H443 T3: E++ = s x + sqrt(M^2 + s^2 x^2); Spinmittel ueber Triplett (s=+1, 3 Zustaende) und Singulett (s=-3)
    return (3 * (x + np.sqrt(M * M + x * x)) + (-3 * x + np.sqrt(M * M + 9 * x * x))) / 4
def Ea_trip(x, M): return x + np.sqrt(M * M + x * x)
def Eb(J, G=1.0): return -np.sqrt(J * J + 4 * G * G)                      # H440 Grundzustand
def Ec1_avg(x, M):  # H443 Paarzweig E-- = s x - sqrt(M^2 + s^2 x^2), Spinmittel
    return (3 * (x - np.sqrt(M * M + x * x)) + (-3 * x - np.sqrt(M * M + 9 * x * x))) / 4
def Ec2_avg(x):     # H444 Lesart A, gleiche Massen: E = -s x +- |s x|; tiefster Wert, Spinmittel
    return (3 * (-x - np.abs(x)) + (3 * x - 3 * np.abs(x))) / 4

# ================================================================================================================ D (Kontrollen)
print("\n" + HDR + "\nD  Kontrollen\n" + HDR)
def sig(i):
    return [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)][i]
I2 = np.eye(2, dtype=complex)
def kron(*a):
    o = np.array([[1]], complex)
    for m in a: o = np.kron(o, m)
    return o
try:
    from qiskit.quantum_info import SparsePauliOp
    for J in (0.0, 0.5, 1.5, 3.0):
        Hq = SparsePauliOp.from_list([("IX", -1.0), ("XI", -1.0), ("ZZ", J)]).to_matrix(); ev = np.sort(np.linalg.eigvalsh(Hq))
        print(f"D1  H440 Qiskit (Gamma = 1) J = {J}: E0 = {ev[0]:.10f} gegen -sqrt(J^2+4) = {Eb(J):.10f}; Abweichung {abs(ev[0] - Eb(J)):.1e}; Spektrum {np.round(ev, 6).tolist()}")
except Exception as e:
    print("D1  Qiskit nicht verfuegbar:", e)
# H443 T3: Block {|++>,|-->} = [[M+sx, -sx],[-sx, -M+sx]]; E++ = sx + sqrt(M^2+s^2x^2)
mx = 0.0
for M in (1.0, 2.0):
    for x in (0.0, 0.3, 1.5):
        for s in (1.0, -3.0):
            Bk = np.array([[M + s * x, -s * x], [-s * x, -M + s * x]]); ev = np.sort(np.linalg.eigvalsh(Bk))
            mx = max(mx, abs(ev[1] - (s * x + math.sqrt(M * M + s * s * x * x))), abs(ev[0] - (s * x - math.sqrt(M * M + s * s * x * x))))
print(f"D2  H443 T3 Block (M, x, s) in {{1,2}} x {{0,0.3,1.5}} x {{+1,-3}}: max Abweichung E++/E-- gegen s x +- sqrt(M^2+s^2x^2): {mx:.1e}; Spinmittel E++ bei M=1,x=1.5: {Ea_avg(1.5, 1.0):.6f} (M = 1: Verschiebung {Ea_avg(1.5, 1.0) - 1:+.6f}), E-- {Ec1_avg(1.5, 1.0):+.6f}")
# H444 Lesart A Sektor {|+->,|-+>}: [[D - sx, sx],[sx, -D - sx]], D = 0: E = -sx +- |sx|
mxA = 0.0
for x in (0.3, 1.0, -0.7):
    for s in (1.0, -3.0):
        ev = np.sort(np.linalg.eigvalsh(np.array([[-s * x, s * x], [s * x, -s * x]]))); mxA = max(mxA, abs(ev[0] - (-s * x - abs(s * x))), abs(ev[1] - (-s * x + abs(s * x))))
print(f"D3  H444 Lesart A (D = 0): Triplett {{-2x, 0}}, Singulett {{0, 6x}} (x = 1: {np.round(np.sort(np.linalg.eigvalsh(np.array([[-1.0, 1.0], [1.0, -1.0]]))), 6).tolist()}, s=-3: {np.round(np.sort(np.linalg.eigvalsh(np.array([[3.0, -3.0], [-3.0, 3.0]]))), 6).tolist()}); max Abw. {mxA:.1e}")
# Spinmittel mit voller 4x4-Spinraum-Konstruktion (H443: W = x (X1X2+Y1Y2)(sigma1.sigma2)); Spinmittel ueber 4 Spinzustaende
def full_H443(m1, m2, x):
    X = sig(0); Y = sig(1); Zz = sig(2)
    # Hilbertraum: Chiralitaet1 (2) x Chiralitaet2 (2) x Spin1 (2) x Spin2 (2); H_i = m_i X_i (Chiralitaetsraum, H443 T1)
    ops = lambda c1, c2, s1, s2: kron(c1, c2, s1, s2)
    H0 = m1 * ops(X, I2, I2, I2) + m2 * ops(I2, X, I2, I2)
    SS = sum(ops(I2, I2, sig(i), sig(i)) for i in range(3))
    W = x * (ops(X, X, I2, I2) + ops(Y, Y, I2, I2)) @ SS
    return H0 + W
x0 = 0.7; m1 = m2 = 1.0
Hf = full_H443(m1, m2, x0); evf = np.sort(np.linalg.eigvalsh(Hf))
# erwartete Niveaus: Chiralitaets-Bloecke ++, --, +-, -+ (X-Eigenbasis) fuer s in {+1 (x3), -3 (x1)}
exp = []
for s, mult in ((1.0, 3), (-3.0, 1)):
    M = m1 + m2; Dm = m1 - m2
    exp += [s * x0 + math.sqrt(M * M + s * s * x0 * x0)] * mult + [s * x0 - math.sqrt(M * M + s * s * x0 * x0)] * mult
    exp += [-s * x0 + math.sqrt(Dm * Dm + s * s * x0 * x0)] * mult + [-s * x0 - math.sqrt(Dm * Dm + s * s * x0 * x0)] * mult
exp = np.sort(np.array(exp))
print(f"D4  H443 voller 16x16-Operator H = m1 X1 + m2 X2 + x (X1X2+Y1Y2)(s1.s2) (m1 = m2 = 1, x = {x0}): max |Eigenwert - H443/H444-Formel| = {np.max(np.abs(evf - exp)):.1e}; hoechster Wert {evf[-1]:.6f} (E++ Triplett {1*x0 + math.sqrt(4 + x0 * x0):.6f}); tiefster {evf[0]:.6f}")
R = Re_f(+1, 0, +1, DI, tN); I = Im_f(+1, DI, tN)
Rm = Re_f(-1, 0, +1, DI, tN)
print(f"D5  H462: |W[G]| = {abs(Wsum(R, I, G16)):.6f} bei sigma_rel = +1, {abs(Wsum(Rm, I, G16)):.2e} bei -1; Energiedifferenz H440-Form F1 bei |W| = 3/2: E0(+1) - E0(-1) = {Eb(1.5) - Eb(0.0):+.6f} (H462: -0,5).")

# ================================================================================================================ A
print("\n" + HDR + "\nA  Woerterbuch: Re-/Im-Sektor gegen die Objekte von H440/H443/H444/H445\n" + HDR)
def git_grep(pat, paths):
    r = subprocess.run(["git", "-C", HERE, "grep", "-n", "-i", "-E", pat, "--"] + paths, capture_output=True, text=True)
    return [l for l in r.stdout.splitlines() if l.strip()]
tops = ["schwankung_zweite_ordnung_h440", "gamma_masse_h442", "chiralitaetssprung_h443", "teilchen_antiteilchen_h444", "ladung_dipol_h445", "leck_m_t_h436", "jb_sprung_austausch_h438"]
pth = [os.path.join(base, t) for t in tops]
for pat in (r"Lepton", r"Re-Sektor|Im-Sektor|Re-Feld|Im-Feld|Neutrino", r"geladen", r"Generation"):
    hits = [h for h in git_grep(pat, [p + "/Ergebnis_*.md" for p in pth] + [p + "/Vorab_*.md" for p in pth])]
    print(f"  A0  git grep '{pat}' in Ergebnis/Vorab H436, H438, H440, H442-H445: {len(hits)} Treffer" + ("" if not hits else ": " + " | ".join(h[-110:] for h in hits[:4])))
hitsP = git_grep(r"R_m|I_m|Re_f|Im_f|G16", [os.path.join(p, "*.py") for p in pth])
print(f"  A0b git grep Re-/Im-Feldtripel (R_m, I_m, Re_f, Im_f, G16) im Code H436-H445: {len(hitsP)} Treffer")
print("""  Objekte der Vorgaenger:
    H440: zwei J_B-Paare (M,T) mit Sprungamplitude Gamma (gesetzt); J = 4 q1.q2 (J_B-ungerader Teil q); keine Chiralitaet, keine Masse, kein Spin.
    H443: zwei Teilchen mit Massen m1, m2; Chiralitaetsraum (X, Y), Spin sigma1.sigma2, Abstand r, Kopplungsstaerke kappa = alpha (gesetzt, H441); Gamma = m.
    H444/H445: Teilchen-Antiteilchen (Dirac-See A / Ladungskonjugation C); Ladung (Vektorstrom) gegen Dipol (Tensor-Bilinear).
  Objekte des Re/Im-Aufbaus (H461/H462): zwei Phasentripel R_m, I_m in 16 Dimensionen (m = 1..3 Richtungen; Re: delta_R, Reihenfolge g/g^-1, Klasse j; Im: delta_I), Hand G, W = <V_Re, G V_Im> = -(i/2) sum <R_m,I_m>.
  Zuordnung (Spalte: Objekt in H440-H445 | Gegenstueck im Re/Im-Aufbau | Status):""")
rows_A = [
 ("Paar 1, Paar 2", "Re-Sektor, Im-Sektor (je ein Phasentripel)", "WAHL: Bestand nennt keine Zuordnung (A0: kein einschlaegiger Treffer fuer Lepton/Re-/Im-Sektor in H436-H445; 'Leptonen' nur als Lambda-Skala, 'Neutrino' nur Massenvergleich); Re <-> Teilchen 1 gesetzt; J_B-Paar (M,T) hat im Tripel kein Gegenstueck"),
 ("Chiralitaet X, Y (H443)", "G wirkt als Phase -i/2 auf den Richtungen; L(e8) = 2W, R(e8) = -2W (H462 C4)", "WAHL: X, Y sind Pauli-Matrizen im Chiralitaetsraum; die Re/Im-Felder haben keinen solchen Raum, Hand G ist nur eine feste Phase (D5)"),
 ("Masse M = m1 + m2, Gamma = m", "Massenwerte des Operators C(1,d) (1 + sqrt2 cos(d + 2 pi k/3)), je Sektor ein Spektrum", "WAHL: welche Masse zu welcher Richtung m / welchem Eigenwert; W summiert ueber alle 3 Richtungen, M ist eine Zahl: Zuordnung Richtung -> Generation noetig"),
 ("Spin sigma1.sigma2, s", "keins (Felder R_m, I_m tragen keinen Spin-Index)", "WAHL: s ist Zustandsgroesse; im Spinmittel faellt erste Ordnung weg, es bleibt s^2-Mittel 3/2"),
 ("Abstand r, kappa/r", "keins (homogene Felder, H440 Z.19-20 'Bestand hat kein Profil')", "KEIN Gegenstueck: Form (ii) nicht abbildbar; J im Re/Im-Aufbau ist eine Zahl ohne r"),
 ("J = 4 q1.q2 (J_B-ungerader Teil)", "F4 ov = sum R_m.I_m (reelles Skalarprodukt) oder F1-F3 aus W", "WAHL: J_B-Zerlegung fuer die Tripel ist nicht definiert; H462 hat F1-F4 gewaehlt"),
 ("Teilchen/Antiteilchen (H444 A/C)", "Re/Im = neutral/geladen (c = 0/1), nicht Teilchen/Antiteilchen", "KEIN Gegenstueck: Ladungskonjugation C tauscht nicht Re <-> Im"),
]
for a, b, c in rows_A: print(f"    {a:34s} | {b:60s} | {c}")
print("  A-Fazit: Das Woerterbuch ist nicht eindeutig; alle sieben Zeilen brauchen benannte Wahlen oder haben kein Gegenstueck.")

# ================================================================================================================ B
print("\n" + HDR + "\nB  Energie je Zweig und Form bei sigma_rel = +1 / -1 (Zeilen wie k692: 1344 Tripel x 2 (dI,dR) x s_Re x j x 4 Kombinationen)\n" + HDR)
def jforms(R, I):
    W = Wsum(R, I, G16); ov = sum(float(a @ b) for a, b in zip(R, I))
    return (abs(W), W.real, W.imag, ov)
FN = ("F1 |W|", "F2 ReW", "F3 ImW", "F4 ov")
rowsJ = {+1: [], -1: []}
for t in TRIPS:
    for (dI, dR) in PAIRS:
        for s in (1, -1):
            for j in range(3):
                for c in COMB:
                    rowsJ[srel(c)].append(jforms(Re_f(c[0], j, s, dR, t), Im_f(c[1], dI, t)))
J = {sg: np.array(v) for sg, v in rowsJ.items()}
print(f"  Zeilen: sigma_rel = +1: {len(J[+1])}, sigma_rel = -1: {len(J[-1])}; max |J| bei sigma_rel = -1 (alle Formen): {np.max(np.abs(J[-1]), axis=0).tolist()} (J = 0)")
print(f"  |J| bei sigma_rel = +1: min {np.min(np.abs(J[+1]), axis=0).round(6).tolist()}, max {np.max(np.abs(J[+1]), axis=0).round(6).tolist()}; Anteil J = 0: {[float(np.mean(np.abs(J[+1][:, k]) < 1e-9)) for k in range(4)]}")
# Zweige: Energie-Differenz DE = E(J) - E(0) pro Zeile (sigma_rel = -1 hat J = 0, also E(0) die Energie bei -1)
BR = {}
for M in (1.0, 2.0):
    BR[f"Z-a  H443 E++ Spinmittel (M={M:g})"] = lambda x, M=M: Ea_avg(x, M) - Ea_avg(0.0 * x, M)
    BR[f"Z-a' H443 E++ Triplett s=+1 (M={M:g})"] = lambda x, M=M: Ea_trip(x, M) - Ea_trip(0.0 * x, M)
BR["Z-b  H440 E0 = -sqrt(J^2+4G^2), G=1"] = lambda x: Eb(x) - Eb(0.0 * x)
BR["Z-b' H440 E0, G=0.3"] = lambda x: Eb(x, 0.3) - Eb(0.0 * x, 0.3)
for M in (1.0, 2.0):
    BR[f"Z-c1 H443 E-- Paarzweig Spinmittel (M={M:g})"] = lambda x, M=M: Ec1_avg(x, M) - Ec1_avg(0.0 * x, M)
BR["Z-c2 H444 Lesart A tiefstes Niveau Spinmittel (D=0)"] = lambda x: Ec2_avg(x) - Ec2_avg(0.0 * x)
print("  Energie-Unterschied DE = E(sigma_rel = +1) - E(sigma_rel = -1)  [E(-1) = E(J=0)]; Vorzeichen negativ = sigma_rel = +1 tiefer (K3).")
print(f"    {'Zweig':56s} | {'Form':7s} | {'DE min':>10s} {'DE max':>10s} | Anteil DE<0  DE=0  DE>0 | Vorzeichen")
verd = {}
for name, f in BR.items():
    for k, fn in enumerate(FN):
        d = f(J[+1][:, k]); neg = float(np.mean(d < -1e-12)); zer = float(np.mean(np.abs(d) <= 1e-12)); pos = float(np.mean(d > 1e-12))
        v = "+1 tiefer" if (neg > 0 and pos == 0) else ("-1 tiefer" if (pos > 0 and neg == 0) else ("gleich" if zer == 1 else "gemischt"))
        verd[(name, fn)] = v
        print(f"    {name:56s} | {fn:7s} | {d.min():+10.6f} {d.max():+10.6f} | {neg:11.3f} {zer:5.3f} {pos:5.3f} | {v}")
print("  Z-d  keine Energie (Spektrum unveraendert, H462 C3): DE = 0 per Konstruktion; Kontrolle Spektrum siehe unten.")
print("  Physikalische Z01-Zeile (eps_I = +1, s_Re = +1, delta_I = pi/12, delta_Re = D0Z, Tripel kanonisch), j = 0: J(F1..F4) = ", end="")
Rz = Re_f(+1, 0, +1, D0Z, tN); Iz = Im_f(+1, DI, tN); fz = jforms(Rz, Iz); print(np.round(fz, 5).tolist())
for nm, e in (("Z-a (M=2)", Ea_avg(fz[0], 2.0) - Ea_avg(0.0, 2.0)), ("Z-b", Eb(fz[0]) - Eb(0.0)), ("Z-c1 (M=2)", Ec1_avg(fz[0], 2.0) - Ec1_avg(0.0, 2.0)), ("Z-c2", Ec2_avg(fz[0]) - Ec2_avg(0.0))):
    print(f"      {nm:12s} Form F1 (|W| = {fz[0]:.4f}): E(+1) - E(-1) = {e:+.6f}")

# Zweigvergleich pro Zeile (gleiche Form F1)
da = BR["Z-a  H443 E++ Spinmittel (M=2)"](J[+1][:, 0]); db = BR["Z-b  H440 E0 = -sqrt(J^2+4G^2), G=1"](J[+1][:, 0])
print(f"  Zweig-Widerspruch (F1, M=2): Z-a hebt (DE {da.min():+.4f}..{da.max():+.4f}) und Z-b senkt (DE {db.min():+.4f}..{db.max():+.4f}) in allen {len(da)} Zeilen des gleichen Objekts: Vorzeichen entgegengesetzt in {float(np.mean((da > 0) & (db < 0))):.3f} der Zeilen.")
# Reine Gleichgewichtung beider C-Bilder (HS(0) = a=b, rueckwaerts/README Z.84): Mittel von Z-a und Z-c1 (Teilchen- und Antiteilchenbild gleich)
dc1 = BR["Z-c1 H443 E-- Paarzweig Spinmittel (M=2)"](J[+1][:, 0])
print(f"  Gleichgewichtetes Bild beider Zweige (Z-a und Z-c1 je 1/2, F1, M=2): DE = {np.min((da + dc1) / 2):+.2e} .. {np.max((da + dc1) / 2):+.2e} (H443: E++ und E-- spiegelsymmetrisch, Spinmittel); Mittel Z-a und Z-b: {np.min((da + db) / 2):+.4f} .. {np.max((da + db) / 2):+.4f}")

# Z-d Spektrum
print("\n  Z-d  Spektrum des gemeinsamen Massenoperators (H462 C3): sortierte Eigenwerte der formalen 6x6-Verdopplung H2(lam) = [[A^R, lam X],[lam X^+, A^I]] und Spur, kanonisch, d = pi/6 - x")
def gram(Fa, Fb, Cm): return np.array([[herm(a, Cm @ b) for b in Fb] for a in Fa])
Cm = Cop(gN, PI / 6 - XPHI)
for lam in (0.0, 0.1, 0.5):
    ev_by = {}
    for c in COMB:
        Rr = Re_f(c[0], 0, +1, D0Z, tN); Ii = Im_f(c[1], DI, tN)
        AR = gram(Rr, Rr, Cm); AI = gram(Ii, Ii, Cm); Xm = gram(Rr, Ii, Cm)
        ev_by[(c[0], c[1])] = np.sort(np.linalg.eigvalsh(np.block([[AR, lam * Xm], [lam * Xm.conj().T, AI]])))
    ks = list(ev_by)
    sp = {k: ev_by[k] for k in ks if srel(k) == +1}; sm = {k: ev_by[k] for k in ks if srel(k) == -1}
    kp = next(iter(sp)); km = next(iter(sm))
    print(f"    lam = {lam}: sigma_rel +1 EW {np.round(sp[kp], 5).tolist()} (Spur {sp[kp].sum():.6f}); sigma_rel -1 EW {np.round(sm[km], 5).tolist()} (Spur {sm[km].sum():.6f}); max |EW(+1) - EW(-1)| = {np.max(np.abs(sp[kp] - sm[km])):.5f}")

# ================================================================================================================ C
print("\n" + HDR + "\nC  Zweig-Regel des Bestands fuer ein Objekt mit BEIDEN Sektoren (git grep; Pfade unter notes/research/hilbert_shift_felder_2026_11_24/)\n" + HDR)
repo = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
def grepl(pat, paths):
    r = subprocess.run(["git", "-C", repo, "grep", "-n", "-i", "-E", pat, "--"] + paths, capture_output=True, text=True)
    return [l for l in r.stdout.splitlines() if l.strip()]
SC = ["notes", "sources/research", "paper", "wiki"]
EX = [":!*.py", ":!*.wl", ":!*.txt", ":!notes/research/hilbert_shift_felder_2026_11_24/energiezweig_h463", ":!notes/research/hilbert_shift_felder_2026_11_24/kopplung_w_h462"]
for lab, pat in (("C1 'Lepton' zusammen mit 'positive(r) Energie' (eine Zeile)", r"Lepton.*(positive[rn]? Energie)|(positive[rn]? Energie).*Lepton"),
                 ("C2 'Lepton' zusammen mit 'Grundzustand'", r"Lepton.*Grundzustand|Grundzustand.*Lepton"),
                 ("C3 'Re-Sektor|Im-Sektor' zusammen mit Zweig/Energie", r"(Re|Im)-Sektor.*(Energiezweig|Zweig (positiver|negativer) Energie|Paarzweig|Grundzustand)"),
                 ("C4 'Paarzweig' / 'Zweig positiver Energie' ausserhalb H443-H445", r"Paarzweig|Zweig (positiver|negativer) Energie|Zustand (beider )?positiver Energie")):
    h = grepl(pat, SC + EX)
    print(f"  {lab}: {len(h)} Treffer")
    for l in h[:6]: print("      " + l[:230].replace("notes/research/hilbert_shift_felder_2026_11_24/", ""))
print("""  Fundstellen der einzelnen Zweig-Aussagen (Datei:Zeile):
    Z-b  Grundzustand/Energie minimal: schwankung_zweite_ordnung_h440/Ergebnis_H440.md:9,16 (Verschiebung <= 0; Grundenergie); stoss_entscheidung_h324/Ergebnis_H324_Stoss_Entscheidung.md:68 (A2), 90, 112 ('HS(0) stabil', ein Feld); wiki/Forschungsstand.md:995.
    Z-a/Z-c  zwei Zweige desselben Systems: chiralitaetssprung_h443/Ergebnis_H443.md:18 ('Im Zweig beider negativer Energie (Paarzweig) gleicher Betrag, anziehend'), :25 (T3 E++), :41-42; teilchen_antiteilchen_h444/Vorab_H444.md:8, :16-17; Ergebnis_H444.md:13-14 (Lesart A/C). H443 und H444 geben beide Zweige an, waehlen keinen als 'Leptonen'.
    gemeinsame Hand beider Sektoren: chirale_kopplung_h434/Vorab_H434.md:20 (ein G, ein Fluss), hand_g_orientierung_h461/Ergebnis_H461.md:8, :14 (nur gleiche Hand, keine Energieregel).
    beide Bilder zu gleichen Teilen: rueckwaerts/README.md:84 (HS(0) = a=b: Teilchen- und Antiteilchenbild gleich gewichtet).
    keine einschlaegige Lepton-Aussage: H436-H445 nennen Lepton/Neutrino nur als Lambda-Skala bzw. Massenvergleich (A0); einzige Naehe zu 'Teilchen in positiver Energie': chiralitaetssprung_h443/Vorab_H443.md:27 (Ansatz 'beide im Grundzustand positiver Energie', Modellannahme fuer zwei Teilchen, kein Lepton-Bezug).""")
print("  C-Fazit: Der Bestand enthaelt keine Zweig-Regel, die (Re, Im) als ein Objekt behandelt. Z-b gilt fuer ein Feld (H324) bzw. das Spektrum zweier J_B-Paare (H440), Z-a/Z-c sind die beiden Zweige von H443 fuer zwei Teilchen. Fuer dasselbe Objekt (zwei Paare) geben H440 (Grundzustand, senkt) und H443 (positiver Zweig, hebt) entgegengesetzte Vorzeichen; kein Text waehlt.")
print(f"\nLaufzeit {time.time() - t_start:.0f} s.  Ende k693.")
