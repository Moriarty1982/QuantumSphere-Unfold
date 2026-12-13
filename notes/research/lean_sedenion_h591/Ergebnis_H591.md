# Ergebnis H591 (k864) — Sedenion-Befunde in Lean formalisiert und bewiesen

**Runde:** v5-r99 · **Branch:** rechnen/h591-lean-sedenion · **Vorab:** Vorab_H591.md

## Befund
`formal/QSFormal/Sedenion.lean` (neu, registriert in `QSFormal.lean`): Sedenionen als Paar von Oktonionen über `Int`, Cayley–Dickson-Rekursion wie `QSFormal.Dixon`/k852. Alle Ziele mit Kernel-`decide` bewiesen, `lake build` grün (9065 Jobs), kein sorry/admit/native_decide:

- **H588:** `sq_neg`: eᵢ² = −e₀ für i = 1..15; `v_assoc`: alle 8 Tripel auf V = {e₀,e₈} assoziativ; `assoc_e4`: [e₁,e₂,e₄] = 2e₇; `assoc_e8`: [e₁,e₂,e₈] = 2e₁₁.
- **H586:** `e4e8 : e₄e₈ = e₁₂`, `e8e4 : e₈e₄ = −e₁₂`, `e4e12 : e₄e₁₂ = −e₈`, `e8e12 : e₈e₁₂ = e₄` — das Quaternionen-Tripel.
- **H583:** `jb_e0 : J_B e₀ = e₈`, `jb_e8 : J_B e₈ = e₀` (J_B = L₈∘C ist σ_x auf V); `l8r8_e1`: (L₈+R₈)e₁ = 0 in dieser CD-Konvention (Konventionshinweis im Header: H583 liest mit G_dial = −R₈ dasselbe als G e₁ = −(e₁e₈)/2).

Zwei Fixes unterwegs: O.sub/O.add mussten lokal definiert werden (in Dixon nur bei Q vorhanden); S.e brauchte explizite Null statt O.e 0 in der jeweils anderen Hälfte.

## Urteil: trägt
Der algebraische Kern der Runden v5-r92–v5-r96 ist damit unabhängig vom Python-Code in Lean verifiziert (Kernel-checked). Damit ist auch die von openai/math genutzte Methodik (Lean/mathlib-Formalisierung) für unsere Sedenion-Befunde umgesetzt.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen); Register v5.13.0 unverändert; OP1–OP5 offen. CI: Lean-Build-Workflow läuft auf formal/**-Änderungen.
