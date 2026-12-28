# Vorab H690 (k965, v5-r205) — OP4 #11 Folgetest: H9-Entscheidung mit kombiniertem JUNO+NuFIT (sin²θ₁₂)

**Zeitpunkt:** vor der Rechnung (Commit dieses Vorabs), 28.12.2026.
**Autor:** „dann weiter“ (nach H689/v5-r204, OP2/D3 negativ).
**Blindheit:** teilweise blind — H686/v5-r201 (z_JUNO = 0,7884, σ_JUNO = 0,0064 > 0,004 → H9 unentschieden; H46 unentschieden; cot θ_W = γ_L bei z = 200,9 widerlegt) und die Daten of record (JUNO 29.09.2026: sin²θ₁₂ = 0,3036 ± 0,0064; NuFIT v6.1: 0,303 ± 0,012; sin²θ₁₃ = 0,02203 ± 0,00056; PDG sin²θ_W = 0,23121 ± 0,00004) lagen vor; blind ist die Kombinationsrechnung selbst.

## Geplante Schritte (k965)
- **K0:** Kette γ_M → γ_L = γ_M/γ_T → β_pair = sqrt((γ_L−1)/(γ_L+1)) reproduziert β_pair = 0.549405640974528999… (|Δ| < 1e-15 gegen β_sym_voll); mpmath 40.
- **H690a (H9, neu):** Prediktion sin²θ₁₂ = β_pair²/cos²θ₁₃; kombinierter Messwert aus JUNO + NuFIT (inverse-Variance-Mittel, σ_comb); z_comb = (pred − mean)/σ_comb. Kriterien wie H686: |z| < 2 verträglich, |z| ≥ 3 widerlegt, sonst unentschieden; zusätzlich: ist σ_comb ≤ 0,004 (Entscheidungsgrenze)?
- **H690b (H46):** Fenster sin²θ₂₃ [0,4913; 0,4975] vs NuFIT v6.1 1σ/2σ — Recheck wie H686b.
- **H690c (Kontrolle):** cot θ_W vs γ_L (z), K1: Register-Treffer nahe β_pair² und η (5e-8).

## Erwartetes Urteil
H9 bleibt vermutlich verträglich (z_comb ~ 0,9, σ_comb ~ 0,0056 > 0,004 → weiter nicht entschieden) — Gesamt **trägt teilweise** wie H686, mit kombiniertem z dokumentiert. Guard: OP4 bleibt offen, kein OP wird als geschlossen dargestellt.

## Guard
Register v5.16.0 und Seed-Liste unverändert; veröffentlichte TeX/PDF eingefroren; nichts veröffentlicht.
