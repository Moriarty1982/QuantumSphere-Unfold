"""k695 (H465): Ist 'Leptonen = Zustaende positiver Energie' im Bestand begruendet, und haelt dann die Spannung zu Z01?  Teile A-D gemaess Vorab_H465.md (OHNE Urteil).
Aufruf aus diesem Ordner im Repo: python3 k695_positive_energie_h465.py > k695_out.txt
Importe (exec der Definitionen ohne deren Ausgaben): k694 (../woerterbuch_sektor_teilchen_h464/) bis vor dem Hauptteil (darin k693 -> k691: Re_f, Im_f, Wsum, herm, G16, L8, R8, TRIPS, tN, DI, D0Z, Ea_avg, Ea_trip, Eb, Ec1_avg ...).
Bezeichnung wie H464: sigma_rel = eps_R*eps_I; Delta E = E(sigma_rel=+1) - E(sigma_rel=-1), bei -1 ist J = 0 (x = 0); x = F1 = |W[G]| = 1,5 fuer +1.
Zweig ++ (H443 T3): E++ = s x + sqrt(M^2 + s^2 x^2); Spin s = sigma1.sigma2 (Triplett +1, Singulett -3; Spinmittel 3:1).  Rahmen: Winkel phi, Hand o (wie k694).
"""
import contextlib, io, math, os, subprocess, time, re
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
t_start = time.time()
np.set_printoptions(linewidth=200, suppress=True, precision=6, legacy="1.25")
REPO = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=HERE, capture_output=True, text=True).stdout.strip()
RES = os.path.relpath(os.path.join(base), REPO)       # notes/research/hilbert_shift_felder_2026_11_24

# ---------------------------------------------------------------- Import k694 (ohne dessen Ausgabe)
p94 = os.path.join(base, "woerterbuch_sektor_teilchen_h464", "k694_woerterbuch_h464.py")
s94 = open(p94).read(); s94 = s94[:s94.index('print(HDR); print("H464 (k694)')]
ns = {"__name__": "k694pre", "__file__": p94}
cwd = os.getcwd(); os.chdir(os.path.dirname(p94))
with contextlib.redirect_stdout(io.StringIO()): exec(compile(s94, "k694pre", "exec"), ns)
os.chdir(cwd)
for k in ("Re_f", "Im_f", "Wsum", "herm", "COMB", "srel", "TRIPS", "tN", "G16", "DI", "PI", "XPHI", "D0Z", "Ea_avg", "Ea_trip", "Eb", "Ec1_avg", "L8", "R8", "KC", "KS", "Gm", "L8o", "R8o", "E", "mul_rek", "Lop", "Rop", "I16", "comm", "acomm", "nrm", "lam", "expm_antisym" if "expm_antisym" in ns else "nrm"):
    if k in ns: globals()[k] = ns[k]
HDR = "=" * 150
sx_ = np.array([[0, 1], [1, 0]], complex); sy_ = np.array([[0, -1j], [1j, 0]], complex); I2 = np.eye(2, dtype=complex)
def lam(d): return np.array([1 + math.sqrt(2) * math.cos(d + 2 * math.pi * k / 3) for k in range(3)])
def H4(m1, m2, a, phi=0.0, o=+1):
    X1 = np.kron(sx_, I2); Y1 = np.kron(sy_, I2); X2 = np.kron(I2, sx_); Y2 = np.kron(I2, sy_)
    X2p = math.cos(phi) * X2 + math.sin(phi) * Y2; Y2p = o * (-math.sin(phi) * X2 + math.cos(phi) * Y2)
    return m1 * X1 + m2 * X2 + a * (X1 @ X2p + Y1 @ Y2p)
def track(m1, m2, s, xf, phi, o, branch="++", nstep=120):
    nstep = max(nstep, int(abs(xf) / (0.02 * (m1 + m2))) + 1)
    xs = np.linspace(0.0, xf, nstep + 1)
    w, V = np.linalg.eigh(H4(m1, m2, 0.0, phi, o)); k = (len(w) - 1) if branch == "++" else 0
    v = V[:, k]; En = w[k]
    for xx in xs[1:]:
        w, V = np.linalg.eigh(H4(m1, m2, s * xx, phi, o))
        ov = np.abs(V.conj().T @ v) ** 2; k = int(np.argmax(ov)); v = V[:, k]; En = w[k]
    return En
# stabile analytische Formeln (Zweig ++, phi = 0, o = +1): sqrt(M^2+u^2)-M = u^2/(sqrt(M^2+u^2)+M)
def d2(M, u): return u * u / (math.sqrt(M * M + u * u) + M)         # zweite Ordnung >= 0, ohne Ausloeschung
def dT(M, x): return x + d2(M, x)                                    # Triplett s = +1
def dS(M, x): return -3 * x + d2(M, 3 * x)                           # Singulett s = -3  (= -3x + 9x^2/(...), < 0 fuer alle x > 0)
def dA(M, x): return (3 * d2(M, x) + d2(M, 3 * x)) / 4               # Spinmittel 3:1 (erste Ordnung faellt weg): Summe positiver Terme
def pstar(M, x): return dT(M, x) / (dT(M, x) - dS(M, x))             # noetiges Singulettgewicht, damit sigma_rel = +1 tiefer liegt

