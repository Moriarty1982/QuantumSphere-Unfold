# v5-r144: Gibt ein Wärmestrom über die Wand u² = 0 (zwei Temperaturen) β² oder β? (H627)

Runde ohne eigene Rechnung. H627 (k902) vom 22.12.2026 ist nach Wortlaut der Vorab-Regel nur umbenannt: Teil a erfüllt, b und c nicht erfüllt. Mit zwei Temperaturen an der Wand geben β² und β nur die drei vorab markierten Identitäten: der lineare Strom durch die Summe ist beim Temperaturverhältnis γ_L gleich β² (die Zählform r67 mit Temperaturen statt Entropien), und bei den Verhältnissen e^(2η) bzw. e^η ist er β. Der Bestand trägt weder zwei Temperaturen noch eine Stromrichtung.

Testordner: [`../wand_waermestrom_h627/`](../wand_waermestrom_h627/README.md) (Vorab-Notiz Commit f30b165, Rechnung Commit 9c83452, Ergebnis Commit 89a856c, QAM-Akte mit MMA-Quittung `continue`). Rundentext: Label `sec:v5-r144-wall-heat-current`, Teil v5-r144.1, angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r144_round.tex`. Der Rundentext wurde nicht mit LaTeX gebaut.

| Teil | Inhalt | Urteil |
|---|---|---|
| a | Identitäten q₁(γ_L) = β², q₁(e^(2η)) = q₂(e^η) = β; Register-Austausch 1/γ_L; Z_X(1) = 1; Richtungen der Lesarten L1 und L2 entgegengesetzt (nicht blind) | erfüllt |
| b1 bis b3 | Strom und Wirkungsgrad (77 Werte), Wandtemperatur (66), Zählung bei fremder Temperatur (75): außer den drei Identitäten kein Treffer | nicht erfüllt |
| b4 | gemischte Frames (1290 Werte): 1 Treffer für β bei 58 % Zufallsanteil, zählt nicht | nicht erfüllt |
| c | weder zwei Temperaturen (c1) noch eine Stromrichtung (c2) im Bestand | nicht erfüllt |

Zusatz d (nicht im Urteil): welche Seite die warme ist, hängt an der Lesart (L1: P > M > T; L2: T > M > P > W; L4: netto von T nach M; L3 legt keine Seite fest). Bei gleicher Temperatur (L0, Bestand r10.2) sind alle Strom- und Wirkungsgrad-Formen null.

Python 32 PASS, 1 FAIL (Kriterium b), Wolfram-Gegenprobe gleich (69 Vergleiche; 64 davon in der QAM-Quittung). Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5, C5, C6/T2 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche, Rechnung, Gegenprobe und Buchführung Claude Sonnet (Subagenten); Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).
