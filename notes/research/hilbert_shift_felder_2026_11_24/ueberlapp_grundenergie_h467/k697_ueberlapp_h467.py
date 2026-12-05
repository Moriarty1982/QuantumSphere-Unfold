"""k697 (H467): Folgt die Grundenergie mit Ueberlapp-Kopplung aus dem Bestand und waehlt sie die Register-Konfiguration?  Teile A-E gemaess Vorab_H467.md (OHNE Urteil).
Aufruf aus diesem Ordner im Repo: python3 k697_ueberlapp_h467.py > k697_out.txt
Importe (exec der Definitionen ohne deren Ausgaben): k696 (../auswahlregel_diskret_h466/) bis vor dem Hauptteil (darin k691 und darueber k690/k664/k517).
Bezeichnung wie H461-H466: eps = Drehsinn der Phase um das Tripel, sigma_rel = eps_R*eps_I (Bezug eps_I = +1), j in Z3 Klasse der Re-Phasen (Phase 2 pi (eps m + j)/3 an der Richtung n_m),
s = Zeitvorzeichen des Re-Sektors, d0 = Re-Winkel (Z01-Lesart DR = (pi/6 - phi)/2), dI = Im-Winkel (Baum pi/12).
Kandidaten fuer die Kopplungsform J: F1 |W| (hermitesch, |S_K|/2), F2 |Re W|, F3 |Im W|, F4 |ov| mit ov = Sum_m R_m.I_m (bilinear, reell).  E0(J, Gam) = -sqrt(J^2 + 4 Gam^2) (H440).
"""
import contextlib, io, math, os, re, subprocess, time
import numpy as np
import scipy.linalg as sla
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
t_start = time.time()

def load_pre(path, marker, name):
    s = open(path).read(); s = s[:s.index(marker)]
    ns = {"__name__": name, "__file__": path}
    cwd = os.getcwd(); os.chdir(os.path.dirname(path))
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(s, name, "exec"), ns)
    os.chdir(cwd); return ns
n696 = load_pre(os.path.join(base, "auswahlregel_diskret_h466", "k696_auswahlregel_h466.py"), 'print("\\n" + HDR + "\\nZ  Aufbau und Kontrollen', "k696pre")
for k in ("u", "rot", "mul", "cross", "currents", "resid_Y", "loes", "EDGES", "Imx", "herm", "Wsum", "kern_dir", "sedmul", "G16", "L8", "R8", "Cm", "TRIPS", "tN",
          "Re_f", "Im_f", "PI", "DI", "PHI", "DR", "DRp", "E0", "S3EL", "name_el", "cite", "pth", "FUND", "REPO", "RES", "Wc"):
    globals()[k] = n696[k]
np.set_printoptions(linewidth=200, suppress=True, precision=6, legacy="1.25")
HDR = "=" * 150
DB = 2.0 / 9.0                                  # Brannen-Winkel der Leptonen (Bilanz Z. 14, H465 BE-A)
D0S = {"pi/12": DI, "DR=(pi/6-phi)/2": DR, "DRp=(pi/6+phi)/2": DRp, "2/9": DB}
DIS = {"pi/12": DI, "DR": DR, "2/9": DB}
def E0g(J, Gam=1.0): return -math.sqrt(J * J + 4 * Gam * Gam)
def dA(M, x): d2 = lambda u_: u_ * u_ / (math.sqrt(M * M + u_ * u_) + M); return (3 * d2(x) + d2(3 * x)) / 4      # H465 Zweig ++, Spinmittel
def ovf(Rf, If): return sum(float(a @ b) for a, b in zip(Rf, If))
def SKf(Rf, If): return sum(kern_dir(sedmul(a, b))[0] for a, b in zip(Rf, If))
def Hsum(Rf, If): return sum(herm(a, b) for a, b in zip(Rf, If))
def forms(e, j, s, d0, dI, trip):
    Rf = Re_f(e, j, s, d0, trip); If = Im_f(+1, dI, trip); w = Wsum(Rf, If, G16); ov = ovf(Rf, If)
    return {"F1 |W|": abs(w), "F2 |ReW|": abs(w.real), "F3 |ImW|": abs(w.imag), "F4 |ov|": abs(ov)}, w, ov
def nm(el): return name_el(*el)

print(HDR); print("H467 (k697)  Folgt die Grundenergie mit Ueberlapp-Kopplung aus dem Bestand und waehlt sie die Register-Konfiguration?  Teile A-E gemaess Vorab_H467.md (ohne Urteil)"); print(HDR)
print(f"Importzeit {time.time() - t_start:.0f} s; (N)-Tripel {len(TRIPS)}; kanonisch (e1,e2,e4); Baum dI = pi/12 = {np.degrees(DI):.4f} Grad; DR = {DR:.6f}; DRp = {DRp:.6f}; phi = {PHI}; Brannen 2/9 = {DB:.6f}.")

