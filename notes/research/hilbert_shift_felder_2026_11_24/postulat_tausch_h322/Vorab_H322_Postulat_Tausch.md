# Vorab-Notiz H322 (k550): „t = it“ als Postulat der Alternativlesart: Was folgt, wenn man es für das ganze Feld ernst nimmt?

Stand 01.12.2026, vor der Rechnung. **Überwiegend nicht blind** (siehe unten). Anlass, Autor 01.12.2026, 12:50 MEZ: „probiere alles“
(zur Weggabel aus H318: Strang anhalten / „t = it“ als Postulat festhalten / lichtartige Mode). Bezug: OP1, Koide, OP3-Umfeld.
Nummern: H322 und k550 nach Absprache mit dem parallelen Thread (H319 bis H321 und k543 bis k549 liegen dort); gegen `main` geprüft.

## Frage
H317/H318: Der Tausch der zwei Achsen (1 ↔ Einheit) legt am Kern 45° (K = ⅔) und am Wand-Erzeuger den Null-Fluss fest; die Feldgleichung
liefert weder die lichtartige Mode noch den Faktor i zwischen Polarisation und Kern. Hier wird der Tausch als **Postulat** genommen und so
weit wie möglich durchgezogen: Gibt es ihn als Abbildung der ganzen Algebra 𝕊, was lässt sie fest, und passt das zu den Daten?

## Vorwissen geprüft
- **H247:** S(θ) = exp(θG), G = −½L(e₈) − R(e₈); Kern-Ladung 3/2, Richtungen ½; S(π/3) ist im Kern eine Vierteldrehung; −S(2π/3) und S(4π/3)
  sind Automorphismen. Starre Familie: K = ⅔ genau bei δ = π/12; Bäume bei Kernwinkel 45° (Im) und 90° (Re). Daten: Kern bei 45° fest,
  Richtung bei δ = π/12 − φ bzw. π/6 − φ.
- **H290 A4:** Konjugation C (z ↦ z̄, w ↦ w̄) und die Phase e^(2πi/3) auf ℂ⁷ sind Automorphismen (S₃); keine andere Phase e^(2πi/n), n ≤ 12.
- **H293/H295:** Kantenströme: Darstellung genau bei δ = π/12 + nπ/6. **H245:** Bäume, kleinste Wurzel 0 am Im-Baum.
- **H170:** −i an der Form = Achteldrehung am Feld, führt den neutralen in den geladenen Term. **H273:** gemeinsamer Versatz φ = Setzung.
- **H308:** Register trennt β = ½ ln 3 und Zählpostulat nicht (Δχ² = +0,43). **H317–H319:** siehe dort; H319 Teil E (Mode mit Faktor i).
- φ ist Messzahl und ruht (H279, H290 bis H294). Diese Notiz sucht **keinen** Wert für φ.

## Fassung des Postulats
Tausch am Kern: z₀ + z₁e₈ ↦ z₁ + z₀e₈, also z ↦ i·z̄ (Spiegelung an der 45°-Linie). Fortsetzung auf 𝕊 mit den Mitteln des Bestands:
**X_T = S(π/3)∘C** (bis aufs Vorzeichen), denn C gibt z ↦ z̄ und S(θ) dreht den Kern um −3θ/2. Allgemein X(θ) = S(θ)∘C, dazu die Phase
ψ = e^(2πi/3) auf den Richtungen. Postulat (T): Das Feld ist bis aufs Vorzeichen fest unter einem solchen Tausch mit Kern-Spiegelung an 45°.

## Rechnung (k550 Python in 𝕊, k550b Wolfram exakt)
- **Teil A (Struktur).** C ist Automorphismus; X(θ)² = 1; C·S(θ)·C = S(−θ); C·G·C = −G. Wirkung auf die Feldgleichung:
  X(θ₀)·D_θ·X(θ₀)⁻¹ = D_(θ₀−θ) mit x₈ ↦ −x₈ (Rest ≤ 10⁻¹²). Welche θ₀ spiegeln den Kern an ±45°?
