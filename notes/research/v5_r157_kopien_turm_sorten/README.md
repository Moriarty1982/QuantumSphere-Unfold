# v5-r157: Die Sorten von Kopien im Cayley–Dickson-Turm als Satz (H640)

Runde zu einem Test (H640, k915) vom 23.12.2026, Wahl des Autors. Trägt nach Wortlaut der Vorab-Regel (a mit geschlossenen Lücken, b1 bis b6 und c erfüllt); teilweise blind: blind waren die Rechnung auf Stufe 7 und die Gegenprobe, nicht blind der Beweis.

Testordner: [`../kopien_turm_sorten_h640/`](../kopien_turm_sorten_h640/README.md) (Vorab-Notiz mit der Ansage für Stufe 7 Commit 74c0575, Beweis Commit f9ff826, beide vor der Rechnung; die nach dem Gegenlesen geschlossenen Lücken mit der Ergebnis-Notiz). Rundentext: Label `sec:v5-r157-copy-orbits-tower`, Teile v5-r157.1 (Satz, Test und Urteil), v5-r157.2 (Beweis), v5-r157.3 (Prüfungen, Literatur, Status), angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r157_round.tex`. Probesatz des Rundentexts allein (pdflatex mit T1, ohne hyperref, Verweise auf andere Runden offen): 9 Seiten, kein Fehler, keine überlaufende Zeile; der Companion selbst ist für diese Runde nicht gebaut.

Ergebnis: Zwei Kopien sind von derselben Sorte, wenn eine Abbildung der von Browns Automorphismen erzeugten Gruppe Σ_n sie ineinander überführt. Für die Stufen 4 bis 8 gibt es 1, 2, 7, 111, 561 431 Sorten. Die 111 auf Stufe 7 (je r 1, 7, 7, 20, 14, 32, 14, 16, mit Bahnlängen) waren vorab angesagt und sind direkt in der Algebra und in Wolfram bestätigt.

| Teil | Inhalt | Urteil |
|---|---|---|
| a | Beweis der Teile 1 bis 5 für alle n ≥ 4 | erfüllt, mit geschlossenen Lücken L1 bis L3 |
| b | Stufe 7 direkt in der Algebra (b1 bis b6) | erfüllt |
| c | Gegenprobe in Wolfram, 78 von 78 Wertepaaren gleich | erfüllt |
| d | Stufe 8 über Formel und zweiten Weg: 561 431, davon 6194 oktonionisch | bestätigt (kein Kriterium) |
| e | Literatur: keine Zählung für n ≥ 5 gefunden (kein Neuheitsnachweis) | kein Kriterium |

Grenzen: Kein Mensch hat den Beweis geprüft, kein Lean. Der Satz über die volle Automorphismengruppe (Teil 6) und Morenos Theorem 3.3 (letzter Satz von Teil 5) sind zitiert, nicht bewiesen.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), P3 und B4 bleiben gesetzt, Register v5.16.0 unverändert, OP1–OP5, C5, C6/T2 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (Cloud-Thread) für Satz, Beweis, Ansage, Kriterien und Urteil; Rechnung, Gegenprobe, Gegenlesen, Literatursuche und Buchführung durch Subagenten; Wolfram über MCP (`llm/Modell-Einsatz.md`).
