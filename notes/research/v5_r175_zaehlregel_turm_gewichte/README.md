# v5-r175: Legen die Zahlen der Kopien im Turm die Zählregel für β_sym fest? (H660)

Runde zu einem Test (H660, k935) vom 25.12.2026, Wahl des Autors. Nur umbenannt nach Wortlaut der Vorab-Regel (a erfüllt, b und c nicht erfüllt). Teilweise blind.

Testordner: [`../zaehlregel_turm_gewichte_h660/`](../zaehlregel_turm_gewichte_h660/README.md) (Vorab-Notiz Commit 9134a09, vor jeder Rechnung). Rundentext: Label `sec:v5-r175-counting-rule-tower-weights`, Teile v5-r175.1 (Frage, Katalog, Kriterien), v5-r175.2 (Ergebnisse), v5-r175.3 (Kontrollen), v5-r175.4 (was folgt und was nicht), angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r175_round.tex`.

Befund: Die Kopien- und Sortenzahlen des Turms (4^R − 1, 3^R, 1, 2, 7, 111, …) legen die Zählregel nicht fest. Als Gewicht divergieren sie; β_sym kommt nur über die Verdopplung heraus (Verhältnis 2 aufeinanderfolgender Stufen), also die bekannte Lesart „Spin = Zahl der Verdopplungen“.

| Kriterium | Inhalt | Ergebnis |
|---|---|---|
| a | Identitäten I1 bis I3 (Verdopplung gibt β_sym) | erfüllt (nicht blind) |
| b | strenger Treffer außerhalb I1 bis I3 mit p₁, p₂ ≤ 0,01 | nicht erfüllt (0 Treffer von 37 Lösungen; p₂ = 0,0015 im Nullmodell) |
| c | Bestandsstelle mit Kopienzahl als Zählgewicht | nicht erfüllt |

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Opus 5.5 (claude.ai Cloud-Thread) für alles, ohne Subagenten (`llm/Modell-Einsatz.md`).
