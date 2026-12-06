"""k722 (Test H491): Welche Messgroesse trennt beta_A = 1/2 ln 3 vom Registerwert beta_R = beta_sym = 0,5494056?
Vorab: Vorab_H491.md (K1-K6).  Aufruf aus diesem Ordner:  python3 k722_trennung_h491.py > k722_out.txt
Kein Urteil, nur Zahlen.  Keine absoluten Pfade (Repo-Wurzel relativ zum Skript).
Modellstaende: (R) Register v5.11.0 (Zaehlregel r67.P: Sum_{k>=1} 2^(1 - gamma_L c_k) = 1, c_k = sqrt(k(k+2)/3)),
               (A) Alternativlesart beta = 1/2 ln 3 = artanh(1/2) (H271, H486-H490), Faktor 1/3 je Stufe.
Differenz in allen Tabellen: (R) - (A); relative Differenz (R - A)/R.
Messwerte/Zielgenauigkeiten: siehe k722_messstand.md (jeweils mit Quelle); hier als benannte Konstanten, mit Herkunftsmarke
[web]= am 2026-12-06 per Websuche gelesen, [Bestand]= aus dem Repo, ungeprueft.
"""
import importlib.util
import pathlib
import mpmath as mp

mp.mp.dps = 40
HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[3]
S = lambda x, n=12: mp.nstr(x, n)


def hdr(t):
    print("\n" + "=" * 110 + "\n" + t + "\n" + "=" * 110)


# ------------------------------------------------------------------------------------------------------------- K6
hdr("K6/K1: beta_R aus der Zaehlregel, beta_A, m_W")
c = lambda k: mp.sqrt(mp.mpf(k) * (k + 2) / 3)
NT = 600  # Summanden fallen wie 2^(-gamma c_k); bei k=600 ist der Rest < 1e-700
Z = lambda g: mp.fsum(2 ** (1 - g * c(k)) for k in range(1, NT + 1)) - 1
GL_R = mp.findroot(Z, mp.mpf("1.86"))
x_R = 2 ** (-GL_R)
B_R = mp.sqrt((GL_R - 1) / (GL_R + 1))
B_A = mp.atanh(mp.mpf(1) / 2)
print(f"gamma_L (R) = {S(GL_R, 20)} ; Probe Z(gamma_L) = {mp.nstr(Z(GL_R), 5)}")
print(f"x_R = 2^(-gamma_L) = {S(x_R, 15)}")
print(f"beta_R = sqrt((gamma_L-1)/(gamma_L+1)) = {S(B_R, 20)} (Register 0,5494056410)")
print(f"beta_A = artanh(1/2) = 1/2 ln 3 = {S(B_A, 20)} ; 1/2 ln 3 - artanh(1/2) = {mp.nstr(mp.log(3) / 2 - B_A, 5)}")
print(f"Delta beta = beta_R - beta_A = {S(B_R - B_A, 8)}; relativ {S((B_R - B_A) / B_R, 6)}")
print("(A)-Kette: Sum_{k>=1} 2*3^(-k) = " + S(mp.nsum(lambda k: 2 * mp.mpf(3) ** (-k), [1, mp.inf]), 20)
      + "; tanh(eta) = N/(N+2) = 1/2 bei N=2; eta = 1/2 ln 3")

gl = lambda b: (1 + b * b) / (1 - b * b)
MZ, SMZ = mp.mpf("91.1880"), mp.mpf("0.0020")   # PDG-Wert wie im Bestand (k525 INPUTS, k358) [Bestand]
mW = lambda b: MZ * gl(b) / mp.sqrt(1 + gl(b) ** 2)
mWR, mWA = mW(B_R), mW(B_A)
print(f"\nm_W-Formel des Bestands (H15, k358, k525): cot(theta_W) = gamma_L(beta) = (1+beta^2)/(1-beta^2); m_W = m_Z gamma_L/sqrt(1+gamma_L^2)")
print(f"gamma_L(beta_R) = {S(gl(B_R), 15)} (Register 1,8646998 -> Probe gamma_L aus Zaehlregel: Differenz {mp.nstr(gl(B_R) - GL_R, 3)})")
print(f"gamma_L(beta_A) = {S(gl(B_A), 15)} (H271: 1,864251)")
print(f"m_W (R) = {S(mWR, 10)} GeV (Register 80,3615); m_W (A) = {S(mWA, 10)} GeV (not_registered 80,3572)")
print(f"Differenz R - A = {S((mWR - mWA) * 1000, 8)} MeV")

