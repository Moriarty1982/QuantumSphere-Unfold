# v5-r118: Bestandsgrund für λ = ¼ (H608)

Runde ohne eigene Rechnung. Festgehalten wird ein Test vom 15.12.2026 aus dem Strang OP1: H608 (k881, Vorab-Notiz Commit e238bfb6 vor der Rechnung), Folgetest aus H607 (v5-r117). Register v5.9.0 bis v5.14.0 (v5-r113) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich; kein Eintrag konnte fallen, „Kompensator als Strafe auf das Feld“ bleibt gesetzt). Rundentext: Label `sec:v5-r118-lambda-quarter-reason`, Teil v5-r118.1, angehängt an `sources/research/parts/v5-research-layers.tex` hinter v5-r117. Der Rundentext wurde im Cloud-Container nicht mit LaTeX gebaut; geprüft wurden nur Klammer- und Umgebungs-Balance und die Eindeutigkeit der Labels.

Ordner (unter `notes/research/`): `lambda_viertel_grund_h608/` (H608, k881, k881b, k881c).

| Teil | Test | Inhalt | Urteil |
|---|---|---|---|
| r118.1 | H608 (k881, OP1) | Gibt der Bestand einen Grund für λ = ¼ (t = ½, Rapidität ½ ln 3)? a (nicht blind) λ = ¼ als Einheitsgewicht des Kompensator-Projektors, b1 gemeinsame Strafe J_B + C16, b2 Projektor-Strafe in der Bestands-Energie H_S, c Fundstelle im Bestand | nur umbenannt (nach Wortlaut der Vorab-Regel; a erfüllt, b1, b2, c nicht erfüllt) |

Kern:
- **Hergeleitet (exakt, zwei Werkzeuge):** K F = J_B F̄ ist eine reell-lineare Involution, P = ½(1 + K) ein Projektor vom Rang 16 auf ℝ³², λ‖F − KF‖² = 4λ‖(1 − P)F‖², also λ = ¼ das Gewicht 1 des Projektor-Abstands; bei λ = ¼ und θ = π/2 hat die Achse e₁ das charakteristische Polynom x³²(x² + 2)¹⁶ (Jordan-Punkt bei Frequenz 0), für λ ≤ ¼ ist jede Richtung bis π/2 stabil (H605); der C-Rand reicht bei λ = ¼ bis θ = 0 (folgt aus C16 = −J_B(π/2), H604).
- **Nicht erfüllt (blind):** b1 (gemeinsame Strafe J_B + C16: bei λ = ⅛ und 1 stabil, bei ¼, ⅜, ½ schon bei kleinem θ instabil, kein Jordan-Block bei einem Bestandswinkel); b2 (Projektor-Strafe mit W = H_S = R8·G oder |G|: alles bis π/2 stabil); c (keine Fundstelle setzt das Gewicht 1 in Einheiten der Feldfrequenz).
- **Gesetzt:** „Kompensator als Strafe auf das Feld“ (H600), die Stärke λ bzw. das Gewicht 1 in Einheiten von |k|, das Wörterbuch t = μ/|k| (H607), der Winkel der Stelle, T-Vorzeichen (H77 Lesart B), u² = 0.
- **Nachträglich (k881c, kein Befund):** die gemeinsame Strafe ist genau im Fenster λ₋ < λ < λ₊ instabil, auf der Achse e₁ bei θ = 0 und π/2 (√3 ± 1)/4, in allen zehn Fällen λ₋λ₊ = ⅛. **Rückwärts bestimmt:** nichts.
- **Python:** 5 PASS, 2 FAIL (b1, b2, die erwarteten negativen Befunde); Wolfram W1–W3.
- **Möglicher Folgetest (Entscheidung des Autors):** ein Bestandsgrund dafür, die Strafe in Einheiten der Frequenz zu messen (Faktor 1 gibt λ = ¼, Faktor 2 gibt λ = ½), etwa die Energie H_S der Bestandszeit Z1 gegen die Feldzeit Z2 (H599).

Werkzeuge: Python als Hauptrechnung (`k881_test_h608.py`, `k881c_fenster.py`), Wolfram Language als Gegenprobe (`k881b_gegenprobe.wl`); Qiskit nicht eingesetzt, kein HDL/MMA-Vergleich (`RUN_TAPE` nicht geändert). Modell: Hypothese, Vorab, Rechnung und Urteil Claude Opus 5.5, Rundentext und Einbau Claude Sonnet (Subagent); Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.14.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt, Artikel (Preprint, „One Object, Three Frames“, QAM-Paper) für diese Runde nicht nachgezogen. Nächste Runde: v5-r119; nächste freie Nummern voraussichtlich H609, k882 (vor Vergabe gegen main und offene Zweige prüfen).
