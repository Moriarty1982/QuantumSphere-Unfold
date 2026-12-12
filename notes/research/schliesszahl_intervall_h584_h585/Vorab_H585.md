# Vorab H585 (k858) — Intervall-Seed-Test: β als Intervall statt als Punkt

**Status:** Vorab-Notiz VOR der Rechnung (AGENTS.md-Regel). Test der Runde v5-r93, zusammen mit H584/k857.

## Ausgangspunkt
- H584/k857: Zwei zulässige β-Werte — Schließzahl β_S = 0,549417509080936 und
  Register β_R = 0,5494056410.
- Z1 (Intervall-Seed, aus der Koide/PDG-Erkundung): β ∈ [½·ln 3, β_R]
  = [0,5493061443, 0,5494056410]. Mit H584 erweitert sich das Intervall auf
  [0,5493061443, 0,549417509080936] — falls beide Ränder zulässig sind.

## Frage
Welche Register-Zeilen sind sensitiv auf die Intervall-Breite? D.h. für welche
Observablen ist die Spreizung über das β-Intervall größer als die Mess-Unsicherheit σ?

## Testkriterien (vorher festgelegt)
1. Für jede betroffene Register-Zeile (H15/m_W, H102/m_τ, H9/s12, H96, Ω_M,
   H112, Σm_ν, Koide K) die Spreizung ΔX = |X(β_max) − X(β_min)| berechnen.
2. Sensitiv, wenn ΔX > σ_mess (heutige PDG/NuFIT-Werte).
3. Erwartung (vorher): keine Zeile ist heute sensitiv; m_W-Spreizung ≈ 7,1 MeV
   vs. σ = 13 MeV. FCC-ee (±1 MeV) würde die m_W-Zeile auflösen.

## Erwartung
Der Intervall-Seed ändert heute keine testbare Vorhersage — er ist eine
Konsistenz-Aussage, keine neue Messung. Er wird festgehalten für künftige
Präzisionsmessungen (FCC-ee).
