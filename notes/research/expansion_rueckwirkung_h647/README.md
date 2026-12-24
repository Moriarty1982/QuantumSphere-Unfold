# H647 (k922): Hält die Expansion unter der Rückwirkung an?

H646 hatte nachträglich bemerkt, dass J unter der Rückwirkung gegen ein J_∞ > 0 läuft und a in der Ablesung a³ = λJ/t deshalb schließlich fällt. Der Test fragt, ob die Expansion anhält und welche Ablesung das ändern würde. Wahl des Autors vom 24.12.2026 (Karte „Hält die Expansion unter Rückwirkung?“) nach H646.

**Urteil:** Trägt nach Wortlaut der Vorab-Regel (a, b1, b2, b3, c1 und c2 erfüllt). Teilweise blind (blind: partial), kein Mensch hat den Beweis geprüft. Die Rückwirkung bleibt gesetzt, OP5 offen, Seed-Liste gleich.

Satz: unter a³ = λJ/t gilt e^(−8λ)·t₀/t ≤ a³(t)/a³(t₀) ≤ e^(8λ)·t₀/t; die gesamte Expansion ist höchstens 8λ/3 e-Falten, a³t → λJ_∞ > 0, a fällt genau wie t^(−1/3). Anhaltende Expansion im Mittel gibt es in der geprüften Familie nur mit fallendem f, einer neuen Setzung.

## Dateien

- `Vorab_H647_Expansion_Rueckwirkung.md`: Vorab-Notiz (Commit 24f9b28, vor der Rechnung).
- `Beweis_H647.md`: Beweis, mit Abschnitt „Nach dem Gegenlesen“.
- `Ergebnis_H647_Expansion_Rueckwirkung.md`: Ergebnis-Notiz.
- `k922_expansion_rueckwirkung.py`, `k922_out.txt`, `k922_daten.json`: Rechnung.
- `k922b_gegenprobe.wl`, `k922b_out.txt`: Wolfram-Gegenprobe.
- `vergleich.json`: Wertevergleich Python gegen Wolfram.
- `k922_bild.py`, `k922_expansion.png`: Bild und sein Skript.

Der Rundentext steht in `../v5_r164_expansion_rueckwirkung/rounds/v5_r164_round.tex` (Runde v5-r164, Label `sec:v5-r164-expansion-under-feedback`). Modelle: `llm/Modell-Einsatz.md`.
