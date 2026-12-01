# H330 (k557): Kopplung zwischen Feld und gespiegeltem Feld in der Feldgleichung

Folgetest zu H329 nach Rückfrage beim Autor (01.12.2026). Urteil: **widerlegt**. OP3 bleibt offen, Register unverändert.

| Datei | Inhalt |
|---|---|
| `Vorab_H330_Lichtkopplung_Feldgleichung.md` | Vorab-Notiz (Commit 1ffcd98a; Modell G_g = G + g·Ψ_k dort gesetzt) |
| `k557_test_h330.py`, `k557_out.txt` | Python: Struktur, Wertebereich von K, g an m₃/m₂ angepasst und m₂/m₁ vorhergesagt, Kontrolle |
| `k557c_nachtrag_beta.py`, `k557c_out.txt` | Nachtrag nach der Hauptrechnung: g = β für Down, Empfindlichkeit, Zufallsquote |
| `k557b_gegenprobe.wl`, `k557b_out.txt` | Wolfram; erster Lauf von Teil C fehlerhaft (offen gelegt), zweiter Lauf stimmt |
| `Ergebnis_H330_Lichtkopplung_Feldgleichung.md` | Ergebnis mit Bilanz H328 bis H330 und Weggabel |

Kurz: Der Kopplungsterm ist wohldefiniert (normerhaltend, Block jeder Kopie fest, Frequenzen √(1 + g²) ± ½ bzw. √(¼ + g²) ± 1) und hebt K
über ⅔, aber nur bis 0,81. Down ist in einer von vier Fassungen erreichbar, Up in keiner. Mit g an das große Massenverhältnis angepasst
liegt das kleine für Up um einen Faktor 100 bis 500 daneben; 0 Doppeltreffer, Kontrolle ohne Unterschied.
