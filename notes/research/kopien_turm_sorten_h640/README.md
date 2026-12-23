# H640 (k915): Die Sorten von Kopien im Turm als Satz

Der Test fragt, wie viele Sorten von Kopien es je Stufe des Cayley–Dickson-Turms unter den Symmetrien des Turms gibt: als Satz für alle n ≥ 4, mit vorab angesagter Zahl für Stufe 7, die dann direkt in der Algebra nachgerechnet wird. Wahl des Autors vom 23.12.2026 auf der Karte nach H639.

**Urteil:** Trägt nach Wortlaut der Vorab-Regel (a mit geschlossenen Lücken, b1 bis b6 und c erfüllt); teilweise blind, Seed-Liste gleich.

## Dateien

- `Vorab_H640_Kopien_Turm_Sorten.md`: Vorab-Notiz mit Satz, Ansage und Kriterien a bis e (Commit 74c0575).
- `Ergebnis_H640_Kopien_Turm_Sorten.md`: Ergebnis-Notiz.
- `Literatur_H640.md`: Literatursuche (Kriterium e, nicht Teil des Urteils).
- `gegenlesen/Gegenlesen_1_Beweis.md`, `gegenlesen/Gegenlesen_2_Aenderungen.md`, `gegenlesen/Gegenlesen_3_Schritt_j3.md`: Berichte der drei Gegenleser (Modell-Instanzen) zum Beweis, zu den Änderungen und zum vereinfachten Schritt für L3.
- `k915_kopien_turm_sorten.py`, `k915_out.txt`: Hauptrechnung in Python (exakt, direkt in A₇) und ihre Ausgabe.
- `k915b_gegenprobe.wl`, `k915b_out.txt`: Wolfram-Gegenprobe und ihre Ausgabe (von Hand aus dem MCP-Werkzeug übertragen).
- `k915d_vergleich.py`, `k915d_out.txt`: Wertevergleich Python gegen Wolfram und seine Ausgabe.
- `vergleich.json`, `vergleich_rest.json`: die Wertepaare (64 und 14).
- `k915_bild.py`, `k915_sorten.png`: Bild und sein Skript.

Der Rundentext mit Satz und Beweis steht in `../v5_r157_kopien_turm_sorten/rounds/v5_r157_round.tex` (Runde v5-r157, Label `sec:v5-r157-copy-orbits-tower`).

## Wiederholen (vom Repo-Stamm aus)

```
python notes/research/kopien_turm_sorten_h640/k915_kopien_turm_sorten.py > k915_neu.txt
python notes/research/kopien_turm_sorten_h640/k915d_vergleich.py
python notes/research/kopien_turm_sorten_h640/k915_bild.py
```

Der erste Befehl läuft etwa zwei Minuten (Spitzenspeicher 659 MB); Laufzeit- und Speicherzeile können abweichen. Der zweite gibt den Vergleich aus, der dritte zeichnet das Bild neu. Die Wolfram-Blöcke in `k915b_gegenprobe.wl` laufen über das MCP-Werkzeug (Definitionsblock plus je ein Block).

Werkzeuge: Python (Hauptrechnung), Wolfram Language (Gegenprobe und abstraktes Zählen). Qiskit nicht eingesetzt (kein Schaltkreis), kein Lean. Modelle: `llm/Modell-Einsatz.md`.
