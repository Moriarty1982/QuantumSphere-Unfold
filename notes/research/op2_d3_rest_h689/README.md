# H689 (k964, v5-r204): OP2/D3-Rest-Scan (Issues #189/#10)

**Vorab:** `Vorab_H689_OP2_D3_Rest.md` (Commit 924ef1be, vor der Rechnung), teilweise blind.

**Dateien:**
- `k964_op2_d3_rest.py` — D3-Rest-Scan (2 Targets × 3 Shifts über alle Register-Werte, Treffer ≤ 5e-8) + Restdefekt-Inventur
- `k964_out.txt`, `k964_daten.json`
- `k964b_gegenprobe.py` — Gegenprobe (Rohtext-Regex, umgekehrte Reihenfolge), `k964b_out.txt`
- `vergleich.json` — 18/18 in Toleranz
- `Ergebnis_H689_OP2_D3_Rest.md` — Urteil **trägt teilweise** (Kandidat ½+Rest=β_sym widerlegt: 0 Treffer, min 5,94e-4; Inventur trägt: 21/44 = v5-r184)
- `qam/` — QAM-Quittung (MMA continue)

**Guard:** Register v5.16.0 und Seed-Liste unverändert; OP2/OP1 offen; nichts veröffentlicht.
