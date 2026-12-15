# Vorab H606 (k879): Gibt der Bestand einen Grund für „Verstimmung = Frequenz“ (μ = |k|, λ = ½)?

Datum: 15.12.2026, vor der Rechnung festgeschrieben. Strang OP1 (Stelle), Folgetest aus H605.
Gewählt vom Autor auf der Karte nach H605 („Grund für Verstimmung = Frequenz“).

## Frage
H605: Der Rand der festen J_B-Strafe λ‖F − J_B F̄‖² folgt im Minimum über die Richtungen exakt sin θ* = 1/(4λ) = |k|/(2μ),
μ = 2λ. Der Baumwert π/6 (bzw. π/3 für C) heißt nur λ = ½, also Verstimmung μ gleich Frequenz |k|. Gibt der Bestand eine
Bedingung, die μ = |k| liefert, oder ist λ = ½ nur ein anderer Name für „Rand beim Baumwinkel“?

## Aufbau (wie k873–k878)
Feldzeit Z2: A = Ω (S0(θ, n̂) + pen(J_B, λ)) auf ℝ⁶⁴ (realifiziertes Paar F_k, F_{−k}), |k| = 1.
pen = λ RᵀR = 2λ·1 + antilineare Paarkopplung |g| = 2λ (H600). S0 hat die Eigenwerte ±|k| (je 32), Krein-Paar M/T (H599).

## Teil a (exakt, NICHT blind: Handrechnung steht vorher fest)
Gleichwertige Fassungen von λ = ½ prüfen:
- a1: Der ℂ-lineare Teil der Hesse-Form S0 + 2λ·1 hat die Eigenwerte ±|k| + 2λ; bei λ = ½ liegt der negative Zweig (T, H597)
  genau auf Energie 0 („T-Zweig ruht“). Prüfen in Python und Wolfram.
- a2: Auf den Achsen e₁…e₇ ist der Rand bei sin θ* = 1/(4λ) ein Nullpunkt der Frequenz (x = 0 doppelt im Faktor
  (x² + 1)² − 16λ² sin²θ): Bestimmen, ob dort Jordan-Blöcke (algebraische gegen geometrische Vielfachheit von 0) stehen.
- a3: In einem mitdrehenden Rahmen E − Ω_r·Q (H594, H599 d: μ·1 = Rate des Rahmens, gesetzt) entspricht die Strafe der Rate
  Ω_r = 2λ; λ = ½ heißt Ω_r = |k| (Rahmen dreht mit der Mode, ν = ω − Ω_r = 0). Nur Buchführung, keine Rechnung.

## Teil b (blind, Kandidaten mit eigener Rechnung)
- b1 (Energie-Schwelle): kleinste Strafe λ_PSD(θ, n̂), ab der die volle Hesse-Form S0 + pen positiv semidefinit ist
  (Energie nicht negativ, Lesart „positive Energie“ wie S6, hier auf Z2 übertragen). Raster: θ ∈ {0, π/12, π/6, π/4, π/3, π/2},
  20 Zufallsrichtungen (Saat 879) + e₁…e₈, λ bis 10 per Bisektion (∞, wenn bis 10 nicht PSD).
  b1 erfüllt, wenn λ_PSD = ½ für alle Richtungen bei mindestens einem Bestandswinkel θ ∈ {0, π/6} (|·| < 10⁻⁴).
- b2 (Gewicht von G): Strafe mit dem Betrag von G gewichtet, P_G = ‖ |G|^{1/2} (F − J_B F̄) ‖² mit Koeffizient 1
  (|G| = ½ auf den Richtungen, 3/2 auf dem Kern; H288, H556: Gewicht ½ von G). Rand θ* auf e₁…e₇ und 20 Zufallsrichtungen.
  b2 erfüllt, wenn das Minimum über Richtungen θ* = π/6 (|·| < 10⁻⁴π) und der Deckel bei θ = 0 bleibt (Jordan, alle Re < 10⁻⁶).
- b3 (Kontrolle): b1 und b2 mit |k| = 2 (Skalierung) und mit der C-Strafe (Rand π/2 − θ*).

## Teil c (Bestand)
Fundstelle (Datei, Zeile), die die Stärke einer Strafe/Verstimmung auf dem Feld in Einheiten der Frequenz festlegt
(Suche: „Verstimmung“, „chemisches Potential“, „Strafe“, „λ_H“, „μ = ω“, „Rate des Rahmens“ in notes/research, sources/research).
Erwartung nach H600 c2/H605: keine.

## Urteilsregel
- trägt: c (Bestandsstelle legt μ = |k| fest), Rechnung damit verträglich.
- trägt teilweise: nicht c, aber b1 oder b2 erfüllt (ein Mechanismus gibt λ = ½ exakt für alle Richtungen mit genau einer
  gesetzten Lesart, die nicht selbst „μ = |k|“ ist).
- nur umbenannt: weder b noch c; λ = ½ erscheint nur in den gleichwertigen Fassungen aus Teil a.
- widerlegt: weder b noch c, und die Fassungen aus a gelten nicht (Teil a fällt).
Erwartung (Handrechnung, nicht bindend): nur umbenannt.

## Seed-Liste
Könnte senken: keinen gezählten Eintrag direkt; „Kompensator als Strafe auf das Feld“ und ihre Stärke sind ungezählte Setzungen
(H600–H605). Ein Grund für λ = ½ machte den Rand π/6 zur Folgerung der Strafe. Erwartung: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Frame
Rechen-Frame: Feldzeit Z2 (D_θ mit äußerem ℂ, H599). Invariant: Spektrum von A, Rang der Hesse-Form. Keine Übertragung in M/T/P.

## Vorwissen geprüft
- H594 (k867): mitdrehender Rahmen E − Ω Q, Lesart-B-Mode nur relativ zur freien Rate, Jordan bei ν = 0 an der Bandkante.
- H597 (k870): J_B bildet bei θ = 0 +|k| auf −|k| ab, E₁ ≡ 0 unter F = J_B F̄.
- H599 (k872) Teil d: μ·1 als chemisches Potential (= Rate des mitdrehenden Rahmens, gesetzt), Deckel g* = μ; G-Drift verstimmt nur bei k₈ ≠ 0.
- H600 (k873): Strafe = Verstimmung 2λ + Paarkopplung 2λ, Deckel für jedes λ; Bestand straft nur 𝓗_C (λ_H, H387), c2.
- H601 (k874): Mittelfeld gibt m = 2gr² aus der Stationarität, ohne Bezug zur Frequenz; Radialmode instabil.
- H604/H605 (k877/k878): Band, sin θ* = 1/(4λ), λ = ½ ⇔ μ = |k|, keine Bestandsstelle für λ.
- H288/H556: Gewicht ½ von G (Kandidat b2). S6 (Seed-Liste): positive Frequenz bezüglich Z1 (Kandidat b1 überträgt die Lesart).
