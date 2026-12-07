# Ergebnis H534: Wahl des besten W_k an jeder Nullstelle von J

**07.12.2026.** Vorab-Notiz `Vorab_H534.md` (Commit 79e0cce), Skript `k766_wahl_bei_null_h534.py` mit Ausgabe `k766_out.txt`.
Wolfram-Gegenprobe `k766b_gegenprobe.wl` mit `k766b_out.txt`: ein Treffer, acht Wahlen, Taktzeiten auf 7 Stellen und J(8) = 0,0241667 gleich.

**Urteil: trägt (K1, K2, K3 erfüllt).**

## Kontrollen
- Saat 534: 126 Treffer. Ohne Takt Median t₀ 2,42, Anteil bis 8: 0.
- ΔJ-Formel wie in H532 (Abweichung 1e-15).
- Die Grenze von 500 Takten wurde nie erreicht.

## Hauptlauf (Regel R\*: an jeder Nullstelle von J das k ∈ {1, …, 15} mit größtem J nach W_k)
- A₈ = **1,000** und A₃₂ = **1,000**: alle 126 Läufe bleiben bis 32 positiv.
- Takte bis 32: Median 5, höchstens 14. Der letzte Takt liegt im Median bei t = 5,1, spätestens bei 11,7.
- A₈⁻ (nur k = 9 … 15) = 0,270 ≤ A₈/2.
- K1 (A₈ ≥ 0,80), K2 (A₃₂ ≥ 0,70) und K3 (A₈⁻ ≤ A₈/2) sind erfüllt.

## Nebenbefunde (in der Vorab-Notiz genannt, nicht im Urteil)
- **„Irgendeine helfende Drehung“:** An jeder Nullstelle wird zufällig ein k mit ΔJ > 0 gewählt (10 Wiederholungen). Ergebnis: A₈ = 1,000, A₃₂ = 1,000. **Es kommt nicht auf das beste k an, nur darauf, dass eine helfende Drehung gewählt wird.**
- **Nur k = 1 … 7:** A₈ = 0,262. Mit einer Hälfte allein fehlt oft die helfende Option.
- **Gewählte k:** untere Hälfte 443-mal, obere 180-mal. W₈ wird nie gewählt, weil τ = 0 ist und J sich dabei nicht ändert.
- **Zustand nach dem letzten Takt** (60 Läufe): J fällt danach nicht mehr auf null, das Minimum liegt im Median bei 0,0093 (kleinster Wert 0,0002). Gewichte bei t = 32 (Summe 2): oben 1,07, unten 0,54, Kern 0,49 (Mediane).
- **Saat 532** wiederholt: A₃₂ = 1,000.
- **T-Lesart** (C → −C): Mit Saat 534 erfüllt kein Start J, H, ä > 0 bei t = ½. Es gibt also keine Treffer und keine Aussage (wie H530: In T endet der Lauf vor dem Takt).

## Exakt dazu
An einer Nullstelle gilt Σ_oben |u_i|² = Σ_unten |u_i|² (τ-gewichtet). Ein Takt W_k hilft genau dann, wenn τ_k(|u₀|² − |u_k|²) > 0 ist. Es braucht also eine obere Sonde, die weniger trägt als e₀, oder eine untere, die mehr trägt. Mit beiden Hälften wählbar gibt es fast immer eine solche Sonde; mit einer Hälfte nur bei passender Lage.

## Einordnung
- **Hergeleitet:** die ΔJ-Formel und die Bedingung, wann ein Takt hilft.
- **Gesetzt:** die Regel, dass an jeder Nullstelle eine helfende Drehung durch die Zeit e₀ → e_k gewählt wird. Eine Taktlänge Δ wird nicht gebraucht, und Vorausschau auch nicht.
- **Nachträglich gefunden** (beide Punkte ohne Herleitung):
  - Nach endlich vielen Takten (Median 5) fällt J im Fenster bis 32 nicht mehr auf null.
  - Die Lesart „der Lauf findet eine Lage, in der der Pfeil von selbst hält“ ist ungeprüft.
- Gegenüber H531 entfallen das Raster und die Vorausschau. Gegenüber H533 (lokale Regeln am Raster, höchstens 37 %) zeigt sich: Entscheidend ist der Zeitpunkt (die Nullstelle), nicht die Güte der Wahl.
- J bleibt beschränkt, OP5 bleibt offen, und es folgt kein Wert für Λ. „Die Natur wählt so“ ist Lesart.

## Frame
Rechen-Frame M (Sonden-Lauf), kein Transport. Kein Datenvergleich.

## Seed-Liste
Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).
