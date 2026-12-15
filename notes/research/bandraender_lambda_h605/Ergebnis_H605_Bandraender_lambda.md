# Ergebnis H605 (k878): Ränder des stabilen Bands der Strafe gegen λ

Datum: 15.12.2026. Vorab: `Vorab_H605_Bandraender_lambda.md` (Commit a3610398, vor der Rechnung).
Modell: Claude Opus 5.5 (Hypothese, Vorab, Urteil). Rechnung `k878_test_h605.py` → `k878_out.txt` (6 PASS, 2 FAIL),
Gegenprobe `k878b_gegenprobe.wl` → `k878b_out.txt` (Wolfram-MCP).

## Urteil: nur umbenannt (nach Wortlaut der Vorab-Regel)
Der Rand π/6 aus H604 ist kein fester Winkel. Er ist das Minimum über die Richtungen bei λ = ½, und genau dort
gilt exakt sin θ* = 1/(4λ). π/6 heißt also nur „λ = ½“, das ist „Verstimmung μ = 2λ gleich Frequenz |k|“.
Der Bestand legt λ nicht fest.

## Befunde
| Teil | Befund | Kriterium |
|---|---|---|
| a | Rand θ*(λ, n̂) für 8 λ × 28 Richtungen berechnet. θ* hängt nur von λ/|k| ab (Abw. 0). Der C-Rand ist π/2 − J_B-Rand (3 Richtungen geprüft). Für λ ≤ ¼ ist jede Richtung bis π/2 stabil. e₈ (Tiefe) ist für jedes λ stabil (wie H603). Wolfram bestätigt die Ränder auf 10⁻⁸. | erfüllt |
| b | θ* läuft mit λ (λ = ½: 1/6; 1: 0,0804; 4: 0,0199 im Minimum) und streut mit der Richtung (λ = ½: 0,1667 bis 0,3161). Max. Abweichung von 1/6: 0,1495. | nicht erfüllt |
| c | Bei keinem λ liegen alle Richtungen bei 1/6 (Streuung 0,013–0,149). Auch keine Bestandsstelle für λ (H600 c2: nur λ_H auf dem Hilfsfeld). | nicht erfüllt |
| d | Minimum über Richtungen bei λ = ½: 0,1666671 (Abstand 4·10⁻⁷ zu 1/6). Der H604-Befund ist kein Gitterartefakt. | erfüllt |

## Exakte Form (nachträglich, nach Sicht der Tabelle)
Die sieben Achsen e₁…e₇ geben alle denselben Rand, und der ist das Minimum. Für die Achse e₁
(Einheit cos θ·L₁ + sin θ·L₉) faktorisiert das charakteristische Polynom (Wolfram, exakt):

  det(x − A) = [(x² + 1)² − 16 λ² sin² θ]¹⁶,

also x² = −1 ± 4λ sin θ. Instabil genau bei 4λ|sin θ| > 1, d. h. sin θ* = 1/(4λ) = |k|/(2μ) mit μ = 2λ.
Bei θ = 0 bleibt (x² + 1)³² (Deckel, H600). Python bestätigt die Formel für 9 λ von 0,26 bis 8 auf 4·10⁻⁷.
Kein Rasterpunkt liegt unter der Achsenformel. Die Richtungen außerhalb der Achsen sind stabiler.

π/6 (J_B) bzw. π/3 (C) ⇔ 4λ sin θ = 1 bei sin θ = ½ ⇔ λ = ½ ⇔ μ = |k|. Andere Baumwerte gehören zu anderen λ
(π/3 zu λ = 1/(2√3)). Jeder Winkel lässt sich so mit einem λ treffen.

## Hergeleitet / gesetzt / nachträglich
- Hergeleitet (exakt): Faktorisierung für die Achsenrichtungen, Formel sin θ* = 1/(4λ), Skalierung mit λ/|k|.
- Gesetzt bleiben: „Kompensator als Strafe auf das Feld“, die Stärke λ, der Winkel der Stelle, u² = 0, T-Vorzeichen.
- Nachträglich: die Formel und „Minimum = Achse“ (nach Sicht der Tabelle, dann exakt geprüft).
- Erwartung der Vorab-Notiz („widerlegt“, Rand nur ungefähr bei π/6) war falsch: d gilt exakt.
- Nichts rückwärts bestimmt.

## Seed-Liste
Gleich: 6 Zahlen, 1 Bit, 8 Setzungen. Register v5.14.0 unverändert, OP1–OP5 offen.

## Grenzen
20 Zufallsrichtungen plus 8 Achsen. Die Formel ist nur für die Achsen exakt hergeleitet, für die übrigen Richtungen nur
als untere Schranke numerisch geprüft. Stabilität mit Schwelle 10⁻⁶ auf max Re.

## Möglicher Folgetest
Gibt der Bestand eine Bedingung „Verstimmung = Frequenz“ (μ = |k|)? Dann wäre λ = ½ und der Rand π/6 hergeleitet.
