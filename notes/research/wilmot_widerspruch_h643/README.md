# H643 (k918): Wo Wilmots Ergebnis für die Sedenionen vom Satz aus H642 abweicht

Der Test fragt, an welcher Stelle G. P. Wilmots Preprint „Automorphisms of Sedenions“ (arXiv:2512.07210v4) vom Satz aus H642 abweicht (Aut(A₄) ≅ Aut(𝕆) × S₃, Derivationen der Dimension 14). Wahl des Autors vom 23.12.2026 auf der Karte nach H642.

**Urteil:** Trägt teilweise nach Wortlaut der Vorab-Regel (a, b, c1, c2, d und e erfüllt, c3 nur zum Teil); teilweise blind (blind: partial), kein Mensch hat geprüft, keine Berichtigung zu H642, Seed-Liste gleich. Wilmots Sätze über Kalibrierungen in Cl(15) werden nicht bestritten.

## Dateien

- `Vorab_H643_Wilmot_Widerspruch.md`: Vorab-Notiz mit Hypothese, Festlegungen und Kriterien a, b, c, d, e (Commit 9b6a7b5).
- `Ergebnis_H643_Wilmot_Widerspruch.md`: Ergebnis-Notiz.
- `k918_wilmot_widerspruch.py`, `k918_out.txt`, `k918_werte.json`: Hauptrechnung in Python (exakt), ihre Ausgabe und die Werte.
- `k918c_alle_varianten.py`, `k918c_out.txt`, `k918c_werte.json`: Nachtrag (nachträglich, ohne Vorab-Notiz) mit allen vier Vorzeichenvarianten.
- `k918b_gegenprobe.wl`, `k918b_out.txt`: Wolfram-Gegenprobe und ihre Ausgabe.
- `vergleich.json`: Wertevergleich Python gegen Wolfram (31 Paare).
- `k918_bild.py`, `k918_wilmot.png`: Bild und sein Skript.

Der Rundentext steht in `../v5_r160_wilmot_widerspruch/rounds/v5_r160_round.tex` (Runde v5-r160, Label `sec:v5-r160-wilmot-sedenion-automorphisms`).

## Wiederholen (vom Testordner aus)

```
python k918_wilmot_widerspruch.py k918_werte.json > k918_out.txt
python k918c_alle_varianten.py k918c_werte.json > k918c_out.txt
python k918_bild.py
```

Die Befehle überschreiben die genannten Ausgaben. Die Wolfram-Gegenprobe `k918b_gegenprobe.wl` ist ein Block für einen Aufruf über das MCP-Werkzeug.

Werkzeuge: Python (Hauptrechnung), Wolfram Language (Gegenprobe). Qiskit nicht eingesetzt (keine Schaltung, kein Zustand). Modelle: `llm/Modell-Einsatz.md`.
