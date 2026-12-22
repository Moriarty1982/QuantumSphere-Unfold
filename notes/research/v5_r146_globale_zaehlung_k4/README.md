# v5-r146: Wählt eine globale Bedingung auf dem Ring die Windung k = 4? (H629)

Runde ohne eigene Rechnung. H629 (k904) vom 22.12.2026 ist nach Wortlaut der Vorab-Regel nur umbenannt: Teil a erfüllt, b nur bedingt erfüllt, c, d und e nicht erfüllt. In der Sache ist der Befund negativ: die einzige Auswahl mit kleinstem Element 4 gilt nur ohne Monodromie, und H551 hat die Monodromie als d(±π) festgelegt. Die Zählgleichung auf dem Ring trifft keine ganze Zahl.

Testordner: [`../globale_zaehlung_k4_h629/`](../globale_zaehlung_k4_h629/README.md) (Vorab-Notiz Commit 13709c3, Rechnung Commit 6359660, Ergebnis Commit dcb7177, QAM-Akte mit MMA-Quittung `continue`). Rundentext: Label `sec:v5-r146-global-condition-winding-four`, Teil v5-r146.1, angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r146_round.tex`. Der Rundentext wurde nicht mit LaTeX gebaut.

| Teil | Inhalt | Urteil |
|---|---|---|
| a | β < 1 lässt für s = +1 genau k ≥ 3 zu, für s = −1 genau k ≥ 2 (nicht blind) | erfüllt |
| b | 960 Holonomie-Bedingungen: 68 hängen von k ab, 14 wählen eine Menge mit kleinstem Element 4, alle nur bei M = 1 (keine Monodromie) | nur bedingt erfüllt |
| c | 36 Zählgleichungen auf dem Ring je Drehsinn, kein Treffer bei 4 (nächste Wurzel k = 3,3077 bzw. 3,4984) | nicht erfüllt |
| d | keine Bedingung unterscheidet die Drehsinne | nicht erfüllt |
| e | keine Bestandsstelle verlangt die tragende Bedingung (Stichwortsuche) | nicht erfüllt |

Grenzen: die Ring-Zählgleichung ist eine endliche, gesetzte Familie; „keine Zählung trifft“ gilt nur für sie. Die Lesarten von L(2,1) und der Ersatz der Klein-Gruppe auf dem Paarraum sind gesetzt. Nicht geprüft ist eine Zählung über die sechs (1,1)-Kopien oder über die Fläche der Wand.

Python 16 PASS, 1 FAIL (Prüfzeile b.3, „erfüllt“ nach Wortlaut), Wolfram-Gegenprobe ohne Abweichung in den ausgegebenen Stellen (84 gemeinsame Werte). Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5, C5, C6/T2 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche, Rechnung, Gegenprobe und Buchführung Claude Sonnet 5.6 (Subagenten), Wolfram über MCP; Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).
