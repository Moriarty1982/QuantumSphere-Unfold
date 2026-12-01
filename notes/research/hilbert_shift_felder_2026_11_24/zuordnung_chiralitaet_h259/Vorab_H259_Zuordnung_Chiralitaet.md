# Vorab H259 (k476): Legt die Chiralität der Feldgleichung die Zuordnung der Dreier-Symmetrien fest?

**Datum:** 2026-11-29, vor der Rechnung committet. **Anlass:** Marc „weiter“ (03:13 MEZ) nach H258; offenes Prinzip 2 aus H258. Mit Opus.
Nummern H259/k476 (und H260/k477 für den Parallel-Test) gegen `origin/main` (d5cb3ec) geprüft. **Einstufung:** K1 nicht blind, K2 und K3 blind.

## Vorwissen geprüft
- **H258/k475:** 12 Zuordnungen Kopien-S₃ ↔ Orts-S₃, je eine Kopplung (Schur); im Fenster nur Z01 (ℤ₃-Schritt ↔ T, Spiegelung Orte 1↔2 mit K, a = −30° − x/2)
  und Z11 (ℤ₃-Schritt ↔ T⁻¹, Spiegelung σ = 0↔2 mit K, a = −30° + x/2).
- **H251/k468:** Unter L(e₈) Kernphase −3δ, Richtungen +δ; die gesetzte Bedingung „Kernphase des Duals = Kernphase des Feldes“ wählt das Dual mit
  P₀₁P₁₂P₂₀ = e^{−3iδ}; R(e₈) gäbe das andere. **H247/k464:** Spinor auf dem Kopien-Kreis, Erzeuger −½L(e₈) − R(e₈).
- **H255/k472:** Orientierung O+ (L(e₈) über P₀₁P₁₂P₂₀) bringt keinen Kandidaten ins Fenster. **H254/k471:** G_anti = umlauffreie Kantenströme, U ⊥ G_anti.
- **Zurückgestellte Ideen I1–I6:** kein Auslöser.

## Von Hand vor der Rechnung (nicht blind)
- Die Kernphase der Feldgleichung ist im Ladungssektor die Phase des Dreierprodukts M₀₁M₁₂M₂₀. Für M = C + P mit kleinem P ist die Änderung in erster
  Ordnung Im Σ P_ab/C_ab. Alle |C_ab| sind gleich (C ist Polynom in T), also misst die erste Ordnung nur den Umlauf-Anteil ⟨U, P⟩. G_anti ist umlauffrei:
  **Die Chiralität sieht die Störung in erster Ordnung nicht** und kann die Zuordnung dort nicht festlegen.

## Tests und Kriterien
- **K1 (nicht blind):** Für Z01 und Z11 und beide Vorzeichen von λ ist die Änderung der Kernphase arg(M₀₁M₁₂M₂₀) in erster Ordnung null (relativ < 1e-9 der
  Störung; Kontrolle: Umlauf-Störung derselben Größe gibt eine Änderung ≠ 0).
- **K2 (blind):** In zweiter Ordnung haben Z01 und Z11 verschiedene Kernphasen-Änderungen. Kriterium: Genau eine der beiden verschiebt die Kernphase des
  Ladungssektors im selben Sinn wie die Kernphase des Feldes unter L(e₈) beim Versatz (−3δ_ν wächst um 3x, also Änderung > 0). Ist das so, legt die
  Chiralität die Zuordnung (in zweiter Ordnung) fest.
- **K3 (blind):** Die Umkehr der Kopien-Bezeichnung k → −k (das ist der Wechsel L ↔ R in der Konvention o_k = cos(δ ± 2πk/3)) bildet Z01 auf Z11 ab.
  Dann ist die Wahl zwischen beiden genau die Wahl der Chiralität in der Kopien-Bezeichnung.
- **Urteil:** trägt, wenn K1 und K2 (eindeutige Wahl) erfüllt sind. Trägt teilweise, wenn K1 und K3 erfüllt sind, K2 aber keine oder beide wählt (dann ist die
  Zuordnung eine Konvention, an die Chiralität gebunden, aber nicht dynamisch gewählt). Widerlegt, wenn K3 nicht gilt und K2 nicht wählt.

## Werkzeuge
Python (numpy, Maschinerie k475/k471); Wolfram exakt für die Reihe der Kernphase in λ und die Abbildung k → −k. Qiskit und HDL-Vergleich nicht einschlägig.
