# Abhängigkeiten der Modellgrößen (k525, Erkundung, 30.11.2026)

Frage des Autors: Wie hängen die Größen des Modells zusammen, welcher Stellwert ändert welches Ergebnis wie stark?

- `Abhaengigkeiten_Modellgroessen.md`: Notiz (Eingaben, Kanten als Formeln, Elastizitäten, diskrete Schalter).
- `k525_modell.py`: alle Zahlenzeilen des Registers v5.7.0 als Funktionen der Eingaben (Import-Modul).
- `k525_elastizitaeten.py` → `k525_out.txt`, `k525_elastizitaeten.json`.
- `k525b_gegenprobe.wl` → `k525b_out.txt` (Wolfram, unabhängig).
- `k525c_grafik.py` → `k525_graph.png/.pdf`, `k525_heatmap.png/.pdf`.

Aufruf aus diesem Ordner: `python3 k525_elastizitaeten.py > k525_out.txt && python3 k525c_grafik.py` (numpy, scipy, matplotlib).
Register unverändert; kein Status ändert sich.
