# Vorab H616 (k889): Ist γ_P ≈ β_sym/2 mehr als Zufall (OP1)

15.12.2026, vor der Rechnung festgeschrieben. Wahl des Autors auf der Karte nach H615: „γ_P ≈ β_sym/2 prüfen“. Die Nähe wurde in H614
nachträglich gesehen (kein Befund), ebenso γ_M/γ_P ≈ √3/2.

## Vorwissen geprüft
- H614 (k887): γ_T = 0,127384023140948, γ_M = 0,237532957965921, γ_P = 0,274066858232830; β_sym/2 = 0,274703 (Abstand 6,4·10⁻⁴,
  relativ 2,3·10⁻³); γ_M/γ_P = 0,866697 gegen √3/2 (Abstand 6,7·10⁻⁴). Wörterbuch cosh 2ε = Verhältnis, t = tanh ε, λ = t/2: für M/T ist
  t = β_sym, also λ_M = β_sym/2. Die Nähe heißt in dieser Sprache γ_P ≈ λ_M.
- H613 (k886): Zufallskontrolle eines 0,15-%-Treffers gab p_global = 0,0108, also Zufall; Lehre: bei Treffern im Bereich 10⁻³ mit Katalog prüfen.
- H316 (Nähe β_sym ≈ ½ ln 3 folgt nicht aus der Zählregel), H315 (Katalogtreffer, Quote 9,3 %), H271.
- Moran-Erkundung `op1_moran_geometry_2026_11_17/`: γ_X = D_X·γ_T, D_P = 2,151501, D_M = γ_L; β_sym = √((γ_L − 1)/(γ_L + 1)).
  Also γ_P = D_P·ln 2/(π√3) und β_sym/2 = ½√((D_M − 1)/(D_M + 1)): zwei verschiedene Funktionen zweier Moran-Wurzeln, kein gemeinsamer
  Ausdruck bekannt.
- Bestand zur P-Zählung (Ghosh–Mitra, alle 2j + 1): nur als Zählung von P, „P zählt alles“ gesetzt (H614).

## Frame
γ_P gehört zur Zählung von P, β_sym zur Rapidität von M gegen R (Konvention F). Vergleich nur über das H614-Wörterbuch (λ = t/2) als Lesart;
ohne Wörterbuch ist der Vergleich frame-fremd.

## Prüfungen (vorab fest)
- **a (nicht blind):** exakte Werte auf 30 Stellen (mpmath, Wolfram); Abstand r₀ = |2γ_P/β_sym − 1| und r₁ = |2γ_M/(√3 γ_P) − 1|; keine
  Identität (Abstand > 10⁻⁹). Handwerte r₀ ≈ 2,3·10⁻³, r₁ ≈ 7,7·10⁻⁴.
- **b1 (Look-elsewhere):** Katalog K = {γ_T, γ_M, γ_P, β_sym, γ_L, ½ ln 3, D_P}, Faktoren F = {1, 2, 3, 4, ½, ⅓, ¼, ⅔, 3/2, ¾, 4/3, √2, √3,
  1/√2, 1/√3, √3/2, 2/√3}. Gemessen wird für jedes Zahlenpaar (x, y) aus K (x ≠ y) und jedes f ∈ F der Abstand |x/(f·y) − 1|. Statistik
  N(r) = Zahl der Paare-mit-Faktor mit Abstand ≤ r. Nullmodell: 2000 Kataloge, in denen jede der sieben Zahlen durch eine log-gleichverteilte
  Zufallszahl im selben Dekadenbereich [0,1; 3] ersetzt ist (Saat 616); p₀ = Anteil der Zufallskataloge mit N(r₀) ≥ N_real(r₀).
  b1 erfüllt, wenn p₀ ≤ 0,01.
- **b2:** dasselbe nur für die gezielte Frage „Zahl der P-Zählung ≈ Faktor × Zahl von M“ (Paare (γ_P oder D_P) gegen (β_sym, γ_M, γ_L)),
  Nullmodell: γ_P zufällig log-gleichverteilt in [0,1; 1], Anteil p₂ mit Treffer ≤ r₀; b2 erfüllt, wenn p₂ ≤ 0,01.
- **c:** Eine Bestandsstelle verbindet die P-Zählung (alle 2j + 1) mit der Rapidität von M oder der Rate der Strafe (λ_M).
- **Urteil:** trägt = (b1 oder b2) und c; trägt teilweise = b1 oder b2 oder c; widerlegt = keins davon (Nähe ist mit Zufall verträglich).

## Erwartung (vor der Rechnung)
Widerlegt: bei sieben Zahlen und 17 Faktoren liegen Paare im Abstand 2·10⁻³ häufig (p₀ und p₂ deutlich über 0,01), c nicht erfüllt.

## Seed-Liste
Könnte senken: Zählpostulat bzw. „P zählt alles“ (P-Zählung). Wahrscheinlich gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Werkzeuge
Python (numpy, mpmath, scipy) `k889_test_h616.py` → `k889_out.txt`; Wolfram `k889b_gegenprobe.wl` (γ-Werte und Abstände r₀, r₁ hochgenau).
