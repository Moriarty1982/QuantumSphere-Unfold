# v5-r155: Die Zählung der Kopien im Cayley–Dickson-Turm als Satz (H638)

Runde mit Satz und Beweis, ohne eigene Rechnung. H638 (k913) vom 23.12.2026, Wahl des Autors, trägt nach Wortlaut der Vorab-Regel (a, b und c erfüllt; d, Literatur, kein Kriterium: Teilresultate); überwiegend nicht blind.

Testordner: [`../kopien_turm_satz_h638/`](../kopien_turm_satz_h638/README.md) (Vorab-Notiz Commit ea2b6ee, Ausführung Commits eb58bc4 und aae6f87, Beweistext Commit efd830f mit vier Formulierungen nach dem zweiten Gegenlesen im Commit der Runde, Ergebnis Commit e78f35e, QAM-Akte mit MMA-Quittung `continue`). Rundentext: Label `sec:v5-r155-copy-count-tower-theorem`, Teile v5-r155.1 (Satz und Urteil), v5-r155.2 (Beweis), v5-r155.3 (Prüfungen, Literatur, Status), angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r155_round.tex`. Der Rundentext wurde probeweise mit pdfLaTeX gesetzt (zehn Seiten, keine Fehler), nicht im Companion-Bau.

| Teil | Inhalt | Urteil |
|---|---|---|
| a | vollständiger Beweis der Teile 1 bis 7 für alle n ≥ 4 (nicht blind; beurteilt vom schreibenden Modell und zwei weiteren Modell-Instanzen, von keinem Menschen) | erfüllt |
| b | Lean: P1, P2, P3 für n = 4, 5, 6 im CI-Lauf `lean`, ohne `sorry`, nur Standardaxiome (blind im Umfang) | erfüllt |
| c | Nachrechnung c1 bis c6 ohne Abweichung, Python und Wolfram in 61 Wertepaaren gleich (c3 für n = 6, c4, c6 blind) | erfüllt |
| d | Literatur (kein Kriterium, blind): 19 Quellen | Teilresultate |

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), P3 und B4 unberührt, Register v5.16.0 unverändert, OP1–OP5, C5, C6/T2 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (claude-fable-5-2, Cloud-Thread) für Satz, Vorab-Kriterien, Beweis, Urteil und Ergebnis-Notiz; Lean-Datei, Nachrechnung, Gegenprobe (Wolfram über MCP), Literatursuche, Zusatzprüfung, Bild und Buchführung Claude Sonnet 5.6 (Subagenten); unabhängiges Gegenlesen des Beweises Claude Opus (zwei Subagenten, Version nicht dokumentiert); Denktiefe Buchführung niedrig, sonst nicht dokumentiert (`llm/Modell-Einsatz.md`).
