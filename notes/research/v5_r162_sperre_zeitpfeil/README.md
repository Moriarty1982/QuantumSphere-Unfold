# v5-r162: Die Sperre der Rückwirkung im OP5-Sonden-Lauf als Satz (H645)

Runde zu einem Test (H645, k920) vom 24.12.2026, Wahl des Autors. Trägt teilweise nach Wortlaut der Vorab-Regel (a und b erfüllt, c nicht entschieden), in der Sache trägt der Satz; teilweise blind.

Testordner: [`../sperre_zeitpfeil_h645/`](../sperre_zeitpfeil_h645/README.md) (Vorab-Notiz Commit 0bb6d3a, vor Beweis und Rechnung). Rundentext: Label `sec:v5-r162-feedback-barrier-theorem`, Teile v5-r162.1 (Frage, Kriterien, Urteil), v5-r162.2 (Satz und Beweis), v5-r162.3 (Prüfung, Berichtigung zu H538), v5-r162.4 (was folgt und was nicht, Ledger), angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r162_round.tex`.

Satz: Unter $g=f(t)/(\lambda J)$ ist $|\ln J(t)-\ln J(t_0)|\le\lambda\kappa B(t)$; die Lösung existiert für alle Zeiten und $J$ erreicht nie null, für jedes $\lambda>0$.

| Kriterium | Inhalt | Ergebnis |
|---|---|---|
| a | Beweis, zwei Gegenleser (Modell-Instanzen) | erfüllt (nicht blind) |
| b | Kernidentität und Schranke, Saat 645 | erfüllt: 112 von 112 |
| c | zwei Läufe der Saat 538 | nicht erfüllt nach Wortlaut (beide unentschieden); Nachtrag k920c: kein Lauf erreicht $10^{-10}$ |
| d | Zusatz, Exponent ½ | nicht erfüllt (0 von 112) |

Berichtigung zum Nebenbefund von H538 (Urteil von H538 bleibt): „mit gemeinsamem λ = 17 erreichen 2 Läufe 0“ war ein Fehler des steifen Lösers.

Grenzen: Die Schranke ist sehr grob; die Rückwirkung und λ bleiben gesetzt; kein Wert für Λ; kein Mensch hat den Beweis geprüft.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Beweis und Urteil; Gegenleser zwei Opus-Instanzen; Rechnung und Buchführung Claude Sonnet (`llm/Modell-Einsatz.md`).
