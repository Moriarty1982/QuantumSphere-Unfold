# H398 · Ist das Skalardublett (c ⊗ e₀, c ⊗ e₇) aus H147 in HS(5) über den Turm dasselbe Objekt wie der Kern span{e₀, e₈} in 𝕊? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc, Karte „Einbettung Dublett ↔ Kern“ (nach H397). Hypothese, Kriterium und Urteil: starkes
Modell. Rechnung und Gegenprobe: kleines Modell.

## Ausgangslage
- H397: Das H147-Dublett (c ⊗ e₀, c ⊗ e₇) trägt strukturell exakt den Kern: T1 (Oktonion-Konjugation) = diag(1, −1) = C|Kern, L_{e₇} = 90°-Drehung =
  L8|Kern, L_{e₇}·T1 = σ_x = J_B|Kern, Gruppe D4; θ = π/4 ist σ_x-Fixpunkt und Koide-Winkel (H148). Geprüft war nur die Struktur, keine Einbettung.
- Turm: HS(5) = 32-dim Cayley–Dickson-Algebra; 𝕊 = HS(4) liegt darin als die ersten 16 Komponenten (Standard-Einschluss der Verdopplung). Die 9 Kopien
  (k325) sind B_k = span{E₀, emb(e_i, v_k)} mit v_k = a ⊗ b ∈ ℝ⁴ (a, b ∈ {f₀, f₁₂₀, f₂₄₀}), emb verteilt die Imaginärteile auf die vier 8er-Blöcke
  (Komponenten 8m + 1 … 8m + 7, Gewicht v_k[m]); die drei Sedenion-Kopien sind a = f₀. Ladung Q_v = ½ − (i/6) L(emb(e₇, v)) − (i/3) R(emb(e₇, v)).
- Die Linie c = (−1, −1, 1, 1) lebt im Index der vier ausgewählten Kopien (H145/r62.7: R⁰ ⊗ ℂ𝕆, Koeffizientenlinie c).
- Kern in 𝕊: span{e₀, e₈}; e₈ ist die reelle Einheit des zweiten 8er-Blocks, also in keiner Kopie enthalten (Kopien nutzen 8m + 1 … 8m + 7 und E₀).

## Hypothese
Es gibt eine im Turm angelegte Abbildung (Standard-Einschluss 𝕊 ⊂ HS(5), Verdopplungsschritt, Blockzuordnung oder die Kopienkonstruktion selbst), die
span{e₀, e₈} ⊂ 𝕊 auf das Dublett (c ⊗ e₀, c ⊗ e₇) ⊂ HS(5) abbildet und dabei C ↦ T1, L8 ↦ L_{e₇} (also J_B ↦ σ_x) überträgt. Dann ist der Kern-45° von Z2
derselbe Zustand wie der Koide-Winkel θ = π/4 der Kopien, und Ψ_⊥ = Kern (H395) wäre die Restlinie der vier Kopien (H397).

## Vorwissen geprüft
H138–H148 (`../generationszahl_h138/`, k321–k331, besonders k325, k327, k328, k328b, k330, k330b), r62.5–r62.9 (`v4100-post-release-layers.tex` um
Z. 8100–8160), H237 (drei G₂-Kopien, Kern span{1, e₈}), H290 (Sprache ℂ ⊕ ℂ⁷: Kern = ℂ mit i = L8), H392 (Kern-D4), H393 (keine Abbildung Kern → Triade),
H395 (Ψ_⊥ = Kern), H396, H397 (Dublett strukturell = Kern), Erinnerung Hilbert-Shift-Turm (k253).

## Test
- **A (nicht blind):** Das Dublett explizit in HS(5) (32 Komponenten) hinschreiben, wie es k328/k328b/k330/k330b konstruieren: Vektoren d₀ = „c ⊗ e₀“, d₇ =
  „c ⊗ e₇“ für jede der 9 H142-Auswahlen mit Kern ∋ 0, 1. Welche Komponenten tragen sie (E₀, Blockeinheiten e₈, e₁₆, e₂₄, Imaginärteile)?
- **B (blind):** Für jede Kandidaten-Abbildung ι aus dem Turm:
  (E1) Standard-Einschluss 𝕊 ⊂ HS(5) (erste 16 Komponenten): Wohin gehen e₀, e₈? Liegt ι(span{e₀, e₈}) im Dublett? Überlapp (Hauptwinkel).
  (E2) die Verdopplungsabbildungen x ↦ (x, 0), x ↦ (0, x) und die Blockzuordnung „reelle Einheit des Blocks m“ (e₀, e₈, e₁₆, e₂₄) mit Gewicht c: Ist
  Σ_m c_m e_{8m} (bzw. eine Kombination mit den Kopiengewichten) gleich d₀ oder d₇?
  (E3) jede lineare Isometrie span{e₀, e₈} → span{d₀, d₇}, die C ↦ T1 und L8 ↦ L_{e₇} erfüllt (wie H393 A): Lösungsmenge; ist sie die Einschränkung eines
  Turmoperators (L, R einer Einheit, Konjugation, Verdopplung) oder nur eine Konvention?
  (E4) Wirken die Turmoperatoren C₃₂ (Konjugation in HS(5)), L(e₈), L(emb(e₇, v)) auf span{e₀, e₈} und auf span{d₀, d₇} gleich (Matrixvergleich in beiden
  Basen, Hauptwinkel zwischen den Räumen)?
- **C:** Tabelle Kandidat × (im Turm definiert? | bildet Kern auf Dublett? | C ↦ T1? | L8 ↦ L_{e₇}? | Zusatzwahl).

## Kriterium
- **trägt:** Ein im Turm definierter Operator oder Einschluss bildet span{e₀, e₈} ohne neue Wahl auf span{d₀, d₇} ab und überträgt C ↦ T1 und L8 ↦ L_{e₇}
  (oder die beiden Räume fallen in HS(5) zusammen). Dann ist das Dublett der Kern.
- **trägt teilweise:** Eine Turmabbildung trifft das Dublett nur mit einer benannten Zusatzwahl (Auswahl, Vorzeichen von c, Wahl von e₇ unter den Imaginärteilen,
  Basiswechsel e₇ ↔ e₈), oder sie überträgt nur einen Teil (etwa C, nicht L8).
- **widerlegt:** Die Räume liegen in HS(5) getrennt (Hauptwinkel 90° bzw. kein Überlapp) und keine Turmabbildung verbindet sie; die Übereinstimmung aus H397 ist
  nur strukturell (gleiche Gruppe D4).

## Seed-Liste
Könnte senken: keinen gezählten Eintrag direkt (Z2 = K = ⅔ war schon mit dem Kern-45° gleichgesetzt). Bei „trägt“ würde die Zuordnung Ψ_⊥ = Kern (W-Setzung
außerhalb der Zählung) aus dem Turm folgen. Zahl in jedem Fall gleich.

## Werkzeuge
Python `k626_test_h398.py` → `k626_out.txt` (HS(5)-Arithmetik wie `../generationszahl_h138/k325_vier_kopien.py`, Dublett wie k330/k330b; relative Pfade);
Wolfram-Gegenprobe `k626b_gegenprobe.wl` → `k626b_out.txt` (exakt, eine Auswahl). Kein Qiskit.
