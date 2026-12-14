# H593 (k866): Richtung der Kräuselung im Spiegel-Typ

Stand 14.12.2026. OP1 (Strang Z2 / Bit H540), Folgetest (i) aus H581. Anschluss an H580, H581, H577, H550. Urteil: **nur umbenannt** (a erfüllt, b, c, d nicht erfüllt).
Teil a exakt und nicht blind, Teile b, c, d blind.

| Datei | Inhalt |
|---|---|
| `Vorab_H593_Kraeuselung_Richtung.md` | Vorab-Notiz mit Kriterien, vor der Rechnung committet (8714d2f1) |
| `k866_test_h593.py`, `k866_out.txt` | Rechnung (Python, sympy exakt), 53 PASS, 0 FAIL; Detailentscheidungen G1–G11 am Ende der Ausgabe |
| `k866_out_lauf1_fehlerhaft.txt`, `k866_out_lauf2_fehlerhaft.txt` | zwei fehlerhafte Läufe, aufbewahrt |
| `k866b_gegenprobe.wl`, `k866b_out.txt` | Gegenprobe in Wolfram (Teil a symbolisch, Teil b für die Bestandswinkel) |
| `Ergebnis_H593_Kraeuselung_Richtung.md` | Ergebnis, Lesart, Bilanz |

Kern: Jede Einheitsrichtung n der unteren Hälfte erzeugt über ad(n)/2 die Kräuselung in V_i (C ↦ Ad(i)), jede der oberen Hälfte in V_k (C ↦ Ad(k)), D_n = D_0 + c·Σ n_a D_a
(affin, injektiv, c = ±1, D_0 = Kern-Gerade D1): innerhalb einer Hälfte ist eine ganze Sphäre S⁶ gleichberechtigt. Gemischte Richtungen erzeugen die Kräuselung nie
(Mischfamilie: nur δ = 0 und δ = π/2, kein Bestandswinkel trifft). Keine Bestandsoperation erhält die Urbild-Paare; ψ und C_m erhalten die ad-Form, mischen aber die Hälften
(Anteil ¼ bzw. ¾). Bestandsrichtungen haben genau bei reiner Hälfte ein Urbild, beide Hälften kommen vor; Zufallskontrolle 0 von 200. „Hälfte“ ist die C-Parität der
erzeugenden Richtung, die Wahl der Hälfte ist die Wahl Art M gegen Art U (H580/H581), die der Bestand nicht trifft; die Kopienwahl ist eine zweite, unabhängige Wahl.
Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.13.0 unverändert, OP1 bis OP5 offen. Nächste freie Nummern voraussichtlich H594, k867.
