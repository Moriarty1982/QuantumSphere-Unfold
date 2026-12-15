# v5-r121: Julia-Dimension als Zählung (H611) und Berichtigung zu H609/H610

Runde ohne eigene Rechnung. Festgehalten wird ein Test vom 15.12.2026 aus dem Strang OP1: H611 (k884, Vorab-Notiz Commit 5b0071af vor der Rechnung), Hinweis des Autors auf die Julia-Mengen im Bestand („selbstähnliche strukturen gibt es im bestand, julia mengen“), Anschluss an H609/H610 (v5-r119, v5-r120). Register v5.9.0 bis v5.14.0 (v5-r113) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich; kein Eintrag konnte fallen, das Zählpostulat bleibt gesetzt). Rundentext: Label `sec:v5-r121-julia-dimension-counting`, Teil v5-r121.1, angehängt an `sources/research/parts/v5-research-layers.tex` hinter v5-r120. Der Rundentext wurde im Cloud-Container nicht mit LaTeX gebaut; geprüft wurden nur Klammer- und Umgebungs-Balance und die Eindeutigkeit der Labels.

Ordner (unter `notes/research/`): `julia_dimension_zaehlung_h611/` (H611, k884, k884b).

| Teil | Test | Inhalt | Urteil |
|---|---|---|---|
| r121.1 | H611 (k884, OP1) | Lässt sich die Hausdorff-Dimension der Julia-Menge von F(w) = 1/conj(w² − 1) (Bestand, k249, γ = 0) als Zähldimension lesen? a Hyperbolie und Dimension aus Druck und Kastenzählung, b1 Fenster A mit Zufallskontrolle (Lesarten J1–J4), b2 exakte Identität, c Bestandsstelle mit Julia-Dimension als Größe | widerlegt (b1 nicht erfüllt, unabhängig von der Methode; a nach Wortlaut nur teilweise; b2, c nicht erfüllt) |

Kern:
- **Hergeleitet (exakt bzw. numerisch, zwei Werkzeuge):** F(w) = conj(h(w)) mit h = 1/(w² − 1), F∘F = h∘h; kritische Punkte 0 und ∞ im superanziehenden Zyklus 0 → −1 → ∞ → 0, F hyperbolisch; δ = 1,2962 aus dem Druck (Spannweite 0,005), Wolfram reproduziert den Schätzer.
- **Teilweise (a):** die Kastenzählung gibt 1,2713 und 1,2629, Abstand 0,025 bzw. 0,033 zum Druckwert, über der vorab verlangten Grenze 0,02; Mangel der Vorab-Notiz: Fitbereich und Kastenverfahren nicht festgelegt; der Drei-Schritt-Schätzer statt des Ein-Schritt-Schätzers (Periode-3-Schwingung) ist eine offen vermerkte Abweichung.
- **Nicht erfüllt (blind):** b1 (J1 1,2962, J2 2,2962, J3 2,5925, J4 1,5429, keine im Fenster A; Zufallskontrolle Anteil 0,0035), b2 (kein Abstand unter 10⁻⁴ zu γ_L oder D(½ ln 3)), c (Julia-Bilder nur Randauslese bzw. Diagnose).
- **Berichtigung zu H609/H610 (Kriterium c):** selbstähnliche Strukturen stehen im Bestand als Julia-Mengen (k249, Julia_Frames, v470/14–15) und als Kaskade `thm:fractal`, als Diagnose, nicht als Zählregel; die Urteile (nur umbenannt) hängen an b1/b2 und bleiben.
- **Gesetzt:** der Übergang „Julia-Dimension = Zähldimension“ (J1–J4), γ = 0 als parameterfreier Punkt. **Rückwärts bestimmt:** nichts. Für γ ≠ 0 wäre jeder Zielwert durch Wahl von γ erreichbar (Fit, nicht gerechnet).
- **Werkzeuge:** Python (`k884_test_h611.py`, Ausgaben `k884_out.txt`, `k884_out_fein.txt`), Wolfram Language (`k884b_gegenprobe.wl`, `k884b_out.txt`); Qiskit nicht eingesetzt, kein HDL/MMA-Vergleich (`RUN_TAPE` nicht geändert). Modell: Hypothese, Vorab, Rechnung und Urteil Claude Opus 5.5, Rundentext und Einbau Claude Sonnet (Subagent); Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.14.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt, Artikel (Preprint, „One Object, Three Frames“, QAM-Paper) für diese Runde nicht nachgezogen. Nächste Runde: v5-r122; nächste freie Nummern voraussichtlich H612, k885 (vor Vergabe gegen main und offene Zweige prüfen).
