# H645 (k920): Ist die Sperre der Rückwirkung a³ = λJ/t im OP5-Sonden-Lauf ein Satz?

H538 hatte numerisch gefunden, dass J unter der gesetzten Rückwirkung die Null nicht erreicht; bewiesen war das nicht. Der Test fragt, ob es ein Satz ist. Wahl des Autors vom 24.12.2026 (Karte „OP5: Sperre im Zeitpfeil beweisen“) nach H644.

**Urteil:** Trägt teilweise nach Wortlaut der Vorab-Regel (a und b erfüllt, c nicht entschieden), in der Sache trägt der Satz. Teilweise blind (blind: partial), kein Mensch hat den Beweis geprüft, die Rückwirkung bleibt gesetzt, d nicht erfüllt, OP5 offen, Seed-Liste gleich.

Satz: Für i u′ = [M₀ + C·f(t)/(λJ)] u mit J(t₀) > 0 ist |ln J(t) − ln J(t₀)| ≤ λκB(t); die Lösung existiert für alle Zeiten und J erreicht nie null.

## Dateien

- `Vorab_H645_Sperre_Zeitpfeil.md`: Vorab-Notiz (Commit 0bb6d3a, vor Beweis und Rechnung).
- `Beweis_H645.md`: Beweis (Commit c0e5c7b) mit Abschnitt „Nach dem Gegenlesen“.
- `Ergebnis_H645_Sperre_Zeitpfeil.md`: Ergebnis-Notiz mit der Berichtigung zum Nebenbefund von H538.
- `k920_sperre_zeitpfeil.py`, `k920_out.txt`, `k920_daten.json`: Rechnung.
- `k920b_gegenprobe.wl`, `k920b_out.txt`: Wolfram-Gegenprobe.
- `k920c_nachtrag.py`, `k920c_out.txt`, `k920c_daten.json`: Nachtrag zu Teil c (nachträglich, ohne Vorab-Notiz).
- `vergleich.json`: Wertevergleich Python gegen Wolfram.
- `k920_bild.py`, `k920_sperre.png`: Bild und sein Skript.

Der Rundentext steht in `../v5_r162_sperre_zeitpfeil/rounds/v5_r162_round.tex` (Runde v5-r162, Label `sec:v5-r162-feedback-barrier-theorem`). Modelle: `llm/Modell-Einsatz.md`.
