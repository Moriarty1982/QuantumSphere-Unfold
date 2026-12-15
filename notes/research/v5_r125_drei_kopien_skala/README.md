# v5-r125: Drei Kopien je Skala (H615)

Runde ohne eigene Rechnung. Festgehalten wird ein Test vom 15.12.2026 aus dem Strang OP1: H615 (k888, Vorab-Notiz Commit 97b13ade vor der Rechnung), Anschluss an H610/H611, Wahl des Autors. Register v5.9.0 bis v5.14.0 (v5-r113) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich; kein Eintrag konnte fallen). Rundentext: Label `sec:v5-r125-three-copies-per-scale`, Teil v5-r125.1, angehängt an `sources/research/parts/v5-research-layers.tex` hinter v5-r124. Der Rundentext wurde im Cloud-Container nicht mit LaTeX gebaut; geprüft wurden nur Klammer- und Umgebungs-Balance und die Eindeutigkeit der Labels.

Ordner (unter `notes/research/`): `drei_kopien_skala_h615/` (H615, k888, k888b).

| Teil | Test | Inhalt | Urteil |
|---|---|---|---|
| r125.1 | H615 (k888, OP1) | Welche Fläche trägt drei Kopien je Skala? L1 Inventar der Flächen und Kopienzahl w_max aus der Moran-Form D_w, L2 Ablesungen (β, Wörterbuch aus H614); a Rechnung, b1 Ziele und Fenster A, b2 Abstand zu Bestandszahlen, c Bestandsstelle | nur umbenannt nach Wortlaut (a erfüllt, b1, b2 und c nicht erfüllt); Erwartung bestätigt, nicht blind |

Kern:
- **Hergeleitet (zwei Werkzeuge, 12 Stellen):** D_w: w = 1: 1,268493; 2: 1,864700 (= γ_L); 3: 2,268794; 4: 2,576858; 5: 2,826617; 6: 3,037014; D_P = 2,151501. In der festen Liste trägt genau 1 + δ_J = 2,2962 drei Kopien (Abstand 0,0274 über D_3); Koch-Fläche d_K, D_P, d = 2 tragen 2; 1 + log₂ 3 und 2δ_J tragen 4; d = 3 und 1 + D_M tragen 5; 1 + D_P trägt 6. „Drei Kopien“ heißt „Fläche im Band [2,2688; 2,5769)“.
- **b1 nicht erfüllt:** β(D_3) = 0,623020 weit über Fenster A; t/T = 0,623020 (= β, Identität tanh(½ arcosh q) = √((q − 1)/(q + 1))), t/M = 0,312668 (λ = 0,156334), t/P = 0,162896 (λ = 0,081448); kein Ziel (t ∈ {½, 1}, λ ∈ {¼, ½}) innerhalb 10⁻³, 0 Treffer; das Nullmodell ist gegenstandslos.
- **b2 nicht erfüllt:** kleinster Abstand 6,9·10⁻³ (D_3 − d_K, aus H610).
- **c nicht erfüllt:** keine Bestandsstelle liest die drei G₂-Kopien (H237) oder ψ als Kopien je Skala der Zählgleichung („Kopie = Generation“); keine Zählfläche mit d im Band; die Julia-Menge nur als Randauslese bzw. Diagnose (k249, H611).
- **Nachträglich, kein Befund:** t/T = β(D); das H614-Wörterbuch gegen T und die Moran-Ablesung β² = (D − 1)/(D + 1) sind dieselbe Formel.
- **Gesetzt:** Packbedingung für nicht ganzes d (heuristisch), Liste der Flächen, Ablesungen. **Rückwärts bestimmt:** nichts.
- **Werkzeuge:** Python (`k888_test_h615.py`, Ausgabe `k888_out.txt`), Wolfram Language (`k888b_gegenprobe.wl`, Ausgabe `k888b_out.txt`); Qiskit nicht eingesetzt, kein HDL/MMA-Vergleich (`RUN_TAPE` nicht geändert). Modell: Hypothese, Vorab, Rechnung und Urteil Claude Opus 5.5, Rundentext und Einbau Claude Sonnet (Subagent); Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.14.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt, Artikel (Preprint, „One Object, Three Frames“, QAM-Paper) für diese Runde nicht nachgezogen. Nächste Runde: v5-r126; nächste freie Nummern voraussichtlich H616, k889 (vor Vergabe gegen main und offene Zweige prüfen).
