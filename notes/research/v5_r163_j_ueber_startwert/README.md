# v5-r163: Energie-Identität der Rückwirkung und warum J nicht unter den Startwert fällt (H646)

Runde zu einem Test (H646, k921) vom 24.12.2026, Wahl des Autors. Trägt nach Wortlaut der Vorab-Regel (a, b, c1, c2 und c3 erfüllt); teilweise blind.

Testordner: [`../j_ueber_startwert_h646/`](../j_ueber_startwert_h646/README.md) (Vorab-Notiz Commit 9e9829b, vor der Rechnung). Rundentext: Label `sec:v5-r163-energy-identity-start-value`, Teile v5-r163.1 (Frage, Kriterien, Urteil), v5-r163.2 (Satz und Beweis, Zusätze), v5-r163.3 (Rechnung), v5-r163.4 (was folgt und was nicht), angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r163_round.tex`.

Satz: Unter $g=f(t)/(\lambda J)$ ist $(\ln J)'=-(\lambda/f)\,m'$ mit $m=\mathrm{Tr}\,u^\dagger M_0u$; für wachsendes $f$ ist $|\ln J(t)-\ln J_0|\le2\lambda\|M_0\|N^2/f(t_0)$.

| Kriterium | Inhalt | Ergebnis |
|---|---|---|
| a | Beweis, zwei Gegenleser (Modell-Instanzen) | erfüllt (nicht blind) |
| b | integrierte Identität und Schranke, Saat 646 | erfüllt: 124 von 124 |
| c1 | ausgewählte Starts, f = t | erfüllt: 0 von 124 unter J₀ |
| c2 | dieselben Starts, f fest bzw. langsamer | erfüllt: fest 124 von 124; τ = 2, 4, 16: 0 %, 17,7 %, 100 % |
| c3 | nicht ausgewählte Starts (ä ≤ 0) | erfüllt: 226 von 300 (75,3 %) |

Grenzen: Der Mechanismus ist numerisch belegt, nicht bewiesen; die Rückwirkung und λ bleiben gesetzt; kein Wert für Λ; kein Mensch hat den Beweis geprüft.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Beweis und Urteil; Gegenleser zwei Opus-Instanzen; Rechnung und Buchführung Claude Sonnet (`llm/Modell-Einsatz.md`).