hdr("K1: Herkunft von +-0,0018 GeV in H15 und derselbe Fehler in (A)")
sR, sA = mWR * SMZ / MZ, mWA * SMZ / MZ
print("Die Formel hat als einzige gemessene Eingabe m_Z (cot theta_W = gamma_L ist reine Modellzahl): k525 Abschnitt 3: 'm_Z (2 MeV) -> m_W 22 ppm (1,8 MeV)'.")
print(f"sigma(m_Z) = {S(SMZ)} GeV (PDG, im Bestand); d ln m_W / d ln m_Z = 1 exakt")
print(f"sigma(m_W) (R) = m_W * sigma(m_Z)/m_Z = {S(sR * 1000, 8)} MeV = {S(sR, 6)} GeV  (Register 0,0018)")
print(f"sigma(m_W) (A) = {S(sA * 1000, 8)} MeV = {S(sA, 6)} GeV  (gleiche Eingabe m_Z -> gerundet ebenfalls 0,0018)")
print(f"relativ: {S(SMZ / MZ, 6)} = {S(SMZ / MZ * 1e6, 5)} ppm in beiden")
print("Gemeinsamer Fehler: m_Z verschiebt (R) und (A) im Gleichschritt; Unsicherheit der DIFFERENZ aus m_Z = Delta * sigma(m_Z)/m_Z = "
      + S((mWR - mWA) * SMZ / MZ * 1e6, 5) + " keV.")

# ------------------------------------------------------------------------------------------------------------- Tabelle
hdr("K1: Tabelle aller von beta_sym abhaengigen Groessen (Quelle der Liste: k358_empfindlichkeit.py Q, k525 Abschnitt 2, Register v5.11.0)")
S13_H9 = mp.mpf("0.02215")   # H9 (k358, 'NuFIT 6.0'); Register-Zeile H9 nennt +-0,00018
S13_ALT = mp.mpf("0.02248")  # NuFIT 6.1 Bestwert (k358, k525 S13_PIN)
deg = lambda x: x * 180 / mp.pi
GT = mp.log(2) / (mp.pi * mp.sqrt(3))
spec = importlib.util.spec_from_file_location("k525_modell", REPO / "notes/research/abhaengigkeiten_modellgroessen_k525/k525_modell.py")
k525 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k525)
P0 = dict(k525.P0)


def h102(b):
    p = dict(P0); p["beta"] = float(b)
    return mp.mpf(k525.h102(p))


