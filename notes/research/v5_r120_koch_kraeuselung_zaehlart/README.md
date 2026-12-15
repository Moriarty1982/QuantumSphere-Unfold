# v5-r120: Koch-Kräuselung als Zählart (H610)

Runde ohne eigene Rechnung. Festgehalten wird ein Test vom 15.12.2026 aus dem Strang OP1: H610 (k883, Vorab-Notiz Commit cd2e8d31 vor der Rechnung), Idee des Autors („die Oberflächenkräuselung als Zählart benutzen, die Dimension der Kurve ist nicht ganzzahlig“), Anschluss an H609 (v5-r119). Register v5.9.0 bis v5.14.0 (v5-r113) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich; kein Eintrag konnte fallen, das Zählpostulat bleibt gesetzt). Rundentext: Label `sec:v5-r120-koch-crimp-counting`, Teil v5-r120.1, angehängt an `sources/research/parts/v5-research-layers.tex` hinter v5-r119. Der Rundentext wurde im Cloud-Container nicht mit LaTeX gebaut; geprüft wurden nur Klammer- und Umgebungs-Balance und die Eindeutigkeit der Labels.

Ordner (unter `notes/research/`): `koch_kraeuselung_zaehlart_h610/` (H610, k883, k883b).

| Teil | Test | Inhalt | Urteil |
|---|---|---|---|
| r120.1 | H610 (k883, OP1) | Lässt sich die Koch-Kräuselung der Fläche als Zählart mit nicht ganzer Dimension benutzen? a (nicht blind) Einbettung auf der Koch-Fläche, b1 Fenster A mit Zufallskontrolle, b2 exakte Identität, c Bestandsstelle mit fraktal gekräuselter Fläche | nur umbenannt (nach Wortlaut der Vorab-Regel; a erfüllt, b1, b2, c nicht erfüllt) |

Kern:
- **Hergeleitet (exakt bzw. numerisch, zwei Werkzeuge):** auf der Koch-Fläche d_K = 1 + D_Koch = 2,261860 passt als größte ganze Kopienzahl je Skala w = 2 (Σ 2 r^{d_K} = 0,671123, Σ 3 r^{d_K} = 1,006685; D(w = 3) = 2,268794 liegt 0,006935 über d_K); die Regel von M (Gewicht 2, γ_L = D_M = 1,864700) bleibt; D_Koch · log₂ 3 = 2 und ln 2/D_Koch = ½ ln 3.
- **Nicht erfüllt (blind):** b1 (keine der acht K2-Varianten trifft das Fenster A; nächste e = D_Koch, g = 2j + 1: β = 0,548354, 0,000716 darunter; Zufallskontrolle mittlere Trefferzahl 0,017, Anteil 0,014; K3 gibt β = 0,340253 und 0,621975); b2 (keine exakte Identität β = ½ ln 3 oder D = γ_L); c (keine Bestandsstelle liest Horizont, Punktierungsrand oder Wand als fraktal gekräuselte Fläche).
- **Gesetzt:** die Koch-Fläche als Horizont, das Maß a(j)^e, die Packbedingung für nicht ganzes d (heuristisch), β² = (D − 1)/(D + 1) als Ablesung, das Zählpostulat. **Nachträglich, kein Befund:** die Koch-Fläche liegt knapp unter der Schwelle für drei Kopien je Skala (d ≥ 2,2688). **Rückwärts bestimmt:** nichts.
- **Python:** 2 PASS, 2 FAIL (b1, b2, die erwarteten negativen Befunde); Wolfram W1–W4.
- **Möglicher Folgetest (Entscheidung des Autors):** Welche Fläche trägt drei Kopien (d ≥ 2,2688), und gibt es dafür einen Frame im Bestand? Oder Kräuselung nur des Punktierungsrands in der Zählung von P (nächste Variante 0,0007 unter dem Fenster), mit eigener Vorab-Notiz.

Werkzeuge: Python als Hauptrechnung (`k883_test_h610.py`), Wolfram Language als Gegenprobe (`k883b_gegenprobe.wl`); Qiskit nicht eingesetzt, kein HDL/MMA-Vergleich (`RUN_TAPE` nicht geändert). Modell: Hypothese, Vorab, Rechnung und Urteil Claude Opus 5.5, Rundentext und Einbau Claude Sonnet (Subagent); Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.14.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt, Artikel (Preprint, „One Object, Three Frames“, QAM-Paper) für diese Runde nicht nachgezogen. Nächste Runde: v5-r121; nächste freie Nummern voraussichtlich H611, k884 (vor Vergabe gegen main und offene Zweige prüfen).