def sh(path): return os.path.join(REPO, path)
def loc(path, pattern, n=3, w=95):
    """Zeilennummern + Auszug der ersten n Treffer einer Datei (Regex)"""
    out = []
    try: lines = open(sh(path), encoding="utf-8").read().split("\n")
    except Exception as e: return [("?", f"Datei fehlt: {e}")]
    rx = re.compile(pattern)
    for i, l in enumerate(lines, 1):
        if rx.search(l):
            m = rx.search(l); a = max(0, m.start() - 30); out.append((i, l[a:a + w].strip()))
            if len(out) >= n: break
    return out or [("-", "kein Treffer")]
R = RES
print(HDR); print("H465 (k695)  Ist 'Leptonen = Zustaende positiver Energie' im Bestand begruendet, und haelt dann die Spannung zu Z01?  Teile A-D gemaess Vorab_H465.md (ohne Urteil)"); print(HDR)
print(f"Importzeit {time.time() - t_start:.0f} s; (N)-Tripel {len(TRIPS)}; delta_I = pi/12; delta_Re(Z01) = (pi/6 - x)/2 = {D0Z:.6f}; Repo-Wurzel relativ: {R}")

# ================================================================================================================ D  Kontrollen
print("\n" + HDR + "\nD  Kontrollen (zuerst)\n" + HDR)
x_ = 1.5; M_ = 2.0
print(f"D1  H464 (M = 2, x = 1,5): Triplett {dT(M_, x_):+.6f} (erwartet +2), Singulett {dS(M_, x_):+.6f} (erwartet -1,575571 = (sqrt97-13)/2 = {(math.sqrt(97) - 13) / 2:+.6f}), Spinmittel {dA(M_, x_):+.6f} (erwartet (sqrt97-1)/8 = {(math.sqrt(97) - 1) / 8:+.6f})")
print(f"D2  gegen k693/k694-Funktionen: Ea_avg(1,5; 2) - Ea_avg(0; 2) = {Ea_avg(x_, M_) - Ea_avg(0.0, M_):+.6f}; Ea_trip: {Ea_trip(x_, M_) - Ea_trip(0.0, M_):+.6f}; H463 Z-b: Eb(1,5) - Eb(0) = {Eb(x_) - Eb(0.0):+.6f} (erwartet -0,5); Z-c1 {Ec1_avg(x_, M_) - Ec1_avg(0.0, M_):+.6f}")
chk = 0.0
for (m1, m2) in ((1.0, 1.0), (1.0, 2.5), (0.0016, 5.6)):
    for s in (+1, -3):
        for x in (0.3, 1.5):
            M = m1 + m2
            chk = max(chk, abs(track(m1, m2, s, x, 0.0, +1) - (s * x + math.sqrt(M * M + s * s * x * x))))
print(f"D3  stetig verfolgtes E++ aus der 4x4-Matrix gegen sx + sqrt(M^2 + s^2 x^2), auch bei ungleichen/stark verschiedenen Massen (0,0016 / 5,6): max Abweichung {chk:.1e}")
# H440-Form: Spektrum {+-J, +-sqrt(J^2+4G^2)}
def H440(J, G): return -G * (np.kron(sx_, I2) + np.kron(I2, sx_)) + J * np.kron(np.diag([1, -1]).astype(complex), np.diag([1, -1]).astype(complex))
ev = np.sort(np.linalg.eigvalsh(H440(0.5, 1.0))); print(f"D4  H440-Form: Eigenwerte (J = 0,5; G = 1) {np.round(ev, 6).tolist()} gegen {{-+sqrt(J^2+4G^2) = {math.sqrt(0.25 + 4):.6f}, +-J}}; Grundzustand-Differenz E0(1,5) - E0(0) = {-math.sqrt(1.5**2 + 4) + 2:+.6f}")
# su(2)/Spin: Strukturpruefung wie k694 E4 (Kurzfassung) und Holonomie
def comm_(A, B): return A @ B - B @ A
rq = []
for (a, b, c) in ((1, 2, 3), (1, 4, 5), (1, 6, 7), (2, 4, 6), (2, 5, 7), (3, 4, 7), (3, 5, 6)):
    pr = mul_rek(E[a], E[b]); cc = int(np.argmax(np.abs(pr))); sg = float(np.sign(pr[cc]))
    A_, B_, C_ = Lop(E[a]), Lop(E[b]), Lop(sg * E[cc])
    rq.append(max(nrm(A_ @ A_ + I16), nrm(B_ @ B_ + I16), min(nrm(comm_(A_, B_) - 2 * C_), nrm(comm_(A_, B_) + 2 * C_))))
