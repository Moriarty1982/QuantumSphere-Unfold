# v5-r141: Λ aus einer Horizontbilanz (H624)

Runde ohne eigene Rechnung. H624 (k899) vom 22.12.2026 ist nach Wortlaut der Vorab-Regel widerlegt: Teil a erfüllt (nicht blind), Teil b und c nicht erfüllt, Teil d ohne Fund. Keine der festgelegten Bedingungen an Hubble-, Ereignis- oder Teilchenhorizont zeichnet Ω_M = β² aus; Λ bleibt Integrationskonstante ohne Vorzeichen und Wert.

Testordner: [`../lambda_horizontbilanz_h624/`](../lambda_horizontbilanz_h624/README.md) (Vorab-Notiz Commit b22fdb1, Rechnung Commit c49ee37, Gegenprobe danach, QAM-Akte mit MMA-Quittung `continue`). Rundentext: Label `sec:v5-r141-lambda-horizon-balance`, Teil v5-r141.1, angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r141_round.tex`. Der Rundentext wurde nicht mit LaTeX gebaut.

| Teil | Inhalt | Urteil |
|---|---|---|
| r141.1 (a) | E_M/(T S) = Ω_M auf der Hubble-Kugel; erster Hauptsatz = Friedmann-Gleichung, Λ = 3C mit freiem C; Ereignishorizont genau für C > 0 (exakt, Lehrbuch, nicht blind) | erfüllt |
| r141.1 (b) | zehn Horizont-Bedingungen: nächster Wert Ht = 1 bei Ω_M = 0,262875, Abstand 0,0390 zu β² = 0,301847; 0 Treffer | nicht erfüllt |
| r141.1 (c) | keine Bestandsstelle mit Horizont und Bilanz; der OP5-Lauf hat keinen Ereignishorizont | nicht erfüllt |
| r141.1 (d) | Rückwärtssuche bei Ω_M = β²: acht Größen, keine Katalogzahl innerhalb 10⁻³ (geht nicht ins Urteil) | kein Fund |

Nachträglich (kein Befund der Vorab-Regel): R_P = R_E liegt exakt bei Ω_M = 8/9. Mangel der Vorab-Notiz: Bedingung B6 ist leer.

Python 7 PASS, 1 FAIL (Kriterium b), Wolfram: Teil a symbolisch, Katalogwerte und Teil d gleich. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), P6 bleibt gesetzt, Register v5.16.0 unverändert, OP1–OP5, C5, C6/T2 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Ausführung, Notizen und Runde Claude Sonnet; Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).
