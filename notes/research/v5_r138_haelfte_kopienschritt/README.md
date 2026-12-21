# v5-r138: Die Hälfte der Paarüberlappung und der Kopienschritt (H620)

Runde ohne eigene Rechnung. Die Hälfte der Paarüberlappung kennzeichnet den Kopienschritt nicht in der vorab festgelegten Form. H620 (k893) vom 21.12.2026 ist nach Wortlaut der Vorab-Regel widerlegt: Teil a erfüllt (nicht blind), Teil b nicht erfüllt, Teil c nicht erfüllt. Mangel der Vorab-Notiz: die Exponentensumme e ist kein Gruppeninvariant, weil B U B = C U C = D̃ U D̃ = U⁻¹.

Testordner: [`../haelfte_kopienschritt_h620/`](../haelfte_kopienschritt_h620/README.md) (Vorab-Notiz Commit 6c5540b, Nachtrag 15507da, Ergebnis Commit 61876c6, QAM-Akte mit MMA-Quittung `continue`). Rundentext: Label `sec:v5-r138-pair-half-copy-step`, Teil v5-r138.1, angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r138_round.tex`. Der Rundentext wurde nicht mit LaTeX gebaut.

| Teil | Inhalt | Urteil |
|---|---|---|
| r138.1 (a) | U⊗U dreht auf Sym²(span(f,l)) die Ebene {f⊙l, (ff−ll)/√2} um 2π/3; r(U) = r(U⁻¹) = −½, ψ₀+ψ₁+ψ₂ = 0, Gram Rang 2 (exakt, nicht blind) | erfüllt |
| r138.1 (b) | 202 von 3352 Wörtern (Länge ≤ 5, Erzeuger B, C, D̃ = D + Z, T̂, U, U⁻¹) mit e ≡ 0 (mod 3) haben \|r\| = ½; kein U-freies Wort (0 von 1364); 1304 von 5978 bei e ≢ 0 | nicht erfüllt |
| r138.1 (c) | Wandtausch-Wörter 1292 (e ≢ 0) und 714 (e ≡ 0); Wandtausch A₋E₄ = diag(−1,1)·A₊D̃E₄, r(D̃) = −1; keine Bestandsstelle | nicht erfüllt |

Nachträglich (k893c, kein Befund der Vorab-Regel): mit wirksamer Schrittzahl e′ gilt auf T-freien Wörtern \|r\| ∈ {0, ½, 1} und \|r\| = ½ nur bei e′ ≢ 0 (mod 3).

Python 6 PASS, 2 FAIL (Kriterien b, c1), Wolfram gleich. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5, C5, C6/T2 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Opus 5.5 (Cloud-Thread) für Vorab, Rechnung und Urteil; Runde per Sonnet-Subagent; Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).
