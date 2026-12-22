# v5-r149: mehrere β_sym (H632)

Runde ohne eigene Rechnung. H632 (k907) vom 22.12.2026 ist widerlegt nach Wortlaut der Vorab-Regel (a, b mit c und d nicht erfüllt). Für zwei β-Werte gibt es weder einen Grund im Bestand noch einen Bedarf in den Daten.

Testordner: [`../mehrere_beta_h632/`](../mehrere_beta_h632/README.md) (Vorab-Notiz Commit 5725fc2, Rechnung Commit 9e58329, Ergebnis Commit 0eb67d9, QAM-Akte mit MMA-Quittung `continue`). Rundentext: Label `sec:v5-r149-several-beta-values`, Teil v5-r149.1, angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r149_round.tex`. Der Rundentext wurde nicht mit LaTeX gebaut.

| Teil | Inhalt | Urteil |
|---|---|---|
| a | m_W mit dem Zählwert, m_τ (H102) mit dem Wandwert ½ ln 3: χ² 0,58 gegen 1,01 (½ ln 3 allein) und 5,16 (Zählwert allein) (nicht blind) | nicht erfüllt |
| b | Klassenregel über alle β-abhängigen Zeilen verbessert um mindestens 4 (blind; erreicht 0,40 und 0,43) | nicht erfüllt |
| c | Zufallskontrolle: Anteil höchstens 5 % (2 von 16 Zuordnungen, 0,125) | nicht erfüllt |
| d | Bestandsstelle mit zwei γ_M oder Φ_e an der Wand (gezielte Suche) | nicht erfüllt |

Ausblick (angenommene Fehler m_W ± 0,5 MeV, m_τ ± 0,05 MeV, keine Messung): die Spaltung wäre nur bei „m_W beim Zählwert, m_τ beim Wandwert“ nötig und trennt sich dort vom Zählwert allein nur mit 2,7σ.

Grenzen: Kriterium c war bei vier Zeilen nicht erfüllbar (Mangel der Vorab-Notiz); Messwerte wie in k527, nicht neu am Original geprüft; die Bestandssuche war musterbasiert, nicht vollständig; Zeilenauswahl, Varianten-Datensätze und Ausblick sind nicht in Wolfram nachgerechnet.

Python und Wolfram über MCP: 38 Vergleichswerte, größte relative Abweichung 1,7·10⁻¹⁰. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5, C5, C6/T2 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche, Rechnung, Gegenprobe und Buchführung Claude Sonnet 5.6 (Subagenten), Wolfram über MCP; Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).
