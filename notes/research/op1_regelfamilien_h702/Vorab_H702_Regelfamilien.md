# Vorab H702 (k977, v5-r216): Anpassbarkeit der Zählregel über weitere Regelfamilien — Shift δ und Power p

**Datum:** 29.12.2026. **Autor:** „weiter". **Teilweise blind:** H694–H701 liegen vor (H700: n_both = 0, Spaltung gezwungen; H701: Skalen-Familie s — s_6 = 1,0002912 = γ_Z/6φ tautologisch, robust_split = 1).

## Frage

H701 hat nur die Skalen-Familie zv(γ;s) getestet. Offen: Funktioniert die Anpassung auch in anderen Ein-Parameter-Familien der Zählgleichung? Wenn ja, gäbe es eine echte alternative Regel, die den Massen-Kanal aufnimmt; wenn nein in keiner Familie, ist die Robustheit der Spaltung verallgemeinert.

## Festgelegte Familien (vor der Rechnung)

Basis: j = 1/2·(1..3999), zv(γ) = Σ_j 2·exp(−2πγ√{j(j+1)}) − 1, Konsistenz-Schwelle |zv| ≤ 1e-9.

- **Shift-Familie D:** zv_D(γ; δ) = Σ_j 2·exp(−2πγ√{(j+δ)(j+δ+1)}) − 1, δ ∈ [−0.5, 0.5].
- **Power-Familie P:** zv_P(γ; p) = Σ_j 2·exp(−2πγ·(j(j+1))^{p/2}) − 1, p ∈ [0.8, 1.2].

Für X ∈ {γ_Z, 6φ, γ_W} und beide Familien: Wurzel des Parameters (Brent) in der jeweiligen Schranke.

**Entscheidung:**
- both_D = (|zv_D(6φ; δ_Z)| ≤ 1e-9) oder (|zv_D(γ_Z; δ_6)| ≤ 1e-9); both_P analog mit p.
- Falls both_D oder both_P → eine Familie hostet beide Kanäle auf gemeinsamer Parametrisierung → Anpassung möglich, H701-Robustheit eingeschränkt. Urteil: **widerlegt (Anpassung in Familie möglich)**.
- Sonst → robust_all = 1: In keiner der drei Familien (Skala, Shift, Power) ist eine gemeinsame Konsistenz möglich. Urteil: **trägt (verallgemeinerte Robustheit)**.

Zusatzbericht: δ_6, δ_Z, δ_W, p_6, p_Z, p_W und die Kreuz-zv-Werte; Prüfung, ob δ_6 oder p_6 einer tautologischen Ersetzung 6φ → γ_Z entspricht (Vergleich mit H701/H696).

## Guard

Seed-Liste 6/1/8 und Register v5.16.0 bleiben unverändert; OP1 bleibt offen; kein OP wird als geschlossen dargestellt; nichts wird veröffentlicht. Test-Familien, keine Modell-Änderung.

**Kontrolle K0:** β(γ_Z/γ_T) = β_sym_voll auf ≤ 1e-10.
