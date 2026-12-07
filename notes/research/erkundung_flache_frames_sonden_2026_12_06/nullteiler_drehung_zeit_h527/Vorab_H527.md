# Vorab-Notiz H527: Setzt sich aus Nullteilerpaaren eine Drehung durch die Zeit zusammen?

**07.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc, Karte „Drehung aus Nullteilerpaaren (H527)“ (04:11 UTC) nach Punkt 58. Skript `k759_nullteiler_drehung_zeit_h527.py`,
Gegenprobe `k759b_gegenprobe.wl`. Nummern gegen `origin/main` und offene Zweige geprüft: H527 war für diesen Thread frei gelassen (Übergabe H528), k759 frei (k760 = H528).

## Frage
H524 und Punkt 55: Die Zeitumkehr des Umlaufs H_S = L_k R_k = diag(−1 auf e₀, e_k) hat in keiner Gruppe aus Vierteldrehungen L_a, R_a eine Wurzel; die Drehung durch die
Zeit W_k (e₀ → e_k, e_k → −e₀, sonst fest; W_k² = H_S) liegt nicht darin, weil jede Vierteldrehung alle 16 Richtungen verschiebt. H526/Punkte 57–58: eine stetige
Drehung ω X_k trägt den OP5-Lauf nicht. Offen ist der letzte Baustein: die Nullteiler selbst. Ein Nullteiler ẑ = (e_i ± e_j)/√2 (84 Diagonalen) hat einen Kern von L(ẑ)
(Richtungen, die er vernichtet) und dreht den Rest. Seine Vierteldrehung Q = exp((π/2) L(ẑ)) lässt den Kern exakt stehen (**Austritt = Eintritt** auf dem Kern)
und bewegt nur den Rest. Damit gibt es, anders als bei L_a, Drehungen, die nicht alle Richtungen bewegen. Frage: Setzt sich aus ihnen W_k zusammen?

## Bezeichnungen
- ẑ = (e_i + s e_j)/√2 für die 84 Nullteiler-Diagonalen (i < j aus 1..15, s = ±1, wie H517). L(ẑ), R(ẑ) Links-/Rechts-Multiplikation.
- Erwartet (Punkt 22, wird nachgerechnet): L(ẑ)² = −P_Bild, L(ẑ)³ = −L(ẑ), Kern 4-dimensional. Dann Q^L_ẑ = exp((π/2) L(ẑ)) = P_Kern + L(ẑ), analog Q^R_ẑ.
- G_Z = ⟨Q^L_ẑ, Q^R_ẑ : alle 84 ẑ⟩ (orthogonal, Einträge in ℤ[1/√2]).
- W_k wie in H524, H_S = L_k R_k, k = 9 … 15 (Kanten-Richtungen der oberen Hälfte; alle 15 k werden mitgerechnet, das Urteil gilt für k = 9 … 15).

## Kriterien (blind)
- **K1 (Drehung durch die Zeit aus Nullteilern):** W_k ∈ G_Z für alle k = 9 … 15.
- **K2 (Wurzel der Zeitumkehr):** H_S hat in G_Z eine Quadratwurzel (U ∈ G_Z mit U² = H_S) für alle k = 9 … 15. (K1 ⇒ K2.)

Entscheidungsweg: Ist G_Z endlich (Abschluss bis 3·10⁶ Elemente), entscheidet der Abschluss exakt. Ist er größer, wird zuerst nach einer Invariante gesucht, die G_Z
erhält und W_k bzw. jede Wurzel von H_S verletzt (z. B. Determinante, Spinor-Lift, ein erhaltenes Gitter oder eine Untergruppe der Vorzeichen); findet sich eine, ist das
Kriterium exakt nicht erfüllt. Sonst Wortsuche bis Länge 8 (Kugel im Cayley-Graphen); ohne Treffer gilt das Kriterium als nicht erfüllt, gekennzeichnet „nur bis
Wortlänge 8, nicht entschieden“.

## Urteil (Regel)
trägt: K1 und K2. trägt teilweise: genau K2. widerlegt: keines.

## Nicht blind / Kontrollen (nicht Teil des Urteils)
- Kern und Bild von L(ẑ), Q² = exp(π L(ẑ)) = P_Kern − P_Bild (Halbdrehung, Zeitumkehr auf 12 Richtungen) nachrechnen; ob e₀ je im Kern liegt (erwartet nein, e₀ ẑ = ẑ).
- Die stetige Lie-Algebra aus allen L(ẑ), R(ẑ): Dimension. Ist sie so(16), liegt W_k trivial in der stetigen Gruppe; das entscheidet nichts (H526 prüfte eine stetige
  Drehung), daher zählt nur die diskrete Gruppe.
- Basis-Vorzeichen (Punkt 33): K1/K2 unter 20 zufälligen Konventionen (Saat 527) wiederholen, falls der Abschluss endlich und < 10⁵ ist; sonst unter 3.
- Gegenprobe in Wolfram: unabhängiges Cayley-Dickson-Produkt, Q-Matrizen, die gewählte Entscheidung (Abschluss oder Invariante) an mindestens einem k.

## Vorwissen geprüft
Punkt 7 (Zeitumkehr erlaubt, wenn per Drehung aufhebbar), Punkt 13 (84 Diagonalen, 42 Assessoren), Punkt 22 (`k_fit_nullteiler_out.txt`: i·L(Nullteiler) in 4×4-Blöcke,
4 Nullmoden = Kern von L(z)), H517 (`nullteiler_drehung_h517/`: Assessor-Graph, Kanten als L_{p⊕q}), Punkte 52–53, H524 (`seitenwechsel_start_h524/`: W_k ∉ G_c),
Punkt 55 (`k_grossgruppe_out.txt`: Gruppe aller Vierteldrehungen 2¹⁹, W_k nicht darin, H_S ohne Wurzel), H526 und Punkte 57–58 (stetige Drehung). Keine frühere
Rechnung mit exp((π/2) L(ẑ)) als Erzeuger gefunden.

## Seed-Liste
Kein Eintrag wird gesenkt erwartet (die Lesart „Zeit überall positiv, Zeitumkehr per Drehung aufhebbar“ steht nicht auf der Seed-Liste); erwartet 6 Zahlen, 1 Bit, 8 Setzungen, gleich.
