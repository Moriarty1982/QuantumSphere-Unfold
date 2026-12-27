# H670 / k945: Trägt oder ersetzt eine Herleitung von Φ_e die Bindung an γ_M? (v5-r185, OP1, H102/H494-Folge)

- **Vorab:** `Vorab_H670_OP1_Phi_e_Bindingung.md`, Commit c3183bae (vor der Rechnung, teilweise blind).
- **Rechnung:** `k945_op1_phi_e.py` → `k945_out.txt`, `k945_daten.json` (5 PASS, 0 FAIL).
- **Gegenprobe:** `k945b_gegenprobe.py` → `k945b_out.txt`; `vergleich.json` 6/6 in Toleranz.
- **Ergebnis:** `Ergebnis_H670_OP1_Phi_e_Bindingung.md` — Urteil trägt teilweise; P8 bleibt gesetzt, Z3 Messzahl.
- **QAM:** `qam/` — Receipt 73023f2e81c37861 `continue`, Record 918CD717.
- **Runde:** v5-r185 in `../v5_r185_op1_phi_e/` (Label `sec:v5-r185-op1-phi-e-binding`).

Befund: m_τ-Lesarten z = 2,2678σ / 0,7473σ / +0,4057σ (Zusatz 6·Z3: 0,4336σ); x = γ_M/6 = 0,0395888263,
|Z3−x| = 1,1486e-5 → 7,1785σ > 3σ; Ersatz-Scan 0 Treffer.
