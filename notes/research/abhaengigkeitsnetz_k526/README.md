# Abhängigkeitskarte als neuronales Netz (k526, Erkundung, 30.11.2026)

Folgeauftrag zu k525 (`../abhaengigkeiten_modellgroessen_k525/`): die Karte als differenzierbares Netz (PyTorch), Autograd-Empfindlichkeiten,
inverse Frage (Zug heutiger Daten an den Setzungen, ohne Registeränderung) und Vergleich mit einem frei trainierten MLP.
Notiz: `Abhaengigkeitsnetz.md`. Aufruf aus diesem Ordner: `python3 k526_netz_pruefen.py > k526_out.txt`, `python3 k526c_ersatznetz.py > k526c_out.txt`
(etwa 2 min), `python3 k526d_grafik.py`. Benötigt numpy, scipy, torch, matplotlib.
