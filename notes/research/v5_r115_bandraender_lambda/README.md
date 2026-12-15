# v5-r115: Bandränder der Strafe gegen λ (H605)

Runde ohne eigene Rechnung. Festgehalten wird ein Test vom 15.12.2026 aus dem Strang OP1: H605 (k878, Vorab-Notiz Commit a3610398 vor der Rechnung), Folgetest aus H604 (v5-r114). Register v5.9.0 bis v5.14.0 (v5-r113) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich; kein Eintrag konnte fallen, „Kompensator als Strafe auf das Feld“ bleibt gesetzt). Rundentext: Label `sec:v5-r115-band-edges-lambda`, Teil v5-r115.1, angehängt an `sources/research/parts/v5-research-layers.tex` hinter v5-r114. Der Rundentext wurde im Cloud-Container nicht mit LaTeX gebaut; geprüft wurden nur Klammer- und Umgebungs-Balance und die Eindeutigkeit der Labels.

Ordner (unter `notes/research/`): `bandraender_lambda_h605/` (H605, k878, k878b).

| Teil | Test | Inhalt | Urteil |
|---|---|---|---|
| r115.1 | H605 (k878, OP1) | Hängen die Ränder des stabilen Bands der Strafe von λ ab? a Rand θ*(λ, n̂) für 8 λ × 28 Richtungen (θ* nur von λ/\|k\| abhängig, C-Rand = π/2 − J_B-Rand, e₈ immer stabil), b θ* läuft mit λ und streut mit der Richtung, c kein λ bringt alle Richtungen auf 1/6, keine Bestandsstelle für λ, d Minimum über Richtungen bei λ = ½ gleich 1/6 (Abstand 4·10⁻⁷) | nur umbenannt (nach Wortlaut der Vorab-Regel; Erwartung „widerlegt“ falsch, d gilt exakt) |

Kern:
- **Hergeleitet (exakt):** Faktorisierung für die Achsenrichtungen det(x − A) = [(x² + 1)² − 16λ² sin² θ]¹⁶ (Wolfram), sin θ* = 1/(4λ) = \|k\|/(2μ) mit μ = 2λ, Skalierung mit λ/\|k\|; π/6 bzw. π/3 heißt nur λ = ½ (Verstimmung gleich Frequenz).
- **Gesetzt:** „Kompensator als Strafe auf das Feld“ (H600), die Stärke λ, der Winkel der Stelle, T-Vorzeichen (H77 Lesart B), u² = 0.
- **Nachträglich:** die Formel und „Minimum = Achse“ (nach Sicht der Tabelle, dann exakt geprüft).
- **Rückwärts bestimmt:** nichts.
- **Python:** 6 PASS, 2 FAIL (Kriterien b und c); Wolfram bestätigt die Ränder auf 10⁻⁸.
- **Möglicher Folgetest (Entscheidung des Autors):** gibt der Bestand eine Bedingung „Verstimmung = Frequenz“ (μ = \|k\|)? Dann wäre λ = ½ und der Rand π/6 hergeleitet.
- **Benannte Grenzen:** 20 Zufallsrichtungen plus 8 Achsen; die Formel nur für die Achsen exakt hergeleitet, für die übrigen Richtungen als untere Schranke numerisch; Stabilität mit Schwelle 10⁻⁶ auf max Re.

Werkzeuge: Python als Hauptrechnung (`k878_test_h605.py`), Wolfram Language als Gegenprobe (`k878b_gegenprobe.wl`); Qiskit nicht eingesetzt, kein HDL/MMA-Vergleich (`RUN_TAPE` nicht geändert). Modell: Hypothese, Vorab, Rechnung und Urteil Claude Opus 5.5, Rundentext und Einbau Claude Sonnet (Subagent); Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.14.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt, Artikel (Preprint, „One Object, Three Frames“, QAM-Paper) für diese Runde nicht nachgezogen. Nächste Runde: v5-r116; nächste freie Nummern voraussichtlich H606, k879 (vor Vergabe gegen main und offene Zweige prüfen).