Q = [
    ("beta_sym", lambda b: b, "OP2 Versatz, r66"),
    ("Omega_m = beta^2 (H96) = |U_e2|^2", lambda b: b * b, "H96, H9, H112"),
    ("Omega_Lambda = 1 - beta^2", lambda b: 1 - b * b, "r05"),
    ("Omega_Lambda/Omega_m", lambda b: (1 - b * b) / (b * b), "r05"),
    ("gamma_L = cot theta_W", gl, "H15, r61"),
    ("1/gamma_L", lambda b: 1 / gl(b), "r66"),
    ("gamma_L^2", lambda b: gl(b) ** 2, "Frame-Potenzen"),
    ("gamma_L^3", lambda b: gl(b) ** 3, "Frame-Potenzen"),
    ("gamma_L^5 (Vakuumquotient)", lambda b: gl(b) ** 5, "H159, r69.3"),
    ("gamma_L^(-3/2) (Photon-Planck)", lambda b: gl(b) ** mp.mpf("-1.5"), "r63 alt"),
    ("epsilon = artanh beta (Maske H45)", mp.atanh, "H45, H46, H134"),
    ("2 eta = 2 artanh beta", lambda b: 2 * mp.atanh(b), "r63"),
    ("tanh 2 eta", lambda b: mp.tanh(2 * mp.atanh(b)), "r63"),
    ("coth 2 eta (Spiegel-Boden)", lambda b: 1 / mp.tanh(2 * mp.atanh(b)), "r63.4"),
    ("1/beta (Tachyon)", lambda b: 1 / b, "r24.2"),
    ("theta_H = 2 asin beta [Grad]", lambda b: deg(2 * mp.asin(b)), "r61, r66"),
    ("pi - theta_H [Grad]", lambda b: 180 - deg(2 * mp.asin(b)), "H164"),
    ("2 alpha = 2 arctan beta [Grad]", lambda b: 2 * deg(mp.atan(b)), "r66"),
    ("Besetzung 1/(1+beta^2) (Portgewicht)", lambda b: 1 / (1 + b * b), "r66, H73"),
    ("Besetzung beta^2/(1+beta^2) (Portgewicht)", lambda b: b * b / (1 + b * b), "r66, H73"),
    ("(1+beta)/2", lambda b: (1 + b) / 2, "r66"),
    ("w = -beta^2/3 (H73)", lambda b: -b * b / 3, "H73"),
    ("tau*/delta = beta/(1+beta) (H81)", lambda b: b / (1 + b), "H81"),
    ("HC-Winkel arctan(beta^2) [Grad]", lambda b: deg(mp.atan(b * b)), "k297, k298"),
    ("K = (1+beta^4)/3", lambda b: (1 + b ** 4) / 3, "r63, H155"),
    ("kappa = (gamma_L + 1/gamma_L)/2", lambda b: (gl(b) + 1 / gl(b)) / 2, "r64.4"),
    ("2^(1-gamma_L) (H165)", lambda b: 2 ** (1 - gl(b)), "H165"),
    ("x = 2^(-gamma_L) (Zaehlregel-Basis, aus gamma_L(beta))", lambda b: 2 ** (-gl(b)), "r67"),
    ("Hopf-Luecke beta [%]", lambda b: (1 / mp.sqrt(3) / b - 1) * 100, "r61"),
    ("Hopf-Luecke gamma_L [%]", lambda b: (2 / gl(b) - 1) * 100, "r61"),
    ("sin^2 theta_W = 1/(1+gamma_L^2)", lambda b: 1 / (1 + gl(b) ** 2), "H15"),
    ("H15 m_W [GeV]", mW, "H15 (Register 80,3615)"),
    ("H9 sin^2 theta_12 = beta^2/(1-s13), s13 = 0,02215", lambda b: b * b / (1 - S13_H9), "H9"),
    ("H9 sin^2 theta_12 mit s13 = 0,02248 (NuFIT 6.1)", lambda b: b * b / (1 - S13_ALT), "H9 Variante"),
    ("H112 sin^2 th12 cos^2 th13 - Omega_m", lambda b: (b * b / (1 - S13_H9)) * (1 - S13_H9) - b * b, "H112 (Identitaet, = 0)"),
    ("gamma_M = gamma_L(beta) * gamma_T [bedingt, s.u.]", lambda b: gl(b) * GT, "H102, r67"),
    ("H102 m_tau [MeV] (k525.h102, gamma_M wie oben) [bedingt]", h102, "H102 (Register 1777,134)"),
]
print("Spalten: Wert (R) | Wert (A) | R - A | (R-A)/R.   [bedingt] = in (A) nicht festgelegt, siehe K5 / Abschnitt unten.")
for name, f, src in Q:
    vr, va = f(B_R), f(B_A)
    d = vr - va
    rel = d / vr if vr != 0 else mp.mpf(0)
    print(f"{name:62s} | {S(vr, 12):>16s} | {S(va, 12):>16s} | {mp.nstr(d, 5):>11s} | {mp.nstr(rel, 4):>10s} | {src}")
