# Vorab H617 (k890): Erklärt eine Zähl-Leiter beide Nähen γ_P ≈ β_sym/2 und γ_M ≈ (√3/2)·γ_P? (OP1)

15.12.2026, vor der Rechnung festgeschrieben. Wahl des Autors auf der Karte nach H616: „Beide Nähen blind testen“ (ein vorab
festgelegter Ausdruck soll beide Nähen zugleich erklären und wird an einer dritten Zahl geprüft).

## Vorwissen geprüft
- H616 (k889): r₀ = |2γ_P/β_sym − 1| = 2,3151·10⁻³, r₁ = |2γ_M/(√3 γ_P) − 1| = 7,756·10⁻⁴; keine Identität; gezielt p₂ = 0,076;
  unabhängiger Katalog (nachträglich) p₀′ = 0,0055 nur für die Häufung beider Nähen. Lehre: keine definitorisch gekoppelten Zahlen im Katalog.
- H614 (k887): γ_T = 0,127384023140948, γ_M = 0,237532957965921, γ_P = 0,274066858232830.
- Bestand (Seed_Liste Z1, H519; `qam_hc_flaechenquantum_2026_11_07.md`): alle drei γ lösen dieselbe Zählgleichung
  Σ_j g(j)·e^{−2πγ a(j)} = 1 mit a(j) = √(j(j+1)): T nur j = ½ mit g = 2 (γ_T = ln 2/(π√3)), M alle j mit g = 2, P alle j mit g = 2j + 1.
  β_sym = √((D_M − 1)/(D_M + 1)), D_M = γ_M/γ_T.
- H615 (k888): Moran-Form, D_w für w Kopien; H288/H480: Fläche „glatt“ j + ½ gegen Casimir.
- Keine Bestandsstelle führt eine Familie von Zählgewichten zwischen M und P (nach Suche `g(j)`, `2j+1`, „Gewicht“ in notes/research).

## Der Ausdruck (vorab fest)
Gewichtsfamilie g_s(j) = 2^{1−s}·(2j + 1)^s. Sie hat bei j = ½ immer g = 2 (also denselben eingefrorenen Zustand γ_T), s = 0 ist M,
s = 1 ist P. γ_s sei die Lösung von Σ_{j ≥ ½} g_s(j)·e^{−2πγ a(j)} = 1 (Casimir-Fläche wie im Bestand).

**Ausdruck E (geometrische Leiter mit Anker β_sym/2):** γ_s = (β_sym/2)·(√3/2)^{1−s}.
Er gibt bei s = 1 die erste Nähe (γ_P ≈ β_sym/2) und bei s = 0 die zweite (γ_M ≈ (√3/2)·γ_P) und sagt drei weitere Zahlen voraus:
- s = 2 (g = ½(2j + 1)²): γ_E = β_sym/√3 = 0,317199…
- s = ½ (g = √2·√(2j + 1)): γ_E = (β_sym/2)·(√3/2)^{½} = 0,25565…
- s = −1 (g = 4/(2j + 1)): γ_E = (β_sym/2)·¾ = 0,20603…
Die tatsächlichen γ_s sind vor dieser Notiz nicht gerechnet (blind).

## Prüfungen (vorab fest)
- **a (Konsistenz):** γ_0 = γ_M und γ_1 = γ_P aus der Familie reproduziert (relativ ≤ 10⁻¹²), Python und Wolfram.
- **b (blind, Kern):** Abstand δ_s = |γ_s/γ_E(s) − 1| für s ∈ {2, ½, −1}. Treffer, wenn δ_s ≤ 3·10⁻³ (Größe der Ausgangs-Nähen, r₀ = 2,3·10⁻³).
  Zufallsmaß: eine Zahl log-gleichverteilt über einen Faktor 2 trifft ein Fenster ±3·10⁻³ mit Wahrscheinlichkeit ≈ 0,009 je Zahl.
- **c:** Eine Bestandsstelle führt eine Gewichtsfamilie zwischen M und P oder einen Leiter-Quotienten √3/2 der Zählpunkte.
- **d (Kontrolle, nicht blind):** dieselben zwei Nähen mit „glatter“ Fläche a(j) = j + ½ (H288) statt Casimir. Von Hand vor dieser Notiz
  gerechnet (daher nicht blind): γ_T = ln 2/(2π), γ_M = ln 2/π, β = 1/√3, γ_P = −ln y/π mit y³ − y² − 2y + 1 = 0 (y ≈ 0,4450);
  2γ_P/β ≈ 0,893, γ_M/γ_P ≈ 0,856 — beide Nähen verschwinden. Nur zur Einordnung, geht nicht ins Urteil.
- **Urteil:** trägt = alle drei Treffer in b und c; trägt teilweise = mindestens ein Treffer in b, oder c; widerlegt = kein Treffer und c nicht
  erfüllt (die Nähen haben keine gemeinsame Leiter, Zufall bleibt die einfachste Lesart).

## Erwartung (vor der Rechnung)
Widerlegt. Die Zählpunkte γ_s sind glatte, nicht geometrische Funktionen von s; die Ausgangs-Nähen sind nach H616 mit Zufall verträglich,
und die Kontrolle d zeigt, dass sie an der Casimir-Fläche hängen.

## Frame
Alle γ_s sind Zählpunkte derselben Zählgleichung (Horizont-Zählung, R/M/T/P nur über die Gewichte); β_sym ist die Rapidität von M gegen R
über D_M (Bestand). Der Vergleich γ ↔ β_sym/2 ist eine Lesart (H614-Wörterbuch λ = t/2), keine Abbildung.

## Seed-Liste
Könnte senken: Zählpostulat (Gewicht 2 bzw. „P zählt alles“), falls eine Leiter M und P verbände. Wahrscheinlich gleich (6 Zahlen, 1 Bit,
8 Setzungen).

## Werkzeuge
Python (mpmath, dps 40, Summe bis 2j = 2000) `k890_test_h617.py` → `k890_out.txt`; Wolfram `k890b_gegenprobe.wl` (γ_s für alle fünf s).
