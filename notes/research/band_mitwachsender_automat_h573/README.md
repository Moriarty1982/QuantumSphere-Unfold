# H573 (k846): Mitwachsender Automat auf der Spirale der Wandkette

Stand 11.12.2026. Anschluss an H572, H563 und H310. Urteil: **trägt teilweise nach Wortlaut der Vorab-Regel, für OP1 (k = 4, Drehsinn) negativ** (a und b erfüllt, c-s und c-k nicht erfüllt). Teil a exakt und nicht blind, Teil b und die Zahlen von Teil c blind.

| Datei | Inhalt |
|---|---|
| `Vorab_H573_Band_mitwachsender_Automat.md` | Vorab-Notiz mit Kriterien und Urteilsregel, vor der Rechnung committet (39afdbd9) |
| `k846_test_h573.py`, `k846_out.txt` | Rechnung (Python), 14 PASS, 0 FAIL |
| `k846b_gegenprobe.wl`, `k846b_out.txt` | Gegenprobe in Wolfram (Teil a und ein kleiner Lauf, 40 von 40 Windungen stimmen überein) |
| `Ergebnis_H573_Band_mitwachsender_Automat.md` | Ergebnis, Lesart, Bilanz |

Kern: ℓ_{k+1} − ℓ_k = 1, die Kette geht nur über die Teilzellen-Breiten δ_n(k, s) ein (Periode n in k, f₊ = 0,640219, f₋ = 0,359781 = 1 − f₊). Anders als in H572 stirbt kein Lauf aus: die Einsen-Zahl wächst in allen 48, die Q-Bedingung gilt in 32 von 48 (Schwelle 32, H573b genau an der Schwelle). Bei einem Raster (n = 1) sind die Einsen-Zahlen in 9 von 12 Läufen genau gleich der Referenz (S1 beide Drehsinne, S2 s = −1), bei S2 mit s = +1 etwa 3 % darunter; Mehr Köpfe (n ≥ 2) senken die Dichte, alle 16 Läufe ohne Q-Bedingung haben n ≥ 2 (Störung durch verteilte Teilzellen wie in H310 Lv). c-s: +1 in 7, −1 in 3, gleich in 14 von 24, Kontrolle 0 von 20, die Kontrolle gibt dieselben Zählungen. c-k: 0 von 9 Paaren, Kontrolle 0 von 20. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.13.0 unverändert, OP1 bis OP5 offen. Nächste freie Nummern voraussichtlich H575, k848 (H574 und k847 hat der Kompensator-Thread vergeben).
