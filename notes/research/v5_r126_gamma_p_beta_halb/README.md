# v5-r126: γ_P ≈ β_sym/2 (H616)

Runde ohne eigene Rechnung. Festgehalten wird ein Test vom 15.12.2026 aus dem Strang OP1: H616 (k889, Vorab-Notiz Commit 52b7438e vor der Rechnung), Folgetest aus H614, Wahl des Autors. Register v5.9.0 bis v5.14.0 (v5-r113) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich; kein Eintrag konnte fallen). Rundentext: Label `sec:v5-r126-gamma-p-half-beta`, Teil v5-r126.1, angehängt an `sources/research/parts/v5-research-layers.tex` hinter v5-r125. Der Rundentext wurde im Cloud-Container nicht mit LaTeX gebaut; geprüft wurden nur Klammer- und Umgebungs-Balance und die Eindeutigkeit der Labels.

Ordner (unter `notes/research/`): `gamma_p_beta_halb_h616/` (H616, k889, k889b, k889c).

| Teil | Test | Inhalt | Urteil |
|---|---|---|---|
| r126.1 | H616 (k889, OP1) | Ist γ_P ≈ β_sym/2 mehr als Zufall? a Zahlen und Abstände, b1 Katalog gegen Nullmodell, b2 gezielte Frage (Zahl der P-Zählung ≈ Faktor × Zahl von M), c Bestandsstelle; Nachtrag k889c (nachträglich) unabhängiger Katalog | trägt teilweise nach Wortlaut (über b1), in der Sache kein Befund |

Kern:
- **a erfüllt (30 Stellen, mpmath und Wolfram):** γ_T = 0,127384023140948, γ_M = 0,237532957965921, γ_P = 0,274066858232830, β_sym = 0,549405640974529; r₀ = |2γ_P/β_sym − 1| = 2,3151·10⁻³, r₁ = |2γ_M/(√3 γ_P) − 1| = 7,756·10⁻⁴. Keine Identität.
- **b1 nach Wortlaut erfüllt, überzeichnet:** Katalog {γ_T, γ_M, γ_P, β_sym, γ_L, ½ ln 3, D_P} mit 17 Faktoren, 9 geordnete Paare im Abstand ≤ r₀, Nullmodell (2000 Zufallskataloge, Saat 616) Mittel 0,82, p₀ = 0,0000. Mangel der Vorab-Notiz: eingebaute Kopplungen (D_X = γ_X/γ_T exakt; ½ ln 3 steht im Bestand wegen seiner Nähe zu β_sym, H271), die das Nullmodell nicht hat.
- **Nachtrag k889c (nachträglich, ohne Vorab):** unabhängiger Katalog {γ_T, γ_M, γ_P, β_sym}: N_real = 3, p₀′ = 0,0055; eine einzelne Nähe hätte p = 0,12. Selten ist nur die Häufung zweier Nähen, beide nachträglich unter vielen Kombinationen bemerkt (H614).
- **b2 nicht erfüllt:** kleinster realer Abstand 7,75·10⁻⁴ (γ_P ≈ (2/√3)γ_M), zufälliges γ_P in [0,1; 1] trifft mindestens so nah in p₂ = 0,076 (Schwelle 0,01).
- **c nicht erfüllt:** keine Bestandsstelle verbindet die P-Zählung (alle 2j + 1, „P zählt alles“ gesetzt) mit der Rapidität von M oder der Rate der Strafe.
- **Gesetzt:** Katalog, Faktorliste, Nullmodell-Verteilung. **Rückwärts bestimmt:** nichts.
- **Werkzeuge:** Python (`k889_test_h616.py`, `k889c_nachtrag.py`, Ausgaben `k889_out.txt`, `k889c_out.txt`), Wolfram Language (`k889b_gegenprobe.wl`, Ausgabe `k889b_out.txt`); Qiskit nicht eingesetzt, kein HDL/MMA-Vergleich (`RUN_TAPE` nicht geändert). Modell: Hypothese, Vorab, Rechnung und Urteil Claude Opus 5.5, Rundentext und Einbau Claude Sonnet (Subagent); Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.14.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt, Artikel (Preprint, „One Object, Three Frames“, QAM-Paper) für diese Runde nicht nachgezogen. Nächste Runde: v5-r127; nächste freie Nummern voraussichtlich H617, k890 (vor Vergabe gegen main und offene Zweige prüfen).
