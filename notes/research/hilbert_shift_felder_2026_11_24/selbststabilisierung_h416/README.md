# H416 · Selbststabilisierung des Seeds: Rechnung (k644)

Vorab-Notiz: `Vorab_H416.md` (festgeschrieben, unverändert). Diese Dateien enthalten nur die Rechnung, kein Urteil.

- `k644_test_h416.py` → `k644_out.txt`: Hauptrechnung in Python (numpy, scipy). Teil A: Linearisierung von F0 (G, D_θ(p) + cG). Teil B: F1 (Abschluss-Defekt), F2 (Energie aus S6), F3 (Strom-Defekt aus S10) auf Z2, S4, S11-Zweig, B2; je Zelle Mittel, Min, Max beider Alternativen und Ausgang. Konstruktion und Fundstelle stehen je Zelle in der Ausgabe.
- `k644b_gegenprobe.wl` → `k644b_out.txt`: Gegenprobe in Wolfram Language über den Evaluator. Exakt: Teil A, Z2, F3 symbolisch. Stichproben (30 Stellen): F1 für S4, S11, B2.
- Qiskit nicht eingesetzt (keine Schaltung).
- Randrechnungen in der Ausgabe sind als „NICHT Kriterium“ markiert und gehen nicht in die Tabelle ein.

**Urteil: widerlegt.** Ergebnis: `Ergebnis_H416.md`. Keine Dämpfung mit Bestandsvorzeichen wählt Z2, S4, S11-Zweig oder B2 im Sinn der Daten (nur F1 wählt bei S4, aber (G)); der Seed ist neutral stabil, kein Attraktor. Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen.
