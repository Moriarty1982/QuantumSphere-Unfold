# H650 (k925): Hat die Sperre des OP5-Sonden-Laufs einen Träger im Bestand?

H648 ließ zwei Kandidaten offen, die J im OP5-Sonden-Lauf von null fernhalten: die Kompensator-Quartik und ein rückwärts gebautes logarithmisches Potential. Der Test prüft, ob einer davon im Bestand steht, insbesondere der Heisenberg-Kompensator H mit Ω = m·1 + γH und Strafe λ_H Tr(H − Λ)². Wahl des Autors vom 24.12.2026 (Karte „OP5: Sperr-Potential im Bestand prüfen“).

**Urteil:** Trägt teilweise nach Wortlaut der Vorab-Regel (a und c erfüllt, b nicht entschieden, d nicht erfüllt). Teilweise blind (blind: partial), kein Mensch hat geprüft. In der Sache: Die Sperre folgt aus der Bestandsform des Kompensators, der Bestand koppelt ihn aber nicht an den OP5-Lauf. OP5 offen, Seed-Liste gleich.

Ausintegriert gibt die volle hermitesche Form Tr ρ² mit ρ = u u†; das ist erhalten, also entsteht ohne Kanalwahl die Kopplung g = 1/(κt³) + c·t/J² (ρ_vac = 0). Die Sperre gibt keine Expansion (a fällt wie t^(-1/3)).

**Zu b:** `k925_out.txt` schreibt in der Schlusszeile „b: PASS“; das zählt die adiabatische Näherung A mit, die nicht in der Vorab-Notiz stand. Gewertet ist nur der exakte Integrator: keine Verletzung der Schranke, aber die verlangten 90 % fertigen Läufe sind nicht erreicht (nicht entschieden).

## Dateien

- `Vorab_H650_Sperr_Potential_Bestand.md`: Vorab-Notiz (Commit e25ffc8, vor jeder Rechnung).
- `Ergebnis_H650_Sperr_Potential_Bestand.md`: Ergebnis-Notiz.
- `k925_sperr_potential.py`, `k925_out.txt`, `k925_daten.json`: Rechnung.
- `k925b_gegenprobe.wl`, `k925b_out.txt`: Wolfram-Gegenprobe.
- `vergleich.json`: Wertevergleich Python gegen Wolfram (45 Paare).
- `qam/`: QAM-Akte und MMA-Quittung.
- `k925_bild.py`, `k925_bild.png`: Bild und sein Skript.

Der Rundentext steht in `../v5_r167_sperr_potential_bestand/rounds/v5_r167_round.tex` (Runde v5-r167, Label `sec:v5-r167-compensator-barrier-stock`). Modelle: `llm/Modell-Einsatz.md`.
