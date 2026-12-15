# Vorab H615 (k888): Welche Fläche trägt drei Kopien je Skala (OP1)

15.12.2026, vor der Rechnung festgeschrieben. Wahl des Autors auf der Karte nach H614: „Drei Kopien je Skala“. Anschluss an H610
(Nachtrag: eine Fläche mit d ≥ 2,2688 trüge drei Kopien) und H611 (Julia-Dimension).

## Vorwissen geprüft
- `notes/research/op1_moran_geometry_2026_11_17/` (Erkundung): Zählgleichung = Moran-Gleichung Σ_j g(j) r_j^D = 1, r_j = 2^{−a(j)/a(½)},
  a(j) = √(j(j+1)); D = γ/γ_T; Leiter T/M/P ↔ d = 1/2/3; „zwei Kopien je Skala“ = größte ganze Kopienzahl auf einer Fläche (d = 2).
  β² = (D − 1)/(D + 1).
- H610 (k883): Koch-Fläche d_K = 2,261860 trägt genau w = 2 (Σ 3 r^{d_K} = 1,0067), Schwelle D(w = 3) = 2,2688.
- H611 (k884): Julia-Dimension δ = 1,2962 bei γ = 0; Lesarten 1 + δ = 2,2962, 2δ = 2,5925 (keine im Fenster).
- H614 (k887): Wörterbuch cosh 2ε = Verhältnis der Zählungen, t = tanh ε, λ = t/2; Kontrolle M/T gibt β_sym.
- H237/H241/H247: drei G₂-Kopien und Kopien-ℤ₃ (ψ) im Bestand, dort als Generationen bzw. Kopien der Feldgleichung, nicht als Zählgewicht (zu prüfen in c).

## Frame
Zählung in Einheiten des T-Quants (Moran-Form), Vergleich über β² = (D − 1)/(D + 1) mit Fenster A (k358, 2σ von m_W):
β ∈ [0,549069; 0,549779]. Wörterbuch-Ablesungen wie H614 (cosh 2ε = D_3/D_X).

## Lesarten (vorab fest)
- **L1 Inventar:** feste Liste von Bestands-Dimensionen d: 1, 2, 3 (Leiter), d_K = 1 + log 4/log 3 (H610), 1 + δ_J und 2δ_J (H611),
  1 + log₂ 3 (lineares Spektrum × Strecke), D_M, D_P, 1 + D_M, 1 + D_P. Für jedes d: w_max(d) = größtes ganzes w mit D_w ≤ d, D_w aus
  Σ_j w r_j^D = 1 (Packbedingung wie H610, heuristisch für nicht ganzes d).
- **L2 Ablesungen der Drei-Kopien-Zählung:** D_3 (w = 3); β = √((D_3 − 1)/(D_3 + 1)); t = tanh(½ arcosh(D_3/D_X)) für X ∈ {T, M, P}, λ = t/2.
- **L3 Bestand:** Liest eine Bestandsstelle die drei G₂-Kopien bzw. ψ als Kopien je Skala der Zählgleichung, oder führt sie eine Zählfläche
  mit d ∈ [D_3, D_4)?

## Kriterien (vorab)
- **a (nicht blind):** In der Liste L1 trägt genau 1 + δ_J = 2,2962 w_max = 3 (Handwerte D_3 = 2,2688, D_4 = 2,5769; 1 + log₂ 3 = 2,585 und
  2δ_J = 2,5925 tragen 4).
- **b1:** Eine Ablesung aus L2 liegt im Fenster A (β) oder t bzw. λ liegt innerhalb 10⁻³ von einem Ziel (t ∈ {½, 1}, λ ∈ {¼, ½}), und unter
  2000 zufälligen D ∈ [2, 3] statt D_3 (dieselben Ablesungen, Saat 615) trifft höchstens ein Anteil p ≤ 0,05 mindestens so oft.
- **b2:** Eine Ablesung ist exakt (Abstand < 10⁻⁹) eine Bestandszahl: D_3 ∈ {γ_L, 1 + δ_J, d_K}, β = ½ ln 3 oder t ∈ {½, 1}.
- **c:** L3 bejaht (Fundstelle).
- **Urteil:** trägt = (b1 oder b2) und c; trägt teilweise = b1 oder b2 oder c; nur umbenannt = nur a; widerlegt = keine Fläche der Liste
  trägt w_max = 3.

## Erwartung (vor der Rechnung)
Nur umbenannt: 1 + δ_J trägt drei Kopien, aber D_3 gibt β ≈ 0,623 (weit außerhalb), die Wörterbuch-Ablesungen treffen kein Ziel, und die
G₂-Kopien stehen im Bestand als Generationen, nicht als Zählgewicht.

## Seed-Liste
Könnte senken: das Zählpostulat (Gewicht 2 je Spin) hinter β_sym/Z1. Wahrscheinlich gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Werkzeuge
Python (numpy, scipy brentq) `k888_test_h615.py` → `k888_out.txt`; Wolfram-Gegenprobe `k888b_gegenprobe.wl` (D_w für w = 1…5, β, t).
