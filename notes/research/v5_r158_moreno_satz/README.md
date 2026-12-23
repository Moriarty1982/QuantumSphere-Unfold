# v5-r158: Morenos Satz über alternative Elemente, selbst bewiesen (H641)

Runde zu einem Test (H641, k916) vom 23.12.2026, Wahl des Autors. Trägt nach Wortlaut der Vorab-Regel (a, b, c und d erfüllt); überwiegend nicht blind: blind waren nur die Zahlen der Ansage A2 (Stufen 4 und 5) und die Gegenprobe.

Testordner: [`../moreno_satz_h641/`](../moreno_satz_h641/README.md) (Vorab-Notiz Commit f009075, vor jeder Rechnung; Beweis Commit 3015f47). Rundentext: Label `sec:v5-r158-alternative-elements-doubling`, Teile v5-r158.1 (Aussage und Urteil), v5-r158.2 (Satz und Beweis, wörtlich aus `beweis_v5_r158.tex`), v5-r158.3 (Prüfungen, Status), angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r158_round.tex`. Probesatz des Rundentexts allein (pdflatex mit T1, ohne hyperref, Verweise auf andere Runden offen): 8 Seiten, kein Fehler; einzelne Zeilen ragen bis etwa 18 pt über den Rand (vor allem Überschriften und die DOI-Zeile, auch im Beweistext). Der Companion selbst ist für diese Runde nicht gebaut.

Ergebnis: Für n ≥ 3 und reine a, b aus A_n ist (a, b) genau dann ein alternatives Element von A_{n+1}, wenn a und b alternativ und linear abhängig sind (Satz A, Morenos Theorem 3.3). Ist (a, x, b) = 0 für alle x, so sind a und b linear abhängig (Satz B). Damit hängt der letzte Satz von Teil 5 aus H640 (die Sorte der Standard-Kopie sind genau die Kopien aus alternativen Elementen) nicht mehr an einem zitierten Satz.

| Kriterium | Inhalt | Urteil |
|---|---|---|
| a | Beweis von A und B für alle n ≥ 3, zwei Gegenleser ohne Fehler und ohne Lücke | erfüllt |
| b | exakte Proben in Python, 109 Teilproben, keine Abweichung | erfüllt |
| c | Ansagen A1 (16 auf den Oktonionen) und A2 (ρ auf den Stufen 4 und 5 weit über null) | erfüllt |
| d | Gegenprobe in Wolfram, 60 von 60 Wertepaaren gleich | erfüllt |

Grenzen: Kein Mensch hat den Beweis geprüft, kein Lean. Der Satz selbst ist bekannt (Moreno 2004). F1 (Oktonionen alternativ) wird für den Induktionsanfang in H640 Teil 5 weiter benutzt. Absicherung, keine neue Physik.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), P3 und B4 bleiben gesetzt, Register v5.16.0 unverändert, OP1–OP5, C5, C6/T2 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Beweis, Vorab-Kriterien und Urteil; Rechnung, Gegenprobe und Buchführung Claude Sonnet, Gegenlesen Claude Opus 5.6 (Subagenten); Wolfram über MCP (`llm/Modell-Einsatz.md`).
