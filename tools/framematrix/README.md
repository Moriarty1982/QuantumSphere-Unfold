# framematrix: Umrechnungsmatrix Frame → Frame und Werkzeug-Register

Idee des Autors (07.12.2026): eine Matrix von jedem Frame (R, M, T, P) zu jedem anderen, Diagonale = Identität.
Werkzeuge registrieren ihren Heimat-Frame und die Art ihrer Größen und holen sich den Umrechnungseintrag selbst.

- Ein Eintrag ist **keine einzelne Zahl**, sondern hängt von der Größenart ab: `skalar` (1), `zeit` (cosh Δy), `rate` (1/cosh Δy),
  `doppler` (exp(−Δy)), `feldenergie` (cosh 2Δy, belegt nur R–M), `zeit_z1` (γ_L-Lesart, Setzung hinter Z1), `maske_mischung`
  (exp(εW), H45), `temperatur` (Konvention wählen), `dualitaet_jb` (J_B: M ↔ T).
- Rapiditäten: R 0, M +η, T −η (η = artanh β_sym = 0,6175), P singulär. Komposition und Inverse laufen über die Rapidität;
  Zeitfaktoren sind entlang einer Linie **nicht** multiplikativ (H520).
- Jeder Eintrag trägt einen Status (belegt / Lesart / offen / singulär) und eine Fundstelle.

Fachliche Doku und Begründung: [notes/anleitungen/frame-werkzeug-matrix.md](../../notes/anleitungen/frame-werkzeug-matrix.md).

```
cd tools/framematrix
python -m framematrix liste                      # registrierte Werkzeuge
python -m framematrix matrix --art zeit          # 4×4-Tabelle einer Größenart
python -m framematrix werkzeug wkb_gamow --nach M   # Baustein „Frame und Versatz“ für die Vorab-Notiz
python -m unittest discover -s tests -v
```

Neues Werkzeug: in `framematrix/werkzeuge.py` mit `registriere(Werkzeug(...))` eintragen und dieselbe `id` in
`notes/anleitungen/frame_werkzeug_matrix.json` ergänzen (ein Test prüft, dass beide Listen gleich sind).
