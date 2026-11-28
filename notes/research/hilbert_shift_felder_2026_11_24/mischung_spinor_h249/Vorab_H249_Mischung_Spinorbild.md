# Vorab H249 (k466): Ordnet das Spinorbild (H247) die Bausteine der Lepton-Mischung?

**Datum:** 2026-11-28, vor der Rechnung committet. **Anlass:** Marc wählte nach H247 „Mischung im Spinorbild (H249)“: prüfen, ob der halbe Winkel
den TM1-Baum, die feste Spalte v₀, die θ₁₃-Richtung K₂ und die negative Neutrino-Wurzel ordnet. Nummer H249/k466 laut Fragenliste für diesen Thread
reserviert; θ₁₂ als eigene Frage gehört dem OP4-Strang (H246/H248), hier nur als Folge des Spinorbilds.

## Vorwissen geprüft
- **H173/k368:** neutrale Form N̂ = [[1,b,c],[b,1,−b],[c,−b,1]], c = −√2 sin(δ_ν + π/6), b² = cos δ_ν(cos δ_ν − √3 sin δ_ν)/2; TM1 genau bei δ_ν = π/6
  (b = 0). Ein-Feld-Form und Brannen-Spektrum gesetzt.
- **H205/k415:** v₀ = (1,0,1)/√2 Eigenvektor von N̂ für jedes b, c (Eigenwert 1 + c). **H206/k416:** K₂ eindeutige massenerhaltende θ₁₃-Richtung.
  **H207/k417:** Stärke κ = tan x mit x = x_lepton gibt θ₁₃ −1,5σ, θ₂₃ +1,4σ, |sin δ| ≈ 1 (null Parameter); θ₁₂ +2,5σ.
- **H213:** Versatz-Abstand Neutrino/Lepton 1,78σ. **H227/k441:** Massen NO, m_ββ 1,29–4,00 meV (Majorana-Phasen frei), 3,49 meV mit der
  Brannen-Vorzeichenlage (Lesart, δ_CP nicht berücksichtigt).
- **H243/H244/H245:** θ₁₃-Richtungen rein ℤ₃-geladen, „zwei Kopien gegenphasig“, ℤ₂-ungerade; Baum und v₀ (2/3, 1/6, 1/6); Zweig aus √m ≥ 0 (Im) und
  N̂ reell (Re).
- **H246/k463, k463c:** In G_anti = span{K₂, e₂} (rein ℤ₃-geladen, antisymmetrisch) trifft e = cos a·K₂ + sin a·e₂ den Datenwert sin²θ₁₂ bei
  a = −29,47°; Raster bei a = −30°: 0,30330 (−0,05σ), θ₂₃ 0,494, sin δ 0,979 (κ dort an θ₁₃ gepinnt). **Dieser Wert ist damit vorab bekannt.**
- **H247/k464:** S(θ) = exp(θG), G = −½L(e₈) − R(e₈); Feld-Richtung trägt δ = θ/2, Kern 3δ; Kopien-Überlapp o_k = cos(δ + 2πk/3); S(2π) = −1;
  S(2π/3) erzeugt ℤ₆, auf Wurzelvektoren a → −P·a (Kern mitgedreht) bzw. r → 2 − r (Kern fest).

## Vor der Rechnung von Hand festgestellt (nicht blind, wird nur exakt bestätigt)
- N1: c = √2·o₁ und b² = −o₀·o₂ = ¾ − o₁² mit o_k = cos(δ_ν + 2πk/3). Der Eigenwert von v₀ ist 1 + c = r₁, also die Wurzel mit Index 1; bei
  δ_ν = π/6 − x ist das die negative Wurzel (ν₁, H99). **Die TM1-Spalte v₀ ist der Zustand der negativen Wurzel.**
- N2: TM1 (b = 0) ⇔ o₂ = 0 ⇔ die Feldrichtung steht senkrecht auf Kopie 2. Bei δ_ν = π/6 − x ist o₂ = −sin x: **der Versatz x ist der Überlapp mit der
  senkrechten Kopie**, und θ₁₃ ∝ b ∝ √x.
- N3: Gültigkeitsbögen in θ = 2δ: Re-Sektor θ ∈ [0, π/3] (von Kopie zu Kopie), Im-Sektor θ ∈ [0, π/6] (Kopie bis Leck-Maximum). Re-Baum auf einer
  Kopie, Im-Baum auf dem Leck-Maximum; Differenz θ_ν − θ_e = π/6, unabhängig von φ.
