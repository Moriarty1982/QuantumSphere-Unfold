# H638 (k913): Die Zählung der Kopien im Turm als Satz

**Frage** (Wahl des Autors vom 23.12.2026): Lässt sich die Zählung der Kopien aus H637 (4^R − 1 mit R = 2^(n−4), davon 3^R oktonionisch) als Satz für alle Stufen n ≥ 4 beweisen, prüft Lean die unteren Stufen, und steht der Satz schon in der Literatur?

**Urteil:** Trägt nach Wortlaut der Vorab-Regel (a, b und c erfüllt; d, Literatur, kein Kriterium: Teilresultate). Blindheit `partial` (überwiegend nicht blind; blind sind der Lean-Bau im geplanten Umfang, c3 für n = 6, c4, c6 und die Literatursuche). Seed-Liste gleich.

## Dateien

- `Vorab_H638_Kopien_Turm_Satz.md`: Vorab-Notiz (Commit ea2b6ee, vor Lean-Bau, Literatursuche, Nachrechnung und Beweisprüfung).
- `k913_test_h638.py`, `k913_out.txt`: Nachrechnung c1 bis c6 in Python (exakt; numpy nur für die Suche c4) und ihre Ausgabe.
- `k913_loesungen_n7.csv`: die 1956 verschiedenen Lösungen der Stufe 7 aus der Newton-Suche von c4.
- `k913b_gegenprobe.wl`, `k913b_out.txt`: Wolfram-Gegenprobe und ihre Ausgabe.
- `vergleich.json`: Wertevergleich Python ↔ Wolfram (61 Paare).
- `Literatur_H638.md`: Literatursuche (19 Quellen).
- `lean_lokal_out.txt`, `lean_ci_out.txt`: Lean-Bau lokal und Auszug aus dem CI-Lauf `lean` (Commit eb58bc4); die Lean-Datei ist `formal/QSFormal/Kopienturm.lean`.
- `k913c_alternative_elemente.py`, `k913c_out.txt`: Nachtrag (nachträglich, kein Kriterium): alternative Elemente und Bahnen (Commit aae6f87).
- `k913d_zusatzpruefung.py`, `k913d_out.txt`: Zusatzprüfung der Beweisschritte, nur Python (66 PASS, 0 FAIL).
- `Ergebnis_H638_Kopien_Turm_Satz.md`: Ergebnis-Notiz (Commit e78f35e; Vermerk zum zweiten Gegenlesen im Commit der Runde).
- `k913_bild.py`, `k913_kopien_turm.png`: Bild und sein Skript.
- `qam/`: QAM-Akte, MML-Anfrage und MMA-Quittung.

Satz und Beweis stehen im Rundentext `../v5_r155_kopien_turm_satz/rounds/v5_r155_round.tex` (Commit efd830f; vier Formulierungen nach dem zweiten Gegenlesen im Commit der Runde).

Werkzeuge: Lean 4.35.0 (Kern), Python (Nachrechnung), Wolfram Language über MCP (Gegenprobe). Qiskit nicht eingesetzt (kein Schaltkreis).