w_, V_ = np.linalg.eig(Gm); hol = nrm((V_ @ np.diag(np.exp(2 * math.pi * w_)) @ np.linalg.inv(V_)).real + I16)
print(f"D5  k694 E4 (Kurz): Rest der su(2)-Relationen fuer L(e_a) auf den 7 Quaternion-Geraden min/max {min(rq):.3f}/{max(rq):.3f} (> 0: kein su(2) auf S); |exp(2 pi G) + 1| = {hol:.1e} (nur Z2-Holonomie, H247 A2)")
lI = lam(2 / 9); lQ = lam(DI); lR = lam(D0Z)
print(f"D6  Brannen: l_k(d = 2/9) = {np.round(lI, 6).tolist()} (k517: [2,379438; 0,04035; 0,580212] in anderer Reihenfolge); Sum l = {lI.sum():.6f}, K = Sum l^2/(Sum l)^2 = {(lI @ lI) / lI.sum() ** 2:.6f} (2/3); sqrt(m_e/m_tau) = {math.sqrt(0.51099895 / 1776.969):.6f} gegen l_e/l_tau = {np.sort(lI)[0] / np.sort(lI)[2]:.6f}; sqrt(m_mu/m_tau) = {math.sqrt(105.6583755 / 1776.969):.6f} gegen {np.sort(lI)[1] / np.sort(lI)[2]:.6f}")

# ================================================================================================================ A  Fundstellen
print("\n" + HDR + "\nA  Fundstellen je Kandidat (git grep / Zeilensuche im Bestand; Datei:Zeile), Wortwahl: positive Energie/Frequenz, Teilchen, Anregung, Vakuum, Grundzustand, e^{tG}, Zeitrichtung\n" + HDR)
def show(tag, path, pat, n=2):
    for (i, t) in loc(path, pat, n): print(f"   {tag:4s} {path}:{i}  | {t}")
print("A0  Schlagwort-Zaehlung ueber notes/, sources/research, paper/, wiki/ (ohne H462-H465-Ordner und Wiki-Nachtraege), git grep -nIiE:")
def gg(pat):
    r = subprocess.run(["git", "grep", "-nIiE", pat, "--", "notes", "sources/research", "paper", "wiki", ":!*_out.txt", ":!*.json", f":!{R}/positive_energie_h465", f":!{R}/woerterbuch_sektor_teilchen_h464", f":!{R}/energiezweig_h463", f":!{R}/kopplung_w_h462", ":!wiki/Forschungsstand.md", ":!wiki/Offene-Probleme.md", ":!wiki/Content-overview.md", ":!wiki/Forschungslinie.md"], cwd=REPO, capture_output=True, text=True).stdout.strip().split("\n")
    return [l for l in r if l]
for lab, pat in (("'Lepton' & 'positive(r) Energie'", None), ("'positive Frequenz' (alle)", r"positive[nr]? Frequenz|positive frequency"), ("'Ein-Teilchen-Raum' (alle)", r"Ein-Teilchen-Raum"), ("'Leptonvakuum'", r"Leptonvakuum|Lepton-Vakuum"), ("'Grundzustand' & 'Lepton'", None)):
    if lab.startswith("'Lepton' &"):
        L_ = [l for l in gg(r"positive[nr]? Energie|positive energy") if re.search(r"Lepton|lepton|Neutrino|Elektron|electron", l)]
    elif lab.startswith("'Grundzustand'"):
        L_ = [l for l in gg(r"Grundzustand|ground state") if re.search(r"Lepton|lepton|Neutrino", l)]
    else: L_ = gg(pat)
    print(f"   {lab:36s}: {len(L_):3d} Treffer in {len(set(l.split(':')[0] for l in L_)):2d} Dateien")
    if len(L_) <= 6:
        for l in L_: print("        " + l[:200])
