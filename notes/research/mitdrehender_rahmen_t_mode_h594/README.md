# H594 (k867): Moden negativer Energie im mitdrehenden Rahmen gegen die T-Mode der Stelle

Stand 14.12.2026. OP1 (Restannahme u² = 0, Vorzeichen der T-Mode aus H77 Lesart B), Folgetest aus H592. Anschluss an H77, H74, H559, H560, H562, H592.
Urteil: **widerlegt** (a erfüllt, b, c, d nicht erfüllt). Teil a exakt und nicht blind, Teil b im Kern nicht blind, Teil c blind im Raster und in M2.

| Datei | Inhalt |
|---|---|
| `Vorab_H594_Mitdrehender_Rahmen_T_Mode.md` | Vorab-Notiz mit Kriterien, vor der Rechnung committet (1f21ed1c) |
| `k867_test_h594.py`, `k867_out.txt` | Rechnung (Python, sympy exakt, numpy Raster), 20 PASS, 0 FAIL |
| `k867_out_lauf1_fehlerhaft.txt` | fehlerhafter Lauf (Fehler im Prüfcode), aufbewahrt |
| `k867b_gegenprobe.wl`, `k867b_out.txt` | Gegenprobe in Wolfram (W1–W9, lief über den Wolfram-MCP) |
| `Ergebnis_H594_Mitdrehender_Rahmen_T_Mode.md` | Ergebnis, Lesart, Bilanz |

Kern: Im mitdrehenden Rahmen (Rate ω) zerfällt jede Impulsmode exakt in (Ω − ω)N₊ + (Ω + ω)N₋; für Ω < ω ist N₊ ein Oszillator negativer Energie (symplektisch
ein Lesart-B-Oszillator mit ν = ω − Ω), aber nur relativ zur frei gewählten Rate, im Labor positiv. Seine Dispersion fällt mit k in einem kompakten Band, die
T-Mode aus H77 steigt. Mit einer Rang-1-Kopplung des Bestandsvorzeichens (g > 0) kein Krein-Zusammenstoß bei ν ≠ 0 (Diskriminante g² + 8gω² + 16ω²Ω² > 0),
Jordan nur bei ν = 0 an der Bandkante, im Band Instabilität; Deckel bei ν ≠ 0 nur für g < 0 an g = 4ω(√(ω² − Ω²) − ω). Ein selbstkonsistent drehender Hintergrund
(m²|ψ|² + λ|ψ|⁴) hat keine Mode negativer Energie. Kein Bestandssatz führt T als mitdrehendes Bild. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen),
Register v5.13.0 unverändert, OP1 bis OP5 offen. Nächste freie Nummern voraussichtlich H595, k868.
