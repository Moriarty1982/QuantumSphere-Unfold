# H695 (k970, k970b) — OP1 via Koide-Pfad, Runde v5-r210

- **Vorab:** `Vorab_H695_OP1_Koide.md` (Commit 2ae4e63b, vor der Rechnung; Autor: „OP1 mit der Koide-Regel nochmal versuchen“).
- **Rechnung:** `k970_op1_koide.py` → `k970_out.txt`/`k970_daten.json`; Gegenprobe `k970b_gegenprobe.py` (mpmath 50) → `k970b_out.txt`; `vergleich.json` 5/5.
- **Ergebnis:** `Ergebnis_H695_OP1_Koide.md` — blind: partial. Koide-Pfad gamma_M = 6*Z3 → beta = 0,5492851912, |d| = 1,204e-4 (Faktor 2409 über 5e-8) → **widerlegt**; rückwärts braucht beta_sym exakt gamma_Z (gamma_M*/Z3 = 6,00175 ≠ 6). OP1 offen, S2 gesetzt; Seed-Liste 6/1/8, Register v5.16.0 unverändert.
- **QAM:** siehe `qam/` (htest_record make, Status continue).
