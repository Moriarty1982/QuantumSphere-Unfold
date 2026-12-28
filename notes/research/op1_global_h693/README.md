# H693 (k968, k968b) — OP1 global: Restdefekt-Elimination der 7 load-bearing set-Items, Runde v5-r208

- **Vorab:** `Vorab_H693_OP1_Global.md` (Commit 8676e793, vor der Rechnung, Autor „OP1 global schließen“).
- **Rechnung:** `k968_op1_global.py` → `k968_out.txt`, `k968_daten.json` (Kandidaten-Scan 637 Kandidaten × 5 LB-Ziele × 3 Shifts bei 5e-8; Struktur-Check K=2/3; ε-Rekonstruktion).
- **Gegenprobe:** `k968b_gegenprobe.py` (mpmath dps=50, andere Traversale) → `k968b_out.txt`, `k968b_daten.json`; WA-API-Teil `k968b_wa_out.txt` (lokale Wolfram-Engine nicht aktiviert, daher WA-API für eps/K-Variante/eps-Rekon); `k968b_wa_input.txt` (Anfrage), `k968b_gegenprobe.wl` (lokale Engine, nicht aktiviert — als Dokumentation).
- **Vergleich:** `vergleich.json` — match=true (9 Werte, k968 vs k968b).
- **Ergebnis:** `Ergebnis_H693_OP1_Global.md` — blind: partial. Urteil: **widerlegt** (0/7 LB-Items herleitbar; OP1 global offen, lokal geschlossen v5-r184; Seed-Liste 6/1/8 gleich; Register v5.16.0 unverändert).
- **QAM-Akte:** `qam/` — htest_record make, Status `continue`, Receipt b66eb421f4c58751, Record E13034A2.
