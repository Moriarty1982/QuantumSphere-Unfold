# H690 (k965, v5-r205): OP4 #11 H9-Entscheidung mit kombiniertem JUNO+NuFIT

**Vorab:** `Vorab_H690_OP4_H9_Kombi.md` (Commit 26ba7778, vor der Rechnung), teilweise blind.

**Dateien:**
- `k965_op4_h9_kombi.py` — Kette (mpmath 40) + H9 mit kombiniertem z + H46-Recheck + cot θ_W + K1-Register-Scan
- `k965_out.txt`, `k965_daten.json`
- `k965b_gegenprobe.py` — Gegenprobe (mpmath 50, NJ=3000, Rohtext-Regex), `k965b_out.txt`
- `vergleich.json` — 17/17 in Toleranz
- `Ergebnis_H690_OP4_H9_Kombi.md` — Urteil **trägt teilweise** (H9 verträglich, z_comb = 0,917, σ_comb = 0,0056 > 0,004 → nicht entschieden; H46 unentschieden; cot θ_W z = 200,9 widerlegt)
- `qam/` — QAM-Quittung (MMA continue)

**Guard:** Register v5.16.0 und Seed-Liste unverändert; OP4 offen; nichts veröffentlicht.
