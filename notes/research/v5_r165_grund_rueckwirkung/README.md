# v5-r165: Folgt die Rückwirkung aus der deklarierten Wirkung? (H648)

Runde zu einem Test (H648, k923) vom 24.12.2026, Wahl des Autors. Trägt teilweise nach Wortlaut der Vorab-Regel (a und c2 erfüllt, b, c1 und d nicht); in der Sache hat die Rückwirkung keinen Grund im Bestand. Teilweise blind.

Testordner: [`../grund_rueckwirkung_h648/`](../grund_rueckwirkung_h648/README.md) (Vorab-Notiz Commit 6053915, vor der Rechnung). Rundentext: Label `sec:v5-r165-origin-of-feedback`, Teile v5-r165.1 (Frage, Kriterien, Urteil), v5-r165.2 (zwei Sätze mit Beweis), v5-r165.3 (Rechnung), v5-r165.4 (was folgt und was nicht), angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r165_round.tex`.

Satz: Die deklarierte Wirkung gibt die lineare Sondengleichung $i\dot u=N[M+(\rho_{vac}/X^0+1/(\kappa X^{0\,3}))C]u$; die Kopplung hängt an der Eigenzeit $X^0$, nicht an $a$.

| Kriterium | Inhalt | Ergebnis |
|---|---|---|
| a | Herleitung ohne N = 1, X⁰ = t, zwei Werkzeuge | erfüllt (nicht blind) |
| b | 1/(κt³) = t/(λJ) auf einem Intervall | nicht erfüllt (nicht blind) |
| c1 | ein Familienmitglied gibt g = const·X⁰/J | nicht erfüllt |
| c2 | W(w < 0): Sperre und a → ∞ (Satz, Rechnung ohne Verletzung) | erfüllt |
| c3 | W(1), W(½), W(2): J unter 10⁻⁸ | je 146 von 146; Z: 143 an der Singularität, 3 unter 10⁻⁸ (ohne Schwelle) |
| d | Bestandsstelle mit w ≠ 1 | nicht erfüllt |

Grenzen: die Familie (Dichtegewicht, Quartik) ist gesetzt und für w ≠ 1 nicht kovariant; Wolfram 110 von 112 Wertepaaren gleich (2 FAIL aus der Interpolation, bleiben stehen), deshalb steht die MMA-Quittung auf `guard`; kein Mensch hat Herleitung oder Beweis geprüft.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Beweis und Urteil; Gegenleser zwei Opus-Instanzen; Rechnung und Buchführung Claude Sonnet (`llm/Modell-Einsatz.md`).
