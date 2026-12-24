# v5-r167: Hat die Sperre des OP5-Sonden-Laufs einen Träger im Bestand? (H650)

Runde zu einem Test (H650, k925) vom 24.12.2026, Wahl des Autors. Trägt teilweise nach Wortlaut der Vorab-Regel (a und c erfüllt, b nicht entschieden, d nicht erfüllt). Teilweise blind.

Testordner: [`../sperr_potential_bestand_h650/`](../sperr_potential_bestand_h650/README.md) (Vorab-Notiz Commit e25ffc8, vor jeder Rechnung). Rundentext: Label `sec:v5-r167-compensator-barrier-stock`, Teile v5-r167.1 (Frage, Bestandsform, Herleitung, Kriterien), v5-r167.2 (Ergebnisse mit Kanal- und Zählungstabelle), v5-r167.3 (Kontrollen), v5-r167.4 (was folgt und was nicht), angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r167_round.tex`.

Befund: Die volle hermitesche Bestandsform des Kompensators gibt nach Elimination von H die Kopplung $g=1/(\kappa t^3)+c\,t/J^2$ ohne Kanalwahl, weil $\mathrm{Tr}\,\rho^2$ erhalten ist; der Bestand stellt den Kompensator aber nicht in die OP5-Sonden-Wirkung.

| Kriterium | Inhalt | Ergebnis |
|---|---|---|
| a | Elimination von H, Erhaltung von Tr ρ², Kopplung g | erfüllt (nicht blind) |
| b | Schranke und 90 % Läufe bis t = 32, Saat 650 | nicht entschieden |
| c | Sperre ohne Kanalwahl | erfüllt |
| d | Bestandsstelle für die Kopplung an den OP5-Lauf | nicht erfüllt |
| e | Potential σ ln σ im Bestand | nicht erfüllt |

Zu b: exakter Integrator 15,3 % (c = 1), 51,8 % (0,1), 80,3 % (0,01), 12,4 % (−1), keine Verletzung der Schranke; `k925_out.txt` schreibt „b: PASS“ unter Einschluss der adiabatischen Näherung A, die nicht in der Vorab-Notiz stand und nicht zählt.

Grenzen: Die Zählungen zu c (137 von 137) und zu a(32) < a(t₀) ruhen für die nicht fertig gerechneten Läufe ebenfalls auf der Näherung A; die Aussage „J erreicht nie null“ ruht auf dem Satz (Bemerkung 4 aus H648); d und e auf einer Suche; kein Mensch hat geprüft.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (claude.ai Cloud-Thread) für Hypothese, Kriterien und Urteil; Rechnung, Gegenprobe und Buchführung Claude Sonnet; Bestandssuche Claude Haiku (`llm/Modell-Einsatz.md`).
