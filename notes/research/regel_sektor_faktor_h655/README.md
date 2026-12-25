# H655 (k930): Gibt es eine Regel, die die Lepton-Sektoren den Faktoren der Stufe 5 zuordnet?

Anschluss an H649: Auf Stufe 5 bilden die 9 oktonionischen Kopien ein Gitter 3 × 3, also die affine Ebene AG(2, 3) mit vier
Parallelklassen (Zeilen R, Spalten S, D, A). Der Test sucht im Bestand und im Turm eine Regel, die die zwei Lepton-Sektoren Klassen
oder Hälften zuordnet und damit (t, ε) aus Bit B4 festlegt. Wahl des Autors vom 25.12.2026 (Karte „OP4: Regel Sektor zu Faktor“).

**Urteil:** Nur umbenannt nach Wortlaut der Vorab-Regel (a und b erfüllt, c und d nicht). Teilweise blind (blind: partial), kein
Mensch hat geprüft. B4 bleibt gesetzt, OP4 offen, Seed-Liste gleich.

In keiner der 72 Lesarten legt eine Aut-invariante Regel t fest (Satz B); ε ist außerhalb von L1 die Wahl der Klasse der
Generationslinie. Zeilen und Spalten sind beide Sedenionen, nur Zeilen sind Verdopplungs-Hälften. Liest man die Sektoren als Hälften
einer Verdopplung, sehen beide denselben Faktor („ein g“ als Tautologie). Keine Bestandsstelle gibt eine Regel Sektor ↔ Faktor.

## Dateien

- `Vorab_H655_Regel_Sektor_Faktor.md`: Vorab-Notiz (Commit 319e083, vor der Rechnung).
- `Ergebnis_H655_Regel_Sektor_Faktor.md`: Ergebnis-Notiz.
- `k930_regel_sektor_faktor.py`, `k930_out.txt`, `k930_daten.json`: Rechnung (Teile B, C, D).
- `k930a_bestandssuche.py`, `k930a_out.txt`: Bestandssuche (Teil A).
- `k930b_gegenprobe.wl`, `k930b_out.txt`: Wolfram-Gegenprobe.
- `vergleich.json`: Wertevergleich Python gegen Wolfram (40 Paare).
- `qam/`: QAM-Akte und MMA-Quittung.

Der Rundentext steht in `../v5_r172_regel_sektor_faktor/rounds/v5_r172_round.tex` (Runde v5-r172, Label
`sec:v5-r172-sector-factor-rule`). Modelle: `llm/Modell-Einsatz.md`.
