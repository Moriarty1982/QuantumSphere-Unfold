# Vorab H273 (k490): Was passiert, wenn die Sektoren auseinanderdriften?

**Datum:** 2026-11-29, vor der Rechnung festgeschrieben. **Anlass:** Frage des Autors (29.11.2026, 10:49 MEZ, im Anschluss an H271):
„was passiert wenn die sektoren auseinanderdriften?“ **Lesart (gesetzt, dem Autor mitgeteilt):** Im-Sektor (geladene Leptonen; bisher
geladener Sektor) und Re-Sektor (Neutrinos; bisher neutraler Sektor) teilen sich bisher den Drehwinkel φ (H168). „Auseinanderdriften“
heißt: jeder Sektor bekommt seinen eigenen Winkel φ_Im, φ_Re, und der Abstand Δ = φ_Im − φ_Re ist nicht mehr festgehalten. Ergänzend die
H271-Lesart: die Rapidität zwischen den Stufen driftet. Nummern H273/k490 am 29.11.2026 gegen `origin/main` und die offenen Zweige
geprüft (H272/k489 belegt der Thread zum Vorzeichenbit). Mit Opus. Keine Companion-Runde. Der φ-Strang ruht; φ wird nicht angepasst.

## Vorwissen geprüft
- H168 (`delta_h168/`): gemeinsamer Versatz x = 0,0395773 für beide Sektoren (c = 0 → π/6, c = 1 → π/12).
- H213 (`versatz_spannung_h213/`): x_ν = 0,04336 ± 0,00213 (aus R allein) gegen x_ℓ = 0,0395746; Abstand 1,78σ, keine Spannung.
- H225 (`modulus_phi_h225/`): Modell V_Im = −cos 2(δ − π/4 − φ) + q cos 3δ, V_Re = cos 2(δ − φ) + q cos 3δ, q = −0,0852; Tausch
  V_Re(−δ; π/4 − φ) = V_Im(δ; φ); gemeinsames Minimum π/8, dort gleiches Spektrum in beiden Sektoren.
- H226 (`tauschbruch_phi_h226/`), H232 (`rueckwaerts_brecher_h232/`): x höchstens lokales Minimum; an jedem Gleichgewicht ist φ der
  Mittelwert der beiden Sektor-Versätze, dE/dφ = −4 cos(off_Im − off_Re) sin(off_Im + off_Re − 2φ).
- H228 (`asymptote_phi_h228/`): Gradientenfluss zu π/8; x ist kein natürlicher Zwischenstand.
- H231 (`expansion_uhr_h231/`): φ als heute rollendes Feld: d ln m_e/dφ = 51,5, Drift 2,7·10⁻¹⁰/Jahr gegen Atomuhr-Grenze ~10⁻¹⁶/Jahr; widerlegt.
- k449 (`innen_aussen_k449/`): nur der abstoßende (Phase-π-)Fall hält zwei Bereiche getrennt.
- H236 (`doppelzaehlung_h236/`), H227 (`massen_bilanz_h227/`): Σm_ν = 59,30 meV festgeschrieben (NO).
- H271 (`beta_lorentz_h271/`): β_sym ≈ artanh ½; m_W = m_Z γ_L/√(1+γ_L²), γ_L = (1+β²)/(1−β²).
- Eine Rechnung mit zwei getrennten Drehwinkeln habe ich im Repo nicht gefunden (Suche nach „phi_Im“, „phi_Re“, „Drift“, „auseinander“).

**Nicht blind (offen gesagt):** Wegen des Tauschs (H225) gilt e_Re(φ) = e_Im(π/4 − φ). Die getrennten Minima der beiden Sektoren sind
deshalb Spiegelbilder; das ist vor der Rechnung bekannt. Nicht bekannt sind ihre Lage, die Versätze dort und die Kraft am Datenpunkt.
Teil C ist Standardmathematik und nicht blind.

