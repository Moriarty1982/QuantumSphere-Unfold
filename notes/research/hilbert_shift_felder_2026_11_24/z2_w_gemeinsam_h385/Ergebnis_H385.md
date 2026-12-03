# H385 · Gibt es einen gemeinsamen Grund für Z2 (Kern bei 45°) und den W-Vektor? Ergebnis

03.12.2026. Vorab `Vorab_H385.md` (3f62cd1). Hauptrechnung k613 (Python/SymPy, `k613_test_h385.py` → `k613_out.txt`), Gegenprobe k613b
(Wolfram, Ausgabe des Evaluator-Laufs in `k613b_out.txt`). Rechnung von einem kleinen Modell, Rückwärtssuche, Kriterium und Urteil vom starken
Modell. Python und Wolfram stimmen in A, B3, B5, B6 und C überein.

**Urteil: widerlegt.** Kein Operator des Bestands wirkt auf beiden Ebenen als Spiegelung bei 45°. Auf dem Kern gibt es ihn (L8·C, gleich dem
Frame-Tausch J_B = i·z̄), auf der Triade auch (die spin-umklappende Kopplung T_⊥), aber es sind verschiedene Operatoren, und keiner ist auf der
anderen Ebene definiert. Eine Kopplung von Kern und Triade überträgt den Winkel nicht von einer Seite auf die andere. Die 45° an beiden Stellen
sind getrennte Wahlen. Seed-Liste: **gleich**.

## A · Vergleich der Erzeuger (nicht blind, bestätigt)
| Ebene | Diagonale | Austausch zwischen den Hälften von R | reelle Achsen |
|---|---|---|---|
| Kern (1, e₈), R = C | ausgeglichen (strukturell, {G, C} = 0) | G = (3/2)·Drehung, σ_y-Art | keine; Eigenzustände 1 ∓ i·e₈ |
| gerade Triade (s, e₃), R = S | nur bei ε = g ausgeglichen (H382) | T_⊥ = √2·σ_x, reell | 45°, 135° |
Jede Stelle hat eine Hälfte von „ausgeglichene Diagonale + reeller Austausch“, aber jeweils die andere.

## B · Kandidaten (blind)
| Kandidat | Kern | gerade Triaden-Ebene | 45°? | Befund |
|---|---|---|---|---|
| Θ (Zeitumkehr mit Spin-Flip) | = C | verlässt die Ebene (A↑,B↑,C↓ → A↓,B↓,C↑), kein Θ-fester Zustand | nein | N1/N2 verfehlt |
| J = L8⁻¹R8 | Identität | nicht definiert | nein | trivial auf dem Kern |
| J_B = i·z̄ (r02.3) | [[0,1],[1,0]] = L8·C | nicht definiert (r83: „not defined on spinor or scalar modes“) | Kern ja | nur eine Seite |
| T(a, b), X_T | Spiegelung an (a+b)/2; X_T = −L8·C | nicht definiert | nur bei a + b = π/2 | Kern-Seite, = T1 |
| i·L8, i·G | σ_y | – | nein | komplex |
| T_⊥ | nicht definiert | √2·σ_x | Triade ja | nur eine Seite |
| W = P₊ − iP₋ | diag(1, −i) | diag(1, −i) | nein | kommutiert mit R, W² = R |
| Kern ⊗ Triade, T ⊗ T mit Faktortausch | – | – | nur wenn jeder Faktor schon 45° hat | keine Übertragung |
- **B6:** Unter i := L8 (ebenso i := −2G/3) ist die Kern-Spiegelung L8·C **antilinear**, z ↦ i·z̄. Sie ist genau J_B. C und X_T sind ebenfalls antilinear.

## C · Kopplung (blind)
Kern ⊕ gerade Triade (4-dim reell), V = σ_x ⊗ 1 (Kern-Hälften ↔ (s, e₃), C ↔ S).
- Gleiche Achsen: ein auf beiden Seiten fairer Eigenzustand verlangt cos 2α_K = 0 **und** cos 2α_T = 0, unabhängig von η. Zwei Bedingungen bleiben zwei.
- Gekreuzte Achsen: b₁b₂·cos 2α_K·cos 2α_T = η² und eine zweite Gleichung; isolierte Punkte, η-abhängig (z. B. cos 2α_K = ±η), nicht 45°.
- Ein generischer Punkt hat keinen fairen Eigenzustand. α_K = α_T wird nicht erzwungen. Freie Winkel: vorher 2 Wahlen, nachher 2 Bedingungen.
- Auffällig (nicht verfolgt): In der komplex-hermiteschen Variante (σ_y ⊕ σ_x + η V) sind alle Eigenzustände blockweise fair; dort trennt
  Fairness nicht.

## Hergeleitet / gesetzt / nachträglich
| Aussage | Status |
|---|---|
| Kern und Triade haben je eine andere Hälfte von „Diagonale ausgeglichen + reeller Austausch“ | hergeleitet (A) |
| Kein Bestandsoperator ist auf beiden Ebenen die 45°-Spiegelung | hergeleitet (B, blind) |
| Kopplung überträgt den Winkel nicht | hergeleitet (C, blind) |
| Kern-Spiegelung L8·C = J_B = i·z̄ (antilinear); Z2 ⇔ Kern fest unter dem Frame-Tausch J_B | nachträglich; die Nähe stand schon in H317 („X-feste Lagen Kern ±45°“) und r64 („J antilinear, J_B-Typ“) |
| Triaden-Achse 45° = Eigenachse von T_⊥ bei ε = g | hergeleitet (H382), hier bestätigt |

## Folgen
- **Seed-Liste:** Zahl gleich. Kein Eintrag fällt. Z2 und der W-Vektor sind zwei getrennte Wahlen gleicher Form; W bleibt ohne eigenen Zahl-Eintrag
  nur, solange man die Triaden-Achse über H382 (Spinbilanz) und χ/g = √2 führt.
- **Bilanz H381–H385:** Der Strang „W-Vermittler“ hat die offene Wahl viermal umformuliert und einmal (H385) die Hoffnung auf eine gemeinsame Wahl mit
  Z2 geprüft; sie trägt nicht. Empfehlung: Strang anhalten, H382–H385 als Runde v5-r10 einbauen.
- Möglicher eigener Ansatz (nicht Teil dieses Tests): Z2 als „Kern fest unter dem Frame-Tausch J_B“. Ob das mehr ist als T1 aus H322 in neuem
  Namen, müsste ein Test gegen S1 (Frame-Gleichberechtigung) klären; H317 deutet auf Umbenennung.
