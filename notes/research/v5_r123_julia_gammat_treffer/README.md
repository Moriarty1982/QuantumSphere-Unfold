# v5-r123: γ_T-Treffer der Julia-Rate (H613)

Runde ohne eigene Rechnung. Festgehalten wird ein Test vom 15.12.2026 aus dem Strang OP1: H613 (k886, Vorab-Notiz Commit 58edf483 vor der Rechnung), Folgetest zu H612 (v5-r122). Register v5.9.0 bis v5.14.0 (v5-r113) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich; kein Eintrag konnte fallen). Rundentext: Label `sec:v5-r123-julia-gamma-t-hit`, Teil v5-r123.1, angehängt an `sources/research/parts/v5-research-layers.tex` hinter v5-r122. Der Rundentext wurde im Cloud-Container nicht mit LaTeX gebaut; geprüft wurden nur Klammer- und Umgebungs-Balance und die Eindeutigkeit der Labels.

Ordner (unter `notes/research/`): `julia_gamma_t_treffer_h613/` (H613, k886, k886b).

| Teil | Test | Inhalt | Urteil |
|---|---|---|---|
| r123.1 | H613 (k886, OP1) | Ist der Treffer \|μ\|^{1/3} = 0,2503626 bei γ_T aus H612 eine Identität oder Zufall? T1 exakter Wert bei γ_T, T2 das γ* mit \|μ\| = 1/64, Nullmodell 5000 γ in [0,05; 0,40]; a Rechnung, b1 Identität, b2 p_global ≤ 0,01, c Bestandsstelle | widerlegt nach Wortlaut (b1 nicht erfüllt, b2 knapp nicht erfüllt, c nicht erfüllt) |

Kern:
- **Hergeleitet (zwei Werkzeuge, 30 Stellen):** γ_T = ln 2/(π√3) = 0,127384023140948; \|μ(γ_T)\| = 0,0156930869874595; \|μ\|^{1/3} = 0,2503626044, Abstand zu ¼ 3,626·10⁻⁴; γ* (\|μ\| = 1/64) = 0,127193053179998, γ* − γ_T = −1,9097·10⁻⁴ (relativ −0,15 %).
- **b1 nicht erfüllt:** keine Identität. **b2 knapp nicht erfüllt:** Nullmodell Saat 613, 18 Treffer, 223 nicht konvergiert (als kein Treffer gezählt), p₁ = 0,0036, p_global = 0,0108 gegen 0,01.
- **c nicht erfüllt:** keine Bestandsstelle verbindet Multiplikator oder Zyklus-Rate der Julia-Abbildung mit Strafe, Kompensator, λ oder \|k\|.
- **Gesetzt:** die zwölf Ablesungen und drei Ziele aus H612, das Nullmodell, die Lesart „Iterationsschritt = Einheit 1/\|k\|“. **Rückwärts bestimmt:** nichts.
- **Werkzeuge:** Python (`k886_test_h613.py`, Ausgabe `k886_out.txt`), Wolfram Language (`k886b_gegenprobe.wl`, Ausgabe `k886b_out.txt`); Qiskit nicht eingesetzt, kein HDL/MMA-Vergleich (`RUN_TAPE` nicht geändert). Modell: Hypothese, Vorab, Rechnung und Urteil Claude Opus 5.5, Rundentext und Einbau Claude Sonnet (Subagent); Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.14.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt, Artikel (Preprint, „One Object, Three Frames“, QAM-Paper) für diese Runde nicht nachgezogen. Nächste Runde: v5-r124; nächste freie Nummern voraussichtlich H614, k887 (vor Vergabe gegen main und offene Zweige prüfen).
