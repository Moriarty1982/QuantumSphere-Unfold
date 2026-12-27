# H672 / k947: Hopf-Kette S¹⁵→S⁸→S⁴→S² als direkte β_sym-Quelle? (v5-r187, OP1 global, Kandidat 3)

- **Vorab:** `Vorab_H672_Hopf_Kette.md`, Commit 9e018856 (vor der Rechnung, teilweise blind).
- **Rechnung:** `k947_op1_hopf_kette.py` → `k947_out.txt`, `k947_daten.json` (84 Generatoren, 0 Treffer innerhalb 5e-8).
- **Gegenprobe:** `k947b_gegenprobe.py` → `k947b_out.txt`; `vergleich.json` 8/8 in Toleranz.
- **Ergebnis:** `Ergebnis_H672_Hopf_Kette.md` — Urteil **widerlegt**; nächster Wert √((15/8−1)/(15/8+1)) = 0,55168, |d| = 2,272e-3.
- **QAM:** `qam/` — Receipt siehe Quittung.
- **Runde:** v5-r187 in `../v5_r187_op1_hopf/` (Label `sec:v5-r187-op1-hopf-kette`).

Befund: Hopf-Zahlen F={1,2,3,4,7,8,15} mit eigenen Lesarten (H668/H352/Hopf-Wert) treffen β_sym/γ_L/η nicht innerhalb ±5e-8; K0 bestätigt H352 (1/√3, |d|=0,0279447); K1 nur 0-Artefakt. OP1 bleibt global offen, lokal geschlossen (v5-r184).
