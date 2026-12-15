# v5-r110: Mitgedrehte Strafe J_B(θ) im Bestand (H602)

Runde ohne eigene Rechnung. Festgehalten wird ein Test vom 15.12.2026 aus dem Strang OP1: H602 (k875, Vorab-Notiz Commit d6510929 vor der Rechnung), Folgetest aus H597/H600 (v5-r104, v5-r108). Register v5.9.0 bis v5.13.0 (v5-r78) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich; kein Eintrag konnte fallen, „Kompensator als Strafe auf das Feld“ bleibt gesetzt). Rundentext: Label `sec:v5-r110-rotated-penalty`, Teil v5-r110.1, angehängt an `sources/research/parts/v5-research-layers.tex` hinter v5-r109. Der Rundentext wurde im Cloud-Container nicht mit LaTeX gebaut; geprüft wurden nur Klammer- und Umgebungs-Balance und die Eindeutigkeit der Labels.

Ordner (unter `notes/research/`): `strafe_mitgedreht_h602/` (H602, k875, k875b, k875c).

| Teil | Test | Inhalt | Urteil |
|---|---|---|---|
| r110.1 | H602 (k875, OP1) | Ist die mit θ mitgedrehte Strafe J_B(θ) = S(θ) J_B S(θ)ᵀ im Bestand begründet? (a) formal: Strafe = 2λ + Vanti(J_B(θ), −2λ) für 12 θ, stabil in 480 Läufen, Wolfram θ = π/3: charpoly (1 + x²)³², dim ker(A − i) = 16, dim ker(A − i)² = 32 (nicht blind, Konjugation); (b) beim Bestandswinkel (Im/Re, Baum und gemessenes φ): b1 [J_B(θ), X] ≠ 0 (Norm 4,2–6,5, θ = π/3 exakt √42), b2/b3 J_B(θ) auf dem Kern = Spiegelung am Strahl 45° − 3θ/2, Fixstrahlen nur beim Re-Baumwert bei 45°/135°; (c) c1 keine Fundstelle mit mitgedrehtem Frame-Tausch, c2 keine Fundstelle legt den Winkel der Stelle auf πℤ | widerlegt (nach Wortlaut der Vorab-Regel) |

Kern:
- **Hergeleitet (exakt, zwei Werkzeuge):** Strafe mit J_B(θ) ≅ Strafe mit J_B bei θ = 0 (Konjugation mit S(θ)); Kern-Wirkung von J_B(θ) als Spiegelung an 45° − 3θ/2; Unverträglichkeit mit der festen Klein-Gruppe für θ ∉ πℤ.
- **Gesetzt:** „Kompensator als Strafe auf das Feld“ (H600), der Winkel der Stelle (θ = 0), T-Vorzeichen (H77 Lesart B), u² = 0.
- **Nachträglich (k875c, ohne Vorab-Notiz):** feste Strafe über θ: Deckel nur bei θ = 0 und π, für kleine |θ| (bis etwa 0,17π bei λ = ½) stabil ohne Jordan-Block, darüber instabil; mitgedreht bei allen 25 Rasterwerten 16/32.
- **Rückwärts bestimmt:** nichts.
- **Python:** 4 PASS, 4 FAIL; die vier FAIL sind die b-Prüfungen (je Sektor und Wert), keine Rundungsschwellen.
- **Möglicher Folgetest (Entscheidung des Autors):** Hat die Stelle einen eigenen Winkel (Wand, Kräuselung H280, Kopien bei kπ/3; Kern-Sektor span{1, e₈})?
- **Benannte Grenzen:** Bestandswinkel nur als θ = 2δ der Leptonen (Baumwert und gemessenes φ); Stabilität numerisch über Zufallsrichtungen, exakt nur bei θ = π/3; Fundstellensuche nach fester Begriffsliste.

Werkzeuge: Python als Hauptrechnung (`k875_test_h602.py`), Wolfram Language als Gegenprobe (`k875b_gegenprobe.wl`, W0–W3 exakt), Nachtrag `k875c_nachtrag.py`; Qiskit nicht eingesetzt, kein HDL/MMA-Vergleich (`RUN_TAPE` nicht geändert). Modell: Hypothese, Vorab, Rechnung und Urteil Claude Opus 5.5, Rundentext und Einbau Claude Sonnet (Subagent); Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.13.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt, Artikel (Preprint, „One Object, Three Frames“, QAM-Paper) für diese Runde nicht nachgezogen. Nächste Runde: v5-r111; nächste freie Nummern voraussichtlich H603, k876 (vor Vergabe gegen main und offene Zweige prüfen).