# ====================================================================================================================== E  Kontrollen
print("\n" + HDR + "\nE  Kontrollen (Reproduktion der Vorgaenger; stehen vorn, damit die Teile A-D darauf aufbauen)\n" + HDR)
Rf = Re_f(+1, 0, 1, DR, tN); If = Im_f(+1, DI, tN)
w0 = Wsum(Rf, If, G16)
print(f"E1  W[G] (eps_R = +1, j = 0, s = +1, d0 = DR, dI = pi/12) = {w0.real:+.5f} {w0.imag:+.5f}i  (H462: -0,02968 -1,49971i); |W| = {abs(w0):.6f}; ov = {ovf(Rf, If):+.5f}")
dev = 0.0
for t in TRIPS[::5]:
    for e in (1, -1):
        for j in range(3):
            R_ = Re_f(e, j, 1, DR, t); I_ = Im_f(1, DI, t)
            dev = max(dev, abs(Wsum(R_, I_, G16) + 0.5j * Hsum(R_, I_)))
print(f"E2  H462: W[G] = -(i/2) Sum_m <R_m, I_m>: max Abweichung {dev:.1e} ueber {len(TRIPS[::5]) * 6} Zeilen (H462: 2,2e-16 ueber 64512 Zeilen)")
# H440 Spektrum mit numpy und Qiskit
X = np.array([[0, 1], [1, 0]], float); Z = np.diag([1.0, -1.0]); I2 = np.eye(2)
print("E3  H440-Form H = -Gam (XI + IX) + J ZZ: Grundenergie numpy exakt, Qiskit SparsePauliOp, Formel -sqrt(J^2 + 4 Gam^2):")
try:
    from qiskit.quantum_info import SparsePauliOp
    HAVEQ = True
except Exception as ex:
    HAVEQ = False; print("    Qiskit nicht verfuegbar:", ex)
mx = 0.0
for Gam, J in ((1, 0), (1, 0.5), (1, 1.5), (1, 2), (1, 2.9994126), (1, 3), (0.1, 3), (10, 3)):
    Hm = -Gam * (np.kron(X, I2) + np.kron(I2, X)) + J * np.kron(Z, Z); en = np.linalg.eigvalsh(Hm)[0]
    eq = np.linalg.eigvalsh(SparsePauliOp.from_list([("XI", -Gam), ("IX", -Gam), ("ZZ", J)]).to_matrix())[0] if HAVEQ else float("nan")
    mx = max(mx, abs(en - E0g(J, Gam)), abs(eq - E0g(J, Gam)) if HAVEQ else 0)
    print(f"      Gam = {Gam:5g}, J = {J:9.6f}: numpy {en:+.8f}, Qiskit {eq:+.8f}, Formel {E0g(J, Gam):+.8f}")
print(f"    max Abweichung {mx:.1e}")
print("E4  H466-Werte E0(|ov|), Gam = 1, Z01-Lesart (d0 = DR, dI = pi/12, s = +1, kanonisch):")
e4 = {}
for el in S3EL:
    f, w, ov = forms(el[0], el[1], 1, DR, DI, tN); e4[el] = (E0g(f["F4 |ov|"]), f, w, ov)
    print(f"      {nm(el)}: ov = {ov:+.5f}, E0(|ov|) = {E0g(f['F4 |ov|']):+.5f}   (H466: -3,60506 / -2,53100 / -2,46932 / -2,00000)")
cite("H466-Ergebnis-Urteil", pth("auswahlregel_diskret_h466", "Ergebnis_H466.md"), r"Urteil: widerlegt")
cite("H466-j-aufgeloest", pth("auswahlregel_diskret_h466", "Ergebnis_H466.md"), r"j-aufgelöst sieht die Energie j")
cite("H466-k696-F4", pth("auswahlregel_diskret_h466", "k696_out.txt"), r"F4 \|ov\|: E0 = ")

# ====================================================================================================================== A  Form
print("\n" + HDR + "\nA  Form: Ist ov = Kernanteil der Produktformel H290?  Gibt es ein Woerterbuch ohne Wahl von H440 J = 4 q1.q2 auf ov?\n" + HDR)
print("A1  Strukturformel (H290 A1): (z1 + w1)(z2 + w2) = [z1 z2 - h(w1, w2)] + [...], h(w1, w2) = Sum conj(w1) w2.  Fuer Felder ohne Kern (z = 0): Kernanteil von R_m I_m = -h(R_m, I_m).")
cite("H290-Produktformel", pth("komplexe_sprache_h290", "Ergebnis_H290_Komplexe_Sprache.md"), r"\(z₁ \+ w₁\)\(z₂ \+ w₂\)")
cite("H290-messbar", pth("komplexe_sprache_h290", "Ergebnis_H290_Komplexe_Sprache.md"), r"Messbar \(im Kern ablesbar\)")
cite("H290-A4-S3", pth("komplexe_sprache_h290", "Ergebnis_H290_Komplexe_Sprache.md"), r"A4 \(H241\)")
cite("H462-C5-Kernanteil", pth("kopplung_w_h462", "Ergebnis_H462.md"), r"\*\*C5 \(neue Auswahl\)")
cite("H462-Struktur-W", pth("kopplung_w_h462", "Ergebnis_H462.md"), r"Zentraler Strukturbefund")
cite("H440-J=4q1q2", pth("schwankung_zweite_ordnung_h440", "Ergebnis_H440.md"), r"J = 4 q₁·q₂")
cite("H440-E0", pth("schwankung_zweite_ordnung_h440", "Ergebnis_H440.md"), r"Grundenergie −√")
cite("H440-Modell", pth("schwankung_zweite_ordnung_h440", "Vorab_H440.md"), r"Überlagerte Felder E = E₁ \+ E₂")
cite("H438-pq", pth("schwankung_zweite_ordnung_h440", "Vorab_H440.md"), r"Zerlegung p = \(E \+ B\)/2")