print("\nHinweis zum Registerdruck H9: Das Register druckt sin^2 theta_12 = 0,30862 +- 0,00018; die Formel beta^2/cos^2 theta_13 mit beta_R und s13 = 0,02215 gibt "
      + S(B_R ** 2 / (1 - S13_H9), 8) + " (r68.2: 'printed value contains the reference-value result 0.30868'); 0,30862 entspricht beta = 0,5493482 (k358 'alt7'): "
      + S(mp.mpf('0.5493482') ** 2 / (1 - S13_H9), 8) + ".")
print("Hinweis: gamma_M und H102 m_tau sind in (A) NICHT festgelegt: (A) gibt weder die Casimir-Zaehlung noch gamma_T/gamma_M vor. Die [bedingt]-Zeilen setzen "
      "gamma_M := gamma_L(beta) * ln2/(pi sqrt3) wie im Bestand (k525.gamma_M); das ist KEINE Folge der Kette (A).")

hdr("K1: Zeilen des Registers v5.11.0 ohne Abhaengigkeit von beta_sym (Abhaengigkeitskarte k525, Abschnitt 'Vier Bloecke')")
print("Abhaengig von beta_sym (k525 Abschnitt 'Kurz', Block 1): H9, H96, H112, H15, H102, H42/H46.  Nicht abhaengig: H227 (Neutrinomassen), H100 (R), Mischung")
print("(H176, K2-min, volles Modell, H207: getragen von phi, Polmassen, Setzungen), Koide-m_tau, H125/Full-delta, H105.")
print("Mischung: Eigenvektoren von N-hat haengen bei festem phi nicht von K ab (k525), und phi ist Messzahl; kein beta_sym in k525_modell.full_model/h176/h207/k2_pinned/h227/h100_A.")
print("Programmpruefung (grep im Quelltext von k525_modell): 'beta' kommt nur in rows() fuer H9, H96, H15, gamma_L/gamma_M und h102 vor:")
src = (REPO / "notes/research/abhaengigkeiten_modellgroessen_k525/k525_modell.py").read_text().splitlines()
for i, ln in enumerate(src, 1):
    if "beta" in ln.lower() and not ln.lstrip().startswith(("#", '"""')):
        print(f"   k525_modell.py:{i}: {ln.strip()[:150]}")
print("H105: Flaechenstufe 4 ln 2 l_P^2 haengt nicht von beta ab (k525: 'haengt nur an V1'; K5 unten).")
print("H42/H46 (Maske eps = artanh beta): Rasterrechnung k358b/k722c, Ausgabe siehe k722c_out.txt (falls vorhanden) und k358b_out.txt (beta_R, beta_alt7, 0,5493).")
print("   k358b_out.txt (Bestand): eps = artanh(0,5494056410): Variante A 168 Treffer, sin^2 theta_23 in [0,4908; 0,4975]; Variante B 1552 Treffer, [0,4908; 0,4975];")
print("   eps = artanh(0,5493482): 120/1104 Treffer, [0,4913; 0,4975]. Die Trefferzahl springt zwischen beta = 0,5493482 und beta_R (k525), das Fenster [0,49; 0,50] bleibt.")

# ------------------------------------------------------------------------------------------------------------- K2/K3/K4
hdr("K2/K3/K4: Trennung je Groesse")
print("Definition (Vorab): Trennung = Differenz / sqrt(sigma_Messung^2 + sigma_Modell^2).  Zusaetzlich 'korreliert': Differenz / sigma_Messung (Modellfehler als gemeinsamer")
print("Eingabefehler wirkt in R und A im Gleichschritt und kuerzt sich in der Differenz fast heraus).  Schwellen K3: 'trennt heute' ab 2 sigma, 'absehbar' ab 3 sigma mit veroeffentlichter Zielgenauigkeit.")

