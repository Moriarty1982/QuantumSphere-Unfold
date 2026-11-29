# Vorab H268 (k485): Das Vorzeichenbit noch einmal suchen. Eingaben einzeln durchgehen, dann kombiniert variieren

**Datum:** 2026-11-29, vor der Rechnung committet. **Anlass:** Marc „versuche erst es nochmal zu finden“ (09:22 MEZ). Nach Marcs Regel (26.11.): zuerst die
Eingaben einzeln mit Stichproben durchgehen, dann variieren (Suche über alle Kombinationen). Mit Opus. Nummern H268/k485 gegen `origin/main` (5c87282) geprüft.
**Einstufung:** S1 und S2 blind, A1–A3 nicht blind (analytisch).

## Vorwissen geprüft
- **H263–H267:** Das Bit ist das globale Vorzeichen s des Wörterbuchs, gleichbedeutend mit L/R, i ↔ ±e₈ und zuletzt mit der Benennung Eigenvektor ↔ k
  (H267). s = −1 bei sonst gleichen Eingaben: θ₁₃ −22σ.
- **H265 T3:** [s_b = −1, π = id] ≡ [s_b = +1, π = (0 2)] mit δ_CP → −δ_CP.
- **H245:** φ > 0 erzwungen; δ_e = π/12 − x + 2π/3 im Modell positiv gewählt. Die Massen sind unter δ_e → −δ_e invariant (Brannen-Form, k ↔ −k).
- **H238** (Leck-Energie 42 sin²3θ), **H241** (ℤ₃-Gesetz), **H247** (Halbwinkel), **H45** (Maske).
- **Zurückgestellte Ideen I1–I6:** kein Auslöser.

## Diskrete Eingaben
s (Vorzeichen der Störung), s_b (Vorzeichen in N̂), π ∈ {id, (0 2), (0 1)} (Kopie = Generation, H265), K (komplexe Konjugation des Ladungssektors samt Störung:
δ_e → −δ_e, P → P̄).

## Analytisch vorab (nicht blind)
- **A1:** Leck-Energie (sin²) und ℤ₃-Gesetz (k ↔ −k) sind gerade in der fraglichen Spiegelung und können das Bit nicht wählen.
- **A2:** K bildet das System auf das komplex Konjugierte ab: gleiche Winkel θ₁₂, θ₁₃, θ₂₃, δ_CP → −δ_CP; weil j_ab imaginär ist, ist P̄ = Störung mit −s.
- **A3:** Damit ist s allein (bei festem δ_e) nicht das physikalische Bit; physikalisch ist nur, welche Vorzeichenkombination zu den Winkeln passt.

## Suche (blind)
- **S1 (einzeln):** Von der Grundeinstellung (s = +1, s_b = +1, π = id, ohne K) jede Eingabe einzeln umklappen: Winkel und δ_CP.
- **S2 (alle Kombinationen):** alle 2 · 2 · 3 · 2 = 24 Kombinationen; Kriterium „passt“: |θ₁₃| < 2σ, |θ₁₂| < 1σ, |θ₂₃| < 2σ (wie H261).
  Frage: Haben alle passenden Kombinationen dieselben Winkel, und welche Werte nimmt δ_CP an?
- **Urteil:** **trägt** (das Bit ist gefunden), wenn alle passenden Kombinationen dasselbe δ_CP haben (dann ist das Bit durch die Winkel festgelegt).
  **Trägt teilweise**, wenn die passenden Kombinationen genau in Paaren mit δ_CP und −δ_CP auftreten (dann ist das Bit das Vorzeichen von δ_CP, eine Messgröße,
  und keine fehlende Herleitung im Mischungsstrang). **Widerlegt**, wenn keine Kombination passt oder passende Kombinationen verschiedene Winkel haben.

## Werkzeuge
Python (Maschinerie k475/k482), Wolfram für A2 (Konjugation exakt an einem Beispiel). Qiskit und HDL nicht einschlägig.
