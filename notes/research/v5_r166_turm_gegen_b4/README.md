# v5-r166: Legt der Turm der Kopien die Wahl hinter Bit B4 fest? (H649)

Runde zu einem Test (H649, k924) vom 24.12.2026, Wahl des Autors. Trägt teilweise nach Wortlaut der Vorab-Regel (a, b und c erfüllt, d nicht), in der Sache nur umbenannt. Teilweise blind.

Testordner: [`../turm_gegen_b4_h649/`](../turm_gegen_b4_h649/README.md) (Vorab-Notiz Commit 1b6cb8a, vor jeder Rechnung). Rundentext: Label `sec:v5-r166-copy-tower-vs-bit-b4`, Teile v5-r166.1 (Aufbau, Lesarten, Kriterien), v5-r166.2 (Ergebnisse mit Bahnentabelle), v5-r166.3 (Kontrollen), v5-r166.4 (was folgt und was nicht), angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r166_round.tex`.

Befund: Auf Stufe 5 wirkt $\Sigma_5\cong S_3\times S_3$ auf dem 3×3-Gitter der 9 oktonionischen Kopien; die sechs Alternativen von B4 sind die sechs Transversalen, eine Bahn.

| Kriterium | Inhalt | Ergebnis |
|---|---|---|
| a | Erzeuger, Kopien, Wirkung als S₃ × S₃ | erfüllt (nicht blind) |
| b | 6 Bahnen der 84 Tripel, Längen 3, 3, 6, 18, 18, 36 | erfüllt (Zahlen angesagt) |
| c | eine Zusatzstruktur wählt oder legt ε/t fest | erfüllt nur in L2 und nur für ε (C1) |
| d | Bestandsregel Sektor ↔ Faktor oder Komponente | nicht erfüllt |
| e | Kern und Ladungsspektrum je Bahn (ohne Gewicht) | Zeilen und Spalten Kern 9, sonst Kern 2 |

Lesarten (beide gesetzt): L1 Sektoren = Tensorfaktoren (nichts wählt); L2 Sektoren = Komponenten (die Sedenion-Zeile ist die Eins, ε = +1; das folgt aus der Lesart selbst).

Grenzen: Liste C1 bis C4 endlich; nur Stufe 5; C4 und e ohne zweites Werkzeug; Mangel der Vorab-Notiz (die Klausel zu c ließ eine Tautologie der Lesart zählen); kein Mensch hat geprüft.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), B4 bleibt gesetzt, Register v5.16.0 unverändert, OP1–OP5 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Rechnung, Gegenprobe und Buchführung Claude Sonnet; Bestandssuche Claude Haiku (`llm/Modell-Einsatz.md`).
