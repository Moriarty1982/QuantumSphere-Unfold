# Vorab H605 (k878): Hängen die Ränder des stabilen Bands der Strafe von λ ab?

Datum: 15.12.2026, vor der Rechnung festgeschrieben. Strang OP1 (Stelle), Folgetest aus H604 (nachträglicher Hinweis).
Gewählt vom Autor auf der Karte nach H604 („λ-Abhängigkeit der Bandränder“).

## Frage
H604 fand nachträglich: bei λ = ½ ist die feste J_B-Strafe für θ/π ∈ [−⅙, ⅙] stabil, die C-Strafe für [⅓, ⅔]
(C16 = −J_B(π/2), also dasselbe Band um π/2 verschoben); die Ränder lagen auf den Baumwerten π/6 bzw. π/3
(Minimum über 3 Richtungen, Gitter 2400). Ist der Rand θ*(λ, n̂) strukturell π/6 (für jedes λ und jede Richtung n̂),
oder hängt er von λ und n̂ ab?

## Aufbau (wie k873/k875/k877)
Feldzeit Z2: A(θ, n̂, λ) = Ω (S0(θ, n̂) + pen(J_B, λ)), realifiziertes Paar F_k, F_{−k} auf ℝ⁶⁴, |k| = 1.
Stabil heißt max Re Spec A < 10⁻⁶. Rand θ*(λ, n̂) = kleinstes θ > 0, ab dem instabil (Bisektion bis 10⁻⁶π,
Vorabtastung 600 Punkte in [0, π/2]). C-Strafe: Rand π/2 − θ* (Kontrolle an 3 Punkten).
Raster: λ ∈ {0,1; 0,25; 0,5; 0,75; 1; 1,5; 2; 4}, 20 zufällige Richtungen (Saat 878), dazu die Achsen e_1…e_7, e_8.
Da Strafe und Frequenz linear skalieren, hängt θ* nur von λ/|k| ab (Kontrolle: |k| = 2, λ = 1 gegen |k| = 1, λ = ½).
Gegenprobe Wolfram (MCP): Rand für 2 Richtungen bei λ = ½ und λ = 1 (Eigenwerte bei θ* ± 10⁻³π).

## Kriterien
- a: θ*(λ, n̂) für alle Rasterpunkte berechnet, Wolfram bestätigt die Stichproben (Abweichung < 10⁻³π).
- b: θ* = π/6 für alle λ und alle Richtungen (|θ* − π/6| < 10⁻³π).
- c: Es gibt genau ein λ*, bei dem θ* = π/6 für alle Richtungen gilt, und eine Bestandsstelle legt λ* fest
  (z. B. Verstimmung = Frequenz, μ = 2λ = |k|); Fundstelle mit Datei und Zeile.
- d: Bei λ = ½ ist das Minimum über Richtungen exakt π/6 (|·| < 10⁻⁴π) — Prüfung des H604-Befunds.

## Urteilsregel
- trägt: b.
- trägt teilweise: nicht b, aber c.
- nur umbenannt: π/6 erscheint nur als ein Wert (einzelnes λ oder Minimum über Richtungen bei λ = ½, d), ohne Bestandsgrund für λ.
- widerlegt: θ* läuft stetig mit λ und n̂, und d gilt nicht (der H604-Rand war Gitter-/Richtungsartefakt).

## Vorwissen geprüft
- H600 (k873): λ frei, Deckel für jedes λ > 0 bei θ = 0; bei λ = ½, θ = π/6 stabil in 40 Richtungen, π/4 in 93 %.
- H602 (k875) nachträglich: Rand der festen J_B-Strafe bei λ = ½ je Richtung 0,172π–0,25π, bei λ = 1 unter 0,15π,
  „hängt von Richtung und λ ab, kein Bestandswinkel“. Das spricht schon gegen b und d.
- H603 (k876): Querkomponente zur Tiefe, Instabilität bei π/3 ab ε = 0,1959π (λ = ½).
- H604 (k877): Bandränder ⅓, ⅔ (C) bei λ = ½, 3 Richtungen; λ-Abhängigkeit offen.
- Einzige Bestandsstrafe λ_H Tr(H − Λ)² auf das Hilfsfeld (H387), kein Wert für λ auf dem Feld (H600 c2).

## Erwartung (Handrechnung, nicht blind)
Wegen H602 erwarte ich „widerlegt“: θ* fällt mit wachsendem λ und streut mit der Richtung; π/6 bei λ = ½ ist ein
Minimum über wenige Richtungen. Der Test ist daher nicht blind; er klärt die Form θ*(λ, n̂) und d genau.

## Seed-Liste
Kein Eintrag kann fallen (der Winkel der Stelle und die Strafe sind keine Seed-Einträge, sondern gesetzte Lesarten);
bei „trägt“ würde die Lesart „Winkel der Stelle = Baumwert“ eine Stütze bekommen. Zahl bleibt 6/1/8.

## Frames
Rechnung im Feld-Frame der Stelle (Feldzeit Z2, D_θ mit äußerem ℂ), keine Übertragung in andere Frames.