print("\nA2  Identitaeten auf dem Gitter (Tripel jedes 4., eps_R = +-1, j = 0..2, s = +-1, d0 in {pi/12, DR, DRp, 2/9}, dI in {pi/12, DR, 2/9}); S_K = Sum_m Kern(R_m I_m) mit der Sedenionen-Multiplikation (k517):")
sub = TRIPS[::4]; rows = 0
mx = {"ov + Re S_K": 0, "W - (i/2) S_K": 0, "S_K + Sum herm": 0, "S_K + conj(Sum herm)": 0, "Im W + ov/2": 0, "Re W + Im(S_K)/2": 0}
t2 = time.time()
for t in sub:
    for e in (1, -1):
        for j in range(3):
            for s in (1, -1):
                for d0 in D0S.values():
                    R_ = Re_f(e, j, s, d0, t)
                    for dI in DIS.values():
                        I_ = Im_f(1, dI, t); ov = ovf(R_, I_); SK = SKf(R_, I_); H = Hsum(R_, I_); W = Wsum(R_, I_, G16); rows += 1
                        mx["ov + Re S_K"] = max(mx["ov + Re S_K"], abs(ov + SK.real)); mx["W - (i/2) S_K"] = max(mx["W - (i/2) S_K"], abs(W - 0.5j * SK))
                        mx["S_K + Sum herm"] = max(mx["S_K + Sum herm"], abs(SK + H)); mx["S_K + conj(Sum herm)"] = max(mx["S_K + conj(Sum herm)"], abs(SK + H.conjugate()))
                        mx["Im W + ov/2"] = max(mx["Im W + ov/2"], abs(W.imag + ov / 2)); mx["Re W + Im(S_K)/2"] = max(mx["Re W + Im(S_K)/2"], abs(W.real + SK.imag / 2))
print(f"    {rows} Zeilen, {time.time() - t2:.0f} s.  Max Abweichung je Relation:")
for k, v in mx.items(): print(f"      {k:24s} {v:.2e}")
print("    => ov = -Re S_K (Skalarteil des Kernanteils) und W = (i/2) S_K gelten exakt; Im W = -ov/2 und Re W = -Im(S_K)/2.  Die hermitesche Summe ist exakt S_K = -Sum_m herm(R_m, I_m) (die konjugierte Version scheitert: Zeile S_K + conj(Sum herm)).")
print("    Der Kernanteil ist komplex (z0 + z1 e8).  ov ist sein Skalarteil (Realteil, die 1-Komponente).  Kandidaten aus derselben komplexen Zahl S_K:")
print("      F4 |ov| = |Re S_K|;  F3 |Im W| = |Re S_K|/2 (gleiche Ordnung wie F4);  F2 |Re W| = |Im S_K|/2;  F1 |W| = |S_K|/2 (hermitesch, j-entartet).")
print("A3  Analytische Form (kanonisches Tripel; ov haengt nicht vom Tripel ab, siehe D1): ov(eps_R = +1, j, s) = 3 cos(2 pi j/3 - s d0 + dI),  ov(eps_R = -1) = 0.  Probe:")
mxa = 0.0
for e in (1, -1):
    for j in range(3):
        for s in (1, -1):
            for d0 in D0S.values():
                for dI in DIS.values():
                    pred = 3 * math.cos(2 * PI * j / 3 - s * d0 + dI) if e == 1 else 0.0
                    mxa = max(mxa, abs(ovf(Re_f(e, j, s, d0, tN), Im_f(1, dI, tN)) - pred))
print(f"      max Abweichung {mxa:.1e} (alle e, j, s, d0, dI)")
print("      => das Minimum (sigma_rel = +1, j = 0) von E0(|ov|) ist die Aussage |cos(x)| > |cos(x +- 2 pi/3)| mit x = dI - s d0, also |x| < pi/6: Phasengleichheit der Re- und Im-Tripel (mod 2 pi/3).")