## Modell (gesetzt)
E(φ_Im, φ_Re) = e_Im(φ_Im) + e_Re(φ_Re), e_S(φ) = min_δ V_S(δ; φ), Modell und q = −0,0852 wie H225, r = 0, keine Kopplung zwischen den
Sektoren außer der bisherigen Setzung φ_Im = φ_Re. Versätze off_Im = π/12 − fold(δ_Im), off_Re = π/6 − fold(δ_Re) wie H232.
Datenpunkt: φ_Im mit off_Im = x_ℓ, φ_Re mit off_Re = x_ν. Massen über die Brannen-Form √m_k ∝ 1 + √2 cos(δ + 2πk/3) bei fester Skala je Sektor.

## Teil A: Dynamik (Test H273)
**Hypothese H273:** Die Bindung „gemeinsamer Versatz“ ist im Vakuumbild kein Gleichgewicht. Sobald φ_Im und φ_Re getrennt laufen dürfen,
treibt die Vakuumenergie die Sektoren auseinander.
- A1: Kräfte F_S = −e_S′(φ_S) am Datenpunkt, Kraft auf den Abstand F_Δ = (F_Im − F_Re)/2 und auf den Mittelwert F_Σ = F_Im + F_Re.
- A2: getrennte globale Minima φ_Im*, φ_Re*, Versätze dort, Abstand |off_Im − off_Re| an den Endpunkten, Spektren (m₁/m₃, m₂/m₃) beider Sektoren.
- A3: Hesse-Matrix von E in (Σ, Δ) an den Endpunkten (stabil, wenn beide Eigenwerte > 0).
- **Entscheid:** trägt, wenn |F_Δ| > 10⁻³ am Datenpunkt **und** der Endpunkt-Abstand |off_Im − off_Re| größer als heute (0,0038) ist;
  trägt teilweise, wenn nur eines gilt; widerlegt, wenn keines gilt (die Sektoren laufen dann zusammen oder bleiben).

## Teil B: Beobachtbare Folgen und Schranken (Bericht, Schranken gesetzt)
- B1: Empfindlichkeiten am Datenpunkt: d ln(m_e)/dφ_Im, d ln(m_μ/m_e)/dφ_Im; d ln R/dφ_Re (R = Δm²₂₁/Δm²₃₁), d ln Δm²₂₁/dφ_Re,
  d ln Σm_ν/dφ_Re (feste Skala), d ln Σm_ν/dφ_Re bei festem Δm²₃₁.
- B2: Schranken, als Größenordnung gesetzt: Atomuhren |d ln m_e/dt| < 10⁻¹⁶/Jahr (wie H231); Labor-Oszillation |d ln Δm²₂₁/dt| < 3,5·10⁻³/Jahr
  (KamLAND 2008 gegen heute, ~3 % in ~17 Jahren); Kosmologie Σm_ν(z ≈ 1100) < 0,072 eV gegen heute 59,3 meV, also
  |Δ ln Σm_ν| < ln(72/59,3) über 13,8·10⁹ Jahre (nur die Richtung „früher schwerer“).
- B3: erlaubte Raten |dφ_Im/dt| und |dφ_Re/dt|, ihr Verhältnis, und die Änderung des Abstands x_ν − x_ℓ in 10 Jahren, verglichen mit der
  JUNO-Genauigkeit σ(x_ν) ≈ 0,0006 (σ(R) etwa vierfach kleiner als heute, gesetzt).
- **Marke (kein Urteil):** „Re-Drift frei“, wenn die erlaubte Re-Rate mindestens 10⁶-mal größer ist als die Im-Rate.

## Teil C: Rapiditäts-Drift (H271-Lesart, Bericht, nicht blind)
β = artanh v, v = ½ heute. dβ/dv, d m_W/dv bei v = ½; Grenzfälle: γ_L → ∞ bei β → 1, also v → tanh 1; dort m_W → m_Z. Was v > tanh 1 hieße.
Keine Schranke für m_W/m_Z-Drift wird als Kriterium verwendet.

## Werkzeuge
Hauptrechnung Python `k490_test_h273.py` (Ausgabe `k490_out.txt`), unabhängige Gegenprobe Wolfram `k490b_gegenprobe.wl` (Ausgabe `k490b_out.txt`):
Minima mit FindMinimum/NMinimize, Kräfte und Empfindlichkeiten symbolisch, Grenzfall C symbolisch. Qiskit ist nicht einschlägig (keine Schaltung).
