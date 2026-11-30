# H312 (k536): Läuft es beim HC wirklich nur in eine Richtung, und läuft es über den Lichtanteil (s = 0)?

| Datei | Inhalt |
|---|---|
| `Vorab_H312_HC_Einbahn_Lichtanteil.md` | Vorab-Notiz (Commit 18f1b63; Teil A nicht blind, Teile B3, B4, C, D, E blind; mit Bilanz der Setzungen) |
| `k536_test_h312.py`, `k536_out.txt` | Python (numpy, scipy; Qiskit für die Kontrolle der Runde, optional); Aufruf ohne Argumente, Laufzeit unter einer Minute |
| `k536b_gegenprobe.wl`, `k536b_out.txt` | Wolfram Language, Gegenprobe exakt in eigener 2×2-Darstellung und mit eigenem Wandprodukt |
| `Ergebnis_H312_HC_Einbahn_Lichtanteil.md` | Ergebnis (widerlegt: Der HC des Bestands läuft in beide Richtungen, Rückweg : Hinweg = x; einseitig ⇒ s = 0, aber ab drei Wänden nicht umgekehrt; für „Verhältnis = Tiefe“ reicht s = 0); mit Bilanz und Weggabel |

Der Kurztext für die Artikel steht in `../null_fluss_h276/Kurzfassung_fuer_Artikel.md` (Abschnitt „Ergänzung H312“).