print("\nP1  Zeitrichtung S6 (Fluss e^{tG}, positive Frequenz):")
show("P1a", "notes/research/Seed_Liste.md", r"^\| S6 \|", 1)
show("P1b", f"{R}/s6_s7_eine_wahl_h404/Ergebnis_H404.md", r"Positiv ist sie genau", 1)
show("P1c", f"{R}/s6_s7_eine_wahl_h404/Ergebnis_H404.md", r"S7 ist keine eigene Setzung", 1)
show("P1d", f"{R}/s6_s7_eine_wahl_h404/Ergebnis_H404.md", r"ein Axiom der Quantenmechanik", 1)
show("P1e", f"{R}/delta_cp_vorzeichen_h325/Ergebnis_H325_Delta_CP_Vorzeichen.md", r"nur \+R\(e₈\) macht beide Frequenzen positiv", 1)
show("P1f", f"{R}/delta_cp_vorzeichen_h325/Ergebnis_H325_Delta_CP_Vorzeichen.md", r"übliche Quantenmechanik, im Bestand nicht benutzt", 1)
show("P1g", f"{R}/vorzeichenbit_s6_h410/Ergebnis_H410.md", r"Der Ein-Teilchen-Raum E₊ hat 8", 1)
show("P1h", f"{R}/vorzeichenbit_s6_h410/Ergebnis_H410.md", r"Auf E₊ tragen nur Q\^L", 1)
show("P1i", f"{R}/lepton_im_kern_h411/Ergebnis_H411.md", r"Auf E₊ hat der Kernzustand die Ruhe-Rate", 1)
show("P1j", f"{R}/lepton_im_kern_h411/Ergebnis_H411.md", r"Mit Quarks: In keiner Generation", 1)
show("P1k", "sources/research/parts/v5-research-layers.tex", r"positive frequency fixes", 2)
print("     Befund P1: S6 (H325/H404/H410) gibt fuer den Ein-Teilchen-Raum E+ = {v: I v = i v} (8 komplexe Dim., enthaelt nu (q=0) UND e+ (q=1) je einmal) 'positive Frequenz bezueglich des G-Flusses' (Energie H = |c||G|: 3/2 Kern, 1/2 Richtungen). Das ist die einzige Regel mit Gegenstueck zu 'positive Energie' fuer beide Lepton-Sektoren zugleich (H463 fand sie mit dem Schlagwort 'positiver Energie' nicht: 0 Treffer).")
print("     Grenzen: (i) Energie dort = Rate |G| (Flussfrequenz), nicht die Sprungamplitude m von H443; H411: Ruhe-Rate |G| als Masse scheitert, H442: Gamma = m nur Umbenennung (widerlegt). (ii) E+ ist ein Ein-Teilchen-Raum (Felder), H443/H464 braucht ZWEI Teilchen im Zustand ++ mit Kopplung; dafuer gibt es keine Regel. (iii) 'positive Frequenz' ist als Axiom der Quantenmechanik gefuehrt (H404), im Bestand sonst nicht benutzt (H325 K3 b). (iv) Die geladene Komponente auf E+ heisst e+ (Q = +1; Vorzeichen der Ladungsachse H409/H410 Bit/Konvention): das Etikett 'Teilchen/Antiteilchen' ist dort Konvention.")
print("\nP2  Teilchen gegen Antiteilchen (H443/H444, Ladungskonjugation C):")
show("P2a", f"{R}/chiralitaetssprung_h443/Ergebnis_H443.md", r"Im Zweig beider negativer Energie \(Paarzweig\)", 1)
show("P2b", f"{R}/chiralitaetssprung_h443/Ergebnis_H443.md", r"wo die Dirac-Theorie Antiteilchen-Zustände liest", 1)
show("P2c", f"{R}/chiralitaetssprung_h443/Vorab_H443.md", r"Grundzustand positiver Energie sind", 1)
show("P2d", f"{R}/teilchen_antiteilchen_h444/Ergebnis_H444.md", r"H_C = H₀ − W", 1)
show("P2e", f"{R}/teilchen_antiteilchen_h444/Ergebnis_H444.md", r"C braucht das Fermionen-Vorzeichen", 1)
show("P2f", f"{R}/ladungserhaltung_ct003_h409/Ergebnis_H409.md", r"Vorzeichen der Achse relativ zur Uhr", 1)
show("P2g", f"{R}/stoss_entscheidung_h324/Ergebnis_H324_Stoss_Entscheidung.md", r"Hand und Zeitrichtung sind zwei", 1)
print("     Befund P2: Der Bestand fuehrt 'Leptonen = Teilchen, nicht Antiteilchen' nirgends als Regel. H443/H444 rechnen beide Zweige (++, --, Dirac-See A, Konjugation C) als Modellvarianten fuer zwei Teilchen ohne Lepton-Bezug; H443 Vorab:27 'beide im Grundzustand positiver Energie' ist eine Modellannahme. C vertauscht Re <-> Im nicht (H464 B5). Lesart C kehrt das Vorzeichen der Kopplung um (x -> -x): im Spinmittel unveraendert, spinaufgeloest vertauscht (Teil B, S-c).")
print("\nP3  Masse als Sprungamplitude / Brannen-Massen l_k^2 >= 0:")
show("P3a", f"{R}/gamma_masse_h442/Ergebnis_H442.md", r"Γ = m ist im Bestand nur eine Umbenennung", 1)
show("P3b", f"{R}/chiralitaetssprung_h443/Ergebnis_H443.md", r"Γ ist \*\*nicht mehr gesetzt\*\*", 1)
show("P3c", f"{R}/bilder_zusammen_h300/Ergebnis_H300_Bilder_Zusammen.md", r"l_k|Massenwerte|Koide", 2)
show("P3d", f"{R}/spin_lift_kreis_h247/Ergebnis_H247_Spin_Lift_Kreis.md", r"\*\*S\(2π\) = −1\*\*", 1)
print("     Befund P3: l_k^2 >= 0 ist eine Betragsaussage; die Masse tritt in H = mX mit beiden Vorzeichen des Spektrums auf (+-m): sie legt |E| fest, nicht das Vorzeichen. Das Vorzeichen kommt erst aus der Zweigwahl (++ gegen --). Ein negatives l_k (X -> -X) aendert nur die Etiketten (Teil B, B3).")
print("\nP4  Grundzustand HS(0) gegen Anregung; Leptonvakuum:")
show("P4a", f"{R}/Bilanz_Feldgleichung_2026_11_27.md", r"Ruhendes, zirkulantes \*\*Leptonvakuum|ruhendes, zirkulantes \*\*Leptonvakuum", 1)
show("P4b", f"{R}/Bilanz_Feldgleichung_2026_11_27.md", r"Das Vakuum\*\* \(K = ", 1)
show("P4c", f"{R}/Bilanz_Feldgleichung_2026_11_27.md", r"Autor wählte die Lesart", 1)
show("P4d", f"{R}/feldgleichung_h183/Ergebnis_H183_Sektoren_als_Vakua_einer_Feldgleichung.md", r"Ein Vakuum, Sektoren als Schwingungen", 1)
show("P4e", f"{R}/rueckwaerts/README.md", r"Generation \(Bild von C\) ist der reine Kreis", 1)
show("P4e2", f"{R}/rueckwaerts/README.md", r"Projektor auf eine Generation", 1)
show("P4f", f"{R}/rueckwaerts/README.md", r"HS\(0\) ist die gleich gewichtete Summe", 1)
show("P4g", f"{R}/stoss_entscheidung_h324/Ergebnis_H324_Stoss_Entscheidung.md", r"HS\(0\) kippt nicht von selbst", 1)
print("     Befund P4: Zwei Lesarten stehen nebeneinander. (a) Leptonen = Vakuum W0 (Bilanz Z. 14, 54; Autor-Lesart 'ein Vakuum, Sektoren schwingen' Z. 67): dann ist ein Lepton keine Anregung ueber einem Vakuum, ++ (zwei Anregungen) hat keinen Stand. (b) HS(0) (a = b, beide Drehsinne) als Ursprungsfeld, eine Generation = reiner Kreis b = 0 (Teilchenbild, nur ein Drehsinn = ein Vorzeichen der Frequenz; Drehsinn ab HS(2) Konvention, rueckwaerts/README.md:33,79-80). Keine der beiden Lesarten ordnet die Lepton-Sektoren einem Energiezweig ++ zu.")
print("\nA-Gesamt: K1-Pruefung (Objekt = beide Lepton-Sektoren):")
print("   (1) S6/H404/H410: ja, auf der Ebene 'Ein-Teilchen-Raum E+, positive Frequenz bez. G-Fluss', fuer beide Sektoren zugleich, eindeutig (hergeleitet unter S6).")
print("   (2) Uebertragung auf die Energie der Sprungamplitude (H443 ++): kein Bestandssatz (H411, H442), Wörterbuch ohne Fundstelle.")
print("   (3) Widerspruch fuer dasselbe Objekt: kein anderer Satz weist E+ einen anderen Zweig zu; Z-b (H440 Grundzustand) und Dirac-See/Konjugation (H444) gelten fuer J_B-Paare bzw. Zwei-Teilchen-Modelle ohne Lepton-Bezug. Der Widerspruch Z-a gegen Z-b (H463) liegt in der Uebertragung, nicht in S6.")

