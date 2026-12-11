# H577 (k850): Wörterbuch von Kern und Richtungen zur Wand

Stand 11.12.2026. Anschluss an H575, H479 und H570. Urteil: **nur umbenannt** (a erfüllt, b und c nicht erfüllt). Teil a exakt und nicht blind, Teil b und c blind, Teil d Zusatz.

| Datei | Inhalt |
|---|---|
| `Vorab_H577_Woerterbuch_Kern_Richtungen.md` | Vorab-Notiz mit Kriterien und Urteilsregel, vor der Rechnung committet (acd51bbf) |
| `k850_test_h577.py`, `k850_out.txt` | Rechnung (Python: numpy für das Raster, sympy exakt), 63 PASS, 0 FAIL |
| `k850_out_lauf1_fehlerhaft.txt` | Lauf 1: Abbruch bei der sympy-Umwandlung (Gauß-Zahlen); bleibt liegen |
| `k850_out_lauf2_fehlerhaft.txt` | Lauf 2: D(1) und D(e₈) falsch gestapelt, Rauschen in der W′-Strahlenliste (75 statt 31 Klassen); bleibt liegen |
| `k850c_stichprobe.py`, `k850c_out.txt` | Stichprobe von 55 Zuordnungen für die Gegenprobe |
| `k850b_gegenprobe.wl`, `k850b_out.txt` | Gegenprobe in Wolfram (H577a, Stichprobe, 31 Klassenvertreter, 0 Abweichungen) |
| `Ergebnis_H577_Woerterbuch_Kern_Richtungen.md` | Ergebnis, Lesart, Bilanz |

Kern: Die Klein-äquivarianten Wörterbücher haben komplexe Dimension 16 = 1 + 1 + 7 + 7 und bilden die vier Charakter-Sektoren auf e₊, e₋, n₋, n₊ ab. Mit D·C = A″·D ist die Dimension 8 für A″ = Ad(k) und Ad(i), und es gelten D·L8 = L(j)·A″·D, D·R8 = R(j)·A″·D, D·G = +G_j·A″·D. Von 73 728 Zuordnungen haben 3072 eine Lösung, 288 Rang 4 und Kern-Rang 2 (alle Dimension 8, Rang 2 auf den Richtungen). Kern-Typen: Spiegel 96, Dreh 96, „D(1) singulär“ 96 (dritter Eintrag nicht vorgesehen). Reell (ohne i_c): Spiegel 48 (W′ bei 45° und 135°), Dreh 16 (e₈ ↦ i, kein W′), singulär 32 (W′ für jeden Strahl). Spiegel-Typ: J_B und X einfach; Dreh-Typ: L8, R8, G einfach; keine Klasse hat J_B und G zugleich einfach. C erscheint auf der Wand immer als Ad(x), x ∈ {i, j, k}. Das ist die Wahl aus H575 in neuer Form; das dortige „kein Wörterbuch trägt G, C und J_B“ gilt nur für einfache Gegenstücke, das Urteil von H575 bleibt. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Z2 gesetzt, Register v5.13.0 unverändert, Restannahmen der Wandkette unverändert, OP1 bis OP3 offen. Nächste freie Nummern voraussichtlich H578, k851.
