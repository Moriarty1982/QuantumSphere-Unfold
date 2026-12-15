# H601 · Mittelfeld der Kompensator-Quartik (H387) um ein Kondensat: Ergebnis

15.12.2026. Vorab `Vorab_H601_Mittelfeld_Kompensator.md` (Commit fb06ae24, vor der Rechnung). Hauptrechnung k874 (Python,
`k874_test_h601.py` → `k874_out.txt`; erster Lauf `k874_out_lauf1.txt`), Gegenprobe k874b (Wolfram-MCP, `k874b_gegenprobe.wl` → `k874b_out.txt`).
Modell: Hypothese, Vorab, Rechnung und Urteil Claude Opus 5.5 (Denktiefe nicht dokumentiert).

**Urteil: widerlegt** (nach Wortlaut der Vorab-Regel: Kriterium b nicht erfüllt). Die Statik trägt (nicht blind): In der reell-linearen
Hebung L2 (J_B antilinear wie im Bestand) liegt jedes Minimum bei J_B F̄₀ = ±F₀, und die Hesse-Form ist dort exakt die Strafform aus H600
mit **Verstimmung = Paarstärke m = 2gr² aus der Stationarität**, ohne Abstimmung, plus **eine** Rang-1-Radialmode mit festem Gewicht
2(α₀ − 2g)r² = −μ². Diese Radialmode zerstört aber den Deckel in der Feldzeit Z2: das volle System ist instabil (max Re 0,47–0,90 bei θ = 0,
alle 60 Fälle), die Projektorform allein ist stabil mit Jordan-Blöcken. Die Radialmode lässt sich nicht abschalten (ihr Gewicht ist −μ², also
null nur ohne Kondensat). Im Bestand ist 𝓗_C außerdem eine hermitesche (ℂ-lineare) Matrix, also Hebung L1, und dort entsteht keine
Projektorform. Seed-Liste: **gleich** (6 Zahlen, 1 Bit, 8 Setzungen).

## Teil a · L1 (ℂ-linear, 𝓗_C hermitesch) — erfüllt
- Antilinearer Teil der Hesse-Form in allen 20 Kondensaten vom reellen Rang 2 (aus (δ⟨F, XF⟩)²), relativer Abstand zur vollen J_B-Paarform
  ≥ 0,99: keine Projektorform.
- Kein Jordan-Block bei θ = 0 in 20 Richtungen (0/20). Werkzeug-Berichtigung: Lauf 1 meldete 20/20, weil `jordan_info` am gerundeten
  Eigenwert mit `null_space` prüfte und nahe entartete Cluster als Jordan las; Lauf 2 zählt die Singulärwerte am Clustermittel. Lauf 1 bleibt
  als `k874_out_lauf1.txt` stehen; die übrigen Zahlen sind in beiden Läufen gleich.

## Teil b · L2 (J_B antilinear) — nicht erfüllt
- **b1 erfüllt:** 50/50 Minimierungen enden bei J_B F̄₀ = ±F₀ (Abweichung ≤ 1,4·10⁻⁸; + 27, − 23), r² = −μ²/(2(α₀ − 2g)) wie von Hand.
- **b2 nach Wortlaut FAIL, in der Sache erfüllt:** Rang des Rests 1, |m − 2gr²| ≤ 7,8·10⁻⁹, aber Rest gegen den Radialteil 1,8·10⁻⁷ > 10⁻⁸
  (Genauigkeit des BFGS-Minimums). Nachtrag N1 mit exakt projiziertem Kondensat: Rest 10⁻¹⁵; Wolfram W1 exakt (rationales Kondensat).
  Hesse/2 = m(|δF|² ∓ Re δFᵀJ_BδF) + (α₀ − 2g)(2 Re F₀†δF)², m = 2gr², Radialgewicht 2(α₀ − 2g)r² = −μ².
- **b3 Stabilität nicht erfüllt:** θ = 0, 3 Parametersätze × 20 Richtungen, max Re 0,90. Jordan-Blöcke bleiben (je Fall 14 fehlende
  Eigenvektoren statt 16). Kontrolle Paarteil × (1 ± 0,05): ebenfalls instabil. θ = π/6, π/4, π/2: alle instabil.
- **Nachtrag N2/N3 (nicht vorab):** Projektor allein stabil (max Re 2,6·10⁻⁸), Radialteil allein stabil (1,1·10⁻⁸), beide zusammen instabil
  (0,61). Skaliert man den Radialteil mit ε, wird das System erst oberhalb einer Schwelle instabil (ε* je nach Richtung und Parametern
  0,06–0,53 des Bestandswerts); der Bestandswert ε = 1 liegt in allen geprüften Fällen darüber.
- **Wolfram (exakt):** W0 Kondensat stationär, W1 Zerlegung exakt, W2 Projektor allein: dim Kern(A − i) = 16, dim Kern(A − i)² = 32,
  max Re 9·10⁻²⁷; W3 mit Radialteil: max Re 0,471284491064 (Python 0,4712844911), Kern 14/28.

## Teil c · Bestand — nicht erfüllt
- **c1:** 𝓗_C ist im Bestand eine hermitesche Matrix (`hc-dynamics-and-geometry.tex` Z. 240–258: Strafe λ_H Tr(H − Λ)², [A, H], Ward-Identität;
  H387 B1), also ℂ-linear auf dem komplexen Feld: Hebung L1.
- **c2:** keine Fundstelle führt den Kompensator reell-linear mit antilinearem J_B auf dem Feld (J_B ist antilinear, r02.3, aber nicht als
  Kanal von 𝓗_C).
- **c3:** α₀ > 2g und ein Kondensat F₀ mit J_B F̄₀ = ±F₀ gibt der Bestand nicht (H387: kein Ψ⁴-Glied).

## Hergeleitet / gesetzt / nachträglich
| Aussage | Status |
|---|---|
| L2: Minimum bei J_B F̄₀ = ±F₀, Hesse = Strafform mit |g| = μ aus der Stationarität + Rang-1-Radialmode (Gewicht −μ²) | hergeleitet (nicht blind, exakt) |
| Radialmode macht die Stelle in Z2 instabil, Projektor allein Deckel | hergeleitet (blind, numerisch und Wolfram 40 Stellen) |
| L1 (Bestandsform): keine Projektorform, kein Jordan-Block | hergeleitet |
| Hebung L2, α₀ > 2g, μ² < 0 | gesetzt (nicht im Bestand) |
| Schwelle ε* der Radialmode, θ ≠ 0 | nachträglich, Erkundung |

## Folgen
- **Seed-Liste:** gleich. „Kompensator als Strafe auf das Feld“ (H600) bleibt gesetzt; das Mittelfeld ersetzt die Setzung nicht, weil der
  Betrag des Kondensats als eigene Mode mitschwingt.
- **Register v5.13.0** unverändert, OP1–OP5 offen.
- **Möglicher Folgetest:** Kondensat mit festem Betrag (Zwangsbedingung |F| = r, σ-Modell-artig, ohne Radialmode) — trägt dann die
  Strafform mit |g| = μ allein, und steht eine solche Bedingung im Bestand?
