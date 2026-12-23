# v5-r161: Drei Sätze im Cayley-Dickson-Turm in Lean geprüft (H644)

Runde zu einem Test (H644, k919) vom 23.12.2026, Wahl des Autors. Trägt nach Wortlaut der Vorab-Regel (a, b, c, d und e erfüllt); teilweise blind.

Testordner: [`../drei_saetze_lean_h644/`](../drei_saetze_lean_h644/README.md) (Vorab-Notiz mit Gerüst Commit c3636f0, vor dem ersten Beweisschritt). Rundentext: Label `sec:v5-r161-three-tower-theorems-lean`, Teile v5-r161.1 (Frage, Kriterien, Urteil), v5-r161.2 (was in Lean bewiesen ist), v5-r161.3 (nicht in Lean, Abweichungen, Grenzen, Ledger), angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r161_round.tex`.

Ergebnis: 48 vorab festgeschriebene Aussagen mit unverändertem Wortlaut bewiesen, über jedem formal reellen Körper der Charakteristik 0 (mit h; w, wo ψ vorkommt). CI-Lauf lean grün. In den geschriebenen Beweisen von H640 bis H642 ist kein Fehler und keine Lücke sichtbar geworden.

| Block | Inhalt | Aussagen | Urteil |
|---|---|---|---|
| M | Morenos Satz über alternative Elemente (v5-r158.3) | 7 von 7 | a erfüllt |
| A | volle Automorphismengruppe im Turm (v5-r159.3) | 22 von 22 | b erfüllt |
| S | Sorten von Kopien, Teile (1), (2), erste Hälfte von (3), Zahlen 1, 2, 7 | 18 von 18 | c erfüllt |
| E | Voraussetzungen erfüllbar (ℚ(√3)) | 1 von 1 | e erfüllt |

d (Sauberkeit) erfüllt; die Abweichung in der Form der Zusätze steht in der Ergebnis-Notiz. Nicht in Lean: unter anderem die allgemeine Zählformel und die 111 für Stufe 7, Teil (5) des Sorten-Satzes und ℝ selbst.

Grenzen: Lean prüft die Beweise, nicht ob die Aussagen die Sätze treffen (zwei Leser, Modell-Instanzen). Kein Mensch hat Aussagen oder Beweise geprüft. Die Sätze sind bekannt (Moreno 2004, Brown 1967, Eakin und Sathaye 1990), keine neue Physik.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (Cloud-Thread) für Zielaussagen, Kriterien und Urteil; Beweise Opus-Instanzen (M, A, S) und Sonnet (E); Buchführung Claude Sonnet (`llm/Modell-Einsatz.md`).
