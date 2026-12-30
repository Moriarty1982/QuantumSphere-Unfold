# Vorab H703 (k978, v5-r217): Anpassbarkeit der Massenseite — kann die Koide-Winkelregel γ_Z PDG-konsistent machen, ohne 6φ zu zerstören?

**Datum:** 29.12.2026. **Autor:** „weiter". **Teilweise blind:** H694–H702 liegen vor (H700: Spaltung gezwungen, n_both=0, z(γ_Z)=+2,268, zv(6φ)=+5,72e-4; H701/H702: Zählregel in Skala/Shift/Power robust, Anpassung tautologisch).

## Frage

H701/H702 haben die Zählseite auf Anpassbarkeit getestet (robust). Spiegelsymmetrisch: Ist die Massenseite (Koide-Winkelregel) anpassbar? Wenn eine minimale Modifikation der Winkelregel γ_Z PDG-konsistent macht UND 6φ dabei konsistent bleibt, wäre PDG allein kein Diskriminator unter Regel-Anpassung; wenn nein, ist die Spaltung auch von der Massenseite robust.

## Festgelegte Familien (vor der Rechnung)

Massenseite: θ(γ) = (π/4 − γ/2)/3, r2 ∈ [0.49, 0.52] via Verhältnis e/μ = 0,51099895/105,6583755, m_τ = ratio_τ·m_μ, z = (m_τ − 1776,93)/0,09 (PDG 2026). PDG-konsistent ⇔ |z| ≤ 2.

- **Skalen-Familie M:** θ = (π/4 − t·γ/2)/3, t ∈ [0.8, 1.2].
- **Divisor-Familie C:** θ = (π/4 − γ/2)/c, c ∈ [2.5, 3.5].

Für X ∈ {γ_Z, 6φ, γ_W} und beide Familien: Wurzel des Parameters, sodass z(m_τ(X; param)) = 0 (Brent).

**Entscheidung:**
- both_M = (|z(m_τ(6φ; t_Z))| ≤ 2) oder (|z(m_τ(γ_Z; t_6))| ≤ 2) oder (|z(m_τ(6φ; c_Z))| ≤ 2) oder (|z(m_τ(γ_Z; c_6))| ≤ 2).
- Falls both_M = 1 → die Massenseite ist anpassbar: eine gemeinsame Parametrisierung macht beide Kanäle PDG-konsistent → PDG allein diskriminiert nicht unter Regel-Anpassung. Urteil: **widerlegt (Massenseite anpassbar)**.
- Sonst → robust_mass = 1: Auch die Massenseite ist robust; die Spaltung ist von beiden Seiten strukturell gezwungen. Urteil: **trägt**.

Zusatzbericht: t_Z, t_6, c_Z, c_6 und die Kreuz-z-Werte.

## Guard

Seed-Liste 6/1/8 und Register v5.16.0 bleiben unverändert; OP1 bleibt offen; kein OP wird als geschlossen dargestellt; nichts wird veröffentlicht. Test-Familien, keine Modell-Änderung.

**Kontrolle K0:** β(γ_Z/γ_T) = β_sym_voll auf ≤ 1e-10.
