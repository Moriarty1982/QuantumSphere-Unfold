# v5-r183: Zählregeln unter der H666-Bedingung (H668, k943)

Runde v5-r183, eingebaut in `sources/research/parts/v5-research-layers.tex` (Label `sec:v5-r183-op1-counting-rules`),
Round-TeX in `rounds/v5_r183_round.tex`.

- **Test:** H668 / k943 in `notes/research/op1_zaehlregeln_h666_h668/` (Vorab f09575b4 vor der Rechnung, k943_op1_zaehlregeln.py,
  k943_out.txt, k943_daten.json, Gegenprobe k943b_gegenprobe.py/k943b_out.txt, vergleich.json, Ergebnis, README,
  QAM-Akte `qam/` — Receipt b70aa810cb15f301 `continue`, Record 4F17DB47).
- **Befund:** γ_M/γ_T/γ_P wie H629; γ_L = 1.86469976460937; β_pair = 0.54940564097452899867,
  |β_pair − β_sym| = 4,0975e-8 (Rundungsgrenze des Registerwerts; > 1e-9, also kein exakter Zählwert);
  Generizität: 0/192 gestörte Wurzeln nahe exakten Katalogwerten (Saat 668) — alle drei Regeln generisch wie H666;
  Casimir/ABCK-Kontrolle β = 0,6045 (trifft nicht).
- **Urteil:** trägt teilweise. Keine Zählregel leitet β_sym her; OP1 bleibt offen, S2 bleibt gesetzt.
- **Buchführung:** Seed-Liste gleich (6/1/8), Register v5.16.0 unverändert, nichts veröffentlicht. OP1–OP5, C5, C6/T2 offen.
- **Nächste freie Nummern:** H669, k944, v5-r184.
