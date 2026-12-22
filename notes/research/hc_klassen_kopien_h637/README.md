# H637 (k912): Hängen die drei HC-Klassen −1, 0, +1 mit den genau drei Kopien zusammen?

**Frage** (Idee des Autors vom 22.12.2026): Gibt es genau deshalb drei Kopien, weil der HC drei Klassen −1, 0, +1 unterscheidet? Und wie zählen die Kopien im Turm?

**Urteil:** Trägt teilweise nach Wortlaut der Vorab-Regel (a, b1 und c erfüllt; b2, b3 und d nicht erfüllt); in der Sache zur Zahl drei nur umbenannt, die Zählung im Turm hergeleitet und blind bestätigt. Blindheit `partial` (überwiegend nicht blind; blind sind c3, c4, HS(7) und die exakte Nachrechnung). Seed-Liste gleich.

## Dateien

- `Vorab_H637_HC_Klassen_Kopien.md`: Vorab-Notiz (Commit 0eec770, vor der Rechnung).
- `k912_test_h637.py`: Hauptrechnung in Python.
- `k912_out.txt`: Ausgabe der Hauptrechnung.
- `k912_kopien_n6.csv`: die 255 Kopien von HS(6).
- `k912_bilddaten.json`: Daten für das Bild.
- `k912b_gegenprobe.wl`: Wolfram-Gegenprobe mit eigener Umsetzung des Produkts.
- `k912b_out.txt`: Ausgabe der Gegenprobe (Rechnung und Gegenprobe Commit 2b54345).
- `vergleich.json`: Wertevergleich Python ↔ Wolfram (52 Paare).
- `Ergebnis_H637_HC_Klassen_Kopien.md`: Ergebnis-Notiz (Commit 38f94cc).
- `k912_bild.py`, `k912_kopien_klassen.png`: Bild und sein Skript.
- `qam/`: QAM-Akte, MML-Anfrage und MMA-Quittung.

Werkzeuge: Python (Hauptrechnung), Wolfram Language über MCP (Gegenprobe). Qiskit nicht eingesetzt (kein Schaltkreis).
