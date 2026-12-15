# v5-r122: Julia-Rate als Rate der Strafe (H612)

Runde ohne eigene Rechnung. Festgehalten wird ein Test vom 15.12.2026 aus dem Strang OP1: H612 (k885, Vorab-Notiz Commit a842b139 vor der Rechnung), Wahl des Autors „Julia-Rate für λ/|k|“, Anschluss an H609 und H611 (v5-r119, v5-r121). Register v5.9.0 bis v5.14.0 (v5-r113) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich; kein Eintrag konnte fallen). Rundentext: Label `sec:v5-r122-julia-rate-penalty`, Teil v5-r122.1, angehängt an `sources/research/parts/v5-research-layers.tex` hinter v5-r121. Der Rundentext wurde im Cloud-Container nicht mit LaTeX gebaut; geprüft wurden nur Klammer- und Umgebungs-Balance und die Eindeutigkeit der Labels.

Ordner (unter `notes/research/`): `julia_rate_strafe_h612/` (H612, k885, k885b, k885c).

| Teil | Test | Inhalt | Urteil |
|---|---|---|---|
| r122.1 | H612 (k885, OP1) | Liefert der Multiplikator bzw. die Rate am 3-Zyklus der Julia-Abbildung F(w) = 1/conj(w² − 1) die gesetzte Rate der Strafe (λ = ¼ bzw. ½)? R1 lokaler Grad bei γ = 0, R2 Multiplikator bei γ_M, γ_T, γ_P, R3 Ljapunow-Exponent bei γ = 0; a Rechnung, b1 Treffer mit Zufallskontrolle, b2 R1 trifft ¼, c Bestandsstelle | trägt teilweise nach Wortlaut (b1 erfüllt, c nicht), in der Sache nur umbenannt |

Kern:
- **Hergeleitet (exakt bzw. numerisch, zwei Werkzeuge):** lokaler Grad 4 von F³ bei γ = 0 (Reihe 4w⁴ + 12w⁶ + 41w⁸), also 1/4 = λ als die Vier aus H609 (nur umbenannt); Zyklen bei γ_M, γ_T, γ_P mit Residuum < 10⁻⁴⁰, |μ| = 0,0954974, 0,0156931, 0,1507535; Wolfram reproduziert |μ| auf 15 Stellen.
- **b1 nach Wortlaut erfüllt, in der Sache nicht tragend:** |μ|^{1/3} = 0,2503626 bei γ_T (Abstand 3,6·10⁻⁴ zu ¼, nicht exakt), Zufallskontrolle 31 von 2000 (0,0155), über drei γ etwa 0,046; χ = ln 2 bei γ = 0 trifft das Ziel 1 über ln 2/χ, ist aber eine Identität (Przytycki-Formel, Resultante 1), bei γ ≠ 0 ist χ größer (Nachtrag k885c, nachträglich).
- **Nicht erfüllt:** c (keine Bestandsstelle verbindet Multiplikator, Fluchtrate oder Iterationsschritt der Julia-Abbildung mit Strafe, Kompensator, λ oder |k|).
- **Gesetzt:** Wörterbuch „ein Iterationsschritt ↔ Einheit 1/|k|“, die Ziele ¼, ½, 1, die Wahl der Raten. **Rückwärts bestimmt:** nichts. Bemerkung ohne Befund: der Treffer liegt beim T-Wert γ_T.
- **Werkzeuge:** Python (`k885_test_h612.py`, `k885c_chi_gamma.py`; Ausgaben `k885_out.txt`, `k885c_out.txt`), Wolfram Language (`k885b_gegenprobe.wl`, `k885b_out.txt`); Qiskit nicht eingesetzt, kein HDL/MMA-Vergleich (`RUN_TAPE` nicht geändert). Modell: Hypothese, Vorab, Rechnung und Urteil Claude Opus 5.5, Rundentext und Einbau Claude Sonnet (Subagent); Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.14.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt, Artikel (Preprint, „One Object, Three Frames“, QAM-Paper) für diese Runde nicht nachgezogen. Nächste Runde: v5-r123; nächste freie Nummern voraussichtlich H613, k886 (vor Vergabe gegen main und offene Zweige prüfen).
