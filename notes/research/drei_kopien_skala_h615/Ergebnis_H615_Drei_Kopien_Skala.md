# Ergebnis H615 (k888): Welche Fläche trägt drei Kopien je Skala (OP1)

15.12.2026. Vorab-Notiz `Vorab_H615_Drei_Kopien_Skala.md` (Commit 97b13ade, vor der Rechnung). Rechnung `k888_test_h615.py` → `k888_out.txt`
(1 PASS, 2 FAIL), Wolfram-Gegenprobe `k888b_gegenprobe.wl` → `k888b_out.txt` (gleich auf 12 Stellen). Modell: Claude Opus 5.5 (Cloud-Thread).

**Urteil: Nur umbenannt (nach Wortlaut der Vorab-Regel; a erfüllt, b1, b2 und c nicht erfüllt). Erwartung bestätigt, nicht blind.**

## Befunde
- **D_w (Moran-Form, Einheiten des T-Quants):** w = 1: 1,268493; 2: 1,864700 (= γ_L); 3: 2,268794; 4: 2,576858; 5: 2,826617; 6: 3,037014;
  D_P = 2,151501.
- **a erfüllt (L1):** In der festen Liste trägt genau 1 + δ_J = 2,2962 (Julia-Dimension aus H611 mal Strecke) w_max = 3, mit Abstand
  0,0274 über der Schwelle D_3. Koch-Fläche d_K, D_P, d = 2 tragen 2; 1 + log₂ 3 und 2δ_J tragen 4; d = 3 (P-Stufe der Leiter) und 1 + D_M
  tragen 5, 1 + D_P trägt 6. Die Kopienzahl folgt also schlicht der gewählten Fläche; „drei Kopien“ heißt „Fläche im Band [2,2688; 2,5769)“.
- **b1 nicht erfüllt (L2):** β(D_3) = 0,623020, weit über Fenster A. Wörterbuch aus H614: t/T = 0,623020 (identisch β, weil
  tanh(½ arcosh q) = √((q − 1)/(q + 1)) exakt, Wolfram), t/M = 0,312668 (λ = 0,156334), t/P = 0,162896 (λ = 0,081448). Kein Ziel
  (t ∈ {½, 1}, λ ∈ {¼, ½}) innerhalb 10⁻³, 0 Treffer; Nullmodell (2000 D ∈ [2, 3], Saat 615) damit gegenstandslos.
- **b2 nicht erfüllt:** kleinster Abstand zu einer Bestandszahl oder einem Ziel 6,9·10⁻³ (D_3 − d_K, schon aus H610 bekannt).
- **c nicht erfüllt:** Keine Bestandsstelle liest die drei G₂-Kopien (H237) oder ψ als Kopien je Skala der Zählgleichung; dort sind sie
  Generationen bzw. Kopien der Feldgleichung („Kopie = Generation“). Keine Bestandsstelle führt eine Zählfläche mit d im Band; die
  Julia-Menge steht nur als Randauslese bzw. Diagnose (k249, H611). Fundstellen zu „Kopien je Skala“ nur Moran-Erkundung, H610.

## Nachträglich (kein Befund)
Die Identität t/T = β(D) zeigt, dass das H614-Wörterbuch gegen T und die Moran-Ablesung β² = (D − 1)/(D + 1) dieselbe Formel sind.

## Hergeleitet / gesetzt
Hergeleitet: D_w, Inventar, Ablesungen, Identität t/T = β. Gesetzt: Packbedingung für nicht ganzes d (heuristisch), Liste der Flächen,
Ablesungen. Nichts rückwärts bestimmt.

## Seed-Liste
Gleich (6 Zahlen, 1 Bit, 8 Setzungen). Zählpostulat (Gewicht 2, Casimir-Fläche) bleibt gesetzt, β_sym Zählpostulat, ½ ln 3 Alternativlesart,
Register v5.14.0 unverändert, OP1–OP5 offen.

## Möglicher Folgetest
Die nachträglich gesehene Nähe γ_P ≈ β_sym/2 (H614) mit Zufallskontrolle; oder die Frage, warum die Zählfläche von M genau d = 2 hat
(Grund für „Fläche“ statt „Kopienzahl“).
