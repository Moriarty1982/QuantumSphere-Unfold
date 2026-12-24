# H646 (k921): Warum fällt J unter der Rückwirkung nie unter den Startwert?

H645 hatte nachträglich bemerkt, dass in allen gerechneten Läufen das kleinste J der Startwert ist, und das nicht erklärt. Der Test sucht den Grund. Wahl des Autors vom 24.12.2026 (Karte „Warum J nie unter den Start fällt“) nach H645.

**Urteil:** Trägt nach Wortlaut der Vorab-Regel (a, b, c1, c2 und c3 erfüllt). Teilweise blind (blind: partial), kein Mensch hat den Beweis geprüft. Der Mechanismus ist numerisch belegt, nicht bewiesen. Die Rückwirkung bleibt gesetzt, OP5 offen, Seed-Liste gleich.

Satz: d ln J/dt = −(λ/f) d⟨M₀⟩/dt; für wachsendes f ist |ln J(t) − ln J₀| ≤ 2λ‖M₀‖N²/f(t₀) für alle t. „J fällt nie unter J₀“ ist dagegen kein Satz für beliebige Starts: es braucht die früh wachsende Kopplung und die Startauswahl.

## Dateien

- `Vorab_H646_J_ueber_Startwert.md`: Vorab-Notiz (Commit 9e9829b, vor der Rechnung).
- `Beweis_H646.md`: Beweis (Commit 4cd02e3) mit Abschnitt „Nach dem Gegenlesen“.
- `Ergebnis_H646_J_ueber_Startwert.md`: Ergebnis-Notiz.
- `k921_j_ueber_startwert.py`, `k921_out.txt`, `k921_daten.json`: Rechnung.
- `k921b_gegenprobe.wl`, `k921b_out.txt`: Wolfram-Gegenprobe.
- `vergleich.json`: Wertevergleich Python gegen Wolfram.
- `k921_bild.py`, `k921_startwert.png`: Bild und sein Skript.

Der Rundentext steht in `../v5_r163_j_ueber_startwert/rounds/v5_r163_round.tex` (Runde v5-r163, Label `sec:v5-r163-energy-identity-start-value`). Modelle: `llm/Modell-Einsatz.md`.
