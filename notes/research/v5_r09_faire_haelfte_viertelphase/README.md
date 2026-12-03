# v5-r09: faire Hälfte des Kerns, Viertelphase W und Sonden-Koframe (H379–H381)

Runde ohne eigene Rechnung. Auftrag des Autors vom 03.12.2026 (Karte „Anhalten, Runde v5-r09“): Strang „W aus OP5-Sonden“ ruht; H379, H380, H381 und die Erkundungen #626, #627, #628 werden als Runde festgehalten.
Register v5.9.0 unverändert. Seed-Liste ebenfalls unverändert (7 Zahlen, 2 Bits, 11 Setzungen). Rundentext: `rounds/v5_r09_round.tex` (Label `sec:v5-r09-fair-half-quarter-phase`).

| Teile | Tests | Inhalt | Urteile |
|---|---|---|---|
| r09.1 | H379 (k607) | K = ⅔ (Z2) und λ = ⅔ (Z4) aus demselben ebenen Rahmen: λ = d/N, K = 1/(N cos²θ), in der Ebene bei 45° K = λ = 2/N für jedes N, im Simplex d ≥ 3 nicht; K = λ ⇔ cos²θ = 1/d, also Z2 in anderer Form; die beiden ⅔ messen verschiedene Vektoren | trägt teilweise |
| r09.2 | H380 (k608) | K = ⅔ ⇔ Kern fair unter der Zeitumkehr C; 422 Wörter, 13 Kernblöcke, nur „Drehung mal C“ mit Achse 45°; Familie T(a, b) = exp(a L8 + b R8)·C, die Feldregel wählt keine; erzwungen nur durch eine zweite Zeitumkehr (= T1 aus H322); Strang „Grund für 45°“ angehalten | trägt teilweise |
| r09.3 | Erkundung HC-Viertelphase (#626) | W = P₊ − iP₋ bedingt konstruierbar (≈ 4,85 %), Mehrkern-Operationen und gemeinsame Ablesung ohne Feldherkunft; kein Test | Erkundung |
| r09.4 | Erkundung W-Vermittler (#627) | Kreuzblock Rang 2, Singulärwerte 3:1; ε = 2g ⇔ Nullmode des geraden Blocks, vom Bestand nicht festgelegt; kein Test | Erkundung |
| r09.5 | Erkundung Sonden-Koframe (#628) | Auslese e^a = DX^a, Vektortorsion V_t = 1/t − H, Π_Sonden − ρ_vac = 1/(κt²); drei Sondenmoden geschlossen, a³t beschränkt; kein Test | Erkundung |
| r09.6 | H381 (k609) | Koframe legt ε = 2g nicht fest: ε = 2g weder Rand noch Extremum der zulässigen Menge, Nullmode nur im Grenzwert t → ∞, keine adiabatische Auszeichnung | widerlegt |

Bilanz (H379, H380 in Folge „trägt teilweise“ zu Z2): die offene Wahl ist von „warum 45°“ zu „warum ist der Kern unter einer anderen Zeitumkehr fest als der, mit der abgelesen wird“ gewandert; durchgehend dieselbe eine Wahl, ein Winkel zwischen zwei Achsen. Beide Lücken von W (Diagonalenergie, gemeinsame Mehrkern-Ablesung) bleiben offen; Z2 bleibt gesetzt; der Strang „W aus OP5-Sonden“ ruht auf Wunsch des Autors.
Guard-Linter: 0 Treffer (`tools/qs.py guards` und `guard_linter.py` ab Zeile 2773); das Symbol W (Viertelphase) löst nichts aus. Kein lokaler LaTeX-Bau (kein pdflatex in dieser Sitzung), Klammern, Umgebungen und Mathe-Modus von Hand und per Skript auf Gleichgewicht geprüft.
Guards unverändert; OP1–OP5, C5, C6/T2 offen. Keine Veröffentlichung, kein Zenodo-Schritt. Nächste Runde: v5-r10.
