# H667 / k942: H666-Abschlussbedingung auf die OP1-Ring-Zaehlgleichung (v5-r182, OP1, Issue #10)

- **Vorab:** `Vorab_H667_OP1_H666_Bedingung.md`, Commit 2f639ab3 (vor der Rechnung, teilweise blind).
- **Rechnung:** `k942_op1_h666.py` → `k942_out.txt`, `k942_daten.json` (mpmath 40 Stellen; 8 PASS, 0 FAIL).
- **Gegenprobe:** `k942b_gegenprobe.py` → `k942b_out.txt` (unabhaengig: math + Bisektion; Wolfram Engine in dieser
  Umgebung nicht aktiviert, daher zweite Python-Implementierung statt .wl — Grund dokumentiert; `k942b_gegenprobe.wl`
  ist der unausgefuehrte Entwurf). `vergleich.json`: 6 Werte, alle in Toleranz.
- **Ergebnis:** `Ergebnis_H667_OP1_H666_Bedingung.md` — Urteil trägt teilweise; OP1 bleibt offen.
- **QAM:** `qam/` — Receipt 9cf950c5b3396d90 `continue`, Record 2247D94D (`H667.qam`, pruefbar mit qamcheck).
- **Runde:** v5-r182 in `../v5_r182_op1_h666/` (Label `sec:v5-r182-op1-h666-condition`).

Befund: 56 Wurzeln (36 s=+1 / 20 s=−1 wie H629); min |k*−n| = 6,1555e-3 (s=+1, A2, g=1, Z, γ_P, k*=1,9938445);
kein exaktes Nullwerden (>1e-8); Störungs-MC (Saat 667): 0/3584 — Maß null wie H666; min |F(k=4)| = 0,1239.
