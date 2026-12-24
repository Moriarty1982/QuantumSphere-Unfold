# v5-r169: Bleibt die Sperre des OP5-Sonden-Laufs bei eigener Kinetik des Heisenberg-Kompensators? (H652)

Runde zu einem Test (H652, k927) vom 24.12.2026, Wahl des Autors. Trägt teilweise nach Wortlaut der Vorab-Regel (a und b erfüllt, c und d nicht erfüllt). Teilweise blind.

Testordner: [`../kompensator_kinetik_h652/`](../kompensator_kinetik_h652/README.md) (Vorab-Notiz Commit f5755f3, vor jeder Rechnung). Rundentext: Label `sec:v5-r169-compensator-kinetics-barrier`, Teile v5-r169.1 (Frage, Aufbau, Kriterien), v5-r169.2 (Ergebnisse), v5-r169.3 (Kontrollen, Berichtigungen), v5-r169.4 (was folgt und was nicht), angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r169_round.tex`.

Befund: In keinem gerechneten Punkt eines Kern-Laufs ist J < 10⁻⁸ (numerisch belegt, nicht bewiesen). Die Sperre aus H650 braucht „H ohne Kinetik“ in diesen Läufen nicht.

| Kriterium | Inhalt | Ergebnis |
|---|---|---|
| a | Gleichungen mit Kinetik und Bilanz aus der Wirkung | erfüllt (nicht blind) |
| b | kein J < 10⁻⁸ in vier Kern-Konfigurationen bis t = 8 | erfüllt (blind) |
| c | Grenzfall μ → 0 gleich H650 | nicht erfüllt |
| d | Bestand legt die Kinetik fest | nicht erfüllt |

Grenzen: Die Anteile „fertig“ hängen an der Zeitgrenze (die Vorab-Notiz hat sie nicht festgelegt); Einzelbahnen spät nicht punktweise konvergiert (bis 4,1·10⁻²); Berichtigungen zur Vorab-Notiz (Spannungstensor, Skizze zur Sperre); t = 8 statt 32; kein Mensch hat geprüft.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modelle: Claude Fable 5.2 (claude.ai Cloud-Thread) für Hypothese, Kriterien und Urteil; Rechnung, Gegenprobe und Bestandssuche kleinere Modelle (Sonnet, Haiku); Runde und Buchführung Claude Sonnet (`llm/Modell-Einsatz.md`).
