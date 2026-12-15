# v5-r109: Mittelfeld der Kompensator-Quartik um ein Kondensat (H601)

Runde ohne eigene Rechnung. Festgehalten wird ein Test vom 15.12.2026 aus dem Strang OP1: H601 (k874, Vorab-Notiz Commit fb06ae24 vor der Rechnung), Folgetest aus H600 (v5-r108). Register v5.9.0 bis v5.13.0 (v5-r78) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich; kein Eintrag konnte fallen, „Kompensator als Strafe auf das Feld“ bleibt gesetzt). Rundentext: Label `sec:v5-r109-mean-field-compensator`, Teil v5-r109.1, angehängt an `sources/research/parts/v5-research-layers.tex` hinter v5-r108. Der Rundentext wurde im Cloud-Container nicht mit LaTeX gebaut; geprüft wurden nur Klammer- und Umgebungs-Balance und die Eindeutigkeit der Labels.

Ordner (unter `notes/research/`): `mittelfeld_kompensator_h601/` (H601, k874, k874b; Lauf 1 als `k874_out_lauf1.txt` stehen gelassen).

| Teil | Test | Inhalt | Urteil |
|---|---|---|---|
| r109.1 | H601 (k874, OP1) | Trägt das Mittelfeld der Kompensator-Quartik V = μ²\|F\|² + α₀\|F\|⁴ − g(\|F\|⁴ + (Re FᵀJ_BF)²) (H387) um ein Kondensat die Strafform aus H600? (a) Lesart L1 (Bestand, 𝓗_C hermitesch, ℂ-linear): antilinearer Teil nur Rang 2, keine Projektorform, kein Jordan-Block (0/20); (b) Lesart L2 (J_B antilinear): Minimum bei J_B F̄₀ = ±F₀ (50/50), Hesse-Form = Strafform mit Verstimmung = Paarstärke m = 2gr² aus der Stationarität plus Rang-1-Radialmode mit Gewicht 2(α₀ − 2g)r² = −μ², die die Stelle in Z2 instabil macht (max Re 0,47–0,90 bei θ = 0, 60 Fälle; Wolfram 0,471284491064), Projektor allein stabil mit Jordan-Blöcken, Radialmode nicht abschaltbar; (c) Bestand: c1 𝓗_C hermitesch (erfüllt), c2 keine Fundstelle für L2, c3 kein α₀ > 2g und kein Kondensat (H387) | widerlegt (nach Wortlaut der Vorab-Regel; Kriterium b nicht erfüllt) |

Kern:
- **Hergeleitet:** L2-Minimum und Hesse-Form mit Radialmode (nicht blind, exakt, Wolfram W1); Instabilität durch die Radialmode (blind, numerisch und Wolfram 40 Stellen); L1 ohne Projektorform und ohne Jordan-Block.
- **Gesetzt:** die Hebung L2, α₀ > 2g, μ² < 0 (nicht im Bestand).
- **Nachträglich (Erkundung, nicht in der Vorab-Notiz):** Nachtrag N1 (exakt projiziertes Kondensat, Rest 10⁻¹⁵), N2/N3 (Projektor allein und Radialteil allein stabil, beide zusammen instabil; Schwelle ε* 0,06–0,53 des Bestandswerts, Bestandswert ε = 1 darüber), θ ≠ 0 alle instabil.
- **Rückwärts bestimmt:** nichts.
- **Python:** 5 PASS, 2 FAIL. b2 nur Rundungsschwelle 10⁻⁸ am BFGS-Minimum (Rest 1,8·10⁻⁷), exakt widerlegt durch N1 und Wolfram; b3 echte Instabilität. Lauf 1 hatte eine fehlerhafte Jordan-Zählung in Teil a (20/20 statt 0/20), berichtigt in Lauf 2, Lauf 1 bleibt stehen.
- **Möglicher Folgetest (Entscheidung des Autors):** Kondensat mit festem Betrag (Zwangsbedingung |F| = r, σ-Modell-artig, ohne Radialmode); steht eine solche Bedingung im Bestand?
- **Benannte Grenzen:** ein Impulspaar (k, −k), |k| = 1, keine Raumstruktur; Teil a nur Kondensate vom reellen Rang 2; die Fundstellensuche für c2 und c3 war eine Textsuche.

Werkzeuge: Python als Hauptrechnung (`k874_test_h601.py`), Wolfram Language als Gegenprobe (`k874b_gegenprobe.wl`, W0–W3 exakt); Qiskit nicht eingesetzt, kein HDL/MMA-Vergleich (`RUN_TAPE` nicht geändert). Modell: Hypothese, Vorab, Rechnung und Urteil Claude Opus 5.5, Rundentext und Einbau Claude Sonnet (Subagent); Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.13.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt, Artikel (Preprint, „One Object, Three Frames“, QAM-Paper) für diese Runde nicht nachgezogen. Nächste Runde: v5-r110; nächste freie Nummern voraussichtlich H602, k875 (vor Vergabe gegen main und offene Zweige prüfen).