print("\nA4  Woerterbuch H440 -> Re/Im.  H440: W_int = 4 p1.p2 + 4 s1 s2 q1.q2 fuer die E/B-Felder zweier J_B-Paare (3-Vektoren); J = 4 q1.q2 mit q = (E - B)/2 (J_B-ungerade), s_i = Sprungzustand (Qubit, Sprung -Gam sigma_x).")
print("    Was ein Woerterbuch ohne Wahl liefern muesste (Modell-Bestand H440) und was in Re/Im vorliegt:")
print("      (i)   Objekt: H440 koppelt zwei Paare (M, T = J_B-Partner); Re und Im sind je drei Felder R_m, I_m auf Richtungen n_m (16-dim Sedenionen-Vektoren), kein E/B-Paar, kein s_i.")
print("      (ii)  q1.q2 ist das reelle Skalarprodukt der J_B-ungeraden Teile; ov ist das reelle Skalarprodukt Sum_m R_m.I_m (gleiche Bilinearform, euklidisch) -- Strukturgleichheit, kein Woerterbuch.")
print("      (iii) Zwei Bindungs-Lesarten mit gleichem Skalarprodukt: (K) kollektiv, ein Bond J = c*Sum_m R_m.I_m (H466); (P) pro Richtung m ein eigener Bond J_m = c R_m.I_m (R_m und I_m liegen auf derselben Richtung n_m, Kreuzterme R_a.I_b = 0 fuer a != b), E = Sum_m E0(J_m).")
print("      (iv)  Normierung: c = 1 oder c = 4 (J = 4 q1.q2 bei |R_m| = |I_m| = 1); Gam unbekannt (H440: gesetzt).")
cross_ab = max(abs(float(Re_f(1, 0, 1, DR, tN)[a] @ Im_f(1, DI, tN)[b])) for a in range(3) for b in range(3) if a != b)
print(f"      Probe Kreuzterme R_a.I_b (a != b), kanonisch: max {cross_ab:.1e}")
print("    Vergleich der Lesarten (K) und (P) fuer die sechs Elemente (Z01-Lesart, s = +1; Gam = 1; c = 1 und c = 4):")
def ovm(e, j, s=1, d0=DR, dI=DI, trip=tN): return [float(a @ b) for a, b in zip(Re_f(e, j, s, d0, trip), Im_f(1, dI, trip))]
res_dict = {}
for c in (1, 4):
    EK = {el: E0g(c * abs(sum(ovm(*el)))) for el in S3EL}
    EP = {el: sum(E0g(c * abs(x)) for x in ovm(*el)) for el in S3EL}
    res_dict[c] = (EK, EP)
    for nmK, EE in (("(K) kollektiv", EK), ("(P) pro m   ", EP)):
        mn = min(EE.values()); arg = [el for el, v in EE.items() if v < mn + 1e-9]
        print(f"      c = {c}  {nmK}: " + ", ".join(f"{nm(el)} {v:+.4f}" for el, v in EE.items()) + f"  -> tiefstes {[nm(a) for a in arg]}")
EK1, EP1 = res_dict[1]
print("      (P) bei sigma_rel = -1: ov_m = " + ", ".join(f"{x:+.4f}" for x in ovm(-1, 0)) + " (Summe 0, aber einzeln nicht 0); E(P) fuer sigma_rel = -1 ist j-unabhaengig (die drei Werte laufen durch dieselbe Menge der Phasen mod 2 pi/3).")
print(f"      Die Zeile 'sigma_rel = -1 hat J = 0' (H462/H466) gilt nur fuer (K); in (P) ist E(sigma_rel = -1) = {EP1[(-1, 0)]:+.4f} gegen {EP1[(+1, 0)]:+.4f} fuer (+,0): gleiche Reihenfolge am Minimum, andere Lage der uebrigen Elemente.")
print("    => Ein Woerterbuch ohne Wahl gibt es nicht: Struktur (reelles Skalarprodukt) und Normierung stimmen, aber Objekt (Paar mit Sprungzustand s_i), Bond-Zahl (K/P), c und Gam sind frei.  Das Minimum (+,0) ueberlebt (K) und (P).")

print("\nA5  Kandidaten (hermitesch, Re W, Im W, |W|, ov) mit Fundstelle und Minimum  (Z01-Lesart, s = +1, kanonisch, Gam = 1):")
FUNDK = {"F1 |W| (hermitesch, |S_K|/2)": "H462 C1 (Ergebnis_H462.md), H466 k696 A5", "F2 |Re W|": "H462 C1; H466 k696_out A5", "F3 |Im W| (hermitesche Kopplung iG)": "H466 k696 A5 'Natuerliche hermitesche Kopplung'", "F4 |ov| (reell, bilinear)": "H462 C1 'F4'; H466 k696 A5"}
tab = {el: forms(el[0], el[1], 1, DR, DI, tN) for el in S3EL}
best = {}
for fk, fu in zip(("F1 |W|", "F2 |ReW|", "F3 |ImW|", "F4 |ov|"), FUNDK):
    es = {el: E0g(tab[el][0][fk]) for el in S3EL}; mn = min(es.values()); arg = [el for el, v in es.items() if v < mn + 1e-9]; best[fk] = arg
    print(f"      {fu:40s} [{FUNDK[fu]}]: Werte " + ", ".join(f"{v:.4f}" for v in (tab[el][0][fk] for el in S3EL)) + f" -> tiefstes {[nm(a) for a in arg]}")
print("      => F1 j-entartet (3 Elemente), F2 waehlt j = 2, F3 und F4 waehlen j = 0 (F3 = F4/2 exakt, keine zwei unabhaengigen Kandidaten).  Die Wahl 'F4/F3 statt F1/F2' ist die Wahl 'Realteil von S_K'.")