- **Teil B (feste Felder).** Für alle Tausche X(θ₀)·ψ^k, die den Kern an +45° oder −45° spiegeln: Menge der festen Felder der Form
  F = z + u_δ(p) (bis aufs Vorzeichen): Kernwinkel und δ. Dazu K, die drei Wurzeln a_k, m_e/m_τ und m_μ/m_τ an den festen Punkten gegen die
  Messwerte; Abstand des Datenpunkts δ = π/12 − φ vom nächsten festen Punkt.
- **Teil C (Wand).** Für die unter X_T feste Gleichung D_(π/6): X_T·M(a, b)·X_T⁻¹ für den Tiefen-Erzeuger aus H318 (mit x₈ ↦ −x₈). Erzwingt
  die Symmetrie |a| = |b|?
- **Teil D (Bruchmuster, Bericht).** Für eine vorab feste Liste: Kern der Daten; Feld am Im-Baum; Feld am Re-Baum; Datenfeld Im; Datenfeld Re;
  G; J = L(e₈)⁻¹R(e₈); Kompensator ½(1 + J); g = ½ + J; L(e₈) wird geprüft, ob X_T sie fest lässt, umkehrt oder keines von beiden.
- **Teil E (Zahlen der eingeschränkten Fassung, Bericht).** Nimmt man (T) nur für Kern und Wand-Erzeuger: K = ⅔ gegen Messwert; β = ½ ln 3,
  m_W, Ω_m = β² gegen das Register; Verweis auf H308 für die übrigen Zeilen.

## Entscheidungskriterien (fest)
- **K1 (A):** X_T ist eine Involution von 𝕊, spiegelt den Kern an 45° und führt die Familie D_θ in sich über. Dann gibt es den Tausch als
  Abbildung des Bestands.
- **K2 (B):** Der Datenpunkt (Kern 45°, δ = π/12 − φ für die geladenen Leptonen) ist fest unter einem der Tausche; gleichwertig: Die
  Massenverhältnisse am festen Punkt stimmen mit den gemessenen innerhalb von 1 % überein.
- **K3 (C):** Die Symmetrie erzwingt die lichtartige Mode (|a| = |b|).
- **Urteil:** *trägt*, wenn K1, K2 und K3 erfüllt sind. *Trägt teilweise*, wenn K1 und genau eines von K2, K3 erfüllt ist. *Widerlegt als
  Symmetrie des ganzen Feldes*, wenn höchstens K1 erfüllt ist: Dann lässt sich (T) nur eingeschränkt halten (Kern und Wand-Erzeuger je
  einzeln), und das sind zwei Setzungen unter einem Namen.
- **Was nicht zählt:** ein Wert für φ; andere Fortsetzungen des Tauschs als S(θ)C·ψ^k; Abgleich mit m_W. Register unverändert.

## Was vorab feststeht (nicht blind) und Erwartung
- Nicht blind (auf Papier): X(θ)C-Rechnung; Kern-Spiegelung an 45° für θ₀ = π/3 + 2πm/3; feste Richtungsphasen δ = π/12 + nπ/6 (dieselbe
  Menge wie H293); fester Punkt = Im-Baum mit m_e = 0; X_T·M·X_T⁻¹ = −M für alle (a, b), also keine Bedingung; X_T·G·X_T⁻¹ = −G.
- **Blind:** die Reste in 𝕊 (C als Automorphismus, Wirkung auf D_θ und M), die vollständige Liste der Tausche mit ihren festen Mengen,
  die Zahlen an den festen Punkten, Teil D außer G.
- Erwartung: K1 erfüllt, K2 und K3 nicht. Erwartetes Urteil: widerlegt als Symmetrie des ganzen Feldes; eingeschränkte Fassung bleibt.

## Folge
Die Ergebnis-Notiz hält die eingeschränkte Fassung des Postulats für die Alternativlesart fest (was folgt, was gebrochen ist, was gesetzt
bleibt). Das Register bleibt beim Zählpostulat; eine Aufnahme ins Register wäre eine eigene Entscheidung des Autors.
