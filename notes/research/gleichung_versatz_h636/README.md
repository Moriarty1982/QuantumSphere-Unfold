# H636 (k911): Gibt es unter den zulässigen winkelabhängigen Termen eine Bedingung, deren Lösung der gemessene Versatz ist?

Vorab `Vorab_H636_Gleichung_Versatz.md` (Commit a293977, vor der Rechnung), Rechnung `k911_test_h636.py` → `k911_out.txt` mit
Tabelle `k911_qstar.csv` und Grafik `k911_punkte.png`, Gegenprobe `k911b_gegenprobe.wl` → `k911b_out.txt` (Commit cec74f1),
Ergebnis `Ergebnis_H636_Gleichung_Versatz.md` (Commit b404f91), Wertevergleich `vergleich.json` (835 Paare), QAM-Akte und
MMA-Quittung unter `qam/`. Die Quittung vergleicht höchstens 64 Werte (`htest.check`), deshalb nutzt sie den Auszug
`vergleich_akte.json`; die übrigen Paare stehen nur in `vergleich.json` (55 Paare im Auszug;
alle 835 getrennt nachgeprüft: keine Abweichung über der je Paar gesetzten Toleranz, größte relative Abweichung 7,8·10⁻⁷).
Urteil: widerlegt nach Wortlaut der Vorab-Regel (a, b und c nicht erfüllt, e entfällt). Blindheit teilweise. Wahl des Autors
vom 22.12.2026. Seed-Liste gleich.

Werkzeuge: Python (Hauptrechnung), Wolfram Language über MCP (Gegenprobe). Qiskit nicht einschlägig (keine Schaltung).