# ====================================================================================================================== B  Zweig
print("\n" + HDR + "\nB  Zweig: Gibt es eine Regel, die (Re, Im) als Grundzustand liest?  Fundstellen (Datei:Zeile)\n" + HDR)
cite("B-Bilanz-Vakuum", pth("Bilanz_Feldgleichung_2026_11_27.md"), r"\*\*Vakuum\.\*\* Ein ruhendes")
cite("B-Bilanz-EinFeld", pth("Bilanz_Feldgleichung_2026_11_27.md"), r"Ein Feld, N = 1")
cite("B-Bilanz-Eingabe", pth("Bilanz_Feldgleichung_2026_11_27.md"), r"Das Vakuum\*\* \(K")
cite("B-Bilanz-Lesart", pth("Bilanz_Feldgleichung_2026_11_27.md"), r"ein Vakuum, Sektoren schwingen")
cite("B-Bilanz-Potential", pth("Bilanz_Feldgleichung_2026_11_27.md"), r"\*\*Potential\.\*\* F₄-invariant")
cite("B-H324-stabil", pth("stoss_entscheidung_h324", "Ergebnis_H324_Stoss_Entscheidung.md"), r"HS\(0\) kippt nicht von selbst")
cite("B-H324-A2", pth("stoss_entscheidung_h324", "Ergebnis_H324_Stoss_Entscheidung.md"), r"Minimum bei ε = 0")
cite("B-H440-Grundzustand", pth("schwankung_zweite_ordnung_h440", "Ergebnis_H440.md"), r"Binden sie\?\*\* Ja")
cite("B-H465-P1-S6", pth("positive_energie_h465", "Ergebnis_H465.md"), r"\*\*P1 Zeitrichtung S6")
cite("B-H465-P4", pth("positive_energie_h465", "Ergebnis_H465.md"), r"\*\*P4 Grundzustand/Anregung")
cite("B-H465-K3", pth("positive_energie_h465", "Ergebnis_H465.md"), r"\*\*K3 nicht erfüllt\.\*\*")
cite("B-H465-S-a", pth("positive_energie_h465", "Ergebnis_H465.md"), r"\*\*S-a:\*\*")
cite("B-H443-Zweig", pth("chiralitaetssprung_h443", "Ergebnis_H443.md"), r"im Sektor positiver Energie \*\*abstoßend")
cite("B-Seed-S6", os.path.join("notes", "research", "Seed_Liste.md"), r"^\| S6 \|")
cite("B-H183-Vakua", pth("feldgleichung_h183", "Ergebnis_H183.md") if os.path.exists(os.path.join(REPO, pth("feldgleichung_h183", "Ergebnis_H183.md"))) else pth("Bilanz_Feldgleichung_2026_11_27.md"), r"nie zugleich Vakua")
print("\nB1  Gegenprobe zur Lesart 'Zweig ++ (H443/H464/H465)': dasselbe Objekt (Re, Im) unter der Zwei-Teilchen-Energie dA(M, x), x = J je Form: tiefstes Element je M (Z01-Lesart, s = +1):")
for fk in ("F1 |W|", "F3 |ImW|", "F4 |ov|"):
    out = []
    for M in (0.1, 1.0, 2.0, 10.0):
        es = {el: dA(M, tab[el][0][fk]) for el in S3EL}; mn = min(es.values()); out.append((M, [nm(el) for el, v in es.items() if v < mn + 1e-9]))
    print(f"      {fk}: " + "; ".join(f"M = {M}: {a}" for M, a in out))
print("    => dieselbe Kopplung ov gibt im Zweig ++ sigma_rel = -1 als Minimum (J = 0), im Grundzustandszweig (H440) sigma_rel = +1.  Welcher Zweig fuer (Re, Im) gilt, sagt keine Regel mit Bezug auf (Re, Im) (H465 P4: Leptonen = Vakuum und HS(0) liefern keinen Zweig ++; S6 gibt nur Ein-Teilchen-Raum E+).")

# ====================================================================================================================== C  Auswahl: Prozess zwischen S3-Elementen
print("\n" + HDR + "\nC  Auswahl: Gibt es einen Prozess (gemeinsamer Hamiltonoperator) zwischen den sechs S3-Elementen?\n" + HDR)
cite("C-H416-Urteil", pth("selbststabilisierung_h416", "Ergebnis_H416.md"), r"\*\*Urteil: widerlegt")
cite("C-H286-Relaxation", pth("stroemungslehre_h286", "Ergebnis_H286_Stroemungslehre.md"), r"\(c\) Relaxation \(blind\)")
cite("C-H286-gesetzt", pth("stroemungslehre_h286", "Ergebnis_H286_Stroemungslehre.md"), r"\*\*Gesetzt:\*\* ψ′ = u ψ als Strömung")
cite("C-H286-Zaehigkeit", pth("stroemungslehre_h286", "Ergebnis_H286_Stroemungslehre.md"), r"Zähigkeit an")
cite("C-H465-C", pth("positive_energie_h465", "Ergebnis_H465.md"), r"\*\*C Auswahl/Dynamik\.\*\*")
cite("C-H454-Bahn", pth("z5_zuordnung_h454", "Ergebnis_H454.md"), r"Bahn und Datenfenster")
cite("C-H455", pth("t_null_sektor_transport_h455", "Ergebnis_H455.md"), r"Urteilsvorschlag \(Regel der Vorab-Notiz\): widerlegt")
def flow(t): return rot(-t / 2.0)
chk = np.abs(rot(0.7) @ u(0.3, tN[0]) - u(1.0, tN[0])).max()
print(f"\nC1  Kontrolle rot: rot(0.7) u(0.3, q) = u(1.0, q): Abweichung {chk:.1e}.  Fluss exp(t G) auf den Richtungen = rot(-t/2) (k696 A6).")
Rb = Re_f(+1, 0, 1, DR, tN); Ib = Im_f(+1, DI, tN)
ts = np.linspace(0, 8 * PI, 400)
ov_common = [ovf([flow(t) @ a for a in Rb], [flow(t) @ b for b in Ib]) for t in ts]
print(f"    (a) gemeinsamer Fluss auf Re und Im (Bestand: ein G, S6): ov(t) in [{min(ov_common):.6f}, {max(ov_common):.6f}] (konstant {ovf(Rb, Ib):.6f}); relatives Element erhalten, j und sigma_rel aendern sich nicht.")
ov_rel = np.array([ovf(Rb, [flow(t) @ b for b in Ib]) for t in ts])
sign_changes = int(np.sum(np.diff(np.sign(ov_rel)) != 0))
print(f"    (b) relativer Fluss (nur Im fliesst, Re ruht; im Bestand nicht vorgesehen: ein c fuer beide, S6): ov(t) in [{ov_rel.min():+.4f}, {ov_rel.max():+.4f}], {sign_changes} Vorzeichenwechsel auf t in [0, 8 pi];")
print(f"        E0(|ov(t)|) in [{min(E0g(abs(x)) for x in ov_rel):.4f}, {max(E0g(abs(x)) for x in ov_rel):.4f}]: durchlaeuft die Elemente j = 0, 1, 2 (und die Gegenphasen) periodisch, ohne Dissipation (H416) wird kein Minimum angelaufen; die Kopplung wird zeitabhaengig, es gibt keinen stationaeren Grundzustand.")
print("    (c) Re-only Phasendrehung psi = rot(2 pi/3) (j -> j + 1) ist keine Symmetrie der Kopplung (H466 A1: nur gemeinsam); sie bildet H(j) auf H(j+1) mit anderem J ab:")
for j in range(3):
    Rj = [rot(2 * PI / 3) @ a for a in Re_f(+1, j, 1, DR, tN)]
    print(f"        j = {j}: ov = {ovf(Re_f(+1, j, 1, DR, tN), Ib):+.5f} -> nach psi_Re: ov = {ovf(Rj, Ib):+.5f} (= ov von j + 1: {ovf(Re_f(+1, (j + 1) % 3, 1, DR, tN), Ib):+.5f}); E0 {E0g(abs(ovf(Re_f(+1, j, 1, DR, tN), Ib))):+.5f} -> {E0g(abs(ovf(Rj, Ib))):+.5f}")
