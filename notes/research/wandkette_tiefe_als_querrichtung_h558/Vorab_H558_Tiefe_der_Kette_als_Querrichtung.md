# Vorab-Notiz H558 (k827): Die Tiefe der Wandkette als dritte Querrichtung der Feldgleichung, Frequenz ω frei

Stand 11.12.2026, vor der Rechnung. **Überwiegend nicht blind** (siehe unten). Anlass: Auftrag des Autors („weiter“), Lücke aus H556.
Bezug: OP1, Wandkette, H280, H283, H288, H318, H552, H554, H556. Nummern H558, k827 gegen `main` und offene PRs geprüft (frei).

## Frage
H556 hat gezeigt: Die Feldgleichung D_θ trägt die Wandalgebra der Kette, aber der Spiegel ist dort die Zeit (Stärke ω), und die Drehung
kommt von den Raten quer zur Tiefe x₈. Unter dem Wörterbuch aus H556 Teil d („Tiefenrate der Kette = Querrate κ“) passt die Kette nicht
(κ² = 5 oder 8 statt 4, bei ω = 1 gesetzt). Zwei Stellen waren dabei gesetzt: (i) die Tiefe ρ der Kette wurde nicht als eigene
Raumrichtung geführt, (ii) ω = 1. Die Kette hat aber drei Raumrichtungen (Tiefe ρ des Schlauchs, Ring ℓ, Meridian m) mit den Raten
(K_ρ, K, K_perp) = (2, 2, 1) oder (2, 2, 2). Frage: Führt man alle drei als Richtungen quer zu x₈ und lässt ω frei, ist die Kette dann
ein Lösungstyp von D_θ, und legt irgendetwas im Aufbau oder im Bestand ω fest, so dass eine der Raten (etwa K_perp) ausgewählt wird?

## Vorwissen geprüft
- **H554 (k823), H556 (k825):** mit zwei Querrichtungen M² = ω² − κ²/4 (zwölffach) und ω² + 3κ²/4 (vierfach), κ² = K² + K_perp²;
  U liegt ganz in den Richtungen; Null-Bedingung κ = 2ω; unabhängig vom Richtungspaar. Drei Querrichtungen wurden nicht gerechnet.
- **H318 (k542):** u² = 0 ist der Lichtkegel ω = k; D_θ unterscheidet t und it nicht. Damit ist „κ₃ = 2ω“ als Dispersionsbeziehung
  zu erwarten, die für jedes Ratentripel ein ω hat.
- **H283, H348:** der Wandsektor hat nur eine Länge (Wandeinheit); in u_eff = j + (K_ρ/2)·i steht der Spiegel mit Stärke 1.
- **H288, H369:** |G| = ½ auf den Richtungen, 3/2 auf dem Kern.
- **H552, k790:** Rang 1 legt nur die Tiefenrate fest; K_perp ∈ {1, 2} offen.
- Suche unter `notes/research/` nach „drei Querraten“, „dritte Querrichtung“, ω ≠ 1 in D_θ mit Raten der Kette: kein Vorbefund.

## Aufbau
𝕊 und Operatoren wie k823/k825 (V1). θ(x) = K_ρ·x_r + K·x_ℓ + K_perp·x_m mit drei orthonormalen Richtungen n_r, n_ℓ, n_m in den
sieben imaginären Oktonion-Richtungen (quer zu x₈), keine Drehung längs x₈. Tiefen-Erzeuger
M = L₈·[iω + (K_ρ·L(n_r) + K·L(n_ℓ) + K_perp·L(n_m))·G]. Python numerisch und sympy, Gegenprobe Wolfram.
- **Teil a (blind).** Gilt für drei Querrichtungen weiter M² = ω² − κ₃²/4 (zwölffach) und ω² + 3κ₃²/4 (vierfach) mit
  κ₃² = K_ρ² + K² + K_perp², mit Wandalgebra auf U (J_m² = 1, I_w² = −1, Antikommutator 0), U ganz in den Richtungen? Geprüft für
  assoziative Tripel (z. B. e₁, e₂, e₃), nicht assoziative Tripel (z. B. e₁, e₂, e₄) und zufällige orthonormale Tripel. Offen ist, ob
  der Assoziator die Form bricht.
