# H701 (k976, k976b) — Anpassbarkeit der Zählregel (Skalen-Familie), Runde v5-r215

- **Vorab:** `Vorab_H701_Zaehlregel_Anpassung.md` (Commit 32f3c4d1; Autor: „weiter“).
- **H701 (Robustheit der Spaltung):** `k976_h701_zaehlregel.py` + `k976b` (mpmath 50), `vergleich976.json` 8/8. **trägt** — s_6 = 1,0002912 (rel. 2,91e-4) macht 6φ konsistent, zerstört aber γ_Z (zv = −5,72e-4); umgekehrt bleibt 6φ bei s_Z inkonsistent. both_consistent = 0. s−1 = γ_Z/6φ−1 auf 1,4e-10 rel. → Anpassung tautologisch (Tausch 6φ→γ_Z). Spaltung robust.
- OP1 bleibt offen; Seed-Liste 6/1/8, Register v5.16.0 unverändert.
- **QAM:** siehe `qam/` (H701).