dmW = mWR - mWA
dOm = B_R ** 2 - B_A ** 2
dS12 = (B_R ** 2 - B_A ** 2) / (1 - S13_H9)
sig_mod_s12 = (B_R ** 2 / (1 - S13_H9) ** 2) * mp.mpf("0.00056")   # Fortpflanzung sigma(s13) = 0,00056 (k525 f13)
print(f"\nDifferenzen R - A: m_W {S(dmW * 1000, 8)} MeV; Omega_m {S(dOm, 8)}; sin^2 theta_12 (s13 = 0,02215) {S(dS12, 8)}; epsilon {S(mp.atanh(B_R) - mp.atanh(B_A), 8)}")
print(f"sigma_Modell: m_W {S(sR * 1000, 6)} MeV (aus m_Z); Omega_m 0 (Register sigma = 0; beta ohne Eingabefehler); sin^2 theta_12 {S(sig_mod_s12, 6)} (aus sigma(s13) = 0,00056; Register 0,00018)")

hdr("K4: noetige Messunsicherheit von m_W")
sm = sR  # Modellunsicherheit (m_Z)
for n in (2, 3):
    need0 = dmW / n
    print(f"{n} sigma ohne Modellunsicherheit: sigma_Messung <= Delta/{n} = {S(need0 * 1000, 8)} MeV")
    rad = need0 ** 2 - sm ** 2
    if rad > 0:
        print(f"{n} sigma mit Modellunsicherheit (sigma_Modell = {S(sm * 1000, 6)} MeV, unkorreliert wie im Vorab): sigma_Messung <= sqrt((Delta/{n})^2 - sigma_Modell^2) = {S(mp.sqrt(rad) * 1000, 8)} MeV")
    else:
        print(f"{n} sigma mit Modellunsicherheit (sigma_Modell = {S(sm * 1000, 6)} MeV): NICHT erreichbar, auch bei sigma_Messung = 0, weil Delta/{n} = {S(need0 * 1000, 6)} MeV < sigma_Modell;"
              f" noetig waere sigma(m_Z) <= {S(need0 / mWR * MZ * 1000, 6)} MeV (statt {S(SMZ * 1000, 4)} MeV) bei sigma_Messung = 0")
    # sigma_mZ-Anforderung, falls sigma_Messung vorgegeben: 0.5 * Delta/n
    half = need0 / mp.sqrt(2)
    print(f"   Aufteilung gleich (sigma_Messung = sigma_Modell): je {S(half * 1000, 8)} MeV -> sigma(m_Z) <= {S(half / mWR * MZ * 1000, 6)} MeV")
print(f"Korrelierte Lesart (m_Z gemeinsam): Modellfehler der Differenz = {S(dmW * SMZ / MZ * 1e6, 5)} keV, vernachlaessigbar; Bedingung nur sigma_Messung <= Delta/n (oben, 'ohne Modellunsicherheit').")
print("Die Modellunsicherheit wird von der Eingabe m_Z bestimmt (sigma(m_Z) = 2,0 MeV, k525: 22 ppm); gamma_L selbst traegt in beiden Lesarten keinen Fehler.")
print(f"Gesamtunsicherheit-Nachrechnung aus Eingaben: sigma_total = sqrt(sigma_Messung^2 + sigma_Modell^2): heute PDG 7,7 MeV -> {S(mp.sqrt(mp.mpf('7.7')**2 + (sm*1000)**2), 6)} MeV")

# ----------------------------------------------------------------------------------------------- Szenarien
hdr("K2/K3: Trennung je Groesse bei heutiger und absehbarer Messunsicherheit  (Werte: k722_messstand.md; [web] = 2026-12-06 gelesen, [Bestand] = ungeprueft)")
def sep(delta, s_meas, s_mod):
    tot = mp.sqrt(s_meas ** 2 + s_mod ** 2)
    return delta / tot, delta / s_meas

