# Ergebnis H259 (k476): Legt die Chiralität die Zuordnung der Dreier-Symmetrien fest?

**Datum:** 2026-11-29. **Vorab:** `Vorab_H259_Zuordnung_Chiralitaet.md` (Commit 0386134, vor der Rechnung). **Rechnung:** `k476_test_h259.py` → `k476_out.txt`;
**Gegenprobe:** `k476b_gegenprobe.wl` → `k476b_out.txt` (Wolfram, exakt). **Nachtrag (nachträglich):** `k476c_nachtrag.py` → `k476c_out.txt`. Mit Opus.

**Urteil nach Vorab: widerlegt.** K1 erfüllt, K2 und K3 nicht. Die Chiralität (Kernphase der Feldgleichung) wählt zwischen den Fenster-Zuordnungen Z01 und Z11
aus H258 nicht.

## Befunde
- **K1 (nicht blind, erfüllt):** Die Kernphase arg(M₀₁M₁₂M₂₀) des Ladungssektors ändert sich unter jeder G_anti-Störung in erster Ordnung nicht (≤ 1·10⁻⁹),
  unter einer Umlauf-Störung derselben Größe schon (1,18 je Einheit). Grund: alle |C_ab| gleich, die erste Ordnung misst nur ⟨U, P⟩.
- **K2 (blind, nicht erfüllt):** In zweiter Ordnung ist die Änderung für alle Richtungen gleich (−0,268° bei κ = 0,0969, unabhängig von Zuordnung und Vorzeichen).
  Exakt (Wolfram): Das Dreierprodukt ist 9√2 r(2r² + e^{2iδ}ε²κ²) + 2i√3 e^{3iδ}ε³κ³ sin 3a. **Die Richtung a tritt erst in dritter Ordnung auf.**
- **K3 (blind, nicht erfüllt):** Die Bezeichnungsumkehr k → −k bildet Z01 auf Z07 ab (Gerade ±90°), nicht auf Z11. Der Wechsel L ↔ R in der Kopien-Bezeichnung
  ist also nicht die Wahl zwischen den zwei Fenster-Zuordnungen.

## Nachtrag (nachträglich, k476c, aus der Wolfram-Reihe gelesen)
- Der Term dritter Ordnung ∝ sin 3a ist an den Halbschritt-Geraden extremal (a = ±30°, ±90°, ±150°) und unterscheidet a von a + 180°: Er sieht also das
  **Vorzeichenbit** der Störung, nicht die Zuordnung (Z01 und Z11 geben beide −0,00154°).
- Sein Vorzeichen: Gleicher Sinn wie die Kernphase des Feldes unter L(e₈) (+3x) verlangt sin 3a > 0, also +30°, +150°, −90°. Das Datenfenster (−30°, sin 3a = −1)
  liegt im **Gegensinn**. Das passt zu H255 (die L(e₈)-Orientierung O+ führte nicht ins Fenster, nur O−): Das Vorzeichen der θ₁₂-Störung läuft gegen die
  Kernphase des Feldes. Der Effekt ist klein (10⁻³ Grad bei κ*) und als Auswahlprinzip nur eine Regel.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, zweifach):** Kernphase in erster und zweiter Ordnung blind für die Richtung in G_anti; a-Abhängigkeit erst in dritter Ordnung über sin 3a;
  k → −k bildet Z01 auf Z07 ab.
- **Widerlegt:** Chiralität legt die Zuordnung Z01/Z11 fest.
- **Nachträglich:** Die dritte Ordnung sieht das Vorzeichenbit; das Datenvorzeichen ist der Gegensinn zur L(e₈)-Kernphase (wie H255).

## Folgerung für Fable
Die Wahl Z01/Z11 ist mit Lage −30° ∓ x/2 heute nicht messbar (θ₁₂ trennt sie um 0,2σ). Ein Prinzip dafür müsste die Spiegelung der Orte (1↔2 bzw. 0↔2,
je mit K) auszeichnen; die Chiralität tut es nicht. Für das Vorzeichenbit gibt es mit dem sin 3a-Term erstmals eine Größe, die es sieht; ob eine Wirkung
den Gegensinn erzwingt, ist offen.

Vergeben: H259, k476. Nächste frei: H261, k478 (H260/k477 im Parallel-Test).
