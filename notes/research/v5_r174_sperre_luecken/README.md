# v5-r174: Lücken des Satzes zur Sperre mit Kompensator-Kinetik (H659)

Runde zu einem Test (H659, k934) vom 25.12.2026, Wahl des Autors. Widerlegt nach Wortlaut der Vorab-Regel (a nicht erfüllt; b erfüllt; c über den Zweig „Gegenbeispiel“ erfüllt); in der Sache ist kein Satz widerlegt. Teilweise blind.

Testordner: [`../sperre_luecken_h659/`](../sperre_luecken_h659/README.md) (Vorab-Notiz Commit 1b93d67, vor Rechnung und Gegenlesen). Rundentext: Label `sec:v5-r174-compensator-barrier-gaps`, Teile v5-r174.1 (Frage, Aufbau, Kriterien), v5-r174.2 (Sätze 5 bis 7), v5-r174.3 (Kriterien, Zahlen, Mängel der Vorab-Notiz), v5-r174.4 (was folgt und was offen ist), angehängt an `sources/research/parts/v5-research-layers.tex` (v5-r173 ist im parallelen Thread vergeben); Kopie in `rounds/v5_r174_round.tex`.

Befund: Die Sätze 5 und 6 sind zweifach gegengelesen (Modell-Instanzen, kein Mensch). Satz 7 (zweite, tangentiale Ausnahmefamilie) haben beide Gegenleser unabhängig hergeleitet, im Repo nur als Skizze. a scheitert an der Numerik für s = +1.

| Kriterium | Inhalt | Ergebnis |
|---|---|---|
| a | Ausnahmelösung für s = +1 (blind in den Zahlen) | nicht erfüllt (Numerik) |
| b | Gegenlesen der Sätze 5 und 6 | erfüllt |
| c | Beweis, dass jede Nullstelle zu Satz 6 passt, oder Gegenbeispiel | erfüllt über den Zweig „Gegenbeispiel“ (Satz 7) |
| d | Integralformeln aus Satz 6 | Bericht ohne Wertung |

Offen: Enden mit j_T = 0 und D_T ≤ 0; Enden ohne Potenzverhalten; unbeschränktes H; Maß der Ausnahmemengen; sauberer numerischer Beleg für s = +1; Satz 7 ausgeschrieben und gegengelesen; kleine μ; Tiefe der Täler. Keine Expansion, kein Wert für Λ.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modelle: Claude Fable 5.2 (claude.ai Cloud-Thread) für Hypothese, Sätze 5 und 6, Beweis und Urteil; zwei Opus-Instanzen als Gegenleser (Satz 6′ und Satz 7 stammen von ihnen); Rechnung und Buchführung Claude Sonnet (`llm/Modell-Einsatz.md`).
