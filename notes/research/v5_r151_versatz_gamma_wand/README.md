# v5-r151: Versatz gleich γ(½ ln 3)/6 (H634)

Runde ohne eigene Rechnung. H634 (k909) vom 22.12.2026 ist widerlegt nach Wortlaut der Vorab-Regel (a, c, d und e nicht erfüllt). Die Nähe aus H633 ist bei ernst genommener Genauigkeit keine, und kein Seed-Eintrag fällt.

Testordner: [`../versatz_gamma_wand_h634/`](../versatz_gamma_wand_h634/README.md) (Vorab-Notiz Commit 7262b88, Rechnung Commit 3c01eb2, Ergebnis Commit d90573c, QAM-Akte mit MMA-Quittung `continue`). Rundentext: Label `sec:v5-r151-offset-gamma-wall`, Teil v5-r151.1, angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r151_round.tex`. Der Rundentext wurde nicht mit LaTeX gebaut.

| Teil | Inhalt | Urteil |
|---|---|---|
| a | K = ⅔: Z3 = 0,0395773407 ± 3,9·10⁻¹⁰ gegen γ_W/6, z = −5064,7 (nicht blind) | nicht erfüllt |
| b | freies r²: H102 mit ½ ln 3, m_τ +0,75σ (bekannt) | kein Kriterium |
| c | Katalog aus H494 (221 Werte): π/12 − 2/9 liegt näher als γ_W/6, p = 0,0044, mit Bonferroni 0,087 | nicht erfüllt |
| d | volles Modell mit einer Zahl x: Verhältnisse um Prozente daneben (unterbestimmt, Mangel der Vorab-Notiz) | nicht erfüllt |
| e | Bestandsstelle, die den Versatz an der Wandtiefe liest (gezielte Suche) | nicht erfüllt |

**Berichtigung zu H633 / v5-r150:** Der Zug der Lesart L2 ist mit dem richtigen Fehler −29620 (Zählwert) und −5065 (½ ln 3), nicht −7,18 und −1,23. Mit ½ ln 3 liegen nur L1 und L4 innerhalb 2σ. Das Urteil von H633 („nur umbenannt“) bleibt; die Runde v5-r150 und die H633-Notizen bleiben unverändert.

Python und Wolfram: 52 Vergleichswerte, größte relative Abweichung 1,4·10⁻¹⁰. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5, C5, C6/T2 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche, Rechnung, Gegenprobe und Buchführung Claude Sonnet 5.6 (Subagenten), Wolfram über MCP; Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).
