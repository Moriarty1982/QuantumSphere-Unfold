# v5-r171: Die Sperre des OP5-Sonden-Laufs mit Kompensator-Kinetik: bedingter Satz und Ausnahme (H654)

Runde zu einem Test (H654, k929) vom 25.12.2026, Wahl des Autors. Nicht entschieden nach Wortlaut der Vorab-Regel (a erfüllt; b, c, d nicht nach Wortlaut). Teilweise blind.

Testordner: [`../sperre_kinetik_satz_h654/`](../sperre_kinetik_satz_h654/README.md) (Vorab-Notiz Commit b396cfe, vor Rechnung und Gegenlesen). Rundentext: Label `sec:v5-r171-compensator-kinetic-barrier-theorem`, Teile v5-r171.1 (Frage, Aufbau, Kriterien), v5-r171.2 (Sätze 1 bis 4), v5-r171.3 (Kriterien, Zahlen, Mängel der Vorab-Notiz), v5-r171.4 (was folgt und was offen ist), angehängt an `sources/research/parts/v5-research-layers.tex` (nach v5-r172, die Nummer war reserviert); Kopie in `rounds/v5_r171_round.tex`.

Befund: Die Sätze 1 bis 4 stehen nach zwei Gegenlesungen (Modell-Instanzen, kein Mensch) ohne Fehler. Die Sperre ist ein bedingter Satz (p = ‖P‖ > 0) und gilt nicht für alle Starts.

| Kriterium | Inhalt | Ergebnis |
|---|---|---|
| a | Hamilton-Form und Bilanz symbolisch | erfüllt (nicht blind) |
| b | Gegenlesen der Sätze 2 und 3 | nicht erfüllt nach Wortlaut (Schlusssatz zu Satz 3 der Vorab-Notiz zu stark) |
| c | Schranke gegen die Läufe (blind) | nicht entschieden (keine Verletzung; Bilanzschwelle 10⁻⁶ verfehlt) |
| d | Ausnahmelösungen (blind) | nicht erfüllt (belegt für s = −1, teilweise s = 0, nicht s = +1) |
| e | Bestand | Bericht ohne Wertung: keine Stelle |

Offen: ob jede Lösung, die J = 0 erreicht, zur Familie aus Satz 4 gehört; ob p → 0 auch für λ_H > 0 folgt; Maß der Ausnahmemenge; eine Schranke, die die Minima erklärt; kleine μ. Keine Expansion, kein Wert für Λ.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modelle: Claude Fable 5.2 (claude.ai Cloud-Thread) für Hypothese, Sätze, Beweis und Urteil; zwei Opus-Instanzen als Gegenleser; Rechnung und Buchführung Claude Sonnet; Bestandssuche Claude Haiku (`llm/Modell-Einsatz.md`).