print("        => zwei verschiedene Hamiltonoperatoren (verschiedenes J), nicht unitaer aequivalent (Spektrum {+-J, +-sqrt(J^2 + 4 Gam^2)} haengt an J).")
print("    (d) Kontinuierliche Relativphase chi (Re -> rot(chi) Re), gradientenartige Relaxation von E0(|ov(chi)|) -- nur als Gedankenversuch, im Bestand keine Dissipation (H416, H286: Zaehigkeit steht nicht im Bestand):")
def ovchi(chi, j=0, s=1): return ovf([rot(chi) @ a for a in Re_f(+1, j, s, DR, tN)], Ib)
def relax(chi0, lr=0.05, n=4000):
    chi = chi0
    for _ in range(n):
        g = (E0g(abs(ovchi(chi + 1e-6))) - E0g(abs(ovchi(chi - 1e-6)))) / 2e-6; chi -= lr * g
    return chi
ends = []
for j in range(3):
    chi0 = 2 * PI * j / 3 + 1e-3; chiE = relax(chi0); ends.append(chiE)
    print(f"        Start j = {j} (chi = {np.degrees(chi0):7.2f} Grad): Endpunkt chi = {np.degrees(chiE):8.3f} Grad (mod 180: {np.degrees(chiE) % 180:7.3f}), ov = {ovchi(chiE):+.5f}, E0 = {E0g(abs(ovchi(chiE))):+.5f}")
print(f"        Minimum der Familie: chi* = dRe - dI (mod pi) = {np.degrees(DR - DI):.4f} Grad (mod 180); die Z3-Punkte 120 Grad j liegen nur bei j = 0 in dessen Naehe (Abstand {np.degrees(abs(DR - DI)):.3f} Grad).")
print("        => Relaxation (falls vorhanden) wuerde alle drei j auf denselben Energiewert E0 = -3,6055 (|ov| = 3 cos(dI - dRe) = 2,9994) bringen und die Z3-Punkte verlassen; sie waehlt NICHT zwischen den S3-Elementen, sie hebt die Unterscheidung auf.")
print("    (e) Pruefgleichung (b) ueber die Sektorgrenze loest nur am Baumpunkt d0 = dI = pi/12 und bei chi = 60 Grad n (H466 A2 b); an der Z01-Lesart fuer keines der sechs Elemente (siehe D3).")

# ====================================================================================================================== D  Robustheit
print("\n" + HDR + "\nD  Robustheit des Minimums (sigma_rel = +1, j = 0): alle (N)-Tripel, Winkel, Gam, mit/ohne Pruefgleichung, Lage zur gespiegelten Loesung\n" + HDR)
print("D1  Tripel-Unabhaengigkeit: ov, Re W, Im W fuer alle 1344 Tripel (Z01-Lesart, s = +1) gegen kanonisch:")
ref = {el: forms(el[0], el[1], 1, DR, DI, tN) for el in S3EL}
dov = 0.0; dre = 0.0; dim = 0.0; zero_re = {el: 0 for el in S3EL}
for t in TRIPS:
    for el in S3EL:
        f, w, ov = forms(el[0], el[1], 1, DR, DI, t)
        dov = max(dov, abs(ov - ref[el][2])); dim = max(dim, abs(w.imag - ref[el][1].imag)); dre = max(dre, abs(w.real - ref[el][1].real))
        if abs(w.real) < 1e-9 and el[0] == 1: zero_re[el] += 1
