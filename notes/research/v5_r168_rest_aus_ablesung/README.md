# v5-r168: Folgt der Rest zwischen Zählwert und ½ ln 3 aus einer relationalen Ablesung? (H651)

Runde zu einem Test (H651, k926) vom 24.12.2026, Wahl des Autors. Widerlegt nach Wortlaut der Vorab-Regel (a nicht erfüllt, b, c und d ohne zählenden Treffer, e nicht erfüllt). Teilweise blind.

Testordner: [`../rest_aus_ablesung_h651/`](../rest_aus_ablesung_h651/README.md) (Vorab-Notiz Commit 0f15a03, vor jeder Rechnung). Rundentext: Label `sec:v5-r168-relational-readout-rest`, Teile v5-r168.1 (Frage, Relationen, Kriterien), v5-r168.2 (Ergebnisse), v5-r168.3 (Kontrollen), v5-r168.4 (was folgt und was nicht), angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r168_round.tex`.

Befund: Eine Zählung mit Übergangsgewichten der Frame-Zustände gibt den Rest $\beta_{\rm sym}-\tfrac12\ln3=9{,}949664\cdot10^{-5}$ nicht; aus keiner der vorab festgelegten relationalen Ablesungen folgt er.

| Kriterium | Inhalt | Ergebnis |
|---|---|---|
| a | Potenzform q^k der Übergangsgewichte im Turm | nicht erfüllt |
| b | strenger Treffer der 200 Kombinationen mit Poisson-p ≤ 0,01 | nicht erfüllt |
| c | Rest als relationaler Faktor je Spin | nicht erfüllt |
| d | Potenzmittel zwischen einseitig und zweiseitig | nicht erfüllt |
| e | Bestandsstelle | nicht erfüllt |

Zu b: 140 Lösungen, kein Wert streng bei β_sym, zwei exakt bei ½ ln 3 (tanh β = ½, bekannt aus H589), Poisson-p 0,0167.

Grenzen: endliche Liste auf der Kern-Ebene, Turm nur für Teil a und nur in Python, keine Zählung mit den tatsächlichen Turm-Gewichten; kein Mensch hat geprüft. Mängel der Vorab-Notiz: q_K falsch herum; r67.3 (H165 K-b) bei der Vorwissen-Prüfung übersehen.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (claude.ai Cloud-Thread) für Hypothese, Kriterien und Urteil; Rechnung, Gegenprobe und Buchführung Claude Sonnet; Bestandssuche Claude Haiku (`llm/Modell-Einsatz.md`).
