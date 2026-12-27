# H669 / k944: OP1-Restdefekt-Inventur — lokale Schließung im erklärten Rahmen (v5-r184, OP1, Issue #10)

- **Vorab:** `Vorab_H669_OP1_Restdefekt.md`, Commit e6beeb66; Nachtrag 6300a96f vor dem 2. Lauf (Frame Horizon/V1 nachträglich gesehen, als nicht blind markiert).
- **Rechnung:** `k944_op1_restdefekt.py` → `k944_out.txt`, `k944_daten.json` (8 PASS, 0 FAIL).
- **Gegenprobe:** `k944b_gegenprobe.py` → `k944b_out.txt`; `vergleich.json` 6/6 in Toleranz.
- **Ergebnis:** `Ergebnis_H669_OP1_Restdefekt.md` — Urteil trägt teilweise: OP1 lokal geschlossen im erklärten Rahmen (M + Horizon via V1, S2/C1, Readout), global offen.
- **QAM:** `qam/` — Receipt a794606d94a9d1d1 `continue`, Record 40B928D9.
- **Runde:** v5-r184 in `../v5_r184_op1_restdefekt/` (Label `sec:v5-r184-op1-restdefekt`).

Befund: 27 entries / 15 deps / 21 model_state, 0 dangling; 13 set standalone (Restdefekte, alle mit source), 1 β-Kette,
3 measured, 4 derived; 44 set in den blocks; Frames {M, Horizon}; |β_register − β_pair(H668)| = 2,547e-11;
|β_Z1 − β_pair| = 4,097e-8 (Rundungsgrenze).
