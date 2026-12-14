# H592 (k865): Das HC-Potential gibt Rang 1, aber keinen Deckel

Stand 14.12.2026. OP1, Anschluss an H562, H559, H560, H74, H77, H159, k297. Urteil: **widerlegt** (a erfüllt, b nicht erfüllt, c nicht erfüllt). Für u² = 0 negativ.
Teil a exakt und nicht blind, Teil b blind, Teil c Wortlaut-Prüfung, Teil d Bericht.

| Datei | Inhalt |
|---|---|
| `Vorab_H592_HC_Potential_Stelle.md` | Vorab-Notiz mit Kriterien, vor der Rechnung committet (a1d00432) |
| `k865_test_h592.py`, `k865_out.txt` | Rechnung (Python, sympy), 40 PASS, 0 FAIL |
| `k865_out_lauf1_fehlerhaft.txt`, `k865_out_lauf2_fehlerhaft.txt` | zwei fehlerhafte Läufe (Prüfcode-Fehler; vorab falsch formulierter Check b19), aufbewahrt |
| `k865b_gegenprobe.wl`, `k865b_out.txt` | Gegenprobe in Wolfram (Determinanten, Diskriminante, Jordan-Zahlen) |
| `k865_belege_teil_c.md` | Fundstellen zu Teil c (nur Belege, kein Urteil) |
| `Ergebnis_H592_HC_Potential_Stelle.md` | Ergebnis, Lesart, Bilanz |

Kern: V₂ = 2ηf²(Re δb − Re δa)² am Lichtpunkt hat Rang 1 mit Gewichten (1, −1); beide Kreisanteile haben positives kinetisches Vorzeichen, die Fluktuationsmatrix ist
statisch symmetrisch (u² = g² > 0), auf der masselosen Welle hat die Kubik positive Diskriminante, die Jordan-Blöcke liegen nur bei k = 0 (semidefinite Energieform) und k = ±ω
(im V₂-freien Sektor). Das negative Energie-Vorzeichen der T-Mode bleibt gesetzte Lesart (H77 Lesart B). Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.13.0
unverändert, OP1 und H543 offen. Nächste freie Nummern voraussichtlich H593, k866.
