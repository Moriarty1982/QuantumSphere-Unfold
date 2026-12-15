# v5-r114: Zeitumkehr C als Strafe (H604)

Runde ohne eigene Rechnung. Festgehalten wird ein Test vom 15.12.2026 aus dem Strang OP1: H604 (k877, Vorab-Notiz Commit cf51211d vor der Rechnung), Folgetest aus H602 (v5-r110) und H603 (v5-r111). Register v5.9.0 bis v5.14.0 (v5-r113) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich; kein Eintrag konnte fallen, „Kompensator als Strafe auf das Feld“ bleibt gesetzt). Rundentext: Label `sec:v5-r114-time-reversal-penalty`, Teil v5-r114.1, angehängt an `sources/research/parts/v5-research-layers.tex` hinter v5-r113. Der Rundentext wurde im Cloud-Container nicht mit LaTeX gebaut; geprüft wurden nur Klammer- und Umgebungs-Balance und die Eindeutigkeit der Labels.

Ordner (unter `notes/research/`): `zeitumkehr_strafe_h604/` (H604, k877, k877b).

| Teil | Test | Inhalt | Urteil |
|---|---|---|---|
| r114.1 | H604 (k877, OP1) | Trägt die Strafe λ‖F − C F̄‖² mit der Zeitumkehr C = C16 den Deckel der Stelle beim Bestandswinkel? a Zerlegung (Verstimmung 2λ plus Paarkopplung M = C16, \|g\| = 2λ), b Deckelwinkel (nur θ ∈ π/2 + πℤ, kein Bestandswinkel), c Kern (Fixstrahlen 0°/90°, nicht 45°), d Bestand (C16 tauscht Kompensator- und Partnerport, keine Fundstelle setzt C als Strafe), e Zusatz (C16 = −J_B(π/2), die C-Strafe ist die gedrehte J_B-Strafe aus H602) | nur umbenannt (nach Wortlaut der Vorab-Regel; Erwartung der Handrechnung bestätigt, nicht blind) |

Kern:
- **Hergeleitet (exakt, zwei Werkzeuge):** Zerlegung, C16 = −S(π/2) J_B S(π/2)ᵀ, Deckelmenge π/2 + πℤ, Kernwirkung diag(1, −1), Klein-Relationen {C16, J_B} = {C16, X} = 0, [C16, J_L] = 0.
- **Gesetzt:** „Kompensator als Strafe auf das Feld“ (H600), der Winkel der Stelle (θ = 0 mit J_B oder θ = π/2 mit C), T-Vorzeichen (H77 Lesart B), u² = 0.
- **Nicht blind:** die Handrechnung hatte die Erwartung (C-Strafe = gedrehte J_B-Strafe) vorab; blind waren die Zahlenwerte der Gitterprüfungen.
- **Nachträglich (kein Befund):** stabiles Band der C-Strafe bei λ = ½ für θ/π ∈ [⅓, ⅔] (J_B-Strafe [−⅙, ⅙]), Ränder bei den Baumwerten; λ-Abhängigkeit nicht untersucht.
- **Rückwärts bestimmt:** nichts.
- **Python:** 5 PASS, 2 FAIL (Kriterien b und c, keine Rundungsschwellen); Wolfram W0–W3.
- **Möglicher Folgetest (Entscheidung des Autors):** liegt der Rand des stabilen Bandes für jedes λ bei π/6 bzw. π/3? Ein Grund für den Winkel der Stelle müsste von außerhalb der G-Bahn kommen.
- **Benannte Grenzen:** 10 zufällige Richtungen, Gitter 2400 Punkte, λ ∈ {½, 1}; Jordan-Zählung mit Rang-Toleranz 10⁻⁶; Fundstellensuche nach fester Begriffsliste.

Werkzeuge: Python als Hauptrechnung (`k877_test_h604.py`), Wolfram Language als Gegenprobe (`k877b_gegenprobe.wl`, W0–W3 exakt); Qiskit nicht eingesetzt, kein HDL/MMA-Vergleich (`RUN_TAPE` nicht geändert). Modell: Hypothese, Vorab, Rechnung und Urteil Claude Opus 5.5, Rundentext und Einbau Claude Sonnet (Subagent); Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.14.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt, Artikel (Preprint, „One Object, Three Frames“, QAM-Paper) für diese Runde nicht nachgezogen. Nächste Runde: v5-r115; nächste freie Nummern voraussichtlich H605, k878 (vor Vergabe gegen main und offene Zweige prüfen).
