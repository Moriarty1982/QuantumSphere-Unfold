# H565 (k834): Das Band rückwärts bauen, eine Zahl für OP1 bis OP5

Stand 11.12.2026. Rückwärtssuche, Anschluss an H563, H270, H291 und H310. Urteil: **trägt teilweise nach Wortlaut** (ein x in [1, 10] erfüllt drei der vier Zahlen-Probleme, Zufallsanteil 0,000756; in der Sache für OP1 und OP4 negativ). Die Zahl ist rückwärts bestimmt, keine Herleitung. Alles exakt und nicht blind.

| Datei | Inhalt |
|---|---|
| `Vorab_H565_Band_rueckwaerts.md` | Vorab-Notiz mit Ablesungen und Urteilsregel, vor der Rechnung committet (ab562f2e) |
| `k834_test_h565.py`, `k834_out.txt` | Rechnung (Python, mpmath, sympy, numpy), 15 PASS, 0 FAIL |
| `k834_out_lauf1_fehlerhaft.txt` | erster Lauf mit 1 FAIL durch zu enge Prüftoleranz, aufbewahrt |
| `k834b_gegenprobe.wl`, `k834b_out.txt` | Gegenprobe in Wolfram (Teile a, b, c, e; Ausgabe von Hand kopiert) |
| `Ergebnis_H565_Band_rueckwaerts.md` | Ergebnis, Einordnung, Bilanz |

Kern: Im Fenster von OP1 (3,6378 bis 3,6425 Zellen je Umlauf) erfüllt kein x eine weitere Ablesung. Ohne Fenster erfüllt x = n/2 + ¼ (eine Viertelzelle je Umlauf), verschoben um Δx = q·φ/(4α), drei der vier Probleme (OP2, OP3, OP4; OP5 ebenfalls), in 108 Intervallen vom Gesamtmaß 0,0068. OP2 und OP3 sind dort eine Bedingung (|r₁| = ¼ gibt |r₂| = ½), OP4 ist nur umbenannt, OP1 passt nicht (Kette 3,6402, Viertelzelle 3,75). Das Zufallskriterium der Vorab-Notiz war schwach; künftig Toleranz 0 bzw. zufällige Zielwerte. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.13.0 unverändert, OP1 bis OP5 offen. Nächste freie Nummern: H567, k836.
