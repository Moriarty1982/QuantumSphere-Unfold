# H671 / k946: Liefert die Kaskadendynamik (r28.2(c)-Attraktor) β_sym an einem ausgezeichneten Winkel? (v5-r186, OP1 global, Kandidat 2)

- **Vorab:** `Vorab_H671_Kaskade_Attraktor.md`, Commit f7946ff5 (vor der Rechnung, teilweise blind).
- **Rechnung:** `k946_op1_kaskade.py` → `k946_out.txt`, `k946_daten.json` (K0 PASS, K1 0 Treffer, K2 0 Treffer, K3 Zufallsniveau).
- **Gegenprobe:** `k946b_gegenprobe.py` → `k946b_out.txt`; `vergleich.json` 14/14 in Toleranz.
- **Ergebnis:** `Ergebnis_H671_Kaskade_Attraktor.md` — Urteil **widerlegt**; OP1 bleibt global offen.
- **QAM:** `qam/` — Receipt siehe Quittung.
- **Runde:** v5-r186 in `../v5_r186_op1_kaskade/` (Label `sec:v5-r186-op1-cascade-attractor`).

Befund: nächster Treffer R6 am Hopf-Punkt artanh(½) = 0,5493061, |d| = 9,946e-5 zu β_sym (Schranke 5e-8); θ*(R6) = 35,268419° liegt 7,03e-5 rad neben dem Hopf-Winkel; K3: 3 Treffer auf 16 nonzero Register-Werte (erwartet ~2,4).
