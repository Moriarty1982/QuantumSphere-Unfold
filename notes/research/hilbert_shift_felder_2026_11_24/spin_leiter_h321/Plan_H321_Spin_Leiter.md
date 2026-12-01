# Plan H321 (Erkundung): Hat die Folge β(j_max) der abgeschnittenen Zählregel eine Lesart als Leiter?

**Stand:** 2026-12-01, vor der Rechnung festgelegt. **Erkundung, kein Test:** kein Urteil trägt/widerlegt, keine Vorhersage, Register
unverändert. Anlass: Weggabel aus H319 (Teil C), Auftrag des Autors vom 01.12.2026, 12:50 MEZ („probiere alles“). Nummern: H321, k545, k545b.
Damit nichts nachträglich ausgesucht wird, stehen die Lesarten, Kataloge und Schwellen hier vorab.

## Vorwissen geprüft
- **H319 Teil C (k543):** k_max = 1 gibt β = 0 exakt; β(2) = 0,475421; β(3) = 0,523123; β(4) = 0,538490; β(5) = 0,544571; β(10) = 0,549299.
- **r67, k396, H271:** Zählpostulat; 2^(1−γ_L) = 0,5491607 ist das Gewicht des kleinsten Spins (nachträglich bemerkt, −1,47σ in m_W).
- **H316 (k540):** Teilmengen der Spins (nur ungerade, nur gerade, k ≥ 2) und andere Gewichte je Spin; keine Abschneidung.
- **k405 (HS(−1)):** glatte Gewichte 2^(−k) = dim HS(−k); mit Casimir passen die Gewichte nicht (log₂ p_k = −0,865; −2,045; −3,170).
- **k253/k254:** Turm HS(0) bis HS(4), Dimensionen 1, 2, 4, 8, 16. Autor am 25.11.: auf HS(0)/HS(1) noch keine Masse im strengeren Sinn.
- **H314/H315:** Katalogtreffer ohne Kontrolle haben kein Gewicht; Zufallsquote mitrechnen.

## Was gerechnet wird (Skript `k545_spin_leiter.py`, Gegenprobe `k545b_gegenprobe.wl`)
- **L1 Die Leiter selbst:** γ_L(k_max), β(k_max), Rapidität η = artanh β, Zuwächse je Spin in β, β² und η, für k_max = 1 bis 30; Gewichte
  p_k = 2^(1−γ_L c(k)) der vollen Regel. Asymptotik: Verhältnis aufeinanderfolgender Zuwächse gegen 2^(−γ_L/√3).
- **L2 Fenster:** kleinstes k_max, ab dem β im 2σ-Fenster von m_W liegt, und ab dem alle vier Zeilen des β-Blocks innerhalb 2σ liegen (wie H319).
- **L3 Stufen des Turms:** Spins, deren Darstellung die Dimension einer Stufe hat (k + 1 = 2, 4, 8, 16, also k_max = 1, 3, 7, 15): β dort,
  Lage zum Fenster. Dazu die Gegenlesart k = 2^n (k_max = 1, 2, 4, 8, 16).
- **L4 Frames als Spin-Inhalt:** Welche Zählregel gehört zu R, M, P, T? (R: nur j = ½, exakt. P: γ → ∞. T: β ↦ 1/β gibt γ_L ↦ −γ_L.)
  Lage der Zwischenstufen auf der Höhenlinie.
- **L5 Katalog (Schwelle 0,05 % relativ, vorab fest):** Ziele β(2), β(3), β(4), β(5), γ_L(2), γ_L(3), γ_L(4), γ_L(5), η(2), η(3).
  Katalog: ½, ⅓, ⅔, ¼, ¾, 1/√2, 1/√3, √3/2, √(2/3), ln 2, ½ ln 3, ln 3, tanh ½, tanh 1, arctan ½, tan ½, π/6, π/12, γ_string, 2γ_string,
  φ = 0,0395773, 1/γ_string·… entfällt; für die γ-Ziele zusätzlich √2, √3, √(5/2), 3/2, 5/3, 7/4, 11/6, 9/5, 1 + γ_string·k für k = 1 bis 7,
  goldener Schnitt. Kontrolle: dieselbe Suche an Zielen, die um ±1 %, ±2 %, ±3 % verschoben sind; berichtet wird die Trefferquote.
- **L6 Nähe zu ½ ln 3:** Abstand von β(k_max) zu ½ ln 3 für alle k_max, mit dem Abstand benachbarter Stufen als Maß für den Zufall.

## Was als Befund zählt
Exakte Identitäten und Strukturaussagen (L1, L4). Zahlen aus L3, L5 und L6 gelten nur dann als Hinweis, wenn sie innerhalb der Schwelle
liegen **und** die Kontrolle keine vergleichbare Quote zeigt; sonst werden sie als Zufall geführt. Eine Lesart, die einen Wert nur umschreibt,
zählt nicht (Bilanz-Regel).