- **Teil b (nicht blind).** Null-Bedingung κ₃ = 2ω: für (2, 2, 1) ω = 3/2, für (2, 2, 2) ω = √3; Jordan-Struktur an diesen Punkten.
- **Teil c (blind).** Legt der Aufbau ω fest? (c1) Hat der vierdimensionale Rest (mit dem Kern) bei reellen Raten je einen Eigenwert 0
  oder eine zweite Bedingung an ω? (c2) Hängt irgendeine Größe der Null-Lösung (Lage von U, Anteil auf Kern/Richtungen, Jordan-Länge)
  von ω bei festem κ₃/ω ab? (c3) Skalierung: Ist M(λω, λK) = λ·M(ω, K) exakt (dann ist nur das Verhältnis κ₃/ω bestimmt und ω reine
  Einheitenwahl)?
- **Teil d (nicht blind, Bericht).** Mit der Wandeinheit des Bestands (Spiegel der Stärke 1, also ω = 1): κ₃ = 2 lässt neben K_ρ = 2
  keine Ring- und Meridianrate zu. Mit ω = 3/2: Abgleich mit u_eff der Kette (Spiegel 3/2 statt 1, u_eff² = 9/4 − K_ρ²/4).

## Entscheidungskriterien (fest)
- **H558a:** Teil a gilt exakt (Reste ≤ 10⁻¹², Wolfram symbolisch 0) für alle geprüften Tripel, auch nicht assoziative.
- **H558b:** Der Aufbau legt ω fest: mindestens eine der Fragen c1, c2 liefert eine Bedingung, die bei festem Verhältnis κ₃/ω = 2
  genau einen Wert von ω auszeichnet, und c3 (reine Skalierung) gilt nicht.
- **H558c:** Der ausgezeichnete Wert ist ω = 3/2 oder √3 (dann wäre K_perp = 1 bzw. 2 ausgewählt).
- **Urteil:** *trägt*, wenn a, b und c gelten. *Nur umbenannt* (zählt als widerlegt), wenn a gilt und c3 gilt: Dann ist „die Kette ist
  Lösung“ nur die Dispersionsbeziehung ω = κ₃/2 (Lichtkegel aus H318), die jedes Ratentripel erfüllt, und ω ist eine zweite Einheit
  neben der Wandeinheit. *Widerlegt*, wenn a für die Tripel der Kette nicht gilt.
- **Was nicht zählt:** die Zahl 3/2 = |G| auf dem Kern als Treffer für ω bei (2, 2, 1). Sie steht vor der Rechnung fest (Arithmetik
  √(4 + 4 + 1)/2) und ist ohne Bedingung aus Teil c ein nachträglicher Zahlentreffer; ebenso jedes nachträglich gewählte ω.

## Was vorab feststeht (nicht blind) und Erwartung
- Nicht blind: Teil b und d; c3 ist aus der Form von M abzulesen (M ist linear in (ω, K)), also wird b voraussichtlich nicht gelten.
- Blind: Teil a für nicht assoziative Tripel, c1 und c2.
- Erwartetes Urteil: nur umbenannt. Der Test wird trotzdem gerechnet, damit die in H556 offen gebliebene Lesart (Tiefe als eigene
  Querrichtung, ω frei) nicht ungeprüft stehen bleibt.

## Seed-Liste
Kein Eintrag kann direkt fallen. Bei „trägt“ wäre die Meridianrate (Restannahme der Wandkette, kein Seed-Eintrag) ausgewählt. Ohne
„trägt“ bleibt die Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Frame und Versatz
Rahmenfrei in 𝕊, Wandeinheiten, x₀ = it als Lesart aus H318. Kein Vergleich mit Messwerten, das m_W-Fenster geht in kein Kriterium ein.
Werkzeug D_θ: invariant sind Spektrum und Jordan-Struktur; θ(x) linear ist gesetzt.
