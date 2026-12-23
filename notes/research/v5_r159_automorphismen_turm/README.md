# v5-r159: Die volle Automorphismengruppe im Turm, selbst bewiesen (H642)

Runde zu einem Test (H642, k917) vom 23.12.2026, Wahl des Autors. Trägt nach Wortlaut der Vorab-Regel (a, a′, b, c und d erfüllt); überwiegend nicht blind: blind waren nur die Zahlen 5376 und 10 752 der Ansage A2, die vier Dimensionen der Ansage A1 als Rechnung, das Gegenlesen und die Gegenprobe.

Testordner: [`../automorphismen_turm_h642/`](../automorphismen_turm_h642/README.md) (Vorab-Notiz Commit 0a1b87b, vor jeder Rechnung; Beweis erste Fassung 59f0f51, nach dem Gegenlesen e6d17eb). Rundentext: Label `sec:v5-r159-full-automorphism-group-tower`, Teile v5-r159.1 (Frage, Vorab-Notiz, Blindheit), v5-r159.2 (Satz und Beweis, wörtlich aus `beweis_v5_r159.tex`), v5-r159.3 (Rechnung und Gegenprobe), v5-r159.4 (Gegenlesen), v5-r159.5 (Urteil, Grenzen, Status), angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r159_round.tex`.

Ergebnis: Für n ≥ 3 ist jeder Automorphismus von A_{n+1} eindeutig ε^e ψ^k (g ⊕ g), also Aut(A_{n+1}) ≅ Aut(A_n) × S₃ (Satz A). Daraus Aut(A_m) ≅ Aut(𝕆) × S₃^(m−3) für m ≥ 4 (Folgerung B), und Teil 6 aus H640 gilt ohne Zitat: Die Zahl der Sorten hängt an keinem Zitat mehr (Folgerung C).

| Kriterium | Inhalt | Urteil |
|---|---|---|
| a | Beweis für alle n ≥ 4, zwei Gegenleser ohne Fehler und ohne Lücke | erfüllt |
| a′ | Fall n = 3 (Sedenionen), auf zwei Wegen | erfüllt |
| b | exakte Proben in Python, mit c 79 Teilproben, keine Abweichung | erfüllt |
| c | Ansagen A1 (Derivationen 14 auf den Stufen 3 bis 6) und A2 (1344, 2688, 5376, 10 752) | erfüllt |
| d | Gegenprobe in Wolfram, 128 von 128 Wertepaaren gleich | erfüllt |

Grenzen: Kein Mensch hat den Beweis geprüft, kein Lean. Die Aussage ist bekannt (Brown 1967 für die Stufen 4 bis 6, Eakin und Sathaye 1990 allgemein); beide Beweise sind nicht gelesen. Ein Preprint von Wilmot (arXiv:2512.07210) widerspricht für die Sedenionen; wo sein Argument abweicht, ist nicht geklärt. Absicherung, keine neue Physik.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), P3 und B4 bleiben gesetzt, Register v5.16.0 unverändert, OP1–OP5, C5, C6/T2 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Beweis, Vorab-Kriterien und Urteil; Rechnung, Runde, Wiki und Buchführung Claude Sonnet, Gegenlesen Claude Opus (Subagenten); Wolfram über MCP (`llm/Modell-Einsatz.md`).
