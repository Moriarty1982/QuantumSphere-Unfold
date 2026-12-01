# H256 (k473): Vorzeichen der θ₁₂-Störung aus der Stabilität

Vom Autor nach der Bilanz in H255 gewählter Ast („Prinzip fürs Vorzeichen suchen“). Prinzip: Die Störung koppelt über c·‖C + P‖² mit c > 0, läuft also
gegen den Umlauf des geladenen Sektors (sin δ_e > 0). **Trägt teilweise:** Am ungestörten Vakuum wählt das Prinzip genau das Daten-Vorzeichen (−30°),
auch auf der Massenebene und gebunden an den hergeleiteten Zweig. Nach dem Nachfitten der Massen ist ‖C + P‖² = Σm² aber für beide Vorzeichen gleich;
die Energie trägt die Auswahl dann nicht mehr.

| Datei | Inhalt |
|---|---|
| `Vorab_H256_Vorzeichen_Stabilitaet.md` | Vorab-Notiz (Commit 3a760c4) |
| `k473_test_h256.py` → `k473_out.txt` | Hauptrechnung (Python, bindet k471 ein) |
| `k473b_gegenprobe.wl` → `k473b_out.txt` | Wolfram-Gegenprobe (exakt) |
| `Ergebnis_H256_Vorzeichen_Stabilitaet.md` | Ergebnis, Bilanz-Nachtrag |

Aufruf aus diesem Ordner: `python3 k473_test_h256.py > k473_out.txt` (numpy, scipy).