# ================================================================================================================ B
print("\n" + HDR + "\nB  Delta E = E(sigma_rel=+1) - E(sigma_rel=-1) im Zweig ++, je Spin-Kandidat, Kopplungsform, Rahmen, Hand und Brannen-Massen\n" + HDR)
# Massensaetze
reg_e = np.array([0.51099895, 105.6583755, 1776.969])                  # MeV, Register (H227-mtau-koide fuer tau)
reg_n = np.array([0.379, 8.808, 50.11]) * 1e-9                         # MeV, Register H227-masses (meV -> MeV)
sets = {
    "BE-A": ("Brannen-Einheiten: Im d = 2/9 (Koide, l^2), Re d = delta_Re(Z01)", np.sort(lR ** 2), np.sort(lI ** 2)),
    "BE-B": ("Brannen-Einheiten: Im d = pi/12 (Baum, H464), Re d = delta_Re(Z01)", np.sort(lR ** 2), np.sort(lQ ** 2)),
    "PHYS": ("Register in MeV: Re = Neutrinomassen H227, Im = e, mu, tau", reg_n, reg_e),
}
print("B0  Massensaetze (aufsteigend; Skala/Einheit je Satz gesetzt, Verhaeltnisse aus dem Bestand):")
for key, (lab, mR, mI) in sets.items(): print(f"    {key}: {lab}\n          Re: {np.array2string(mR, formatter={'float_kind': lambda v: format(v, '.4g')})}   Im: {np.array2string(mI, formatter={'float_kind': lambda v: format(v, '.4g')})}")
print("    Hinweis: In BE-A/B ist das Verhaeltnis der Skalen von Re und Im nicht aus dem Bestand (E3 H464: Skala gesetzt); BE gleiche Skala angenommen.")
print("\nB1  S-a / S-b / S-c im Zweig ++ (phi = 0, o = +1, exakt): Delta E fuer alle 9 Paare (Re_k, Im_l), x = F1 = 1,5 (BE-Saetze; Einheit wie die Massen), M = m_R + m_I")
print(f"    {'Satz':5s} {'Paar (k,l)':>10s} {'m_R':>12s} {'m_I':>12s} {'M':>12s} | {'Triplett':>11s} {'Singulett':>11s} {'Spinmittel':>11s} {'p*':>7s} | tiefer (Tripl./Sing./3:1)")
cnt_pos = 0; cnt_all = 0
for key in ("BE-A", "BE-B"):
    mR, mI = sets[key][1], sets[key][2]
    for k in range(3):
        for l in range(3):
            M = mR[k] + mI[l]; t, s_, a = dT(M, 1.5), dS(M, 1.5), dA(M, 1.5)
            cnt_all += 1; cnt_pos += (a > 0 and t > 0 and s_ < 0)
            print(f"    {key:5s} ({k},{l})      {mR[k]:12.6g} {mI[l]:12.6g} {M:12.6g} | {t:+11.6f} {s_:+11.6f} {a:+11.6f} {pstar(M, 1.5):7.4f} | {'-1' if t > 0 else '+1'} / {'-1' if s_ > 0 else '+1'} / {'-1' if a > 0 else '+1'}")
