# H305: Geometrie der Abhängigkeitskarte, Vergleich mit Teichmüller-Räumen (30.11.2026)

Test auf eine Idee des Autors: die Empfindlichkeitstabelle aus k525 als Geometrie lesen (Fisher-Metrik) und prüfen, ob sie zu einem
Teichmüller-Raum passt. **Urteil nach Vorab-Regel: widerlegt.** Die Karte wird von einer Richtung (K) getragen, mit Messfehlern von zweien
(K, β_sym); sie ist auf dem ganzen lösbaren Gebiet fast flach, weil K und β_sym auf getrennte Zeilen wirken. Register unverändert.

- `Vorab_H305_Geometrie_der_Abhaengigkeitskarte.md`: Vorab-Notiz (festgeschrieben als H304/k528 in Commit 3dc9e57, Nummern umgestellt).
- `Ergebnis_H305_Geometrie_der_Abhaengigkeitskarte.md`: Ergebnis.
- `k529_geometrie.py` → `k529_out.txt`, `k529_out.json`, `k529_E.npy`; abgebrochener erster Lauf `k529_out_lauf1_abgebrochen.txt`.
- `k529b_gegenprobe.wl` → `k529b_out.txt` (Wolfram).
- `k529c_teilblock.py` → `k529c_out.txt` (Kontrolle des Krümmungsverfahrens).
- `k529d_beta_linie.py` → `k529d_out.txt` (Nachtrag H305c, β-Linie und Möbius-Gruppen aus H285).

Aufruf: `python3 k529_geometrie.py > k529_out.txt` (braucht numpy und scipy; etwa eine Minute auf vier Kernen).
