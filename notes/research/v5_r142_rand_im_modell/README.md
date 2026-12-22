# v5-r142: Gibt es im Modell einen Rand für eine Bilanz mit β? (H625)

Runde ohne eigene Rechnung. H625 (k900) vom 22.12.2026 ist nach Wortlaut der Vorab-Regel nur umbenannt: Teil a, b und c nicht erfüllt. Der Bestand hat keinen Rand, der Ort, Einbahn, Bilanz und β zugleich hergeleitet trägt. An der Zählfläche, als Horizont gelesen (Lesart), gibt die Clausius-Bilanz Ω_M = c (c Entropiefaktor); von neun festen Formen für c trifft nur c7 = (γ_L − 1)/(γ_L + 1) den Wert β², und das ist die Definition von β_sym.

Testordner: [`../rand_im_modell_h625/`](../rand_im_modell_h625/README.md) (Vorab-Notiz Commit 0c35a1a, Rechnung Commit 5c73ec8, QAM-Akte mit MMA-Quittung `continue`). Rundentext: Label `sec:v5-r142-boundary-in-model`, Teile v5-r142.1 und v5-r142.2, angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r142_round.tex`. Der Rundentext wurde nicht mit LaTeX gebaut.

| Teil | Inhalt | Urteil |
|---|---|---|
| r142.1 (a) | zehn Kandidaten für einen Rand, Merkmale Ort, lichtartig/Einbahn, Bilanz, β, Anschluss a(t) | nicht erfüllt |
| r142.1 (b1) | Clausius mit S = c·A/4G gibt Ω_M = c·x (exakt, nicht blind) | Rechnung |
| r142.1 (b2 bis b4) | neun Formen für c: nur c7 trifft (Definition); 0 von 72 Epochen, 0 von 48 gemischten Frame-Vergleichen | nicht erfüllt |
| r142.1 (c) | keine Bestandsstelle führt c7 als Entropie einer Fläche | nicht erfüllt |
| r142.2 | Nachtrag k899c zu H624 (Frame-Übertragung): 0 Treffer in 72 Vergleichen | H624 unverändert |

Zusatz d (nicht im Urteil): mit c7 wäre Ω_M = β² zu jeder Zeit, ohne Beschleunigung (q = ½); mit Integrationskonstante Λ wäre Ω_M(t) = β²·x(t) < β², heute etwa 0,09. Beides passt nicht zu „Ω_M = β² heute“ (H323, P6).

Python 6 PASS, 1 FAIL (Kriterium b), Wolfram-Gegenprobe gleich. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5, C5, C6/T2 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche und Buchführung Claude Sonnet (Subagent); Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).
