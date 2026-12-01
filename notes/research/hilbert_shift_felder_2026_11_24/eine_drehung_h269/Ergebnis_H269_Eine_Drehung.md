# Ergebnis H269 (k486): Folgen Brannen-Phase und Kopien-Ströme aus einer Drehung?

**Datum:** 2026-11-29. **Vorab:** `Vorab_H269_Eine_Drehung.md` (Commit 9177e36). **Werkzeuge:** Python (eigene Sedenionen; Gesamtmodell über k485),
Wolfram symbolisch (k486b). Beide stimmen.
**Urteil nach Vorab: widerlegt.** Mit der naheliegenden Orientierung des Kopien-Tripels (n₂ = n₀n₁, wie e₃ := e₁e₂ in H242) gibt „eine Drehung“ das
Wörterbuch-Vorzeichen σ = −1, also den verworfenen Zweig (θ₁₃ −22σ). Dazu ein unerwarteter struktureller Befund (T1).

## Befund
- **Vorprüfung (exakt):** exp(θG) u(φ, n) = u(φ − θ/2, n), also G u = −½ ∂_φ u. Das Flavor-i als Erzeuger derselben Drehung ist i := 2G auf den Richtungen.
- **T1 (exakt, nicht blind; vorab erwartet 3δ ≡ ±90°):** Der Kopien-Kommutator stellt die Flavor-Algebra [j_ab, j_bc] = i·j_ac mit i = 2G **nur** bei
  δ = 30° + n·60° dar (Rest² = 24(1 ∓ sin 3δ), Wolfram). Gleichung und Maßstab λ = 2 gelten für alle drei Relationen zugleich. Bei δ = 0 ist der Rest maximal.
  **Die Baumphase δ = π/6 (H173) ist also genau die Phase, bei der die Kopien-Ströme mit dem Drehungs-i eine Darstellung der Flavor-Algebra bilden.** Das ist ein
  zweiter, unabhängiger Weg zu π/6. Das Ergebnis stand analytisch vorab fest, ist also nicht blind; neu ist, dass die Bedingung genau hier greift.
- **T2 (blind):** Bei δ = +π/6:
  - Tripel n₂ = n₀n₁ (H242-Orientierung): nur **σ = −1** löst die Gleichung.
  - Tripel n₂ = −n₀n₁ (gespiegelt): nur σ = +1.
  - Bei δ = −π/6 kehren sich beide um. Also σ · sign(δ) = −τ mit τ = ±1 der Orientierung des Tripels.
- **T3 (blind):** s = σ = −1 im Gesamtmodell: θ₁₂ +6,37σ, θ₂₃ +2,00σ, θ₁₃ −22,07σ, δ_CP +72,0°. Passt nicht.

## Deutung
1. Die Idee „eine Drehung“ ist rechnerisch scharf: Mit i = 2G gibt es keine freie L/R-Wahl mehr, und die Flavor-Algebra legt σ fest, sobald das Kopien-Tripel
   orientiert ist. Die H268-Invariante s · sign(δ_e) = +1 wird damit zur Bedingung **τ = −1**: Das Quaternionen-Tripel der Kopien-Richtungen muss gegen die
   Reihenfolge der Kopien laufen (n₁n₀ = n₂ statt n₀n₁ = n₂).
2. τ ist nur zusammen mit dem Vorzeichen der Kopien-Amplituden bestimmt: Alle n_k umdrehen kehrt τ um und zugleich die Amplituden o_k, das Feld bleibt gleich.
   Physikalisch ist also die Händigkeit des Tripels **relativ** zu Drehsinn und Amplitudenvorzeichen. Ein Automorphismus von 𝕆 ändert sie nicht. Die Gegenalgebra
   (L ↔ R) würde sie ändern, aber G = −½L(e₈) − R(e₈) ist nicht L/R-symmetrisch und legt die Produktrichtung fest.
3. Das Bit ist damit ein weiteres Mal verschoben, nicht hergeleitet: von „i ↔ ±e₈ / L/R“ (H264–H267) über „relative Orientierung“ (H268) zur Händigkeit
   des Kopien-Tripels. Die naheliegende Wahl (H242) gibt das falsche Vorzeichen.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt):** G u = −½ ∂_φ u; die Darstellungsbedingung 1 ∓ sin 3δ = 0 ⇒ δ = π/6 + nπ/3; σ · sign(δ) = −τ.
- **Gesetzt:** i := 2G auf den Richtungen (Kern des Prinzips „eine Drehung“); Wörterbuch Kopie k ↔ Kante gegenüber k (H263/H264); Kopien-Richtungen als
  Quaternionen-Tripel; Zuordnung n₀, n₁, n₂ = e₁, e₂, ±e₁e₂ zu den Kopien 0, 1, 2; Lie-Homomorphismus mit dem Sedenionen-Produkt in der gegebenen Reihenfolge.
- **Nachträglich:** die Lesart τ = −1 als Datenforderung und die Bemerkung zur Relativität von τ.

## Folgerung
Mit der H242-Orientierung trägt „eine Drehung“ nicht. Sie liefert aber die Baumphase π/6 als Darstellungsbedingung und verdichtet das Bit auf eine einzige
geometrische Frage: Warum läuft das Quaternionen-Tripel der Kopien gegen deren Drehsinn? Kandidat für Fable: ob die Asymmetrie von G (−½L − R) oder das
Vorzeichen √m ≥ 0 (H245) die Tripel-Händigkeit festlegt. **Empfehlung: Strang ruhen lassen.** OP4 bleibt offen.

## Grenzen
Die Prüfgleichung verlangt einen gemeinsamen Maßstab λ > 0 für alle drei Relationen; der symmetrische Kernteil verschwindet, weil die n_k senkrecht stehen.
Qiskit und HDL nicht einschlägig.
