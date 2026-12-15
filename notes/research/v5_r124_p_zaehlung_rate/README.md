# v5-r124: P-Zählung als Rate der Strafe (H614)

Runde ohne eigene Rechnung. Festgehalten wird ein Test vom 15.12.2026 aus dem Strang OP1: H614 (k887, Vorab-Notiz Commit 8ba6bad7 vor der Rechnung), Folgetest zu H613 (v5-r123). Register v5.9.0 bis v5.14.0 (v5-r113) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich; kein Eintrag konnte fallen). Rundentext: Label `sec:v5-r124-p-counting-penalty-rate`, Teil v5-r124.1, angehängt an `sources/research/parts/v5-research-layers.tex` hinter v5-r123. Der Rundentext wurde im Cloud-Container nicht mit LaTeX gebaut; geprüft wurden nur Klammer- und Umgebungs-Balance und die Eindeutigkeit der Labels.

Ordner (unter `notes/research/`): `p_zaehlung_rate_h614/` (H614, k887, k887b).

| Teil | Test | Inhalt | Urteil |
|---|---|---|---|
| r124.1 | H614 (k887, OP1) | Gibt die Zählung am Lichtpunkt (γ_P) eine Rate der Strafe? P1 Wörterbuch cosh 2ε = Verhältnis, t = tanh ε, λ = t/2 (Kontrolle M/T, P/T, P/M), P2 HC von P als Strafe, P3 direkte Ablesungen; a Rechnung, b Ziele t = 1, λ = ¼, ½, b2 Zusatzkriterium, c Bestandsstelle | widerlegt nach Wortlaut (b, b2 und c nicht erfüllt); Erwartung der Handrechnung bestätigt, nicht blind |

Kern:
- **Hergeleitet (zwei Werkzeuge, 12 Stellen):** γ_T = 0,127384023140948, γ_M = 0,237532957965921, γ_P = 0,274066858232830; Kontrolle M/T t = 0,549405640975 = β_sym; P/T r = 2,15150103973, t = 0,604468174270, λ = 0,302234; P/M t = 0,267228534233, λ = 0,133614; kein Ziel (t = 1, λ = ¼, ½) innerhalb 10⁻³.
- **P2 exakt:** der HC von P nimmt je Spin alle 2j + 1 Zustände an, der Projektor ist die Eins, die Strafe λ‖(1 − P_P)F‖² verschwindet für jedes λ (kein Paarteil, kein Jordan-Block). Der Lichtpunkt bei t = 1 braucht unendliche Rapidität, die P-Zählung gibt ein endliches Verhältnis (bekannte Restspannung: HC von P ist kein Grenzwert).
- **c nicht erfüllt:** keine Bestandsstelle verbindet die P-Zählung mit λ, |k|, Strafe oder Kompensator-Gewicht.
- **Nachträglich, kein Befund, nicht geprüft:** γ_P liegt 6,4·10⁻⁴ neben β_sym/2 = 0,274703, γ_M/γ_P = 0,866697 liegt 6,7·10⁻⁴ neben √3/2; bei vielen Kombinationen wahrscheinlich Zufall.
- **Gesetzt:** Zuordnung „P zählt alles“, Wörterbuch cosh 2ε = Verhältnis, t = 2λ. **Rückwärts bestimmt:** nichts.
- **Werkzeuge:** Python (`k887_test_h614.py`, Ausgabe `k887_out.txt`), Wolfram Language (`k887b_gegenprobe.wl`, Ausgabe `k887b_out.txt`); Qiskit nicht eingesetzt, kein HDL/MMA-Vergleich (`RUN_TAPE` nicht geändert). Modell: Hypothese, Vorab, Rechnung und Urteil Claude Opus 5.5, Rundentext und Einbau Claude Sonnet (Subagent); Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.14.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt, Artikel (Preprint, „One Object, Three Frames“, QAM-Paper) für diese Runde nicht nachgezogen. Nächste Runde: v5-r125; nächste freie Nummern voraussichtlich H615, k888 (vor Vergabe gegen main und offene Zweige prüfen).
