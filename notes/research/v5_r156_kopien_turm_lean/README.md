# v5-r156: Die Zählung der Kopien im Cayley–Dickson-Turm, für alle Stufen in Lean geprüft (H639)

Runde zu einem Formalisierungs-Test, ohne eigene Rechnung. H639 (k914) vom 23.12.2026, Wahl des Autors, trägt nach Wortlaut der Vorab-Regel (a, b, c und d erfüllt; c erst über die Regel für gefundene Lücken, mit 17 nach der Vorab-Notiz ergänzten Aussagen); teilweise blind.

Testordner: [`../kopien_turm_lean_h639/`](../kopien_turm_lean_h639/README.md) (Vorab-Notiz mit dem Gerüst der 84 Zielaussagen Commit adfb7a1, erstes Gegenlesen, Nachtrag mit dem Gerüst der 17 Zusatzaussagen und Nachrechnung Commit 18a2177, Beweise und zweites Gegenlesen Commit e1c7b0e, Ergebnis Commit 0b0bbe2, PR #1050, QAM-Akte mit MMA-Quittung `continue`). Lean-Dateien: `formal/QSFormal/Kopienturm/`. Rundentext: Label `sec:v5-r156-copy-count-tower-lean`, Teile v5-r156.1 (Test und Urteil), v5-r156.2 (was maschinell geprüft ist), v5-r156.3 (Prüfungen, Abweichungen, Status), angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r156_round.tex`. Der Satz selbst steht in Runde v5-r155. Probesatz des Rundentexts allein (pdflatex, ohne hyperref, Verweise auf andere Runden offen): 5 Seiten, kein Fehler, keine überlaufende Zeile; der Companion selbst ist für diese Runde nicht gebaut (Prüfung durch die CI des PR).

| Teil | Inhalt | Urteil |
|---|---|---|
| a | die neun Kern-Aussagen (Vorzeichenformel, χ, Abschluss, Zählung 4^R − 1) mit unverändertem Wortlaut bewiesen | erfüllt |
| b | alle 84 Zielaussagen mit unverändertem Wortlaut bewiesen, CI-Lauf `lean` grün, ohne `sorry`, `admit`, `native_decide`, nur Standardaxiome | erfüllt |
| c | unabhängiges Gegenlesen: vier sachliche Lücken gefunden, durch Zusatzaussagen geschlossen, ein zweiter Leser bestätigt das | erfüllt (über die Lückenregel) |
| d | Nachrechnung in Python, Wolfram und Lean ohne Abweichung (60 Wertepaare gleich) | erfüllt |

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), P3 und B4 unberührt, Register v5.16.0 unverändert, OP1–OP5, C5, C6/T2 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (claude-fable-5-2, Cloud-Thread) für Zielaussagen, Vorab-Notiz, Nachtrag, Beweisskizzen, Urteil und Ergebnis-Notiz; Lean-Beweise je Datei, Vergleichsskript und Nachrechnung durch Subagenten (laut Vorab-Notiz Sonnet, Version nicht dokumentiert); Bild und Buchführung (Rundentext, Wiki, Übergabe) Claude Sonnet 5.6 (Subagenten), vom schreibenden Modell gegen die Ergebnis-Notiz gelesen und berichtigt; unabhängiges Gegenlesen Claude Opus 5.6 (zwei Subagenten); Wolfram über MCP; Denktiefe Buchführung niedrig, sonst nicht dokumentiert (`llm/Modell-Einsatz.md`).
