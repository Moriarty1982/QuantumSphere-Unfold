---
test: H704
blind: partial
not_blind: ["H694–H703 lagen vor (H698: γ_W Wandwert, zv = 4,72e-4, keine Kodierung in 13 Kandidaten; H700–H703: Spaltung von Zählseite gezwungen, Massenseite weich)", "Autor: „weiter“ — strukturelle Quelle von γ_W testen"]
---

# Ergebnis H704: γ_W ist in keiner der 8 Zählregel-Varianten die Zählwurzel — keine strukturelle Erklärung in der Familie; γ_W bleibt freier Wandwert

**29.12.2026. Vorab `Vorab_H704_GammaW_Quelle.md` (Commit 7299534a, vor der Rechnung). Skript `k979_h704_gammaw.py` (`k979_out.txt`, `k979_daten.json`); Gegenprobe `k979b_gegenprobe.py` (mpmath 50) (`k979b_out.txt`, `k979b_daten.json`); `vergleich979.json` 5/5. Status: H704a — Urteil: **widerlegt (keine strukturelle Erklärung)**: In 8 Varianten der Zählgleichung (Gitter-Start a ∈ {0, ½}, Normierung f ∈ {1, 2}, Exponent g ∈ {√{j(j+1)}, j}) liegt keine Wurzel bei γ_W = 0,2374758275 (Match-Schwelle 5e-8): die Basis-Variante reproduziert γ_Z = 0,2375329580 (zv = −2,8e-10), die einzige weitere Wurzel in [0.2, 0.3] ist 0,2206356 (a=½, f=1, g=j). An γ_W bleibt zv in allen Varianten ≥ 4,7e-4 im Betrag. γ_W ist damit kein Zählwert einer Variante, sondern bleibt ein freier Wandwert neben 6φ (H698). OP1 bleibt offen; Seed-Liste 6/1/8, Register v5.16.0 unverändert.**

## Ergebnis (Tabelle)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K0 | β via γ_Z, \|d\| = 5,93e-11 | ≤ 1e-10 | PASS |
| H704a Varianten-Wurzeln | 8 Varianten; Basis-Wurzel = 0,2375329580 = γ_Z; einzige weitere Wurzel 0,2206356; keine bei γ_W | \|γ* − γ_W\| ≤ 5e-8 | **0 Matches** |
| H704b zv an γ_W | in allen 8 Varianten \|zv(γ_W)\| ≥ 4,7e-4 | Bericht | γ_W nirgends konsistent |

## Lesart

γ_W lässt sich nicht als Zählkonstante einer naheliegenden Regel-Variante erklären — weder Gitter-Start noch Normierung noch Exponent verschiebt die Wurzel auf γ_W. Zusammen mit H698 (keine Kodierung aus Bestands-Größen) bleibt γ_W ein gesetzter Wandwert 1,2e-5 neben 6φ, der die Zählgleichung verletzt und PDG-seitig schlechter trifft (z = 0,75 vs 0,43). OP1 offen — kein OP geschlossen. Teilweise blind — kein Mensch hat geprüft.
