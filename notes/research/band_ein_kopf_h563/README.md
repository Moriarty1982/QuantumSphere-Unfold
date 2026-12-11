# H563 (k832): Ein Band mit einem Kopf, gebaut aus der Wandkette

Stand 11.12.2026. OP1, Anschluss an H309, H310, H349, H551, H553 und H543. Urteil: **trägt teilweise** (a erfüllt, b und c nicht erfüllt). Für OP1 negativ.
Teil a exakt und nicht blind, Teil b blind, Teil c teils blind, Teil d nur Befund.

| Datei | Inhalt |
|---|---|
| `Vorab_H563_Band_ein_Kopf.md` | Vorab-Notiz mit Kriterien, vor der Rechnung committet (434ba524) |
| `k832_test_h563.py`, `k832_out.txt` | Rechnung (Python, sympy, mpmath, numpy), 17 PASS, 0 FAIL |
| `k832_out_lauf1_fehlerhaft.txt` | erster Lauf mit 2 FAIL durch Fehler in den Prüfungen, aufbewahrt, Kriterien unverändert |
| `k832b_gegenprobe.wl`, `k832b_out.txt` | Gegenprobe in Wolfram (Teile a, b, d; Ausgabe von Hand kopiert) |
| `Ergebnis_H563_Band_ein_Kopf.md` | Ergebnis, Lesart, Bilanz |

Kern: Ist die Zelle gleich der Ganghöhe π, hat der Ring (k, s) k + s·c Zellen mit c = τ₀/2π irrational; der Versatz nach m Umläufen ist ‖m·c‖, unabhängig von k und s, und die Rückkehren folgen den Näherungsbrüchen von 4 + c. Keine der fünf Zellenlängen zeichnet (4, +1) aus, die Zufallserwartung ist 0,028. Das Band der Kette ist im Automaten beschränkt und periodisch wie die ganzzahligen Ringe; unbeschränktes Wachsen braucht die einfügende Naht aus H310. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.13.0 unverändert, OP1 und H543 offen. Nächste freie Nummern: H564, k833.
