# v5-r178: Komplement zu Satz 7 — bei j_T = 0, D_T ≤ 0 keine positive tangentiale Familie (H663, k938)

- **Runde:** `rounds/v5_r178_round.tex`, Label `sec:v5-r178-dt-le0`, angehängt an `sources/research/parts/v5-research-layers.tex`; JSON-Eintrag `layer-v5-r178-dt-le0`.
- **Test:** H663 / k938 in `notes/research/dt_le0_h663/` (Vorab 85bf1784 vor jeder Rechnung, k938_dt_le0.py, k938_out.txt + k938b_out.txt zweiter Lauf, k938_daten.json, vergleich.json, Ergebnis, README, QAM-Akte `qam/` — cross-check PASS, receipt 321930da74eac1d6, Status guard).
- **Befund:** Bei D_T = −4 (M=+σ_x) bleibt J ≤ 0 (Maschinennull −2,2e-17; tieferes τ wegen σ→0-Singularität nicht integrierbar) und im ξ-System kollabiert y (s=0: y(ξ_max) ≈ 0,01–0,02 für a0 = 0,5/1/2). Kontrolle D_T = +4 reproduziert Satz 7 (J > 0, α_fit = 1,644/1,323/1,083; y → a_pred). D_T > 0 ist die Existenzschwelle der tangentialen Familie. Urteil: **trägt** (teilweise blind). OP5 bleibt offen. Seed-Liste gleich (6/1/8), Register v5.16.0 unverändert.
- **Buchführung:** Nächste freie Nummern: H664, k939, v5-r179.
