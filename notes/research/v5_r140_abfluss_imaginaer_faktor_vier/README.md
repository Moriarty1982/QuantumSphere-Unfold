# v5-r140: Abfluss über einen Kanal mit imaginärer Masse und der Faktor vier (H622, H623)

Runde ohne eigene Rechnung. Zwei Tests zur Idee des Autors vom 21.12.2026, die kleinen Reste des Modells könnten ein Abfluss sein, etwa über imaginäre Massen. Beide sind nach Wortlaut der Vorab-Regel widerlegt.

Testordner: [`../imaginaere_masse_abfluss_h622/`](../imaginaere_masse_abfluss_h622/README.md) (Vorab 4a863b7, Merge 426549b, PR #1030) und [`../beta_rest_vier_h623/`](../beta_rest_vier_h623/README.md) (Vorab 94e72e5, Merge d96a9d3, PR #1031), beide mit QAM-Akte und MMA-Quittung `continue`. Rundentext: Label `sec:v5-r140-imaginary-outflow-factor-four`, Teile v5-r140.1 und v5-r140.2, angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r140_round.tex`. Der Rundentext wurde nicht mit LaTeX gebaut.

| Teil | Inhalt | Urteil |
|---|---|---|
| r140.1 (a) | Abfluss ohne Schwelle bei m² < 0 (20 von 20 Fällen), keiner unter der Schwelle bei m² > 0, Energie auf 7·10⁻⁹; Gittersimulation bei g̃ = 1 instabil | 3 von 4 erfüllt (nicht blind) |
| r140.1 (b) | Kanal selbst instabil (Moden \|q\| < \|m\| wachsen mit \|m\|; mit Schnitt divergiert die statische Summe logarithmisch), keine Bestandsstelle für Schnitt oder Lücke | nicht erfüllt |
| r140.1 (c) | 0 von 24 Treffern; nächste am Kettenpunkt: +0,17 % zum Rest, +0,39 % zu β_sym − ½; Nullmodell p = 0,052 | nicht erfüllt |
| r140.2 (a) | R = (β_sym − ½)/Rest = 3,99202 ± 0,00075, bei exaktem β_sym 10,6σ neben 4; ½ + 4·Rest = 0,54950 im m_W-Fenster (0,55σ) | a1 nicht, a2 erfüllt (nicht blind) |
| r140.2 (b) | Nullmodell: p_global 0,43 (Brüche q ≤ 4), 0,085 (ganze Zahlen) | nicht erfüllt |
| r140.2 (c) | keine Bestandsstelle verbindet die Bargmann-Phase mit β, Wand oder Zählpostulat | nicht erfüllt |

Ein Abflusskanal gibt nur Defizite; die Reste haben gemischte Vorzeichen. Nicht gerechnet: ein Abfluss über einen kosmologischen Horizont.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5, C5, C6/T2 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Opus 5.5 (claude-opus-5-5, Cloud-Thread) für Vorab, Rechnung, Urteil und Runde; Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).