print(f"    Vorzeichenmuster (Triplett > 0, Singulett < 0, Spinmittel > 0) in {cnt_pos} von {cnt_all} Zeilen")
print("\nB2  PHYS-Satz (Verhaeltnisse x/M frei, da die Skala von W[G] gegen die Masse nicht aus dem Bestand folgt): Vorzeichen ueber x/M in [1e-6, 1e6] (log, 241 Punkte) fuer alle 9 Paare, stabile Formel")
rs = np.logspace(-6, 6, 241); bad = 0; tot = 0; pmin = 1e9; pmax = 0.0
for key in ("PHYS", "BE-A", "BE-B"):
    mR, mI = sets[key][1], sets[key][2]
    for k in range(3):
        for l in range(3):
            M = mR[k] + mI[l]
            for r_ in rs:
                x = r_ * M; tot += 1
                if not (dT(M, x) > 0 and dS(M, x) < 0 and dA(M, x) > 0): bad += 1
                p = pstar(M, x); pmin = min(pmin, p); pmax = max(pmax, p)
print(f"    {tot} Punkte (3 Saetze x 9 Paare x 241): Verletzungen von (Triplett > 0, Singulett < 0, Spinmittel > 0): {bad}; noetiges Singulettgewicht p* in [{pmin:.6f}, {pmax:.6f}] (p* > 1/4 genau dann, wenn Spinmittel > 0)")
print("    analytisch: sqrt(M^2+u^2) - M = u^2/(sqrt(M^2+u^2)+M) > 0 => Triplett x + (..) > 0; Singulett: sqrt(M^2+9x^2) < M + 3x => < 0; Spinmittel (3 d2(x) + d2(3x))/4 > 0 (Summe positiver Terme, erste Ordnung faellt weg).")
print("\n    Tabelle Delta E / M und p* gegen x/M (Spinmittel, unabhaengig vom Massensatz, nur M-Summe):")
print(f"    {'x/M':>8s} {'dT/M':>10s} {'dS/M':>10s} {'dA/M':>12s} {'p*':>8s}   Naeherung dA/M: klein 1,5 (x/M)^2, gross 1,5 (x/M)")
for r_ in (1e-3, 1e-2, 0.1, 0.5, 1.0, 2.0, 10.0, 1e3):
    print(f"    {r_:8.3g} {dT(1, r_):10.4g} {dS(1, r_):10.4g} {dA(1, r_):12.5g} {pstar(1, r_):8.5f}   {1.5 * r_ * r_:10.4g} / {1.5 * r_:10.4g}")
print("\nB3  Numerik 4x4 (stetig verfolgtes E++): relativer Rahmen phi (12 Schritte), Hand o = +-1, x/M in {0,1; 0,75; 2}, alle 9 Paare der BE-Saetze (Spin: Triplett, Singulett, Spinmittel, auch x < 0 = Lesart C)")
cnt = {"T": [0, 0, 0], "S": [0, 0, 0], "A": [0, 0, 0], "Tn": [0, 0, 0], "Sn": [0, 0, 0], "An": [0, 0, 0]}
def bump(key, d): cnt[key][0 if d < -1e-12 else (2 if d > 1e-12 else 1)] += 1
t0 = time.time(); nrow = 0; maxdev = 0.0; nskip = 0
for key in ("BE-A", "BE-B"):
    mR, mI = sets[key][1], sets[key][2]
    for k in range(3):
        for l in range(3):
            M = mR[k] + mI[l]
            if min(mR[k], mI[l]) < 0.01 * M: nskip += 1; continue          # fast entartete Niveaus: Verfolgung nicht eindeutig (siehe Text)
            for ph in [2 * math.pi * j / 12 for j in range(12)]:
                for o in (+1, -1):
                    for r_ in (0.1, 0.75, 2.0):
                        xf = r_ * M; nrow += 1
                        eT = track(mR[k], mI[l], +1, xf, ph, o) - M; eS = track(mR[k], mI[l], -3, xf, ph, o) - M
                        eTn = track(mR[k], mI[l], +1, -xf, ph, o) - M; eSn = track(mR[k], mI[l], -3, -xf, ph, o) - M
                        bump("T", eT); bump("S", eS); bump("A", (3 * eT + eS) / 4); bump("Tn", eTn); bump("Sn", eSn); bump("An", (3 * eTn + eSn) / 4)
                        if ph == 0.0 and o == +1: maxdev = max(maxdev, abs(eT - dT(M, xf)), abs(eS - dS(M, xf)))
