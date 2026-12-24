# H648 (k923): Folgt die Rückwirkung a³ = λJ/t aus der deklarierten Wirkung?

H645 bis H647 haben Sätze unter der gesetzten Rückwirkung a³ = λJ/t bewiesen (Punkt 84). Der Test fragt, ob es dafür einen Grund im Bestand gibt: in der deklarierten Wirkung des OP5-Sonden-Laufs. Wahl des Autors vom 24.12.2026 (Karte „Grund für die Rückwirkung suchen“).

**Urteil:** Trägt teilweise nach Wortlaut der Vorab-Regel (a und c2 erfüllt, b, c1 und d nicht). In der Sache: die Rückwirkung aus Punkt 84 hat keinen Grund im Bestand. Teilweise blind (blind: partial), kein Mensch hat geprüft. OP5 offen, Seed-Liste gleich.

Die deklarierte Wirkung gibt ohne Einsetzen von N = 1, X⁰ = t die lineare Sondengleichung i u̇ = N[M + (ρ_vac/X⁰ + 1/(κX⁰³))C]u; die Kopplung hängt nur an der Eigenzeit X⁰, nicht an a. Der Ansatz a³ = λJ/t in der Kopplung folgt daraus nicht (er verlangte J ∝ t⁴). Eine Sperre mit unbeschränkter Expansion gibt es in der geprüften Familie nur mit negativem Dichtegewicht, und das ist eine neue Setzung.

## Dateien

- `Vorab_H648_Grund_Rueckwirkung.md`: Vorab-Notiz (Commit 6053915, vor der Rechnung).
- `Beweis_H648.md`: Sätze und Beweise, mit Abschnitt „Nach dem Gegenlesen“ (P1 bis P8).
- `Ergebnis_H648_Grund_Rueckwirkung.md`: Ergebnis-Notiz.
- `k923_grund_rueckwirkung.py`, `k923_out.txt`, `k923_daten.json`: Rechnung.
- `k923b_gegenprobe.wl`, `k923b_out.txt`: Wolfram-Gegenprobe.
- `vergleich.json`: Wertevergleich Python gegen Wolfram (110 von 112 gleich, 2 FAIL bleiben stehen).
- `vergleich_akte.json`: Auszug aus `vergleich.json` für die QAM-Akte, weil das Rezept `htest.check` höchstens 64 Paare nimmt: die beiden FAIL-Paare und die ersten 62 übrigen in Dateireihenfolge, Toleranzen unverändert. Die übrigen 48 Paare stehen nur in `vergleich.json`.
- `qam/`: QAM-Akte und MMA-Quittung. Status `guard` (nicht `continue`): offen sind genau die beiden Wertepaare `S1_w2_m06` und `S2_w2_m06`; Erklärung in der Ergebnis-Notiz, Abschnitt „Kontrollen und Grenzen“.
- `k923_bild.py`, `k923_bild.png`: Bild und sein Skript.

Der Rundentext steht in `../v5_r165_grund_rueckwirkung/rounds/v5_r165_round.tex` (Runde v5-r165, Label `sec:v5-r165-origin-of-feedback`). Modelle: `llm/Modell-Einsatz.md`.
