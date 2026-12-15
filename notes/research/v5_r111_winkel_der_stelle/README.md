# v5-r111: Winkel der Stelle (H603)

Runde ohne eigene Rechnung. Festgehalten wird ein Test vom 15.12.2026 aus dem Strang OP1: H603 (k876, Vorab-Notiz Commit f2bdcd66 vor der Rechnung), Folgetest aus H602 (v5-r110). Register v5.9.0 bis v5.13.0 (v5-r78) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich; kein Eintrag konnte fallen, „Kompensator als Strafe auf das Feld“ bleibt gesetzt). Rundentext: Label `sec:v5-r111-site-angle`, Teil v5-r111.1, angehängt an `sources/research/parts/v5-research-layers.tex` hinter v5-r110. Der Rundentext wurde im Cloud-Container nicht mit LaTeX gebaut; geprüft wurden nur Klammer- und Umgebungs-Balance und die Eindeutigkeit der Labels.

Ordner (unter `notes/research/`): `winkel_der_stelle_h603/` (H603, k876, k876b, k876c).

| Teil | Test | Inhalt | Urteil |
|---|---|---|---|
| r111.1 | H603 (k876, OP1) | Legt eine Bestandsgröße den Winkel θ der Stelle auf πℤ fest oder macht sie ihn bedeutungslos? K1 Zeitumkehr C16 (Familie der Einheiten geschlossen für (π/2)ℤ, nicht πℤ), K2 Tiefe k ∥ e₈ (θ fällt heraus, feste Strafe trägt den Deckel für jedes θ, nur auf der Achse), K3 Kompensator längs der G-Drift (Spektrum {2 − 2cos θ ×28, 2 − 2cos 3θ ×4}, Null nur bei 2πℤ), K4 Kopien kπ/3 (nur m = 0, 3); b: keine Fundstelle legt die Stelle längs der Tiefe oder die C-Abgeschlossenheit des Paars fest (H345 betrifft den HC-Schritt, H559: Tiefe kommt in der Stelle nicht vor) | trägt teilweise (nach Wortlaut der Vorab-Regel, über K2), in der Sache nur verschoben |

Kern:
- **Hergeleitet (exakt, zwei Werkzeuge):** C-Wirkung auf D_θ (θ → −θ, k₈ → −k₈); θ-Freiheit der Stelle auf der Tiefen-Achse; Spektrum der Kompensator-Energie längs der G-Drift (Raten ½ und 3/2).
- **Gesetzt:** „Kompensator als Strafe auf das Feld“ (H600), der Winkel der Stelle θ = 0 bzw. gleichwertig die Lesart „Stelle längs der Tiefe (k ∥ e₈)“, T-Vorzeichen (H77 Lesart B), u² = 0.
- **Nicht blind:** K2 und die Grundform von K1 standen per Handrechnung fest; blind waren die Mengen in K1/K3, die Robustheit a5 (Querkomponente) und die Fundstellen b.
- **Nachträglich (k876c, ohne Vorab-Notiz):** Jordan-Blöcke nur auf der Achse (ab ε = 10⁻³π 0/0 für θ ≠ 0; bei θ = 0 bleibt 16/32 für jedes ε).
- **Rückwärts bestimmt:** nichts.
- **Python:** 5 PASS, 2 FAIL; die zwei FAIL sind die falschen Vorab-Mengen (a1′ (π/2)ℤ statt πℤ, a3 2πℤ statt πℤ), keine Rundungsschwellen.
- **Möglicher Folgetest (Entscheidung des Autors):** Stelle längs der Tiefe bauen: trägt der HC-Schritt H345 das M–T-Paar der Stelle mit Deckel, und gibt ½ ln 3 die fehlende Zahl ε (H559)?
- **Benannte Grenzen:** Querrichtungen zufällig (8 Stück), λ = ½ für a5; Jordan-Zählung mit Rang-Toleranz 10⁻⁶; C nur als C16 (linear), keine antilineare Zeitumkehr in Z2 als Strafe gerechnet; Fundstellensuche nach fester Begriffsliste.

Werkzeuge: Python als Hauptrechnung (`k876_test_h603.py`), Wolfram Language als Gegenprobe (`k876b_gegenprobe.wl`, W0–W2 exakt), Nachtrag `k876c_nachtrag.py`; Qiskit nicht eingesetzt, kein HDL/MMA-Vergleich (`RUN_TAPE` nicht geändert). Modell: Hypothese, Vorab, Rechnung und Urteil Claude Opus 5.5, Rundentext und Einbau Claude Sonnet (Subagent); Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.13.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt, Artikel (Preprint, „One Object, Three Frames“, QAM-Paper) für diese Runde nicht nachgezogen. Nächste Runde: v5-r112; nächste freie Nummern voraussichtlich H604, k877 (vor Vergabe gegen main und offene Zweige prüfen).