print(f"    ausgeschlossen: {nskip} von 18 Paaren mit min(m_R, m_I) < 0,01 M (nahezu entartetes Niveau, die stetige Verfolgung ist dort nicht eindeutig; fuer diese Paare gilt nur die exakte Formel bei phi = 0, o = +1, B1/B2)")
print(f"    {nrow} Zeilen, {time.time() - t0:.0f} s; Anteil Delta E < 0 / = 0 / > 0 (Genauigkeit der Nulltoleranz 1e-12; bei nahezu entarteten Niveaus kann die Verfolgung abweichen):")
for key, lab in (("T", "Triplett s=+1, x>0"), ("S", "Singulett s=-3, x>0"), ("A", "Spinmittel 3:1, x>0"), ("Tn", "Triplett, x<0 (Lesart C / spiegelverkehrte Kopplung)"), ("Sn", "Singulett, x<0"), ("An", "Spinmittel 3:1, x<0")):
    c = cnt[key]; print(f"    {lab:56s}: {c[0] / nrow:6.3f} / {c[1] / nrow:6.3f} / {c[2] / nrow:6.3f}")
print(f"    phi = 0, o = +1: max Abweichung Numerik gegen exakte Formel {maxdev:.1e}")
print(f"    Folge: Spinmittel 3:1 > 0 (sigma_rel = -1 tiefer) in {cnt['A'][2] / nrow:.3f} (x>0) bzw. {cnt['An'][2] / nrow:.3f} (x<0) der Zeilen, < 0 in {cnt['A'][0] / nrow:.3f} / {cnt['An'][0] / nrow:.3f}; spinaufgeloest haengt das Vorzeichen vom Spinzustand, vom Rahmen und vom Kopplungsvorzeichen ab (wie H464).")
print("\nB4  Kopplungsform J_B-Paar (H440, spinfrei) als Kontrolle: H = -G(X1+X2) + J Z1 Z2, Spektrum {+-J, +-sqrt(J^2+4G^2)}; Zweig 'positive Energie' = oberstes Niveau, Grundzustand = unterstes; G = m (Brannen/Register-Paare), J = x = 1,5 bzw. x = r M")
bad_top = 0; bad_gs = 0; npt = 0
for key in ("BE-A", "BE-B", "PHYS"):
    mR, mI = sets[key][1], sets[key][2]
    for k in range(3):
        for l in range(3):
            Gm_ = (mR[k] + mI[l]) / 2.0
            for r_ in rs:
                J = r_ * 2 * Gm_; npt += 1
                top = J * J / (math.sqrt(J * J + 4 * Gm_ ** 2) + 2 * Gm_)               # sqrt(J^2+4G^2) - 2G >= 0 stabil
                gs = -top
                bad_top += (top <= 0); bad_gs += (gs >= 0)
print(f"    {npt} Punkte: oberstes Niveau hebt sich (Delta E > 0) in allen? Verletzungen {bad_top}; Grundzustand senkt sich (Delta E < 0): Verletzungen {bad_gs}. Beide Vorzeichen von J geben dasselbe (gerade in J), kein Spin.")
Jt = 1.5; print(f"    Beispiel G = 1, J = 1,5: oberes Niveau {math.sqrt(Jt ** 2 + 4) - 2:+.6f}, Grundzustand {-math.sqrt(Jt ** 2 + 4) + 2:+.6f} (= H463 Z-b -0,5)")
print("    => In der spinfreien H440-Form ist das Vorzeichen fuer alle J, G und beide Vorzeichen von J eindeutig, aber es haengt am Zweig: oberer Zweig (positive Energie) hebt (sigma_rel = -1 tiefer), Grundzustand senkt (sigma_rel = +1 tiefer). H440 hat kein Gegenstueck in Re/Im (H464 B5).")
print("\nB5  S-b (festes Spinsystem aus dem Bestand): D5 zeigt kein su(2) und kein sigma1.sigma2; die Z2-Holonomie exp(2 pi G) = -1 gibt keinen Zustand und kein Gewicht. Zaehlregel S2 (Gewicht 2 je Spin, H316/H355/H362) zaehlt Moden einer Leiter, nicht die Zustaende von sigma1.sigma2. Es gibt also keinen Bestandssatz, der Triplett:Singulett gewichtet; 3:1 ist die Gleichgewichtung der vier Produktzustaende (Sektoren unterscheidbar, kein Austauschverbot).")
print("    Noetiges Singulettgewicht fuer 'sigma_rel = +1 tiefer' bei (M = 2, x = 1,5): p* = " + f"{pstar(2.0, 1.5):.4f}" + " (Gleichgewichtung 0,25); Triplett allein: sigma_rel = -1 tiefer; Singulett allein: +1 tiefer.")
print("    S-c: Die erste Ordnung (+-x, spinabhaengig, im Spinmittel null) ist die einzige Quelle spinabhaengiger Vorzeichen; ohne sie (nur zweite Ordnung d2 >= 0) hebt jeder Spinzustand (Vorzeichen spinunabhaengig, -1 tiefer). Die Kopplung (X1X2 + Y1Y2)(sigma1.sigma2) enthaelt die erste Ordnung aber exakt (H443 T3).")

