# H651 (k926): Folgt der Rest zwischen Zählwert und ½ ln 3 aus einer relationalen Ablesung?

Für β stehen zwei Zahlen im Bestand: der Zählwert β_sym = 0,5494056410 und die Alternativlesart ½ ln 3 = 0,5493061443; der Rest ist 9,95·10⁻⁵. Der Test prüft die starke Form der relationalen Ablesung: eine Zählung mit Übergangsgewichten zwischen den Frame-Zuständen zweier Ablesungen (10 Relationen, 200 Kombinationen), der Rest als relationaler Faktor je Spin und die Potenzmittel zwischen einseitig und zweiseitig. Wahl des Autors vom 24.12.2026 (Karte „OP1: Rest aus der Ablesung“).

**Urteil:** widerlegt nach Wortlaut der Vorab-Regel (a nicht erfüllt, b, c und d ohne zählenden Treffer, e nicht erfüllt). Teilweise blind (blind: partial), kein Mensch hat geprüft. OP1 offen, Seed-Liste gleich.

140 der 200 Kombinationen haben eine Lösung; kein Wert liegt streng bei β_sym, zwei liegen exakt bei ½ ln 3, und beide sind die bekannte Identität tanh β = ½ (H589); Poisson-p 0,0167 > 0,01. Im Turm gilt die Potenzform der Übergangsgewichte nur für k = 1.

**Mängel der Vorab-Notiz:** q_K war der Kehrwert der definierten Größe; r67.3 (H165 K-b) hatte den Überlapp als Zählgewicht schon widerlegt und wurde bei der Vorwissen-Prüfung übersehen.

## Dateien

- `Vorab_H651_Rest_aus_Ablesung.md`: Vorab-Notiz (Commit 0f15a03, vor jeder Rechnung).
- `Ergebnis_H651_Rest_aus_Ablesung.md`: Ergebnis-Notiz.
- `k926_rest_ablesung.py`, `k926_out.txt`, `k926_daten.json`: Rechnung.
- `k926b_gegenprobe.wl`, `k926b_out.txt`: Wolfram-Gegenprobe (156 von 156 Wertepaaren; Teil a nur Python).
- `vergleich.json`: Wertevergleich Python gegen Wolfram.
- `qam/`: QAM-Akte und MMA-Quittung.
- `k926_bild.py`, `k926_bild.png`: Bild und sein Skript.

Der Rundentext steht in `../v5_r168_rest_aus_ablesung/rounds/v5_r168_round.tex` (Runde v5-r168, Label `sec:v5-r168-relational-readout-rest`). Modelle: `llm/Modell-Einsatz.md`.