- N4: S(2π) dreht alle Wurzeln zugleich um (r → −r); relative Vorzeichen bleiben. Erwartung: Das Spinorbild legt die Majorana-Lesart (η₁ = −1 oder +1)
  nicht fest.

## Tests und Kriterien
**Teil A (nicht blind, exakt):** N1–N3 symbolisch (Wolfram) und numerisch (Python). Kriterium: Reste 0.

**Teil B (blind): Wirkung von T auf G_anti.** Berechne die Konjugation X ↦ T X Tᵀ eingeschränkt auf G_anti (Frobenius-Metrik, Basis (K₂, e₂) wie
k463c). Kriterium B1: Drehung um genau ±120° (Rest < 10⁻¹²). Dann bilden die ℤ₆-Bilder von K₂ (mit −1) die Winkel 0°, ±60°, ±120°, 180°, und a = ±30°
sind die Halbschritte („senkrecht auf einem ℤ₃-Bild von K₂“). B2 (Bericht): Lage von a = −29,47° relativ zu den Halbschritten.

**Teil C (Spinor-Kandidat für θ₁₂; Wert nicht blind, Vorzeichen gesetzt):** Lesart „Re-Objekte stehen einen Halbschritt neben ihrer Kopie“: Die
Re-Baum-Feldrichtung steht bei δ = π/6, also 30° neben Kopie 0 und senkrecht auf Kopie 2 (N2). Übertragen auf G_anti: a = ±30°. **Das Vorzeichen kann ich
vorab nicht aus dem Spinorbild herleiten (keine kanonische Orientierungsabbildung zwischen Halbwinkel-Raum und G_anti); es wird aus den Daten gesetzt
(1 Bit, a = −30°).** Rechnung des vollen Modells bei a = −π/6 mit (i) κ an θ₁₃ gepinnt wie H246 und (ii) null Parametern κ so normiert, dass bei a = 0
die H207-Stärke tan x_lepton entsteht. Kriterium C: sin²θ₁₂ innerhalb 1σ, θ₁₃ innerhalb 2σ, θ₂₃ innerhalb 2σ, |sin δ| > 0,9.
Look-elsewhere: Anteil des a-Kreises im 1σ-Fenster um die sechs Halbschritte (Zufallskontrolle mit gleichverteiltem a).

**Teil D (blind in der Zahl): Majorana-Struktur und m_ββ.** Im Modell aus C (ii) die volle komplexe PMNS-Matrix, J, δ_CP und die Majorana-Phasen; m_ββ mit
den Massen aus H227 (NO, μ_ν aus Δm²₃₁) für zwei Lesarten: M_ν = μ²N̂² (η = +,+,+) und M_ν = μ²N̂|N̂| (η = Vorzeichen der Wurzeln). Kriterium D1: Das
Spinorbild legt die Lesart fest, wenn genau eine der beiden unter S(2π) und dem ℤ₆-Element invariant ist. Erwartung N4: beide invariant, also nicht
festgelegt. D2 (Bericht): beide m_ββ-Werte als Vorhersage-Kandidaten.

**Teil E (nicht blind): Stärke als Halbwinkel.** θ₁₃ im H207-Modell mit κ = tan(nφ) für n = 1 (Feld), 2 (Operator), 3 (Kern). Kriterium: nur n = 1
innerhalb 3σ. Für n = 1 ist der Wert aus H207 bekannt (−1,5σ).

**Gesamturteil:** trägt = A erfüllt **und** das Spinorbild legt ohne Dateneingabe entweder die Majorana-Lesart (D1) oder Lage und Vorzeichen der
θ₁₂-Richtung (C ohne gesetztes Bit) fest; trägt teilweise = A erfüllt, aber weder D1 noch C vorzeichenfrei; widerlegt = A nicht erfüllt.
Erwartung vorab: trägt teilweise.

## Werkzeuge
Python `k466_test_h249.py` → `k466_out.txt` (Maschinerie k370/k371/k463 unverändert eingebunden); Wolfram `k466b_gegenprobe.wl` → `k466b_out.txt`
(A symbolisch, B exakt mit der Ladungsbasis, D-Zahlen unabhängig nachgerechnet). Qiskit und HDL-Vergleich nicht einschlägig.

## Gesetzt
Alles aus H173, H205–H207, H227, H246, H247 (Ein-Feld-Form, Brannen-Spektrum, Zirkulantenbild, Ladungsbasis, Massenschema, i ↦ e₈, Feld in 𝕊). Das
Vorzeichen von a in C. Die Zuordnung „Re-Objekte ↔ G_anti“ ist eine Lesart. Kopien = Generationen bleibt ungezeigt; OP3/OP4 bleiben offen.
