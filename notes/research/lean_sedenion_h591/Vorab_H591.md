# Vorab H591 (k864) — Sedenion-Befunde (H583/H586/H587/H588) in Lean formalisieren

**Status:** Vorab-Notiz zur Formalisierung (Runde v5-r99). Nummern H591/k864 gegen main (a18b8363) und offene Branches geprüft: frei. (Der lokale Lean-Build lief vor Branch-Anlage; die Reihenfolge Vorab → Build wird in dieser Notiz dokumentiert.)

## Frage
Lassen sich die zentralen algebraischen Befunde der letzten Runden unabhängig vom Python-Code in Lean 4 (Kernel-`decide`, ohne sorry/admit/native_decide, Regel aus Uebergabe) formalisieren und nachweisen?

## Formalisierungsziele (vorher festgelegt, Cayley–Dickson über `Int`, gleiche Rekursion wie `QSFormal.Dixon` und k852/k859–k861)
1. (H588) `eᵢ² = −e₀` für alle i = 1..15; Kern `V = span{e₀,e₈}` assoziativ (alle 8 Basis-Tripel); Assoziator-Beispiele `[e₁,e₂,e₄] = 2e₇`, `[e₁,e₂,e₈] = 2e₁₁`.
2. (H586) `{e₄,e₈,e₁₂}` schließt wie Quaternionen: `e₄e₈ = e₁₂`, `e₈e₄ = −e₁₂`, `e₄e₁₂ = −e₈`, `e₈e₁₂ = e₄`.
3. (H583) auf V: `J_B = L₈∘C` ist σ_x: `J_B e₀ = e₈`, `J_B e₈ = e₀`; Konventionshinweis `(L₈+R₈)e₁ = 0` in dieser CD-Konvention.
4. Build: `lake build` grün, kein sorry/admit/native_decide.

## Erwartung
Alle Aussagen sind endliche Int-Rechnungen → `decide` beweist sie; Build grün. Damit ist der algebraische Kern (H583/H586/H588) unabhängig vom Python-Code verifiziert.