# ================================================================================================================ C
print("\n" + HDR + "\nC  Gibt es eine Regel/Dynamik, die zwischen sigma_rel = +1 und -1 wechselt und Energie zur Auswahl macht?\n" + HDR)
# C1 G-Fluss auf dem Re-Feld allein und gemeinsam
t0_ = TRIPS[0]; Iw = Im_f(+1, DI, t0_)
print("C1  Fluss von G (Zeit, S6) als Phasenverschiebung tau: Re_f(eps, j, +1, d0 + tau) (gemeinsame Phase aller drei m); |W[G]| als Funktion von tau, eps = +1 und -1, ueber alle 1344 (N)-Tripel:")
taus = np.linspace(0, 2 * math.pi, 25)[:-1]; wp = []; wm = []
for t in TRIPS:
    Iv = Im_f(+1, DI, t)
    for tau in taus[::3]:
        wp.append(abs(Wsum(Re_f(+1, 0, +1, D0Z + tau, t), Iv, G16))); wm.append(abs(Wsum(Re_f(-1, 0, +1, D0Z + tau, t), Iv, G16)))
print(f"    |W| bei eps_R = +1: min {min(wp):.6f}, max {max(wp):.6f}; bei eps_R = -1: min {min(wm):.2e}, max {max(wm):.2e}  (|W| aendert sich unter dem Fluss nicht: sigma_rel ist eine Erhaltungsgroesse des Flusses)")
dmin = 1e9
for t in TRIPS[:200]:
    for j in range(3):
        for tau in taus:
            A_ = Re_f(+1, 0, +1, D0Z + tau, t); B_ = Re_f(-1, j, +1, D0Z, t)
            dmin = min(dmin, max(float(np.linalg.norm(a - b)) for a, b in zip(A_, B_)))
print(f"    kleinster Abstand zwischen der Fluss-Bahn von Re_f(eps = +1) (tau in 24 Schritten) und Re_f(eps = -1) (j = 0, 1, 2) ueber 200 Tripel: {dmin:.4f} (> 0: kein Fluss verbindet die Zweige)")
print("C2  Energie und Wechsel: sigma_rel = +1 und -1 sind im Modell zwei Hamiltonians (x = 1,5 gegen x = 0), nicht zwei Zustaende eines Hamiltonians. Unter einem festen H ist die Energie erhalten; ein Wechsel braucht eine aenderung des Parameters x (Abstand r) oder einen Kontakt mit einem Reservoir (Dissipation). Der Bestand nennt weder das eine noch das andere fuer die Orientierung eps_R:")
for tag, p, pat in (("H324", f"{R}/stoss_entscheidung_h324/Ergebnis_H324_Stoss_Entscheidung.md", r"keine spontane Symmetriebrechung"), ("H324", f"{R}/stoss_entscheidung_h324/Ergebnis_H324_Stoss_Entscheidung.md", r"K2 nicht erfüllt\*\* \(kein Bruch der Zeitrichtung\)|K2 nicht erfüllt\.\*\* G und D_θ"), ("H463", f"{R}/energiezweig_h463/Ergebnis_H463.md", r"K3 zweigabhängig"), ("H462", f"{R}/kopplung_w_h462/Ergebnis_H462.md", r"\*\*C1 \(trennt, Übertragung\)\.\*\*"), ("H461", f"{R}/hand_g_orientierung_h461/Vorab_H461.md", r"Auswahlregel\. Dann ist σ_rel keine Wahl"), ("H428", "notes/research/Seed_Liste.md", r"H428: B2 = Ort-Spiegelung")):
    show(tag, p, pat, 1)
print("    Suche 'Energieminimum / energetisch bevorzugt / Energie waehlt / Auswahlregel' im Bestand: einzige Regel mit Energie als Auswahl ist H440/H462 C1 'Grundzustand = Energieminimum' fuer J_B-Paare (Z-b, senkt mit |J|, ohne Bild in Re/Im, H464 B5); H324: Zweige = getrennte Anfangsbedingungen, 'Anfangsbedingung oder Ausgang einer Messung', keine Instabilitaet; B2/B4: spektrum-invariant bzw. gesetzte diskrete Wahl.")
print("C3  Groessenordnung: Delta E / M = 1,5 (x/M)^2 fuer x << M, 1,5 x/M fuer x >> M (Spinmittel, Tabelle B2); die Skala von x = |W[G]| (G-Fluss-Einheit) gegen die Masse (Brannen-Einheit l^2 bzw. MeV) ist im Bestand nicht festgelegt (E3). Mit x = 1,5 in Brannen-Einheiten ist Delta E / M zwischen:")
for key in ("BE-A", "BE-B"):
    mR, mI = sets[key][1], sets[key][2]
    vals = [dA(mR[k] + mI[l], 1.5) / (mR[k] + mI[l]) for k in range(3) for l in range(3)]
    print(f"    {key}: {min(vals):.4g} ... {max(vals):.4g} (Spinmittel); fuer gleiche Rangpaare (k = l): {', '.join(f'{dA(mR[k] + mI[k], 1.5) / (mR[k] + mI[k]):.4g}' for k in range(3))}")
print("    Fuer eine Auswahl muesste Delta E gegen eine Energie des Reservoirs/der Fluktuation verglichen werden; eine solche Skala (kT, Hubble, Lambda) steht nicht im Modell der Kopplung (H462, H463).")
print(f"\nLaufzeit {time.time() - t_start:.0f} s.  Ende k695.")
