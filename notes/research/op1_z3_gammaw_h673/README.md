# H673 / k948: Z3 ≈ γ_W/6 als eigene Behauptung mit Zufallskontrolle (v5-r188, OP1, Kandidat 1, H633-Folge)

- **Vorab:** `Vorab_H673_Z3_gammaW.md`, Commit b2e84e96 (vor der Rechnung, teilweise blind).
- **Rechnung:** `k948_op1_z3_gammaw.py` (mpmath 40) → `k948_out.txt`, `k948_daten.json`.
- **Gegenprobe:** `k948b_gegenprobe.py` → `k948b_out.txt`; `vergleich.json` 9/9 in Toleranz.
- **Ergebnis:** `Ergebnis_H673_Z3_gammaW.md` — Urteil **trägt teilweise** (a: d_W = 1,2274σ ≤ 3 erfüllt; b: γ_W nicht registriert + Zählgleichung verletzt um 4,72e-4 → nicht erfüllt).
- **QAM:** `qam/` — Receipt siehe Quittung.
- **Runde:** v5-r188 in `../v5_r188_op1_z3_gammaw/` (Label `sec:v5-r188-op1-z3-gammaw`).

Befund: x_W = γ_W/6 = 0,0395793046, |Z3−x_W| = 1,227σ (σ_φ=1,6e-6; sek. 2,52σ bei 7,8e-7); d_Z = 7,1785σ (H670); K1: p_obs = 2,5e-4, 8× = 2,0e-3. Z3 bleibt Messzahl, γ_W bleibt E4.