print(f"    max |ov - ov_kan| = {dov:.1e}; max |Im W - Im W_kan| = {dim:.1e}; max |Re W - Re W_kan| = {dre:.1e}; Zeilen mit Re W = 0 (sigma_rel = +1): {zero_re}")
print("D2  Gitter (Winkel x Zeitvorzeichen x Gam): tiefstes Element von E0(J) je Form.  Eindeutig = (+,0) einziges Element innerhalb 1e-9.  Zaehlung ueber (d0, dI) mit 4 x 3 Werten, je Tripel-Gruppe (kanonisch + jedes 9.):")
sub9 = TRIPS[::9]
GAMS = (1e-3, 0.1, 1.0, 10.0, 1e3)
summary = {}
for s in (1, -1):
    for fk in ("F1 |W|", "F2 |ReW|", "F3 |ImW|", "F4 |ov|"):
        n_all = 0; n_uni = 0; n_in = 0; others = {}
        for t in sub9:
            for d0 in D0S.values():
                for dI in DIS.values():
                    es = {el: E0g(forms(el[0], el[1], s, d0, dI, t)[0][fk]) for el in S3EL}
                    mn = min(es.values()); arg = [el for el, v in es.items() if v < mn + 1e-9]
                    n_all += 1
                    if arg == [(1, 0)]: n_uni += 1
                    elif (1, 0) in arg: n_in += 1
                    else: others[tuple(arg)] = others.get(tuple(arg), 0) + 1
        summary[(s, fk)] = (n_all, n_uni, n_in, others)
        print(f"    s = {s:+d}, {fk}: {n_all} Zeilen, (+,0) eindeutig tiefstes in {n_uni}, Teil einer Entartung in {n_in}, anderes Element in {sum(others.values())} {({tuple(nm(a) for a in k): v for k, v in others.items()} if others else '')}")
print("    Aufschluesselung fuer F4 |ov| nach (d0, dI) (kanonisch, tiefstes Element; Luecke zum Zweiten E2 - E1 bei Gam = 1):")
for s in (1, -1):
    for dn, d0 in D0S.items():
        for dIn, dI in DIS.items():
            es = {el: E0g(abs(ovf(Re_f(el[0], el[1], s, d0, tN), Im_f(1, dI, tN)))) for el in S3EL}
            srt = sorted(es.items(), key=lambda kv: kv[1]); gap = srt[1][1] - srt[0][1]; arg = [el for el, v in es.items() if v < srt[0][1] + 1e-9]
            print(f"      s = {s:+d}, d0 = {dn:17s}, dI = {dIn:6s}: x = dI - s d0 = {np.degrees(dI - s * d0):+8.3f} Grad; tiefstes {[nm(a) for a in arg]}, Luecke {gap:+.5f}")
print("    Kriterium (analytisch, A3): (+,0) ist eindeutig tiefstes genau dann, wenn |dI - s d0| < pi/6 = 30 Grad (bei = 30 Grad Entartung mit (+,1) oder (+,2)).")
print("\nD2b Gam-Abhaengigkeit (Z01-Lesart, s = +1, kanonisch, F4): tiefstes Element, Luecke E(zweites) - E(erstes), Luecke zur gespiegelten Loesung (-,j) und relative Luecke / Gam:")
mir = {}
for Gam in GAMS:
    es = {el: E0g(abs(ovf(Re_f(el[0], el[1], 1, DR, tN), Im_f(1, DI, tN))), Gam) for el in S3EL}
    srt = sorted(es.items(), key=lambda kv: kv[1]); arg = [el for el, v in es.items() if v < srt[0][1] + 1e-12 * max(1, abs(srt[0][1]))]
    gap = srt[1][1] - srt[0][1]; gm = es[(-1, 2)] - es[(1, 0)]; mir[Gam] = gm
    print(f"      Gam = {Gam:8g}: tiefstes {[nm(a) for a in arg]}, Luecke zum zweiten {gap:.6e} (={gap / Gam:.3e} Gam), Luecke zu (-,j) {gm:.6e} (={gm / Gam:.3e} Gam)  [Regime: {'Gam << |ov|' if Gam < 0.3 else ('Gam ~ |ov|' if Gam < 30 else 'Gam >> |ov|')}]")
print("    => Reihenfolge unabhaengig von Gam > 0 (E0 monoton in J), die Luecke relativ zu Gam faellt aber absolut wie (J^2 - J'^2)/(4 Gam), relativ zu Gam wie (J^2 - J'^2)/(4 Gam^2), fuer Gam >> J (Wolfram D: Series): bei Gam >> |ov| ist die Auswahl vorhanden, aber winzig.")

print("\nD3  Mit und ohne Pruefgleichung im Re-Sektor.")
print("    (a) Pruefgleichung im Sektor (H293: [Y_e, Y_f] = lambda sigma_P (2G) Y_g, Y = Kommutatorstroeme der Re-Felder), loesende sigma_P je (eps_R, j, s) fuer d0 in {pi/12, DR}, kanonisch:")
for dn, d0 in (("pi/12", DI), ("DR", DR)):
    r = {(e, j, s): loes(currents(Re_f(e, j, s, d0, tN))) for e in (1, -1) for j in range(3) for s in (1, -1)}
    print(f"        d0 = {dn:6s}: {sum(1 for v in r.values() if v)} von 12 Faellen loesen; sigma_P je (e, j, s): " + "; ".join(f"{k}:{v}" for k, v in r.items()))
