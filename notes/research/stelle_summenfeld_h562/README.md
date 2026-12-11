# H562 (k831): Ein Potential am Summenfeld, der Deckel der Stelle als Identität

Stand 11.12.2026. OP1, Anschluss an H74, H77, H559, H560, H561 und H543. Urteil: **trägt teilweise** (a erfüllt, b teilweise, c nicht erfüllt). Für η negativ.
Teil a exakt und nicht blind, Teil b Wortlaut-Prüfung, Teil c blind bis auf sechs genannte Handwerte.

| Datei | Inhalt |
|---|---|
| `Vorab_H562_Stelle_Summenfeld.md` | Vorab-Notiz mit Kriterien, vor der Rechnung committet (4ef6c4e1, Präzisierung 21486386) |
| `k831_test_h562.py`, `k831_out.txt` | Rechnung (Python, sympy), 30 PASS, 0 FAIL |
| `k831_out_lauf1_fehlerhaft.txt` | erster Lauf mit 4 FAIL aus Vergleichsfehlern im Prüfcode, aufbewahrt, Kriterien unverändert |
| `k831b_gegenprobe.wl`, `k831b_out.txt` | Gegenprobe in Wolfram (Teil a und sechs Fälle aus c) |
| `k831_belege_teil_b.md` | Fundstellen zu Teil b (nur Belege, kein Urteil) |
| `Ergebnis_H562_Stelle_Summenfeld.md` | Ergebnis, Lesart, Bilanz |

Kern: Wirkt der Massenterm als ein Potential ½m²(a q_M + b q_T)² bei gleichem k und gleicher Masse m, ist u² = m⁴(a² − b²)²/4 ≥ 0; bei |a| = |b| liegt die Stelle für jedes k und m
auf dem Deckel (ε = Δ/2, Rang 1, Jordan-Block, ω_w = k). Gleiche Gewichte stehen im Bestand (H77, S1), Rang 1 nicht. Die Kette liefert k/m nicht (kein Treffer im Fenster, Zufallserwartung 0,14).
Die fehlende Zahl wandert von ε zu k/m. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.13.0 unverändert, OP1 und H543 offen. Nächste freie Nummern: H563, k832.
