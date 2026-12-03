# H384 · Ist der Kopplungsvektor des W-Vermittlers der Koide-Kern bei 45° (Z2) in der Triade? Ergebnis

03.12.2026. Vorab `Vorab_H384.md` (fb4f136). Hauptrechnung k612 (Python/SymPy, `k612_test_h384.py` → `k612_out.txt`), Gegenprobe k612b
(Wolfram, Endstand des Skripts gelaufen, Ausgabe `k612b_out.txt`). Rechnung von einem kleinen Modell, Hypothese, Kriterium und Urteil vom
starken Modell. Python und Wolfram stimmen in allen Werten überein.

**Urteil: trägt teilweise.** Der W-Vektor ist exakt der 45°-Zustand der geraden Triaden-Ebene (s, e₃), und seine Spiegelung J_v hat genau die Form,
die in H380 den Koide-Kern festlegt (L8·C, Achse 45°, antikommutiert mit der Ablese-Spiegelung). Die W-Wahl und Z2 sind also **dieselbe Form
einer Wahl**. Der Bestand liefert sie auf der Triade aber nicht: Alle Triadenoperatoren des Bestands sind in der Basis (s, d, e₃) diagonal und haben
nur die Achsen 0° und 90°. Eine Abbildung der Kern-Ebene auf die Triade steht nirgends. Seed-Liste: **gleich**.

## A · Form (nicht blind, exakt)
- H = −g + 4g|v⟩⟨v| = 2g(½ + J_v), J_v = 2|v⟩⟨v| − 1; Spektrum von ½ + J_v = {3/2, −½, −½}.
- v = (s + e₃)/√2, also 45° in (s, e₃), ⟨v|d⟩ = 0.
- Für v_κ = cos κ·s + sin κ·e₃: Kanalrest = −λ² cos²κ cos 2κ = 6λ² cos⁴κ·(K − ⅔) mit K − ⅔ = (tan²κ − 1)/6 aus H380. Gleiche Nullstellen 45°, 135°.
  Kanalquotient Q = 1 − 2/cos²κ, Q = −3 genau bei cos²κ = ½.
- ⟨S⟩ = cos 2κ und {J_{v_κ}, S} = 2 cos 2κ auf der geraden Ebene: W-Vektor ⇔ fair unter dem Axialspin ⇔ Spiegelung 45° gegen S.

## B · Bestand (blind)
- **B1:** 399 Wörter der Länge ≤ 3 aus P₁₂, S, σ_x ⊕ 0 (#628-Selektor), Π_gerade, 1 − 2Π_gerade, 2|s⟩⟨s| − 1, 2|e₃⟩⟨e₃| − 1. 122 davon sind reelle
  Involutionen ≠ ±1, die mit P₁₂ kommutieren. Feste Achsen in der geraden Ebene: **nur 0° und 90°** (etwa S, 2|s⟩⟨s| − 1 bzw. 2|e₃⟩⟨e₃| − 1).
  **45° und 135° kommen nicht vor**, strukturell, weil alle Erzeuger in (s, d, e₃) diagonal sind.
- **B2:** Spinbilanz-Eigenzustand (ε = g), W-Kanalbedingung, ⟨S⟩ = 0 auf der Achse und {T, S} = 0 sind alle dieselbe Gleichung cos 2α = 0.
  [T, S] = 0 gibt 0°/90°. Keine Bedingung des Bestands wählt 45° aus einer eigenen Regel.
- **B3:** Keine Fundstelle, die Sonden oder die orthogonale Komponente den Kern-Achsen 1, e₈ zuordnet. Bedingt (s ↔ 1, e₃ ↔ e₈, S ↔ C):
  S = C, **J_v = L8·C** (Achse 45°), X_T = −L8·C = J_{v′} (Achse 135°, v′ = (s − e₃)/√2), {C, L8·C} = 0.
- **Berichtigung zur Vorab-Beobachtung 1:** Das J aus H288 (J = L8⁻¹R8) ist auf dem Kern die Identität; ½ + J ist dort 3/2. Das Spektrum
  {3/2, −½} von ½ + J_v ist also nicht „dasselbe J wie in G“, sondern ½ + L8·C. Der Gleichklang mit den Ports 3/2 und −½ aus H288 ist nur spektral.
- Die Differenzrichtung d (J_v d = −d) hat im zweidimensionalen Kern kein Gegenstück; die Zuordnung deckt nur die gerade Ebene ab.

## C · Daten (rückwärts bestimmt)
Datenkern cos²κ = 0,5000033 ± 7,6·10⁻⁶ (κ = 44,99981°) gibt Q = −2,99997, Q + 3 = (2,6 ± 6,1)·10⁻⁵ (0,43σ). Nur formale Verträglichkeit,
weil die Übertragung des Kerns auf die Triade gesetzt ist.

## Hergeleitet / gesetzt / nachträglich
| Aussage | Status |
|---|---|
| W-Vektor = 45°-Zustand von (s, e₃); W-Rest ∝ cos²κ·(K − ⅔) | hergeleitet (exakt, nicht blind) |
| Bestandsoperatoren der Triade haben nur Achsen 0°/90° | hergeleitet (B1 blind) |
| Bedingungen des Bestands sind alle cos 2α = 0 | hergeleitet (B2), keine unabhängige Auswahl |
| Kern-Ebene ↔ gerade Triaden-Ebene (C ↔ S) | **gesetzt**, keine Fundstelle |
| Unter dieser Zuordnung J_v = L8·C (die Z2-Spiegelung aus H380) | hergeleitet bedingt |
| Gleichklang ½ + J_v ↔ Ports 3/2, −½ (H288) | nachträglich, nur spektral (Berichtigung) |

## Folgen
- **Seed-Liste:** Zahl gleich. Kein Eintrag fällt. Für W entsteht kein eigener Zahl-Eintrag, wenn man die Wahl als Form von Z2/T1 zählt; dafür
  braucht es aber die gesetzte Zuordnung Kern → Triade. Bei Z2 wird vermerkt: Der W-Vektor hat dieselbe Form (H384).
- **Bilanz H381–H384:** ε (H381) → χ/g = √2 (H382) → Vektor b (H383) → 45°-Spiegelung gegen S (H384). Die Wahl hat jetzt die Form, die schon Z2
  trägt (zweite Spiegelung 45° gegen die Ablese-Spiegelung, H322/H380). Ein Grund für 45° fehlt an beiden Stellen. Empfehlung: Strang „W-Vermittler“
  anhalten und H382–H384 als Runde v5-r10 einbauen; ein gemeinsamer Grund für Z2 und W wäre ein eigener, neuer Ansatz.
