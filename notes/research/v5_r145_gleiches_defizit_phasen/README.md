# v5-r145: Haben die Phasen der geladenen Leptonen und der Neutrinos dasselbe Defizit? (H628)

Runde ohne eigene Rechnung. H628 (k903) vom 22.12.2026 ist nach Wortlaut der Vorab-Regel widerlegt: Teil a erfüllt, b und c nicht erfüllt. Mit x_ν/x = 1,0956 ± 0,0538 liegt der gemeinsame absolute Versatz (q = 1) bei 1,78σ, dasselbe relative Defizit (q = 2) ist mit 16,8σ ausgeschlossen, und die Daten zeichnen kein Maß vor den anderen aus. Der Bestand führt den gemeinsamen Versatz als Setzung S3 und leitet keinen Faktor zwischen den Sektoren her.

Testordner: [`../gleiches_defizit_phasen_h628/`](../gleiches_defizit_phasen_h628/README.md) (Vorab-Notiz Commit db7bb69, Rechnung Commit e9c7807, QAM-Akte mit MMA-Quittung `continue`). Rundentext: Label `sec:v5-r145-equal-deficit-lepton-phases`, Teil v5-r145.1, angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r145_round.tex`. Der Rundentext wurde nicht mit LaTeX gebaut.

| Teil | Inhalt | Urteil |
|---|---|---|
| a | x, x_ν und φ reproduzieren H213/H495; q = 1 bei 1,78σ, q = 2 bei 16,8σ (nicht blind) | erfüllt |
| b | 16 feste Kandidaten: q = 1 nicht mit 3σ ausgeschlossen; x_C/x_A genau auf der 1σ-Kante, Zufallsanteil 0,593 (Schwelle 0,05) | nicht erfüllt |
| c | keine Bestandsstelle legt einen Faktor zwischen den Defiziten fest, kein Abfluss speist beide Sektoren | nicht erfüllt |

Zusatz d (nicht im Urteil): mit den JUNO-Zielen 0,3 % und 0,2 % (Zahlen nicht am Original geprüft) läge q = 1 beim heutigen Zentralwert bei 7,5σ. Nachträglich, kein Befund: mit x_C (volles Modell) als Maß liegt der gemeinsame Versatz bei 1,00σ statt 1,78σ.

Python 7 PASS, 0 FAIL, Wolfram-Gegenprobe gleich (61 Vergleiche). Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen; S3 bleibt Setzung), Register v5.16.0 unverändert, OP1–OP5, C5, C6/T2 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche, Rechnung und Buchführung Claude Sonnet 5.6 (Subagenten), Wolfram über MCP; Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).
