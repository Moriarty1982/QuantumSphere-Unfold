# Vorab H704 (k979, v5-r218): Ist γ_W die Zählwurzel einer Variante der Zählgleichung?

**Datum:** 29.12.2026. **Autor:** „weiter". **Teilweise blind:** H694–H703 liegen vor (H698: γ_W = 0,2374758275, zv = 4,72e-4, z = 0,747, |6φ−γ_W| = 1,2e-5, keine Kodierung in 13 Kandidaten; H700–H702: Spaltung robust; H703: Massenseite weich).

## Frage

γ_W sitzt 1,2e-5 neben 6φ und verletzt die Zählgleichung um 4,72e-4 (H698). Strukturelle Frage: Ist γ_W die Wurzel (zv = 0) einer natürlichen Variante der Zählgleichung — anderer Gitter-Start, andere Normierung oder anderer Exponent? Wenn ja, wäre γ_W kein freier Wandwert, sondern die Zählkonstante einer Variante. Wenn nein in der ganzen Familie, gibt es in dieser Familie keine strukturelle Erklärung.

## Festgelegte Varianten-Familie (vor der Rechnung)

zv_var(γ) = f · Σ_{k=0}^{N−1} exp(−2πγ·g(j_k)) − 1 mit N = 3999, j_k = a + k,
- Gitter-Start a ∈ {0, 1/2},
- Normierung f ∈ {1, 2},
- Exponent g(j) ∈ {√{j(j+1)}, j}.

Das sind 2·2·2 = 8 Varianten; die Basis-Variante (a = 1/2, f = 2, g = √{j(j+1)}) ist die bisherige Zählgleichung mit Wurzel γ_Z.

Für jede Variante: Wurzel γ* von zv_var(γ) = 0 in [0.2, 0.3] (Brent), sowie zv_var an γ_W, 6φ, γ_Z.

**Entscheidung (Match-Schwelle 5e-8 wie H698):**
- Falls |γ* − γ_W| ≤ 5e-8 für ≥ 1 Variante → γ_W ist Zählwurzel einer Variante. Urteil: **trägt (γ_W strukturell erklärt)**.
- Sonst → keine Variante erklärt γ_W. Urteil: **widerlegt (keine strukturelle Erklärung in der Familie)**.

Zusatzbericht: alle 8 Wurzeln und die zv_var-Werte an γ_W/6φ/γ_Z.

## Guard

Seed-Liste 6/1/8 und Register v5.16.0 bleiben unverändert; OP1 bleibt offen; kein OP wird als geschlossen dargestellt; nichts wird veröffentlicht. Test-Familie, keine Modell-Änderung.

**Kontrolle K0:** β(γ_Z/γ_T) = β_sym_voll auf ≤ 1e-10.
