# v5-r150: Bindung von Φ_e an γ_M (H633)

Runde ohne eigene Rechnung. H633 (k908) vom 22.12.2026 ist nur umbenannt nach Wortlaut der Vorab-Regel (a erfüllt, b nur mit E4, c und d nicht erfüllt). Die Bindung von Φ_e an γ_M bleibt gesetzte Relation und senkt die Seed-Liste nicht.

Testordner: [`../bindung_phi_e_gamma_m_h633/`](../bindung_phi_e_gamma_m_h633/README.md) (Vorab-Notiz Commit eadd117, Rechnung Commit afda1f5, Ergebnis Commit b0308e1, QAM-Akte mit MMA-Quittung `continue`). Rundentext: Label `sec:v5-r150-binding-phi-e-gamma-m`, Teil v5-r150.1, angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r150_round.tex`. Der Rundentext wurde nicht mit LaTeX gebaut.

| Teil | Inhalt | Urteil |
|---|---|---|
| a | H102 gleichwertig mit Versatz x = γ_M/6, also Z3 = γ_M/6; m_τ-Züge +2,27σ (Zählwert), +0,75σ (½ ln 3) (nicht blind) | erfüllt |
| b | eine Lesart L1–L4 mit \|z\| ≤ 2 beim Zählwert (L1/L4 −2,27σ, L2 −7,18σ, L3 über 260σ; mit ½ ln 3 L1, L2, L4 innerhalb) | nicht erfüllt (nur mit E4) |
| c | Zufallskontrolle zu b (p = 0,00475) | nicht erfüllt, weil b nicht erfüllt |
| d | jedes der vier Stücke (⅓, ½, γ_M als Winkel, π/4) im Bestand hergeleitet (gezielte Suche) | für kein Stück erfüllt |

Grenzen: L4 ist per Konstruktion gleich L1 (Mangel der Vorab-Notiz); Messwerte wie in k525/k527, nicht neu am Original geprüft; p aus Teil c, die Varianten L2b/L2c und Teil d sind nicht in Wolfram nachgerechnet.

Python und Wolfram über MCP: 42 Vergleichswerte, größte relative Abweichung 2,0·10⁻¹⁰ bei den 29 eng verglichenen. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5, C5, C6/T2 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche, Rechnung, Gegenprobe und Buchführung Claude Sonnet 5.6 (Subagenten), Wolfram über MCP; Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).
