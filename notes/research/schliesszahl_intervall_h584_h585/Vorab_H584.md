# Vorab H584 (k857) — Schließzahl der Wandkette: folgt sie exakt aus dem Bestand?

**Status:** Vorab-Notiz VOR der Rechnung (AGENTS.md-Regel). Test der Runde v5-r93, zusammen mit H585/k858.

## Ausgangspunkt
- k581/H545 (Runde v5-r86): Die Wandkette schließt mit der Schließzahl
  1/β = 2 − arctan(3/√2)/(2π), also β_S = 0,549417509080936.
- Registerwert: β_sym = 0,5494056410. Abweichung Δ = β_S − β_sym = 1,19·10⁻⁵.
- H545 war damals „widerlegt nach der Vorab-Regel" — die Schließzahl wurde als
  eigener Wert gelesen, nicht als Registerwert.

## Frage
Folgt β_S exakt aus dem vorhandenen Bestand (Hopf-Schicht r/R = β, Drehwinkel
τ₀ = −2·arctan(3/√2) aus k581(i)) — oder ist β_S ein zweiter, unabhängiger Wert
neben dem Register?

## Testkriterien (vorher festgelegt)
1. Wird τ₀ = −2·arctan(3/√2) aus dem Bestand hergeleitet (nicht eingesetzt)?
2. Ist Δ = 1,19·10⁻⁵ innerhalb der Modell-Toleranz oder ein echter zweiter Wert?
3. Falls beides zulässig: Intervall-Seed [min(β_S, β_sym), max(β_S, β_sym)] —
   Übergang zu H585/k858.

## Erwartung
Wenn die Schließzahl aus dem Bestand folgt, ist sie keine neue Information,
sondern eine Konsistenzforderung. Δ = 1,19·10⁻⁵ ist kleiner als die
Mess-getriebene Unsicherheit des kombinierten β (k526/k527: ±6,1·10⁻⁵), also
innerhalb der Auflösung — aber nicht null.
