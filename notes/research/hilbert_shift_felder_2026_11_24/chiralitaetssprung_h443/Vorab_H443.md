# Vorab H443 · Trägt ein Chiralitätssprung (Amplitude m) die Leck-Kopplung zweier Paare?

Datum 04.12.2026, vor der Rechnung festgeschrieben. Rechnung k673 (Python, Qiskit), Gegenprobe k673b (Wolfram). Anlass: Entscheidung des Autors auf der Karte nach H442
(„Chiralitätssprung statt J_B“). Strang „Leck M ↔ T“ (H436, H438–H442).

## Frage
H442: Die chirale Drehung ψ ↦ e^{iθγ₅}ψ ist exakt die Dualitätsdrehung der Spinor-Felder (E + iB ↦ e^{2iθ}(E + iB)), und die Masse ist genau der Sprung zwischen den
Chiralitäten (H = mX in {χ, γ⁰χ}). Ersetzt man den J_B-Sprung aus H440/H441 durch diesen Chiralitätssprung: Wie sieht die Feldkopplung zweier Paare dann aus, bindet sie, und
gibt sie eine Länge ohne neue Setzung (nur Massen aus Z6 und Koide/Brannen)?

## Hypothese
Die Felder (E, B) = ψ̄σ^{μν}ψ verbinden L und R (für reine Chiralität verschwinden sie). Im Zwei-Zustands-Raum {L, R} eines Paares sind E und B daher Operatoren außerhalb
der Diagonale (X- und Y-artig), H = m X. Die Kopplung zweier Punktquellen W ∝ (E₁·E₂ + B₁·B₂)/r (H441) wird dann zu einer XY-Kopplung. Erwartet: Die Leck-Idee des Autors
erscheint als Zitterbewegung (Überlagerung positiver und negativer Energie dreht den Dualitätswinkel mit 2m, Rückleck nach π/m), unsichtbar in u und E×B; die Bindung zweier
Paare hat Skala m ohne weitere Setzung.

## Vorwissen geprüft
- H436 (Leck = Dualitätsdrehung, u und E×B erhalten), H438 (J_B(M) = D ∘ Schub), H439/H440 (Bindung −J²/(4Γ) immer negativ), H441 (J = α/r bei Lesart Punktquelle,
  ℓ = α/(2Γ)), H442 (chirale Drehung = Dualitätsdrehung, Γ = m nur zwischen Chiralitäten; Bindung −J²/(2(Γ₁ + Γ₂)); nachträglich Klein-Gordon-Form bei Γ₂ → 0).
- H270 (D₋ nativ), H247 (Spinor), H355 (zwei Helizitäten = Lesart), H375 (G als ortsabhängige Masse). r56: Λ-Skala ist Eingabe.

## Rechnung
- **T1** Operator-Form: Für einen Ruhe-Spinor mit fester Spinrichtung (Spin-Unterraum festhalten, dann alle Spinrichtungen) E und B als 2×2-Operatoren im Raum {L, R}
  (Bilinear als Erwartungswert). Welche Pauli-Matrizen? Hängt das von der Spinrichtung ab?
- **T2** Leck als Zitterbewegung: Zeitentwicklung mit H = mγ⁰ für Überlagerungen positiver/negativer Energie; Dualitätswinkel arg(E + iB)(t), u, E×B, E·B, E² − B². Frequenz,
  Amplitude, Rückkehr. Für Eigenzustände (nur positive Energie): steht der Winkel?
- **T3** Zwei Paare: H₂ = m₁X₁ + m₂X₂ (mit Vorzeichen so, dass beide im Grundzustand positiver Energie sind) + (κ/r)·W_op, W_op aus T1 (E₁·E₂ + B₁·B₂ als Operator).
  Exakte Diagonalisierung (Qiskit, numpy) und Störungsreihe: Gibt es einen Term erster Ordnung (Coulomb) und eine Bindung zweiter Ordnung? Vorzeichen, Massenabhängigkeit,
  Grenzfall m₂ → ∞, Länge.
- **T4** Bedeutung: Ist die gefundene Bindung zweiter Ordnung von der Form −c α²/(m r²) oder −c α²/(m r³)…? Koeffizient c und Massenabhängigkeit; Vergleich mit dem Klein-Gordon-Term
  −V²/(2m) und mit der Bindung aus H442. Zahlen für e, μ, τ.

## Kriterien
- **K1 (Modell ohne Wahl):** W_op folgt eindeutig aus den Bilinearen (T1), H = mX ist exakt (H442), und das Zwei-Paar-Modell braucht außer der Lesart „Punktquelle“ (H441) keine
  neue Setzung (keine freie Spinrichtung, kein freier Faktor). Hängt das Ergebnis an einer frei gewählten Spinrichtung oder einem Faktor, ist K1 verfehlt.
- **K2 (Leck und Bindung):** T2 zeigt das Leck als Pendeln des Dualitätswinkels mit fester Frequenz 2m und Rückkehr, unsichtbar in u und E×B; T3 gibt eine Bindung zweiter Ordnung
  mit festem Vorzeichen (anziehend) zusätzlich zur ersten Ordnung.
- **K3 (Skala):** Die Bindung hat eine Länge allein aus m und α, mit festem Koeffizienten c, der für zwei Massen eine eindeutige Massenabhängigkeit hat.

## Urteil (festgelegt)
- **trägt:** K1, K2 und K3 erfüllt.
- **trägt teilweise:** K1 erfüllt, K2 oder K3 verfehlt.
- **widerlegt:** K1 verfehlt, oder W_op verschwindet im Raum {L, R} (keine Kopplung über den Chiralitätssprung).
- Nicht blind: Frequenz 2m der Zitterbewegung (Lehrbuch) und dass reine Chiralitäten keine Tensor-Bilineare haben. Blind: Operator-Form von W, Vorzeichen und Koeffizient der
  Bindung, Massenabhängigkeit.

## Seed-Liste
Kein Eintrag kann sinken (Γ steht nicht auf der Liste). Ziel: Γ ohne neue Setzung aus Z6 (+ Koide/Brannen). Gelingt das, bleibt die Zahl gleich, und Γ muss nicht neu aufgenommen
werden; braucht es eine Setzung (z. B. Spinrichtung), wird sie in der Ergebnis-Notiz genannt und nicht übernommen.