def show(label, delta, s_meas, s_mod, unit=1.0, fmt=8):
    z1, z2 = sep(delta, s_meas, s_mod)
    flag = "trennt (>=3)" if z1 >= 3 else ("trennt (>=2)" if z1 >= 2 else "trennt nicht (<2)")
    print(f"  {label:78s} sigma_Mess {S(s_meas * unit, 5):>9s} sigma_Mod {S(s_mod * unit, 4):>8s} | z (Vorab, quadr.) {S(z1, 4):>8s} | z (korreliert) {S(z2, 4):>8s} | {flag}")

print("\nm_W  (Differenz %s MeV; Einheit MeV)" % S(dmW * 1000, 6))
mWsc = [
    ("heute: PDG 2026 Weltmittel (ohne CDF) 7,7 MeV [web]", mp.mpf("7.7e-3"), sm),
    ("heute: ATLAS 2024 (reanalyse) 15,9 MeV [web: PDG 2026 Review]", mp.mpf("15.9e-3"), sm),
    ("heute: CMS 2024 9,9 MeV [web: PDG 2026 Review]", mp.mpf("9.9e-3"), sm),
    ("absehbar: LHC-Mittel Ziel 5 MeV (HL-LHC-Ultimate, Snowmass-Folien) [web, nur Folie, nicht Kollaborationsprojektion]", mp.mpf("5e-3"), sm),
    ("absehbar: ILC-250 sqrt(0,5^2+2,4^2) = 2,45 MeV, sigma(m_Z)=0,73 MeV [web: arXiv 2209.03472 Tab. 4]", mp.sqrt(mp.mpf("0.5") ** 2 + mp.mpf("2.4") ** 2) * mp.mpf("1e-3"), mWR * mp.sqrt(mp.mpf("0.7") ** 2 + mp.mpf("0.2") ** 2) * mp.mpf("1e-3") / MZ),
    ("absehbar: CEPC sqrt(0,35^2+0,3^2) = 0,46 MeV, sigma(m_Z)=0,10 MeV [web: arXiv 2209.03472 Tab. 4]", mp.sqrt(mp.mpf("0.35") ** 2 + mp.mpf("0.3") ** 2) * mp.mpf("1e-3"), mWR * mp.mpf("0.1e-3") / MZ),
    ("absehbar: FCC-ee sqrt(0,25^2+0,3^2) = 0,39 MeV, sigma(m_Z)=0,10 MeV [web: arXiv 2209.03472 Tab. 4]", mp.sqrt(mp.mpf("0.25") ** 2 + mp.mpf("0.3") ** 2) * mp.mpf("1e-3"), mWR * mp.mpf("0.1e-3") / MZ),
]
for lab, s, smod in mWsc:
    show(lab, dmW, s, smod, unit=1000)

print("\nOmega_m  (Differenz %s)" % S(dOm, 6))
Omsc = [
    ("heute: DESI DR2 BAO allein, flaches LCDM 0,2975 +- 0,0086 [web: arXiv 2503.14738 Gl. 17]", mp.mpf("0.0086")),
    ("heute: DESI DR2 + CMB 0,3027 +- 0,0036 [web: arXiv 2503.14738 Gl. 21]", mp.mpf("0.0036")),
    ("heute: CMB 0,3169 +- 0,0065 [web: arXiv 2503.14738 Tab. V, 'CMB']", mp.mpf("0.0065")),
    ("heute: Planck 2018 0,315 +- 0,007 [Bestand, k358; ungeprueft]", mp.mpf("0.007")),
]
for lab, s in Omsc:
    show(lab, dOm, s, mp.mpf(0))
print("  absehbar: keine Zielgenauigkeit fuer Omega_m (DESI final, Euclid) verifiziert -> nur noetige sigma (unten).")

