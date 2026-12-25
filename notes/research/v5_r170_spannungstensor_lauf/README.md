# v5-r170: Bleibt die Sperre des OP5-Sonden-Laufs mit dem tatsächlichen Spannungstensor der Kompensator-Kinetik? (H653)

Runde zu einem Test (H653, k928) vom 25.12.2026, Wahl des Autors. Trägt teilweise nach Wortlaut der Vorab-Regel (a und b erfüllt, d nicht erfüllt). Teilweise blind.

Testordner: [`../spannungstensor_lauf_h653/`](../spannungstensor_lauf_h653/README.md) (Vorab-Notiz Commit 1a0ff7b, vor jeder Rechnung). Rundentext: Label `sec:v5-r170-compensator-stress-tensor-run`, Teile v5-r170.1 (Frage, Aufbau, Kriterien), v5-r170.2 (Ergebnisse), v5-r170.3 (Kontrollen, Grenzen), v5-r170.4 (was folgt und was nicht), angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r170_round.tex`.

Befund: In keinem gerechneten Punkt eines Kern-Laufs ist J < 10⁻⁸, auch mit dem mittleren Druck ρ/3 (numerisch belegt, kein Satz). Die Sperre hängt in diesen Läufen nicht an der Setzung p = ρ aus H652.

| Kriterium | Inhalt | Ergebnis |
|---|---|---|
| a | Spannungstensor, Gleichungen und Bilanz für s aus der Wirkung | erfüllt (nicht blind) |
| b | kein J < 10⁻⁸ bei s = −1 in vier Kern-Konfigurationen bis t = 8 | erfüllt (blind) |
| b′, c | s = +1; Vergleich s = −1, 0, +1 | Bericht ohne Wertung |
| d | Bestand legt den Spannungstensor für diesen Fall fest | nicht erfüllt |

Grenzen: Die Läufe mit kleinem J₀ sind überwiegend nicht bis t = 8 gerechnet (Start 108 in keiner Konfiguration); der Abbruch aus k927 ist für s = ±1 nicht passend gebaut; die Anteile „fertig“ hängen an Zeitgrenze und Maschine; Einzelbahnen spät nicht punktweise konvergiert; isotrope Reduktion ohne Scherung; t = 8; kein Mensch hat geprüft.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modelle: Claude Fable 5.2 (claude.ai Cloud-Thread) für Hypothese, Kriterien und Urteil; Rechnung, Gegenprobe und Buchführung Claude Sonnet; Bestandssuche Claude Haiku (`llm/Modell-Einsatz.md`).
