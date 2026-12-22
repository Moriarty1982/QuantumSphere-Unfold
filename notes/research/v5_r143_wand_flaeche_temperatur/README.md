# v5-r143: Trägt die Wand u² = 0 mit Fläche und Unruh-Temperatur die Nettozählung β²? (H626)

Runde ohne eigene Rechnung. H626 (k901) vom 22.12.2026 ist nach Wortlaut der Vorab-Regel nur umbenannt: Teil a erfüllt, b und c nicht erfüllt. Die Wand lässt sich mit Bestandsmitteln mit Fläche und Temperatur ausstatten (Punktierungen der Zählfläche, lokale Unruh-Temperatur, Energie je Punktierung γ a/ℓ). β² erscheint auch an dieser Wand nur als Differenz durch Summe der Entropien je Fläche, also als Definition von β_sym. Keine Größe je Punktierung und keine thermische Form der Tiefe trifft (0 von 48, 0 von 64 ohne Identitäten). Der Bestand gibt der zweiten Seite weder das umgekehrte Vorzeichen noch die Summe als Bezug.

Testordner: [`../wand_flaeche_temperatur_h626/`](../wand_flaeche_temperatur_h626/README.md) (Vorab-Notiz Commit 17b89c8, Rechnung Commit f775e5e, QAM-Akte mit MMA-Quittung `continue`). Rundentext: Label `sec:v5-r143-wall-area-temperature`, Teil v5-r143.1, angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r143_round.tex`. Der Rundentext wurde nicht mit LaTeX gebaut.

| Teil | Inhalt | Urteil |
|---|---|---|
| a | vier Zählungen T, M, P, W an der Wand: Σp = 1, freie Energie null, s_T = ln 2, s_W = (3/2) ln 3 (nicht blind) | erfüllt |
| b1 | Bezug und Vorzeichen je Fläche (20 Werte): nur Differenz/Summe trifft (Identität) | nicht erfüllt |
| b2 bis b3 | je Punktierung (48 Werte) und thermische Formen der Tiefe (66 Werte): 0 Treffer ohne Identität | nicht erfüllt |
| b4 | gemischte Frames (786 Werte): 1 Treffer bei 55 % Zufallsanteil, zählt nicht | nicht erfüllt |
| c | weder umgekehrtes Vorzeichen mit anderem γ (c1) noch Summe als Bezug (c2) im Bestand | nicht erfüllt |

Zusatz d (nicht im Urteil): an einer lokalen Wand gibt Clausius nach r06.1 nur die Feldgleichung mit G_eff = G/c und Λ als Integrationskonstante; keine Größe der Wand in diesem Aufbau hängt von a(t) ab. Der Widerspruch „zeitlose Zahl gegen Anteil heute“ (H323, H625 Zusatz d) bleibt.

Python 25 PASS, 1 FAIL (Kriterium b), Wolfram-Gegenprobe gleich. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5, C5, C6/T2 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche, Rechnung, Gegenprobe und Buchführung Claude Sonnet (Subagenten); Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).