print("\nsin^2 theta_12 (H9; Differenz %s)" % S(dS12, 6))
t12sc = [
    ("heute: JUNO 59 Tage 0,3092 +- 0,0087 [web: arXiv 2511.14593 Abstract]", mp.mpf("0.0087")),
    ("heute: JUNO 2026 0,3036 +- 0,0064 [Bestand k358/k525, ungeprueft; Neutrino-2026-Update nicht verifiziert]", mp.mpf("0.0064")),
    ("heute: NuFIT 6.1 0,3088 +- 0,0067 [Bestand k358; Bestwert [web: arXiv 2608.18812 Tab. 1], Fehler ungeprueft]", mp.mpf("0.0067")),
    ("absehbar: JUNO 6 Jahre, Ziel < 0,5 % (~0,0015 bei 0,307) [web: arXiv 2204.13249 Abstract]", mp.mpf("0.005") * mp.mpf("0.307")),
    ("absehbar: JUNO 'few-permille' (3 Promille, ~0,0009) [web: arXiv 2609.18799, nur als Entwurfsziel zitiert]", mp.mpf("0.003") * mp.mpf("0.307")),
]
for lab, s in t12sc:
    show(lab, dS12, s, sig_mod_s12)

print("\nNoetige Messunsicherheit je Groesse (Differenz / n, ohne Modellunsicherheit; 'mit' nur wo sigma_Modell < Differenz/n):")
for nm, d, smod in (("m_W [MeV]", dmW * 1000, sm * 1000), ("Omega_m", dOm, mp.mpf(0)), ("sin^2 theta_12", dS12, sig_mod_s12)):
    for n in (2, 3):
        a = d / n
        b = mp.sqrt(a ** 2 - smod ** 2) if a > smod else None
        print(f"  {nm:16s} {n} sigma: ohne Modellfehler sigma <= {S(a, 6)}; mit Modellfehler {S(smod, 5)}: " + (f"sigma <= {S(b, 6)}" if b is not None else "nicht erreichbar"))
print("  relative Genauigkeit fuer 3 sigma: m_W %s ; Omega_m %s ; sin^2 theta_12 %s" % (
    mp.nstr(dmW / 3 / mWR, 3), mp.nstr(dOm / 3 / B_R ** 2, 3), mp.nstr(dS12 / 3 / (B_R ** 2 / (1 - S13_H9)), 3)))

# ------------------------------------------------------------------------------------------------------------- K5
hdr("K5: Definitionen und was (A) an denselben Stellen ergibt (nur ablesen/rechnen, nichts setzen)")
print(f"gamma_T = ln2/(pi sqrt3) = {S(GT, 12)}; Probe T-Zaehlung 2 exp(-2 pi gamma_T sqrt(3)/2) = {S(2 * mp.exp(-2 * mp.pi * GT * mp.sqrt(3) / 2), 15)} (muss 1 sein)")
print(f"gamma_M = gamma_L * gamma_T = {S(GL_R * GT, 12)} (Register gamma_M = gamma_BI = 0,2375330)")
print(f"Flaechenquant T: Delta A = 8 pi gamma_T a(1/2), a(1/2) = sqrt(3)/2: {S(8 * mp.pi * GT * mp.sqrt(3) / 2, 15)} = 4 ln 2 = {S(4 * mp.log(2), 15)}  (haengt nur an Gewicht 2 und j = 1/2; nicht an beta, nicht an gamma_L)")
print(f"Flaechenquant M (kleinster Schritt): 8 pi gamma_M a(1/2) = {S(8 * mp.pi * GL_R * GT * mp.sqrt(3) / 2, 12)} = gamma_L * 4 ln 2 (op1_readout_frequency_2026_11_17/README.md)")
print(f"Linien omega_n = n (ln 2/(2 pi)) kappa: ln2/(2 pi) = {S(mp.log(2) / (2 * mp.pi), 12)} = alpha/(8 pi), alpha = 4 ln 2; gleiches ln 2: aus 2 e^(-2 pi gamma_T a(1/2)) = 1.")
print("Wirksamer Faktor zwischen aufeinanderfolgenden Graden in (R): x_R^(a_(k+1) - a_k), a_k = c_k:")
for k in range(1, 7):
    fac = x_R ** (c(k + 1) - c(k))
    print(f"   k={k}->{k + 1}: {S(fac, 10)} ; Faktor - 1/3 = {mp.nstr(fac - mp.mpf(1) / 3, 5)}")