print("    Scan d0 (Re-Winkel) fuer (a): Anzahl loesender Faelle von 12 (kanonisch):")
print("        " + "; ".join(f"d0 = {k}*pi/12: {sum(1 for e in (1, -1) for j in range(3) for s in (1, -1) if loes(currents(Re_f(e, j, s, k * PI / 12, tN))))}" for k in range(0, 7)) + f"; d0 = 2/9: {sum(1 for e in (1, -1) for j in range(3) for s in (1, -1) if loes(currents(Re_f(e, j, s, DB, tN))))}; d0 = DRp: {sum(1 for e in (1, -1) for j in range(3) for s in (1, -1) if loes(currents(Re_f(e, j, s, DRp, tN))))}")
print("        => (a) am Baumwinkel pi/12: alle zwoelf Elemente loesen (nur s legt sigma_P fest), keine Einschraenkung; bei der Z01-Lesart d0 = DR (und 2/9, DRp) loest keines (der Versatz phi bricht die Gleichung, H455 T_b): die Pruefgleichung im Re-Sektor waehlt weder (+,0) noch schliesst sie etwas aus, und an Z01 ist sie nicht erfuellt.")
print("    (b) erweiterte Pruefgleichung ueber die Sektorgrenze (Y = cross(R_a, I_b); neue Regel nach H466 A2), loesende (eps_R, j, s):")
for dn, d0, dI in (("Baum d0 = dI = pi/12", DI, DI), ("Z01 d0 = DR, dI = pi/12", DR, DI), ("Brannen d0 = dI = 2/9", DB, DB)):
    passed = []
    for e in (1, -1):
        for j in range(3):
            for s in (1, -1):
                Y = [cross(a, b) for (a, b) in [(Re_f(e, j, s, d0, tN)[x], Im_f(1, dI, tN)[y]) for (x, y) in EDGES]]
                if loes(Y): passed.append((e, j, s))
    es = {el: E0g(abs(ovf(Re_f(el[0], el[1], 1, d0, tN), Im_f(1, dI, tN)))) for el in S3EL}
    cand = [(e, j) for (e, j, s) in passed if s == 1]
    mnc = min((es[(e, j)] for (e, j) in cand), default=None)
    print(f"        {dn}: loesen {passed}; tiefstes unter den (s = +1)-Zugelassenen: {[nm(el) for el in cand if es[el] < mnc + 1e-9] if cand else 'keines zugelassen'}")
print("    => (b) gilt nur am Baumpunkt (laesst dort (+,0), (+,1), (+,2) mit s = +1 zu); an der Z01-Lesart loest es fuer keines der Elemente: die Pruefgleichung (b) kann das Minimum an Z01 nicht einschraenken oder bestaetigen.")
print("    Bahn H430/H454/H459: schliesst eps = -1 (g^-1) aus (nur Reihenfolge g besteht), j nicht; unter Zulassung nur sigma_rel = +1 bleibt die Wahl j aus drei, tiefstes (+,0) (E0-Ordnung wie D2).")

print("\nD4  Lage zur gespiegelten Loesung (eps = -1, exakter Partner H462: sigma_rel = -1, j = 2, sin delta_CP = +0,97989 gegen -0,97989 im Basiszweig):")
print(f"    ov(-,j) = {[round(ovf(Re_f(-1, j, 1, DR, tN), Im_f(1, DI, tN)), 12) for j in range(3)]}; E0(-,j) = -2 Gam; E0(+,0) = {E0g(abs(ovf(Re_f(1, 0, 1, DR, tN), Im_f(1, DI, tN)))):+.5f}  (Gam = 1): Luecke {E0g(0) - E0g(abs(ovf(Re_f(1, 0, 1, DR, tN), Im_f(1, DI, tN)))):+.5f}  [F1 |W|: {E0g(0) - E0g(1.5):+.5f}]")
nviol = 0; ntot = 0
for t in sub9:
    for d0 in D0S.values():
        for dI in DIS.values():
            for s in (1, -1):
                for j in range(3):
                    ntot += 1
                    if abs(ovf(Re_f(-1, j, s, d0, t), Im_f(1, dI, t))) > 1e-12: nviol += 1
print(f"    Zeilen mit ov(eps_R = -1) != 0 (Rest > 1e-12): {nviol} von {ntot} -> ov = 0 fuer die gespiegelte Seite gilt fuer alle Tripel, d0, dI, j, s.")
print("    Zweig ++ (H443/H465), dieselbe Kopplung F4 x = |ov|, Z01-Lesart: Energie-Differenz (-,j) minus (+,0) fuer M in {0.1, 1, 10}: " + ", ".join(f"M = {M}: {dA(M, 0.0) - dA(M, 2.9994):+.4f}" for M in (0.1, 1.0, 10.0)) + "  (negativ: gespiegelte Seite tiefer)")
print("    => Grundzustandszweig: Spiegel hoeher (Luecke 1,6055 Gam), Zweig ++: Spiegel tiefer; Vorzeichen der Luecke haengt am Zweig, nicht an der Kopplungsform (H465, H462 C1).")

print(f"\nLaufzeit {time.time() - t_start:.0f} s.")
print("\nFUNDSTELLEN (geprueft):")
for k, v in FUND.items(): print(f"  {k:24s} {v}")
