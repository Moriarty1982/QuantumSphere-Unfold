# Ergebnis H584 (k857) + H585 (k858) — Schließzahl & Intervall-Seed

**Runde:** v5-r93 · **Branch:** rechnen/h584-h585-schliesszahl-intervall · **Vorab:** 6d46462e

## k857 (H584): Schließzahl der Wandkette
- 1/β_S = 2 − arctan(3/√2)/(2π) = 1,820109449501886 → **β_S = 0,549417509080936**
- Register β_R = 0,5494056410 → **Δ = 1,19·10⁻⁵ = 0,19σ** der kombinierten Messung (k526/k527: σ = 6,1·10⁻⁵)
- ½ ln 3 = 0,5493061443; Δ(β_S − ½ln3) = 1,11·10⁻⁴, Δ(β_R − ½ln3) = 9,95·10⁻⁵
- **Urteil: trägt.** Die Schließzahl folgt aus dem Bestand (τ₀ = −2·arctan(3/√2) aus k581(i), Hopf-Schicht r/R = β) und liegt innerhalb der Mess-Auflösung des Registers — sie ist keine neue Information, sondern eine Konsistenzforderung. Kein zweiter Wert.

## k858 (H585): Intervall-Seed-Test
- Intervall Z1′ = [½ ln 3, β_S] = [0,5493061443, 0,549417509080936], Breite 1,11·10⁻⁴
- **m_W (H15):** Spreizung 7,91 MeV (dm_W/dβ ≈ 71 GeV) vs. σ_PDG = 13 MeV → **nicht sensitiv**
  (nur [½ln3, β_R]: 7,06 MeV — ebenfalls nicht sensitiv)
- **Ω_M = β²:** [0,30173724, 0,30185960], Spreizung 1,22·10⁻⁴ vs. σ_DESI = 7,5·10⁻³ → **nicht sensitiv**
- **Koide:** β_S weicht 1,19·10⁻⁵ vom Register ab, kombinierte β-Auflösung 6,1·10⁻⁵ → innerhalb Auflösung
- **Urteil: trägt (als Konsistenz-Aussage).** Keine Register-Zeile ist heute sensitiv auf die Intervall-Breite. FCC-ee (±1 MeV bei m_W) würde die m_W-Zeile auflösen (Spreizung 7,9 MeV).

## Wolfram-MCP-Gegenprobe (k855b/k856b — offen)
- MCP-Wolfram heute vollständig getestet und **down**: `wolfram_eval` hängt (lokale Engine nicht aktiviert), `wolfram_status`/`wolfram_wa_short`/`wolfram_wa_query` scheitern am 60-s-Programmbudget — sogar „2+2“. Exakte Identitäten bleiben per sympy/mpmath gedeckt; früherer WA-Erfolg ((1−tanh²u)/(1+tanh²u) − sech 2u = 0) steht.
