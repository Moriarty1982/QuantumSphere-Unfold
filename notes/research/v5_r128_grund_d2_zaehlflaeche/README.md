# v5-r128: Grund für d = 2 der Zählfläche von M (H618)

Runde ohne eigene Rechnung. Festgehalten wird ein Test vom 15.12.2026 aus dem Strang OP1: H618 (k891, Vorab-Notiz Commit 742a8bc2 vor der Rechnung), Wahl des Autors. Register v5.9.0 bis v5.14.0 (v5-r113) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich; kein Eintrag konnte fallen). Rundentext: Label `sec:v5-r128-d2-counting-surface`, Teil v5-r128.1, angehängt an `sources/research/parts/v5-research-layers.tex` hinter v5-r127. Der Rundentext wurde im Cloud-Container nicht mit LaTeX gebaut; geprüft wurden nur Klammer- und Umgebungs-Balance und die Eindeutigkeit der Labels.

Ordner (unter `notes/research/`): `grund_d2_zaehlflaeche_h618/` (H618, k891, k891b).

| Teil | Test | Inhalt | Urteil |
|---|---|---|---|
| r128.1 | H618 (k891, OP1) | Gibt es einen Grund für d = 2 der Zählfläche von M? Kern-Leiter g_m(j) = h(m, 2j), Casimir-Fläche, Moran-Dimension D_m. a Konsistenz, b1 Auszeichnung von d = 2, b2 weitere Treffer (β, D_P), c Bestandsstelle | nur umbenannt (nach Wortlaut; a erfüllt, b1, b2, c nicht erfüllt) |

Kern:
- **a erfüllt (nicht blind):** m = 2 gibt Gewicht 2, D_2 = γ_L = 1,864699764609 (β = β_sym) ≤ 2 < D_3(Moran, w = 3) = 2,268794; Kern-Leiter und Moran-Packung stimmen bei m = 2 überein.
- **Kern-Leiter:** D_1 = 0, D_2 = 1,864699764609, D_3 = 2,578510636112, D_4 = 3,064389925270, D_5 = 3,438027321510, D_6 = 3,743397358070; in (m − 1, m] für m = 2, 3, 4, nicht für m = 1, 5, 6.
- **b1 nicht erfüllt:** „Zählfläche = Zählkern“ zeichnet d = 2 nicht aus, jede Kern-Leiter passt in ihre Dimension (D_m ≤ m), füllt sie aber nie.
- **b2 nicht erfüllt:** β(D_3) = 0,664, |D_3 − D_P| = 0,427; β(D_4) = 0,713, Abstand 0,913.
- **c nicht erfüllt:** keine Bestandsstelle liest die Zähldimension als Kern-Dimension (r29.3: Dimensionsleiter ℝ¹/ℝ²/ℝ³ als Raum; H474: die 2 als Zahl der Kern-Moden, getrennt).
- **Gesetzt:** Abbildung Grad k = 2j, Casimir-Fläche, Packregel, C1. **Rückwärts bestimmt:** nichts. Möglicher Folgetest: warum zählt M nur den Kern (C1) und nicht einen 3- oder 4-dimensionalen Teilraum?
- **Werkzeuge:** Python (`k891_test_h618.py`, Ausgabe `k891_out.txt`), Wolfram Language (`k891b_gegenprobe.wl`, Ausgabe `k891b_out.txt`, gleich auf 15 Stellen); Qiskit nicht eingesetzt, kein HDL/MMA-Vergleich (`RUN_TAPE` nicht geändert). Modell: Hypothese, Vorab, Rechnung und Urteil Claude Opus 5.5 (claude-opus-5-5), Rundentext und Einbau Claude Sonnet (Subagent); Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.14.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt, Artikel (Preprint, „One Object, Three Frames“, QAM-Paper) für diese Runde nicht nachgezogen. Nächste Runde: v5-r129; nächste freie Nummern voraussichtlich H619, k892 (vor Vergabe gegen main und offene Zweige prüfen).
