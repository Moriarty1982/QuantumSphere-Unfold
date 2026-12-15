# v5-r127: Zähl-Leiter für beide Nähen (H617)

Runde ohne eigene Rechnung. Festgehalten wird ein Test vom 15.12.2026 aus dem Strang OP1: H617 (k890, Vorab-Notiz Commit c22b680c vor der Rechnung), Folgetest aus H616, Wahl des Autors („Beide Nähen blind testen“). Register v5.9.0 bis v5.14.0 (v5-r113) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich; kein Eintrag konnte fallen). Rundentext: Label `sec:v5-r127-two-nearnesses-ladder`, Teil v5-r127.1, angehängt an `sources/research/parts/v5-research-layers.tex` hinter v5-r126. Der Rundentext wurde im Cloud-Container nicht mit LaTeX gebaut; geprüft wurden nur Klammer- und Umgebungs-Balance und die Eindeutigkeit der Labels.

Ordner (unter `notes/research/`): `zwei_naehen_leiter_h617/` (H617, k890, k890b).

| Teil | Test | Inhalt | Urteil |
|---|---|---|---|
| r127.1 | H617 (k890, OP1) | Erklärt eine geometrische Leiter γ_s = (β_sym/2)(√3/2)^{1−s} der Zählpunkte über der Gewichtsfamilie g_s(j) = 2^{1−s}(2j + 1)^s beide Nähen und sagt sie s = 2, ½, −1 voraus? a Konsistenz, b blinde Abstände (Fenster 3·10⁻³), c Bestandsstelle, d Kontrolle mit glatter Fläche | trägt teilweise nach Wortlaut (1 von 3 Treffern), in der Sache widerlegt |

Kern:
- **a erfüllt:** γ_0 = γ_M = 0,237532957965921 und γ_1 = γ_P = 0,274066858232830 aus der Familie reproduziert.
- **b, 1 von 3 Treffern:** s = 2: γ = 0,315573143042 gegen 0,317199494711, δ = 5,13·10⁻³ (kein Treffer); s = ½: 0,255109196782 gegen 0,255639779555, δ = 2,08·10⁻³ (Treffer); s = −1: 0,206981795002 gegen 0,206027115365, δ = 4,63·10⁻³ (kein Treffer). Quotient je halber Stufe 1,0612 über ein Maximum 1,07431 (s = 1) auf 1,0684, die Leiter verlangt 1,07457: keine geometrische Folge.
- **Mangel der Vorab-Notiz:** der einzige Treffer s = ½ liegt zwischen den Ankern (Interpolation) und hätte ausgenommen werden müssen. Lehre: bei Leiter- und Interpolationstests nur Vorhersagen außerhalb der Anker als blind werten.
- **c nicht erfüllt:** keine Bestandsstelle führt eine Gewichtsfamilie zwischen M und P oder einen Quotienten √3/2 der Zählpunkte.
- **d (Kontrolle, nicht blind):** mit glatter Fläche j + ½ gilt γ_M = ln 2/π, β = 1/√3, 2γ_P/β = 0,8927, γ_M/γ_P = 0,8562; beide Nähen verschwinden.
- **Gesetzt:** Gewichtsfamilie, Leiterform E, Fenster. **Rückwärts bestimmt:** nichts.
- **Werkzeuge:** Python (`k890_test_h617.py`, Ausgabe `k890_out.txt`), Wolfram Language (`k890b_gegenprobe.wl`, Ausgabe `k890b_out.txt`, Python und Wolfram gleich auf 15 Stellen); Qiskit nicht eingesetzt, kein HDL/MMA-Vergleich (`RUN_TAPE` nicht geändert). Modell: Hypothese, Vorab, Rechnung und Urteil Claude Opus 5.5 (claude-opus-5-5), Rundentext und Einbau Claude Sonnet (Subagent); Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.14.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt, Artikel (Preprint, „One Object, Three Frames“, QAM-Paper) für diese Runde nicht nachgezogen. Nächste Runde: v5-r128; nächste freie Nummern voraussichtlich H618, k891 (vor Vergabe gegen main und offene Zweige prüfen).
