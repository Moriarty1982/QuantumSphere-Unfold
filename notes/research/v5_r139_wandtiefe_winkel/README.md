# v5-r139: Die Wandtiefe als Winkel (H621)

Runde ohne eigene Rechnung. H621 (k898) vom 22.12.2026 ist nach Wortlaut der Vorab-Regel widerlegt: Teil a erfüllt (nicht blind), Teil b1, b2 und c nicht erfüllt. Der Schub um die halbe Wandtiefe (H = √3·Z + Q) gibt zwischen Messalternativen des Paars keine 60°.

Testordner: [`../wandtiefe_winkel_h621/`](../wandtiefe_winkel_h621/README.md) (Vorab-Notiz Commit ace167e, Ergebnis Commit 205af56, QAM-Akte mit MMA-Quittung `continue`). Rundentext: Label `sec:v5-r139-wall-depth-as-angle`, Teil v5-r139.1, angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r139_round.tex`. Der Rundentext wurde nicht mit LaTeX gebaut.

| Teil | Inhalt | Urteil |
|---|---|---|
| r139.1 (a) | G = O·(3Z + Q)/2, \|G\| = (√3/2)·exp(dJ), d = ½ ln 3, H² = 2\|G\|, tanh d = ½, sech d = √3/2 (exakt, nicht blind) | erfüllt |
| r139.1 (b1) | 399 Alternativen bis Länge 3 (357 ohne H): 0 Treffer bei 60°, Kontrollen 0 | nicht erfüllt |
| r139.1 (b2) | kein U-freies Wort mit H wirkt auf dem Paar als Drehung um 60° oder 120° | nicht erfüllt |
| r139.1 (c) | keine Bestandsstelle führt √\|G\| oder einen Schub um d/2 auf den Moden | nicht erfüllt |

Nachträglich (k898c, kein Befund der Vorab-Regel, numerisch bis Wortlänge 4): die Menge der Drehwinkel zwischen Alternativen hängt von c nicht ab. Mangel der Vorab-Notiz: die Positivkontrolle bei arctan c war untauglich.

Python 6 PASS, 2 FAIL (Kriterien b1, b2), Wolfram: Teil a exakt, Zählung bis Länge 2 gleich. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5, C5, C6/T2 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Ausführung Claude Sonnet; Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).
