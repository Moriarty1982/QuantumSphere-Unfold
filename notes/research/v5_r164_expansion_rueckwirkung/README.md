# v5-r164: Hält die Expansion unter der Rückwirkung an? (H647)

Runde zu einem Test (H647, k922) vom 24.12.2026, Wahl des Autors. Trägt nach Wortlaut der Vorab-Regel (a, b1, b2, b3, c1 und c2 erfüllt); teilweise blind.

Testordner: [`../expansion_rueckwirkung_h647/`](../expansion_rueckwirkung_h647/README.md) (Vorab-Notiz Commit 24f9b28, vor der Rechnung). Rundentext: Label `sec:v5-r164-expansion-under-feedback`, Teile v5-r164.1 (Frage, Kriterien, Urteil), v5-r164.2 (drei Sätze mit Beweis), v5-r164.3 (Rechnung), v5-r164.4 (was folgt und was nicht), angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r164_round.tex`.

Satz: Unter $a^3=\lambda J/t$ ist $e^{-8\lambda}t_0/t\le a^3(t)/a^3(t_0)\le e^{8\lambda}t_0/t$; $a^3t\to\lambda J_\infty>0$, also fällt $a$ genau wie $t^{-1/3}$.

| Kriterium | Inhalt | Ergebnis |
|---|---|---|
| a | Sätze 1 bis 3, zwei Gegenleser (Modell-Instanzen; siehe `Beweis_H647.md`, „Nach dem Gegenlesen“) | erfüllt (nicht blind) |
| b1 | f = t: erste Expansion endet vor t = 64 | erfüllt: 141 von 141 (Median t_E 1,05; ohne Rückwirkung 0,94) |
| b2 | f = t: a(64) < a(t₀) | erfüllt: 141 von 141 |
| b3 | f = t: größte Expansion | erfüllt: Median 0,09 e-Falten |
| c1 | q = 1, q = 3: a(64) > a(t₀) | erfüllt: 141 von 141 |
| c2 | q = 3: mindestens drei Vorzeichenwechsel von H | erfüllt: 141 von 141 |
| c3 | q = 3: Täler und Gipfel | nach Wortlaut erfüllt, die Abschätzung „Täler von der Ordnung 1“ ist falsch |

Grenzen: a³ = (J/J₀)t^q·t₀^(3−q) mit q ≥ 0 sind neue Setzungen; q = 3 ist jenseits von t = 16 nicht unabhängig geprüft; die Rückwirkung und λ bleiben gesetzt; kein Wert für Λ; kein Mensch hat den Beweis geprüft.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Beweis und Urteil; Gegenleser zwei Opus-Instanzen; Rechnung und Buchführung Claude Sonnet (`llm/Modell-Einsatz.md`).
