# H654 (k929): Gilt die Sperre des OP5-Sonden-Laufs mit Kompensator-Kinetik als Satz?

H652 und H653 fanden in allen gerechneten Läufen, dass J = tr u†Cu nie null erreicht, wenn der Heisenberg-Kompensator H eine eigene Kinetik hat. Das war numerisch, kein Satz. Der Test fragt, ob die Sperre als Satz gilt und für welche Starts. Wahl des Autors vom 25.12.2026 (Karte „OP5: Sperre mit Kinetik als Satz“).

**Urteil (25.12.2026):** nicht entschieden nach Wortlaut der Vorab-Regel (a erfüllt; b, c, d nicht nach Wortlaut). In der Sache: die Sätze 1 bis 4 stehen nach zwei Gegenlesungen ohne Fehler (Modell-Instanzen, **kein Mensch**). Die Sperre ist ein **bedingter Satz** und gilt **nicht für alle Starts**. Teilweise blind (blind: partial). OP5 bleibt offen, Seed-Liste unverändert.

- **Satz 1:** Das System ist Hamilton-Gleichung zu 𝓗 = E_u + J/(κt³) + K + V mit d𝓗/dt = −3J/(κt⁴) + (qK − V)/t.
- **Satz 2:** Für q = 1 + 2s/3 > 0 und p = ‖P‖_F > 0 ist J nach unten beschränkt; bei p ≥ π > 0 durch eine ausdrückliche positive Zahl.
- **Satz 3:** Endet eine Lösung in endlicher Zeit, so ist lim inf J = 0, lim inf p = 0 und ∫ dt/p = ∞ (womöglich auf verschiedenen Zeitfolgen; der Schlusssatz der Vorab-Notiz dazu war zu stark).
- **Satz 4:** Es gibt Lösungen, auf denen J und P im selben Augenblick verschwinden und J das Vorzeichen wechselt.

Die Kriterien c (Bilanzschwelle) und d (Ausnahmelösungen) scheitern an Schwellen und Vorgaben der Vorab-Notiz; eine Verletzung der Sätze wurde nicht gefunden. In c keine Verletzung der Ungleichungen in den ausgewerteten Läufen. Ein Wolfram-Wertepaar ist FAIL (bleibt stehen). Keine Expansion, kein Wert für Λ.

QAM-Akte und Quittung (Kennungen in `qam/`, nach dem Nachtrag neu erzeugt): Status `guard` (FAIL `s0_J_xm04`; das Werkzeug kennt die Urteilsklasse „nicht entschieden“ nicht).

## Dateien

- `Vorab_H654_Sperre_Kinetik_Satz.md`: Vorab-Notiz (Commit b396cfe, vor Rechnung und Gegenlesen).
- `Beweis_H654.md`: Beweis (Commit fdb3260, danach Abschnitt „Nach dem Gegenlesen“).
- `Ergebnis_H654_Sperre_Kinetik_Satz.md`: Ergebnis-Notiz.
- `k929_sperre_kinetik_satz.py`, `k929_out.txt`, `k929_daten.json`: Rechnung.
- `k929b_gegenprobe.wl`, `k929b_out.txt`: Wolfram-Gegenprobe.
- `vergleich.json`: Wertevergleich Python gegen Wolfram.
- `qam/`: QAM-Akte und MMA-Quittung.
- `k929_bild.py`, `k929_bild.png`: Bild und sein Skript.

Der Rundentext steht in `../v5_r171_sperre_kinetik_satz/rounds/v5_r171_round.tex` (Runde v5-r171, Label `sec:v5-r171-compensator-kinetic-barrier-theorem`). Modelle: `llm/Modell-Einsatz.md`.
