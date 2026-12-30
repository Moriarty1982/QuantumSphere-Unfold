# Vorab H701 (k976, v5-r215): Anpassbarkeit der Zählregel — kann eine Skalen-Modifikation 6φ zähl-konsistent machen, ohne γ_Z zu zerstören?

**Datum:** 29.12.2026. **Autor:** „weiter". **Teilweise blind:** H694–H700 liegen vor (H698: zv(γ_W) = 4,72e-4, zv(γ_Z) = −2,8e-10; H699: 6φ einziger skalar kodierter PDG-Treffer; H700: n_both = 0, Spaltung gezwungen, zv(6φ) = +5,72e-4).

## Frage

H700 hat gezeigt, dass Zählgleichung und Massenseite leere Schnittmenge haben. Offen ist, ob die Zählregel *anpassbar* ist: Gibt es eine minimale Modifikation der Zählgleichung, unter der der Massen-Kanal 6φ konsistent wird — und zerstört diese Modifikation gleichzeitig den Zählkanal γ_Z (dann bliebe die Spaltung robust), oder macht sie beide konsistent (dann löste die Anpassung die Spaltung auf)?

## Festgelegte Modifikations-Familie (vor der Rechnung)

Skalen-Familie: zv(γ; s) = Σ_j 2·exp(−2π·s·γ·√{j(j+1)}) − 1, j = 1/2·(1..3999), s ∈ [0.9, 1.1]. zv ist streng monoton fallend in s, also eindeutige Wurzel.

Für X ∈ {γ_Z, 6φ, γ_W}: s_X = eindeutige Wurzel von zv(X; s) = 0 in [0.9, 1.1] (Brent). Konsistenz-Schwelle wie H700: |zv| ≤ 1e-9.

**Entscheidung:**
- both_consistent = (|zv(6φ; s_Z)| ≤ 1e-9) oder (|zv(γ_Z; s_6)| ≤ 1e-9) — d. h. eine gemeinsame Skala macht beide Kanäle konsistent.
- Falls both_consistent → die Anpassung löst die Spaltung auf, H700 wäre nicht robust. Urteil: **widerlegt (Anpassung möglich)**.
- Sonst → keine Skalen-Anpassung macht 6φ konsistent ohne γ_Z zu zerstören; die erforderliche relative Anpassung rel_adj = |s_6 − 1| wird quantifiziert. Urteil: **trägt (Robustheit der Spaltung)**.

Zusatzbericht: s_W, zv(γ_W; s_6), zv(6φ; s_W), und |zv(γ_Z; s_6)|, |zv(6φ; s_Z)|.

## Guard

Seed-Liste 6/1/8 und Register v5.16.0 bleiben unverändert; OP1 bleibt offen; kein OP wird als geschlossen dargestellt; nichts wird veröffentlicht. Die Modifikations-Familie ist eine Test-Familie, keine Modell-Änderung — das Register wird nicht angefasst.

**Kontrolle K0:** β(γ_Z/γ_T) = β_sym_voll auf ≤ 1e-10.
