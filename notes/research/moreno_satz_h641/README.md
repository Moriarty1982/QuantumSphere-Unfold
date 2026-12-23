# H641 (k916): Morenos Satz über alternative Elemente, selbst bewiesen

Der Test fragt, ob sich der in H640 zitierte Satz von Moreno (Theorem 3.3, alternative Elemente einer Verdopplung) im Bestand selbst beweisen lässt, für alle Stufen n ≥ 3 und ohne fremde Quelle. Wahl des Autors vom 23.12.2026 auf der Karte nach H640.

**Urteil:** Trägt nach Wortlaut der Vorab-Regel (a, b, c und d erfüllt); überwiegend nicht blind, kein Mensch hat den Beweis geprüft, Seed-Liste gleich.

## Dateien

- `Vorab_H641_Moreno_Satz.md`: Vorab-Notiz mit Satz, Beweisweg, Ansagen und Kriterien a bis d (Commit f009075).
- `beweis_v5_r158.tex`: Satz und Beweis (englisch, Commit 3015f47), wörtlich Abschnitt v5-r158.2 im Rundentext.
- `Ergebnis_H641_Moreno_Satz.md`: Ergebnis-Notiz.
- `gegenlesen/Gegenlesen_1_Beweis.md`, `gegenlesen/Gegenlesen_2_Angriff.md`, `gegenlesen/Gegenlesen_3_Aenderungen.md`: Berichte der drei Gegenleser (Modell-Instanzen) zum Beweis, zum gezielten Angriff und zu den geänderten Stellen.
- `gegenlesen/gegenlesen_2_pruefung.py`, `gegenlesen/gegenlesen_2_out.txt`: eigene Prüfung des zweiten Gegenlesers und ihre Ausgabe.
- `k916_moreno_satz.py`, `k916_out.txt`, `k916_vektoren.json`: Hauptrechnung in Python, ihre Ausgabe und die an Wolfram übergebenen Vektoren.
- `k916b_gegenprobe.wl`, `k916b_out.txt`: Wolfram-Gegenprobe und ihre Ausgabe (von Hand aus dem MCP-Werkzeug übertragen).
- `k916d_vergleich.py`, `k916d_out.txt`, `vergleich.json`: Wertevergleich Python gegen Wolfram (60 Paare).
- `qam/H641.qam`, `qam/H641_mml.json`, `qam/H641_quittung.json`: QAM-Akte und MMA-Quittung (prüfen mit `python -m qam.tools.htest_record verify notes/research/moreno_satz_h641`).
- `k916_bild.py`, `k916_rho.png`: Bild und sein Skript.

Der Rundentext steht in `../v5_r158_moreno_satz/rounds/v5_r158_round.tex` (Runde v5-r158, Label `sec:v5-r158-alternative-elements-doubling`).

## Wiederholen (vom Repo-Stamm aus)

```
python notes/research/moreno_satz_h641/k916_moreno_satz.py
python notes/research/moreno_satz_h641/k916d_vergleich.py
python notes/research/moreno_satz_h641/k916_bild.py
```

Der erste Befehl läuft etwa vier Minuten und überschreibt `k916_out.txt` und `k916_vektoren.json`. Der zweite gibt den Vergleich aus, der dritte zeichnet das Bild neu. Die Wolfram-Blöcke in `k916b_gegenprobe.wl` laufen über das MCP-Werkzeug (Definitionsblock plus je ein Block).

Werkzeuge: Python (Hauptrechnung), Wolfram Language (Gegenprobe). Qiskit nicht eingesetzt (kein Schaltkreis), kein Lean. Modelle: `llm/Modell-Einsatz.md`.