print(f"   k->oo: x_R^(1/sqrt3) = {S(x_R ** (1 / mp.sqrt(3)), 12)} (nicht 1/3)")
print("\n(A): Faktor je Stufe q = 1/3 (e^(-2 eta), eta = 1/2 ln 3), Gewicht 2, Summe 2 Sum 3^(-k) = 1 (H487 K1a).")
print("   (A) laesst offen: Flaechenspektrum (Casimir ersetzt durch Rate k eta, H486), gamma_L, gamma_M, gamma_T, Basis der Zaehlung.")
print("Kontrollen, die NICHT 1/2 ln 3 ergeben muessen:")
g_log = mp.log(3) / mp.log(2)
b_log = mp.sqrt((g_log - 1) / (g_log + 1))
print(f"   (K5-a) gamma_L := -log2 x mit x = 1/3: gamma = log2 3 = {S(g_log, 12)};  beta = sqrt((gamma-1)/(gamma+1)) = {S(b_log, 12)};  1/2 ln 3 = {S(B_A, 12)}; Differenz {mp.nstr(b_log - B_A, 5)}  -> NICHT gleich")
print(f"          zugehoeriges m_W = {S(mW(b_log), 8)} GeV (liegt weit ausserhalb des Fensters); gamma_L(beta_A) = {S(gl(B_A), 8)} != log2 3 = {S(g_log, 8)}: die zwei Lesarten von gamma_L fallen in (A) nicht zusammen")
print(f"   (K5-b) umgekehrt: gamma_L(beta_A) = (1+beta^2)/(1-beta^2) = {S(gl(B_A), 12)} -> x = 2^(-gamma_L) = {S(2 ** (-gl(B_A)), 12)} (statt 1/3 = {S(mp.mpf(1) / 3, 12)})")
print(f"   (K5-c) lineares Spektrum in M und T (op1_readout_frequency README): M: Sum 2 x^n = 1 -> x = 1/3, gamma_M = ln3/pi = {S(mp.log(3) / mp.pi, 12)}, Quant 4 ln 3 = {S(4 * mp.log(3), 12)};"
      f" T: gamma_T = ln2/pi; Verhaeltnis gamma_M/gamma_T = log2 3 = {S(g_log, 12)} (= K5-a).")
print(f"   (K5-d) glatte Flaeche (k+1)/2 mit Gewicht 2 (r67.1, H355): gamma_L = 2, beta = 1/sqrt3 = {S(1 / mp.sqrt(3), 12)} (Hopf); m_W = {S(mW(1 / mp.sqrt(3)), 8)} GeV")
for N in (1, 2, 3):
    print(f"   Gewicht N = {N} bei q = 1/3: Summe = {S(mp.nsum(lambda k: N * mp.mpf(3) ** (-k), [1, mp.inf]), 12)}  (nur N = 2 gibt 1; T hat nur j = 1/2: Ein-Term-Zaehlung 2 q = {S(2 * mp.mpf(1) / 3, 6)} != 1)")
print(f"   T-Zaehlung mit Ein-Term und Gewicht 2 (Register): q_T = exp(-2 pi gamma_T a(1/2)) = 1/2 ; bei Gewicht 3 waere q = 1/3 und Quant 4 ln 3 -- in (A) NICHT festgelegt.")
print("Bedingte Zahlen (nur wenn gamma_T = ln2/(pi sqrt3) und gamma_M = gamma_L gamma_T aus dem Bestand beibehalten werden; das ist keine Folge von (A)):")
print(f"   gamma_M [bedingt, gamma_L = gamma_L(beta_A)] = {S(gl(B_A) * GT, 10)} (R: {S(GL_R * GT, 10)}); H102 m_tau [bedingt] = {S(h102(B_A), 10)} MeV (R: {S(h102(B_R), 10)} MeV)")

print("\nEnde k722.")
