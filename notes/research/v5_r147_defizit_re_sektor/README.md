# v5-r147: Welcher Versatz gehört in den Re-Sektor? (H630)

Runde ohne eigene Rechnung. H630 (k905) vom 22.12.2026 ist nach Wortlaut der Vorab-Regel widerlegt: Teil a erfüllt (nicht blind), b, c und e nicht erfüllt. Weder Bestand noch Daten legen den Versatz im Re-Sektor (neutrale Leptonen) fest; die Wahl x_ν = x_A im Register bleibt Teil der Setzung S3. Alle vier Varianten sind mit den Daten verträglich (höchstens 2,0σ).

Testordner: [`../defizit_re_sektor_h630/`](../defizit_re_sektor_h630/README.md) (Vorab-Notiz Commit 9385b47, Rechnung Commit 20dff0d, Ergebnis Commit ba4801d, QAM-Akte mit MMA-Quittung `continue`). Rundentext: Label `sec:v5-r147-offset-re-sector`, Teil v5-r147.1, angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r147_round.tex`. Der Rundentext wurde nicht mit LaTeX gebaut.

| Teil | Inhalt | Urteil |
|---|---|---|
| a | x_A (Register) 1,78σ und x_C (volles Modell) 1,00σ wie in H628, keine Variante über 3σ (nicht blind) | erfüllt |
| b | Mischungswinkel je Variante in zwei Fassungen: eine Variante um Δχ² ≥ 4 vor allen anderen (blind) | nicht erfüllt |
| c | eigene Störung im Re-Sektor mit \|z_R\| ≤ 1 (blind) | nicht erfüllt |
| d | Abstände der Varianten bei den JUNO-Zielen (Zusatz) | kein Urteil |
| e | Bestandsstelle, die x_A oder x_C erzwingt | nicht erfüllt |

Nachträglich, kein Befund: mit x_ν = x_C (oder V_S) in N̂ geht der Zugwert von sin²θ₁₃ von −1,22 auf −0,06 (0,05); das ist nach dem Blick auf die Zahlen bemerkt und unter der vorab gesetzten Schwelle.

Grenzen: Messwerte, Fehler und JUNO-Ziele nicht an den Originalquellen geprüft; asymmetrischer Fehler von θ₂₃ und Mischungsdaten zu D2 nicht geprüft; ob die Übertragung nach M (H45) in `k525_modell.py` steckt, ist nicht geprüft; Bestandssuche ist eine Textsuche; die acht Varianten von Teil c sind nur zwei Spektren.

Python (numpy, scipy, mpmath; Monte Carlo 10⁶, Saat 630) und Wolfram über MCP: 64 Vergleichswerte, größte relative Abweichung 3,2·10⁻¹¹. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5, C5, C6/T2 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche, Rechnung, Gegenprobe und Buchführung Claude Sonnet 5.6 (Subagenten), Wolfram über MCP; Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).
