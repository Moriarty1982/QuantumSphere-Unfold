# framematrix: Frames als Gruppoid, Transport längs Matrixkoordinaten, Holonomie

Idee des Autors (07.12.2026): eine Umrechnungsmatrix von jedem Frame (R, M, T, P) zu jedem anderen, Diagonale = Identität.
Werkzeuge registrieren Heimat-Frame und Größenarten und holen sich den Eintrag selbst; der Transport einer Werkzeugkette ist eine
Liste von Matrixkoordinaten, z. B. `[("R", "M"), ("M", "T")]`.

- **Erzeuger** (nur diese sind gespeichert, Möbius-Abbildungen auf der Höhenlinie t, H285): Schub `S` (R → M, gesetzt über Z1),
  `J_B` (M ↔ T, P fest), Dualitätsdrehungen `D_MT`, `D_RT` (Lesart). Alles andere entsteht durch Komposition.
- **Größenarten** als Darstellungen: `skalar`, `zeit`, `rate`, `doppler`, `zeit_z1`, `maske_mischung`, `temperatur` (nur reine
  Schub-Pfade, sonst offen), `feldenergie` (Kozyklus: Schub × b_C(t)/b_C(t′), Drehung × 1, J_B offen).
- **Status und Prämissen** wandern mit; das Ergebnis erbt den schwächsten Schritt (hergeleitet > gesetzt > Lesart > offen).
- **Typen:** `Wert(frame, art, zahl)`; ein Werkzeug nimmt nur Werte in seinem Heimat-Frame (sonst `Typfehler`).
- **Holonomie:** verschiedene Pfade mit gleichen Endpunkten werden verglichen; Abweichungen sind Befunde
  (exakte Gegenprobe in `gegenprobe/`).

Fachliche Doku und Befunde: [notes/anleitungen/frame-werkzeug-matrix.md](../../notes/anleitungen/frame-werkzeug-matrix.md).

```
cd tools/framematrix
python -m framematrix erzeuger                      # Erzeuger mit Status, Prämissen, Lageprüfung
python -m framematrix matrix --art zeit             # 4×4-Tabelle einer Größenart (Standard-Pfade)
python -m framematrix pfad "R,M M,T,D_MT"           # Transport längs Matrixkoordinaten
python -m framematrix holonomie                     # bekannte Pfadpaare vergleichen
python -m framematrix holonomie "R,T" "R,M M,T"     # zwei eigene Pfade vergleichen
python -m framematrix werkzeug wkb_gamow --nach M   # Baustein „Frame und Versatz“ für die Vorab-Notiz
python -m framematrix werkzeug feldenergie_eb --nach T --pfad "R,M M,T,D_MT"   # Werkzeugkette mit eigenem Pfad
python -m unittest discover -s tests -v
```

```python
from framematrix import Wert, werkzeug
aus = werkzeug("wkb_gamow").gib("M", **{"S_E": Wert("R", "skalar", 3.0), "Rate Γ": Wert("R", "rate", 1.0)})
```

Neues Werkzeug: in `framematrix/werkzeuge.py` mit `registriere(Werkzeug(...))` eintragen und dieselbe `id` in
`notes/anleitungen/frame_werkzeug_matrix.json` ergänzen (ein Test prüft, dass beide Listen gleich sind).
Neuer Erzeuger: in `framematrix/gruppoid.py` mit Möbius-Matrix, Domäne, Status und Prämissen; die Lageprüfung läuft im Test.
QAM-Anbindung (Aussagen mit Frame/Status/Prämissen, MML-Befehle) ist als zweiter Schritt vorgesehen.
